"""Wed 2 Dec 2026 shortlist carousel (weekly task 29 Nov): 3 fireplace stays near the ski slopes, by group size (2 / 4 / 6).
Acampar studio bungalow (39), Casa Verde (60), Acampar two-bedroom bungalow (42). Pure Weekendna roundup: no collaborator, no owner tags.
December post, so "near the slopes" is allowed; no snow promise. Main CTA: save and send to the group chat.
Photos: python3 tools/reel_prep.py photos reels/public/photos/slopes 39 40 41 42 60"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from hero import *
ROOT = os.path.join(os.path.dirname(__file__), "..", ".."); OUT = f"{ROOT}/posts/2026-12-near-the-slopes"
P = lambda f: Image.open(f"{ROOT}/reels/public/photos/{f}.webp").convert("RGB")
slide1(P("slopes/42-01"), f"{OUT}/slopes-1.jpg", "Near the slopes,", "by group size", "3 stays with a fireplace for 2, 4 or 6, from $80 a night",
       "", "Faraya · Bcharre & the Cedars", cx=0.5)
place_slide(P("slopes/39-02"), f"{OUT}/slopes-2.jpg", 1, 3, "For 2: Acampar studio bungalow", "Faraya · 45 min from Beirut",
            ["A wooden studio with a fireplace", "A kitchenette and a terrace", "Near the ski slopes, for 2 guests"], "$80 a night", "")
place_slide(P("slopes/60-06"), f"{OUT}/slopes-3.jpg", 2, 3, "For 4: Casa Verde", "Bcharre & the Cedars",
            ["2 bedrooms, a fireplace and heating", "A garden, a terrace and a full kitchen", "10-15 min from the Cedars slopes"], "$180 a night", "")
place_slide(P("slopes/42-04"), f"{OUT}/slopes-4.jpg", 3, 3, "For 6: Acampar two-bedroom bungalow", "Faraya · 45 min from Beirut",
            ["2 bedrooms + 2 sofa beds, up to 6", "A fireplace, heating and a kitchen", "Near the ski slopes, mountain views"], "$200 a night · about $33 each when 6 share", "")
last(f"{OUT}/slopes-5.jpg", None, "3 fireplace stays near the slopes, from $80", "", main="save", head=("Your ski weekend", "starts here"))
story(P("slopes/42-01"), f"{OUT}/story.jpg", "Near the slopes,", "for 2, 4 or 6", "3 fireplace stays, from $80 a night. New on our feed", "",
      badge="Weekendna", box=("Who's coming?", "Send this to your group"))
print("ok")
