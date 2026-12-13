"""Weekly task 13 Dec 2026: images for the week Mon 14 - Sun 20 Dec 2026.
Wed 16 carousel "Christmas weekend: mountain, city or sea?" (Acampar Big Hut 40, Solitere Flat 68, Aqualand Deluxe Sea View 24;
pure roundup, no collaborator, no tags), plus the plain story images for the story-only days Tue 15, Sat 19, Sun 20 (answers by
reply/DM; Kamel can add stickers by hand). The Reels (Mon Bqaa Kafra discovery, Thu Kaslik Weekend Edit, Fri Ghosta) are Remotion
configs in their folders. Photos: listing photos (api.weekendna.com /api/v1/listings/<slug> -> photos, <url>-1600.webp) in
reels/public/photos/l<id>/<id>-NN.webp and reels/public/photos/hanna (70). Run `source tools/setup.sh` first, then
tools/make_story_video.py on each story folder."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from hero import *
ROOT = os.path.join(os.path.dirname(__file__), "..", "..")
P = lambda d, n: Image.open(f"{ROOT}/reels/public/photos/{d}/{n}.webp").convert("RGB")

OUT = f"{ROOT}/posts/2026-12-christmas-weekend"; os.makedirs(OUT, exist_ok=True)
slide1(P("l40", "40-02"), f"{OUT}/xmas-1.jpg", "Christmas weekend:", "mountain, city or sea?",
       "3 stays for 2 to 4 people, $100 to $180 a night", "", "Faraya · Byblos · Batroun", badge="Found on Weekendna", cx=0.5)
place_slide(P("l40", "40-03"), f"{OUT}/xmas-2.jpg", 1, 3, "Acampar Faraya Big Hut", "Mountain · Faraya · 45 min from Beirut",
            ["A studio bungalow with a fireplace", "A double sofa bed, up to 4 guests", "Near the ski slopes, with a terrace"],
            "$100 a night · about $25 each when 4 share", "", tag="Mountain")
place_slide(P("l68", "68-01"), f"{OUT}/xmas-3.jpg", 2, 3, "Solitere Flat", "City · Byblos · 35 min from Beirut",
            ["1 bedroom and a balcony, up to 4 guests", "Sea view, heating and a full kitchen", "Free parking"],
            "$165 a night · about $41 each when 4 share", "", tag="City")
place_slide(P("l24", "24-01"), f"{OUT}/xmas-4.jpg", 3, 3, "Aqualand Deluxe Sea View Room", "Sea · Batroun · 35 min from Beirut",
            ["A spa bath and a terrace with sea views", "A kitchenette with a tea and coffee maker", "Heating, for 2"],
            "$180 a night", "", tag="Sea")
last(f"{OUT}/xmas-5.jpg", None, "Mountain, city or sea: pick your Christmas weekend", "", main="save", head=("Your Christmas weekend", "starts here"))
story(P("l40", "40-02"), f"{OUT}/story.jpg", "Christmas weekend:", "mountain, city or sea?", "3 stays from $100 a night. New on our feed", "",
      badge="Weekendna", box=("Who are you going with?", "Send this to them"))

STORIES = {
    "2026-12-stories-15": (P("hanna", "70-03"), "Christmas weekend:", "fire or sea view?", "Tell us and we'll find the right place", "",
                           ("Which one are you?", "Reply FIRE or SEA")),
    "2026-12-stories-19": (P("l40", "40-01"), "Guess where", "this is", "Hint: 45 min from Beirut, near the slopes", "",
                           ("Know the village?", "Reply with its name")),
    "2026-12-stories-20": (P("l37", "37-14"), "This week: Bqaa Kafra,", "Faraya, Byblos, Jounieh", "Next week: ideas for New Year's Eve", "",
                           ("Where should we go next?", "Reply NORTH, SOUTH or BEKAA")),
}
for folder, (ph, l1, l2, sub, ar_line, box) in STORIES.items():
    os.makedirs(f"{ROOT}/posts/{folder}", exist_ok=True)
    story(ph, f"{ROOT}/posts/{folder}/story.jpg", l1, l2, sub, ar_line, badge="Weekendna", box=box)
print("ok")
