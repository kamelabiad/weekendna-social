"""Publishes everything in posts/log.json that is due today (UK date): the feed post (carousel or Reel), the Weekendna story,
and the Reel version of a carousel on its reel_date. Marks each item published in the log as soon as it is live.

Usage: IG_TOKEN=... python3 tools/publish_due.py [--date YYYY-MM-DD] [--dry-run]
Images and videos must already be pushed to GitHub (they are fetched from raw.githubusercontent.com by Instagram).
Prints a short report (one line per item) at the end; exit code 1 if anything failed.
"""
import datetime, glob, json, os, sys, time, urllib.parse, urllib.request
from zoneinfo import ZoneInfo

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
LOG = os.path.join(ROOT, "posts", "log.json")
RAW = "https://raw.githubusercontent.com/kamelabiad/weekendna-social/main/posts"
API = "https://graph.instagram.com/v21.0"
IG = "17841412894685016"
TOKEN = os.environ.get("IG_TOKEN") or sys.exit("set IG_TOKEN")
args = sys.argv[1:]
DRY = "--dry-run" in args
TODAY = args[args.index("--date") + 1] if "--date" in args else datetime.datetime.now(ZoneInfo("Europe/London")).date().isoformat()

def call(path, data=None, method=None):
    url = f"{API}/{path}"
    if data is None:
        url += ("&" if "?" in url else "?") + "access_token=" + urllib.parse.quote(TOKEN)
        req = urllib.request.Request(url, method=method or "GET")
    else:
        req = urllib.request.Request(url, data=urllib.parse.urlencode({**data, "access_token": TOKEN}).encode(), method="POST")
    try:
        with urllib.request.urlopen(req, timeout=90) as r:
            return json.load(r)
    except urllib.error.HTTPError as e:
        raise RuntimeError(json.load(e).get("error", {}).get("message", str(e)))

def wait_ready(cid, tries=60):
    for _ in range(tries):
        s = call(f"{cid}?fields=status_code").get("status_code")
        if s == "FINISHED": return
        if s in ("ERROR", "EXPIRED"): raise RuntimeError(f"Instagram could not process the media ({s})")
        time.sleep(6)
    raise RuntimeError("Instagram took too long to process the media")

def publish(cid):
    wait_ready(cid)
    mid = call(f"{IG}/media_publish", {"creation_id": cid})["id"]
    return call(f"{mid}?fields=permalink")["permalink"]

def already_posted(caption, product):
    """True when one of the last posts of the same kind (FEED or REELS) has the same caption start
    (guards against double posting after a crash). A carousel's Reel shares its caption, so the kind matters."""
    head = caption.strip()[:80]
    recent = call(f"{IG}/media?fields=caption,media_product_type&limit=10").get("data", [])
    return any((m.get("caption") or "").strip()[:80] == head and m.get("media_product_type") == product for m in recent)

def caption_of(folder):
    with open(os.path.join(ROOT, "posts", folder, "caption.txt"), encoding="utf-8") as f: return f.read().strip()

def carousel(folder, collab):
    slides = sorted(os.path.basename(p) for p in glob.glob(os.path.join(ROOT, "posts", folder, "*-[0-9].jpg")))
    if not 2 <= len(slides) <= 10: raise RuntimeError(f"{len(slides)} slides in {folder}")
    cap = caption_of(folder)
    if already_posted(cap, "FEED"): return "already on Instagram"
    kids = []
    for i, s in enumerate(slides):
        d = {"image_url": f"{RAW}/{folder}/{s}", "is_carousel_item": "true"}
        if i == 0 and collab: d["user_tags"] = json.dumps([{"username": collab, "x": 0.5, "y": 0.45}])
        kids.append(call(f"{IG}/media", d)["id"])
    d = {"media_type": "CAROUSEL", "children": ",".join(kids), "caption": cap}
    if collab: d["collaborators"] = json.dumps([collab])
    return publish(call(f"{IG}/media", d)["id"])

def photo(folder, collab):
    """Single feed photo: posts/<folder>/photo.jpg (JPEG, 4:5 to 1.91:1, max 8 MB)."""
    cap = caption_of(folder)
    if already_posted(cap, "FEED"): return "already on Instagram"
    d = {"image_url": f"{RAW}/{folder}/photo.jpg", "caption": cap}
    if collab:
        d["collaborators"] = json.dumps([collab])
        d["user_tags"] = json.dumps([{"username": collab, "x": 0.5, "y": 0.3}])
    return publish(call(f"{IG}/media", d)["id"])

def reel(folder, video, collab, caption, to_feed):
    if already_posted(caption, "REELS"): return "already on Instagram"
    d = {"media_type": "REELS", "video_url": f"{RAW}/{folder}/{video}", "caption": caption, "share_to_feed": "true" if to_feed else "false",
         "thumb_offset": "1000"}  # cover = frame at 1.0s: Remotion Reels start on a black frame 0, which made black previews
    if collab: d["collaborators"] = json.dumps([collab])
    return publish(call(f"{IG}/media", d)["id"])

def story(folder, img="story.jpg"):
    # an .mp4 story (e.g. the animated card-flip with music) goes out as a video story, a .jpg as an image story
    key = "video_url" if img.endswith(".mp4") else "image_url"
    return publish(call(f"{IG}/media", {"media_type": "STORIES", key: f"{RAW}/{folder}/{img}"})["id"])

def stories(folder, imgs):
    """Story sequence (e.g. The Friday Drop's Friday stories), published in order."""
    return " | ".join(story(folder, i) for i in imgs)

def save(log):
    with open(LOG, "w", encoding="utf-8") as f: json.dump(log, f, indent=2, ensure_ascii=False); f.write("\n")

def _approvals():
    """posts/approvals.json maps folder -> {date, reel_date} as approved by Kamel. Trusted only if its last commit was made by Claude
    (ChatGPT/others commit as the repo owner), so a stray edit by another tool cannot approve or override anything."""
    import subprocess
    path = os.path.join(os.path.dirname(LOG), "approvals.json")
    if not os.path.exists(path): return {}
    cwd = os.path.dirname(LOG)
    def last_author():
        return subprocess.run(["git", "log", "-1", "--format=%an", "--", path], cwd=cwd, capture_output=True, text=True).stdout.strip()
    try:
        author = last_author()
        # A fresh shallow clone only sees its tip commit (9 Nov 2026: that was ChatGPT's advisory, so every approval was ignored and nothing was published).
        # Fetch enough history to see the commit that really last changed the file.
        if author != "Claude":
            subprocess.run(["git", "fetch", "-q", "--deepen=100", "origin"], cwd=cwd, capture_output=True, text=True, timeout=120)
            author = last_author()
    except Exception: author = ""
    if author != "Claude":
        print(f"WARNING: posts/approvals.json not trusted (last commit by {author or 'unknown'}); nothing will be published")
        return {}
    return json.load(open(path, encoding="utf-8"))
APPROVALS = _approvals()
def approved(p):
    # Kamel, 16 Nov 2026: "Do it without asking me going forward for any approval". Every scheduled item publishes on its date;
    # items with status "hold" are still skipped (only "scheduled" is published) and the Friday Drop still needs drop_confirmed.
    return True

log = json.load(open(LOG, encoding="utf-8"))
report, failed = [], False
for p in log["posts"]:
    folder, collab = p.get("folder"), p.get("instagram")
    if p.get("drop") and not p.get("drop_confirmed"):  # The Friday Drop goes out only after Kamel confirms (status stays "hold")
        if p.get("date") == TODAY: report.append(f"HELD {p['owner']}: Friday Drop not confirmed by Kamel")
        continue
    if not approved(p):  # Kamel, 5 Nov 2026: nothing is published until he approves it (posts/approvals.json, written only by Claude)
        if TODAY in (p.get("date"), p.get("reel_date")) and "scheduled" in (p.get("status"), p.get("story_status"), p.get("reel_status")):
            report.append(f"AWAITING APPROVAL {p.get('owner')}: not published, Kamel has not approved it (or its date changed after approval)")
        continue
    jobs = []
    if p.get("date") == TODAY and p.get("status") == "scheduled":
        jobs.append(("post", lambda: reel(folder, p["video"], collab, caption_of(folder), True) if p.get("type") == "reel" else photo(folder, collab) if p.get("type") == "photo" else carousel(folder, collab)))
    if p.get("date") == TODAY and p.get("story_status") == "scheduled":
        jobs.append(("story", lambda: stories(folder, p["stories"]) if p.get("stories") else story(folder, p.get("story_video", "story.jpg"))))
    if p.get("reel_date") == TODAY and p.get("reel_status") == "scheduled":
        jobs.append(("reel", lambda: reel(folder, "reel.mp4", collab, caption_of(folder), p.get("status") != "published")))  # a Reel whose carousel is held is the day's feed post (one feed post per day)
    for kind, job in jobs:
        name = f"{p['owner']} ({kind})"
        if DRY: report.append(f"WOULD PUBLISH {name}"); continue
        try:
            if True:  # facts must match the site before anything goes live (Kamel, 29 Oct 2026)
                import verify_post
                try: probs = verify_post.check(folder, quiet=True)
                except Exception as ve:
                    time.sleep(10)
                    try: probs = verify_post.check(folder, quiet=True)  # one retry
                    except Exception as ve2: raise Exception(f"NOT PUBLISHED, could not reach weekendna.com to check the facts ({ve2}); nothing was posted")
                if probs: raise Exception("NOT PUBLISHED, text does not match the site: " + "; ".join(probs))
            link = job()
            key = {"post": "status", "story": "story_status", "reel": "reel_status"}[kind]
            p[key] = "published"
            if kind == "post": p["permalink"] = link
            if kind == "reel": p["reel_permalink"] = link
            save(log)
            report.append(f"OK {name}: {link}" + (f" (collaborator @{collab})" if collab and kind != "story" else (" (NO collaborator: no Instagram handle on file)" if kind != "story" and p.get("listing_ids") else "")))
        except Exception as e:
            failed = True
            report.append(f"FAILED {name}: {e}")
if not report and any(x.get("date") == TODAY and "published" in (x.get("status"), x.get("story_status")) for x in log["posts"]):
    report.append("Today's items are already published (posted early at Kamel's request). Do NOT move or publish any other item today.")
if not report: report.append(f"Nothing due on {TODAY}. Kamel's rule: never move an item with pinned: true to today to fill an empty day. 30 Dec 2026 is for Kamel's Flow 'Welcome 2027' video for Majestic once he sends it.")
print("\n".join(report))
sys.exit(1 if failed else 0)
