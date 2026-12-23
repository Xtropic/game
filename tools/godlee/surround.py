"""What lies outside each town (Mathew 2026-12-21: "For each town the surrounding area should represent what's outside
that town, the clouds in the picture only make sense if it is a sky town"). Repaints only the surroundings of a painted
ground, never the town, from the untouched originals kept outside the repo:

    <venv>/python tools/godlee/surround.py [map ...]      (SRC=<folder of originals>, OUT=<folder> to try it out first)

  lighthouse          cloud -> sea, with foam where it meets the cliffs and the jetty
  sunmarch, garden    dark rock -> desert dunes
  icegorge            brown rock -> blue ice
  spirecamp, gloam    brick -> drifts of grey ash
  spiretop            past the parapet: a grey sky, high up
  sunken              past the library's walls: deep water
"""
import json, os, sys
import numpy as np
from PIL import Image
from scipy import ndimage as ndi

P = "public-godlee/painted"
SRC = os.environ.get("SRC", os.path.expanduser("~/code/god-lee-private/art/surround-backup"))
OUT = os.environ.get("OUT")
IDX = json.load(open(f"{P}/index.json"))
rng = np.random.default_rng(5)

def noise(h, w, scale, seed):
    r = np.random.default_rng(seed); g = r.random((int(h / scale) + 4, int(w / scale) + 4))
    y, x = np.mgrid[0:h, 0:w].astype(np.float32) / scale
    return ndi.map_coordinates(g, [y, x], order=3, mode="nearest").astype(np.float32)

def quilt(h, w, src, size, step):  # feathered random patches of a texture
    out = np.zeros((h, w, 3), np.float32); wt = np.zeros((h, w, 1), np.float32)
    r = np.clip(np.minimum(np.arange(size), np.arange(size)[::-1]) / ((size - step) * 1.0), 0.004, 1); f = np.minimum.outer(r, r)[..., None] ** 2
    for y in range(-size // 2, h, step):
        for x in range(-size // 2, w, step):
            s = src[rng.integers(len(src))]; sy, sx = rng.integers(s.shape[0] - size + 1), rng.integers(s.shape[1] - size + 1); t = s[sy:sy + size, sx:sx + size]
            if rng.random() < 0.5: t = t[:, ::-1]
            y0, x0, y1, x1 = max(0, y), max(0, x), min(h, y + size), min(w, x + size)
            a, b = slice(y0 - y, y1 - y), slice(x0 - x, x1 - x)
            out[y0:y1, x0:x1] += t[a, b] * f[a, b]; wt[y0:y1, x0:x1] += f[a, b]
    return out / wt

def sea_src(px):  # open water from the ship's painting, scaled to this map's pixels per tile
    im = Image.open(f"{P}/ship/ground.webp").convert("RGB"); k = px / 96; im = im.resize((round(im.width * k), round(im.height * k)), Image.LANCZOS); a = np.asarray(im, np.float32); H = a.shape[0]
    return [a[: int(H * 0.29)], a[int(H * 0.71):]]

def dunes(h, w, light, mid, dark, seed, px):  # long wind-blown ridges: a lit slope, a sharp crest, a shadowed lee side
    y, x = np.mgrid[0:h, 0:w].astype(np.float32) / px
    warp = 2.6 * noise(h, w, px * 5, seed) + 1.1 * noise(h, w, px * 2.2, seed + 1)
    ph = (y * 0.62 + x * 0.16 + warp) % 1.0
    lit = np.where(ph < 0.72, ph / 0.72, (1 - ph) / 0.28 * 0.45)
    lit = ndi.gaussian_filter(lit, px * 0.025); rip = 0.05 * np.sin((y * 9 + x * 2.5 + warp * 6) * 2 * np.pi) + 0.10 * (noise(h, w, px * 0.5, seed + 2) - 0.5) + 0.05 * (noise(h, w, 3, seed + 3) - 0.5)
    t = np.clip(lit + rip, 0, 1)[..., None]; l, m, d = (np.array(c, np.float32) for c in (light, mid, dark))
    return np.where(t < 0.5, d + (m - d) * t * 2, m + (l - m) * (t - 0.5) * 2)

def tiles(mid):  # tile kinds over the whole painting, apron included (edge tiles run on past the border)
    d = json.load(open(f"data/maps/{mid}.json")); ap = IDX[mid].get("apron", 0) or 0
    k = np.array([[d["legend"][c] for c in r] for r in d["rows"]]); return np.pad(k, ap, mode="edge"), ap

def up(mask, h, w): return np.asarray(Image.fromarray(mask.astype(np.uint8) * 255).resize((w, h), Image.NEAREST)) > 0

def from_border(m):  # only what joins the picture's edge: never something inside the town
    lab, _ = ndi.label(m); ids = np.unique(np.concatenate([lab[0], lab[-1], lab[:, 0], lab[:, -1]])); return np.isin(lab, ids[ids > 0])

def soft(m, r): return np.clip(ndi.gaussian_filter(m.astype(np.float32), r), 0, 1)[..., None]

def paint(name):
    mid = "gl-" + name; im = Image.open(f"{SRC}/{name}.webp").convert("RGB"); a = np.asarray(im, np.float32); h, w = a.shape[:2]
    k, ap = tiles(mid); px = w / k.shape[1]; lum = a.mean(2); sat = a.max(2) - a.min(2)
    if name == "lighthouse":
        near = ndi.binary_dilation(up(k == "water", h, w), iterations=int(px * 0.9))
        cloud = (lum > 150) & (sat < 62) & (a[..., 2] >= a[..., 0] - 4) & near
        guard = np.zeros((h, w), bool)
        for f in json.load(open(f"{P}/{name}/fronts.json")):  # the tower and the cottage are white too
            fr = Image.open(f"{P}/{name}/{f['f']}").convert("RGBA").getchannel("A"); z = f["k"] * px; fr = np.asarray(fr.resize((round(fr.width * z), round(fr.height * z)))) > 60
            y0, x0 = round(f["y"] * px), round(f["x"] * px); hh, ww = min(fr.shape[0], h - y0), min(fr.shape[1], w - x0); guard[y0:y0 + hh, x0:x0 + ww] |= fr[:hh, :ww]
        guard = ndi.binary_dilation(guard, iterations=2); cloud &= ~guard
        m = from_border(ndi.binary_closing(cloud, iterations=5) | cloud); m = ndi.binary_dilation(m, iterations=3) & ~(~m & (sat > 70)) & ~guard
        sea = quilt(h, w, sea_src(px), 460, 300); sea *= (0.86 + 0.22 * noise(h, w, px * 4, 3))[..., None]
        dist = ndi.distance_transform_edt(m) / px  # tiles out from the shore: pale shallows, then foam lines
        sea += (np.array([70, 60, 30], np.float32) * np.exp(-dist * 1.6)[..., None])
        wob = dist + 0.10 * (noise(h, w, px * 0.35, 8) - 0.5)
        foam = np.clip(1 - np.abs(wob - 0.09) / 0.09, 0, 1) + 0.55 * np.clip(1 - np.abs(wob - 0.42) / 0.05, 0, 1) * (noise(h, w, px * 0.6, 9) > 0.45)
        sea = sea * (1 - 0.85 * foam[..., None]) + np.array([244, 250, 252]) * 0.85 * foam[..., None]
        new, mask = sea, soft(m, 1.6)
    elif name in ("sunmarch", "garden"):
        m = from_border(ndi.binary_opening(ndi.gaussian_filter(lum, 5) < 138, iterations=6) & (ndi.gaussian_filter(sat, 5) < 60)); m = ndi.binary_dilation(ndi.binary_closing(m, iterations=8), iterations=9)
        new, mask = dunes(h, w, (247, 205, 128), (226, 166, 88), (170, 108, 58), 21, px), soft(m, 7)
    elif name == "icegorge":
        m = from_border(ndi.binary_opening((ndi.gaussian_filter(lum, 4) < 140) & (ndi.gaussian_filter(sat, 4) < 45), iterations=4)); m = ndi.binary_dilation(m, iterations=5)
        t = np.clip((lum - 35) / 85, 0, 1)[..., None]; new = np.array([38, 92, 142]) * (1 - t) + np.array([176, 222, 240]) * t; new = new * (0.82 + 0.3 * noise(h, w, px * 3, 4))[..., None]; mask = soft(m, 2.5)
    elif name in ("spirecamp", "gloam"):
        keep = up(np.isin(k, ["exit", "path", "bridge"]), h, w); edge = np.zeros(k.shape, bool); edge[: ap + 1] = edge[-ap - 1:] = True
        if name == "spirecamp": edge[:, : ap + 1] = edge[:, -ap - 1:] = True
        edge &= k == "stonewall" if name == "spirecamp" else np.isin(k, ["stonewall"])
        d = np.where(up(edge, h, w), ndi.distance_transform_edt(up(edge, h, w)), -ndi.distance_transform_edt(~up(edge, h, w))) / px
        m = (d + 0.7 * (noise(h, w, px * 1.1, 6) - 0.35) > 0) & ~ndi.binary_dilation(keep, iterations=int(px * 0.1))
        m |= up(edge, h, w) & ~keep; m &= ~ndi.binary_dilation(ndi.binary_opening((a[..., 0] - a[..., 2] > 22) & (a[..., 0] > a[..., 1]), iterations=4), iterations=9)  # right up to the path's edge, but never over a tent's roof
        new, mask = dunes(h, w, (122, 123, 130), (104, 105, 112), (84, 85, 93), 33, px), soft(m, 5)
    elif name in ("spiretop", "sunken"):
        out = np.ones(k.shape, bool); out[ap:-ap, ap:-ap] = False; out &= k != "exit"; m = up(out, h, w)
        if name == "spiretop":
            c = Image.open(f"{P}/skyreef/ground.webp").convert("RGB"); c = np.asarray(c, np.float32); s = quilt(h, w, [c[: int(c.shape[0] * 0.2)], c[int(c.shape[0] * 0.86):]], 330, 210)
            g = s.mean(2, keepdims=True); new = (g - 105) * np.array([0.86, 0.88, 0.98]) * (0.7 + 0.5 * noise(h, w, px * 3, 7))[..., None]
        else: new = quilt(h, w, sea_src(px), 420, 270) * np.array([0.34, 0.50, 0.55])
        d = ndi.distance_transform_edt(m) / px; new = new * (1 - 0.45 * np.exp(-d * 3))[..., None]; mask = soft(m, 2)
    res = np.clip(a * (1 - mask) + new * mask, 0, 255).astype(np.uint8)
    dst = f"{OUT}/{name}.webp" if OUT else f"{P}/{name}/ground.webp"
    Image.fromarray(res).save(dst, "WEBP", quality=88, method=5); print(name, f"{mask.mean():.0%} repainted", os.path.getsize(dst) // 1024, "KB", flush=True)

if __name__ == "__main__":
    for n in sys.argv[1:] or ["lighthouse", "sunmarch", "garden", "icegorge", "spirecamp", "gloam", "spiretop", "sunken"]: paint(n)
