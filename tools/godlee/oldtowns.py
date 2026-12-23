"""Mends to the two oldest town paintings, Puddlebrook (stallgoods.py calls lane()) and Greyford: the ways out show, and Greyford's houses lose the pale edge
they were cut out with. Greyford's untouched painting is kept in ~/code/god-lee-private/art/city-backup/greyvillage.
    <venv>/python tools/godlee/oldtowns.py"""
import glob, json, os, shutil, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
from scipy import ndimage as ndi


def lane(im, K, pts, w, src, seed=3):
    """A lane w tiles wide through these points (tiles), of the sand at src (a box in pixels), with a wandering inked edge like the painted ones. Returns its mask."""
    H, W = im.height, im.width; r = np.random.default_rng(seed); x0, x1 = (int(max(0, min(p[0] for p in pts) - w) * K), int(min(W, (max(p[0] for p in pts) + w) * K))); y0, y1 = (int(max(0, min(p[1] for p in pts) - w) * K), int(min(H, (max(p[1] for p in pts) + w) * K)))
    yy, xx = np.mgrid[y0:y1, x0:x1].astype(np.float32) / K; d = np.full(yy.shape, 99, np.float32)
    for (ax, ay), (bx, by) in zip(pts, pts[1:]): t = np.clip(((xx - ax) * (bx - ax) + (yy - ay) * (by - ay)) / max(1e-6, (bx - ax) ** 2 + (by - ay) ** 2), 0, 1); d = np.minimum(d, np.hypot(xx - ax - t * (bx - ax), yy - ay - t * (by - ay)))
    n = lambda s: (lambda v: v / v.std())(ndi.gaussian_filter(r.standard_normal(d.shape), s * K)); d = w / 2 - d + n(.22) * .07 + n(.05) * .022; m = np.clip(d * K / 2.5 + .5, 0, 1); rim = np.clip(1 - np.abs(d + .015) * K / 3.2, 0, 1) * .75
    s = np.asarray(im.crop(src).convert("RGB")); t = np.concatenate([s, s[:, ::-1]], 1); t = np.concatenate([t, t[::-1]], 0); t = np.tile(t, (d.shape[0] // t.shape[0] + 1, d.shape[1] // t.shape[1] + 1, 1))[: d.shape[0], : d.shape[1]].astype(np.float32)
    a = np.asarray(im.crop((x0, y0, x1, y1)).convert("RGB")).astype(np.float32); was = (a[..., 0] > 175) & (a[..., 0] - a[..., 2] > 45) & (a[..., 1] > 130) & (a[..., 0] > a[..., 1] + 14); rim = rim * ~ndi.binary_dilation(was, iterations=8)  # no edge where it meets the old path
    a = a * (1 - m[..., None]) + t * (1 - .12 * np.clip(1 - d / .22, 0, 1))[..., None] * m[..., None]; a = a * (1 - rim[..., None]) + np.array([44, 54, 26]) * rim[..., None]; im.paste(Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)), (x0, y0))
    M = Image.new("L", im.size, 0); M.paste(Image.fromarray((np.clip(d * K / 2.5 + 1.8, 0, 1) * 255).astype(np.uint8)), (x0, y0)); return M


def inkrim(q):  # the pale edge left by the cutting-out, as an inked line instead
    a = np.asarray(q).astype(np.float32); solid = np.pad(a[..., 3], 1) > 60; solid[0] = solid[1]; near = (ndi.distance_transform_edt(solid)[1:-1, 1:-1] < 5); rgb = a[..., :3]; pale = near & (rgb.min(-1) > 175) & (np.ptp(rgb, -1) < 60)
    k = np.clip(ndi.gaussian_filter(pale.astype(np.float32), 1.2) * 1.6, 0, 1)[..., None]; return Image.fromarray(np.dstack([rgb * (1 - k) + np.array([58, 50, 42]) * k, a[..., 3]]).clip(0, 255).astype(np.uint8), "RGBA")


SLAB = {"front0.webp": [(340, 566), (392, 553), (430, 566), (480, 584), (520, 606), (552, 628), (568, 642), (340, 642)], "front3.webp": [(1955, 1602), (2004, 1592), (2040, 1608), (2090, 1630), (2130, 1655), (2142, 1670), (1955, 1670)]}  # the corner of grey ground two of the houses came with, in the painting's pixels


def tiled(im, src):  # a whole picture of the sand at src
    s = np.asarray(im.crop(src).convert("RGB")); t = np.concatenate([s, s[:, ::-1]], 1); t = np.concatenate([t, t[::-1]], 0); return Image.fromarray(np.tile(t, (im.height // t.shape[0] + 1, im.width // t.shape[1] + 1, 1))[: im.height, : im.width]).convert(im.mode)


def greyford():
    D, KEEP, K = "public-godlee/painted/greyvillage/", os.path.expanduser("~/code/god-lee-private/art/city-backup/greyvillage/"), 128
    if not os.path.exists(KEEP): shutil.copytree(D, KEEP)
    im = Image.open(KEEP + "ground.webp").convert("RGB"); sand = (800, 930, 1340, 1015)
    fronts = json.load(open(KEEP + "fronts.json")); at = lambda f: (round(f["x"] * K), round(f["y"] * K)); slab = {}
    for f in fronts:
        q = Image.open(KEEP + f["f"]); x, y = at(f); m = slab[f["f"]] = Image.new("L", q.size, 0)
        if f["f"] in SLAB: ImageDraw.Draw(m).polygon([(px - x, py - y) for px, py in SLAB[f["f"]]], fill=255); im.paste(im.crop((x + 60, y + 90, x + 60 + q.width, y + 90 + q.height)), (x, y), m.filter(ImageFilter.MaxFilter(7)))
    for pts, w in (([(11.95, -1), (12.1, 1.4), (11.9, 3.4), (12.0, 5.6)], 1.7), ([(6.5, 4.9), (6.4, 6), (6.6, 7.2)], .8), ([(18.5, 4.9), (18.6, 6), (18.4, 7.4)], .8), ([(12.1, 12.7), (9.6, 13.35), (7.5, 13.3), (6.4, 12.95)], .85), ([(12.4, 12.7), (14.6, 13.3), (17, 13.3), (18.4, 12.95)], .85)): lane(im, K, pts, w, sand)  # out to the north, and up to each front door
    im = im.convert("RGBA")
    m = Image.new("L", im.size, 0); ImageDraw.Draw(m).ellipse((1356, 810, 1604, 1062), fill=255); im.paste(tiled(im, sand), (0, 0), m.filter(ImageFilter.GaussianBlur(9)))  # the painted well, with a doll's house on its rim, gives way to greywell
    import cityart as A, oldart; T = []  # (picture, x, y, when): one sheet, so that the needle can break
    for f in fronts:
        if f["f"] == "front4.webp": continue
        q = inkrim(Image.open(KEEP + f["f"]).convert("RGBA")); q.paste((0, 0, 0, 0), (0, 0), slab[f["f"]]); im.alpha_composite(q, at(f)); T.append((q, *at(f), dict(base=f["base"])))
    for pic, x, foot, w, e in (("greywell:needle", 10.55, 7.95, 1.9, dict(until="glNeedle")), ("greywell:broken", 10.55, 7.95, 1.9, dict(when="glNeedle")), ("swing", 13.55, 12.95, 1.9, {})): q = A.picture("made/" + pic); q = q.resize((round(w * K), round(q.height * w * K / q.width)), Image.LANCZOS); T.append((q, round(x * K), round(foot * K) - q.height, dict(e, base=foot - .2)))
    sheet = Image.new("RGBA", (sum(t[0].width + 2 for t in T), max(t[0].height for t in T)), (0, 0, 0, 0)); X = 0; F = []
    for q, x, y, e in T: sheet.paste(q, (X, 0)); F.append(dict(r=[X, 0, q.width, q.height], x=round(x / K, 3), y=round(y / K, 3), k=1 / K, **e)); X += q.width + 2
    sheet.save(D + "sheet.webp", quality=88, method=6); [os.remove(p) for p in glob.glob(D + "front*")]
    idx = json.load(open("public-godlee/painted/index.json")); idx["gl-greyvillage"].update(sheet="sheet.webp", fronts=F); json.dump(idx, open("public-godlee/painted/index.json", "w"), indent=1)
    im.convert("RGB").save(D + "ground.webp", quality=84, method=6); print(sheet.size, os.path.getsize(D + "sheet.webp") // 1024, "KB"); print("greyford", os.path.getsize(D + "ground.webp") // 1024, "KB")


if __name__ == "__main__": sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); greyford()
