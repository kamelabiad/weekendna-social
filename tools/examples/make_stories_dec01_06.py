"""Story-only days Tue 1, Sat 5, Sun 6 Dec 2026 (weekly task 29 Nov; template: make_stories_nov24_29.py).
Also rebuilds the Sun 29 Nov recap without Batroun (the Phare du Nord Reel did not go out on 27 Nov).
Plain images, answers by reply/DM (Kamel can add poll/question stickers by hand).
Photos: python3 tools/reel_prep.py photos reels/public/photos/slopes 39 40 41 42 60 ; .../royal 54 ; .../solitere 65 66 67 68.
Run `source tools/setup.sh` first, then tools/make_story_video.py on each folder."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from hero import *
ROOT = os.path.join(os.path.dirname(__file__), "..", "..")
P = lambda d, n: Image.open(f"{ROOT}/reels/public/photos/{d}/{n}.webp").convert("RGB")
STORIES = {
    "2026-11-stories-29": (P("solitere", "65-04"), "This week: Byblos,", "Kaslik and Ghosta", "Where should we explore next?", "",
                           ("Where next?", "Reply NORTH, METN or BEKAA")),
    "2026-12-stories-01": (P("slopes", "42-05"), "Fireplace or", "sea view?", "Tell us your kind of December weekend", "",
                           ("Fireplace or sea view?", "Reply FIRE or SEA")),
    "2026-12-stories-05": (P("royal", "54-08"), "Guess where", "this view is", "A place on Weekendna. The answer is on our feed", "",
                           ("Your guess?", "Reply with the region")),
    "2026-12-stories-06": (P("slopes", "60-04"), "This week: Metn, Faraya,", "the Cedars, Batroun", "Where should we explore next?", "",
                           ("Where next?", "Reply CHOUF, BATROUN or BEKAA")),
}
for folder, (ph, l1, l2, sub, ar_line, box) in STORIES.items():
    os.makedirs(f"{ROOT}/posts/{folder}", exist_ok=True)
    story(ph, f"{ROOT}/posts/{folder}/story.jpg", l1, l2, sub, ar_line, badge="Weekendna", box=box)
print("ok")
