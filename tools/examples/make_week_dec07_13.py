"""Weekly task 6 Dec 2026: images for the week Mon 7 - Sun 13 Dec 2026.
Wed 9 carousel "3 winter weekends, $100 a night or less" (Bayt Baabdat 32, Le Grey Haven 48, Solitere Cozy Studio 65; pure roundup,
no collaborator), plus the plain story images for the story-only days Tue 8, Sat 12, Sun 13 (answers by reply/DM; Kamel can add
stickers by hand). The Reels (Mon Byblos discovery, Thu Gray House Weekend Edit) are Remotion configs in their folders.
Photos: download each listing's photos from api.weekendna.com (/api/v1/listings/<slug> -> photos, <url>-1600.webp) into
reels/public/photos/winter100 (32, 48, 65) and reels/public/photos/gray (55). Run `source tools/setup.sh` first, then
tools/make_story_video.py on each story folder."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from hero import *
ROOT = os.path.join(os.path.dirname(__file__), "..", "..")
P = lambda d, n: Image.open(f"{ROOT}/reels/public/photos/{d}/{n}.webp").convert("RGB")

OUT = f"{ROOT}/posts/2026-12-winter-under-100"; os.makedirs(OUT, exist_ok=True)
slide1(P("winter100", "65-03"), f"{OUT}/winter-1.jpg", "3 winter weekends,", "$100 a night or less",
       "A fireplace, a sea view or the mountains: pick yours", "", "The Metn · Batroun · Byblos", badge="Found on Weekendna", cx=0.5)
place_slide(P("winter100", "32-10"), f"{OUT}/winter-2.jpg", 1, 3, "Bayt Baabdat Guesthouse", "Baabdat, the Metn · 15 min from Beirut",
            ["Stone walls, a fireplace and a garden", "2 bedrooms for up to 5 guests", "A barbecue and an equipped kitchen"],
            "$80 a night, $100 on weekends", "")
place_slide(P("winter100", "48-05"), f"{OUT}/winter-3.jpg", 2, 3, "Le Grey Haven", "Batroun · 45 min from Beirut",
            ["2 bedrooms for up to 4 guests", "Sea and mountain view", "Heating, a full kitchen and a 65-inch TV"],
            "$80 a night · about $20 each when 4 share", "")
place_slide(P("winter100", "65-03"), f"{OUT}/winter-4.jpg", 3, 3, "Solitere Suites Cozy Studio", "Byblos · 35 min from Beirut",
            ["25 m² with a queen-size bed", "A kitchenette and a panoramic view", "Heating and a terrace, for 2"],
            "$58 a night", "")
last(f"{OUT}/winter-5.jpg", None, "3 winter stays, from $58 to $100 a night", "", main="save", head=("Your winter weekend", "starts here"))
story(P("winter100", "32-10"), f"{OUT}/story.jpg", "3 winter weekends,", "$100 a night or less", "Metn, Batroun, Byblos. New on our feed", "",
      badge="Weekendna", box=("Who are you going with?", "Send this to them"))

STORIES = {
    "2026-12-stories-08": (P("gray", "55-06"), "How many are you", "this weekend?", "Tell us and we'll find the right place", "",
                           ("Your group size?", "Reply 2, 4 or 6+")),
    "2026-12-stories-12": (P("gray", "55-09"), "Do I pay", "Weekendna?", "No. No booking fee and no online payment: you agree it with the owner", "",
                           ("Got a question?", "Reply and we'll answer")),
    "2026-12-stories-13": (P("gray", "55-10"), "This week: Byblos, Metn,", "Batroun, Ghineh", "Next week: ideas for Christmas weekend", "",
                           ("Christmas plans?", "Reply MOUNTAIN, CITY or SEA")),
}
for folder, (ph, l1, l2, sub, ar_line, box) in STORIES.items():
    os.makedirs(f"{ROOT}/posts/{folder}", exist_ok=True)
    story(ph, f"{ROOT}/posts/{folder}/story.jpg", l1, l2, sub, ar_line, badge="Weekendna", box=box)
print("ok")
