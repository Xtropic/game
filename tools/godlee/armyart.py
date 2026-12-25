"""Cuts one painting of four soldiers (sword, spear, bow, pony; blue coats on white) into public-godlee/painted/army/soldiers.webp:
a column for each kind and a row for each side, with the blue cloth dyed that side's coat colour (src/army/troops.ts DRESS).
Usage: armyart.py <painting.png>"""
import os, sys
import numpy as np
from PIL import Image
from scipy import ndimage as nd

COATS = [None, (0x8c, 0x92, 0x9c), (0x6c, 0x62, 0x88), (0xb0, 0x54, 0x30), (0xb0, 0x5a, 0x9a), (0xc8, 0x9a, 0x54)]  # ours, armada, gloam, bandits, land, straw
W, H, FEET = 160, 184, 176
a = np.asarray(Image.open(sys.argv[1]).convert("RGB")).astype(float)
wh = a.min(2) > 232; lab, n = nd.label(wh); size = nd.sum(wh, lab, range(n + 1)); bg = np.isin(lab, [k for k in range(1, n + 1) if size[k] > 60])
al = np.where(nd.binary_dilation(bg, iterations=2), np.clip((250 - a.min(2)) / 40, 0, 1), 1.0); al[bg] = 0
rgb = np.where(al[..., None] > .02, np.clip((a - 255 * (1 - al[..., None])) / np.maximum(al[..., None], .02), 0, 255), 0)
parts, n = nd.label(al > .15); size = nd.sum(al > .15, parts, range(n + 1)); al[np.isin(parts, [k for k in range(1, n + 1) if size[k] < 400])] = 0  # the painter's scribbles
out = Image.new("RGBA", (W * 4, H * len(COATS)))
r, g, b = rgb[..., 0], rgb[..., 1], rgb[..., 2]; cloth = np.clip((b - np.maximum(r, g * .8 + r * .2) - 12) / 30, 0, 1)[..., None]; light = (.25 * r + .45 * g + .3 * b)[..., None] / 105
cuts = [(0, 285), (290, 500), (505, 760), (765, 1024)]
for row, coat in enumerate(COATS):
    c = rgb if coat is None else rgb * (1 - cloth) + np.clip(np.array(coat) * light, 0, 255) * cloth
    im = Image.fromarray(np.dstack([c, al * 255]).astype("uint8"), "RGBA")
    for col, (x0, x1) in enumerate(cuts):
        p = im.crop((x0, 0, x1, im.height)); p = p.crop(p.getbbox())
        if col: p = p.transpose(Image.FLIP_LEFT_RIGHT)  # everyone faces right
        k = min((150 if col == 3 else 172 if col == 1 else 138) / p.height, (W - 4) / p.width); p = p.resize((round(p.width * k), round(p.height * k)), Image.LANCZOS)
        out.paste(p, (col * W + (W - p.width) // 2, row * H + FEET - p.height + 2))
to = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "public-godlee/painted/army/soldiers.webp"); out.save(to, quality=88, method=6); print(out.size, os.path.getsize(to))
