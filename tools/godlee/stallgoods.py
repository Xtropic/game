"""Bread and apples on Puddlebrook's two market stalls, which were painted bare. Run once on the untouched painting (kept in ~/code/god-lee-private/art/city-backup).
    <venv>/python tools/godlee/stallgoods.py"""
import json, os, shutil
import numpy as np
from PIL import Image, ImageDraw
D, KEEP = "public-godlee/painted/puddlebrook/", os.path.expanduser("~/code/god-lee-private/art/city-backup/puddlebrook/")
if not os.path.exists(KEEP): os.makedirs(KEEP); [shutil.copy(D + f, KEEP) for f in ("ground.webp", "front7.webp", "front8.webp")]
im = Image.open(KEEP + "ground.webp").convert("RGB"); G = Image.new("RGBA", im.size, (0, 0, 0, 0)); d = ImageDraw.Draw(G); r = np.random.default_rng(5); INK = (62, 38, 28)
P = lambda x, y: (1520 + x * 4 / 3, 1200 + y * 4 / 3)  # from a picture of the square, three pixels to a unit
def loaf(x, y, w, c):
    X, Y = P(x, y); w *= 4 / 3; h = w * .56; d.ellipse((X - w / 2, Y - h, X + w / 2, Y), fill=c, outline=INK, width=4); d.ellipse((X - w * .36, Y - h * .92, X + w * .22, Y - h * .45), fill=tuple(min(255, v + 34) for v in c)); [d.line((X + (i - .06) * w, Y - h * .78, X + (i + .07) * w, Y - h * .4), fill=(122, 70, 34), width=4) for i in (-.2, 0, .2)]
def apple(x, y, w, c):
    X, Y = P(x, y); w *= 4 / 3; d.ellipse((X - w / 2, Y - w, X + w / 2, Y), fill=c, outline=INK, width=3); d.ellipse((X - w * .28, Y - w * .84, X - w * .02, Y - w * .56), fill=tuple(min(255, v + 60) for v in c)); d.line((X, Y - w * .9, X + 3, Y - w * 1.14), fill=INK, width=4)
for row, (n, y0) in enumerate(((5, 508), (4, 522))):  # front rail runs down to the right
    for i in range(n): x = 172 + i * 21 - row * 12; loaf(x, y0 + (x - 172) * .2, 27 + r.uniform(-2, 2), [(206, 142, 74), (188, 120, 62), (222, 168, 96)][(i + row) % 3])
for row, (n, y0) in enumerate(((8, 500), (7, 510), (6, 520))):
    for i in range(n): x = 1112 + i * 14.5 - row * 5; apple(x, y0 + (x - 1112) * .16, 16, [(206, 62, 48), (226, 96, 54), (150, 176, 70)][(i // 3 + row) % 3])
im.paste(G, (0, 0), G); im.save(D + "ground.webp", quality=86, method=6)
for f in json.load(open(D + "fronts.json")):
    if f["f"] in ("front7.webp", "front8.webp"): q = Image.open(KEEP + f["f"]).convert("RGBA"); q.alpha_composite(G.crop((f["x"] * 2, f["y"] * 2, f["x"] * 2 + q.width, f["y"] * 2 + q.height))); q.save(D + f["f"], quality=88, method=6)
