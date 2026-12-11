"""Organic layout renders for God Lee's painted maps.

The first painted grounds were painted over tile-grid layouts, so paths turned in right-angled steps, cliffs ran ruler
straight and forests stopped in a hard line ("stone age" edges). This renders the same map rows with natural edges:
each ground type's mask is blurred, warped by smooth noise and re-thresholded, so paths wind, cliff tops wobble and
forest edges are ragged clumps. Collision still comes from the tile rows; edges move by under half a tile.

    python3 tools/godlee/organic.py gl-cliffpath out.png   (32 px per tile)
"""
import json, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
from scipy.ndimage import gaussian_filter, map_coordinates

P = 32  # pixels per tile
COL = {  # flat paint colours, close to the tile kit
    "grass": (104, 160, 72), "flowers": (104, 160, 72), "path": (214, 190, 140), "cobble": (176, 170, 160),
    "cavefloor": (120, 104, 88), "rock": (98, 92, 86), "cliff": (150, 150, 160), "water": (70, 130, 190),
    "tree": (60, 120, 50), "pines": (40, 96, 52), "exit": (214, 190, 140), "crate": (120, 104, 88), "steps": (176, 170, 160),
}
# ground layers, lowest first; things later win where masks overlap
ORDER = ["water", "cliff", "grass", "cavefloor", "path", "cobble", "rock", "pines", "tree"]
GROUND = {"flowers": "grass", "exit": "path", "crate": "cavefloor", "steps": "cobble", "m": "grass"}


def noise(h, w, scale, seed):
    r = np.random.default_rng(seed)
    n = r.standard_normal((h // scale + 3, w // scale + 3))
    n = np.kron(n, np.ones((scale, scale)))[:h, :w]
    return gaussian_filter(n, scale * 0.6)


def render(map_id, out):
    d = json.load(open(f"data/maps/{map_id}.json"))
    rows, legend = d["rows"], d["legend"]
    th, tw = len(rows), len(rows[0])
    H, W = th * P, tw * P
    kinds = [[GROUND.get(legend.get(c, "grass"), legend.get(c, "grass")) for c in r] for r in rows]
    # the cliff band reads as ground, not rock blocks, in natural maps; boulders ('rock' single tiles) drawn as sprites
    boulder = np.zeros((th, tw), bool)
    for y in range(th):
        for x in range(tw):
            k = kinds[y][x]
            if k == "rock":
                n = sum(1 for dy, dx in ((0, 1), (1, 0), (0, -1), (-1, 0)) if 0 <= y + dy < th and 0 <= x + dx < tw and kinds[y + dy][x + dx] == "rock")
                if n == 0: boulder[y, x] = True; kinds[y][x] = "grass"
    # warp field: smooth noise pushes every edge sideways by up to ~0.45 tile
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    amp = P * 0.45
    wy = yy + noise(H, W, P * 2, 1) * amp * 2.2
    wx = xx + noise(H, W, P * 2, 2) * amp * 2.2
    best = np.full((H, W), -1e9, np.float32); lab = np.zeros((H, W), np.int16)
    for i, k in enumerate(ORDER):
        m = np.array([[1.0 if kinds[y][x] == k else 0.0 for x in range(tw)] for y in range(th)], np.float32)
        if not m.any(): continue
        big = np.kron(m, np.ones((P, P), np.float32))
        sm = gaussian_filter(big, P * 0.55)
        sm = map_coordinates(sm, [wy, wx], order=1, mode="nearest")
        score = sm + i * 0.002  # tie-break by layer
        win = score > best
        best[win] = score[win]; lab[win] = i
    img = np.zeros((H, W, 3), np.float32)
    for i, k in enumerate(ORDER):
        img[lab == i] = COL[k]
    # gentle texture so a painter sees material, not flat fills
    img += noise(H, W, 4, 3)[..., None] * 10 + noise(H, W, 16, 4)[..., None] * 8
    im = Image.fromarray(np.clip(img, 0, 255).astype(np.uint8))
    dr = ImageDraw.Draw(im)
    r = np.random.default_rng(7)
    # tree and pine canopies: jittered round clumps over the forest cells, so the edge is ragged, never a row
    for y in range(th):
        for x in range(tw):
            k = kinds[y][x]
            if k in ("tree", "pines"):
                for _ in range(2):
                    cx = (x + 0.5 + r.uniform(-0.45, 0.45)) * P; cy = (y + 0.5 + r.uniform(-0.45, 0.45)) * P
                    rad = P * r.uniform(0.45, 0.7)
                    base = np.array(COL[k]); dark = tuple((base * 0.6).astype(int)); light = tuple(np.clip(base * 1.25, 0, 255).astype(int))
                    dr.ellipse([cx - rad, cy - rad, cx + rad, cy + rad], fill=tuple(base), outline=dark, width=2)
                    dr.ellipse([cx - rad * 0.55, cy - rad * 0.7, cx + rad * 0.15, cy - rad * 0.05], fill=light)
    # boulders: irregular rounded stones, not squares
    for y, x in zip(*np.nonzero(boulder)):
        cx, cy = (x + 0.5) * P, (y + 0.55) * P
        pts = [(cx + np.cos(a) * P * r.uniform(0.32, 0.45), cy + np.sin(a) * P * r.uniform(0.25, 0.36)) for a in np.linspace(0, 2 * np.pi, 9)[:-1]]
        dr.polygon(pts, fill=(128, 122, 116), outline=(70, 66, 62))
    # flowers sprinkled where the map has them
    for y in range(th):
        for x in range(tw):
            if legend.get(rows[y][x]) == "flowers":
                for _ in range(10):
                    fx, fy = (x + r.uniform(0, 1)) * P, (y + r.uniform(0, 1)) * P
                    c = [(240, 200, 60), (240, 120, 140), (250, 250, 250)][r.integers(3)]
                    dr.ellipse([fx - 2, fy - 2, fx + 2, fy + 2], fill=c)
    im = im.filter(ImageFilter.SMOOTH)
    im.save(out)
    print(out, im.size)


if __name__ == "__main__":
    render(sys.argv[1], sys.argv[2])
