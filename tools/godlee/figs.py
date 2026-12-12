"""Re-cut painted townsfolk from god-lee/painted-maps/people/<id>.png into public-godlee/painted/people/<id>.webp
(cropped, 422 px tall) and refresh their rig entry: the leg rows keep the old entry's share of the height, the
split between the legs is found again in the new cut. Usage: python3 tools/godlee/figs.py id [id ...]"""
import json, sys
import numpy as np
from PIL import Image
SRC = "/mnt/project-files/god-lee/painted-maps/people/"; P = "public-godlee/painted/people/"
rig = json.load(open(P + "rig.json"))
for fid in sys.argv[1:]:
    im = Image.open(SRC + fid + ".png").convert("RGBA")
    a = np.array(im)[:, :, 3]; a[a < 24] = 0
    im.putalpha(Image.fromarray(a)); im = im.crop(im.getbbox())
    H = 422; W = round(im.width * H / im.height); im = im.resize((W, H), Image.LANCZOS)
    im.save(P + fid + ".webp", quality=92)
    old = rig.get(fid + ".webp")
    al = np.array(im)[:, :, 3] > 40
    if old:
        k = H / old["h"]; crotch = round(old["crotch"] * k); knee = round(old["knee"] * k)
    else:
        crotch, knee = round(H * 0.62), round(H * 0.8)
    rows = al[crotch:H - 10]
    cols = rows.sum(0).astype(float); mid = slice(int(W * 0.3), int(W * 0.7))
    split = int(W * 0.3) + int(np.argmin(cols[mid]))
    if abs(split - W / 2) > 0.12 * W: split = W // 2   # no clear gap (a robe, a coat): cut down the middle
    bot = int(np.where(al.any(1))[0].max())
    ent = {"w": W, "h": H, "crotch": crotch, "knee": knee, "split": float(split), "bot": bot}
    if old and "stance" in old: ent["stance"] = old["stance"]
    rig[fid + ".webp"] = ent; print(fid, old and {k2: old[k2] for k2 in ("w", "h", "crotch", "split")}, "->", ent)
json.dump(rig, open(P + "rig.json", "w"))
