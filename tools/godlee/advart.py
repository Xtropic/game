"""Pictures for the adventure places (tools/godlee/adventures.py lays them out, tools/godlee/collage.py paints them).

  cave(...)     the ground of a cave or a rocky shore: walls with a lit face you can see the height of, dark rock beyond,
                a floor that is wet where the water comes up, ledges, pools, and flat things lying about (decals)
  made/<name>   things painted here in code (cityart.thing): wheels, rafts, boats, gates, lamps, crystals, a tide clock...

See them: <venv>/python tools/godlee/advart.py sheet.jpg [spec ...]
"""
import math, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
from scipy import ndimage as ndi
import cityart
from cityart import INK, MADE, blur, rgbof, shade, thing

ROCK = {"rock", "cliff", "stonewall", "iwall"}
def wobble(x, y): return .09 * (np.sin(x * 2.1 + y * 1.3) + np.sin(y * 2.7 - x * .9 + 1) + .6 * np.sin(x * 5.3 - y * 4.1))  # the same sum as src/world/adventure.ts


def cave(im, raw, art, A, PX, rock):
    """im: the quilted ground so far. art: face, top (colours of the walls), tall (how high they stand, in tiles), open (True
    outdoors: the rock's top stays in daylight), bed (colour of the floor the water covers), wet, ledges, decals."""
    th, tw = len(raw), len(raw[0]); a = np.asarray(im.convert("RGB")).astype(np.float32).copy(); H, W = a.shape[:2]; r = np.random.default_rng(8)
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32); X, Y = (xx + .5) / PX - A, (yy + .5) / PX - A; wob = wobble(X, Y)
    def field(fn):  # how far inside a set of tiles each pixel is, with the same rounded, wandering edge as the game's own water
        g = np.array([[1. if fn(min(max(x, 0), tw - 1), min(max(y, 0), th - 1)) else 0. for x in range(-A - 1, tw + A + 1)] for y in range(-A - 1, th + A + 1)], np.float32)
        return ndi.map_coordinates(g, [Y - .5 + A + 1, X - .5 + A + 1], order=1, mode="nearest") + wob - .5
    def cover(boxes): s = {(x, y) for x0, y0, x1, y1 in boxes for y in range(y0, y1 + 1) for x in range(x0, x1 + 1)}; return field(lambda x, y: (x, y) in s or raw[y][x] in ROCK)
    wall = field(lambda x, y: raw[y][x] in ROCK) > 0; tex = np.tile(rock, (H // rock.shape[0] + 1, W // rock.shape[1] + 1, 1))[:H, :W].mean(-1, keepdims=True); tex = tex / tex.mean()
    small = lambda s, k=1.: np.array(Image.fromarray(ndi.gaussian_filter(r.standard_normal((H // 8, W // 8)), s).astype(np.float32)).resize((W, H), Image.BICUBIC))
    grain = small((1.2, 1.2)); grain /= grain.std(); big = small((7, 7)); big /= big.std()
    # ---- the floor
    near = lambda m: np.asarray(Image.fromarray((ndi.distance_transform_edt(m[::4, ::4]) * 4 / PX).astype(np.float32)).resize((W, H), Image.BILINEAR))
    if art.get("wet"):
        w = cover(art["wet"]); m = np.clip(w * 5, 0, 1)[..., None]; deep = np.clip(near(w > 0) / 2.5, 0, 1)[..., None]
        bed = np.array(art.get("bed", (96, 104, 92)), np.float32) * (1 - .30 * deep) * (1 + .05 * grain[..., None] + .05 * big[..., None]); q = np.sin(X * .8 + Y * 5.4 + 1.3 * np.sin(X * .9 + big)) ; bed = bed * (1 + .07 * q[..., None])
        a = a * (1 - m * .82) + bed * m * .82; a *= 1 - .28 * np.exp(-(w / .05) ** 2)[..., None] * (w > -.2)[..., None]
    if art.get("ledges"):  # a shelf of rock standing up out of the water: its top is dry, its face is steep and slippery
        s = {(x, y) for x0, y0, x1, y1 in art["ledges"] for y in range(y0, y1 + 1) for x in range(x0, x1 + 1)}; g = field(lambda x, y: (x, y) in s); up = g > 0; run = np.full(W, 1e6, np.float32); dep = np.zeros((H, W), np.float32)
        for y in range(H): run = np.where(up[y], 0, run + 1); dep[y] = run
        t = dep / (PX * .62); f = (dep > 0) & (t < 1) & ~wall; col = np.array(art["face"], np.float32); a = np.where(f[..., None], col * tex * (1.0 - .5 * t)[..., None] * (1 + .10 * np.sin(Y * 22 + big))[..., None], a)
        a = np.where(up[..., None], a * (1.1 + .16 * np.exp(-(g / .05) ** 2))[..., None], a)
    out = near(~wall); a *= (1 - .42 * np.exp(-out * 3.2))[..., None]
    if any("water" in row for row in raw):  # water that never goes away, drawn just as the game draws the tide
        w = field(lambda x, y: raw[y][x] in ROCK or raw[y][x] == "water"); d = np.clip(near(w > 0) / 2.2, 0, 1); q = np.sin(X * 2.3 + 1.7 * np.sin(Y * 1.9)) + np.sin(Y * 2.9 + 1.5 * np.sin(X * 1.7)); line = np.clip(1 - np.abs(q) * 5.5, 0, 1); foam = np.clip(1 - w / .07, 0, 1) * (w > 0)
        c = np.array((92, 196, 204), np.float32) + (np.array((16, 92, 128), np.float32) - np.array((92, 196, 204), np.float32)) * d[..., None]; c = c + (np.array((210, 248, 255)) - c) * (line * .34)[..., None]; c = c + (np.array((232, 252, 255)) - c) * (foam * .85)[..., None]
        al = (np.clip(w * 16, 0, 1) * np.maximum(foam * .9, .72 + .22 * d))[..., None]; a = a * (1 - al) + c * al
    # ---- the walls
    run = np.full(W, 1e6, np.float32); below = np.zeros((H, W), np.float32)
    for y in range(H - 1, -1, -1): run = np.where(wall[y], run + 1, 0); below[y] = run
    run = np.full(W, 1e6, np.float32); above = np.zeros((H, W), np.float32)
    for y in range(H): run = np.where(wall[y], run + 1, 0); above[y] = run
    tall = art.get("tall", 1.7) * PX * (1 + .07 * big); face = wall & (below < tall); t = np.clip(below / tall, 0, 1)
    streak = np.array(Image.fromarray(ndi.gaussian_filter(r.standard_normal((H // 8, W // 3)), (PX / 18, 1.4)).astype(np.float32)).resize((W, H), Image.BILINEAR)); streak /= streak.std()
    fc = np.array(art["face"], np.float32) * tex ** .8 * (.50 + .62 * t + .055 * streak + .07 * np.sin(below / PX * 13 + big * 1.6))[..., None]
    if art.get("vein"): v = np.clip(1 - np.abs(np.sin(X * 1.1 + below / PX * 2.6 + big * 1.4)) * 9, 0, 1)[..., None]; fc = fc * (1 - v * .7) + np.array(art["vein"], np.float32) * v * .7  # a seam of something that shines
    dist = near(wall); tp = np.array(art["top"], np.float32) * tex * (1 + .06 * grain[..., None])
    tp = a * .92 * (1 + .05 * big[..., None]) if art.get("open") else tp * (.16 + .84 * np.exp(-np.maximum(0, dist - .35) * 1.15))[..., None]
    a = np.where(wall[..., None], np.where(face[..., None], fc, tp), a)
    rim = wall & (np.abs(below - tall) < PX * .05); lip = wall & ~face & (above < PX * .07); a = np.where((rim | lip)[..., None], np.minimum(255, np.array(art["face"], np.float32) * 1.42), a)
    foot = wall & (below < PX * .12); a = np.where(foot[..., None], a * .62, a)
    im = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)).convert("RGBA")
    for pic, x, y, w in art.get("decals", []):
        q = cityart.picture(pic); q = q.resize((max(1, int(w * PX)), max(1, int(q.height * w * PX / q.width))), Image.LANCZOS); im.alpha_composite(q, (int((x + A) * PX), int((y + A) * PX)))
    return im


# ---------------------------------------------------------------- things
def _p(k, *pts): return [(x * k, y * k) for x, y in pts]
def _glow(im, k, x, y, r, col, a=120):
    g = Image.new("RGBA", im.size, (*col, 0)); ImageDraw.Draw(g).ellipse(((x - r) * k, (y - r) * k, (x + r) * k, (y + r) * k), fill=(*col, a)); g = g.filter(ImageFilter.GaussianBlur(r * k * .35)); w, h = im.size; m = np.asarray(g).copy(); yy, xx = np.mgrid[0:h, 0:w]; m[..., 3] = m[..., 3] * np.clip(np.minimum(np.minimum(xx, w - 1 - xx), np.minimum(yy, h - 1 - yy)) / (.14 * k), 0, 1); im.alpha_composite(Image.fromarray(m))  # never cut off square at the picture's edge
IRON, BRASS, WOOD, STONE = (92, 98, 108), (214, 164, 70), (158, 108, 62), (138, 130, 120)


@thing(1.6, 1.8)
def wheel(im, d, k, col="c8402e"):  # a sluice wheel on its post: turn it and a gate under the sea opens or shuts
    shade(im, (.2 * k, 1.1 * k, 1.4 * k, 1.8 * k), STONE, lambda m: m.rounded_rectangle((.28 * k, 1.28 * k, 1.32 * k, 1.74 * k), 30, fill=255)); shade(im, (.66 * k, .7 * k, .94 * k, 1.5 * k), IRON, lambda m: m.rectangle((.7 * k, .7 * k, .9 * k, 1.4 * k), fill=255))
    q = ImageDraw.Draw(im); c = rgbof(col)
    q.ellipse((.16 * k, .06 * k, 1.44 * k, 1.34 * k), outline=INK, width=int(.17 * k)); q.ellipse((.19 * k, .09 * k, 1.41 * k, 1.31 * k), outline=c, width=int(.11 * k)); q.arc((.2 * k, .1 * k, 1.4 * k, 1.3 * k), 190, 300, fill=tuple(min(255, v + 60) for v in c), width=int(.05 * k))
    for i in range(3):
        an = i * math.pi / 3 + .3; x, y = math.cos(an) * .52, math.sin(an) * .52; q.line(_p(k, (.8 - x, .7 - y), (.8 + x, .7 + y)), fill=INK, width=int(.13 * k)); q.line(_p(k, (.8 - x, .7 - y), (.8 + x, .7 + y)), fill=c, width=int(.08 * k))
    shade(im, (.6 * k, .5 * k, 1 * k, .9 * k), BRASS, lambda m: m.ellipse((.66 * k, .56 * k, .94 * k, .84 * k), fill=255))


@thing(3, 1.15)
def raft(im, d, k, _="1"):
    for i in range(4): y = .08 + i * .25; shade(im, (0, y * k, 3 * k, (y + .3) * k), (170 - i % 2 * 16, 118 - i % 2 * 12, 70), lambda m: m.rounded_rectangle((.05 * k, y * k, 2.95 * k, (y + .24) * k), 34, fill=255), .6, 1.2)
    q = ImageDraw.Draw(im)
    for x in (.45, 2.45): q.rectangle((x * k, .05 * k, (x + .12) * k, 1.08 * k), fill=(222, 198, 150), outline=INK, width=4)


@thing(1.15, 3)
def raftup(im, d, k, _="1"): im.alpha_composite(cityart.made("raft").rotate(90, expand=True).resize(im.size))


@thing(2.6, 1.5)
def rowboat(im, d, k, col="3f7fa6"):
    c = rgbof(col); hull = _p(k, (.05, .42), (2.55, .42), (2.2, 1.2), (1.9, 1.38), (.7, 1.38), (.4, 1.2)); shade(im, (0, .3 * k, 2.6 * k, 1.45 * k), c, lambda m: m.polygon(hull, fill=255), .55, 1.25)
    shade(im, (0, .2 * k, 2.6 * k, .75 * k), (196, 146, 90), lambda m: m.ellipse((.04 * k, .22 * k, 2.56 * k, .7 * k), fill=255), .8, 1.15); q = ImageDraw.Draw(im); q.ellipse((.22 * k, .3 * k, 2.38 * k, .62 * k), fill=(92, 62, 38))
    for x in (.8, 1.55): shade(im, (x * k, .28 * k, (x + .3) * k, .64 * k), (206, 160, 104), lambda m: m.rectangle((x * k, .3 * k, (x + .24) * k, .62 * k), fill=255))
    q = ImageDraw.Draw(im); q.line(_p(k, (.3, .95), (2.3, .95)), fill=(240, 232, 214), width=int(.06 * k)); [q.line(_p(k, (a, .1), (b, .95)), fill=(222, 178, 116), width=int(.07 * k)) for a, b in ((.6, .2), (1.9, 2.4))]


@thing(1.05, 1.15)
def soapcrate(im, d, k, _="1"):  # a crate of smuggled soap
    shade(im, (.02 * k, .12 * k, 1.03 * k, 1.12 * k), (184, 134, 80), lambda m: m.rectangle((.07 * k, .3 * k, .98 * k, 1.08 * k), fill=255), .6, 1.2); q = ImageDraw.Draw(im); q.rectangle((.13 * k, .38 * k, .92 * k, 1.01 * k), outline=(108, 70, 40), width=12)
    for i, c in enumerate(((244, 160, 190), (170, 220, 210), (246, 226, 150))): shade(im, ((.08 + i * .3) * k, .08 * k, (.4 + i * .3) * k, .36 * k), c, lambda m: m.rounded_rectangle(((.12 + i * .29) * k, .14 * k, (.37 + i * .29) * k, .34 * k), 16, fill=255), .8, 1.15)
    q = ImageDraw.Draw(im); q.ellipse((.34 * k, .52 * k, .71 * k, .89 * k), fill=(246, 238, 220), outline=INK, width=5); [q.ellipse(((x - z) * k, (y - z) * k, (x + z) * k, (y + z) * k), outline=(90, 130, 170), width=7) for x, y, z in ((.47, .73, .08), (.6, .65, .05), (.58, .79, .04))]


@thing(1.1, 1)
def plate(im, d, k, _="1"):  # a stone slab that sinks when something heavy sits on it
    shade(im, (0, 0, 1.1 * k, 1 * k), (164, 154, 140), lambda m: m.rounded_rectangle((.05 * k, .06 * k, 1.05 * k, .95 * k), 24, fill=255), .7, 1.15); q = ImageDraw.Draw(im); q.rounded_rectangle((.17 * k, .18 * k, .93 * k, .83 * k), 20, outline=(96, 88, 80), width=9); q.pieslice((.35 * k, .32 * k, .74 * k, .7 * k), 0, 360, fill=(226, 206, 150)); q.ellipse((.44 * k, .28 * k, .8 * k, .64 * k), fill=(158, 148, 134))


@thing(2, 2)
def gate(im, d, k, col="5c626c"):
    c = rgbof(col); q = ImageDraw.Draw(im)
    for x in (.12, .5, .88, 1.26, 1.64): shade(im, ((x - .05) * k, .05 * k, (x + .27) * k, 1.96 * k), c, lambda m: (m.rectangle((x * k, .26 * k, (x + .18) * k, 1.92 * k), fill=255), m.polygon(_p(k, (x - .02, .28), (x + .09, .06), (x + .2, .28)), fill=255)), .5, 1.35)
    for y in (.55, 1.45): shade(im, (0, (y - .05) * k, 2 * k, (y + .25) * k), c, lambda m: m.rectangle((.03 * k, y * k, 1.97 * k, (y + .17) * k), fill=255), .6, 1.3)
    shade(im, (.72 * k, .86 * k, 1.28 * k, 1.4 * k), BRASS, lambda m: m.rounded_rectangle((.78 * k, .92 * k, 1.22 * k, 1.34 * k), 18, fill=255)); q = ImageDraw.Draw(im); q.ellipse((.94 * k, 1.0 * k, 1.06 * k, 1.12 * k), fill=INK); q.rectangle((.975 * k, 1.08 * k, 1.025 * k, 1.24 * k), fill=INK)


@thing(.8, 2.9)
def gateside(im, d, k, _="1"):  # a gate across a passage that runs left to right, seen end on
    for y in (.15, .6, 1.05, 1.5, 1.95, 2.4): shade(im, (.2 * k, y * k, .6 * k, (y + .42) * k), IRON, lambda m: m.rounded_rectangle((.27 * k, y * k, .53 * k, (y + .36) * k), 20, fill=255), .55, 1.35)
    shade(im, (.3 * k, 0, .5 * k, 2.9 * k), IRON, lambda m: m.rectangle((.34 * k, .05 * k, .46 * k, 2.85 * k), fill=255), .5, 1.25)


@thing(1.1, 2)
def moonlamp(im, d, k, arg="1"):  # "1" "2" "3": a thin moon, half a moon, a full moon;  "1l": lit
    lit = arg.endswith("l"); n = int(arg[0]); body = BRASS if lit else (124, 112, 92)
    if lit: _glow(im, k, .55, .62, .54, (255, 226, 140), 170)
    shade(im, (.3 * k, 1.6 * k, .8 * k, 1.98 * k), body, lambda m: m.polygon(_p(k, (.42, 1.66), (.68, 1.66), (.8, 1.94), (.3, 1.94)), fill=255)); shade(im, (.46 * k, 1.0 * k, .64 * k, 1.8 * k), body, lambda m: m.rectangle((.49 * k, 1.05 * k, .61 * k, 1.75 * k), fill=255))
    shade(im, (.1 * k, .16 * k, 1 * k, 1.1 * k), body, lambda m: m.ellipse((.13 * k, .2 * k, .97 * k, 1.04 * k), fill=255)); q = ImageDraw.Draw(im); q.ellipse((.21 * k, .28 * k, .89 * k, .96 * k), fill=(28, 34, 58)); on = (255, 240, 176) if lit else (150, 156, 160)
    b = (.25 * k, .32 * k, .85 * k, .92 * k)
    if n == 3: q.ellipse(b, fill=on)
    else:
        q.pieslice(b, -90, 90, fill=on)
        if n == 1: q.ellipse((.4 * k, .32 * k, .7 * k, .92 * k), fill=(28, 34, 58)); q.pieslice((.31 * k, .32 * k, .79 * k, .92 * k), -90, 90, fill=(28, 34, 58))
    shade(im, (.45 * k, .02 * k, .65 * k, .24 * k), body, lambda m: m.ellipse((.48 * k, .06 * k, .62 * k, .2 * k), fill=255))


@thing(3.6, 1.7)
def mural(im, d, k, _="1"):  # three moons painted on a slab: thin, half, full, with footprints between them
    shade(im, (0, 0, 3.6 * k, 1.7 * k), (168, 156, 138), lambda m: m.polygon(_p(k, (.12, .3), (.5, .08), (3.1, .06), (3.5, .26), (3.52, 1.4), (3.2, 1.62), (.4, 1.64), (.08, 1.36)), fill=255), .75, 1.12); q = ImageDraw.Draw(im); blue, pale = (52, 76, 122), (250, 238, 196)
    for i, x in enumerate((.72, 1.8, 2.88)):
        q.ellipse(((x - .4) * k, .3 * k, (x + .4) * k, 1.1 * k), fill=blue); b = ((x - .33) * k, .37 * k, (x + .33) * k, 1.03 * k)
        if i == 2: q.ellipse(b, fill=pale)
        else: q.pieslice(b, -90, 90, fill=pale)
        if i == 0: q.pieslice(((x - .23) * k, .37 * k, (x + .23) * k, 1.03 * k), -90, 90, fill=blue)
        for j in range(i + 1): q.ellipse(((x - .05 + (j - i / 2) * .17) * k, 1.28 * k, (x + .05 + (j - i / 2) * .17) * k, 1.4 * k), fill=(150, 54, 42))
    for x in (1.26, 2.34): q.polygon(_p(k, (x - .1, .62), (x + .02, .62), (x + .02, .54), (x + .14, .7), (x + .02, .86), (x + .02, .78), (x - .1, .78)), fill=(150, 54, 42))


@thing(1.8, 1.8)
def crystals(im, d, k, col="8fd8f0"):
    c = rgbof(col); _glow(im, k, .9, 1.1, .7, c, 80); r = np.random.default_rng(sum(c))
    for x, h, w, l in ((.45, .8, .17, -.22), (1.35, .9, .18, .24), (.7, 1.35, .22, -.1), (1.1, 1.5, .24, .08), (.9, 1.0, .2, 0)):
        by, ty = 1.68, 1.68 - h; tx = x + l; pts = _p(k, (x - w, by), (tx - w, ty + .22), (tx, ty), (tx + w, ty + .22), (x + w, by)); v = float(r.uniform(.85, 1.15)); shade(im, ((min(x, tx) - w) * k - 6, ty * k - 6, (max(x, tx) + w) * k + 6, by * k + 6), tuple(min(255, q * v) for q in c), lambda m: m.polygon(pts, fill=255), .5, 1.35)
        ImageDraw.Draw(im).polygon(_p(k, (x - w * .3, by), (tx - w * .3, ty + .2), (tx, ty), (tx + w * .25, ty + .22), (x + w * .1, by)), fill=tuple(int(min(255, q * .5 + 140)) for q in c))
    shade(im, (.1 * k, 1.5 * k, 1.7 * k, 1.8 * k), (96, 92, 100), lambda m: m.ellipse((.16 * k, 1.54 * k, 1.64 * k, 1.78 * k), fill=255))


@thing(4, 2.4)
def glowthreads(im, d, k, col="7fe8e0"):  # the sticky threads cave glow-worms hang from the roof, with a little blue light at the top of each
    c = rgbof(col); r = np.random.default_rng(12); q = ImageDraw.Draw(im)
    for i in range(34):
        x, y, n = r.uniform(.1, 3.9), r.uniform(.05, .5), r.uniform(.5, 1.7); q.line(_p(k, (x, y), (x, y + n)), fill=(*c, 70), width=4)
        for j in range(int(n / .12)): z = .013 + .008 * (j % 3); q.ellipse(((x - z) * k, (y + j * .12) * k, (x + z) * k, (y + j * .12 + 2 * z) * k), fill=(*c, 150))
    for i in range(46): x, y = r.uniform(.1, 3.9), r.uniform(.03, .55); _z = r.uniform(.022, .05); q.ellipse(((x - 2.2 * _z) * k, (y - 2.2 * _z) * k, (x + 2.2 * _z) * k, (y + 2.2 * _z) * k), fill=(*c, 60)); q.ellipse(((x - _z) * k, (y - _z) * k, (x + _z) * k, (y + _z) * k), fill=(226, 255, 250, 255))


@thing(1.1, 1.9)
def stalagmite(im, d, k, col="9c8a78"):  # built up from the floor, one drip at a time
    c = rgbof(col)
    for x, h, w in ((.3, .9, .2), (.82, 1.15, .2), (.55, 1.7, .29)): shade(im, ((x - w) * k - 5, (1.82 - h) * k - 5, (x + w) * k + 5, 1.86 * k), c, lambda m: m.polygon([((x + s * w * (.12 + .88 * (i / 10) ** 1.5)) * k, (1.82 - h + h * i / 10) * k) for s, rng in ((-1, range(11)), (1, range(10, -1, -1))) for i in rng], fill=255), .5, 1.3); [ImageDraw.Draw(im).arc(((x - w * .8 * f) * k, (1.82 - h + h * f - .06) * k, (x + w * .8 * f) * k, (1.82 - h + h * f + .06) * k), 10, 170, fill=tuple(int(v * .6) for v in c), width=5) for f in (.35, .55, .75, .92)]


@thing(2.6, 1.6)
def rockpool(im, d, k, _="1"):  # a rock pool, busy as a market
    shade(im, (0, .05 * k, 2.6 * k, 1.6 * k), (146, 132, 116), lambda m: m.polygon(_p(k, (.1, .75), (.4, .25), (1.1, .1), (1.9, .18), (2.45, .6), (2.4, 1.2), (1.7, 1.5), (.7, 1.48), (.2, 1.2)), fill=255), .6, 1.2); shade(im, (.3 * k, .3 * k, 2.3 * k, 1.35 * k), (54, 152, 168), lambda m: m.ellipse((.36 * k, .36 * k, 2.2 * k, 1.28 * k), fill=255), .65, 1.35); q = ImageDraw.Draw(im)
    for x, y, c in ((.8, .7, (200, 60, 70)), (1.75, 1.0, (232, 130, 60))):  # anemones
        for i in range(10): an = i * .628; q.line(_p(k, (x, y), (x + math.cos(an) * .15, y + math.sin(an) * .11)), fill=c, width=11)
        q.ellipse(((x - .06) * k, (y - .05) * k, (x + .06) * k, (y + .05) * k), fill=tuple(min(255, v + 50) for v in c))
    for x, y, z in ((1.3, .55, .13), ): q.polygon([((x + math.cos(i * math.pi / 5 - 1.57) * (z if i % 2 == 0 else z * .42)) * k, (y + math.sin(i * math.pi / 5 - 1.57) * (z if i % 2 == 0 else z * .42) * .8) * k) for i in range(10)], fill=(246, 150, 62), outline=(170, 84, 30))
    for x, y in ((.3, 1.05), (2.2, .5), (1.0, 1.4), (2.15, 1.25), (.5, .32)): shade(im, ((x - .12) * k, (y - .12) * k, (x + .12) * k, (y + .1) * k), (206, 194, 168), lambda m: m.polygon(_p(k, (x - .1, y + .07), (x, y - .09), (x + .1, y + .07)), fill=255), .6, 1.2, 3)


@thing(1.2, 1.3)
def weed(im, d, k, col="4c7a3c"):
    c = rgbof(col); r = np.random.default_rng(4)
    for i in range(9):
        x, l, h = .3 + i * .075, r.uniform(-.22, .22), r.uniform(.6, 1.1); pts = [((x + l * (j / 8) ** 1.4 + .05 * math.sin(j * 1.3 + i)) * k, (1.22 - h * j / 8) * k) for j in range(9)]; q = ImageDraw.Draw(im); q.line(pts, fill=INK, width=30, joint="curve"); q.line(pts, fill=tuple(int(v * r.uniform(.8, 1.3)) for v in c), width=20, joint="curve")


@thing(.7, .6)
def starfish(im, d, k, col="ee8a3c"):
    c = rgbof(col); shade(im, (0, 0, .7 * k, .6 * k), c, lambda m: m.polygon([((.35 + math.cos(i * math.pi / 5 - 1.4) * (.3 if i % 2 == 0 else .12)) * k, (.3 + math.sin(i * math.pi / 5 - 1.4) * (.27 if i % 2 == 0 else .11)) * k) for i in range(10)], fill=255), .7, 1.25, 3)


@thing(1.6, 1.8)
def anchor(im, d, k, _="1"):
    q = ImageDraw.Draw(im)
    for w, c in ((.2, INK[:3]), (.13, IRON)): q.line(_p(k, (.8, .35), (.95, 1.45)), fill=c, width=int(w * k)); q.line(_p(k, (.45, .62), (1.2, .5)), fill=c, width=int(w * k)); q.arc((.3 * k, .55 * k, 1.5 * k, 1.68 * k), 25, 165, fill=c, width=int(w * k)); q.ellipse((.64 * k, .08 * k, .96 * k, .4 * k), outline=c, width=int(w * .7 * k))


@thing(2.2, 1.6)
def rubble(im, d, k, col="8a7c6c"):  # loose stones across a hidden way
    c = rgbof(col); r = np.random.default_rng(9)
    for x, y, z in ((.5, .5, .34), (1.15, .42, .4), (1.75, .55, .34), (.35, 1.05, .36), (.95, 1.0, .4), (1.55, 1.08, .4), (1.95, 1.15, .24)): v = float(r.uniform(.85, 1.15)); shade(im, ((x - z) * k - 6, (y - z) * k - 6, (x + z) * k + 6, (y + z) * k + 6), tuple(q * v for q in c), lambda m: m.polygon([((x + math.cos(i) * z * (.85 + .15 * math.sin(i * 3 + x * 9))) * k, (y + math.sin(i) * z * (.8 + .16 * math.cos(i * 4 + y * 7))) * k) for i in np.arange(0, 6.28, .7)], fill=255), .5, 1.3)


@thing(1, 1.1)
def rotplank(im, d, k, _="1"):  # a plank that has been wet for a hundred years
    for i in range(3): shade(im, (.0, (.05 + i * .33) * k, 1 * k, (.4 + i * .33) * k), (128 - i * 8, 96, 66), lambda m: m.polygon(_p(k, (.0, .08 + i * .33), (1, .06 + i * .33), (1, .34 + i * .33), (.62, .37 + i * .33), (.55, .3 + i * .33), (.48, .37 + i * .33), (0, .36 + i * .33)), fill=255), .65, 1.15, 3)


@thing(6, 5)
def tideclock(im, d, k, arg="0"):  # the tide clock: a great brass face, a Moon that goes round once in 12 hours 25 minutes. "1": running
    shade(im, (.1 * k, .6 * k, 5.9 * k, 5 * k), (120, 116, 124), lambda m: (m.rectangle((.5 * k, 2.6 * k, 5.5 * k, 4.9 * k), fill=255), m.ellipse((.4 * k, .1 * k, 5.6 * k, 4.9 * k), fill=255)), .55, 1.15, 6)
    if arg == "1": _glow(im, k, 3, 2.4, 2.1, (255, 214, 120), 110)
    shade(im, (.7 * k, .3 * k, 5.3 * k, 4.7 * k), BRASS, lambda m: m.ellipse((.85 * k, .4 * k, 5.15 * k, 4.6 * k), fill=255), .55, 1.3, 6); shade(im, (1.1 * k, .7 * k, 4.9 * k, 4.3 * k), (36, 64, 104), lambda m: m.ellipse((1.2 * k, .74 * k, 4.8 * k, 4.26 * k), fill=255), .7, 1.3); q = ImageDraw.Draw(im)
    q.pieslice((1.2 * k, .74 * k, 4.8 * k, 4.26 * k), 20, 160, fill=(56, 148, 168)); [q.arc(((1.3 + i * .56) * k, (3.0 + .1 * (i % 2)) * k, (1.9 + i * .56) * k, (3.4 + .1 * (i % 2)) * k), 200, 340, fill=(214, 246, 250), width=9) for i in range(6)]
    for i in range(12): an = i * math.pi / 6; q.ellipse(((3 + math.cos(an) * 1.98 - .09) * k, (2.5 + math.sin(an) * 1.94 - .09) * k, (3 + math.cos(an) * 1.98 + .09) * k, (2.5 + math.sin(an) * 1.94 + .09) * k), fill=(96, 62, 24))
    for x, y, z in ((2.1, 1.5, .05), (3.9, 1.7, .04), (3.4, 1.15, .06), (2.6, 2.1, .04), (4.2, 2.2, .05)): q.ellipse(((x - z) * k, (y - z) * k, (x + z) * k, (y + z) * k), fill=(250, 240, 200))
    if arg == "1": q.line(_p(k, (3, 2.5), (3.75, 1.35)), fill=(250, 226, 150), width=26); shade(im, (3.35 * k, .85 * k, 4.2 * k, 1.75 * k), (250, 240, 200), lambda m: m.ellipse((3.45 * k, .95 * k, 4.1 * k, 1.6 * k), fill=255), .8, 1.1)
    else: q.ellipse((3.45 * k, .95 * k, 4.1 * k, 1.6 * k), fill=(20, 26, 44), outline=(96, 62, 24), width=10)  # the hole where the Moon should be
    shade(im, (2.75 * k, 2.25 * k, 3.25 * k, 2.75 * k), BRASS, lambda m: m.ellipse((2.8 * k, 2.3 * k, 3.2 * k, 2.7 * k), fill=255))
    for x, z in ((.75, .5), (5.3, .42)):  # cogs
        shade(im, ((x - z) * k - 9, (4.2 - z) * k - 9, (x + z) * k + 9, (4.2 + z) * k + 9), (188, 134, 62), lambda m: ([m.polygon([((x + math.cos(i * .7854 + e) * z * g) * k, (4.2 + math.sin(i * .7854 + e) * z * g) * k) for e, g in ((-.2, .8), (-.13, 1), (.13, 1), (.2, .8))], fill=255) for i in range(8)], m.ellipse(((x - z * .82) * k, (4.2 - z * .82) * k, (x + z * .82) * k, (4.2 + z * .82) * k), fill=255))); ImageDraw.Draw(im).ellipse(((x - z * .3) * k, (4.2 - z * .3) * k, (x + z * .3) * k, (4.2 + z * .3) * k), fill=(70, 46, 26))


@thing(2.6, 2)
def cauldron(im, d, k, _="1"):  # a soap-boiler's copper, big enough to bath a cow
    shade(im, (.1 * k, .3 * k, 2.5 * k, 1.95 * k), (206, 116, 62), lambda m: (m.pieslice((.2 * k, -.7 * k, 2.4 * k, 1.9 * k), 0, 180, fill=255), m.rectangle((.2 * k, .5 * k, 2.4 * k, .7 * k), fill=255)), .45, 1.4, 5); shade(im, (.05 * k, .3 * k, 2.55 * k, .95 * k), (230, 146, 84), lambda m: m.ellipse((.1 * k, .34 * k, 2.5 * k, .92 * k), fill=255), .8, 1.2); q = ImageDraw.Draw(im); q.ellipse((.3 * k, .42 * k, 2.3 * k, .84 * k), fill=(74, 40, 28)); q.arc((.45 * k, .5 * k, 1.2 * k, 1.7 * k), 110, 200, fill=(255, 214, 160), width=18)


@thing(2.4, 1.3)
def soapbars(im, d, k, _="1"):  # a neat stack of posh soap
    r = np.random.default_rng(2)
    for row, n in ((0, 5), (1, 4), (2, 3)):
        for i in range(n): x, y = .12 + row * .22 + i * .43, .9 - row * .33; c = ((244, 160, 190), (170, 220, 210), (246, 226, 150), (190, 180, 232))[int(r.integers(4))]; shade(im, (x * k - 4, (y - .02) * k, (x + .42) * k, (y + .36) * k), c, lambda m: m.rounded_rectangle((x * k, y * k, (x + .38) * k, (y + .3) * k), 20, fill=255), .75, 1.15, 3)


@thing(3, 5)
def lightshaft(im, d, k, _="1"):  # daylight down a crack in the roof
    g = Image.new("RGBA", im.size, (255, 246, 206, 0)); q = ImageDraw.Draw(g); q.polygon(_p(k, (1.1, 0), (1.7, 0), (2.8, 4.8), (.3, 4.8)), fill=(255, 246, 206, 74)); q.polygon(_p(k, (1.25, 0), (1.55, 0), (2.1, 4.8), (1.0, 4.8)), fill=(255, 250, 226, 70)); im.alpha_composite(g.filter(ImageFilter.GaussianBlur(k * .10)))


@thing(1.4, 1.2)
def pedestal(im, d, k, arg="0"):  # "1": with the brass Moon on it
    shade(im, (.1 * k, .4 * k, 1.3 * k, 1.18 * k), (150, 142, 140), lambda m: m.polygon(_p(k, (.3, .55), (1.1, .55), (1.24, 1.14), (.16, 1.14)), fill=255)); shade(im, (.1 * k, .35 * k, 1.3 * k, .7 * k), (182, 174, 168), lambda m: m.ellipse((.2 * k, .4 * k, 1.2 * k, .68 * k), fill=255))
    if arg == "1": _glow(im, k, .7, .32, .3, (255, 236, 160), 150); shade(im, (.35 * k, .0, 1.05 * k, .62 * k), (250, 236, 180), lambda m: m.ellipse((.42 * k, .04 * k, .98 * k, .58 * k), fill=255), .75, 1.12)


@thing(1.04, 1)
def stepstone(im, d, k, _="1"):
    shade(im, (0, 0, 1.04 * k, 1 * k), (168, 158, 144), lambda m: m.polygon([((.52 + math.cos(i) * .47 * (1 + .06 * math.sin(i * 3))) * k, (.5 + math.sin(i) * .44 * (1 + .06 * math.cos(i * 4))) * k) for i in np.arange(0, 6.28, .45)], fill=255), .7, 1.18)


@thing(1.2, 1.3)
def campfire(im, d, k, _="1"):
    _glow(im, k, .6, .7, .5, (255, 170, 70), 130); q = ImageDraw.Draw(im)
    for a, b in (((.2, 1.08), (.95, .82)), ((1.0, 1.08), (.25, .82))): q.line(_p(k, a, b), fill=INK, width=int(.17 * k)); q.line(_p(k, a, b), fill=(140, 96, 58), width=int(.12 * k))
    for c, w, h in (((236, 96, 30), .3, .85), ((255, 168, 50), .21, .62), ((255, 232, 140), .11, .36)): q.polygon(_p(k, (.6 - w, .92), (.6 - w * .8, .92 - h * .42), (.6 - w * .35, .92 - h * .55), (.6, .92 - h), (.6 + w * .4, .92 - h * .6), (.6 + w * .85, .92 - h * .4), (.6 + w, .92)), fill=c); q.ellipse(((.6 - w) * k, (.92 - w * .5) * k, (.6 + w) * k, (.92 + w * .5) * k), fill=c)
    for i in range(9): an = i * .698; x, y = .6 + math.cos(an) * .47, .98 + math.sin(an) * .22; q.ellipse(((x - .1) * k, (y - .08) * k, (x + .1) * k, (y + .08) * k), fill=(126, 118, 110), outline=INK, width=4)


@thing(1, .95)
def hole(im, d, k, _="1"):  # a round pothole worn by a stone going round and round in the tide
    shade(im, (0, 0, 1 * k, .95 * k), (150, 138, 122), lambda m: m.ellipse((.03 * k, .05 * k, .97 * k, .92 * k), fill=255), .75, 1.1); ImageDraw.Draw(im).ellipse((.13 * k, .15 * k, .87 * k, .82 * k), fill=(20, 18, 22))



import glob, importlib, os  # noqa: E402  (each place's own things: advart_<id>.py, found by its name)
if __name__ == "__main__": sys.modules["advart"] = sys.modules["__main__"]
for _f in sorted(glob.glob(os.path.join(os.path.dirname(os.path.abspath(__file__)), "advart_*.py"))): importlib.import_module(os.path.basename(_f)[:-3])


if __name__ == "__main__":
    base = set(MADE) - {"washing", "bunting", "vat", "skyboat", "chorten"}; specs = sys.argv[2:] or ["made/" + s for s in ("wheel", "raft", "raftup", "rowboat", "soapcrate", "plate", "gate", "moonlamp:1", "moonlamp:2l", "moonlamp:3l", "mural", "crystals", "glowthreads", "stalagmite", "rockpool", "weed", "starfish", "anchor", "rubble", "rotplank", "tideclock:0", "tideclock:1", "cauldron", "soapbars", "lightshaft", "pedestal:1", "hole")]
    S = Image.new("RGB", (1800, 1500), (70, 74, 84)); x = y = 0
    for s in specs:
        q = cityart.picture(s).copy(); q.thumbnail((290, 240)); S.paste(q, (x, y), q); x += 300
        if x > 1550: x = 0; y += 250
    S.save(sys.argv[1])
