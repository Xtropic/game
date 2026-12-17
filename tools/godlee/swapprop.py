"""Swap one building in a painted ground for a new cut-out (until the painting thread repaints the ground).

python3 tools/godlee/swapprop.py <map> <box index> <old prop> <new prop>

Finds the old cut-out in the ground (same matcher as paintedmap.py), paints the ground back over its outline by
mirroring the neighbouring pixels on each row, then puts the new cut-out on the same spot: same base line and
centre, same height. Keeps the painting as ground-before-<new>.png, then run paintedmap.py <map> to re-cut fronts.
"""
import os, shutil, sys
import numpy as np
from PIL import Image, ImageOps
from scipy import ndimage
sys.path.insert(0, os.path.dirname(__file__))
import paintedmap as pm

mid, bi, old, new = sys.argv[1], int(sys.argv[2]), sys.argv[3], sys.argv[4]
import json
m = json.load(open(f"data/maps/{mid}.json")); tw, th = len(m["rows"][0]), len(m["rows"])
path = f"{pm.SRC}/{mid}/ground.png"
src = Image.open(path).convert("RGB"); sx, sy = src.width / tw, src.height / th
G = np.asarray(src.resize((src.width // pm.D, src.height // pm.D), Image.BILINEAR)).astype(float)
v, flip, f, X, Y, W, H, bb = pm.match(G, pm.BOXES[mid][bi], old, sx, sy)
print("old found at", X, Y, W, H, "rmse", round(float(v) ** 0.5, 1))
q = Image.open(pm.PROPDIR + old + ".png").convert("RGBA").crop(bb); q = ImageOps.mirror(q) if flip else q
arr = np.array(src).astype(float)
mask = np.zeros(arr.shape[:2], bool)
al = np.array(q.getchannel("A").resize((W, H), Image.BILINEAR)) > 40
y0, x0 = max(0, Y), max(0, X)
mask[y0:Y + H, x0:X + W] = al[y0 - Y:, x0 - X:][: arr.shape[0] - y0, : arr.shape[1] - x0]
mask = ndimage.binary_dilation(mask, iterations=10)
for y in np.nonzero(mask.any(1))[0]:
    xs = np.nonzero(mask[y])[0]; a, b = xs.min(), xs.max()
    for x in xs:
        sxp = a - (x - a) - 1 if x - a < b - x else b + (b - x) + 1
        sxp = int(np.clip(sxp, 0, arr.shape[1] - 1)); arr[y, x] = arr[y, sxp]
# soften the mirror seam a little
blur = ndimage.gaussian_filter(arr, (3, 3, 0)); arr[mask] = blur[mask]
out = Image.fromarray(arr.clip(0, 255).astype(np.uint8)).convert("RGBA")
n = Image.open(pm.PROPDIR + new + ".png").convert("RGBA"); n = n.crop(n.getchannel("A").point(lambda a: 255 if a > 128 else 0).getbbox())
nh = H; nw = round(n.width * nh / n.height); n = n.resize((nw, nh), Image.LANCZOS)
out.alpha_composite(n, (X + W // 2 - nw // 2, Y + H - nh))
keep = f"{pm.SRC}/{mid}/ground-before-{os.path.basename(new)}.png"
if not os.path.exists(keep): shutil.copy(path, keep)
out.convert("RGB").save(path)
out.convert("RGB").resize((out.width // 6, out.height // 6)).save(f"/tmp/{mid}-swap.jpg")
print("new placed", nw, nh)
