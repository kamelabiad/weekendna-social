"""Weekly task 20 Dec 2026: images for the week Mon 21 - Sun 27 Dec 2026.
Wed 23 carousel "New Year's Eve by the fire" (Bayt Baabdat 32 for 5, Acampar two-bedroom 42 for 6, Beit Hanna 70 for 8;
pure roundup, no collaborator, no tags), plus the plain story images for the story-only days Tue 22, Sat 26, Sun 27 (answers by
reply/DM; Kamel can add stickers by hand). The Reels (Mon Batroun discovery, Thu Byblos Weekend Edit, Fri Domaine du Karst) are
Remotion configs in their folders. Photos: listing photos (api.weekendna.com /api/v1/listings/<slug> -> photos, <url>-1600.webp)
in reels/public/photos/l<id>/<id>-NN.webp. Run `source tools/setup.sh` first, then tools/make_story_video.py on each story folder."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from hero import *
ROOT = os.path.join(os.path.dirname(__file__), "..", "..")
P = lambda i, n: Image.open(f"{ROOT}/reels/public/photos/l{i}/{i}-{n}.webp").convert("RGB")

OUT = f"{ROOT}/posts/2026-12-new-years-eve"; os.makedirs(OUT, exist_ok=True)
slide1(P(70, "03"), f"{OUT}/nye-1.jpg", "New Year's Eve", "by the fire",
       "3 houses with a fireplace, for 5, 6 or 8 of you", "", "The Metn · Faraya · Bcharre", badge="Found on Weekendna", cx=0.5)
place_slide(unbar(P(32, "02")), f"{OUT}/nye-2.jpg", 1, 3, "Bayt Baabdat Guesthouse", "Baabdat, the Metn · 15 min from Beirut",
            ["Stone walls, a fireplace and a garden", "2 bedrooms, 5 beds, up to 5 guests", "A barbecue and an equipped kitchen"],
            "$80 a night, $100 on weekends", "", tag="For 5")
place_slide(P(42, "03"), f"{OUT}/nye-3.jpg", 2, 3, "Acampar Faraya Two-Bedroom Bungalow", "Faraya · 45 min from Beirut",
            ["A fireplace and an equipped kitchen", "2 bedrooms + 2 sofa beds, up to 6", "Near the ski slopes, with a terrace"],
            "$200 a night · about $33 each when 6 share", "", tag="For 6")
place_slide(P(70, "08"), f"{OUT}/nye-4.jpg", 3, 3, "Beit Hanna", "Bqaa Kafra, Bcharre · 110 min from Beirut",
            ["A traditional stone house with a fireplace", "2 bedrooms, 6 beds, 2 bathrooms, up to 8", "A garden, a terrace and a barbecue"],
            "$200 a night · about $25 each when 8 share", "", tag="For 8")
last(f"{OUT}/nye-5.jpg", None, "Pick your fireplace for the last night of the year", "", main="save", head=("Your New Year's Eve", "starts here"))
story(P(70, "03"), f"{OUT}/story.jpg", "New Year's Eve", "by the fire", "3 houses for 5, 6 or 8. New on our feed", "",
      badge="Weekendna", box=("Who are you spending it with?", "Send this to them"))

STORIES = {
    "2026-12-stories-22": (P(42, "04"), "New Year's Eve:", "a night in or a night out?", "Tell us and we'll find the right place", "",
                           ("Which one are you?", "Reply IN or OUT")),
    "2026-12-stories-26": (P(65, "14"), "Do I pay to", "request a place?", "No. Send your dates on WhatsApp, nothing to pay yet", "",
                           ("Any other question?", "Reply and ask us")),
    "2026-12-stories-27": (P(31, "02"), "This week: Batroun,", "Byblos and the fire", "Next week: the first weekend of 2027", "",
                           ("Where should we go next?", "Reply MOUNTAIN, SEA or CITY")),
}
for folder, (ph, l1, l2, sub, ar_line, box) in STORIES.items():
    os.makedirs(f"{ROOT}/posts/{folder}", exist_ok=True)
    story(ph, f"{ROOT}/posts/{folder}/story.jpg", l1, l2, sub, ar_line, badge="Weekendna", box=box)
print("ok")
