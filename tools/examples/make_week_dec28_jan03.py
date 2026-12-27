"""Weekly task 27 Dec 2026: Kamel's posters fill 28, 29 Dec and 1, 2, 4 Jan (pinned) and 30 Dec is held for his followers Reel.
Planned here: Thu 31 Dec THE WEEKEND EDIT Reel (K'Montana, Faraya, listing 71, new client; Remotion config in
posts/2026-12-weekend-edit-faraya) and the Sun 3 Jan recap story below (plain image; answers by reply/DM, Kamel can add a
question sticker by hand). Photos: reels/public/photos/l<id>/<id>-NN.webp from the listing API. Run `source tools/setup.sh`
first, then tools/make_story_video.py on the story folder."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from hero import *
ROOT = os.path.join(os.path.dirname(__file__), "..", "..")
P = lambda i, n: Image.open(f"{ROOT}/reels/public/photos/l{i}/{i}-{n}.webp").convert("RGB")

folder = "2027-01-stories-03"
os.makedirs(f"{ROOT}/posts/{folder}", exist_ok=True)
story(P(71, "07"), f"{ROOT}/posts/{folder}/story.jpg", "First week of 2027:", "where to next?",
      "This week: Faraya by the fire and a Batroun wedding venue", "", badge="Weekendna",
      box=("Which area should we explore next?", "Reply with a town or region"))
print("ok")
