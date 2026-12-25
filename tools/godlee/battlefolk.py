"""Friends who can join Lee's team but had no battle picture fought as stick figures (25 December audit). Each gets the
painting they already have on the map, listed in public-godlee/battle/index.json. tests/unit/company.test.ts checks nobody is missed.
Run: python3 tools/godlee/battlefolk.py"""
import json
from PIL import Image

WHO = {"clatter": 44, "tansy": 54, "doldrum": 55, "grimma": 56, "bolli": 55, "azar": 53, "oyun": 52, "tidewhistler1": 52, "wren": 57, "hettymum": 54}  # height on the stage
people = json.load(open("public-godlee/painted/index.json"))["_people"]; at = "public-godlee/battle/index.json"; index = json.load(open(at))
for look, h in WHO.items():
    e = people["figs"][look]; im = Image.open(f"public-godlee/painted/{people['dir']}{e['file']}").convert("RGBA")
    if e.get("r"): x, y, w, b = e["r"]; im = im.crop((x, y, x + w, y + b))
    im.save(f"public-godlee/battle/{look}.webp", quality=90, method=6)
    index[look] = {"rig": "person", "h": h, "file": f"{look}.webp", "left": True}
json.dump(index, open(at, "w"), indent=1)
