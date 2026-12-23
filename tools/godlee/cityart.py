"""Pictures for the cities and towns (tools/godlee/cities.py lays them out, tools/godlee/collage.py paints them).

  cut(spec)      a building or stall cut-out, changed so no two are the same: "cloudspire/cut_house1|wall=e8c890,hue=40,storey=1,flip=1"
                   wall  tints the pale walls     hue  turns the painted red bands, doors and awnings (degrees)
                   slate turns orange tiles this colour; roof  tints the top third      storey  adds a floor       flip  mirrors it
  made(name)     things painted here in code: sky-boats, washing lines, dye vats, shrines, lanterns, bunting...
  under(...)     what lies on the ground: cliff faces under the land's edge, stair treads, lower terraces in shade
  people(...)    townsfolk: existing painted figures in new clothes

See them: <venv>/python tools/godlee/cityart.py sheet.jpg [spec ...]
"""
import json, math, os, sys
import numpy as np
from functools import lru_cache
from PIL import Image, ImageDraw, ImageFilter, ImageOps
from scipy import ndimage as ndi

PROPS = os.environ.get("GODLEE_PROPS") or os.path.join(os.path.dirname(os.path.abspath(__file__)), "props", "")  # in the repo (Mathew 2026-12-22), so anyone can paint; the copies elsewhere are older and still have white paper on them
# floors that can be repeated to make a building taller (from, to: shares of its height)
STOREY = {"cloudspire/cut_house3": (.505, .68), "clanghammer/millhouse": (.56, .74), "frostmoor/storehouse": (.545, .70)}


PATCHES = {"puddlebrook/fishmarket": [(.80, 0, .96, .24), (0, .10, .30, .50), (.04, .78, .30, 1), (.84, .74, 1, .9)], "puddlebrook/watermill": [(0, .42, .1, .6), (0, .78, .30, .97), (.5, .8, .95, 1)], "tidewhistle/belltower": [(.08, .365, .21, .44)],
           "tidewhistle/house_a": [(.955, .5, 1, .62), (.09, .1, .16, .16)], "tidewhistle/house_b": [(.905, .66, 1, .83), (.925, .28, 1, .5)], "tidewhistle/house_c": [(.80, .395, .90, .60), (.90, .30, 1, .42)], "lighthouse/keeper_cottage": [(.895, .29, .96, .50)]}
SLABS = {"lighthouse/keeper_cottage": [(0, .84, .25, 1)]}  # a corner of blue ground left on
# where the roof is, as shares of the picture, for the ones whose eaves slope
ROOFS = {"tidewhistle/reefhut": [(.02, .29), (.59, .10), (.64, .08), (.985, .24), (.985, .29), (.74, .335), (.5, .335), (.345, .39), (.15, .345), (.02, .31)],
         "tidewhistle/house_c": [(.0, .31), (.27, .25), (.29, .185), (.66, .15), (.70, .15), (.88, .25), (.98, .29), (.98, .315), (.5, .365), (.31, .4), (.0, .33)]}


def _hex(h): return np.array([int(h[i:i + 2], 16) for i in (0, 2, 4)], np.float32)


def _hue(rgb, deg):
    """Turns the hue of an HxWx3 float picture, keeping its light and shade."""
    a = math.radians(deg); c, s = math.cos(a), math.sin(a); t = (1 - c) / 3; q = s / math.sqrt(3)
    m = np.array([[c + t, t - q, t + q], [t + q, c + t, t - q], [t - q, t + q, c + t]], np.float32)
    return np.clip(rgb @ m.T, 0, 255)


@lru_cache(None)
def cut(spec):
    name, _, opts = spec.partition("|"); o = dict(p.split("=") for p in opts.split(",") if p)
    a = np.array(Image.open(PROPS + name + ".png").convert("RGBA")).astype(np.float32)
    if name.startswith("init/"):  # painted on white: take the white round it away
        lab, _ = ndi.label(a[..., :3].min(-1) > 238); a[..., 3] = np.where(lab == lab[0, 0], 0, 255)
        a[..., 3] = ndi.gaussian_filter(ndi.binary_erosion(a[..., 3] > 0, iterations=2).astype(np.float32) * 255, .8)
    for x0, y0, x1, y1 in PATCHES.get(name, ()):  # scraps of white paper the cutting-out missed
        H, W = a.shape[:2]; b = a[int(y0 * H):int(y1 * H), int(x0 * W):int(x1 * W)]; m = (b[..., :3].min(-1) > 196) & (np.ptp(b[..., :3], axis=-1) < 26); b[..., 3][ndi.binary_dilation(m, iterations=2)] = 0
    for x0, y0, x1, y1 in SLABS.get(name, ()):
        H, W = a.shape[:2]; b = a[int(y0 * H):int(y1 * H), int(x0 * W):int(x1 * W)]; m = b[..., 2] > b[..., 0] + 8; b[..., 3][ndi.binary_dilation(m, iterations=2)] = 0
    if name in ("tidewhistle/belltower", "puddlebrook/watermill"): a[: int(a.shape[0] * .065)] = 0  # just the dome; the mill without scraps of its flag
    if name == "puddlebrook/salthut": H, W = a.shape[:2]; a[: int(H * .229), int(W * .75): int(W * .815)] = 0  # a rope going up from its chimney into empty air
    if name == "tidewhistle/belltower":  # planks behind the bell, where a scrap was cut away
        H, W = a.shape[:2]; y0, y1, x0, x1 = int(.355 * H), int(.45 * H), int(.09 * W), int(.215 * W); b = a[y0:y1, x0:x1]; g = b[..., :3]; odd = (b[..., 3] < 250) | (g[..., 1] > g[..., 0] - 22) & (g.max(-1) > 60)
        m = ndi.binary_dilation(odd, iterations=4); wood = np.array([np.median(r[~k], 0) if (~k).sum() > 4 else (0, 0, 0) for r, k in zip(g, m)]); wood[wood.sum(-1) < 30] = (116, 72, 44); b[m, :3] = np.broadcast_to(wood[:, None], g.shape)[m]; b[m, 3] = 255
    if name in ("lighthouse/keeper_cottage", "gloam/house"):  # scraps of its old background, under the right eave and along its left foot
        H, W = a.shape[:2]; yy, xx = np.mgrid[0:H, 0:W]; low, blue = a[..., :3].min(-1), a[..., 2] - a[..., 0]
        lab, n = ndi.label((low > 214) & (xx > W * .84) & (yy > H * .2) & (yy < H * .48)); big = [i for i in range(1, n + 1) if (lab == i).sum() > 40]
        bad = np.isin(lab, big) | ((blue > 12) & (yy > H * .74) & (xx < W * .4)) if name[0] == "l" else np.isin(lab, big)
        a[..., 3][ndi.binary_dilation(bad, iterations=3)] = 0
    # scraps of white left between a building and its flags and ropes
    lab, n = ndi.label((a[..., :3].min(-1) > 236) & (a[..., 3] > 0)); edge = ndi.binary_dilation(a[..., 3] < 40, iterations=3)
    sizes = ndi.sum(np.ones_like(lab), lab, range(1, n + 1)) if n else []; touch = set(np.unique(lab[edge])) - {0}
    for i in touch:
        if 60 < sizes[i - 1] < a.shape[0] * a.shape[1] * .02: a[..., 3][ndi.binary_dilation(lab == i, iterations=2)] = 0
    if o.get("storey"):
        t, b = (int(a.shape[0] * k) for k in STOREY[name]); a = np.concatenate([a[:b], a[t:b], a[b:]])
    ys, xs = np.nonzero(a[..., 3] > 128); a = a[ys.min():ys.max() + 1, xs.min():xs.max() + 1]
    rgb = a[..., :3]; mx, mn = rgb.max(-1), rgb.min(-1); sat = (mx - mn) / np.maximum(mx, 1); h = a.shape[0]
    pale = (np.clip((.34 - sat) / .12, 0, 1) * np.clip((mx - 110) / 50, 0, 1))[..., None]
    top = (np.arange(h) < h * .30)[:, None, None]
    if "hue" in o:  # the reds of bands, beams and doors, and all of a stall's awning; bare wood stays wood
        r, g, b = rgb[..., 0], rgb[..., 1], rgb[..., 2]; red = np.clip((r - np.maximum(g, b) - 28) / 30, 0, 1) * np.clip((g - b < (r - b) * .30) * 1.0, 0, 1)
        if "stall" in name: red = np.maximum(red, np.arange(h)[:, None] < h * .30)
        red = ndi.gaussian_filter(red * np.clip((sat - .35) / .15, 0, 1), .8)[..., None]; rgb = rgb + (_hue(rgb, float(o["hue"])) - rgb) * red
    if "wall" in o: rgb = np.where(top & (name.startswith("cloudspire/cut_h") or name == "init/init_wide"), rgb, rgb * (1 - pale) + rgb * _hex(o["wall"]) / 235 * pale)
    if "slate" in o: r, g, b = rgb[..., 0], rgb[..., 1], rgb[..., 2]; k = np.clip((sat - .45) / .15, 0, 1) * (r - b > 60) * ((np.arange(h) < h * .60)[:, None] | (r > 200) & (np.arange(h) < h * .82)[:, None]); k = ndi.gaussian_filter(k.astype(np.float32), .8)[..., None]; rgb = rgb * (1 - k) + rgb.max(-1, keepdims=True) * _hex(o["slate"]) / 200 * k  # orange roof tiles become slates of this colour
    if name == "clanghammer/enginehall": yy, xx = np.mgrid[0:a.shape[0], 0:a.shape[1]]; a[..., 3][ndi.binary_dilation((a[..., 2] - a[..., 0] > 10) & (yy > a.shape[0] * .6) & (xx < a.shape[1] * .16), iterations=2)] = 0  # a sliver of its old background
    if "roof" in o and name in ROOFS:
        k = Image.new("L", (a.shape[1], h), 0); ImageDraw.Draw(k).polygon([(x * a.shape[1], y * h) for x, y in ROOFS[name]], fill=255); k = (np.asarray(k.filter(ImageFilter.GaussianBlur(5))) / 255)[..., None]; rgb = rgb * (1 - k) + rgb * _hex(o["roof"]) / 190 * k
    elif "roof" in o and ("snow" in o or not name.startswith(("gloam/", "clanghammer/brickhouse", "greyford/farmhouse", "lighthouse/keeper"))): k = np.clip((.46 - np.arange(h) / h) / .20, 0, 1)[:, None, None]; rgb = rgb * (1 - k) + rgb * _hex(o["roof"]) / 190 * k  # fades out down the eaves: a hard edge would show as a line
    if "snow" in o:  # winter: the grass and flowers round its foot are under snow
        r, g, b = rgb[..., 0], rgb[..., 1], rgb[..., 2]; k = ((g > b * 1.18) & (g > r * .93) & (sat > .22) & ((np.arange(h) > h * .62)[:, None])).astype(np.float32); k = np.clip(ndi.gaussian_filter(ndi.binary_dilation(k > 0, iterations=3).astype(np.float32), 1.5), 0, 1)[..., None]
        v = 205 + 45 * np.clip(rgb.mean(-1, keepdims=True) / 150, 0, 1); rgb = rgb * (1 - k) + v * np.array([.96, .98, 1.0]) * k
    a[..., :3] = np.clip(rgb, 0, 255)
    im = Image.fromarray(a.astype(np.uint8), "RGBA")
    return ImageOps.mirror(im) if o.get("flip") else im


# ---------------------------------------------------------------- things painted here
SS = 3; U = 96  # drawn three times too big, then shrunk; U: pixels to a tile
INK = (62, 38, 24, 255)
MADE = {}
def thing(w, h):
    """A drawing w x h tiles: fn(im, d, k) draws with k pixels to a tile."""
    def deco(fn): MADE[fn.__name__] = (w, h, fn); return fn
    return deco


def own(name):
    """A thing only one place has: its city_<id>.py may have art(A), which adds drawings to MADE."""
    import glob, importlib; here = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [here] * (here not in sys.path)
    for p in sorted(glob.glob(os.path.join(here, "city_*.py"))): getattr(importlib.import_module(os.path.basename(p)[:-3]), "art", lambda A: None)(sys.modules[__name__])
    if name not in MADE: sys.modules.setdefault("cityart", sys.modules[__name__]); import townart  # noqa: F401  the medium towns' own things
    if name not in MADE: import oldart, hqart  # noqa: F401  the older houses' and the lighthouse's
    return MADE[name]


@lru_cache(None)
def made(spec):
    name, _, arg = spec.partition(":"); w, h, fn = (MADE.get(name) or own(name)); k = U * SS
    im = Image.new("RGBA", (int(w * k), int(h * k)), (0, 0, 0, 0)); fn(im, ImageDraw.Draw(im), k, *([arg] if arg else []))
    im = im.resize((int(w * U), int(h * U)), Image.LANCZOS); a = np.asarray(im).astype(np.float32).copy()
    r = np.random.default_rng(sum(map(ord, spec)))  # a painted grain
    g = ndi.gaussian_filter(r.standard_normal(a.shape[:2]), 1.6) * 26 + ndi.gaussian_filter(r.standard_normal(a.shape[:2]), 7) * 60
    a[..., :3] = np.clip(a[..., :3] + g[..., None], 0, 255)
    return Image.fromarray(a.astype(np.uint8), "RGBA")


def shade(im, box, col, fn, dark=.55, lite=1.25, line=4):
    """Fills a shape (fn draws it in white on a mask) with a colour lit from the top left, edged in ink."""
    m = Image.new("L", im.size, 0); fn(ImageDraw.Draw(m)); x0, y0, x1, y1 = (int(v) for v in box)
    x0, y0, x1, y1 = max(0, x0), max(0, y0), min(im.width, x1), min(im.height, y1)
    yy, xx = np.mgrid[0:y1 - y0, 0:x1 - x0].astype(np.float32); t = (xx / max(1, x1 - x0) * .45 + yy / max(1, y1 - y0) * .55)[..., None]
    g = np.clip(np.array(col[:3], np.float32) * (lite + (dark - lite) * t), 0, 255)
    lay = Image.fromarray(g.astype(np.uint8)); mk = m.crop((x0, y0, x1, y1))
    ink = mk.filter(ImageFilter.MaxFilter(line * 2 + 1))
    im.paste(INK, (x0, y0), ink); im.paste(lay, (x0, y0), mk)


CLOTH = [(196, 62, 48), (58, 104, 164), (232, 178, 58), (74, 132, 84), (238, 232, 218), (150, 74, 130), (226, 126, 62)]
FLAGS = [(58, 104, 178), (240, 238, 230), (206, 56, 48), (66, 142, 78), (238, 198, 62)]  # blue, white, red, green, yellow: sky, air, fire, water, earth
def blur(a, s):
    """A wide blur, worked out on a small copy (the same to the eye, and many times quicker on a city-sized picture)."""
    f = max(1, int(s // 5))
    if f == 1: return ndi.gaussian_filter(a, s)
    h, w = a.shape[:2]; im = Image.fromarray(a.astype(np.float32)).resize((max(1, w // f), max(1, h // f)), Image.BOX)
    return np.asarray(Image.fromarray(ndi.gaussian_filter(np.asarray(im), s / f)).resize((w, h), Image.BICUBIC))


def rgbof(col): return tuple(int(col[i:i + 2], 16) for i in (0, 2, 4))


def rope(d, k, x0, y0, x1, y1, sag, n=24):
    p = [(x0 + (x1 - x0) * i / n, y0 + (y1 - y0) * i / n + math.sin(i / n * math.pi) * sag) for i in range(n + 1)]
    d.line(p, fill=(74, 52, 34, 255), width=int(k * .035)); return p


@thing(5, 1.9)
def washing(im, d, k, seed="1"):
    r = np.random.default_rng(int(seed)); p = rope(d, k, 0, k * .15, 5 * k, k * .15, k * .28)
    x = .25
    while x < 4.5:
        w, h = r.uniform(.42, .8), r.uniform(.5, 1.05); c = CLOTH[r.integers(len(CLOTH))]; i = int(x / 5 * 24); y = p[i][1] / k; X = x * k
        kind = r.integers(3)
        if kind == 0:  # a shirt
            pts = [(X, y * k), (X + w * k, y * k), (X + (w + .16) * k, (y + .3) * k), (X + w * k, (y + .36) * k), (X + w * .94 * k, (y + h * .8) * k), (X + w * .06 * k, (y + h * .8) * k), (X, (y + .36) * k), (X - .16 * k, (y + .3) * k)]
        elif kind == 1: pts = [(X, y * k), (X + w * k, y * k), (X + w * .98 * k, (y + h) * k), (X + w * .5 * k, (y + h * .93) * k), (X + w * .02 * k, (y + h) * k)]
        else: pts = [(X + w * .1 * k, y * k), (X + w * .7 * k, y * k), (X + w * .75 * k, (y + h) * k), (X + w * .46 * k, (y + h) * k), (X + w * .4 * k, (y + h * .4) * k), (X + w * .34 * k, (y + h) * k), (X + w * .05 * k, (y + h) * k)]
        xs, ys = [q[0] for q in pts], [q[1] for q in pts]; shade(im, (min(xs) - 9, min(ys) - 9, max(xs) + 9, max(ys) + 9), c, lambda m: m.polygon(pts, fill=255), .72, 1.12)
        for px in (X + w * .12 * k, X + w * .8 * k): ImageDraw.Draw(im).rectangle((px, y * k - 14, px + 9, y * k + 16), fill=(196, 150, 92))
        x += w + r.uniform(.14, .4)


@thing(5, 1.0)
def bunting(im, d, k, _="1"):
    p = rope(d, k, 0, k * .08, 5 * k, k * .08, k * .34)
    for i in range(1, 24):
        x, y = p[i]; c = FLAGS[i % 5]; shade(im, (x - 26, y - 6, x + 30, y + k * .3), c, lambda m: m.rectangle((x - 20, y, x + 20, y + k * .24), fill=255), .75, 1.1, 2)


@thing(2, 1.7)
def vat(im, d, k, col="c03a30"):
    c = rgbof(col)
    shade(im, (.05 * k, .45 * k, 1.95 * k, 1.65 * k), (150, 134, 116), lambda m: (m.ellipse((.1 * k, .75 * k, 1.9 * k, 1.6 * k), fill=255), m.rectangle((.1 * k, .62 * k, 1.9 * k, 1.18 * k), fill=255)))
    d = ImageDraw.Draw(im)
    for y in (.86, 1.08, 1.3): d.arc((.1 * k, (y - .42) * k, 1.9 * k, (y + .26) * k), 12, 168, fill=(92, 78, 64), width=6)
    shade(im, (.05 * k, .15 * k, 1.95 * k, 1.05 * k), (188, 172, 150), lambda m: m.ellipse((.1 * k, .2 * k, 1.9 * k, 1.0 * k), fill=255))
    shade(im, (.2 * k, .25 * k, 1.8 * k, .95 * k), c, lambda m: m.ellipse((.26 * k, .3 * k, 1.74 * k, .92 * k), fill=255), .75, 1.35)
    d = ImageDraw.Draw(im)
    for x, y, r in [(.6, .52, .2), (1.2, .64, .26), (.95, .45, .12)]: d.arc((x * k - r * k, y * k - r * k * .4, x * k + r * k, y * k + r * k * .4), 190, 350, fill=tuple(min(255, v + 60) for v in c), width=7)
    d.line((1.2 * k, .62 * k, 1.75 * k, .02 * k), fill=(120, 82, 48), width=22)


@thing(6, 5.2)
def skyboat(im, d, k, col="b8402e"):
    c = rgbof(col); pale = (240, 226, 196)
    for x0, x1 in ((1.0, 1.5), (2.2, 2.4), (3.8, 3.6), (5.0, 4.5)): d.line((x0 * k, 2.2 * k, x1 * k, 3.9 * k), fill=(86, 62, 40), width=9)
    shade(im, (.1 * k, 0, 5.9 * k, 2.9 * k), c, lambda m: m.ellipse((.15 * k, .08 * k, 5.85 * k, 2.8 * k), fill=255), .5, 1.35, 6)
    for i in (-3, -1, 1, 3):  # sewn panels, every other one pale
        cx = 3 * k; w0, w1 = (abs(i) * .82 - .36) * k, min(2.8, abs(i) * .82 + .36) * k; s = 1 if i > 0 else -1; lens = Image.new("L", im.size, 0)
        pts = [(cx + s * w1 * math.sin(j / 40 * math.pi), (1.44 - 1.34 * math.cos(j / 40 * math.pi)) * k) for j in range(41)] + [(cx + s * w0 * math.sin(j / 40 * math.pi), (1.44 - 1.34 * math.cos(j / 40 * math.pi)) * k) for j in range(40, -1, -1)]
        ImageDraw.Draw(lens).polygon(pts, fill=255); lum = np.asarray(im)[..., :3].astype(np.float32).mean(-1, keepdims=True) / np.mean(c)
        im.paste(Image.fromarray(np.clip(np.array(pale) * np.clip(lum, .45, 1.08), 0, 255).astype(np.uint8)), (0, 0), lens)
    hull = [(.75 * k, 3.75 * k), (5.45 * k, 3.75 * k), (5.0 * k, 4.75 * k), (4.4 * k, 5.05 * k), (1.7 * k, 5.05 * k), (1.1 * k, 4.75 * k)]
    shade(im, (.6 * k, 3.6 * k, 5.6 * k, 5.15 * k), (164, 110, 62), lambda m: m.polygon(hull, fill=255), .55, 1.2, 6); d = ImageDraw.Draw(im)
    for y in (4.05, 4.36, 4.68): d.line(((.75 + (y - 3.75) * .35) * k, y * k, (5.45 - (y - 3.75) * .45) * k, y * k), fill=(98, 62, 34), width=6)
    shade(im, (.5 * k, 3.55 * k, 5.7 * k, 3.95 * k), (194, 142, 82), lambda m: m.rounded_rectangle((.6 * k, 3.62 * k, 5.6 * k, 3.86 * k), 20, fill=255), .7, 1.2)
    d = ImageDraw.Draw(im)
    for i in range(9): x = (1.1 + i * .46) * k; d.polygon([(x, 3.86 * k), (x + .34 * k, 3.86 * k), (x + .17 * k, 4.12 * k)], fill=FLAGS[i % 5])
    shade(im, (5.2 * k, 3.9 * k, 6 * k, 5 * k), (206, 158, 74), lambda m: m.ellipse((5.36 * k, 4.0 * k, 5.6 * k, 4.8 * k), fill=255), .6, 1.3)


@thing(3, 4)
def chorten(im, d, k, _="1"):  # a little white shrine
    w = (236, 230, 216)
    shade(im, (0, 3.1 * k, 3 * k, 4 * k), w, lambda m: m.rectangle((.15 * k, 3.35 * k, 2.85 * k, 3.95 * k), fill=255), .72, 1.05)
    shade(im, (0, 2.6 * k, 3 * k, 3.5 * k), w, lambda m: m.rectangle((.45 * k, 2.8 * k, 2.55 * k, 3.36 * k), fill=255), .72, 1.05)
    ImageDraw.Draw(im).rectangle((.45 * k, 2.95 * k, 2.55 * k, 3.1 * k), fill=(168, 56, 42))
    shade(im, (.5 * k, 1.3 * k, 2.5 * k, 2.9 * k), w, lambda m: m.pieslice((.72 * k, 1.5 * k, 2.28 * k, 4.1 * k), 180, 360, fill=255), .7, 1.06)
    ImageDraw.Draw(im).rounded_rectangle((1.25 * k, 2.1 * k, 1.75 * k, 2.72 * k), 30, fill=(70, 44, 34))
    shade(im, (1.1 * k, 1.2 * k, 1.9 * k, 1.7 * k), w, lambda m: m.rectangle((1.2 * k, 1.32 * k, 1.8 * k, 1.62 * k), fill=255), .75, 1.05)
    shade(im, (1.1 * k, .2 * k, 1.9 * k, 1.4 * k), (214, 164, 62), lambda m: m.polygon([(1.5 * k, .3 * k), (1.75 * k, 1.34 * k), (1.25 * k, 1.34 * k)], fill=255), .6, 1.3)
    shade(im, (1.3 * k, 0, 1.7 * k, .5 * k), (236, 192, 84), lambda m: m.ellipse((1.38 * k, .08 * k, 1.62 * k, .34 * k), fill=255))
    d = ImageDraw.Draw(im)
    for y in (.55, .78, 1.02): d.line(((1.5 - (y - .3) * .24) * k, y * k, (1.5 + (y - .3) * .24) * k, y * k), fill=(140, 92, 34), width=7)


@thing(1, 1.3)
def planter(im, d, k, _="1"):  # a painted pot of marigolds
    shade(im, (.1 * k, .6 * k, .9 * k, 1.28 * k), (178, 84, 56), lambda m: m.polygon([(.18 * k, .7 * k), (.82 * k, .7 * k), (.72 * k, 1.22 * k), (.28 * k, 1.22 * k)], fill=255)); r = np.random.default_rng(3); q = ImageDraw.Draw(im)
    for _i in range(26): x, y, z = r.uniform(.16, .84), r.uniform(.24, .76), r.uniform(.07, .12); q.ellipse(((x - z) * k, (y - z) * k, (x + z) * k, (y + z) * k), fill=(64 + int(r.integers(30)), 122 + int(r.integers(30)), 62), outline=(36, 78, 40), width=3)
    for _i in range(15): x, y, z = r.uniform(.2, .8), r.uniform(.2, .66), .065; q.ellipse(((x - z) * k, (y - z) * k, (x + z) * k, (y + z) * k), fill=((246, 178, 44), (238, 126, 40), (250, 214, 90))[int(r.integers(3))], outline=(168, 88, 24), width=3)


@thing(3, 1.2)
def flowerbed(im, d, k, col="f2a82c"):  # a bed of flowers with a stone edge
    shade(im, (0, .3 * k, 3 * k, 1.2 * k), (168, 158, 144), lambda m: m.rounded_rectangle((.05 * k, .36 * k, 2.95 * k, 1.14 * k), 60, fill=255)); ImageDraw.Draw(im).rounded_rectangle((.16 * k, .46 * k, 2.84 * k, 1.02 * k), 40, fill=(92, 66, 44)); r = np.random.default_rng(5); q = ImageDraw.Draw(im); c = np.array(rgbof(col))
    for y in np.arange(.42, .95, .13):
        for x in np.arange(.28, 2.8, .17): X, Y, z = x + r.uniform(-.05, .05), y + r.uniform(-.05, .05), .1; q.ellipse(((X - z) * k, (Y - z) * k, (X + z) * k, (Y + z) * k), fill=(62 + int(r.integers(30)), 120 + int(r.integers(30)), 60), outline=(36, 78, 40), width=3); z = .066; q.ellipse(((X - z) * k, (Y - z - .05) * k, (X + z) * k, (Y + z - .05) * k), fill=tuple(int(v) for v in np.clip(c * r.uniform(.82, 1.15), 0, 255)), outline=tuple(int(v * .6) for v in c), width=3)


@thing(1, 2)
def lantern(im, d, k, _="1"):
    d.rectangle((.44 * k, .5 * k, .56 * k, 1.95 * k), fill=INK); d.rectangle((.46 * k, .5 * k, .53 * k, 1.93 * k), fill=(132, 88, 52))
    glow = Image.new("RGBA", im.size, (255, 196, 92, 0)); ImageDraw.Draw(glow).ellipse((.08 * k, .08 * k, .92 * k, 1.0 * k), fill=(255, 196, 92, 90)); im.alpha_composite(glow.filter(ImageFilter.GaussianBlur(k * .06)))
    shade(im, (.2 * k, .15 * k, .8 * k, .9 * k), (236, 142, 54), lambda m: m.rounded_rectangle((.28 * k, .26 * k, .72 * k, .8 * k), 26, fill=255), .85, 1.3)
    shade(im, (.1 * k, .05 * k, .9 * k, .4 * k), (120, 42, 34), lambda m: m.polygon([(.5 * k, .1 * k), (.86 * k, .3 * k), (.14 * k, .3 * k)], fill=255))


@thing(2, 1.6)
def spices(im, d, k, _="1"):  # sacks of spice with bright peaks
    for x, y, c in [(.5, .55, (226, 172, 44)), (1.42, .55, (190, 60, 38)), (.95, .5, (120, 138, 62)), (.42, 1.0, (166, 96, 48)), (.98, 1.05, (238, 202, 120)), (1.55, 1.0, (212, 108, 46))]:
        shade(im, ((x - .4) * k, (y - .1) * k, (x + .4) * k, (y + .55) * k), (196, 166, 118), lambda m: m.rounded_rectangle(((x - .3) * k, y * k, (x + .3) * k, (y + .46) * k), 40, fill=255), .6, 1.15)
        shade(im, ((x - .4) * k, (y - .5) * k, (x + .4) * k, (y + .25) * k), c, lambda m: (m.polygon([(x * k, (y - .3) * k), ((x + .26) * k, (y + .06) * k), ((x - .26) * k, (y + .06) * k)], fill=255), m.ellipse(((x - .26) * k, (y - .04) * k, (x + .26) * k, (y + .15) * k), fill=255)), .7, 1.25)


@thing(2, 1.7)
def barrels(im, d, k, _="1"):
    for x, y in ((.55, .55), (1.4, .6), (.95, .95)):
        shade(im, ((x - .45) * k, (y - .5) * k, (x + .45) * k, (y + .72) * k), (156, 104, 58), lambda m: m.rounded_rectangle(((x - .34) * k, (y - .32) * k, (x + .34) * k, (y + .6) * k), 60, fill=255), .5, 1.25)
        q = ImageDraw.Draw(im); [q.line(((x - .34) * k, (y + dy) * k, (x + .34) * k, (y + dy) * k), fill=(88, 84, 84), width=13) for dy in (-.08, .36)]
        shade(im, ((x - .4) * k, (y - .5) * k, (x + .4) * k, (y - .1) * k), (188, 138, 84), lambda m: m.ellipse(((x - .31) * k, (y - .42) * k, (x + .31) * k, (y - .2) * k), fill=255))


@thing(2.4, 2)
def crates(im, d, k, _="1"):
    for x, y, s in ((.6, 1.35, .95), (1.7, 1.4, .9), (1.1, .62, .85)):
        shade(im, ((x - .55) * k, (y - .55) * k, (x + .55) * k, (y + .55) * k), (176, 126, 74), lambda m: m.rectangle(((x - s / 2) * k, (y - s / 2) * k, (x + s / 2) * k, (y + s / 2) * k), fill=255), .6, 1.2)
        q = ImageDraw.Draw(im); b = s / 2 - .07; q.rectangle(((x - b) * k, (y - b) * k, (x + b) * k, (y + b) * k), outline=(104, 66, 36), width=12); q.line(((x - b) * k, (y - b) * k, (x + b) * k, (y + b) * k), fill=(104, 66, 36), width=16)


@thing(3, 4.6)
def crane(im, d, k, _="1"):
    wood = (150, 102, 58)
    for a, b, w in (((.6, 4.4), (1.2, .9), .2), ((1.9, 4.4), (1.3, .9), .2), ((.35, 1.9), (2.8, .3), .17), ((.8, 3.2), (1.7, 3.2), .14)):
        p = [(a[0] * k, a[1] * k), (b[0] * k, b[1] * k)]; d.line(p, fill=INK, width=int((w + .06) * k)); d.line(p, fill=wood, width=int(w * k))
    d.line((2.7 * k, .4 * k, 2.7 * k, 2.4 * k), fill=(74, 52, 34), width=9); shade(im, (.7 * k, 1.1 * k, 1.8 * k, 2.2 * k), (178, 130, 74), lambda m: m.ellipse((.85 * k, 1.25 * k, 1.65 * k, 2.05 * k), fill=255))
    shade(im, (2.2 * k, 2.2 * k, 3 * k, 3.2 * k), (198, 160, 108), lambda m: m.rounded_rectangle((2.38 * k, 2.4 * k, 2.98 * k, 3.05 * k), 40, fill=255))


@thing(2, 1.8)
def board(im, d, k, _="1"):  # a notice board
    for x in (.3, 1.62): d.rectangle((x * k, .3 * k, (x + .12) * k, 1.75 * k), fill=INK)
    shade(im, (.05 * k, .2 * k, 1.95 * k, 1.35 * k), (158, 108, 62), lambda m: m.rectangle((.12 * k, .34 * k, 1.88 * k, 1.28 * k), fill=255)); q = ImageDraw.Draw(im)
    for x, y, w, h, c in ((.26, .46, .42, .5, (244, 236, 214)), (.78, .5, .46, .34, (232, 214, 170)), (1.34, .44, .4, .56, (246, 240, 224)), (.8, .92, .4, .28, (210, 222, 226))):
        q.rectangle((x * k, y * k, (x + w) * k, (y + h) * k), fill=c, outline=(120, 92, 62), width=3); [q.line(((x + .06) * k, (y + .1 + j * .09) * k, (x + w - .06) * k, (y + .1 + j * .09) * k), fill=(120, 104, 84), width=5) for j in range(int((h - .1) / .09))]
        q.ellipse(((x + w / 2) * k - 9, y * k, (x + w / 2) * k + 9, y * k + 18), fill=(200, 56, 44))
    shade(im, (0, 0, 2 * k, .5 * k), (128, 48, 36), lambda m: m.polygon([(1 * k, .06 * k), (1.95 * k, .36 * k), (.05 * k, .36 * k)], fill=255))


@thing(3, 2.2)
def loom(im, d, k, _="1"):
    for x in (.15, 2.7): shade(im, (x * k - 5, .1 * k, (x + .2) * k, 2.15 * k), (140, 94, 54), lambda m: m.rectangle((x * k, .15 * k, (x + .15) * k, 2.1 * k), fill=255))
    for i in range(12): d.rectangle(((.32 + i * .197) * k, .3 * k, (.32 + (i + 1) * .197) * k, 1.8 * k), fill=CLOTH[(i * 3) % 7])
    q = ImageDraw.Draw(im)
    for y in np.arange(.5, 1.8, .22): q.line((.32 * k, y * k, 2.68 * k, y * k), fill=(250, 240, 214), width=5); [q.polygon([((.42 + i * .3) * k, y * k), ((.5 + i * .3) * k, (y + .09) * k), ((.58 + i * .3) * k, y * k)], fill=(120, 34, 34)) for i in range(8)]
    for y in (.15, 1.78): shade(im, (0, (y - .05) * k, 3 * k, (y + .24) * k), (168, 116, 68), lambda m: m.rounded_rectangle((.04 * k, y * k, 2.96 * k, (y + .17) * k), 20, fill=255))


@thing(3, 2.6)
def lotuspond(im, d, k, _="1"):
    shade(im, (0, .3 * k, 3 * k, 2.6 * k), (178, 170, 156), lambda m: m.ellipse((.06 * k, .5 * k, 2.94 * k, 2.5 * k), fill=255)); shade(im, (.2 * k, .6 * k, 2.8 * k, 2.4 * k), (70, 148, 168), lambda m: m.ellipse((.28 * k, .68 * k, 2.72 * k, 2.32 * k), fill=255), .7, 1.3)
    q = ImageDraw.Draw(im)
    for x, y in ((.8, 1.1), (1.5, 1.8), (2.1, 1.2), (1.3, 1.3), (2.0, 1.75)): q.ellipse(((x - .22) * k, (y - .12) * k, (x + .22) * k, (y + .12) * k), fill=(74, 136, 74), outline=(38, 84, 48), width=4)
    for x, y in ((.8, 1.02), (2.1, 1.1), (1.5, 1.7)):
        for a in (-.9, .9, -.45, .45, 0): q.polygon([(x * k, y * k), ((x + math.sin(a) * .17 - .05) * k, (y - math.cos(a) * .16) * k), ((x + math.sin(a) * .21) * k, (y - math.cos(a) * .25) * k), ((x + math.sin(a) * .17 + .05) * k, (y - math.cos(a) * .16) * k)], fill=(240, 150, 178), outline=(178, 84, 120))


@thing(2, 1.5)
def rockgarden(im, d, k, _="1"):
    shade(im, (0, 0, 2 * k, 1.5 * k), (222, 206, 168), lambda m: m.rounded_rectangle((.05 * k, .1 * k, 1.95 * k, 1.45 * k), 40, fill=255), .92, 1.05); q = ImageDraw.Draw(im)
    for i in range(5): q.arc((.12 * k, (.12 + i * .2) * k, 1.88 * k, (.62 + i * .2) * k), 200, 340, fill=(186, 166, 126), width=6)
    for x, y, r in ((.6, .65, .26), (1.35, .9, .2), (1.2, .45, .14)): shade(im, ((x - r) * k - 8, (y - r) * k - 8, (x + r) * k + 8, (y + r) * k), (132, 128, 122), lambda m: m.ellipse(((x - r) * k, (y - r) * k, (x + r) * k, (y + r * .7) * k), fill=255), .6, 1.3)


@thing(4, 2.6)
def cave(im, d, k, _="1"):  # a cave mouth in a cliff: dark inside, stones round the edge
    shade(im, (.1 * k, 0, 3.9 * k, 2.6 * k), (128, 116, 102), lambda m: m.pieslice((.15 * k, .1 * k, 3.85 * k, 5.0 * k), 180, 360, fill=255), .6, 1.15, 5)
    q = ImageDraw.Draw(im)
    for i in range(6): t = i / 5; q.pieslice(((.55 + t * .5) * k, (.5 + t * .35) * k, (3.45 - t * .5) * k, (4.7 - t * .3) * k), 180, 360, fill=tuple(int(v * (1 - t * .75)) for v in (58, 46, 42)))
    r = np.random.default_rng(6)
    for i in range(11): a = math.pi * (1 + i / 10); x, y, z = 2 * k + math.cos(a) * 1.62 * k, 2.5 * k + math.sin(a) * 2.15 * k, r.uniform(.16, .26) * k; shade(im, (x - z, y - z, x + z, y + z), (142, 130, 116), lambda m: m.ellipse((x - z, y - z * .85, x + z, y + z * .85), fill=255), .6, 1.25)


@thing(1, 1)
def chest(im, d, k, _="1"):
    shade(im, (.05 * k, .2 * k, .95 * k, .98 * k), (160, 100, 50), lambda m: m.rounded_rectangle((.12 * k, .26 * k, .88 * k, .92 * k), 40, fill=255), .55, 1.25); q = ImageDraw.Draw(im)
    q.line((.12 * k, .54 * k, .88 * k, .54 * k), fill=INK, width=8); [q.rectangle((x * k, .28 * k, (x + .08) * k, .92 * k), fill=(212, 164, 66)) for x in (.2, .72)]; q.rectangle((.43 * k, .46 * k, .57 * k, .66 * k), fill=(236, 194, 86), outline=INK, width=5)


@thing(3, 1.4)
def carpets(im, d, k, _="1"):
    for i, x in enumerate((.1, .84, 1.58, 2.3)):
        c = CLOTH[(i * 2 + 1) % 7]; shade(im, (x * k - 6, .1 * k, (x + .66) * k, 1.36 * k), c, lambda m: m.rectangle((x * k, .14 * k, (x + .6) * k, 1.3 * k), fill=255), .75, 1.12); q = ImageDraw.Draw(im)
        q.rectangle(((x + .06) * k, .22 * k, (x + .54) * k, 1.22 * k), outline=(244, 226, 178), width=9)
        for y in (.45, .72, .99): q.polygon([((x + .3) * k, (y - .12) * k), ((x + .45) * k, y * k), ((x + .3) * k, (y + .12) * k), ((x + .15) * k, y * k)], fill=(244, 214, 130))


@thing(6, 1.2)
def gatebeam(im, d, k, col="8a2f28"):  # the painted beam over a city gate
    shade(im, (0, .3 * k, 6 * k, 1.0 * k), rgbof(col), lambda m: m.rectangle((.1 * k, .42 * k, 5.9 * k, .88 * k), fill=255), .75, 1.2); shade(im, (0, 0, 6 * k, .5 * k), (206, 158, 74), lambda m: m.polygon([(.35 * k, .08 * k), (5.65 * k, .08 * k), (6 * k, .42 * k), (0, .42 * k)], fill=255), .7, 1.2)
    q = ImageDraw.Draw(im); [q.ellipse(((.35 + i * .48) * k, .54 * k, (.6 + i * .48) * k, .78 * k), fill=FLAGS[i % 5], outline=(250, 226, 160), width=5) for i in range(12)]


# ---- for rooms
@thing(4, 3)
def rug(im, d, k, col="a83a34"):  # a woven rug: lies flat. "a83a34-2": in another pattern (stripes, a round one, little squares)
    col, _, how = col.partition("-"); c = rgbof(col); pale = (238, 214, 160); deepc = tuple(int(v * .55) for v in c)
    if how == "2":
        shade(im, (.05 * k, .05 * k, 3.95 * k, 2.95 * k), c, lambda m: m.ellipse((.2 * k, .15 * k, 3.8 * k, 2.85 * k), fill=255), .88, 1.08, 3); q = ImageDraw.Draw(im)
        for i, r in enumerate((.86, .72, .5, .3)): q.ellipse(((2 - 1.8 * r) * k, (1.5 - 1.35 * r) * k, (2 + 1.8 * r) * k, (1.5 + 1.35 * r) * k), fill=(pale, c, deepc, pale)[i])
        return
    if how in ("1", "3"):
        shade(im, (.1 * k, .1 * k, 3.9 * k, 2.9 * k), c, lambda m: m.rectangle((.2 * k, .2 * k, 3.8 * k, 2.8 * k), fill=255), .88, 1.08, 3); q = ImageDraw.Draw(im)
        if how == "1": [q.rectangle(((.2 + i * .3) * k, .24 * k, (.2 + i * .3 + (.16 if i % 3 else .08)) * k, 2.76 * k), fill=(pale, deepc, (92, 128, 142))[i % 3]) for i in range(1, 12)]
        else: [q.rectangle(((.42 + i * .54) * k, (.42 + j * .56) * k, (.8 + i * .54) * k, (.82 + j * .56) * k), fill=(pale, deepc, (190, 134, 66))[(i + j) % 3]) for i in range(6) for j in range(4)]
        return
    shade(im, (.1 * k, .1 * k, 3.9 * k, 2.9 * k), c, lambda m: m.rectangle((.2 * k, .2 * k, 3.8 * k, 2.8 * k), fill=255), .88, 1.08, 3); q = ImageDraw.Draw(im)
    for x in np.arange(.24, 3.8, .11):
        for y in (.06, 2.82): q.line((x * k, y * k, x * k, (y + .13) * k), fill=pale, width=7)
    q.rectangle((.36 * k, .36 * k, 3.64 * k, 2.64 * k), outline=pale, width=12); q.rectangle((.5 * k, .5 * k, 3.5 * k, 2.5 * k), outline=tuple(int(v * .55) for v in c), width=16)
    for i, r in enumerate((.82, .56, .3)): q.polygon([(2 * k, (1.5 - r) * k), ((2 + r * 1.35) * k, 1.5 * k), (2 * k, (1.5 + r) * k), ((2 - r * 1.35) * k, 1.5 * k)], fill=(pale, tuple(int(v * .55) for v in c), (66, 110, 150))[i])
    for x in (.8, 3.2):
        for y in (.8, 2.2): q.ellipse(((x - .14) * k, (y - .14) * k, (x + .14) * k, (y + .14) * k), fill=pale)


@thing(3, 3.4)
def bell(im, d, k, _="1"):  # a great bronze bell hung in a timber frame
    wood = (138, 92, 54)
    for x in (.12, 2.62): shade(im, (x * k - 8, .3 * k, (x + .3) * k, 3.35 * k), wood, lambda m: m.rectangle((x * k, .4 * k, (x + .24) * k, 3.3 * k), fill=255), .6, 1.2)
    shade(im, (0, .1 * k, 3 * k, .6 * k), wood, lambda m: m.rounded_rectangle((.02 * k, .2 * k, 2.98 * k, .5 * k), 20, fill=255), .7, 1.25)
    body = [(1.5 + sx * w, y) for sx, pts in ((-1, [(.34, .72), (.62, .86), (.74, 1.3), (.8, 2.1), (.98, 2.75)]), (1, [(.98, 2.75), (.8, 2.1), (.74, 1.3), (.62, .86), (.34, .72)])) for w, y in pts]
    shade(im, (1.2 * k, .45 * k, 1.8 * k, .8 * k), (120, 84, 44), lambda m: m.ellipse((1.3 * k, .46 * k, 1.7 * k, .8 * k), fill=255))
    shade(im, (.4 * k, .7 * k, 2.6 * k, 3 * k), (190, 134, 58), lambda m: (m.polygon([(x * k, y * k) for x, y in body], fill=255), m.ellipse((.52 * k, 2.58 * k, 2.48 * k, 2.96 * k), fill=255)), .42, 1.45, 6); q = ImageDraw.Draw(im)
    q.ellipse((.66 * k, 2.68 * k, 2.34 * k, 2.92 * k), fill=(58, 36, 20))
    for y, w in ((1.05, .68), (1.95, .79), (2.4, .88)): q.arc(((1.5 - w) * k, (y - .12) * k, (1.5 + w) * k, (y + .14) * k), 8, 172, fill=(112, 72, 28), width=11)
    for i in range(5): x = 1.08 + i * .21; q.ellipse(((x - .06) * k, 1.48 * k, (x + .06) * k, 1.62 * k), fill=(236, 190, 96), outline=(112, 72, 28), width=4)
    q.line((.95 * k, 1.0 * k, .84 * k, 2.2 * k), fill=(250, 220, 150), width=13)


@thing(3, 2.4)
def altar(im, d, k, _="1"):  # a painted table of butter lamps
    shade(im, (0, 1.1 * k, 3 * k, 2.35 * k), (166, 52, 40), lambda m: m.rectangle((.1 * k, 1.2 * k, 2.9 * k, 2.28 * k), fill=255), .7, 1.15); q = ImageDraw.Draw(im)
    for i in range(4): x = .3 + i * .64; q.rounded_rectangle((x * k, 1.5 * k, (x + .48) * k, 2.1 * k), 18, fill=(214, 164, 66), outline=INK, width=5); q.ellipse(((x + .12) * k, 1.62 * k, (x + .36) * k, 1.98 * k), fill=FLAGS[i])
    shade(im, (0, 1.02 * k, 3 * k, 1.36 * k), (206, 158, 74), lambda m: m.rectangle((.02 * k, 1.1 * k, 2.98 * k, 1.28 * k), fill=255), .8, 1.2)
    for i in range(7):
        x = .32 + i * .39; g = Image.new("RGBA", im.size, (255, 200, 90, 0)); ImageDraw.Draw(g).ellipse(((x - .24) * k, .4 * k, (x + .24) * k, 1.0 * k), fill=(255, 200, 90, 80)); im.alpha_composite(g.filter(ImageFilter.GaussianBlur(12)))
        shade(im, ((x - .16) * k, .85 * k, (x + .16) * k, 1.2 * k), (222, 172, 78), lambda m: m.pieslice(((x - .13) * k, .72 * k, (x + .13) * k, 1.12 * k), 0, 180, fill=255)); ImageDraw.Draw(im).polygon([(x * k, .6 * k), ((x + .055) * k, .84 * k), ((x - .055) * k, .84 * k)], fill=(255, 226, 120))


@thing(3, 2)
def scrolls(im, d, k, _="1"):  # shelves of cloth-wrapped books
    shade(im, (0, 0, 3 * k, 2 * k), (124, 82, 50), lambda m: m.rectangle((.05 * k, .08 * k, 2.95 * k, 1.95 * k), fill=255), .7, 1.15); q = ImageDraw.Draw(im); r = np.random.default_rng(9)
    for y in (.18, .76, 1.34):
        q.rectangle((.16 * k, y * k, 2.84 * k, (y + .48) * k), fill=(58, 36, 24)); x = .2
        while x < 2.6: w = r.uniform(.2, .34); c = ((206, 120, 44), (172, 52, 44), (224, 176, 72), (72, 104, 140))[int(r.integers(4))]; q.rounded_rectangle((x * k, (y + r.uniform(.06, .16)) * k, (x + w) * k, (y + .47) * k), 12, fill=c, outline=INK, width=4); q.rectangle(((x + w / 2 - .03) * k, (y + .24) * k, (x + w / 2 + .03) * k, (y + .4) * k), fill=(240, 226, 190)); x += w + .04


@thing(3, 2)
def stove(im, d, k, _="1"):  # a clay stove with steaming pots
    shade(im, (0, .8 * k, 3 * k, 2 * k), (206, 176, 138), lambda m: m.rounded_rectangle((.06 * k, .92 * k, 2.94 * k, 1.92 * k), 40, fill=255), .7, 1.12); q = ImageDraw.Draw(im)
    for x in (.45, 1.95): q.pieslice((x * k, 1.3 * k, (x + .6) * k, 2.3 * k), 180, 360, fill=(48, 26, 20)); q.polygon([((x + .16) * k, 1.8 * k), ((x + .3) * k, 1.42 * k), ((x + .45) * k, 1.8 * k)], fill=(250, 150, 50))
    for x, c in ((.75, (108, 96, 92)), (2.25, (186, 116, 64))):
        shade(im, ((x - .5) * k, .4 * k, (x + .5) * k, 1.1 * k), c, lambda m: m.rounded_rectangle(((x - .4) * k, .5 * k, (x + .4) * k, 1.02 * k), 40, fill=255)); shade(im, ((x - .5) * k, .38 * k, (x + .5) * k, .64 * k), tuple(min(255, v + 30) for v in c), lambda m: m.ellipse(((x - .42) * k, .42 * k, (x + .42) * k, .6 * k), fill=255))
        g = Image.new("RGBA", im.size, (250, 250, 250, 0)); [ImageDraw.Draw(g).ellipse(((x - .16 + j * .04) * k, (.3 - j * .13) * k, (x + .18 + j * .04) * k, (.5 - j * .13) * k), fill=(250, 250, 250, 120 - j * 30)) for j in range(3)]; im.alpha_composite(g.filter(ImageFilter.GaussianBlur(9)))


@thing(2, 1.8)
def steamers(im, d, k, _="1"):  # towers of bamboo steamers
    for x, n in ((.55, 4), (1.45, 3)):
        for i in range(n): y = 1.45 - i * .27; shade(im, ((x - .46) * k, (y - .2) * k, (x + .46) * k, (y + .32) * k), (216, 180, 118), lambda m: (m.rectangle(((x - .4) * k, y * k, (x + .4) * k, (y + .18) * k), fill=255), m.ellipse(((x - .4) * k, (y + .08) * k, (x + .4) * k, (y + .28) * k), fill=255), m.ellipse(((x - .4) * k, (y - .1) * k, (x + .4) * k, (y + .1) * k), fill=255)), .75, 1.12, 3)


@thing(2, 2)
def hatstand(im, d, k, _="1"):
    d.rectangle((.94 * k, .3 * k, 1.06 * k, 1.9 * k), fill=(118, 78, 46)); d.rectangle((.6 * k, 1.82 * k, 1.4 * k, 1.94 * k), fill=(118, 78, 46))
    for x, y, c in ((.5, .5, 0), (1.5, .55, 1), (1.0, .28, 2), (.42, 1.12, 3), (1.56, 1.2, 5), (1.0, .95, 6)):
        shade(im, ((x - .4) * k, (y - .3) * k, (x + .4) * k, (y + .36) * k), CLOTH[c], lambda m: (m.pieslice(((x - .28) * k, (y - .24) * k, (x + .28) * k, (y + .42) * k), 180, 360, fill=255), m.rounded_rectangle(((x - .34) * k, (y + .04) * k, (x + .34) * k, (y + .2) * k), 20, fill=255)), .75, 1.2); ImageDraw.Draw(im).ellipse(((x - .08) * k, (y - .33) * k, (x + .08) * k, (y - .17) * k), fill=(246, 238, 220), outline=INK, width=3)


@thing(3, 2)
def toyshelf(im, d, k, _="1"):  # kites, tops, and one wooden duck
    for y in (.95, 1.8): shade(im, (0, (y - .1) * k, 3 * k, (y + .2) * k), (150, 104, 62), lambda m: m.rectangle((.05 * k, y * k, 2.95 * k, (y + .12) * k), fill=255))
    for x, c in ((.4, 2), (1.2, 0)): shade(im, ((x - .4) * k, .05 * k, (x + .4) * k, .98 * k), CLOTH[c], lambda m: m.polygon([(x * k, .1 * k), ((x + .33) * k, .42 * k), (x * k, .92 * k), ((x - .33) * k, .42 * k)], fill=255), .8, 1.15); ImageDraw.Draw(im).line((x * k, .1 * k, x * k, .92 * k), fill=INK, width=5)
    for x, c in ((.4, 1), (.95, 6), (1.5, 3)): shade(im, ((x - .25) * k, 1.25 * k, (x + .25) * k, 1.82 * k), CLOTH[c], lambda m: m.polygon([((x - .2) * k, 1.42 * k), ((x + .2) * k, 1.42 * k), (x * k, 1.78 * k)], fill=255)); ImageDraw.Draw(im).line((x * k, 1.24 * k, x * k, 1.44 * k), fill=INK, width=11)
    shade(im, (1.75 * k, .3 * k, 2.95 * k, .98 * k), (206, 158, 74), lambda m: (m.ellipse((1.85 * k, .52 * k, 2.6 * k, .94 * k), fill=255), m.ellipse((2.35 * k, .32 * k, 2.72 * k, .66 * k), fill=255), m.polygon([(2.68 * k, .46 * k), (2.92 * k, .52 * k), (2.68 * k, .58 * k)], fill=255))); q = ImageDraw.Draw(im); q.ellipse((2.52 * k, .4 * k, 2.64 * k, .52 * k), fill=(250, 250, 250), outline=INK, width=4); q.ellipse((2.56 * k, .43 * k, 2.61 * k, .48 * k), fill=(20, 14, 12))
    for i, x in enumerate((2.1, 2.45, 2.75)): shade(im, ((x - .17) * k, 1.4 * k, (x + .17) * k, 1.82 * k), CLOTH[(i * 2 + 1) % 7], lambda m: m.ellipse(((x - .14) * k, 1.48 * k, (x + .14) * k, 1.78 * k), fill=255))


@thing(2, 1.4)
def cushions(im, d, k, seed="1"):
    r = np.random.default_rng(int(seed))
    for x, y in ((.55, 1.0), (1.45, 1.02), (1.0, .72), (.6, .46), (1.35, .42)): c = CLOTH[int(r.integers(7))]; shade(im, ((x - .5) * k, (y - .3) * k, (x + .5) * k, (y + .36) * k), c, lambda m: m.rounded_rectangle(((x - .42) * k, (y - .2) * k, (x + .42) * k, (y + .26) * k), 60, fill=255), .72, 1.2); ImageDraw.Draw(im).ellipse(((x - .05) * k, (y - .02) * k, (x + .05) * k, (y + .08) * k), fill=(246, 226, 160), outline=INK, width=3)


@thing(3, 2.6)
def sandpicture(im, d, k, _="1"):  # a great round picture made of coloured sand, on a low table
    shade(im, (0, 0, 3 * k, 2.6 * k), (96, 60, 44), lambda m: m.rounded_rectangle((.04 * k, .06 * k, 2.96 * k, 2.54 * k), 40, fill=255), .8, 1.15); q = ImageDraw.Draw(im); cx, cy = 1.5, 1.3
    for r, c in ((1.16, (238, 226, 196)), (1.08, (60, 108, 168)), (.92, (238, 198, 72)), (.8, (190, 56, 48)), (.62, (74, 142, 86)), (.44, (240, 230, 208)), (.26, (222, 126, 58))): q.ellipse(((cx - r) * k, (cy - r * .95) * k, (cx + r) * k, (cy + r * .95) * k), fill=c, outline=INK, width=3)
    for i in range(16): a = i / 16 * 2 * math.pi; [q.ellipse(((cx + math.cos(a) * R - z) * k, (cy + math.sin(a) * R * .95 - z) * k, (cx + math.cos(a) * R + z) * k, (cy + math.sin(a) * R * .95 + z) * k), fill=c) for R, z, c in ((1.0, .055, (246, 236, 210)), (.71, .05, (246, 204, 90)), (.53, .035, (250, 246, 230)))]
    for i in range(4): a = i / 4 * 2 * math.pi; q.rectangle(((cx + math.cos(a) * .35 - .07) * k, (cy + math.sin(a) * .33 - .07) * k, (cx + math.cos(a) * .35 + .07) * k, (cy + math.sin(a) * .33 + .07) * k), fill=(190, 56, 48))


@thing(5, 2.4)
def boathull(im, d, k, _="1"):  # a sky-boat being built, on trestles
    for x in (1.0, 3.6): d.line((x * k, 1.6 * k, (x - .3) * k, 2.3 * k), fill=INK, width=30); d.line((x * k, 1.6 * k, (x + .3) * k, 2.3 * k), fill=INK, width=30)
    hull = [(.2 * k, .5 * k), (4.8 * k, .5 * k), (4.3 * k, 1.5 * k), (3.7 * k, 1.85 * k), (1.2 * k, 1.85 * k), (.6 * k, 1.5 * k)]
    shade(im, (.1 * k, .4 * k, 4.9 * k, 1.95 * k), (184, 128, 74), lambda m: m.polygon(hull, fill=255), .6, 1.2, 6); q = ImageDraw.Draw(im)
    for y in (.82, 1.14, 1.46): q.line(((.2 + (y - .5) * .4) * k, y * k, (4.8 - (y - .5) * .5) * k, y * k), fill=(104, 66, 36), width=8)
    q.polygon([(3.0 * k, .5 * k), (4.8 * k, .5 * k), (4.52 * k, 1.05 * k), (3.0 * k, 1.05 * k)], fill=(44, 28, 20)); [q.line((x * k, .5 * k, x * k, 1.08 * k), fill=(196, 146, 88), width=18) for x in (3.3, 3.75, 4.2)]
    shade(im, (.05 * k, .3 * k, 4.95 * k, .62 * k), (206, 154, 94), lambda m: m.rounded_rectangle((.1 * k, .38 * k, 4.9 * k, .56 * k), 20, fill=255))


@thing(2, 1.6)
def cheeses(im, d, k, _="1"):
    for x, y, c in ((.55, 1.15, (232, 196, 110)), (1.45, 1.15, (214, 170, 92)), (1.0, .72, (240, 212, 136)), (1.5, .4, (226, 188, 110)), (.55, .36, (206, 160, 90))):
        shade(im, ((x - .5) * k, (y - .26) * k, (x + .5) * k, (y + .42) * k), c, lambda m: (m.rectangle(((x - .42) * k, y * k, (x + .42) * k, (y + .2) * k), fill=255), m.ellipse(((x - .42) * k, (y + .06) * k, (x + .42) * k, (y + .34) * k), fill=255), m.ellipse(((x - .42) * k, (y - .16) * k, (x + .42) * k, (y + .14) * k), fill=255)), .7, 1.15); q = ImageDraw.Draw(im); q.arc(((x - .42) * k, (y - .16) * k, (x + .42) * k, (y + .14) * k), 0, 180, fill=(150, 108, 54), width=6)


@thing(3, 1.8)
def workbench(im, d, k, _="1"):  # cogs, springs and somebody else's screwdrivers
    for x in (.2, 2.6): shade(im, (x * k - 6, 1.0 * k, (x + .25) * k, 1.78 * k), (124, 82, 48), lambda m: m.rectangle((x * k, 1.0 * k, (x + .2) * k, 1.74 * k), fill=255))
    shade(im, (0, .7 * k, 3 * k, 1.2 * k), (166, 118, 72), lambda m: m.rectangle((.05 * k, .78 * k, 2.95 * k, 1.12 * k), fill=255), .75, 1.15); q = ImageDraw.Draw(im)
    for x, y, r, c in ((.6, .66, .28, (196, 150, 72)), (1.1, .82, .18, (150, 156, 164)), (2.5, .6, .32, (176, 112, 62))):
        for i in range(10): a = i / 10 * 2 * math.pi; q.ellipse(((x + math.cos(a) * r - .05) * k, (y + math.sin(a) * r - .05) * k, (x + math.cos(a) * r + .05) * k, (y + math.sin(a) * r + .05) * k), fill=c, outline=INK, width=3)
        shade(im, ((x - r) * k, (y - r) * k, (x + r) * k, (y + r) * k), c, lambda m: m.ellipse(((x - r * .9) * k, (y - r * .9) * k, (x + r * .9) * k, (y + r * .9) * k), fill=255), .7, 1.25, 3); ImageDraw.Draw(im).ellipse(((x - r * .3) * k, (y - r * .3) * k, (x + r * .3) * k, (y + r * .3) * k), fill=(70, 46, 30))
    q = ImageDraw.Draw(im); [q.arc(((1.4 + i * .08) * k, .68 * k, (1.62 + i * .08) * k, .98 * k), 0, 360, fill=(170, 176, 184), width=6) for i in range(6)]


def _dabs(im, r, pts, cols, size, k):
    """Paints foliage as many small brush marks, the light ones last and nearer the top left."""
    d = ImageDraw.Draw(im)
    for (x, y, t) in sorted(pts, key=lambda p: p[2] + r.uniform(-.18, .18)):
        c = cols[int(np.clip(t * len(cols), 0, len(cols) - 1))]; v = r.integers(-9, 10); q = size * r.uniform(.6, 1.25) * k; a = r.uniform(0, 3.14); ca, sa = math.cos(a), math.sin(a)
        d.polygon([(x * k + u * q * ca - w * q * sa, y * k + u * q * sa + w * q * ca) for u, w in ((-1, 0), (-.45, -.5), (.4, -.48), (1, 0), (.4, .48), (-.45, .5))], fill=tuple(int(np.clip(b + v, 0, 255)) for b in c) + (255,))


@thing(2.2, 2.7)
def tree(im, d, k, seed="1"):  # a round-headed tree, painted leaf by leaf; tree:<n> for another
    r = np.random.default_rng(int(seed) + 40); cx = 1.1 + r.uniform(-.06, .06); bark = (104, 74, 50)
    shade(im, ((cx - .2) * k, 1.6 * k, (cx + .2) * k, 2.66 * k), bark, lambda m: m.polygon([((cx - .09) * k, 1.5 * k), ((cx + .09) * k, 1.5 * k), ((cx + .13) * k, 2.45 * k), ((cx + .24) * k, 2.62 * k), ((cx - .24) * k, 2.62 * k), ((cx - .13) * k, 2.45 * k)], fill=255), .5, 1.2, 5)
    blobs = [(cx, .95, .74)] + [(cx + math.cos(a) * r.uniform(.42, .56), .98 + math.sin(a) * r.uniform(.34, .48), r.uniform(.36, .48)) for a in np.linspace(0, 6.28, 7)[:-1] + r.uniform(0, 1)]; pts = []
    for bx, by, br in blobs:
        for _ in range(int(520 * br)): a, q = r.uniform(0, 6.28), br * math.sqrt(r.uniform(0, 1)); x, y = bx + math.cos(a) * q, by + math.sin(a) * q * .88; pts.append((x, y, .52 - (x - bx) / br * .22 - (y - by) / br * .40 - (y - .95) * .16))
    base = [(30, 62, 34), (42, 84, 40), (58, 108, 46), (80, 132, 54), (110, 158, 66), (150, 186, 84)]; tint = r.uniform(-14, 14); _dabs(im, r, [(x, y + .04, .02) for x, y, _ in pts[::2]], [(24, 46, 30)], .085, k); _dabs(im, r, pts, [(int(c[0] + tint), c[1], c[2]) for c in base], .062, k)


@thing(1.9, 3.0)
def pine(im, d, k, seed="1"):  # a mountain pine, painted bough by bough; pine:<n> for another
    r = np.random.default_rng(int(seed) + 80); cx = .95; n = 7; tall = r.uniform(.0, .25)
    shade(im, ((cx - .1) * k, 2.3 * k, (cx + .1) * k, 2.95 * k), (96, 66, 44), lambda m: m.polygon([((cx - .07) * k, 2.2 * k), ((cx + .07) * k, 2.2 * k), ((cx + .15) * k, 2.93 * k), ((cx - .15) * k, 2.93 * k)], fill=255), .5, 1.2, 5)
    for i in range(n - 1, -1, -1):
        t = i / (n - 1); y0 = .10 + tall + t * (1.95 - tall); w = .16 + t * .68 * r.uniform(.92, 1.08); h = .34 + t * .26; pts = []
        for _ in range(int(90 + 260 * t)): u = r.uniform(-1, 1); v = r.uniform(0, 1); x = cx + u * w * (.25 + .75 * v); y = y0 + v * h + abs(u) ** 1.6 * h * .32; pts.append((x, y, .60 - v * .42 - u * .20 + r.uniform(-.06, .06)))
        _dabs(im, r, [(x, y + .05, 0) for x, y, _ in pts[::2]], [(14, 36, 34)], .07, k); _dabs(im, r, pts, [(20, 50, 42), (28, 68, 52), (38, 88, 60), (58, 110, 70), (92, 142, 90)], .052, k)


@thing(1.1, 1.05)
def wool(im, d, k, col="d8cdb8"):  # a basket of fleece or yarn
    c = rgbof(col); r = np.random.default_rng(sum(c)); 
    for x, y, q in ((.34, .36, .2), (.72, .36, .2), (.53, .26, .23), (.42, .46, .2), (.66, .46, .2)): shade(im, ((x - q) * k, (y - q) * k, (x + q) * k, (y + q) * k), c, lambda m: m.ellipse(((x - q) * k, (y - q) * k, (x + q) * k, (y + q) * k), fill=255), .62, 1.18, 4); [d.arc(((x - q * u) * k, (y - q * .9) * k, (x + q * u) * k, (y + q * .9) * k), r.uniform(100, 150), 300, fill=tuple(int(v * .72) for v in c), width=5) for u in (.75, .4)]
    shade(im, (.1 * k, .46 * k, 1.0 * k, 1.02 * k), (178, 130, 74), lambda m: m.polygon([(.10 * k, .48 * k), (.98 * k, .48 * k), (.88 * k, 1.0 * k), (.20 * k, 1.0 * k)], fill=255), .6, 1.2, 5)
    for i in range(5): [d.line(((.13 + i * .02 + j * .13) * k, (.53 + i * .10) * k, (.20 + i * .02 + j * .13) * k, (.53 + i * .10) * k), fill=(112, 76, 40), width=9) for j in range(6 if i % 2 else 5)]
    d.line((.08 * k, .48 * k, 1.0 * k, .48 * k), fill=(134, 94, 50), width=20)


@thing(1.15, .95)
def firewood(im, d, k, _="1"):  # a neat stack of logs, ends on
    r = np.random.default_rng(6)
    for row, n in ((2, 4), (1, 3), (0, 2)):
        for i in range(n): x, y, q = .575 + (i - (n - 1) / 2) * .26, .24 + row * .235, .135; c = (int(206 + r.integers(-14, 12)), int(166 + r.integers(-12, 10)), 112); shade(im, ((x - q) * k, (y - q) * k, (x + q) * k, (y + q) * k), c, lambda m: m.ellipse(((x - q) * k, (y - q) * k, (x + q) * k, (y + q) * k), fill=255), .72, 1.1, 9); [d.ellipse(((x - q * u) * k, (y - q * u) * k, (x + q * u) * k, (y + q * u) * k), outline=(150, 108, 66), width=4) for u in (.72, .45, .18)]


@thing(1.0, 1.1)
def jars(im, d, k, col="8a4a34"):  # two tall glazed jars with cloth lids
    c = rgbof(col)
    for x, y, q, cc in ((.68, .98, .26, tuple(int(v * .8) for v in c)), (.33, 1.06, .29, c)):
        shade(im, ((x - q) * k, (y - .8) * k, (x + q) * k, y * k), cc, lambda m: (m.ellipse(((x - q) * k, (y - .62) * k, (x + q) * k, (y - .06) * k), fill=255), m.polygon([((x - q * .9) * k, (y - .3) * k), ((x + q * .9) * k, (y - .3) * k), ((x + q * .55) * k, y * k), ((x - q * .55) * k, y * k)], fill=255)), .5, 1.35, 5)
        shade(im, ((x - q * .7) * k, (y - .78) * k, (x + q * .7) * k, (y - .5) * k), (214, 190, 140), lambda m: m.ellipse(((x - q * .66) * k, (y - .76) * k, (x + q * .66) * k, (y - .52) * k), fill=255), .7, 1.15, 5); d.line(((x - q * .6) * k, (y - .57) * k, (x + q * .6) * k, (y - .57) * k), fill=(150, 60, 46), width=10)


@thing(1.3, 1.35)
def window(im, d, k, _="1"):  # a carved mountain window, with the clouds outside
    shade(im, (.06 * k, .06 * k, 1.24 * k, 1.3 * k), (128, 62, 40), lambda m: (m.rectangle((.12 * k, .16 * k, 1.18 * k, 1.2 * k), fill=255), m.rectangle((.04 * k, .06 * k, 1.26 * k, .2 * k), fill=255), m.rectangle((.06 * k, 1.16 * k, 1.24 * k, 1.28 * k), fill=255)), .7, 1.2, 4)
    for x in (.22, .69):
        d.rectangle((x * k, .3 * k, (x + .39) * k, 1.1 * k), fill=(142, 190, 226)); [d.ellipse(((x + a) * k, b * k, (x + a + .24) * k, (b + .15) * k), fill=(246, 250, 252)) for a, b in ((.02, .86), (.14, .92), (.08, .78), (.15, .5))]
        d.pieslice(((x - .04) * k, .2 * k, (x + .43) * k, .5 * k), 180, 360, fill=(86, 42, 30)); d.line(((x + .195) * k, .3 * k, (x + .195) * k, 1.1 * k), fill=(86, 42, 30), width=10); d.rectangle((x * k, .3 * k, (x + .39) * k, 1.1 * k), outline=(70, 34, 24), width=8)
    for i in range(9): d.rectangle(((.09 + i * .13) * k, .09 * k, (.15 + i * .13) * k, .15 * k), fill=CLOTH[i % 5])


@thing(1.0, 1.45)
def thangka(im, d, k, col="2e5aa0"):  # a painted scroll: a mountain, its cloud and its moon
    c = rgbof(col); shade(im, (.08 * k, .08 * k, .92 * k, 1.36 * k), c, lambda m: m.rectangle((.12 * k, .1 * k, .88 * k, 1.32 * k), fill=255), .7, 1.15, 4); d.rectangle((.2 * k, .24 * k, .8 * k, 1.1 * k), fill=(240, 222, 178), outline=(214, 164, 62), width=9)
    d.ellipse((.55 * k, .32 * k, .69 * k, .46 * k), fill=(222, 120, 60)); d.polygon([(.22 * k, .96 * k), (.42 * k, .5 * k), (.54 * k, .74 * k), (.62 * k, .62 * k), (.78 * k, .96 * k)], fill=(92, 124, 142)); d.polygon([(.42 * k, .5 * k), (.355 * k, .65 * k), (.42 * k, .62 * k), (.485 * k, .64 * k)], fill=(250, 250, 246))
    [d.ellipse((x * k, .88 * k, (x + .24) * k, 1.04 * k), fill=(250, 246, 236)) for x in (.22, .38, .54)]
    for y in (.08, 1.32): shade(im, (.02 * k, y * k, .98 * k, (y + .07) * k), (120, 74, 40), lambda m: m.rounded_rectangle((.04 * k, y * k, .96 * k, (y + .06) * k), 9, fill=255), .7, 1.3, 3)


@thing(1.6, 1.0)
def masks(im, d, k, _="1"):  # three cheerful dancing masks on hooks
    for x, c in ((.3, (206, 70, 52)), (.8, (62, 128, 166)), (1.3, (226, 168, 52))):
        shade(im, ((x - .23) * k, .2 * k, (x + .23) * k, .86 * k), c, lambda m: m.ellipse(((x - .21) * k, .22 * k, (x + .21) * k, .84 * k), fill=255), .65, 1.2, 4)
        for s in (-1, 1): d.ellipse(((x + s * .09 - .06) * k, .4 * k, (x + s * .09 + .06) * k, .52 * k), fill=(252, 248, 236), outline=INK[:3], width=4); d.ellipse(((x + s * .09 - .025) * k, .44 * k, (x + s * .09 + .025) * k, .5 * k), fill=INK[:3])
        d.chord(((x - .12) * k, .54 * k, (x + .12) * k, .76 * k), 0, 180, fill=(252, 248, 236), outline=INK[:3], width=5); [d.ellipse(((x + a - .035) * k, .15 * k, (x + a + .035) * k, .24 * k), fill=(246, 238, 214)) for a in (-.12, 0, .12)]


@thing(5.3, 3.7)
def washline(im, d, k, seed="1"):  # washing on a line between two poles: people walk underneath
    for x in (.12, 5.12): shade(im, ((x - .1) * k, .02 * k, (x + .1) * k, 3.66 * k), (124, 86, 54), lambda m: m.rounded_rectangle(((x - .05) * k, .06 * k, (x + .05) * k, 3.62 * k), 9, fill=255), .6, 1.25, 4); shade(im, ((x - .2) * k, 3.5 * k, (x + .2) * k, 3.7 * k), (150, 142, 130), lambda m: m.ellipse(((x - .17) * k, 3.52 * k, (x + .17) * k, 3.68 * k), fill=255), .6, 1.2, 4)
    w = Image.new("RGBA", (int(5 * k), int(1.9 * k)), (0, 0, 0, 0)); washing(w, ImageDraw.Draw(w), k, seed); im.alpha_composite(w, (int(.13 * k), 0))


@thing(1.7, 2.6)
def windsock(im, d, k, _="1"):  # a striped sock on a pole that shows which way the wind blows
    shade(im, (.2 * k, .05 * k, .42 * k, 2.58 * k), (124, 86, 54), lambda m: m.rounded_rectangle((.27 * k, .08 * k, .36 * k, 2.55 * k), 9, fill=255), .6, 1.25, 4)
    for i in range(5):
        x, h = .36 + i * .25, .21 - i * .022; y = .34 + i * i * .022; c = (206, 66, 48) if i % 2 == 0 else (242, 236, 222)
        shade(im, (x * k, (y - h) * k, (x + .27) * k, (y + h + .06) * k), c, lambda m: m.polygon([(x * k, (y - h) * k), ((x + .25) * k, (y - h + .045) * k), ((x + .25) * k, (y + h) * k), (x * k, (y + h - .02) * k)], fill=255), .65, 1.2, 3)


@thing(1.5, .95)
def turnips(im, d, k, _="1"):  # five turnips in the air
    for x, y in ((.2, .78), (.45, .38), (.76, .2), (1.07, .4), (1.32, .8)):
        shade(im, ((x - .13) * k, (y - .13) * k, (x + .13) * k, (y + .15) * k), (240, 232, 226), lambda m: m.ellipse(((x - .11) * k, (y - .1) * k, (x + .11) * k, (y + .12) * k), fill=255), .8, 1.05, 3)
        d.chord(((x - .11) * k, (y - .1) * k, (x + .11) * k, (y + .12) * k), 190, 350, fill=(170, 84, 150)); [d.line((x * k, (y - .08) * k, (x + a) * k, (y - .2) * k), fill=(74, 140, 66), width=12) for a in (-.06, .01, .07)]


@thing(3.0, .8)
def longhorn(im, d, k, _="1"):  # a very long brass horn on its stand
    shade(im, (.05 * k, .1 * k, 2.95 * k, .72 * k), (206, 158, 66), lambda m: (m.polygon([(.1 * k, .2 * k), (2.3 * k, .3 * k), (2.3 * k, .48 * k), (.1 * k, .25 * k)], fill=255), m.polygon([(2.28 * k, .3 * k), (2.88 * k, .14 * k), (2.88 * k, .68 * k), (2.28 * k, .48 * k)], fill=255)), .6, 1.35, 4)
    for x in (.7, 1.4, 2.1): d.line((x * k, (.21 + x * .035) * k, x * k, (.27 + x * .085) * k), fill=(140, 60, 44), width=22)
    d.ellipse((2.78 * k, .14 * k, 2.96 * k, .68 * k), fill=(92, 58, 30), outline=INK[:3], width=6); d.line((2.2 * k, .5 * k, 2.1 * k, .78 * k), fill=(110, 74, 46), width=18); d.line((2.35 * k, .5 * k, 2.45 * k, .78 * k), fill=(110, 74, 46), width=18)


@thing(5, 1.5)
def greenflags(im, d, k, col="green"):  # a line of new flags, a good half of them green; greenflags:dyed is orange, purple and brown
    p = rope(d, k, 0, k * .08, 5 * k, k * .08, k * .3)
    for i in range(1, 24, 2): x, y = p[i]; c = ((236, 130, 40), (128, 66, 156), (122, 80, 48))[(i // 2) % 3] if col == "dyed" else (46, 158, 70) if i % 4 == 1 else FLAGS[(i // 2) % 5]; shade(im, (x - 50, y - 6, x + 50, y + k * .62), c, lambda m: m.polygon([(x - 44, y), (x + 44, y), (x + 40, y + k * .56), (x, y + k * .47), (x - 40, y + k * .56)], fill=255), .7, 1.2, 3)


@thing(4.2, 4.6)
def kites(im, d, k, _="1"):  # kites on long strings, all tied to one post
    for x, y, q, c, e in ((.7, 1.0, .42, (206, 58, 46), (244, 196, 70)), (2.0, .6, .48, (52, 112, 176), (244, 240, 226)), (3.35, 1.2, .40, (240, 180, 50), (196, 60, 60)), (1.35, 2.1, .34, (70, 150, 84), (244, 236, 210)), (2.8, 2.3, .34, (150, 74, 150), (244, 200, 90))):
        d.line([((x + (2.1 - x) * t) * k, (y + (4.5 - y) * t + math.sin(t * math.pi) * .16) * k) for t in [i / 12 for i in range(13)]], fill=(120, 104, 88, 200), width=5)
        shade(im, ((x - q) * k, (y - q * 1.2) * k, (x + q) * k, (y + q * 1.3) * k), c, lambda m: m.polygon([(x * k, (y - q * 1.15) * k), ((x + q * .85) * k, (y - q * .1) * k), (x * k, (y + q * 1.25) * k), ((x - q * .85) * k, (y - q * .1) * k)], fill=255), .7, 1.25, 4)
        d.polygon([(x * k, (y - q * 1.15) * k), ((x + q * .85) * k, (y - q * .1) * k), (x * k, (y - q * .1) * k)], fill=e); d.line((x * k, (y - q * 1.15) * k, x * k, (y + q * 1.25) * k), fill=INK, width=5); d.line(((x - q * .85) * k, (y - q * .1) * k, (x + q * .85) * k, (y - q * .1) * k), fill=INK, width=5)
        for i in range(4): u, v = x + math.sin(i * 1.7) * .07 + .05, y + q * 1.35 + i * .15; d.polygon([((u - .07) * k, (v - .04) * k), ((u + .07) * k, (v + .04) * k), ((u + .07) * k, (v - .04) * k), ((u - .07) * k, (v + .04) * k)], fill=c if i % 2 else e)
    d.rounded_rectangle((2.04 * k, 4.2 * k, 2.16 * k, 4.58 * k), 8, fill=(124, 86, 54), outline=INK, width=4)


@thing(3.3, 2.3)
def stallcover(im, d, k, col="6a7488"):  # a market stall under a cloth, tied down (it stands half a tile to the right of the middle)
    c = rgbof(col); shade(im, (.95 * k, .1 * k, 3.25 * k, 2.28 * k), c, lambda m: m.polygon([(1.1 * k, .42 * k), (1.7 * k, .2 * k), (2.6 * k, .16 * k), (3.1 * k, .4 * k), (3.2 * k, 2.1 * k), (2.75 * k, 2.24 * k), (2.3 * k, 2.12 * k), (1.8 * k, 2.25 * k), (1.35 * k, 2.12 * k), (1.0 * k, 2.2 * k)], fill=255), .6, 1.25, 5)
    for x in (1.45, 1.95, 2.45, 2.85): d.line((x * k, .6 * k, (x + (x - 2.1) * .12) * k, 2.05 * k), fill=tuple(int(v * .72) for v in c), width=9)
    d.line([(1.03 * k, 1.35 * k), (1.7 * k, 1.47 * k), (2.5 * k, 1.47 * k), (3.17 * k, 1.33 * k)], fill=(214, 186, 128), width=15); d.ellipse((2.0 * k, 1.38 * k, 2.2 * k, 1.56 * k), fill=(214, 186, 128), outline=INK, width=4)


def ontop(im, k, x, y, what):  # one small thing standing on a table, its foot at x, y
    q = ImageDraw.Draw(im); b = lambda x0, y0, x1, y1, c, r=.03: shade(im, ((x + x0) * k - 4, (y + y0) * k - 4, (x + x1) * k + 4, (y + y1) * k + 4), c, lambda m: m.rounded_rectangle(((x + x0) * k, (y + y0) * k, (x + x1) * k, (y + y1) * k), int(r * k), fill=255), .6, 1.3, 2)
    o = lambda x0, y0, x1, y1, c: shade(im, ((x + x0) * k - 4, (y + y0) * k - 4, (x + x1) * k + 4, (y + y1) * k + 4), c, lambda m: m.ellipse(((x + x0) * k, (y + y0) * k, (x + x1) * k, (y + y1) * k), fill=255), .6, 1.3, 2)
    if what == "mugs": return [ontop(im, k, x + i, y, "mug") for i in (-.3, .02, .34)] and None  # three in a row
    if what == "mug": q.arc(((x + .04) * k, (y - .2) * k, (x + .2) * k, (y - .05) * k), 270, 90, fill=INK[:3], width=8); b(-.12, -.24, .1, 0, (206, 92, 62)); o(-.12, -.28, .1, -.18, (92, 58, 40))
    elif what == "pie": o(-.26, -.14, .26, .04, (236, 232, 222)); o(-.2, -.24, .2, -.02, (222, 164, 86)); q.line(((x - .08) * k, (y - .17) * k, (x + .08) * k, (y - .1) * k), fill=(150, 92, 44), width=5)
    elif what == "cog":
        for i in range(8): a = i * math.pi / 4; o(math.cos(a) * .17 - .05, math.sin(a) * .11 - .16, math.cos(a) * .17 + .05, math.sin(a) * .11 - .06, (206, 162, 76))
        o(-.17, -.22, .17, .0, (218, 174, 84)); o(-.05, -.14, .05, -.08, (70, 60, 54))
    elif what == "book": b(-.24, -.14, .2, 0, (70, 108, 140)); b(-.2, -.24, .22, -.13, (170, 74, 60)); q.line(((x - .16) * k, (y - .16) * k, (x + .19) * k, (y - .16) * k), fill=(244, 236, 214), width=5)
    elif what == "jar": b(-.12, -.32, .12, 0, (126, 178, 168), .06); b(-.1, -.38, .1, -.3, (190, 150, 92))
    elif what == "lamp": b(-.12, -.06, .12, 0, (92, 88, 92)); o(-.11, -.3, .11, -.05, (255, 224, 132)); b(-.07, -.36, .07, -.28, (92, 88, 92))
    elif what == "clock": o(-.17, -.36, .17, -.02, (190, 140, 74)); o(-.12, -.31, .12, -.07, (248, 242, 226)); q.line((x * k, (y - .28) * k, x * k, (y - .19) * k, (x + .06) * k, (y - .15) * k), fill=INK[:3], width=5)
    elif what == "teapot": o(-.2, -.3, .16, .0, (104, 62, 40)); b(-.08, -.36, .04, -.27, (126, 78, 50)); q.line(((x + .13) * k, (y - .12) * k, (x + .27) * k, (y - .24) * k), fill=(104, 62, 40), width=16); q.arc(((x - .3) * k, (y - .25) * k, (x - .14) * k, (y - .05) * k), 90, 270, fill=(104, 62, 40), width=10)
    elif what == "towel": b(-.24, -.1, .24, 0, (232, 226, 212)); b(-.22, -.18, .22, -.08, (120, 172, 188)); b(-.2, -.26, .2, -.16, (226, 170, 160))
    elif what == "iron": b(-.26, -.1, .22, 0, (96, 100, 112)); b(.06, -.12, .24, .02, (255, 150, 56))


@thing(1, 1.7)
def bed(im, d, k, col="a8423a"):  # a proper bed, its headboard against the wall
    wood = (138, 92, 56); shade(im, (.02 * k, 0, .98 * k, .6 * k), wood, lambda m: m.rounded_rectangle((.06 * k, .06 * k, .94 * k, .6 * k), int(.12 * k), fill=255), .7, 1.25, 4)
    shade(im, (.02 * k, .3 * k, .98 * k, 1.66 * k), (240, 234, 220), lambda m: m.rounded_rectangle((.08 * k, .34 * k, .92 * k, 1.56 * k), int(.08 * k), fill=255), .85, 1.05, 4); shade(im, (.16 * k, .36 * k, .84 * k, .64 * k), (252, 248, 238), lambda m: m.rounded_rectangle((.18 * k, .38 * k, .82 * k, .62 * k), int(.1 * k), fill=255), .85, 1.05, 3)
    shade(im, (.04 * k, .7 * k, .96 * k, 1.6 * k), rgbof(col), lambda m: m.rounded_rectangle((.06 * k, .74 * k, .94 * k, 1.56 * k), int(.08 * k), fill=255), .75, 1.2, 4); q = ImageDraw.Draw(im)
    q.rectangle((.08 * k, .74 * k, .92 * k, .86 * k), fill=(246, 238, 220)); [q.line((x * k, .9 * k, x * k, 1.52 * k), fill=dim3(rgbof(col), .8), width=6) for x in (.3, .5, .7)]; [q.line((.1 * k, y * k, .9 * k, y * k), fill=dim3(rgbof(col), .8), width=6) for y in (1.08, 1.3)]
    shade(im, (.02 * k, 1.5 * k, .98 * k, 1.68 * k), wood, lambda m: m.rectangle((.06 * k, 1.54 * k, .94 * k, 1.66 * k), fill=255), .7, 1.2, 3)


@thing(1, 1.1)
def hay(im, d, k, _="1"):  # a bale of straw, tied twice
    shade(im, (.02 * k, .2 * k, .98 * k, 1.06 * k), (222, 178, 84), lambda m: m.rounded_rectangle((.06 * k, .26 * k, .94 * k, 1.02 * k), int(.12 * k), fill=255), .7, 1.2, 4); q = ImageDraw.Draw(im); r = np.random.default_rng(3)
    for _ in range(90): x, y = r.uniform(.1, .84), r.uniform(.32, .96); q.line((x * k, y * k, (x + r.uniform(.05, .12)) * k, (y + r.uniform(-.03, .03)) * k), fill=((246, 212, 126), (178, 132, 54))[int(r.integers(2))], width=4)
    for x in (.3, .7): q.line((x * k, .27 * k, x * k, 1.01 * k), fill=(138, 74, 50), width=9)
    for x in (.0, .9): [q.line((x * k + 8, y * k, (x + .1) * k - 6, (y + .05) * k), fill=(232, 190, 96), width=5) for y in (.4, .6, .86)]


@thing(1, 1.15)
def box(im, d, k, how="0"):  # a wooden box with a lid, sometimes open and full of something
    c = (172, 122, 72); shade(im, (.02 * k, .3 * k, .98 * k, 1.12 * k), c, lambda m: m.rectangle((.08 * k, .38 * k, .92 * k, 1.08 * k), fill=255), .65, 1.2, 4); q = ImageDraw.Draw(im)
    for y in (.6, .84): q.line((.1 * k, y * k, .9 * k, y * k), fill=dim3(c, .62), width=6)
    for x in (.12, .78): q.rectangle((x * k, .4 * k, (x + .1) * k, 1.06 * k), fill=dim3(c, .82), outline=dim3(c, .5), width=3); [q.ellipse(((x + .03) * k, y * k, (x + .07) * k, (y + .04) * k), fill=(70, 60, 56)) for y in (.46, .7, .96)]
    if how == "0": shade(im, (0, .18 * k, k, .46 * k), dim3(c, 1.12), lambda m: m.rectangle((.04 * k, .24 * k, .96 * k, .42 * k), fill=255), .8, 1.2, 4)
    else:
        q.rectangle((.1 * k, .3 * k, .9 * k, .42 * k), fill=(70, 48, 34)); cols = ((206, 92, 62), (222, 172, 80), (112, 146, 168)) if how == "1" else ((236, 228, 210), (168, 186, 160), (206, 170, 130))
        for i in range(5): x = .14 + i * .15; shade(im, (x * k - 4, .12 * k, (x + .15) * k + 4, .42 * k), cols[i % 3], lambda m, x=x, i=i: m.rounded_rectangle((x * k, (.18 + .05 * (i % 2)) * k, (x + .13) * k, .41 * k), int(.05 * k), fill=255), .65, 1.25, 3)


def _table(w, front):
    def draw(im, d, k, on="mug"):
        c = (164, 112, 66)
        for x in ((.08, w - .24) if not front else ()): shade(im, (x * k - 4, .7 * k, (x + .16) * k + 4, 1.22 * k), dim3(c, .7), lambda m, x=x: m.rectangle((x * k, .7 * k, (x + .16) * k, 1.18 * k), fill=255), .6, 1.2, 2)
        if front: shade(im, (.04 * k - 4, .7 * k, (w - .04) * k + 4, 1.24 * k), dim3(c, .8), lambda m: m.rectangle((.06 * k, .7 * k, (w - .06) * k, 1.18 * k), fill=255), .6, 1.15, 3); [ImageDraw.Draw(im).rectangle(((i + .16) * k, .86 * k, (i + .84) * k, 1.1 * k), outline=dim3(c, .5), width=6) for i in range(w)]
        else: shade(im, (.1 * k, .72 * k, (w - .1) * k, .92 * k), dim3(c, .62), lambda m: m.rectangle((.12 * k, .72 * k, (w - .12) * k, .88 * k), fill=255), .7, 1.1, 2)
        shade(im, (0, .36 * k, w * k, .82 * k), c, lambda m: m.rounded_rectangle((.03 * k, .4 * k, (w - .03) * k, .78 * k), int(.07 * k), fill=255), .8, 1.25, 4); q = ImageDraw.Draw(im)
        for i in range(1, 3): q.line((.1 * k, (.4 + i * .125) * k, (w - .1) * k, (.4 + i * .125) * k), fill=dim3(c, .84), width=3)
        for i, what in enumerate(on.split("-")): ontop(im, k, i + .5, .66, what)
    return draw
def dim3(c, f): return tuple(int(v * f) for v in c)
for _w in (1, 2, 3): MADE[f"table{_w}"] = (_w, 1.25, _table(_w, False)); MADE[f"counter{_w}"] = (_w, 1.25, _table(_w, True))  # wooden tables and shop counters: made/table2:mug-book


def picture(spec): return made(spec[5:]) if spec.startswith("made/") else cut(spec)


# ---------------------------------------------------------------- the ground of a city
def _stones(H, W, PX, base, seed, low=.24, high=.34, wide=(.34, .8), vary=11):
    """A field of laid stones: rows of uneven blocks, each a little different, lit from above. Returns HxWx3 floats."""
    r = np.random.default_rng(seed); im = Image.new("RGB", (W, H), tuple(int(c * .46) for c in base)); d = ImageDraw.Draw(im); y = 0.0
    while y < H:
        h = PX * r.uniform(low, high); x = -PX * r.uniform(0, .5)
        while x < W:
            w = PX * r.uniform(*wide); v = r.normal(0, vary); warm = r.normal(0, 4); c = tuple(int(np.clip(b + v + k, 0, 255)) for b, k in zip(base, (warm, 0, -warm))); g = max(1, PX * .022)
            q = (x + g, y + g, x + w - g, y + h - g); rad = PX * .06
            d.rounded_rectangle(q, rad, fill=tuple(int(k * .74) for k in c)); d.rounded_rectangle((q[0], q[1], q[2], q[3] - PX * .035), rad, fill=c)
            d.line((q[0] + rad, q[1] + 1, q[2] - rad, q[1] + 1), fill=tuple(min(255, int(k * 1.17)) for k in c), width=max(1, int(PX * .03))); x += w
        y += h
    return np.asarray(im.filter(ImageFilter.GaussianBlur(PX * .008))).astype(np.float32)


def _grain(rock, H, W):
    """The light and dark of a painted rock, to lay over things drawn in code so they look painted too."""
    g = np.tile(rock.mean(-1), (H // rock.shape[0] + 1, W // rock.shape[1] + 1))[:H, :W]; low = blur(g, 24); return np.clip(1 + (g - low) / 128 * .55, .72, 1.25)[..., None]


def masonry(im, wall, PX, rock, colour=(168, 152, 132), band=(142, 58, 44)):
    """Mountain walls for a city's grid of wall tiles (True where there's wall, margin included): uneven stones under a coping of
    pale slabs, a painted band along the high ones, grass and shadow at the foot. A wall running away from you shows its top."""
    H, W = im.height, im.width; TH, TW = wall.shape; r = np.random.default_rng(8); at = lambda x, y: 0 <= y < TH and 0 <= x < TW and wall[y, x]
    face = _stones(H, W, PX, colour, 5) * _grain(rock, H, W); slab = _stones(H, W, PX, tuple(min(255, int(c * 1.24)) for c in colour), 6, .40, .5, (.6, 1.0), 7) * _grain(rock, H, W)
    a = np.asarray(im.convert("RGB")).astype(np.float32).copy(); sh = Image.new("L", im.size, 0); sd = ImageDraw.Draw(sh); top = int(PX * .30); bands, feet = [], []
    for y in range(TH):
        for x in range(TW):
            if not wall[y, x]: continue
            up = y; down = y
            while at(x, up - 1): up -= 1
            while at(x, down + 1): down += 1
            x0 = x1 = x
            while at(x0 - 1, y): x0 -= 1
            while at(x1 + 1, y): x1 += 1
            high = down - up == 1 and x1 - x0 >= 3; X, Y = x * PX, y * PX; b = np.s_[Y:Y + PX, X:X + PX]
            if down - y >= (2 if high else 1): a[b] = slab[b]
            else:
                a[b] = face[b] * np.linspace(1.04, .84 if y == down else .98, PX)[:, None, None]
                if y == up: a[Y:Y + top, X:X + PX] = slab[Y:Y + top, X:X + PX]; a[Y + top:Y + top + int(PX * .07), X:X + PX] *= .6
                elif not (high and y == down): a[Y:Y + int(PX * .06), X:X + PX] *= .66
                if high and y == up: bands.append((X, Y))
                if y == down: feet.append((X, Y + PX)); sd.rectangle((X, Y + PX - 2, X + PX, Y + PX + PX * .24), fill=120)
            for dx, k in ((-1, 0), (1, PX - 3)):
                if not at(x + dx, y): a[Y:Y + PX, X + k:X + k + 3] *= .6
    im = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)).convert("RGBA"); d = ImageDraw.Draw(im, "RGBA")
    for X, Y in bands:  # the red-brown band with white moons that runs round holy and important walls in the mountains
        y0, y1 = Y + PX * .46, Y + PX * .74; d.rectangle((X, y0, X + PX, y1), fill=band + (215,)); d.line((X, y0, X + PX, y0), fill=(226, 184, 96, 230), width=max(2, int(PX * .03))); d.line((X, y1, X + PX, y1), fill=(70, 28, 22, 200), width=max(2, int(PX * .03)))
        q = PX * .085; d.ellipse((X + PX * .5 - q, (y0 + y1) / 2 - q, X + PX * .5 + q, (y0 + y1) / 2 + q), fill=(240, 230, 208, 235))
    for X, Y in feet:  # tufts where rain runs down
        for _ in range(int(r.integers(0, 4))):
            x, g = X + r.uniform(0, PX), (int(r.integers(70, 112)), int(r.integers(118, 152)), int(r.integers(48, 70)), 255)
            for k in range(5): d.line((x, Y + PX * .03, x + (k - 2) * PX * .045, Y - PX * r.uniform(.08, .2)), fill=g, width=max(2, int(PX * .03)))
    dark = Image.new("RGBA", im.size, (24, 18, 26, 0)); dark.putalpha(Image.fromarray(np.where(np.kron(wall, np.ones((PX, PX), bool)), 0, np.asarray(sh.filter(ImageFilter.GaussianBlur(PX * .1)))).astype(np.uint8))); im.alpha_composite(dark); return im


def treads(im, boxes, PX, rock, colour=(186, 172, 150)):
    """Broad worn stone stairs in boxes (x0, y0, x1, y1, across) of pixels, between two low stone kerbs."""
    H, W = im.height, im.width; a = np.asarray(im.convert("RGB")).astype(np.float32).copy(); g = _grain(rock, H, W); r = np.random.default_rng(12)
    for x0, y0, x1, y1, across in boxes:
        n = (x1 - x0 if across else y1 - y0); m = (y1 - y0 if across else x1 - x0); step = PX / 3; t = np.arange(n) % step / step; row = (np.arange(n) // step).astype(int)
        lum = np.where(t < .70, 1.05 - .10 * t, .60 + .12 * (1 - t)); lum[t < .09] = 1.22; lum = lum * (1 + r.normal(0, .025, row.max() + 1))[row]; q = np.repeat(lum[:, None], m, 1)
        for k in range(row.max() + 1):  # joints between the slabs, and the hollow that feet have worn
            ys = np.nonzero(row == k)[0]
            for j in r.uniform(.12, .88, max(1, int(m / PX))): j = int(j * m); q[ys[0]:ys[-1] + 1, j:j + max(2, int(PX * .03))] *= .72
        q = q * (1 + .06 * np.sin(np.linspace(0, math.pi, m)))[None, :]; e = int(PX * .15); q[:, :e] = 1.12; q[:, -e:] = 1.12; q[:, e:e + int(PX * .07)] *= .66; q[:, -e - 3:-e] *= .7; q[:, :2] = q[:, -2:] = .55
        for k in range(0, n, int(PX * .62)): q[k:k + 3, :e] *= .7; q[k:k + 3, -e:] *= .7
        if across: q = q.T
        a[y0:y1, x0:x1] = np.array(colour, np.float32) * q[..., None] * g[y0:y1, x0:x1]
    return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)).convert("RGBA")


def gorge(land, PX, rock, wob, river=None, A=3):
    """Looking down into a deep gorge: a rock wall falling away from the land's edge, and far below, in blue haze, the valley floor with
    its river, gravel banks and trees as small as moss. river: its bends, [(x, y), ...] in tiles; without them it follows the cliff."""
    H, W = land.shape; q = 8; up = lambda m, how=Image.BICUBIC: np.asarray(Image.fromarray(m.astype(np.float32)).resize((W, H), how)); r = np.random.default_rng(8)
    noise = lambda s, seed: (lambda n: n / n.std())(ndi.gaussian_filter(np.random.default_rng(seed).standard_normal((H // q + 1, W // q + 1)), PX / q * s))[: len(land[::q]), : len(land[0, ::q])]
    d0 = ndi.distance_transform_edt(~land[::q, ::q]) * q / PX; far = up(d0); soft = up(ndi.gaussian_filter(d0, PX / q * .9) + noise(1.6, 3) * .22); lumpy = up(noise(.8, 5))
    from scipy.interpolate import splev, splprep
    if river:  # a smooth line through its bends
        px, py = splev(np.linspace(0, 1, 600), splprep(np.array(river, float).T, s=0, k=min(3, len(river) - 1))[0]); m = Image.new("L", (W // q + 1, H // q + 1), 255)
        ImageDraw.Draw(m).line([((x + A) * PX / q, (y + A) * PX / q) for x, y in zip(px, py)], fill=0, width=1); soft = 4.0 + up(ndi.gaussian_filter(ndi.distance_transform_edt(np.asarray(m) > 0) * q / PX, 1.1)[: len(d0), : len(d0[0])]) + up(noise(1, 4)) * .05
    small = np.asarray(Image.fromarray(np.clip(rock, 0, 255).astype(np.uint8)).resize((rock.shape[1] // 3, rock.shape[0] // 3), Image.LANCZOS)).astype(np.float32); tex = np.tile(small, (H // small.shape[0] + 1, W // small.shape[1] + 1, 1))[:H, :W].mean(-1); tex = blur(tex - tex.mean(), 1.6)
    floor = np.array([92, 112, 128], np.float32) + (lumpy * 5 + tex * .30)[..., None]  # scree and meadow, a long way down
    wood = np.zeros((H, W), np.float32); im = Image.fromarray(np.zeros((H, W), np.uint8)); d = ImageDraw.Draw(im); lit = Image.fromarray(np.zeros((H, W), np.uint8)); dl = ImageDraw.Draw(lit)
    for _ in range(int(H * W / PX / PX * 16)):  # the woods: clumps of tiny round trees
        x, y = int(r.integers(W)), int(r.integers(H)); s = PX * r.uniform(.07, .15)
        if lumpy[y, x] > .55 and abs(soft[y, x] - 4.0) > .62: d.ellipse((x - s, y - s, x + s, y + s), fill=255); dl.ellipse((x - s * .7, y - s * .85, x + s * .35, y + s * .1), fill=255)
    wood, lit = (blur(np.asarray(i).astype(np.float32) / 255, 2)[..., None] for i in (im, lit))
    floor = floor * (1 - wood) + np.array([58, 88, 92], np.float32) * wood; floor += lit * 16
    away = np.abs(soft - 4.0) + lumpy * .05; bank = np.clip((.50 - away) / .22, 0, 1)[..., None] * .8; wet = np.clip((.28 - away) / .09, 0, 1)[..., None]
    floor = floor * (1 - bank) + np.array([136, 146, 150], np.float32) * bank; floor = floor * (1 - wet) + (np.array([112, 158, 178], np.float32) + np.clip(lumpy, 0, 1)[..., None] * 26) * wet
    t = np.clip((far + wob * .06) / 2.3, 0, 1); ledge = t * 4 - np.floor(t * 4)  # the wall: four broken shelves, darkest right under the edge
    wall = np.array([86, 78, 80], np.float32) * (.42 + .62 * t)[..., None] + (tex * .55 + np.exp(-((ledge - .9) / .09) ** 2) * 15 - np.exp(-(ledge / .16) ** 2) * 12)[..., None]
    k = np.clip((t - .62) / .38, 0, 1)[..., None]; k = k * k * (3 - 2 * k); wall = wall * (1 - .45 * t[..., None]) + np.array([92, 112, 128], np.float32) * .45 * t[..., None]
    return wall * (1 - k) + floor * k


def under(im, raw, city, A, PX, rock, cloud=None):
    """cloud: the sky texture, laid right up to the land's own edge, so no white ring is left between the two.
    Paints cliff faces below the land's edge (where it stands over cloud), stair treads, and shade on lower terraces."""
    th, tw = len(raw), len(raw[0]); a = np.asarray(im.convert("RGB")).astype(np.float32).copy(); H, W = a.shape[:2]
    sky = np.array([[k == city.get("drop", "cloud") for k in r] for r in raw]); r = np.random.default_rng(4)
    big = np.pad(sky, A, mode="edge"); mask = np.asarray(Image.fromarray((~big).astype(np.uint8) * 255).resize((W, H), Image.BILINEAR)).astype(np.float32) / 255
    wob = ndi.gaussian_filter(r.standard_normal((H // 8, W // 8)), 3); wob = np.asarray(Image.fromarray((wob / wob.std()).astype(np.float32)).resize((W, H), Image.BILINEAR))
    land = blur(mask, PX * .12) + wob * .05 > .5
    if sky.any() and city.get("drop") == "cliff": a = np.where(land[..., None], a, gorge(land, PX, rock, wob, city.get("river"), A))
    if cloud is not None and sky.any() and city.get("drop", "cloud") == "cloud":
        wob2 = ndi.gaussian_filter(r.standard_normal((H // 8, W // 8)), 4); wob2 = np.asarray(Image.fromarray((wob2 / wob2.std()).astype(np.float32)).resize((W, H), Image.BILINEAR))
        built = np.pad(np.array([[k in ("plank", "bridge", "steps", "stonewall") for k in row] for row in raw]), A, mode="edge"); built = np.kron(built, np.ones((PX, PX), bool)); land = (blur(np.kron(~big, np.ones((PX, PX), np.float32)), PX * .30) + wob * .05 + wob2 * .07 > .5) | built  # wandering, but never where something is built
        soft = np.clip(ndi.gaussian_filter(land.astype(np.float32), 1.1), 0, 1)[..., None]; a = cloud * (1 - soft) + a * soft
    if sky.any() and city.get("drop") == "cliff": a = np.where(land[..., None], a, gorge(land, PX, rock, wob, city.get("river"), A))
    if sky.any() and city.get("cliff", 2.2):
        depth = np.zeros((H, W), np.float32); run = np.full(W, 1e6, np.float32)  # how far below the land's lower edge each pixel is, straight down
        for y in range(H): run = np.where(land[y], 0, run + 1); depth[y] = run
        tall = city.get("cliff", 2.2) * PX * (1 + wob * .10); face = (depth > 0) & (depth < tall)
        t = np.clip(depth / np.maximum(tall, 1), 0, 1); rk = np.tile(rock, (H // rock.shape[0] + 1, W // rock.shape[1] + 1, 1))[:H, :W]
        streak = np.asarray(Image.fromarray(ndi.gaussian_filter(r.standard_normal((H // 8, W // 2)), (PX / 16, 1.1)).astype(np.float32)).resize((W, H), Image.BILINEAR)); streak = streak / streak.std() * 13
        cliff = (rk * .55 + np.array(city.get("cliffcolour", [112, 98, 84])) * .45) * (1.02 - .55 * t)[..., None] + (streak + np.sin(depth / PX * 9 + wob * 2.2) * 7)[..., None]
        mist = np.clip((t - .55) / .45, 0, 1)[..., None] ** 1.3; lip = np.exp(-depth / (PX * .06))[..., None]
        a = np.where(face[..., None], (cliff * (1 - mist) + a * mist) * (1 - .45 * lip), a)
        inside = ndi.distance_transform_edt(land) / PX; a *= np.where(land, 1 - .30 * np.exp(-inside * 7), 1)[..., None]  # the rounded edge of the land itself
    if city.get("rise"):  # rock walls standing up behind the land: a lit, streaky face, dark at its foot, with a bright lip on top
        big = np.array([[k == "rock" for k in r] for r in raw]); lab, n = ndi.label(big); big &= np.isin(lab, [i for i in range(1, n + 1) if (lab == i).sum() > 5])
        m = np.asarray(Image.fromarray(np.pad(big, A, mode="edge").astype(np.uint8) * 255).resize((W, H), Image.BILINEAR)).astype(np.float32) / 255
        rk = blur(m, PX * .12) + wob * .05 > .5; up = np.zeros((H, W), np.float32); run = np.full(W, 1e6, np.float32)
        for y in range(H - 1, -1, -1): run = np.where(rk[y], run + 1, 0); up[y] = run
        tall = city["rise"] * PX * (1 + wob * city.get("crag", .16)); face = (up > 0) & (up < tall); t = np.clip(up / tall, 0, 1)[..., None]
        streak = np.asarray(Image.fromarray(ndi.gaussian_filter(r.standard_normal((H // 8, W // 2)), (PX / 16, 1.3)).astype(np.float32)).resize((W, H), Image.BILINEAR)); streak = streak / streak.std() * 11
        wall = np.array(city.get("wallcolour", [118, 104, 94])) * (.55 + .55 * t) + (streak + np.sin(up / PX * 7 + wob * 2) * 6)[..., None]; lip = np.exp(-np.abs(tall - up) / (PX * .05))[..., None] * (rk[..., None])
        a = np.where(face[..., None], a * .25 + wall * .75, a) + lip * 38; near = ndi.distance_transform_edt(~rk) / PX; a *= np.where(rk, 1, 1 - .42 * np.exp(-near * 3.2))[..., None]
    im = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)).convert("RGBA"); lay = Image.new("RGBA", im.size, (30, 24, 48, 0)); d = ImageDraw.Draw(lay)
    for x0, y0, x1, y1, dark in city.get("shade", []): d.rectangle(((x0 + A) * PX, (y0 + A) * PX, (x1 + A) * PX, (y1 + A) * PX), fill=(30, 24, 48, int(dark * 255)))
    la = np.array(lay.filter(ImageFilter.GaussianBlur(PX * .25))); la[..., 3] = np.where(land, la[..., 3], 0); im.alpha_composite(Image.fromarray(la)); d = ImageDraw.Draw(im, "RGBA")
    if city.get("edge") == "dunes":  # the rock that joins the map's edge is open desert, the same dunes as round the old town (surround.py)
        import surround
        m = surround.from_border(np.pad(np.array([[k == "rock" for k in r_] for r_ in raw]), A, mode="edge")); m = np.asarray(Image.fromarray(m.astype(np.uint8) * 255).resize((W, H), Image.BILINEAR)).astype(np.float32) / 255
        m = np.clip((blur(m, PX * .22) + wob * .06 - .5) * 7 + .5, 0, 1)[..., None]; a = np.asarray(im.convert("RGB")).astype(np.float32)
        lee = 1 - .22 * np.clip(blur(1 - m[..., 0], PX * .3) * 2, 0, 1)[..., None] * m; a = a * (1 - m) + surround.dunes(H, W, (247, 205, 128), (226, 166, 88), (170, 108, 58), 21 + len(raw[0]) + sum(map(ord, "".join(raw[th // 2]))) % 50, PX) * lee * m
        im = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)).convert("RGBA"); d = ImageDraw.Draw(im, "RGBA")
    at = lambda x, y: raw[min(max(y, 0), th - 1)][min(max(x, 0), tw - 1)]
    if city.get("stone"):  # stairs as broad stone steps, each flight drawn whole
        st = np.array([[at(x, y) == "steps" for x in range(-A, tw + A)] for y in range(-A, th + A)]); boxes = []
        while st.any():
            y0, x0 = (int(v) for v in np.argwhere(st)[0]); x1, y1 = x0, y0
            while x1 + 1 < st.shape[1] and st[y0, x1 + 1]: x1 += 1
            while y1 + 1 < st.shape[0] and st[y1 + 1, x0:x1 + 1].all(): y1 += 1
            st[y0:y1 + 1, x0:x1 + 1] = False; boxes.append((x0 * PX, y0 * PX, (x1 + 1) * PX, (y1 + 1) * PX, any(a0 <= x0 - A <= a1 and b0 <= y0 - A <= b1 for a0, b0, a1, b1 in city.get("sideways", []))))
        im = treads(im, boxes, PX, rock); d = ImageDraw.Draw(im, "RGBA")
        for y in range(-A, th + A):  # rope rails along both sides of a bridge
            x = -A
            while x < tw + A:
                n = x
                while n < tw + A and at(n, y) == "bridge": n += 1
                if n - x >= 2:
                    for dy in ((0,) if at(x, y - 1) != "bridge" else ()) + ((1,) if at(x, y + 1) != "bridge" else ()):
                        X0, X1, Y = (x + A) * PX, (n + A) * PX, (y + A + dy) * PX - PX * .06; m = max(1, round((X1 - X0) / PX / 1.5)); w = (X1 - X0) / m; hi = PX * .52
                        for i in range(m): pts = [(X0 + w * (i + t / 10), Y - hi + math.sin(t / 10 * math.pi) * PX * .2) for t in range(11)]; [d.line((px, py, px, Y), fill=(150, 116, 74, 255), width=max(2, int(PX * .03))) for px, py in pts[2:-1:2]]; d.line(pts, fill=(92, 64, 40, 255), width=max(3, int(PX * .07))); d.line([(px, py - 1) for px, py in pts], fill=(190, 152, 100, 255), width=max(1, int(PX * .025)))
                        for i in range(m + 1): px = min(X1 - PX * .06, max(X0 + PX * .06, X0 + w * i)); d.rounded_rectangle((px - PX * .07, Y - hi - PX * .1, px + PX * .07, Y + PX * .08), 4, fill=(112, 76, 46, 255), outline=(56, 36, 22, 255), width=2)
                x = max(n, x + 1)
        return im
    sr, sg, sb = city["grade"].get("steps", (180, 170, 154))  # a place's own stone
    dk = (int(sr * .58), int(sg * .55), int(sb * .54))
    for y in range(-A, th + A):  # stairs: lit treads, dark risers, carrying on past the map's edge
        for x in range(-A, tw + A):
            if at(x, y) != "steps": continue
            S1, S0, S2 = map(tuple, city.get("stair", ((sr, sg, sb), dk, (min(255, sr + 42), min(255, sg + 44), min(255, sb + 46))))); tint = lambda c, v: tuple(int(q + v) for q in c)  # treads, risers, lit edges: grey stone unless the district says stair=(...)
            X, Y = (x + A) * PX, (y + A) * PX; across = any(x0 <= x <= x1 and y0 <= y <= y1 for x0, y0, x1, y1 in city.get("sideways", []))
            for i in range(4):
                o = i * PX / 4; v = int(r.integers(-7, 8))
                if across: d.rectangle((X + o, Y, X + o + PX / 4, Y + PX), fill=tint(S1, v - 6)); d.rectangle((X + o, Y, X + o + PX * .09, Y + PX), fill=S0); d.line((X + o + PX * .11, Y, X + o + PX * .11, Y + PX), fill=S2, width=4)
                else: d.rectangle((X, Y + o, X + PX, Y + o + PX / 4), fill=tint(S1, v)); d.rectangle((X, Y + o + PX * .18, X + PX, Y + o + PX / 4), fill=S0); d.line((X, Y + o + 2, X + PX, Y + o + 2), fill=S2, width=3)
            for dy, oy in ((-1, -6), (1, PX - 8)):  # low walls beside a flight that runs sideways
                if across and at(x, y + dy) != "steps": d.rectangle((X, Y + oy, X + PX, Y + oy + 14), fill=S0); d.rectangle((X, Y + oy, X + PX, Y + oy + 8), fill=tint(S1, 20))
            for dx, ox in ((-1, 0), (1, PX - 8)):
                if not across and at(x + dx, y) != "steps": d.rectangle((X + ox, Y, X + ox + 8, Y + PX), fill=(84, 74, 66))
    return im


def trim(im, D, A, k):
    """Takes the white rim off the houses of a finished painting: off each walk-behind front, and off the ground under it (im), which gets a dark, stony edge."""
    a = np.asarray(im.convert("RGB")).astype(np.float32).copy(); r = np.random.default_rng(5); stone = np.array([84, 78, 74], np.float32) + ndi.gaussian_filter(r.standard_normal(a.shape[:2]), 2)[..., None] * 26
    for f in json.load(open(D + "fronts.json")):
        q = np.array(Image.open(D + f["f"]).convert("RGBA")); s = f["k"] * k; h, w = q.shape[:2]; X, Y = int((f["x"] + A) * k), int((f["y"] + A) * k); on = q[..., 3] > 100
        near = on & (ndi.distance_transform_edt(np.pad(on, 1))[1:-1, 1:-1] < 16); white = near & (q[..., :3].min(-1) > 243); lab, n = ndi.label(white); touch = np.unique(lab[ndi.binary_dilation(~np.pad(on, 1), iterations=3)[1:-1, 1:-1] & white])
        bad = ndi.binary_dilation(np.isin(lab, touch[touch > 0]), iterations=2) & near; q[..., 3][bad] = 0; Image.fromarray(q).save(D + f["f"], quality=90, method=4)
        P = 12; m = np.asarray(Image.fromarray(np.pad((on & ~bad).astype(np.uint8) * 255, int(P / s))).resize((int(w * s) + 2 * P, int(h * s) + 2 * P))) > 128  # the house as it now is, on the ground
        x0, y0 = max(0, X - P), max(0, Y - P); g = a[y0:Y - P + m.shape[0], x0:X - P + m.shape[1]]; m = m[y0 - (Y - P):, x0 - (X - P):][: g.shape[0], : g.shape[1]]
        rim = ~m & (ndi.distance_transform_edt(~m) < 22) & (g.min(-1) > 168); rim = ndi.gaussian_filter(ndi.binary_dilation(rim, iterations=2).astype(np.float32) * ~m, .8)[..., None]; g[:] = g * (1 - rim) + stone[y0:y0 + g.shape[0], x0:x0 + g.shape[1]] * rim
    return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)).convert("RGBA")


def join(mid, ways, stairs=(), things=(), src=None, stone=False, rims=False, soft=.05, patch=(), swaps=()):
    """Paints new ways onto a finished painting, where a city joins an old town.
    ways: [(x0, y0, x1, y1)] in tiles, stone: worn stone steps on a buttress of rock; laid with the stones of the path at src (a box in tiles of that same painting), or at a box of its own given fifth;
    stairs: boxes of stair treads; things: [(picture, x, foot y, width)]. Keeps the untouched original in ~/code/god-lee-private/art/city-backup."""
    P = "public-godlee/painted"; e = json.load(open(f"{P}/index.json"))[mid]; f = f"{P}/{e['dir']}{e['ground']}"; keep = os.path.expanduser(f"~/code/god-lee-private/art/city-backup/{mid}.webp")
    if not os.path.exists(keep): os.makedirs(os.path.dirname(keep), exist_ok=True); Image.open(f).save(keep, lossless=True)
    im = Image.open(keep).convert("RGBA"); A = e.get("apron", 0); k = im.width / (e["space"][0] / e["S"] + 2 * A); box = lambda b: tuple(int((v + A) * k) for v in b); r = np.random.default_rng(2)
    if rims: im = trim(im, f"{P}/{e['dir']}", A, k)
    if ways:
        s = np.asarray(im.crop(box(src)).convert("RGB")); m = np.zeros((im.height, im.width), np.float32); tex = np.zeros((im.height, im.width, 3), np.float32)
        for b in ways:
            x0, y0, x1, y1 = box(b[:4]); s = np.asarray(im.crop(box(b[4] if len(b) > 4 else src)).convert("RGB")); X0, Y0, X1, Y1 = x0, y0, x1, y1; x0, y0, x1, y1 = max(0, x0 - int(k)), max(0, y0 - int(k)), min(im.width, x1 + int(k)), min(im.height, y1 + int(k)); t = np.concatenate([s, s[:, ::-1]], 1); t = np.concatenate([t, t[::-1]], 0)  # at its own size, so its stones match the rest
            t = np.tile(t, ((y1 - y0) // t.shape[0] + 1, (x1 - x0) // t.shape[1] + 1, 1))[: y1 - y0, : x1 - x0]
            m[Y0:Y1, X0:X1] = 1; tex[y0:y1, x0:x1] = t  # stones a little past the edge, so it can wander
        wob = ndi.gaussian_filter(r.standard_normal(m.shape), k * .12); m = ndi.gaussian_filter(m, k * soft);         rock = np.asarray(im.convert("RGB")).astype(np.float32); m = np.clip((ndi.gaussian_filter(m, k * .10) + wob / wob.std() * (.24 if soft < .1 else .07) - .5) * 5 + .5, 0, 1); m = ndi.gaussian_filter(m, 1.6) * (tex.sum(-1) > 0)
        dark = ndi.gaussian_filter((ndi.gaussian_filter(rock, (k * .1, k * .1, 0)).mean(-1) < 100).astype(np.float32), k * .1)  # rock beside it: an inked edge and a shadow, as round the rest of the town
        tex = tex * (1 - .45 * np.clip(dark * 1.6, 0, 1) * (1 - np.clip((m - .5) * 2, 0, 1)))[..., None]; ink = (np.clip(1 - np.abs(m - .5) * 2.6, 0, 1) * np.clip(dark * 2.2 - .3, 0, 1))[..., None]
        im = Image.fromarray(np.clip((rock * (1 - m[..., None]) + tex * m[..., None]) * (1 - ink) + np.array([34, 28, 28]) * ink, 0, 255).astype(np.uint8)).convert("RGBA")
    for b in patch:  # pale scraps of an older painting showing at the edge of the cobbles: the same cobbles over them
        x0, y0, x1, y1 = (max(0, v) for v in box(b)); y1 = min(y1, im.height); x1 = min(x1, im.width); s = np.asarray(im.crop(box(src)).convert("RGB")).astype(np.float32); t = np.concatenate([s, s[:, ::-1]], 1); t = np.concatenate([t, t[::-1]], 0)
        t = np.tile(t, ((y1 - y0) // t.shape[0] + 1, (x1 - x0) // t.shape[1] + 1, 1))[: y1 - y0, : x1 - x0]; g = np.asarray(im.crop((x0, y0, x1, y1)).convert("RGB")).astype(np.float32); sat = g.max(-1) - g.min(-1)
        pale = ndi.gaussian_filter(((g.mean(-1) > 142) & (sat < 34)).astype(np.float32), k * .09); m = np.clip((pale - .16) * 7, 0, 1); yy, xx = np.mgrid[0:m.shape[0], 0:m.shape[1]]; edge = np.minimum(np.minimum(xx + (x0 == 0) * 999, m.shape[1] - xx + (x1 == im.width) * 999), np.minimum(yy, m.shape[0] - yy)) / (k * .25)
        m = (m * np.clip(edge, 0, 1))[..., None]; im.paste(Image.fromarray((g * (1 - m) + t * m).astype(np.uint8)), (x0, y0))
    d = ImageDraw.Draw(im, "RGBA")
    if stone and stairs:  # a buttress of rock under the stair, falling away into the cloud, and proper stone steps
        P = int(k); rock = _stones(P * 6, P * 6, P, (150, 136, 120), 9)
        for b in stairs:
            x0, y0, x1, y1 = box(b); pad = int(k * .55); top = y0 + int((y1 - y0) * .30); hgt = im.height - top; W_ = x1 - x0 + 2 * pad; yy, xx = np.mgrid[0:hgt, 0:W_].astype(np.float32)
            wob = ndi.gaussian_filter(r.standard_normal((hgt, W_)), k * .16); wob = wob / wob.std() * k * .10; edge = np.minimum(xx, W_ - xx) + wob - np.clip(yy / hgt, 0, 1) * k * .22; a_ = np.clip(edge / 5, 0, 1) * np.clip(yy / (k * .25), 0, 1) * np.clip((hgt - yy + wob) / (k * 1.1), 0, 1)
            t = np.tile(rock, (hgt // rock.shape[0] + 1, W_ // rock.shape[1] + 1, 1))[:hgt, :W_] * (1.0 - .35 * yy / hgt)[..., None] * (.72 + .28 * np.clip(edge / (k * .4), 0, 1))[..., None]
            im.alpha_composite(Image.fromarray(np.dstack([np.clip(t, 0, 255), a_ * 255]).astype(np.uint8), "RGBA"), (x0 - pad, top))
        im = treads(im, [(*box(b), False) for b in stairs], P, np.clip(rock, 0, 255)); d = ImageDraw.Draw(im, "RGBA")
    for b in stairs if not stone else ():
        x0, y0, x1, y1 = box(b); d.rectangle((x0 - 8, y0, x1 + 8, y1), fill=(84, 74, 66)); n = max(1, round((y1 - y0) / k * 4)); h = (y1 - y0) / n
        for i in range(n): v = int(r.integers(-7, 8)); Y = y0 + i * h; d.rectangle((x0, Y, x1, Y + h * .72), fill=(182 + v, 172 + v, 156 + v)); d.rectangle((x0, Y + h * .72, x1, Y + h), fill=(104, 94, 84)); d.line((x0, Y + 2, x1, Y + 2), fill=(222, 214, 200), width=3)
    for pic, x, y, w in things:
        q = picture(pic); q = q.resize((int(w * k), int(q.height * w * k / q.width)), Image.LANCZOS); im.alpha_composite(q, (int((x + A) * k), int((y + A) * k) - q.height))
    if swaps:  # pictures that appear once a flag is set (as District.swap): (picture, x, foot y, width, flag)
        ix = json.load(open(f"{P}/index.json")); ix[mid]["builds"] = []
        for i, (pic, x, y, w, flag) in enumerate(swaps): q = picture(pic); q = q.resize((round(w * 96), round(q.height * w * 96 / q.width)), Image.LANCZOS); q.save(f"{P}/{e['dir']}swap{i}.webp", quality=86, method=4); ix[mid]["builds"].append({"file": f"swap{i}.webp", "x": round(x + w / 2, 3), "y": y, "h": round(q.height / 96, 3), "flag": flag})
        json.dump(ix, open(f"{P}/index.json", "w"), indent=1)
    im.convert("RGB").save(f, quality=86, method=4); print(mid, "joined", os.path.getsize(f) // 1024, "KB")


# ---------------------------------------------------------------- townsfolk
def pack(pics, width=2048, gap=2):
    """Lays pictures {key: image} out on one sheet. Returns the sheet and where each one is."""
    x = y = row = 0; at = {}
    for key, q in sorted(pics.items(), key=lambda e: -e[1].height):
        if x + q.width > width: x, y, row = 0, y + row + gap, 0
        at[key] = [x, y, q.width, q.height]; x += q.width + gap; row = max(row, q.height)
    sheet = Image.new("RGBA", (width, y + row), (0, 0, 0, 0))
    for key, q in pics.items(): sheet.paste(q, tuple(at[key][:2]))
    return sheet, at


def face(im):
    """Where a figure's face is, and its skin colour: (x0, y0, x1, y1), rgb. The biggest patch of skin near the top."""
    a = np.asarray(im.convert("RGBA")).astype(np.float32); H, W = a.shape[:2]; n = int(H * .36); q = a[:n]; r, g, b = q[..., 0], q[..., 1], q[..., 2]; mx = q[..., :3].max(-1); sat = (mx - q[..., :3].min(-1)) / np.maximum(mx, 1)
    m = (q[..., 3] > 200) & (r > 135) & (r > g + 8) & (g > b) & (sat > .10) & (sat < .58) & (r - b < 150); m = ndi.binary_opening(m, iterations=max(1, H // 210)); lab, k = ndi.label(m)
    if not k: return None, None
    sl = ndi.find_objects(lab); size = ndi.sum(m, lab, range(1, k + 1)); ax = np.nonzero(a[: H // 2, :, 3].max(0) > 128)[0].mean()
    i = max(range(k), key=lambda i: size[i] * (1.0 - .9 * min(1, sl[i][0].start / n)) * (1 - .5 * min(1, abs((sl[i][1].start + sl[i][1].stop) / 2 - ax) / (W / 2))))
    ys, xs = np.nonzero(lab == i + 1); x0, x1 = np.percentile(xs, 3), np.percentile(xs, 97); y0, y1 = ys.min(), ys.min() + min(np.percentile(ys, 99) - ys.min(), (x1 - x0) * 1.35)
    return (float(x0), float(y0), float(x1), float(y1)), np.median(q[lab == i + 1][:, :3], 0)


def _near(rgb, ref, wide):
    """How much each pixel is the colour ref, in any light: 1 the same, 0 not."""
    lum = rgb.mean(-1, keepdims=True); c = rgb / np.maximum(lum, 12); d = np.abs(c - ref / max(ref.mean(), 12)).sum(-1); return np.clip((wide - d) / (wide * .35), 0, 1)


def _hat(d, kind, col, f, k):
    """Draws something to wear. f: the face box; k: pixels to a hundredth of the face's width."""
    x0, y0, x1, y1 = f; cx, w, h = (x0 + x1) / 2, x1 - x0, y1 - y0; ln = max(2, int(w * .035)); c = tuple(int(v) for v in rgbof(col)); dk = tuple(int(v * .62) for v in c); lt = tuple(min(255, int(v * 1.25)) for v in c)
    if kind == "wool":  # a knitted hat with ear flaps and a bobble
        d.pieslice((cx - w * .74, y0 - h * .62, cx + w * .74, y0 + h * .62), 180, 360, fill=c, outline=INK, width=ln); [d.arc((cx - w * .74 + i * w * .16, y0 - h * .58, cx + w * .74 - i * w * .16, y0 + h * .58), 182, 358, fill=dk, width=max(1, ln // 2)) for i in (1, 2, 3)]
        for sx in (-1, 1): d.polygon([(cx + sx * w * .74, y0 - h * .04), (cx + sx * w * .52, y0 - h * .04), (cx + sx * w * .58, y0 + h * .46), (cx + sx * w * .70, y0 + h * .46)], fill=c, outline=INK)
        d.rounded_rectangle((cx - w * .76, y0 - h * .14, cx + w * .76, y0 + h * .06), h * .08, fill=lt, outline=INK, width=ln); d.ellipse((cx - w * .16, y0 - h * .80, cx + w * .16, y0 - h * .54), fill=lt, outline=INK, width=ln)
    elif kind == "felt":  # a round felt hat with a turned-up brim
        d.rounded_rectangle((cx - w * .48, y0 - h * .62, cx + w * .48, y0 + h * .02), h * .24, fill=c, outline=INK, width=ln); d.rounded_rectangle((cx - w * .80, y0 - h * .14, cx + w * .80, y0 + h * .05), h * .09, fill=dk, outline=INK, width=ln); d.line((cx - w * .46, y0 - h * .20, cx + w * .46, y0 - h * .20), fill=(226, 184, 96), width=ln * 2)
    elif kind == "straw":  # a wide sun hat
        d.ellipse((cx - w * 1.18, y0 - h * .20, cx + w * 1.18, y0 + h * .16), fill=c, outline=INK, width=ln); d.pieslice((cx - w * .56, y0 - h * .62, cx + w * .56, y0 + h * .44), 180, 360, fill=c, outline=INK, width=ln); d.rectangle((cx - w * .54, y0 - h * .19, cx + w * .54, y0 - h * .07), fill=dk)
    elif kind == "scarf":  # a headscarf
        d.pieslice((cx - w * .72, y0 - h * .46, cx + w * .72, y0 + h * .58), 178, 362, fill=c, outline=INK, width=ln); [d.ellipse((cx + dx * w - w * .05, y0 + dy * h - w * .05, cx + dx * w + w * .05, y0 + dy * h + w * .05), fill=lt) for dx, dy in ((-.4, -.12), (-.14, -.28), (.16, -.24), (.42, -.1), (0, -.06))]
    elif kind == "band":  # a woven headband
        d.rounded_rectangle((cx - w * .60, y0 - h * .06, cx + w * .60, y0 + h * .09), h * .05, fill=c, outline=INK, width=max(1, ln // 2)); [d.rectangle((cx + i * w * .2 - w * .04, y0 - h * .03, cx + i * w * .2 + w * .04, y0 + h * .06), fill=(238, 214, 150)) for i in (-2, -1, 0, 1, 2)]
    elif kind == "basket":  # over the whole head, for somebody who is hiding
        d.polygon([(cx - w * .62, y0 - h * .52), (cx + w * .62, y0 - h * .52), (cx + w * .86, y1 + h * .04), (cx - w * .86, y1 + h * .04)], fill=c, outline=INK)
        for i in range(7): y = y0 - h * .52 + i * (h * 1.56) / 7; e = w * (.62 + .24 * i / 7); [d.rectangle((cx - e + j * e / 4 + (e / 8 if i % 2 else 0), y + ln, cx - e + (j + .8) * e / 4 + (e / 8 if i % 2 else 0), y + h * .19), fill=lt if (i + j) % 2 else dk) for j in range(8 if not i % 2 else 7)]
        d.rounded_rectangle((cx - w * .92, y1 - h * .04, cx + w * .92, y1 + h * .12), h * .06, fill=dk, outline=INK, width=ln)
    elif kind == "glasses":
        y = y0 + h * .50
        for sx in (-1, 1): d.ellipse((cx + sx * w * .24 - w * .19, y - w * .17, cx + sx * w * .24 + w * .19, y + w * .17), outline=c + (255,), width=ln, fill=(255, 255, 255, 46))
        d.line((cx - w * .06, y, cx + w * .06, y), fill=c, width=ln)
    elif kind == "beard":
        d.pieslice((cx - w * .40, y0 + h * .34, cx + w * .40, y0 + h * 1.42), 8, 172, fill=c, outline=INK, width=max(1, ln // 2)); d.ellipse((cx - w * .15, y0 + h * .80, cx + w * .15, y0 + h * .90), fill=(168, 84, 70))
    elif kind == "moustache":
        for sx in (-1, 1): d.pieslice((cx + min(0, sx) * w * .36 - w * .02, y0 + h * .62, cx + max(0, sx) * w * .36 + w * .02, y0 + h * .94), 180, 360, fill=c, outline=INK, width=max(1, ln // 2))


def dress(im, o):
    """One figure made into somebody new. hue, light: their clothes; hair=rrggbb: the colour of the hair (or hat) they have;
    bare=True: bare arms and legs, so look for skin in shadow as well (brown clothes may count as skin: only where it's needed);
    swap=[(rrggbb, rrggbb)]: a beard or hair of one colour for another; long: how far down long hair goes; pale: dyes white cloth;
    erase=[boxes]: something they were holding, taken away; wear=[(kind, rrggbb), ...]: basket, wool, felt, straw, scarf, band, glasses, beard, moustache; flip: facing the other way;
    face=(x0, y0, x1, y1): where the face is, if it isn't found right. Skin, wherever it shows, is left alone.
    Returns the picture and how many pixels taller the hat has made it."""
    im = im.convert("RGBA"); f, skin = face(im); a = np.array(im).astype(np.float32)
    for x0, y0, x1, y1 in o.get("erase", ()): a[y0:y1, x0:x1, 3] = 0
    if o.get("erase"): lab, _ = ndi.label(a[..., 3] > 60); a[..., 3] *= lab == np.bincount(lab[lab > 0]).argmax()  # and any scraps left of it
    if o.get("face"): x0, y0, x1, y1 = f = o["face"]; q = a[int(y0 + (y1 - y0) * .3):int(y1 - (y1 - y0) * .1), int(x0 + (x1 - x0) * .2):int(x1 - (x1 - x0) * .2)].reshape(-1, 4); q = q[q[:, 0] > 140]; skin = np.median(q[:, :3], 0) if len(q) else skin
    rgb = a[..., :3]; H, W = rgb.shape[:2]; yy, xx = np.mgrid[0:H, 0:W]
    mx = rgb.max(-1); sat = (mx - rgb.min(-1)) / np.maximum(mx, 1); isskin = _near(rgb, skin, o.get("skin", .20)) * (mx > skin.max() * .60) if skin is not None else 0;
    if o.get("bare"): isskin = np.maximum(isskin, _near(rgb, skin * (.74, .56, .50), .24) * (mx > skin.max() * .42))  # bare arms and legs in shadow too
    x0, y0, x1, y1 = f; fw = x1 - x0
    hd = (xx > x0 - fw * .62) & (xx < x1 + fw * .62) & (yy < y1 + (y1 - y0) * .10); inface = (xx > x0) & (xx < x1) & (yy > y0 + (y1 - y0) * .18) & (yy < y1); hairw = 0
    if o.get("hair"):
        spot = (np.abs(xx - (x0 + x1) / 2) < fw * .34) & (yy < y0 - (y1 - y0) * .06) & (yy > y0 - (y1 - y0) * .42) & (a[..., 3] > 220) & (mx > 24)
        if spot.sum() > 20:
            ref = np.median(rgb[spot], 0); to = _hex(o["hair"]); reach = ((yy < H * o["long"]) if o.get("long") else (yy < y1 + (y1 - y0) * .12) & (xx > x0 - fw) & (xx < x1 + fw)) & ~inface; reach = np.clip(ndi.gaussian_filter(reach.astype(np.float32), 2), 0, 1); l = rgb.mean(-1); close = _near(rgb, ref, .55 if ref.mean() > 60 else 1.1) * np.clip((ref.mean() * 2.1 + 30 - l) / 30, 0, 1)
            hairw = ndi.gaussian_filter(close * reach * (1 - isskin), .7); k = np.clip(l / max(ref.mean(), 26), .28, 1.9)[..., None]; rgb = rgb * (1 - hairw[..., None]) + np.clip(to * k, 0, 255) * hairw[..., None]
    for was, to in o.get("swap", ()):  # one colour for another round the head: a beard, or hair under a hat
        z = (yy < y1 + (y1 - y0) * 1.1) & (xx > x0 - fw * .9) & (xx < x1 + fw * .9) & ((yy > y0 + (y1 - y0) * .55) | ~((xx > x0) & (xx < x1))); ref = _hex(was); q = ndi.gaussian_filter(_near(rgb, ref, .62) * z * (1 - _near(rgb, skin, .16)), .6); k = np.clip(rgb.mean(-1) / ref.mean(), .3, 1.9)[..., None]
        rgb = rgb * (1 - q[..., None]) + np.clip(_hex(to) * k, 0, 255) * q[..., None]; hairw = np.maximum(hairw, q)
    w = np.clip((sat - .10) / .12, 0, 1) * (1 - isskin) * (1 - hd * 1.0) * (1 - hairw); w = ndi.gaussian_filter(w, .8)[..., None]
    rgb = rgb * (1 - w) + _hue(rgb, o.get("hue", 0)) * o.get("light", 1) * w
    if o.get("pale"): q = ndi.gaussian_filter(np.clip((.17 - sat) / .06, 0, 1) * np.clip((mx - 120) / 40, 0, 1) * (1 - hd) * (1 - isskin), .8)[..., None]; rgb = rgb * (1 - q) + rgb * _hex(o["pale"]) / 235 * q  # dyes white cloth
    a[..., :3] = np.clip(rgb, 0, 255); im = Image.fromarray(a.astype(np.uint8), "RGBA")
    up = 0
    if o.get("wear"):
        fh = y1 - y0; up = max(0, int(math.ceil(max({"wool": .84, "felt": .66, "straw": .66, "scarf": .5, "basket": .6}.get(k, 0) for k, _ in o["wear"]) * fh - y0)) + 2); side = int(max(0, fw * 1.25 - (x0 + x1) / 2, fw * 1.25 - (W - (x0 + x1) / 2))) if any(k == "straw" for k, _ in o["wear"]) else 0
        big = Image.new("RGBA", (W + 2 * side, H + up), (0, 0, 0, 0)); big.paste(im, (side, up)); lay = Image.new("RGBA", (big.width * 3, big.height * 3), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
        for kind, col in o["wear"]: _hat(d, kind, col, ((x0 + side) * 3, (y0 + up) * 3, (x1 + side) * 3, (y1 + up) * 3), 1)
        big.alpha_composite(lay.resize(big.size, Image.LANCZOS)); im = big
    return ImageOps.mirror(im) if o.get("flip") else im, up


def _shorter(im, legs, tall):
    k = tall / im.height; im = im.resize((max(1, round(im.width * k)), tall), Image.LANCZOS)
    if legs: legs = {**legs, **{q: round(legs[q] * k) for q in ("w", "h", "crotch", "knee", "bot")}, "split": round(legs["split"] * k, 1)}; legs.pop("stance", None)
    return im, legs


def hat(im, what, cx=.5, cy=.1, w=.5):
    """Puts something drawn here on a figure's head: its middle at (cx, cy) and its width w, as shares of the picture's width and height."""
    q = made(what); q = q.resize((max(1, int(im.width * w)), max(1, int(q.height * im.width * w / q.width))), Image.LANCZOS); up = max(0, int(q.height / 2 - cy * im.height)); out = Image.new("RGBA", (im.width, im.height + up), (0, 0, 0, 0)); out.paste(im, (0, up)); out.alpha_composite(q, (max(0, int(cx * im.width - q.width / 2)), max(0, int(cy * im.height - q.height / 2) + up))); return out


def people(figs, name="folk", tall=None):
    """Dresses painted figures in new colours, all on one sheet (<name>-folk.webp: the game's page may hold only 512 files),
    and lists them in public-godlee/painted/index.json (and their legs in rig.json).
    figs: {new look: dict(of=existing look, hue=degrees, light=1.0, h=height in tiles, src=a cut-out elsewhere, made=a thing
    drawn here, crop=only the top share of it, head=share of the height left alone, skinhue=(from, to) degrees that are skin, inside the boxes skinat=[(x0, y0, x1, y1), ...] (shares of the picture), skin=how bright skin is, still=no walking legs, boots=(colour, where they start), battle=a recruit, who
    keeps a picture of their own for the join card and the battle line; or for something drawn here, how it stands there:
    battle=dict(rig="beast", h=26, left=True)); fights=True if it is only ever seen in a fight}.
    new=True: dressed by dress() instead, which finds their skin by their own face and has hats, hair colours and beards.
    tall: nobody's picture is taller than this (a grown-up is about 220 pixels high on a television)."""
    P = "public-godlee/painted"; idx = json.load(open(f"{P}/index.json")); pe = idx["_people"]; D = f"{P}/{pe['dir']}"; rp = D + pe["rig"]; rig = json.load(open(rp)); pics = {}
    for look, o in figs.items():
        old = pe["figs"].get(o.get("of")); f = look + ".webp"; entry = {k: v for k, v in (old or {}).items() if k != "r"}
        if o.get("made"): im = made(o["made"]); entry = dict(h=o.get("h", 1), still=True)
        else:
            im = Image.open(os.path.expanduser(o["src"]) if o.get("src") else D + old["file"]).convert("RGBA")
            if old and old.get("r"): x, y, w, h = old["r"]; im = im.crop((x, y, x + w, y + h))
        legs = rig.get(o["of"] if old.get("r") else old["file"]) if old else None
        if o.get("new"):
            im, up = dress(im, o); n = im.height - up
            if legs: legs = {k: v for k, v in legs.items() if k != "stance"} if o.get("flip") else dict(legs); legs.update(w=im.width, h=im.height, crotch=legs["crotch"] + up, knee=legs["knee"] + up, bot=legs["bot"] + up, split=im.width - legs["split"] if o.get("flip") else legs["split"] + (im.width - legs["w"]) / 2)
            o = {**o, "h": round(o.get("h", entry["h"]) * (n + up) / n, 3)}
        elif not o.get("made"):
            a = np.array(im).astype(np.float32); rgb = a[..., :3]; mx, mn = rgb.max(-1), rgb.min(-1); sat = (mx - mn) / np.maximum(mx, 1)
            r, g, b = rgb[..., 0], rgb[..., 1], rgb[..., 2]; skin = (r > 150) & (r > g) & (g > b) & (sat > .12) & (sat < .5) & (mx > o.get("skin", 175))
            if "skinhue" in o:  # told apart from pale cloth by its hue (degrees): faces and hands keep their colour, and there is no line across the neck
                hue = np.degrees(np.arctan2(math.sqrt(3) * (g - b), 2 * r - g - b)); lo, hi = o["skinhue"]; skin = (hue > lo) & (hue < hi) & (sat > .05) & (sat < .7) & (mx > o.get("skinmin", 110)); at = np.zeros_like(skin); H_, W_ = skin.shape
                for x0, y0, x1, y1 in o["skinat"]: at[int(y0 * H_):int(y1 * H_), int(x0 * W_):int(x1 * W_)] = True
                skin = ndi.binary_closing(skin & at, iterations=2)
            w = np.where(skin, 0, np.clip((sat - .12) / .12, 0, 1)); w[: int(a.shape[0] * o.get("head", .19))] = 0  # clothes only: never the face, hands or hair
            w = ndi.gaussian_filter(w, .8)[..., None]
            a[..., :3] = np.clip(rgb * (1 - w) + _hue(rgb, o.get("hue", 0)) * o.get("light", 1) * w, 0, 255)
            if o.get("faded"):  # somebody the Grey has touched: the colour has gone, most of all at the edges (hands and feet)
                keep = (1 - o["faded"]) * np.ones(a.shape[:2]); keep[: int(a.shape[0] * .24)] = .45; keep = ndi.gaussian_filter(keep, 6)[..., None]; a[..., :3] = a[..., :3] * keep + a[..., :3].mean(-1, keepdims=True) * (1 - keep)
            if o.get("tint"):  # grey clothes have no colour to turn: dye them
                g = np.where(skin | (sat > .22), 0, 1.0); g[: int(a.shape[0] * o.get("head", .19))] = 0; g = ndi.gaussian_filter(g, .8)[..., None]; a[..., :3] = a[..., :3] * (1 - g) + np.clip(rgb.mean(-1, keepdims=True) * _hex(o["tint"]) / 128, 0, 255) * g
            if o.get("boots"):  # warm felt boots over bare legs and sandals: (rrggbb, how far down they start)
                y = int(a.shape[0] * o["boots"][1]); q = a[y:, :, :3]; l = q.mean(-1, keepdims=True); a[y:, :, :3] = np.where(l < 58, q, np.clip(_hex(o["boots"][0]) * np.clip(.62 + l / 480, .7, 1.15), 0, 255))
            if o.get("grey"): y0, y1 = (int(v * a.shape[0]) for v in o["grey"]); c = a[y0:y1, :, :3]; m = (np.clip((c.max(-1) - c.min(-1) - 95) / 40, 0, 1) * np.clip((c[..., 0] - c[..., 1] - 45) / 30, 0, 1))[..., None]; a[y0:y1, :, :3] = c * (1 - m) + np.clip(c.mean(-1, keepdims=True) * 1.15 + 62, 0, 255) * m  # red hair or beard, gone grey
            im = Image.fromarray(a.astype(np.uint8), "RGBA")
            if o.get("wear"): im = hat(im, *(o["wear"] if isinstance(o["wear"], tuple) else (o["wear"],)))
            if o.get("flip") and not legs: im = ImageOps.mirror(im)  # an animal, facing the other way
        if o.get("extra") == "sash":  # the Deputy Mayor's
            W, H = im.size; q = Image.new("RGBA", (W * 3, H * 3), (0, 0, 0, 0)); ImageDraw.Draw(q).line([(W * 3 * a, H * 3 * b) for a, b in ((.40, .33), (.40, .42), (.36, .52), (.29, .60), (.21, .64))], fill=(196, 44, 48, 255), width=int(W * .17), joint="curve"); ImageDraw.Draw(q).line([(W * 3 * a, H * 3 * b) for a, b in ((.40, .33), (.40, .42), (.36, .52), (.29, .60), (.21, .64))], fill=(240, 200, 84, 255), width=int(W * .035), joint="curve")
            q = q.resize((W, H), Image.LANCZOS); q.putalpha(Image.fromarray((np.asarray(q)[..., 3] * (np.asarray(im)[..., 3] > 128)).astype(np.uint8))); im.alpha_composite(q)
        if o.get("extra") == "hat":  # a very good red hat, on somebody it doesn't belong to
            up = int(im.height * .16); big = Image.new("RGBA", (im.width, im.height + up), (0, 0, 0, 0)); big.paste(im, (0, up)); q = Image.new("RGBA", (big.width * 3, big.height * 3), (0, 0, 0, 0)); w = im.width * 3 * .20; _hat(ImageDraw.Draw(q), "felt", "c8322c", (im.width * 3 * .17 - w / 2 + w * .1, up * 3 + im.height * 3 * .04, im.width * 3 * .17 + w / 2 + w * .1, up * 3 + im.height * 3 * .30), 1); big.alpha_composite(q.resize(big.size, Image.LANCZOS)); im = big; o = {**o, "h": round(o["h"] * 1.16, 3)}
        if o.get("crop"): im = im.crop((0, 0, im.width, int(im.height * o["crop"])))
        if "h" in o: entry["h"] = o["h"]
        if o.get("still"): entry["still"] = True
        if o.get("battle"):  # a recruit fights in the same clothes
            bf = "public-godlee/battle"; bi = json.load(open(f"{bf}/index.json"))
            if not o.get("fights"): im.save(D + f, quality=88, method=4)
            im.save(f"{bf}/{f}", quality=88, method=4)
            bi[look] = {**(o["battle"] if isinstance(o["battle"], dict) else bi.get(o.get("of"), {"rig": "person", "h": 54})), "file": f}; json.dump(bi, open(f"{bf}/index.json", "w"), indent=1); entry["file"] = f
            if o.get("fights"): continue  # only ever seen in a fight: no map picture
            if legs: rig[f] = legs
        else:
            if tall and im.height > tall: im, legs = _shorter(im, legs, tall)
            pics[look] = im; entry["file"] = name + "-folk.webp"
            if legs and not o.get("still"): rig[look] = legs
            else: rig.pop(look, None)
            if os.path.exists(D + f): os.remove(D + f); rig.pop(f, None)
        pe["figs"][look] = entry
    for look in [k for k, v in pe["figs"].items() if v["file"] == name + "-folk.webp" and k not in figs]: del pe["figs"][look]; rig.pop(look, None)  # people who have moved away
    sheet, at = pack(pics); sheet.save(D + name + "-folk.webp", quality=88, method=4)
    for look, r in at.items(): pe["figs"][look]["r"] = r
    json.dump(idx, open(f"{P}/index.json", "w"), indent=1); json.dump(rig, open(rp, "w"))


if __name__ == "__main__":
    out, specs = sys.argv[1], sys.argv[2:] or ["made/" + k for k in MADE]; S = Image.new("RGB", (1800, 1500), (116, 150, 104)); x = y = 0
    for s in specs:
        q = picture(s).copy(); q.thumbnail((290, 290)); S.paste(q, (x, y), q); x += 300
        if x > 1550: x = 0; y += 295
    S.save(out)
