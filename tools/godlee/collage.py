"""Interim painted grounds for God Lee maps that have no painting yet (Mathew 2026-12-13: never the old pixel tiles).

    python3 tools/godlee/collage.py [<map id> ...]      (no ids: every gl-* map missing from painted/index.json;
                                                         paint several at once by running it once for each,
                                                         or still marked "interim" there)

Builds a ground for the map from pieces of the paintings we already have, so it is in the same painted style:
  1. harvest: every painted map is cut into tile-sized patches by what its tiles are (grass, water, cobble...),
     keeping only patches well inside one kind and away from buildings;
  2. each ground kind is filled by quilting random patches (feathered), graded for the map's region
     (Emberglen basalt, Frostmoor snow, Gloam grey...), then blended along organic, wobbly edges (as organic.py);
  3. buildings (roof/wall/door blocks), tents and machines become the region's painted cut-outs from
     <props>/<region>/ (cityart.PROPS), each also written as a walk-behind front; small things
     (fences, crates, walls, furniture, flags, fires) are painted in code with light and shadow;
  4. a 3-tile apron of the map's own edge ground runs past every border, so there is never dead space.
The entry in public-godlee/painted/index.json is marked "interim": true; paintedmap.py replaces it when the real
painting arrives. Needs numpy, scipy, Pillow.
"""
import fcntl, glob, json, os, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageOps
from scipy.ndimage import gaussian_filter, map_coordinates, label as cc_label, find_objects
from scipy import ndimage as ndi

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import cityart  # noqa: E402
KIT = dict(cityart.MADE)  # the city kit's own things, before any place adds to them

Image.MAX_IMAGE_PIXELS = None
OUT = "public-godlee/painted"
PROPDIR = cityart.PROPS  # building cut-outs: GODLEE_PROPS=<folder>, else the project files, else ~/code/god-lee-private
PX = 96      # ground pixels per tile in the build
APRON = 3    # tiles of surrounding land past each border
RNG = np.random.default_rng(11)

GROUND_OF = {"flowers": "grass", "exit": "path", "steps": "cobble", "trail": "path", "bridge": "plank", "cave": "rock",
             "campfire": "grass", "hay": "grass", "well": "cobble", "stall": "cobble", "m": "grass"}
# solid things: drawn over the ground, which under them is the most common neighbouring ground
HOUSE = {"roof", "wall", "door"}
SOLID = HOUSE | {"iwall", "stonewall", "boiler", "tent", "fence", "crate", "flag", "shelf", "table", "bed", "well", "stall", "campfire", "hay", "cave"}
ORDER = ["cloud", "water", "ice", "cliff", "snow", "sand", "grass", "cavefloor", "path", "cobble", "plank", "rock", "pines", "tree"]

REGION = {  # map -> (region grade, building cut-outs, extra tag)
    "gl-harbour": ("puddle", ["puddlebrook/netloft", "puddlebrook/salthut", "puddlebrook/fishmarket"]),
    "gl-brookside": ("puddle", ["puddlebrook/watermill", "puddlebrook/salthut", "puddlebrook/netloft"]),
    "gl-orchard": ("puddle", ["greyford/farmhouse", "greyford/barn"]),
    "gl-lowerworks": ("clang", ["clanghammer/brickhouse", "clanghammer/millhouse"]),
    "gl-terraces": ("cloud", ["cloudspire/cut_house1", "cloudspire/cut_house2", "cloudspire/cut_house3"]),
    "gl-kitemeadow": ("cloud", ["cloudspire/cut_house2", "cloudspire/cut_house1"]),
    "gl-tidewhistle": ("tide", ["tidewhistle/house_a", "tidewhistle/house_b", "tidewhistle/house_c"]),
    "gl-mangroves": ("tide", ["tidewhistle/house_b", "tidewhistle/house_a"]),
    "gl-bellhall": ("tide", []), "gl-ship": ("tide", []),
    "gl-emberglen": ("ember", ["emberglen/turfhouse_a", "emberglen/turfhouse_b", "emberglen/longhouse"]),
    "gl-blacksand": ("ember", ["emberglen/turfhouse_b"]), "gl-springcave": ("ember", []),
    "gl-sunmarch": ("sun", ["sunmarch/adobe_a", "sunmarch/adobe_b"]), "gl-garden": ("sun", ["sunmarch/adobe_b"]), "gl-qanat": ("sun", []),
    "gl-frostmoor": ("frost", ["frostmoor/ger_a", "frostmoor/ger_b", "frostmoor/storehouse"]),
    "gl-frozenlake": ("frost", ["frostmoor/ger_b"]), "gl-icegorge": ("frost", []), "gl-skyreef": ("reef", ["frostmoor/storehouse"]),
    "gl-sunken": ("sunk", []),
    "gl-gloam": ("gloam", ["gloam/house", "gloam/tower_a", "gloam/tower_b"]), "gl-greywall": ("gloam", ["gloam/tower_a"]),
    "gl-doors": ("gloam", []), "gl-keep": ("gloam", []),
    "gl-spirecamp": ("gloam", ["gloam/house"]), "gl-spiretop": ("gloam", []),
    "gl-eastroad": ("puddle", ["frostmoor/storehouse"]), "gl-underroot": ("root", []),
    "gl-lamproom": ("puddle", []),
}
# the rooms behind town doors (tools/godlee/interiors.py writes which region each is in)
_INJ = os.path.join(os.path.dirname(__file__), "interiors.json")
if os.path.exists(_INJ): REGION.update({k: (v, []) for k, v in json.load(open(_INJ)).items()})
# cities and towns (tools/godlee/cities.py): each map's own list of buildings, stalls and washing lines, and its colours
CITY = {}
for _p in glob.glob(os.path.join(os.path.dirname(__file__), "city_art", "*.json")): CITY.update(json.load(open(_p)))
REGION.update({k: (v["region"], []) for k, v in CITY.items()})
if any("cave" in v for v in CITY.values()): import advart  # noqa: E402  (the adventure places' pictures and rock walls)
for _p in glob.glob(os.path.join(os.path.dirname(os.path.abspath(__file__)), "adv_*.py")):  # a place may paint its own pictures: def art(cityart), called as it is imported
    if "\ndef art(" in open(_p).read(): __import__(os.path.basename(_p)[:-3])
SKIP = {("gl-lighthouse", "water")}  # its sea is painted by surround.py, not a source to copy from
TENTS = ["spirecamp/tent_a", "spirecamp/tent_b"]
MACHINES = ["clanghammer/boiler"]


# ---------------------------------------------------------------- harvesting patches from finished paintings
def harvest():
    idx = json.load(open(f"{OUT}/index.json"))
    pats = {}
    for mid, e in idx.items():
        if mid.startswith("_") or e.get("interim"): continue
        d = json.load(open(f"data/maps/{mid}.json")); L = d["legend"]; rows = d["rows"]
        th, tw = len(rows), len(rows[0])
        kinds = [[GROUND_OF.get(L.get(c, "grass"), L.get(c, "grass")) for c in r] for r in rows]
        first = os.path.expanduser(f"~/code/god-lee-private/art/city-backup/{mid}.webp")  # as it was before a city was joined to it (cityart.join): no lamps or stairs in the patches
        if mid in ("gl-clanghammer", "gl-cloudspire") and not os.path.exists(first): print("no clean copy of", mid, "here: its lamps and signs would be printed all over the paving, so its patches are left out"); continue
        img = Image.open(first if os.path.exists(first) else f"{OUT}/{e['dir']}{e['ground']}").convert("RGB")
        A = e.get("apron", 0)
        ppt = img.width / (tw + 2 * A)
        block = np.zeros((th, tw), bool)  # near buildings and fronts: skip
        for y in range(th):
            for x in range(tw):
                if L.get(rows[y][x], "") in SOLID: block[max(0, y - 2):y + 3, max(0, x - 2):x + 3] = True
        if e.get("fronts"):
            for f in e["fronts"] if isinstance(e["fronts"], list) else json.load(open(f"{OUT}/{e['dir']}{e['fronts']}")):  # the list itself, or the file it is in
                block[max(0, int(f["y"]) - 1):int(f["base"]) + 2, max(0, int(f["x"]) - 1):min(tw, int(f["x"]) + 6)] = True
        for y in range(1, th - 1):
            for x in range(1, tw - 1):
                k = kinds[y][x]
                if block[y, x] or k in SOLID or (mid, k) in SKIP: continue
                if any(kinds[y + dy][x + dx] != k for dy in (-1, 0, 1) for dx in (-1, 0, 1)): continue
                box = (int((x + A - 0.5) * ppt), int((y + A - 0.5) * ppt), int((x + A + 1.5) * ppt), int((y + A + 1.5) * ppt))
                p = img.crop(box).resize((2 * PX, 2 * PX), Image.LANCZOS)
                pats.setdefault(k, []).append(np.asarray(p).astype(np.float32))
    for k, v in pats.items():  # drop patches unlike the rest (bits of fence, crates, people)
        means = np.array([a.reshape(-1, 3).mean(0) for a in v]); med = np.median(means, 0)
        dist = np.linalg.norm(means - med, axis=1); keep = dist <= np.percentile(dist, 70) + 1
        pats[k] = [a for a, ok in zip(v, keep) if ok]
    return pats


def tinted(tex, g):
    """A place's own colour for a ground: g = (colour, how much, how bright), as in a map's grade."""
    return tex if not g else (tex * (1 - g[1]) + np.array(g[0], np.float32) * tex.mean(-1, keepdims=True) / tex.mean() * g[1]) * g[2]


def grade(a, kind, region):
    """Colour a patch for the region (a: HxWx3 float)."""
    lum = a.mean(-1, keepdims=True)
    def mix(c, t): return a * (1 - t) + np.array(c, np.float32) * lum / 128 * t
    if kind == "snow": return np.clip(250 - (lum.mean() - lum) * 0.9 - (255 - lum.mean()) * 0.08 + np.array([-10, -3, 6]), 0, 255) * np.ones(3)
    if kind == "ice": return np.clip(a * 0.15 + np.array([200, 224, 236], np.float32) * 0.85 + (lum - lum.mean()) * 0.5, 0, 255)
    if region == "ember":
        if kind in ("rock", "cliff", "cavefloor"): return np.clip(lum * 0.62 + np.array([10, 8, 6]), 0, 255) * np.ones(3)
        if kind == "sand": return np.clip((lum - lum.mean()) * 1.8 + 82 + RNG.normal(0, 9, lum.shape), 0, 255) * np.ones(3) + np.array([2, 2, 4])
        if kind == "water": return a * 0.45 + np.array([40, 70, 90], np.float32) * 0.55 * lum / lum.mean()
        if kind == "path": return mix((160, 150, 140), 0.6) * 0.8
        if kind == "grass": return mix((120, 140, 70), 0.5) * 0.85
    if region == "frost":
        if kind in ("pines", "tree"): return np.clip(a * 0.8 + (lum - lum.mean()) * 0.2 + np.where(lum > lum.mean() + 18, 70, 0), 0, 255)
        if kind == "grass": return mix((170, 165, 120), 0.55)
        if kind == "water": return a * 0.35 + np.array([20, 40, 70], np.float32) * 0.65
    if region == "sun":
        if kind in ("sand", "path"): return mix((235, 190, 120), 0.35)
        if kind == "grass": return mix((130, 150, 70), 0.3)
    if region in ("gloam",):
        g = lum * np.ones(3); return a * 0.15 + g * 0.85 * 0.9
    if region == "reef" and kind == "grass": return mix((150, 160, 100), 0.4)
    if region == "root" and kind in ("grass", "pines", "tree"): return a * 0.75
    if region == "sunk":
        return a * 0.6 + np.array([10, 40, 50], np.float32) * 0.4 * lum / 128
    return a


def plain(patches):
    """The grass patches with nothing half cut off in them (the edge of a pale stone, a bit of a lamp): the plainest half."""
    odd = lambda a: float(((a[..., 0] > 188) & (a[..., 1] > 180) & (a[..., 2] < 175)).mean())
    return sorted(patches, key=odd)[: max(8, len(patches) // 2)]


def quilt(H, W, patches, kind, region):
    """Fill H x W with feathered random patches."""
    acc = np.zeros((H, W, 3), np.float32); wsum = np.zeros((H, W, 1), np.float32)
    P = patches[0].shape[0]; step = int(P * 0.6)
    yy, xx = np.mgrid[0:P, 0:P].astype(np.float32)
    feather = (np.minimum(np.minimum(xx, P - 1 - xx), np.minimum(yy, P - 1 - yy)) / (P * 0.22)).clip(0.02, 1)[..., None]
    for y in range(-P // 3, H, step):
        for x in range(-P // 3, W, step):
            p = patches[RNG.integers(len(patches))]
            if RNG.random() < 0.5: p = p[:, ::-1]
            if kind not in ("tree", "pines", "plank", "iwall") and RNG.random() < 0.5: p = p[::-1]
            p = grade(p, kind, region)
            jy, jx = y + RNG.integers(-12, 13), x + RNG.integers(-12, 13)
            y0, x0, y1, x1 = max(0, jy), max(0, jx), min(H, jy + P), min(W, jx + P)
            if y1 <= y0 or x1 <= x0: continue
            sl = (slice(y0 - jy, y1 - jy), slice(x0 - jx, x1 - jx))
            acc[y0:y1, x0:x1] += p[sl] * feather[sl]; wsum[y0:y1, x0:x1] += feather[sl]
    return acc / np.maximum(wsum, 1e-3)


def planks(H, W, region):
    base = np.array((150, 108, 70) if region != "gloam" else (112, 108, 104), np.float32)
    img = np.zeros((H, W, 3), np.float32); bh = PX // 3
    for i, y in enumerate(range(0, H, bh)):
        off = RNG.integers(0, PX * 3)
        for x in range(-off, W, PX * 3):
            tone = base * (0.85 + RNG.random() * 0.3)
            img[y:y + bh, max(0, x):x + PX * 3] = tone
            img[y:y + bh, max(0, x):max(0, x) + 3] *= 0.55
        img[y:y + 2] *= 0.5
    grain = gaussian_filter(RNG.standard_normal((H, W)).astype(np.float32), (0.6, 18)) * 60
    img += grain[..., None]
    return img


def ice(H, W):
    base = np.array((208, 228, 238), np.float32)
    img = np.ones((H, W, 3), np.float32) * base
    img += (gaussian_filter(RNG.standard_normal((H, W)).astype(np.float32), 18) * 120)[..., None] * np.array([0.5, 0.7, 0.8])
    im = Image.fromarray(np.clip(img, 0, 255).astype(np.uint8)); dr = ImageDraw.Draw(im)
    for _ in range(int(H * W / (PX * PX) * 0.6)):
        x, y = RNG.uniform(0, W), RNG.uniform(0, H); a = RNG.uniform(0, 6.28)
        pts = [(x, y)]
        for _ in range(5): a += RNG.uniform(-0.6, 0.6); x += np.cos(a) * PX * 0.3; y += np.sin(a) * PX * 0.3; pts.append((x, y))
        dr.line(pts, fill=(150, 180, 200), width=2); dr.line([(px + 1, py + 2) for px, py in pts], fill=(250, 252, 255), width=1)
    return np.asarray(im).astype(np.float32)


def noise(h, w, scale, seed):
    r = np.random.default_rng(seed)
    if scale > 20 and h > 1000: return np.asarray(Image.fromarray(gaussian_filter(np.kron(r.standard_normal((h // scale + 3, w // scale + 3)), np.ones((8, 8))), 4.8).astype(np.float32)).resize((round((w // scale + 3) * scale), round((h // scale + 3) * scale)), Image.BICUBIC))[:h, :w]
    n = r.standard_normal((h // scale + 3, w // scale + 3))
    n = np.kron(n, np.ones((scale, scale)))[:h, :w]
    return gaussian_filter(n, scale * 0.6)


# ---------------------------------------------------------------- small painted things
def shade_box(dr, x0, y0, x1, y1, base, top=None, edge=(40, 28, 18)):
    dr.rounded_rectangle((x0, y0, x1, y1), radius=max(2, (x1 - x0) // 10), fill=base, outline=edge, width=2)
    if top: dr.rectangle((x0 + 3, y0 + 3, x1 - 3, y0 + (y1 - y0) * 0.28), fill=top)


def draw_small(im, kind, x, y, w, h, region):
    """Paint one small solid thing in the box (pixels), on its own layer so shadows and highlights blend."""
    M, up = int(PX * 0.9), int(h * 1.3)
    layer = Image.new("RGBA", (int(w) + 2 * M, int(h) + 2 * M + up), (0, 0, 0, 0))
    tree_at[0] = int(x / PX) * 7919 + int(y / PX) * 104729  # every tree its own size, lean and green
    _draw(ImageDraw.Draw(layer), kind, M, M + up, w, h, region)
    im.alpha_composite(layer, (int(x) - M, int(y) - M - up))


SAPLINGS = {}
def plant(im, pic, x, y, tall, shade, wide=0):
    """One of a place's own trees (cityart.made), its foot at x, y (tiles), so many tiles tall."""
    h = max(12, int(round(tall * PX / 6)) * 6); key = (pic, h, PX, wide)
    if key not in SAPLINGS: q = cityart.picture(pic); SAPLINGS[key] = q.resize((int(wide * PX) or max(8, int(q.width * h / q.height)), h), Image.LANCZOS)
    q = SAPLINGS[key]; X, Y = int(x * PX - q.width / 2), int(y * PX - h)
    if shade: w = int(q.width * .9); sh = Image.new("RGBA", (w + 24, int(w * .3) + 24), (0, 0, 0, 0)); ImageDraw.Draw(sh).ellipse((12, 12, w + 12, int(w * .3) + 12), fill=(40, 20, 20, 84)); paste(im, sh.filter(ImageFilter.GaussianBlur(5)), int(x * PX - w / 2) - 12, int(y * PX - w * .19) - 12)
    paste(im, q, X, Y)
def paste(im, q, x, y):
    """alpha_composite that may hang over any edge."""
    a, b = max(0, -x), max(0, -y)
    if a < q.width and b < q.height and x < im.width and y < im.height: im.alpha_composite(q.crop((a, b, q.width, q.height)), (x + a, y + b))


mid_now = [""]
tree_at = [0]
LEAVES = []  # an adventure place's own leaf colours


def _draw(dr, kind, x, y, w, h, region):
    sh = (0, 0, 0, 70)
    if kind == "pot":  # a terracotta pot with a leafy plant
        cx = x + w / 2
        dr.ellipse((cx - w * 0.3, y + h * 0.85, cx + w * 0.3, y + h + 4), fill=sh)
        dr.polygon([(cx - w * 0.22, y + h * 0.55), (cx + w * 0.22, y + h * 0.55), (cx + w * 0.16, y + h * 0.95), (cx - w * 0.16, y + h * 0.95)], fill=(176, 92, 58), outline=(110, 56, 36))
        dr.rectangle((cx - w * 0.25, y + h * 0.5, cx + w * 0.25, y + h * 0.6), fill=(196, 108, 70), outline=(110, 56, 36))
        for i, (ox, oy, r) in enumerate([(-0.18, 0.32, 0.2), (0.16, 0.3, 0.2), (0, 0.16, 0.22), (-0.05, 0.38, 0.18)]):
            g = (52 + i * 12, 118 + i * 10, 58)
            dr.ellipse((cx + w * ox - w * r, y + h * oy - h * r, cx + w * ox + w * r, y + h * oy + h * r), fill=g, outline=(30, 70, 34))
        return
    if kind == "stonewall":
        dr.rectangle((x, y + h * 0.75, x + w, y + h + 6), fill=sh)
        base = (128, 124, 118) if region != "sun" else (196, 160, 112)
        if region == "gloam": base = (110, 112, 116)
        for r in range(3):
            yy = y + r * h / 3
            for c in range(-1, int(w / (PX * 0.5)) + 2):
                xx = x + c * PX * 0.5 + (PX * 0.25 if r % 2 else 0)
                x0, x1 = max(x, xx), min(x + w, xx + PX * 0.5 - 3)
                if x1 - x0 < 4: continue
                v = int(RNG.integers(-14, 14))
                dr.rounded_rectangle((x0, yy + 2, x1, yy + h / 3 - 2), radius=6, fill=tuple(int(c2 + v) for c2 in base), outline=(70, 66, 60), width=2)
        dr.rectangle((x, y, x + w, y + 6), fill=(255, 255, 255, 50))
    elif kind == "iwall":
        stone = region in ("puddle", "gloam", "sunk", "ember", "frost") or True
        base = {"gloam": (96, 98, 104), "sunk": (70, 96, 100), "sun": (190, 150, 104), "tide": (120, 92, 64)}.get(region, (132, 122, 108))
        dr.rectangle((x, y, x + w, y + h), fill=tuple(int(c * 0.7) for c in base))
        for r in range(int(h / (PX * 0.34)) + 1):
            yy = y + r * PX * 0.34
            for c in range(-1, int(w / (PX * 0.6)) + 2):
                xx = x + c * PX * 0.6 + (PX * 0.3 if r % 2 else 0)
                x0, x1 = max(x, xx), min(x + w, xx + PX * 0.6 - 3)
                y1 = min(y + h, yy + PX * 0.34 - 3)
                if x1 - x0 < 4 or y1 - yy < 4: continue
                v = int(RNG.integers(-12, 12))
                dr.rounded_rectangle((x0, yy, x1, y1), radius=5, fill=tuple(int(c2 + v) for c2 in base))
        dr.rectangle((x, y, x + w, y + 4), fill=(255, 255, 255, 45))
    elif kind == "bell":
        cx, top, bot = x + w / 2, y + h * 0.05, y + h * 0.95
        dr.ellipse((cx - w * 0.48, bot - h * 0.12, cx + w * 0.48, bot + h * 0.06), fill=sh)
        dr.polygon([(cx - w * 0.18, top + h * 0.1), (cx + w * 0.18, top + h * 0.1), (cx + w * 0.42, bot - h * 0.08), (cx - w * 0.42, bot - h * 0.08)], fill=(176, 128, 58), outline=(96, 64, 24))
        dr.ellipse((cx - w * 0.44, bot - h * 0.16, cx + w * 0.44, bot), fill=(150, 104, 44), outline=(96, 64, 24), width=3)
        dr.ellipse((cx - w * 0.2, top, cx + w * 0.2, top + h * 0.2), fill=(196, 150, 76), outline=(96, 64, 24), width=3)
        dr.line((cx - w * 0.1, top + h * 0.25, cx - w * 0.22, bot - h * 0.2), fill=(240, 210, 140, 160), width=6)
    elif kind in ("tree", "pines"):
        rr = np.random.default_rng(tree_at[0])
        k = rr.uniform(1.2, 1.75); cx, base_y = x + w / 2 + rr.uniform(-w * 0.32, w * 0.32), y + h * 0.9 + rr.uniform(-h * 0.25, h * 0.2)
        w, h = w * k, h * k
        tint = rr.uniform(0.82, 1.15)
        dr.ellipse((cx - w * 0.5, base_y - h * 0.18, cx + w * 0.5, base_y + h * 0.14), fill=(0, 0, 0, 80))
        if region == "sun" and kind == "tree":  # date palm
            dr.line((cx, base_y, cx + w * 0.08, base_y - h * 1.1), fill=(120, 90, 56), width=int(w * 0.12))
            tx, ty = cx + w * 0.08, base_y - h * 1.1
            for a in np.linspace(0, 6.28, 9)[:-1]:
                dr.polygon([(tx, ty), (tx + np.cos(a) * w * 0.62, ty + np.sin(a) * h * 0.32 + h * 0.12), (tx + np.cos(a + 0.25) * w * 0.4, ty + np.sin(a + 0.25) * h * 0.2)], fill=(70 + int(rr.integers(0, 30)), 130, 50))
        elif region == "gloam":  # bare grey tree
            dr.line((cx, base_y, cx, base_y - h * 0.9), fill=(84, 82, 84), width=int(w * 0.12))
            for a, l in ((-0.7, 0.45), (0.6, 0.5), (-0.2, 0.35), (0.25, 0.4)):
                dr.line((cx, base_y - h * 0.55, cx + np.sin(a) * w * l, base_y - h * (0.55 + l)), fill=(96, 94, 96), width=int(w * 0.05))
        elif kind == "pines" or region == "frost":
            dr.rectangle((cx - w * 0.05, base_y - h * 0.3, cx + w * 0.05, base_y), fill=(90, 64, 40))
            dark, lite = ((34, 78, 50), (60, 112, 66)) if region != "root" else ((24, 56, 40), (40, 80, 52))
            if LEAVES: lite = LEAVES[int(rr.integers(len(LEAVES)))]; dark = tuple(int(c * .58) for c in lite)
            dark, lite = tuple(min(255, int(c * tint)) for c in dark), tuple(min(255, int(c * tint)) for c in lite)
            for i, (wd, top) in enumerate(((0.48, 0.55), (0.38, 0.85), (0.27, 1.12))):
                yb = base_y - h * (0.18 + i * 0.28)
                dr.polygon([(cx - w * wd, yb), (cx, base_y - h * top - h * 0.1), (cx + w * wd, yb)], fill=dark)
                dr.polygon([(cx - w * wd * 0.15, yb - h * 0.04), (cx, base_y - h * top - h * 0.1), (cx + w * wd * 0.9, yb)], fill=lite)
                if region == "frost": dr.polygon([(cx - w * wd * 0.55, yb - h * 0.12), (cx, base_y - h * top - h * 0.1), (cx + w * wd * 0.55, yb - h * 0.12)], fill=(240, 244, 250))
        else:  # round leafy tree
            dr.rectangle((cx - w * 0.06, base_y - h * 0.45, cx + w * 0.06, base_y), fill=(100, 72, 44))
            if region == "tide":  # mangrove: arching stilt roots down into the water
                for i in range(-3, 4):
                    dr.arc((cx + i * w * 0.07 - w * 0.12, base_y - h * 0.35, cx + i * w * 0.07 + w * 0.12, base_y + h * 0.05), 180, 360, fill=(92, 70, 48), width=4)
            g0 = (52, 104, 46) if region != "root" else (34, 70, 40)
            if region == "ember": g0 = (70, 100, 50)
            if region == "tide": g0 = (40, 92, 52)
            if LEAVES: g0 = LEAVES[int(rr.integers(len(LEAVES)))]
            g0 = tuple(min(255, int(c * tint)) for c in g0)
            for (ox, oy, r0) in ((-0.22, -0.62, 0.3), (0.22, -0.6, 0.3), (0, -0.82, 0.32), (-0.1, -0.5, 0.28), (0.12, -0.48, 0.26)):
                dr.ellipse((cx + w * (ox - r0), base_y + h * (oy - r0), cx + w * (ox + r0), base_y + h * (oy + r0)), fill=g0)
            for (ox, oy, r0) in ((-0.12, -0.78, 0.18), (0.1, -0.68, 0.16), (-0.2, -0.6, 0.12)):
                dr.ellipse((cx + w * (ox - r0), base_y + h * (oy - r0), cx + w * (ox + r0), base_y + h * (oy + r0)), fill=tuple(min(255, int(c * 1.35)) for c in g0))
            if region == "puddle" and mid_now[0] == "gl-orchard":
                for i in range(5): ax, ay = cx + rr.uniform(-0.3, 0.3) * w, base_y + rr.uniform(-0.95, -0.45) * h; dr.ellipse((ax - 5, ay - 5, ax + 5, ay + 5), fill=(200, 40, 30))
    elif kind == "door":
        cx = x + w / 2; dw = w * 0.5
        frame = (110, 108, 110) if region == "gloam" else (130, 120, 108)
        dr.rectangle((x + 2, y + 2, x + w - 2, y + h), fill=frame)
        dr.rounded_rectangle((cx - dw / 2, y + h * 0.18, cx + dw / 2, y + h), radius=int(dw / 2), fill=(70, 70, 76) if region == "gloam" else (118, 76, 42), outline=(40, 30, 22), width=3)
        dr.line((cx, y + h * 0.25, cx, y + h), fill=(40, 30, 22), width=2)
        dr.ellipse((cx + dw * 0.22, y + h * 0.62, cx + dw * 0.32, y + h * 0.7), fill=(220, 190, 90))
    elif kind == "boulder":
        cx, cy = x + w / 2, y + h * 0.55
        base = (88, 84, 80) if region == "ember" else (128, 122, 114)
        dr.ellipse((cx - w * 0.46, cy + h * 0.05, cx + w * 0.5, cy + h * 0.42), fill=(0, 0, 0, 70))
        dr.polygon([(cx - w * 0.42, cy + h * 0.25), (cx - w * 0.36, cy - h * 0.2), (cx - w * 0.05, cy - h * 0.38), (cx + w * 0.3, cy - h * 0.28), (cx + w * 0.44, cy + h * 0.05), (cx + w * 0.3, cy + h * 0.3)], fill=base, outline=tuple(int(c * 0.55) for c in base))
        dr.polygon([(cx - w * 0.3, cy - h * 0.15), (cx - w * 0.05, cy - h * 0.32), (cx + w * 0.18, cy - h * 0.24), (cx - w * 0.02, cy - h * 0.08)], fill=tuple(min(255, int(c * 1.25)) for c in base))
    elif kind == "hotpool":
        cx, cy = x + w / 2, y + h / 2
        dr.ellipse((x + 2, y + h * 0.1, x + w - 2, y + h - 2), fill=(70, 66, 62), outline=(36, 34, 32), width=4)
        dr.ellipse((x + w * 0.1, y + h * 0.22, x + w * 0.9, y + h * 0.88), fill=(80, 190, 200))
        dr.ellipse((x + w * 0.22, y + h * 0.32, x + w * 0.7, y + h * 0.6), fill=(150, 225, 228, 160))
        for j in range(5): dr.ellipse((cx - w * 0.3 + j * w * 0.1, cy - h * 0.5 - j * h * 0.18, cx + w * 0.1 + j * w * 0.05, cy - h * 0.1 - j * h * 0.18), fill=(250, 250, 250, 60 - j * 10))
    elif kind == "lens":
        cx, cy, r = x + w / 2, y + h / 2, min(w, h) * 0.48
        dr.ellipse((cx - r * 1.05, cy - r * 0.9, cx + r * 1.05, cy + r * 1.15), fill=(0, 0, 0, 60))
        dr.ellipse((cx - r, cy - r, cx + r, cy + r), fill=(176, 140, 70), outline=(100, 76, 30), width=5)
        for i in range(6, 0, -1):
            rr = r * i / 7
            dr.ellipse((cx - rr, cy - rr, cx + rr, cy + rr), fill=(200 + i * 6, 230, 240, 200), outline=(140, 170, 190), width=3)
        dr.ellipse((cx - r * 0.18, cy - r * 0.18, cx + r * 0.18, cy + r * 0.18), fill=(255, 240, 180))
        dr.ellipse((cx - r * 0.6, cy - r * 0.7, cx - r * 0.2, cy - r * 0.4), fill=(255, 255, 255, 120))
    elif kind == "vent":
        cx, cy = x + w / 2, y + h / 2
        dr.ellipse((x, y + h * 0.1, x + w, y + h), fill=(60, 56, 54), outline=(30, 28, 26), width=3)
        for i in range(3):
            vx = x + w * (0.25 + i * 0.25)
            dr.ellipse((vx - 16, cy - 8, vx + 16, cy + 10), fill=(20, 18, 16))
            for j in range(4): dr.ellipse((vx - 26 + j * 4, cy - 40 - j * 26, vx + 26 - j * 2, cy - 4 - j * 26), fill=(240, 240, 240, 70 - j * 12))
    elif kind == "vfence":
        col = (128, 92, 58) if region != "gloam" else (96, 96, 98)
        cx = x + w / 2
        dr.line((cx - 6, y, cx - 6, y + h), fill=col, width=7); dr.line((cx + 6, y, cx + 6, y + h), fill=col, width=5)
        for c in (y + h * 0.15, y + h * 0.65):
            dr.rounded_rectangle((cx - 9, c - 6, cx + 9, c + 10), radius=3, fill=col, outline=(60, 40, 24), width=2)
    elif kind == "fence":
        col = (128, 92, 58) if region != "gloam" else (96, 96, 98)
        dr.line((x, y + h * 0.45, x + w, y + h * 0.45), fill=col, width=7); dr.line((x, y + h * 0.7, x + w, y + h * 0.7), fill=col, width=7)
        for c in np.arange(x + 6, x + w, PX * 0.5):
            dr.rectangle((c, y + h * 0.75, c + 14, y + h * 0.85), fill=sh)
            dr.rounded_rectangle((c - 5, y + h * 0.2, c + 6, y + h * 0.85), radius=3, fill=col, outline=(60, 40, 24), width=2)
    elif kind == "crate":
        s = min(w, h) * 0.8; cx, cy = x + w / 2, y + h / 2
        dr.ellipse((cx - s * 0.6, cy + s * 0.3, cx + s * 0.6, cy + s * 0.6), fill=sh)
        shade_box(dr, cx - s / 2, cy - s / 2, cx + s / 2, cy + s / 2, (150, 108, 64), (178, 136, 86))
        dr.line((cx - s / 2 + 4, cy - s / 2 + 4, cx + s / 2 - 4, cy + s / 2 - 4), fill=(96, 66, 38), width=4)
    elif kind in ("table", "shelf", "bed"):
        col = {"table": (140, 96, 60), "shelf": (112, 78, 50), "bed": (190, 80, 80)}[kind]
        dr.rectangle((x + 4, y + h - 8, x + w - 4, y + h + 4), fill=sh)
        shade_box(dr, x + 4, y + 4, x + w - 4, y + h - 4, col, tuple(min(255, c + 30) for c in col))
        if kind == "shelf":
            for r in range(1, 3): dr.line((x + 6, y + r * h / 3, x + w - 6, y + r * h / 3), fill=(70, 46, 28), width=4)
            for i in range(int(w / 18)):
                dr.rectangle((x + 10 + i * 18, y + h / 3 - 22, x + 22 + i * 18, y + h / 3 - 4), fill=tuple(int(v) for v in RNG.integers(60, 200, 3)))
        if kind == "bed": dr.rounded_rectangle((x + 10, y + 8, x + w * 0.45, y + h * 0.35), radius=8, fill=(240, 236, 226))
    elif kind == "flag":
        cx = x + w / 2
        dr.ellipse((cx - 14, y + h - 10, cx + 14, y + h + 2), fill=sh)
        dr.line((cx, y - h * 0.9, cx, y + h - 4), fill=(80, 60, 40), width=6)
        dr.polygon([(cx, y - h * 0.9), (cx + w * 0.7, y - h * 0.7), (cx, y - h * 0.5)], fill=(200, 60, 50) if region != "gloam" else (150, 70, 66))
    elif kind == "campfire":
        cx, cy = x + w / 2, y + h / 2
        for i in range(7):
            a = i / 7 * 6.283; dr.ellipse((cx + np.cos(a) * w * 0.32 - 9, cy + np.sin(a) * h * 0.25 - 7, cx + np.cos(a) * w * 0.32 + 9, cy + np.sin(a) * h * 0.25 + 7), fill=(110, 104, 98), outline=(60, 56, 52))
        dr.ellipse((cx - w * 0.22, cy - h * 0.18, cx + w * 0.22, cy + h * 0.18), fill=(255, 140, 40, 220))
        dr.ellipse((cx - w * 0.12, cy - h * 0.12, cx + w * 0.12, cy + h * 0.08), fill=(255, 220, 120, 230))
    elif kind == "hay":
        cx, cy = x + w / 2, y + h / 2
        dr.ellipse((cx - w * 0.45, cy - h * 0.2, cx + w * 0.45, cy + h * 0.45), fill=sh)
        dr.rounded_rectangle((cx - w * 0.42, cy - h * 0.35, cx + w * 0.42, cy + h * 0.3), radius=16, fill=(222, 186, 96), outline=(150, 116, 50), width=3)
        for i in range(26):  # straw, and two bands of string, so it reads as a bale
            sx, sy = cx + w * (.34 * np.sin(i * 7.3)), cy - h * .03 + h * (.24 * np.sin(i * 4.1)); dr.line((sx - w * .06, sy, sx + w * .06, sy + h * .03 * np.sin(i)), fill=(188, 148, 66) if i % 2 else (246, 220, 140), width=2)
        for k in (-.2, .2): dr.line((cx + w * k, cy - h * .34, cx + w * k, cy + h * .29), fill=(140, 92, 48), width=4)
    elif kind == "cave":
        dr.ellipse((x - w * 0.1, y + h * 0.05, x + w * 1.1, y + h * 1.1), fill=(20, 16, 14, 245))
        dr.ellipse((x + w * 0.1, y + h * 0.3, x + w * 0.9, y + h * 1.05), fill=(6, 4, 4, 255))
    elif kind == "well":
        cx, cy = x + w / 2, y + h / 2
        dr.ellipse((cx - w * 0.42, cy - h * 0.2, cx + w * 0.42, cy + h * 0.42), fill=sh)
        dr.ellipse((cx - w * 0.38, cy - h * 0.3, cx + w * 0.38, cy + h * 0.3), fill=(140, 136, 128), outline=(70, 66, 60), width=3)
        dr.ellipse((cx - w * 0.25, cy - h * 0.18, cx + w * 0.25, cy + h * 0.15), fill=(30, 50, 70))
    elif kind == "stall":
        dr.rectangle((x + 4, y + h - 6, x + w - 4, y + h + 6), fill=sh)
        shade_box(dr, x + 4, y + h * 0.45, x + w - 4, y + h - 4, (150, 108, 64), (178, 136, 86))
        for i in range(6):
            dr.rectangle((x + i * w / 6, y, x + (i + 1) * w / 6, y + h * 0.4), fill=(220, 90, 70) if i % 2 else (245, 235, 215))


def paste_cut(im, path, box, flip):
    """Paste a cut-out to fill the box's width, feet on the box's bottom; returns the pasted RGBA and its corner."""
    q = Image.open(PROPDIR + path + ".png").convert("RGBA")
    bb = q.getchannel("A").point(lambda a: 255 if a > 128 else 0).getbbox(); q = q.crop(bb)
    if flip: q = ImageOps.mirror(q)
    x0, y0, x1, y1 = box
    w = int((x1 - x0) * 1.06); h = int(q.height * w / q.width)
    h = int(min(max(h, (y1 - y0) * 1.12), max((y1 - y0) * 1.5, PX * 1.6)))  # always covers its box, never a tower
    q = q.resize((w, h), Image.LANCZOS)
    X, Y = int((x0 + x1) / 2 - w / 2), int(y1 - h + PX * 0.15)
    # soft contact shadow
    m = int(PX * 0.5); shadow = Image.new("RGBA", (w + 2 * m, int(PX * 0.6) + 2 * m), (0, 0, 0, 0)); sd = ImageDraw.Draw(shadow)
    sd.ellipse((m + w * 0.05, m, m + w * 0.98, m + PX * 0.6), fill=(0, 0, 0, 90))
    im.alpha_composite(shadow.filter(ImageFilter.GaussianBlur(PX * 0.15)), (X - m, int(y1 - PX * 0.35) - m))
    im.alpha_composite(q, (X, Y))
    return q, X, Y


# ---------------------------------------------------------------- one map
def turfed(H, W, pats, turf, region, city):
    """What grows (or lies) on top of the cliffs outdoors, in this place's own colour."""
    tex = quilt(H, W, plain(pats[turf]) if turf == "grass" and len(pats.get(turf, [])) > 12 else pats.get(turf) or pats["sand"], turf, region)
    if turf in city["grade"]: c, t, mul = city["grade"][turf]; tex = (tex * (1 - t) + np.array(c, np.float32) * tex.mean(-1, keepdims=True) / tex.mean() * t) * mul
    return tex


def build(mid, pats):
    global PX
    if mid in CITY and PX != CITY[mid]["px"]:  # a city's ground is painted a little smaller (it is huge); its buildings stay sharp, on their own sheet
        full, PX = PX, CITY[mid]["px"]
        try: return build(mid, {k: [np.asarray(Image.fromarray(a.astype(np.uint8)).resize((2 * PX, 2 * PX), Image.LANCZOS)).astype(np.float32) for a in v] for k, v in pats.items()})
        finally: PX = full
    d = json.load(open(f"data/maps/{mid}.json")); L = d["legend"]; rows = d["rows"]
    th, tw = len(rows), len(rows[0]); A = APRON
    region, cuts = REGION.get(mid, ("puddle", [])); city = CITY.get(mid)
    raw = [[L.get(c, "grass") for c in r] for r in rows]
    for x, y, k in (city or {}).get("drawn", ()): raw[y][x] = k  # pines and ice, which the game knows as trees and planks
    if city and "draw" in city: raw = [r[:] for r in city["draw"]]  # painted from its own plan (oldplaces.py): a rounder lake, a ragged snow line, the same way through
    if city:  # a way out looks like the stair, bridge or street that leads to it
        for y in range(th):
            for x in range(tw):
                if raw[y][x] == "exit": raw[y][x] = next((raw[y + dy][x + dx] for dy, dx in ((1, 0), (-1, 0), (0, 1), (0, -1)) if 0 <= y + dy < th and 0 <= x + dx < tw and raw[y + dy][x + dx] in ("steps", "bridge", "plank", "path", "cobble", "cavefloor", "sand", *(("snow", "grass", "ice") if "cave" in city else ()))), "path")
    if city and "cave" in city:  # ground the tide covers is the same ground as the rest; and outdoors the cliffs have grass on top
        flat = [k for r in raw for k in r if k in ("cavefloor", "sand", "snow", "path")]; common = max(set(flat), key=flat.count) if flat else "cavefloor"
        raw = [[common if k == "wetfloor" else k for k in r] for r in raw]; turf = city["cave"].get("open") and city["cave"].get("turf", "grass")
    if not city:  # a bridge out over the clouds goes on being a bridge
        raw = [["bridge" if k == "exit" and any(0 <= x + dx < tw and raw[y][x + dx] == "bridge" for dx in (-1, 1)) else k for x, k in enumerate(r)] for y, r in enumerate(raw)]
    # ground under solids: the commonest ground next to it
    inside = any(k == "iwall" for r in raw for k in r)
    kinds = [[GROUND_OF.get(k, k) for k in r] for r in raw]
    if city and "cave" in city: kinds = [[common if turf and k == "rock" or k == "water" and city["cave"].get("lift") else k for k in r] for r in kinds]  # (lift: advart draws the pools, so they mustn't be here too)
    if city and city.get("channels"): kinds = [["cobble" if k == "water" else k for k in r] for r in kinds]  # its water is drawn as things (dry, or running), so none is painted in
    if inside: kinds = [["plank" if k == "path" else k for k in r] for r in kinds]
    pots = []
    if inside:  # an indoor plant is a pot on the floor, not a patch of grass
        floor = max(("plank", "cobble", "cavefloor", "sand"), key=lambda f: sum(r.count(f) for r in kinds))
        pots = [(x, y) for y in range(th) for x in range(tw) if raw[y][x] == "flowers"]
        for x, y in pots: kinds[y][x] = floor
        if inside and city and city.get("floor"): kinds = [[city["floor"] if k in ("cobble", "plank") else k for k in r] for r in kinds]
    elif region == "frost": kinds = [["ice" if raw[y][x] == "plank" else k for x, k in enumerate(r)] for y, r in enumerate(kinds)]
    mid_now[0] = mid
    TREE = {"tree", "pines"}
    trees = [(x, y, raw[y][x]) for y in range(th) for x in range(tw) if raw[y][x] in TREE]
    DEFAULT = {"frost": "snow", "sun": "sand", "gloam": "cobble", "sunk": "cobble", "reef": "grass", "clang": "cobble"}.get(region, "grass")
    # lone rock tiles are boulders on the ground around them, not patches of rock
    boulders = []
    for y in range(th):
        for x in range(tw):
            if kinds[y][x] == "rock" and not any(0 <= y + dy < th and 0 <= x + dx < tw and kinds[y + dy][x + dx] == "rock" for dy, dx in ((0, 1), (1, 0), (0, -1), (-1, 0))):
                near = [kinds[yy][xx] for yy in range(max(0, y - 1), min(th, y + 2)) for xx in range(max(0, x - 1), min(tw, x + 2)) if kinds[yy][xx] != "rock"]
                kinds[y][x] = max(set(near), key=near.count) if near else "grass"; boulders.append((x, y))
    for y in range(th):
        for x in range(tw):
            if raw[y][x] in SOLID or raw[y][x] in TREE:
                near = [kinds[yy][xx] for yy in range(max(0, y - 2), min(th, y + 3)) for xx in range(max(0, x - 2), min(tw, x + 3)) if raw[yy][xx] not in SOLID and raw[yy][xx] not in TREE]
                if any(k not in ("cloud", "water") for k in near): near = [k for k in near if k not in ("cloud", "water")]
                touch = [kinds[y + dy][x + dx] for dy, dx in ((0, 1), (1, 0), (0, -1), (-1, 0)) if 0 <= y + dy < th and 0 <= x + dx < tw and raw[y + dy][x + dx] not in SOLID and raw[y + dy][x + dx] not in TREE and kinds[y + dy][x + dx] not in ("cloud", "water")]
                if touch: near = touch
                kinds[y][x] = max(set(near), key=near.count) if near else floor if inside else DEFAULT  # (a corner full of furniture is floor, not grass)
    kinds = [[k if k in ORDER else "grass" for k in r] for r in kinds]
    # apron: repeat the edge ground outwards
    K = np.array(kinds, object); K = np.pad(K, A, mode="edge")
    TH, TW = th + 2 * A, tw + 2 * A
    H, W = TH * PX, TW * PX
    # soft organic masks at low res, then blend full-res textures
    lo = 24
    yy, xx = np.mgrid[0:TH * lo, 0:TW * lo].astype(np.float32)
    wy = yy + noise(TH * lo, TW * lo, lo * 2, 1) * lo * 0.55; wx = xx + noise(TH * lo, TW * lo, lo * 2, 2) * lo * 0.55
    present = [k for k in ORDER if (K == k).any()]
    masks = {}
    for k in present:
        m = np.kron((K == k).astype(np.float32), np.ones((lo, lo), np.float32))
        if k == "ice" and city and "cave" in city: masks[k] = gaussian_filter(m, lo * 0.34); continue  # rounded, but still true to its tiles
        if k in ("plank", "ice"): masks[k] = gaussian_filter(m, lo * 0.08); continue  # built or flat: crisp, exactly on its tiles
        masks[k] = map_coordinates(gaussian_filter(m, lo * 0.3), [wy, wx], order=1, mode="nearest")
        if k == "cloud" and city and not inside: masks[k] *= .02  # the land runs on a little way under the clouds; cityart.under cuts its edge
    stack = np.stack([masks[k] for k in present]); stack = (stack / (stack.max(0, keepdims=True) + 1e-6)) ** 8; stack /= stack.sum(0, keepdims=True) + 1e-6
    out = np.zeros((H, W, 3), np.float32)
    for i, k in enumerate(present):
        src = k if k in pats else {"snow": "sand", "iwall": "plank", "cavefloor": "rock", "cliff": "rock", "pines": "tree", "tree": "pines",
                                   "plank": "path", "cloud": "water", "sand": "path", "ice": "water"}.get(k, "grass")
        if src not in pats: src = "grass"
        if k == "rock" and city and city.get("edge") == "dunes" and "sand" in pats: src = "sand"  # the rim between a town and the dunes is sand, without the rock's cracks
        if src == "grass" and city and "cave" in city and len(pats[src]) > 12: pats = {**pats, src: plain(pats[src])}
        tex = planks(H, W, region) if k == "plank" else ice(H, W) if k == "ice" else quilt(H, W, pats[src], k, region)
        if city and k in city["grade"]:  # this place's own colour of stone, grass...
            c, t, mul, *flat = city["grade"][k]; tex = tex.mean((0, 1)) + (tex - tex.mean((0, 1))) * flat[0] if flat else tex; tex = (tex * (1 - t) + np.array(c, np.float32) * tex.mean(-1, keepdims=True) / tex.mean() * t) * mul
            if "cave" in city and k == "grass": lum = tex.mean(-1, keepdims=True); tex = tex * np.minimum(1, lum.mean() * 1.12 / np.maximum(lum, 1))  # pale stones in the grass would stand out like holes
        lum = tex.mean(-1); low = cityart.blur(lum, PX * 0.45); tex = tex * ((low.mean() + (low - low.mean()) * 0.3) / np.maximum(low, 1))[..., None]  # flatten broad light bands, keep colour
        if k == "cloud": cloudtex = tex
        wgt = np.asarray(Image.fromarray((stack[i] * 255).astype(np.uint8)).resize((W, H), Image.BILINEAR)).astype(np.float32)[..., None] / 255
        out += tex * wgt
    if city: own = {tuple(c) for c in city["covered"]}; trees = [t for t in trees if t[:2] not in own]; boulders = [b for b in boulders if b not in own]  # the place draws these itself
    # ambient shading: darken ground next to rock, cliff, trees and solids
    occl = np.zeros((TH, TW), np.float32)
    for y in range(th):
        for x in range(tw):
            if raw[y][x] in SOLID - {"cave"} or kinds[y][x] in ("rock", "cliff", "tree", "pines"): occl[y + A, x + A] = 1
    occl = np.asarray(Image.fromarray((occl * 255).astype(np.uint8)).resize((W, H), Image.BILINEAR)).astype(np.float32) / 255
    occl = cityart.blur(occl, PX * 0.35)
    out *= (1 - 0.18 * occl)[..., None]
    out *= (1 + noise(H, W, PX // 2, 9) * 0.06)[..., None]
    im = Image.fromarray(np.clip(out, 0, 255).astype(np.uint8)).convert("RGBA")
    S = np.array([[k if k in SOLID else "" for k in r] for r in raw], object)
    if city:
        wood = np.pad(np.array([[k in TREE for k in q] for q in raw]), A, mode="edge"); deep = 0 * wood if city.get("cave", {}).get("trees") else gaussian_filter(np.kron(ndi.binary_erosion(wood, np.ones((3, 3)), border_value=1).astype(np.float32), np.ones((8, 8), np.float32)), 5)
        deep = np.asarray(Image.fromarray(deep).resize(im.size, Image.BILINEAR))[..., None] * .9; a = np.asarray(im).astype(np.float32); a[..., :3] = a[..., :3] * (1 - deep) + np.array((36, 66, 34), np.float32) * (.6 + a[..., :3].mean(-1, keepdims=True) / 320) * deep  # leaf shade under thick woods
        im = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8), "RGBA"); im = cityart.under(im, raw, city, A, PX, quilt(PX * 6, PX * 6, pats["rock"], "rock", region), cloudtex if "cloud" in present else None)
        if "cave" in city: im = advart.cave(im, raw, city["cave"], A, PX, quilt(PX * 6, PX * 6, pats["rock"], "rock", region), turfed(H, W, pats, turf, region, city) if turf else None)
        if city.get("cave", {}).get("decks"): im = __import__("advart_" + city["cave"]["decks"]).decks(im, raw, A, PX)
        for x, y in city["covered"]: S[y, x] = ""  # drawn from the city's own list
    # walls: one seamless layer, bricks on a grid shared by every tile, light along exposed tops, shadow below
    WALL = {"iwall", "stonewall"}
    def is_wall(tx, ty):  # in full (apron) tile coords
        if inside and not (A <= ty < A + th and A <= tx < A + tw): return True
        ey, ex = min(max(ty - A, 0), th - 1), min(max(tx - A, 0), tw - 1)
        return S[ey, ex] in WALL
    wl = Image.new("RGBA", im.size, (0, 0, 0, 0)); wd = ImageDraw.Draw(wl)
    # a room's floor (apron tile coords): its walls are drawn round this, the rest of the house is dark
    fl = [(x + A, y + A) for y in range(th) for x in range(tw) if S[y, x] not in WALL and 0 < x < tw - 1 and 0 < y < th - 1] or [(A, A)]
    FX0, FX1 = min(x for x, _ in fl), max(x for x, _ in fl); FY0, FY1 = min(y for _, y in fl), max(y for _, y in fl)
    base = {"gloam": (100, 102, 108), "sunk": (70, 96, 100), "sun": (192, 152, 106), "tide": (126, 98, 70), "ember": (92, 88, 84)}.get(region, (134, 124, 110))
    bw, bh = int(PX * 0.6), int(PX * 0.32)
    band = None
    if inside:  # each region's own walls: stilt-house boards, turf blocks, whitewash with painted beams, desert plaster and tile...
        base, bw, bh, band = {
            "tide": ((132, 96, 62), int(PX * 0.24), PX * 3, None), "reef": ((120, 104, 86), int(PX * 0.24), PX * 3, None),
            "ember": ((98, 104, 66), int(PX * 0.9), int(PX * 0.45), None),
            "cloud": ((232, 226, 212), PX * 3, PX * 3, (150, 52, 40)),
            "sun": ((214, 184, 138), PX * 3, PX * 3, (40, 110, 160)),
            "clang": ((152, 74, 56), int(PX * 0.42), int(PX * 0.2), None),
            "frost": ((176, 150, 116), PX * 3, PX * 3, (170, 50, 50)),
            "puddle": ((226, 220, 204), PX * 3, PX * 3, None),
        }.get(region, (base, bw, bh, None))
        if city and city.get("walls"):  # this room's own walls (cities.py: C.room(walls=...))
            how, col = city["walls"]; base = cityart.rgbof(col); dark = tuple(int(v * .62) for v in base)
            bw, bh, band = {"plaster": (PX * 3, PX * 3, dark), "wood": (int(PX * .3), PX * 3, None), "tile": (int(PX * .25), int(PX * .25), dark), "stone": (int(PX * .8), int(PX * .42), None),
                            "plate": (int(PX * 1.2), int(PX * .8), None), "glass": (int(PX * .5), int(PX * .7), dark), "brick": (int(PX * .42), int(PX * .2), None)}[how]
    stone = city and not inside and city.get("stone")  # mountain masonry (cityart.masonry) instead of plain bricks: C.district(..., stone=True)
    if stone: im = cityart.masonry(im, np.array([[bool(is_wall(tx, ty)) for tx in range(TW)] for ty in range(TH)]), PX, quilt(PX * 6, PX * 6, pats["rock"], "rock", region), **(stone if isinstance(stone, dict) else {}))
    for ty in range(TH):
        for tx in range(TW):
            if stone or not is_wall(tx, ty): continue
            X0, Y0, X1, Y1 = tx * PX, ty * PX, (tx + 1) * PX, (ty + 1) * PX
            # a room: its walls stand one tile round it (the back wall two), then the dark of the rest of the house
            if inside and (ty < FY0 - 2 or ty > FY1 + 1 or tx < FX0 - 1 or tx > FX1 + 1):
                wd.rectangle((X0, Y0, X1 - 1, Y1 - 1), fill=(22, 17, 14)); continue
            if inside and ty >= FY0:  # side and front walls are seen from above: a dark wall top with a lit inner edge, never a big pane
                dk = (92, 64, 42) if region == "puddle" or sum(base) > 520 else tuple(int(c * 0.42) for c in base)
                wd.rectangle((X0, Y0, X1 - 1, Y1 - 1), fill=dk)
                lit = tuple(min(255, int(c * 1.45)) for c in dk)
                if tx == FX0 - 1: wd.rectangle((X1 - int(PX * 0.12), Y0, X1, Y1), fill=lit)
                if tx == FX1 + 1: wd.rectangle((X0, Y0, X0 + int(PX * 0.12), Y1), fill=lit)
                if ty == FY1 + 1: wd.rectangle((X0, Y0, X1, Y0 + int(PX * 0.12)), fill=lit)
                continue
            if inside and region == "puddle":  # Puddlebrook back wall: warm plaster, wood panelling below, the odd framed picture
                wd.rectangle((X0, Y0, X1 - 1, Y1 - 1), fill=(226, 212, 186))
                if ty == FY0 - 1:
                    wd.rectangle((X0, Y0 + int(PX * 0.42), X1, Y1), fill=(146, 100, 62))
                    wd.rectangle((X0, Y0 + int(PX * 0.38), X1, Y0 + int(PX * 0.44)), fill=(110, 74, 44))
                    for k in range(2): wd.rectangle((X0 + k * PX // 2 + 10, Y0 + int(PX * 0.52), X0 + (k + 1) * PX // 2 - 10, Y1 - 12), outline=(118, 80, 48), width=4)
                elif tx % 3 == 1 and FX0 <= tx <= FX1:
                    fx0, fy0 = X0 + int(PX * 0.25), Y0 + int(PX * 0.1)  # high, clear of the curtain rails
                    wd.rectangle((fx0, fy0, fx0 + int(PX * 0.5), fy0 + int(PX * 0.4)), fill=(120, 84, 50))
                    wd.rectangle((fx0 + 8, fy0 + 8, fx0 + int(PX * 0.5) - 8, fy0 + int(PX * 0.4) - 8), fill=((150, 186, 210), (196, 170, 110), (140, 170, 120))[tx % 3 == 1 and (tx // 3) % 3])
                if ty == FY0 - 2: wd.rectangle((X0, Y0, X1, Y0 + 7), fill=(240, 230, 210))
                continue
            for ry in range(Y0 // bh, Y1 // bh + 1):
                off = (bw // 2) if ry % 2 else 0
                for rx in range((X0 - off) // bw, (X1 - off) // bw + 1):
                    bx0, by0 = rx * bw + off, ry * bh
                    v = ((hash((rx, ry)) % 25) - 12) if bw < PX * 2 else ((hash((rx, ry)) % 7) - 3)  # plaster: barely any blocks
                    c0, c1 = max(X0, bx0), min(X1, bx0 + bw); r0, r1 = max(Y0, by0), min(Y1, by0 + bh)
                    if c1 > c0 and r1 > r0: wd.rectangle((c0, r0, c1 - 1, r1 - 1), fill=tuple(int(c + v) for c in base))
                    if X0 <= bx0 < X1 and bw < PX * 2: wd.line((bx0, r0, bx0, r1), fill=tuple(int(c * 0.55) for c in base), width=3)
                if Y0 <= ry * bh < Y1 and bw < PX * 2: wd.line((X0, ry * bh, X1, ry * bh), fill=tuple(int(c * 0.55) for c in base), width=3)
            if bw >= PX * 2:  # plastered walls get their region's trim, so a big wall never reads as empty
                if region in ("puddle", "frost", "cloud"):  # timber framing (Bhutanese beams are painted red-brown)
                    beam = {"cloud": (120, 50, 36), "frost": (110, 70, 44)}.get(region, (92, 62, 40))
                    if tx % 2 == 0: wd.rectangle((X0, Y0, X0 + int(PX * 0.14), Y1), fill=beam)
                    if ty % 2 == 0: wd.rectangle((X0, Y0, X1, Y0 + int(PX * 0.12)), fill=beam)
                    if region == "cloud" and ty % 2 == 1:  # a painted flower band
                        for k in range(4): wd.ellipse((X0 + k * PX // 4 + 6, Y0 + PX // 2 - 10, X0 + k * PX // 4 + 26, Y0 + PX // 2 + 10), fill=((230, 170, 40), (60, 120, 170), (190, 60, 50), (70, 140, 80))[k])
                elif region == "sun":  # bands of blue and white tiles
                    if ty % 2 == 1:
                        for k in range(4):
                            for j in range(2):
                                c = (40, 100, 160) if (k + j + tx) % 2 else (236, 232, 220)
                                wd.rectangle((X0 + k * PX // 4, Y0 + PX // 3 + j * PX // 6, X0 + (k + 1) * PX // 4 - 2, Y0 + PX // 3 + (j + 1) * PX // 6 - 2), fill=c)
            if band and not is_wall(tx, ty + 1): wd.rectangle((X0, Y1 - int(PX * 0.3), X1, Y1 - int(PX * 0.16)), fill=band)
            if not is_wall(tx, ty - 1): wd.rectangle((X0, Y0, X1, Y0 + 7), fill=tuple(min(255, int(c * 1.3)) for c in base))
            if not is_wall(tx, ty + 1) and not (inside and ty + 1 >= TH): wd.rectangle((X0, Y1, X1, Y1 + int(PX * 0.22)), fill=(0, 0, 0, 70))
    im.alpha_composite(wl)
    # piers and decks: a dark rail where planks meet water
    rl = ImageDraw.Draw(im)
    for y in range(th):
        for x in range(tw):
            if kinds[y][x] != "plank" or inside: continue
            for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                nx, ny = x + dx, y + dy
                if 0 <= nx < tw and 0 <= ny < th and kinds[ny][nx] == "water":
                    X0, Y0 = (x + A) * PX, (y + A) * PX
                    seg = {(1, 0): (X0 + PX - 6, Y0, X0 + PX, Y0 + PX), (-1, 0): (X0, Y0, X0 + 6, Y0 + PX), (0, 1): (X0, Y0 + PX - 6, X0 + PX, Y0 + PX), (0, -1): (X0, Y0, X0 + PX, Y0 + 6)}[(dx, dy)]
                    rl.rectangle(seg, fill=(84, 56, 32))
    fronts = []; ci = 0; ops = []  # (bottom px, order, draw) painted back to front
    def rects(mask):
        """Split a mask into rectangles, biggest first (so L-shapes become two buildings, not one over the corner)."""
        m = mask.copy(); out = []
        while m.any():
            best = None
            ys, xs = np.nonzero(m)
            for y0, x0 in zip(ys, xs):
                w = 0
                while x0 + w < m.shape[1] and m[y0, x0 + w]: w += 1
                h = 0
                while y0 + h < m.shape[0] and m[y0 + h, x0:x0 + w].all(): h += 1
                for ww in range(w, 0, -1):
                    hh = 0
                    while y0 + hh < m.shape[0] and m[y0 + hh, x0:x0 + ww].all(): hh += 1
                    if not best or ww * hh > best[0]: best = (ww * hh, x0, y0, ww, hh)
            _, x0, y0, w, h = best; m[y0:y0 + h, x0:x0 + w] = False; out.append((x0, y0, w, h))
        return out
    tents = (S == "tent")
    near_tent = np.zeros_like(tents)
    for dy, dx in ((0, 1), (1, 0), (0, -1), (-1, 0)): near_tent |= np.roll(np.roll(tents, dy, 0), dx, 1)
    tent_mask = tents | ((S == "door") & near_tent)
    house_mask = np.isin(S, ["roof", "wall"]) | ((S == "door") & ~near_tent)
    # a door with no roof or wall touching it is a door in a wall or rock: drawn as a door
    lab, n = cc_label(house_mask)
    for sl in find_objects(lab):
        part = house_mask[sl] & (lab[sl] > 0)
        if not np.isin(S[sl][part], ["roof", "wall"]).any():
            for ty in range(sl[0].start, sl[0].stop):
                for tx in range(sl[1].start, sl[1].stop):
                    if house_mask[ty, tx]: house_mask[ty, tx] = False; ops.append(((ty + A + 1) * PX, len(ops), lambda tx=tx, ty=ty: draw_small(im, "door", (tx + A) * PX, (ty + A) * PX, PX, PX, region)))
    tent_pool = ["frostmoor/ger_a", "frostmoor/ger_b"] if region == "frost" else TENTS
    big = [(house_mask, cuts), (tent_mask, tent_pool), (S == "boiler", MACHINES if region == "clang" else None)]
    for mask, pool in big:
        if pool is tent_pool:
            labt, _ = cc_label(mask); shapes = [(sl[1].start, sl[0].start, sl[1].stop - sl[1].start, sl[0].stop - sl[0].start) for sl in find_objects(labt)]
        else: shapes = rects(mask)
        for (x0, y0, w, h) in shapes:
            if pool is cuts and min(w, h) == 1 and max(w, h) >= 2 and mask.sum() > w * h:  # a thin strip beside a bigger building: a wall, not a squashed house
                for ty in range(y0, y0 + h):
                    for tx in range(x0, x0 + w): ops.append(((ty + A + 1) * PX, len(ops), lambda tx=tx, ty=ty: draw_small(im, "stonewall", (tx + A) * PX, (ty + A) * PX, PX, PX, region)))
                continue
            if pool is cuts and region == "tide" and h >= 4: pool = ["tidewhistle/belltower"]
            # long thin runs become a row (or column) of copies
            n = max(1, round(w / max(h, 1) / 1.8)) if w >= h else max(1, round(h / max(w, 1) / 1.8))
            for i in range(n):
                if w >= h: bx0, bx1, by0, by1 = x0 + w * i / n, x0 + w * (i + 1) / n, y0, y0 + h
                else: bx0, bx1, by0, by1 = x0, x0 + w, y0 + h * i / n, y0 + h * (i + 1) / n
                box = ((bx0 + A) * PX, (by0 + A) * PX, (bx1 + A) * PX, (by1 + A) * PX)
                if pool is None:
                    k2 = "bell" if inside else "hotpool"
                    ops.append((box[3], len(ops), lambda b=box, k2=k2: draw_small(im, k2, b[0], b[1], b[2] - b[0], b[3] - b[1], region))); continue
                if not pool:
                    ops.append((box[3], len(ops), lambda b=box: draw_small(im, "stonewall", b[0], b[1], b[2] - b[0], b[3] - b[1], region))); continue
                path, flip = pool[ci % len(pool)], bool(ci % 2); ci += 1
                if pool == ["tidewhistle/belltower"]: pool = cuts
                def put(b=box, path=path, flip=flip):
                    q, X, Y = paste_cut(im, path, b, flip)
                    fronts.append((f"front{len(fronts)}.webp", q, X, Y, b[3]))
                ops.append((box[3], len(ops), put))
    if inside and region == "cloud" and city:  # odd boxes in a mountain room are jars, logs and wool
        city = {**city, "items": city["items"] + [dict(pic=("made/jars", "made/firewood", "made/wool:c8b890", "made/jars:3a6a7a")[(x * 7 + y * 3) % 4], x=x, y=y, w=1.0, dy=.08) for y in range(th) for x in range(tw) if S[y, x] == "crate"]}; S[S == "crate"] = ""
    if inside and mid.startswith("gl-in-"):  # a room's furniture its own list doesn't draw comes from the kit too, never as plain boxes (the release audit, 24 December)
        cityart.own("bookcase1"); cityart.own("duck"); cityart.MADE.update(KIT)  # some places have a rug, stove or bell of their own by the same names
        goods = ("jars", "pots") if any(w in mid for w in ("kitchen", "dumpling", "pies", "cheese", "chowder", "cook", "buns", "teahouse", "candles", "potter", "limpets", "sponges", "snails", "paint", "baths", "green")) else ("books", "jars", "books", "pots"); laid = ("mug", "book", "jar", "pie", "lamp"); seed = sum(map(ord, mid)); run = 0; hung = [(i["x"], i["x"] + i["w"]) for i in (city or {}).get("items", []) if i["y"] == 0]
        def stand(pic, tx, ty, w, flat=False, tall=9):
            def put():
                q = cityart.picture(pic); W_ = round(w * PX); q = q.resize((W_, min(round(tall * PX), round(q.height * W_ / q.width))), Image.LANCZOS); im.paste(q, (round((tx + A) * PX), round((ty + A + 1.06) * PX) - q.height), q)
            ops.append((0 if flat else (ty + A + 1) * PX, len(ops), put))
        if not city: stand("made/rug:" + ("a8423a", "3a6a90", "3f7a56", "8a5a9a")[seed % 4] + ("", "-1", "-2", "-3")[seed // 4 % 4], (tw - 3.6) / 2, th - 2, 3.6, True)  # a bare floor gets a rug
        for y in range(th):
            x = 0
            while x < tw:
                k = S[y, x]; w = 1
                if k not in ("shelf", "table", "bed", "crate", "campfire", "well", "stall"): x += 1; continue
                while k in ("shelf", "table", "stall") and w < 3 and x + w < tw and S[y, x + w] == k: w += 1
                n = seed + run; run += 1; on = "-".join(laid[(n + i) % 5] for i in range(w)); back = y and raw[y - 1][x] == "iwall" and not (y == 1 and any(a < x + w and x < b for a, b in hung))  # never over a window
                stand({"shelf": f"made/bookcase{w}:{goods[n % len(goods)]}" if back else f"made/counter{w}:{on}", "table": f"made/table{w}:{on}", "bed": "made/bed:" + ("a8423a", "3a6a9a", "4a8a5a")[n % 3], "crate": f"made/box:{n % 3}",
                       "campfire": "made/hearth" if back else "made/brazier", "well": "made/barrel", "stall": f"made/counter{w}:{on}"}[k], x, y, w, tall=1.2 if k == "bed" and not back else 9)  # a bed in mid-floor keeps off the tile behind it, where Lee can walk
                S[y, x:x + w] = ""; x += w
    if city and city.get("stone") and not inside:  # its trees and odd boxes are pictures too, so Lee can walk behind them
        n = lambda x, y, m: (x * 7 + y * 13 + x * y) % m + 1; odd = ("made/jars", "made/firewood", "made/wool:c8b890", "made/jars:3a6a7a")
        city = {**city, "items": city["items"] + [dict(pic=("made/tree:%d" if k == "tree" else "made/pine:%d") % n(x, y, 4), x=x - (.6 if k == "tree" else .45) + n(y, x, 5) * .05 - .15, y=y, w=(2.2 if k == "tree" else 1.9) * (.9 + n(x, y, 3) * .06), dy=.05) for x, y, k in trees]
                + [dict(pic=odd[n(x, y, 4) - 1], x=x, y=y, w=1.0, dy=.08) for y in range(th) for x in range(tw) if S[y, x] == "crate"]}; trees = []; S[S == "crate"] = ""
    # every other town's trees are the kit's painted ones too (25 December audit: the drawn triangles looked like clip art)
    cityart.own("icelake"); mine = dict(cityart.MADE); import oldart; cityart.MADE.update(mine); cityart.MADE.update({"kit" + t: oldart.OURS[t] for t in ("snowpine", "palm", "deadtree")}, kittree=KIT["tree"])  # adventures have their own trees under the same names
    kit = {"frost": "made/kitsnowpine:%d", "sun": "made/kitpalm:%d", "gloam": "made/kitdeadtree:%d"}.get(region, "made/kittree:%d")
    if city and "cave" not in city and not inside and trees:
        own = {(x, y) for x, y, _ in trees}; tr = np.random.default_rng(tw * 31 + th); wood = []
        for x, y, _ in trees:  # uneven, as they'd grow: never in rows, and never tall enough to hide anybody (or a treasure) on the open ground behind
            pic = kit % (tr.integers(6) + 1); q = cityart.picture(pic); w = 1.9 + tr.integers(4) * .15
            back = next((d for d in (1, 2, 3) if y >= d and any(0 <= x + a < tw and (x + a, y - d) not in own for a in (-1, 0, 1))), 4)
            w = round(min(w, (back + .5) * q.width / q.height), 2); wood.append(dict(pic=pic, x=x + .5 - w / 2 + tr.uniform(-.3, .3), y=y + tr.uniform(-.3 if back > 1 else 0, .08), w=w, dy=.05))
        city = {**city, "items": city["items"] + wood}; trees = []
    for kind in ["fence", "crate", "flag", "shelf", "table", "bed", "well", "stall", "campfire", "hay", "cave"]:
        lab, n = cc_label(S == kind)
        for sl in find_objects(lab):
            x0, y0, x1, y1 = (sl[1].start + A) * PX, (sl[0].start + A) * PX, (sl[1].stop + A) * PX, (sl[0].stop + A) * PX
            k2 = "lens" if (kind == "table" and mid == "gl-lamproom") else kind
            if kind == "fence" or (kind not in ("shelf", "table", "bed", "stall", "cave", "well") and not (y1 - y0 <= PX and x1 - x0 <= PX)):
                for ty in range(sl[0].start, sl[0].stop):
                    for tx in range(sl[1].start, sl[1].stop):
                        if S[ty, tx] == kind:
                            vert = kind == "fence" and ((ty > 0 and S[ty - 1, tx] == "fence") or (ty + 1 < th and S[ty + 1, tx] == "fence")) and not ((tx > 0 and S[ty, tx - 1] == "fence") or (tx + 1 < tw and S[ty, tx + 1] == "fence"))
                            ops.append(((ty + A + 1) * PX, len(ops), lambda tx=tx, ty=ty, k=("vfence" if vert else kind): draw_small(im, k, (tx + A) * PX, (ty + A) * PX, PX, PX, region)))
            else:
                ops.append((y1, len(ops), lambda b=(x0, y0, x1, y1), k2=k2: draw_small(im, k2, b[0], b[1], b[2] - b[0], b[3] - b[1], region)))
    for bx, by in boulders:
        ops.append(((by + A + 1) * PX, len(ops), lambda bx=bx, by=by: draw_small(im, "boulder", (bx + A) * PX, (by + A) * PX, PX, PX, region)))
    for px_, py_ in pots:
        ops.append(((py_ + A + 1) * PX - 1, len(ops), lambda tx=px_, ty=py_: draw_small(im, "pot", (tx + A) * PX, (ty + A) * PX, PX, PX, region)))
    wild = bool(city and "cave" in city); LEAVES[:] = [tuple(c) for c in city["cave"].get("leaves", [])] if wild else []; wr = np.random.default_rng(tw * 31 + th)
    if wild:  # an adventure place's woods: trees of every size, wherever they fell, never in rows (and thinner deep in, where the next tree hides them)
        wood = {(x, y): k for x, y, k in trees}; edge = lambda x, y: any((min(max(x + a, 0), tw - 1), min(max(y + b, 0), th - 1)) not in wood for a in (-1, 0, 1) for b in (-1, 0, 1)); trees = []
        for ty in range(-A, th + A):
            for tx in range(-A, tw + A):
                k = wood.get((min(max(tx, 0), tw - 1), min(max(ty, 0), th - 1)))
                if not k or (not edge(tx, ty) and wr.random() < .42): continue
                up1 = city["cave"].get("decks") and 0 < ty <= th - 1 and (min(max(tx, 0), tw - 1), ty - 1) not in wood
                if up1: continue  # the drop under a treetop deck stays open
                j = .16 if edge(tx, ty) else .5; X, Y, s = tx + wr.uniform(-j, j), ty + wr.uniform(-j, j) * .7, wr.uniform(1.0, 1.22) if edge(tx, ty) else wr.uniform(1.15, 1.9)
                for up in (1, 2):  # a crown never grows up over the path behind it, or Lee would stand on treetops
                    if ty - up >= 0 and any(0 <= tx + a < tw and 0 <= ty - up < th and (tx + a, ty - up) not in wood for a in (-1, 0, 1)): s = min(s, up + .02); Y = max(Y, ty - .02); break
                if city["cave"].get("trees"):  # a place's own trees are taller than they're wide; where there's only room for a low one, it's a round bush
                    own = city["cave"]["trees"]; pic = own[int(wr.integers(len(own)))]; s = wr.uniform(1.9, 2.3) if edge(tx, ty) else wr.uniform(2.2, 3.1)
                    room = next((up for up in (1, 2, 3) if 0 <= ty - up < th and any(0 <= tx + a < tw and (tx + a, ty - up) not in wood for a in (-1, 0, 1))), 9); s = min(s, room + .05); wide = 0
                    if s < 1.6: pic = pic.replace("tree:", "crown:").rstrip("b"); wide = 1.45
                    ops.append(((Y + A + 1) * PX - 1, len(ops), lambda X=X, Y=Y, s=s, pic=pic, wide=wide: plant(im, pic, X + A + .5, Y + A + 1, s, not city["cave"].get("decks"), wide))); continue
                ops.append(((Y + A + 1) * PX - 1, len(ops), lambda X=X, Y=Y, s=s, k=k: draw_small(im, k, (X + A + .5 - s / 2) * PX, (Y + A + 1 - s) * PX, s * PX, s * PX, region)))
    for tx, ty, k in trees:
        ops.append(((ty + A + 1) * PX - 1, len(ops), lambda tx=tx, ty=ty, k=k: draw_small(im, k, (tx + A) * PX, (ty + A) * PX, PX, PX, region)))
    # trees past the border too, where the map's edge is forest, so the woods carry on
    for ty in range(TH):
        for tx in range(TW):
            if A <= ty < A + th and A <= tx < A + tw: continue
            ey, ex = min(max(ty - A, 0), th - 1), min(max(tx - A, 0), tw - 1)
            if raw[ey][ex] in ("tree", "pines") and not wild:
                if city: ops.append(((ty + 1) * PX - 1, len(ops), lambda tx=tx, ty=ty, r=np.random.default_rng(tx * 7919 + ty): plant(im, kit % (r.integers(6) + 1), tx + r.uniform(.15, .85), ty + r.uniform(.7, 1.1), 2.3 + r.integers(4) * .25, True))); continue
                ops.append(((ty + 1) * PX - 1, len(ops), lambda tx=tx, ty=ty, k=raw[ey][ex]: draw_small(im, k, tx * PX, ty * PX, PX, PX, region)))
    for it in (city or {}).get("items", []):  # its buildings and things, each painted once and kept as a walk-behind front
        def place(it=it):
            q = cityart.picture(it["pic"]); w = int(it["w"] * PX); q = q.resize((w, int(q.height * w / q.width)), Image.LANCZOS)
            if q.height < (it.get("deep", 0) - .3) * PX: print(f"  WARNING {mid}: {it['pic']} at {it['x']},{it['y']} is {q.height / PX:.1f} tiles tall but blocks {it['deep']}")
            X, Y = int((it["x"] + A) * PX), int((it["y"] + 1 + A) * PX + PX * it.get("dy", .12) - q.height)
            more = {k: it[k] for k in ("when", "flat", "spin", "lit", "slide", "leans") if it.get(k)}
            if it.get("when"): return fronts.append((it["pic"], q, X, Y, Y + PX * .2 if it.get("flat") or it.get("low") else (it["y"] + 1 + A) * PX, more))  # (low: under his feet too, but on top of any water: a raft)  # there only at times, so never on the ground's own picture; flat: always under his feet
            if it.get("flat"): return im.alpha_composite(q, (max(0, X), max(0, Y)))  # on the ground: never in front of anyone
            if not it.get("hang") and not it.get("leans") and not it.get("noshadow"):
                m = int(PX * .5); sh = Image.new("RGBA", (w + 2 * m, int(PX * .6) + 2 * m), (0, 0, 0, 0)); ImageDraw.Draw(sh).ellipse((m + w * .03, m, m + w * .99, m + PX * .6), fill=(0, 0, 0, 100))
                im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(PX * .15)), (max(0, X - m), int((it["y"] + 1 + A) * PX - PX * .38) - m))
            if not it.get("when") and not it.get("leans"): im.alpha_composite(q, (max(0, X), max(0, Y)))  # a thing that comes and goes with the story is never painted in
            if not it.get("flat"): fronts.append((it["pic"], q, X, Y, (it["y"] + 1 + A) * PX, more))
        ops.append((0 if it.get("flat") else (it["y"] + 1 + A) * PX + (PX * .5 if it.get("hang") else 0), len(ops), place))
    for _, _, f in sorted(ops, key=lambda o: (o[0], o[1])): f()
    # write
    dname = mid.replace("gl-", "")
    os.makedirs(f"{OUT}/{dname}", exist_ok=True)
    for f in glob.glob(f"{OUT}/{dname}/front*.webp"): os.remove(f)
    calm = {"clouds": False} if city and (city.get("edge") == "dunes" or city.get("indoors") or city.get("clouds") is False) else {}  # no clouds over the desert
    entry = {**calm, "dir": dname + "/", "space": [tw, th], "S": 1, "ground": "ground.webp", "apron": A, "interim": True, **({"sky": False} if city and city.get("sky") is False else {}), **({"fight": list(city["fight"])} if city and city.get("fight") else {})}  # sky: False under the ground (no cloud shadows)
    if city and inside: fronts = [f for f in fronts if len(f) > 5 and f[5].get("when")]  # a room's things are part of its picture, but for those that come and go
    if city and (fronts or not inside):  # one sheet of fronts (each picture on it once, trimmed), listed in the index: a city has dozens, and the game's page may hold only 512 files
        SH = 96; seen = {}; SW = max([2048] + [round(q.width * SH / PX) + 2 for _, q, *_ in fronts])  # a picture wider than the sheet (a whole ship) makes a wider sheet
        big = {}  # a town's trees come in many sizes: each is kept once, at its largest, and the game scales it down
        for pic, q, *_ in fronts:
            if q.width > big.get(pic, (0, 0))[0]: big[pic] = q.size
        kept = lambda pic, q: (pic, big[pic] if pic.startswith("made/kit") else q.size)
        for pic, q in [(p, q) for p, q, *_ in fronts if kept(p, q)[1] == q.size]: seen.setdefault((pic, q.size), cityart.picture(pic).resize((round(q.width * SH / PX), round(q.height * SH / PX)), Image.LANCZOS))
        x = y = row = 0; at = {}
        for key, q in sorted(seen.items(), key=lambda e: -e[1].height):
            if x + q.width > SW: x, y, row = 0, y + row + 2, 0
            at[key] = [x, y, q.width, q.height]; x += q.width + 2; row = max(row, q.height)
        sheet = Image.new("RGBA", (SW, y + row), (0, 0, 0, 0))
        for key, q in seen.items(): sheet.paste(q, tuple(at[key][:2]))
        if seen: sheet.save(f"{OUT}/{dname}/sheet.webp", quality=78 if len(seen) > 50 or any(k[0].startswith("made/kit") for k in seen) else 84, method=6)
        entry.update(sheet="sheet.webp", fronts=[{"r": at[kept(pic, q)], "x": round(X / PX - A, 3), "y": round(Y / PX - A, 3), "base": round(foot / PX - A - 0.25, 3), "k": round(q.width / PX / at[kept(pic, q)][2] if pic.startswith("made/kit") else 1 / SH, 6), **(more[0] if more else {})} for pic, q, X, Y, foot, *more in fronts])
        if "cave" in city: entry["cave"] = True
    for f in glob.glob(f"{OUT}/{dname}/swap*.webp"): os.remove(f)
    for i, it in enumerate((city or {}).get("swaps", [])):  # things that change when Lee has done something: the game shows each by its flag
        q = cityart.picture(it["pic"]); w = round(it["w"] * 96); q = q.resize((w, round(q.height * w / q.width)), Image.LANCZOS); q.save(f"{OUT}/{dname}/swap{i}.webp", quality=86, method=4)
        entry.setdefault("builds", []).append({"file": f"swap{i}.webp", "x": round(it["x"] + it["w"] / 2, 3), "y": round(it["y"] + 1 + it["dy"], 3), "h": round(q.height / 96, 3), "flag": it["flag"]})
    im.convert("RGB").save(f"{OUT}/{dname}/ground.webp", quality=city.get("quality", 70 if any(f[0].startswith("made/kit") for f in fronts) else 74) if city and not inside else 82, method=6)  # (the page may hold only 256 MiB)
    if os.path.exists(f"{OUT}/{dname}/fronts.json"): os.remove(f"{OUT}/{dname}/fronts.json")
    if fronts and not city:
        fj = []
        for fname, q, X, Y, foot in fronts:
            q.save(f"{OUT}/{dname}/{fname}", quality=88, method=4)
            fj.append({"f": fname, "x": round(X / PX - A, 3), "y": round(Y / PX - A, 3), "base": round(foot / PX - A - 0.25, 3), "k": round(1 / PX, 6)})
        json.dump(fj, open(f"{OUT}/{dname}/fronts.json", "w")); entry["fronts"] = "fronts.json"  # rooms have none: no empty file
    with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "collage.py")) as lock:  # several maps can be painted at once, each by its own collage.py
        fcntl.flock(lock, fcntl.LOCK_EX); idx = json.load(open(f"{OUT}/index.json")); idx[mid] = entry
        with open(f"{OUT}/index.json.new", "w") as f: json.dump(idx, f, indent=1)
        os.replace(f"{OUT}/index.json.new", f"{OUT}/index.json")
    im.convert("RGB").resize((W // 4, H // 4)).save(os.path.join(os.environ.get("QC", "/tmp"), f"collage-{mid}.jpg"), quality=80)
    print(mid, tw, th, region, "fronts", len(fronts), os.path.getsize(f"{OUT}/{dname}/ground.webp") // 1024, "KB", flush=True)


if __name__ == "__main__":
    ids = sys.argv[1:]
    if not ids:
        idx = json.load(open(f"{OUT}/index.json"))
        ids = [os.path.basename(p)[:-5] for p in sorted(glob.glob("data/maps/gl-*.json"))]
        ids = [m for m in ids if m not in idx or idx[m].get("interim")]
    pats = harvest()
    print({k: len(v) for k, v in pats.items()}, flush=True)
    for k in pats:  # keep memory sane
        if len(pats[k]) > 40: pats[k] = [pats[k][i] for i in RNG.choice(len(pats[k]), 40, replace=False)]
    for mid in ids: build(mid, pats)
