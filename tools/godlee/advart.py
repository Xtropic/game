"""Pictures for the adventure places (tools/godlee/adventures.py lays them out, tools/godlee/collage.py paints them).

  cave(...)     the ground of a cave or a rocky shore: walls with a lit face you can see the height of, dark rock beyond,
                a floor that is wet where the water comes up, ledges, pools, and flat things lying about (decals)
  made/<name>   things painted here in code (cityart.thing): wheels, rafts, boats, gates, lamps, crystals, a tide clock...

See them: <venv>/python tools/godlee/advart.py sheet.jpg [spec ...]
"""
import math, os, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
from scipy import ndimage as ndi
import cityart
from cityart import INK, MADE, blur, rgbof, shade, thing

ROCK = {"rock", "cliff", "stonewall", "iwall"}
def wobble(x, y): return .09 * (np.sin(x * 2.1 + y * 1.3) + np.sin(y * 2.7 - x * .9 + 1) + .6 * np.sin(x * 5.3 - y * 4.1))  # the same sum as src/world/adventure.ts


def litter(im, raw, A, PX, art):
    """Pebbles, cracks and puddles on a cave's floor; shells and ripples on sand. Thicker by the walls, so the middle stays easy to read."""
    r = np.random.default_rng(len(raw) * 97 + len(raw[0])); lay = Image.new("RGBA", (im.width, im.height), (0, 0, 0, 0)); q = ImageDraw.Draw(lay); th, tw = len(raw), len(raw[0])
    wall = lambda x, y: any(raw[min(max(y + b, 0), th - 1)][min(max(x + a, 0), tw - 1)] in ROCK for a in (-1, 0, 1) for b in (-1, 0, 1)); at = lambda x, y: ((x + A) * PX, (y + A) * PX); face = np.array(art["face"], np.float32)
    def pebble(x, y, z):
        px, py = at(x, y); z *= PX; c = tuple(int(v) for v in np.clip(face * r.uniform(.75, 1.15), 0, 255)); q.ellipse((px - z, py - z * .45, px + z * 1.15, py + z * .85), fill=(0, 0, 0, 80)); q.ellipse((px - z, py - z * .7, px + z, py + z * .62), fill=(*c, 255), outline=tuple(int(v * .5) for v in c)); q.ellipse((px - z * .55, py - z * .52, px + z * .15, py - z * .08), fill=tuple(min(255, int(v * 1.3)) for v in c))
    for y in range(th):
        for x in range(tw):
            k = raw[y][x]
            if k not in ("cavefloor", "wetfloor", "sand"): continue
            edge = wall(x, y)
            if r.random() < (.55 if edge else .10):
                X, Y = x + r.uniform(.15, .85), y + r.uniform(.2, .8)
                for _ in range(int(r.integers(1, 6 if edge else 3))): pebble(X + r.normal(0, .22), Y + r.normal(0, .14), r.uniform(.03, .10 if edge else .06))
            if k == "sand" and art.get("shells", True) and r.random() < .10:  # a shell
                px, py = at(x + r.uniform(.2, .8), y + r.uniform(.2, .8)); z = PX * r.uniform(.06, .09); c = ((250, 226, 206), (244, 196, 186), (236, 214, 170))[int(r.integers(3))]; q.pieslice((px - z, py - z, px + z, py + z), 200, 340, fill=c, outline=(150, 110, 90)); [q.line((px, py, px + math.cos(g) * z, py + math.sin(g) * z), fill=(170, 124, 104)) for g in (3.9, 4.3, 4.71, 5.1, 5.5)]
            if k != "sand" and r.random() < .05:  # a crack
                px, py = at(x + r.uniform(.2, .8), y + r.uniform(.2, .8)); g = r.uniform(0, 6.3); pts = [(px, py)]
                for _ in range(5): g += r.uniform(-.7, .7); px += math.cos(g) * PX * .2; py += math.sin(g) * PX * .14; pts.append((px, py))
                q.line(pts, fill=(20, 16, 18, 120), width=max(2, PX // 32)); q.line([(u, v + PX / 32) for u, v in pts], fill=(255, 255, 255, 34), width=max(1, PX // 48))
            if k == "cavefloor" and not edge and r.random() < .028:  # a puddle, with a glint on it
                px, py = at(x + .5, y + .5); z = PX * r.uniform(.28, .5); q.ellipse((px - z, py - z * .5, px + z, py + z * .5), fill=(24, 40, 56, 120), outline=(255, 255, 255, 40)); q.arc((px - z * .7, py - z * .36, px + z * .5, py + z * .3), 190, 290, fill=(220, 240, 255, 150), width=max(2, PX // 32))
    im = im.convert("RGBA"); im.alpha_composite(lay.filter(ImageFilter.GaussianBlur(.5))); return im.convert("RGB")


def _facets(u, v, dark, pale):
    """Cut mirror: little triangles, each turned its own way, so each has its own share of the light."""
    i, j = np.floor(u), np.floor(v); a, b = u - i, v - j; t = (a > b) * 2 + (a + b > 1); h = np.abs(np.sin(i * 12.9898 + j * 78.233 + t * 37.7) * 43758.5453) % 1; line = np.minimum(np.abs(a - b), np.abs(a + b - 1)) < .05
    return np.array(dark, np.float32) * (1 - h[..., None]) + np.array(pale, np.float32) * h[..., None] - 40 * line[..., None]
def _paving(kind, u, v, two, pale):
    """Other floors than stars: "brick" laid herringbone, "kite" (a net of triangles), "glass" (cut mirror). Gives colours, and how near a joint is, twice."""
    A_, B_, P_ = (np.array(q, np.float32) for q in (two[0], two[-1], pale))
    if kind == "glass": return _facets(u * 1.6, v * 1.6, two[0], pale), np.minimum(np.abs(u - np.round(u)), np.abs(v - np.round(v))), np.ones_like(u)
    if kind == "brick":
        u, v = (u + v) * 1.5, (v - u) * 1.5; i, j = np.floor(u), np.floor(v); a, b = u - i, v - j; k = (i - j) % 4; far = 9.
        e = np.min([np.where(k == 1, far, a), np.where(k == 0, far, 1 - a), np.where(k == 2, far, b), np.where(k == 3, far, 1 - b)], 0); flat = k < 2; n = np.where(flat, i - (k == 1), i) * 7.3 + np.where(flat, j, j - (k == 2)) * 3.1
        c = np.where(flat[..., None], A_, B_) * (1 + .09 * np.sin(n * 5.7))[..., None]; c = np.where((np.abs(np.sin(n * 2.1)) > .93)[..., None], P_, c); return c, e * .5, np.ones_like(u)
    q = [u * math.cos(t) + v * math.sin(t) for t in (0, math.pi / 3, 2 * math.pi / 3)]; e = np.min([np.abs(w - np.round(w)) for w in q], 0); par = sum(np.floor(w) for w in q) % 2; six = np.floor(q[0]) * 2 + np.floor(q[1]) * 3
    return np.where((par > 0)[..., None], P_, np.where((six % 3 == 0)[..., None], A_, B_)), e, np.ones_like(u)


def cave(im, raw, art, A, PX, rock, turf=None):
    """im: the quilted ground so far. art: face, top (colours of the walls), tall (how high they stand, in tiles), open (True
    outdoors: the rock's top stays in daylight), bed (colour of the floor the water covers), wet, ledges, decals."""
    th, tw = len(raw), len(raw[0]); a = np.asarray(litter(im, raw, A, PX, art)).astype(np.float32).copy(); H, W = a.shape[:2]; r = np.random.default_rng(8); turf = a.copy() if turf is None else turf
    if art.get("turfgrade"): c, t, mul = art["turfgrade"]; turf = (turf * (1 - t) + np.array(c, np.float32) * turf.mean(-1, keepdims=True) / turf.mean() * t) * mul  # this place's own colour of clifftop
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32); X, Y = (xx + .5) / PX - A, (yy + .5) / PX - A; wob = wobble(X, Y) * (0 if art.get("plumb") else 1)  # plumb: built by people, so every edge is straight
    def field(fn):  # how far inside a set of tiles each pixel is, with the same rounded, wandering edge as the game's own water
        g = np.array([[1. if fn(min(max(x, 0), tw - 1), min(max(y, 0), th - 1)) else 0. for x in range(-A - 1, tw + A + 1)] for y in range(-A - 1, th + A + 1)], np.float32)
        return ndi.map_coordinates(g, [Y - .5 + A + 1, X - .5 + A + 1], order=1, mode="nearest") + wob - .5
    def cover(boxes): s = {(x, y) for x0, y0, x1, y1 in boxes for y in range(y0, y1 + 1) for x in range(x0, x1 + 1)}; return field(lambda x, y: (x, y) in s or raw[y][x] in ROCK)
    wall = field(lambda x, y: raw[y][x] in ROCK) > 0; tex = np.tile(rock, (H // rock.shape[0] + 1, W // rock.shape[1] + 1, 1))[:H, :W].mean(-1, keepdims=True); tex = tex / tex.mean()
    if art.get("cap"): lum = rock.mean(-1); lum = lum / ndi.gaussian_filter(lum, PX * .2, mode="wrap"); tex = np.tile(lum, (H // rock.shape[0] + 1, W // rock.shape[1] + 1))[:H, :W, None]  # only the cracks: the patches' own light and dark makes a tartan on a coloured cliff
    small = lambda s, k=1.: np.asarray(Image.fromarray(ndi.gaussian_filter(r.standard_normal((H // 8, W // 8)), s).astype(np.float32)).resize((W, H), Image.BICUBIC))
    streaks = lambda p: np.stack([np.interp((X * p[1] + Y * p[2] + .5 * big) % len(p[0]), np.arange(len(p[0]) + 1), [c[i] for c in p[0]] + [p[0][0][i]]) for i in range(3)], -1).astype(np.float32)
    grain = small((1.2, 1.2)); grain = grain / grain.std(); big = small((7, 7)); big = big / big.std()
    if art.get("bands"):  # striped hills: [colours, how they slant across, and down, how strong] over floor and hilltops alike
        p = art["bands"]; q = streaks(p); a, turf = (g * (1 - p[3]) + q * (g.mean(-1, keepdims=True) / max(1, g.mean())) ** .8 * p[3] for g in (a, turf))
    if art.get("tiles"):  # star-and-cross tiles: eight-pointed stars with crosses between, as on old Persian walls and floors. [star, cross, line, tiles across a star, how strong]
        sc, cc, lc, z, k, *kind = art["tiles"]; kind = kind[0] if kind else ""; u, v = (X / z) % 1 - .5, (Y / z) % 1 - .5; p, q = np.abs(u), np.abs(v); sq, di = np.maximum(p, q) - .345, (p + q) / math.sqrt(2) - .345; e = np.minimum(sq, di); inn = np.minimum(np.maximum(p, q), (p + q) / math.sqrt(2)) - .15
        if kind: c, e, inn = _paving(kind, X / z, Y / z, sc, cc)
        odd = ((np.floor(X / z) + np.floor(Y / z)) % 2)[..., None]; c = c if kind else np.where((e < 0)[..., None], np.array(sc[0], np.float32) * (1 - odd) + np.array(sc[-1], np.float32) * odd, np.array(cc, np.float32)); c = c if kind else np.where((inn < 0)[..., None], np.array(cc, np.float32), c)
        c = np.where(((np.abs(e) < .022) | (np.abs(inn) < .016))[..., None], np.array(lc, np.float32), c) * (1 + .05 * grain[..., None] + .05 * big[..., None]); lit = np.clip((-e) * 5, -.2, .5)[..., None]
        lawn = lambda x, y: any(raw[y][q] in ("grass", "flowers") for q in (max(0, x - 1), min(tw - 1, x + 1)))  # a tree on a lawn stands on grass, not on a paving stone
        on = np.clip(field(lambda x, y: raw[y][x] == "cobble" or raw[y][x] in ("stall", "crate", "campfire") and not lawn(x, y)) * 9 + .5, 0, 1)[..., None] * k; a = a * (1 - on) + c * (1 + .12 * lit) * (.80 + .20 * a.mean(-1, keepdims=True) / max(1, a.mean())) * on
    for x0, y0, w, h, cols in art.get("splash", []):  # sunshine through a coloured window, thrown long across the floor
        u, v = (X - x0 - (Y - y0) * .35) / w, (Y - y0) / h; inside = (u > 0) & (u < 1) & (v > 0) & (v < 1); i, j = np.floor(u * w * 1.6 + v * h * .8), np.floor(v * h * .8 - u * w * 1.6); pick_ = ((i * 3 + j * 5) % len(cols)).astype(int) % len(cols); c = np.array(cols, np.float32)[pick_]
        lead = (np.abs((u * w * 1.6 + v * h * .8) % 1 - .5) > .44) | (np.abs((v * h * .8 - u * w * 1.6) % 1 - .5) > .44); m = (inside * np.clip(np.minimum(np.minimum(u, 1 - u) * w, np.minimum(v, 1 - v) * h) * 3, 0, 1) * np.where(lead, .12, .62) * (1 - .35 * np.clip(v, 0, 1)))[..., None]; a = a * (1 - m) + np.minimum(255, c * (.55 + .6 * a.mean(-1, keepdims=True) / 200)) * m
    # ---- the floor
    near = lambda m: np.asarray(Image.fromarray((ndi.distance_transform_edt(m[::4, ::4]) * 4 / PX).astype(np.float32)).resize((W, H), Image.BILINEAR))
    if art.get("wet"):
        w = cover(art["wet"]); m = np.clip(w * 5, 0, 1)[..., None]; deep = np.clip(near(w > 0) / 2.5, 0, 1)[..., None]
        ev = art.get("bedrough", 1)  # less than 1: a smoother, evener floor
        bed = np.array(art.get("bed", (96, 104, 92)), np.float32) * (1 - .30 * deep * ev) * (1 + ev * (.05 * grain[..., None] + .05 * big[..., None])); q = np.sin(X * .8 + Y * 5.4 + 1.3 * np.sin(X * .9 + big)) ; bed = bed * (1 + .07 * ev * q[..., None])
        a = a * (1 - m * .82) + bed * m * .82; a *= 1 - .28 * np.exp(-(w / .05) ** 2)[..., None] * (w > -.2)[..., None]
        lay = Image.new("RGBA", (W, H), (0, 0, 0, 0)); g = ImageDraw.Draw(lay)  # what the tide leaves behind: a few puddles, and ripples in the mud
        for x0, y0, x1, y1 in art["wet"]:
            for ty in range(y0, y1 + 1):
                for tx in range(x0, x1 + 1):
                    if r.random() > .075: continue
                    px, py, z = (tx + A + .5) * PX, (ty + A + .5) * PX, PX * r.uniform(.22, .46); g.ellipse((px - z, py - z * .5, px + z, py + z * .5), fill=(96, 170, 186, 170), outline=(60, 70, 70, 120), width=2); g.arc((px - z * .7, py - z * .34, px + z * .4, py + z * .26), 190, 285, fill=(240, 252, 255, 220), width=max(2, PX // 30))
        q = np.asarray(lay).astype(np.float32); a = a * (1 - q[..., 3:] / 255) + q[..., :3] * q[..., 3:] / 255
    for where, colour in art.get("slick", []):  # ice, wet leaves: smooth, with long shines across it
        w = cover(where); w = np.where(field(lambda x, y: raw[y][x] in ROCK) > 0, 0, w); m = (np.clip(w * 8, 0, 1) * .72)[..., None]; q = np.sin((X * .9 + Y * 1.5) + .5 * np.sin(X * .7 - Y * .4)); shine = (np.clip(1 - np.abs(q) * 7, 0, 1) * .55 + np.clip(1 - np.abs(np.sin((X * .9 + Y * 1.5) * .5 + 1.1)) * 13, 0, 1) * .4)[..., None]
        base = np.array(colour, np.float32) * (.94 + .03 * big[..., None]); a = a * (1 - m) + (base + (255 - base) * shine) * m; a = np.where((np.abs(w - .02) < .03)[..., None], a * .55 + 255 * .45, a)
    if art.get("ledges"):  # a shelf of rock standing up out of the water: its top is dry, its face is steep and slippery
        s = {(x, y) for x0, y0, x1, y1 in art["ledges"] for y in range(y0, y1 + 1) for x in range(x0, x1 + 1)}; g = field(lambda x, y: (x, y) in s); up = g > 0; run = np.full(W, 1e6, np.float32); dep = np.zeros((H, W), np.float32)
        for y in range(H): run = np.where(up[y], 0, run + 1); dep[y] = run
        t = dep / (PX * .62); f = (dep > 0) & (t < 1) & ~wall; col = np.array(art["face"], np.float32); a = np.where(f[..., None], col * tex * (1.0 - .5 * t)[..., None] * (1 + .10 * np.sin(Y * 22 + big))[..., None], a)
        a = np.where(up[..., None], a * (1.1 + .16 * np.exp(-(g / .05) ** 2))[..., None], a)
    out = near(~wall); a *= (1 - .42 * np.exp(-out * 3.2))[..., None]
    sea_ = {(x, y) for x0, y0, x1, y1 in art.get("sea", []) for y in range(y0, y1 + 1) for x in range(x0, x1 + 1)}
    if art.get("rim"):  # hot spring colours: mats of tiny living things in rings round the pool, each kind at the heat it likes
        w = field(lambda x, y: raw[y][x] == "water" and (x, y) not in sea_); near_ = near(~(w > 0)); c = np.array(art["rim"], np.float32); n = len(c); u = np.clip(near_ * 2.4 + .16 * big, 0, n - .01); i = u.astype(int); f = np.clip((u - i - .75) * 4, 0, 1)[..., None]
        col = (c[i] * (1 - f) + c[np.minimum(i + 1, n - 1)] * f) * (1 + .05 * grain[..., None]); m = np.clip((n - .3 - u) * 2.2, 0, 1)[..., None] * .86; m_rim, col_rim = m, col * .95; a, turf = (g * (1 - m) + col * (.72 + .28 * g.mean(-1, keepdims=True) / g.mean()) * m for g in (a, turf))
    if sea_:  # the open sea, with its beach of black sand
        b_ = np.clip(1.5 - near(~(field(lambda x, y: (x, y) in sea_) > 0)) + .15 * big, 0, 1)[..., None]; a, turf = (g * (1 - b_ * .9) + np.array((66, 64, 70), np.float32) * (1 + .12 * grain[..., None]) * b_ * .9 for g in (a, turf)); beach_ = b_
    if any("water" in row for row in raw):  # water that never goes away, drawn just as the game draws the tide
        w = field(lambda x, y: raw[y][x] in ROCK or raw[y][x] == "water"); d = np.clip(near(w > 0) / 2.2, 0, 1); q = np.sin(X * 2.3 + 1.7 * np.sin(Y * 1.9)) + np.sin(Y * 2.9 + 1.5 * np.sin(X * 1.7)); line = np.clip(1 - np.abs(q) * 5.5, 0, 1); foam = np.clip(1 - w / .07, 0, 1) * (w > 0)
        c = np.array((92, 196, 204), np.float32) + (np.array((16, 92, 128), np.float32) - np.array((92, 196, 204), np.float32)) * d[..., None]; c = c + (np.array((210, 248, 255)) - c) * (line * .34)[..., None]; c = c + (np.array((232, 252, 255)) - c) * (foam * .85)[..., None]
        al = (np.clip(w * 16, 0, 1) * np.maximum(foam * .9, .72 + .22 * d))[..., None]; a = a * (1 - al) + c * al
    if art.get("lava"):  # lava that never goes out: the same colours as the game's own, so a fight beside it has it too
        s_ = {(x, y) for x0, y0, x1, y1 in art["lava"] for y in range(y0, y1 + 1) for x in range(x0, x1 + 1)}; w = field(lambda x, y: (x, y) in s_ or raw[y][x] in ROCK); d = np.clip(near(w > 0) / 2.2, 0, 1)[..., None]; q = np.sin(X * 2.3 + 1.7 * np.sin(Y * 1.9)) + np.sin(Y * 2.9 + 1.5 * np.sin(X * 1.7)); line = np.clip(1 - np.abs(q) * 5.5, 0, 1)[..., None]
        c = np.array((255, 176, 60), np.float32) * (1 - d) + np.array((214, 60, 16), np.float32) * d; c = c + (np.array((255, 232, 120)) - c) * line * .34; al = np.clip(w * 16, 0, 1)[..., None] * ~wall[..., None]; a = a * (1 - al) + c * al
    # ---- the walls
    run = np.full(W, 1e6, np.float32); below = np.zeros((H, W), np.float32)
    for y in range(H - 1, -1, -1): run = np.where(wall[y], run + 1, 0); below[y] = run
    run = np.full(W, 1e6, np.float32); above = np.zeros((H, W), np.float32)
    for y in range(H): run = np.where(wall[y], run + 1, 0); above[y] = run
    if art.get("lift") and not art.get("plumb"):  # cliffs that round off at their ends instead of stopping in a straight slice
        low = below.copy()
        for q in range(4, int(PX * .95), 4):
            for s_ in (-q, q): mv = np.roll(below, s_, 1); mv[:, : max(0, s_)] = 1e6; mv[:, W + min(0, s_):] = 1e6; low = np.minimum(low, mv + (q / PX) ** 2 * 1.5 * PX)
        below = np.where(wall, low, below)
    tall = art.get("tall", 1.7) * PX * (1 + (0 if art.get("plumb") else .07) * big); face = wall & (below < tall); t = np.clip(below / tall, 0, 1)
    if art.get("cap") and not art.get("plumb"): face &= blur(face.astype(np.float32), PX * .34) > .46  # no dead straight cuts where a wall ends
    streak = np.asarray(Image.fromarray(ndi.gaussian_filter(r.standard_normal((H // 8, W // 3)), (PX / 18, 1.4)).astype(np.float32)).resize((W, H), Image.BILINEAR)); streak = streak / streak.std()
    fcol = np.array(art["face"], np.float32)
    for (x0, y0, x1, y1), c in art.get("faces", []): m = np.clip(np.minimum(np.minimum(X - x0, x1 - X), np.minimum(Y - y0, y1 - Y)) / .5 + .12 * big, 0, 1)[..., None]; fcol = fcol * (1 - m) + np.array(c, np.float32) * m  # a stretch of the wall made of something else
    fc = fcol * tex ** .8 * (.50 + .62 * t + (.0 if art.get("cap") else .055) * streak + (.018 if art.get("cap") else .07) * np.sin(below / PX * 13 + big * 1.6) + (.06 * big if art.get("cap") else 0))[..., None]
    if art.get("crag") and not art.get("cap"):  # weathered rock: lumps and hollows of every size, no stripes
        sm = lambda s_, seed: np.array(Image.fromarray(ndi.gaussian_filter(np.random.default_rng(seed).standard_normal((H // 8, W // 8)), s_).astype(np.float32)).resize((W, H), Image.BICUBIC)); n = [q / q.std() for q in (sm((1.1, .8), 21), sm((2.6, 1.8), 22), sm((5, 6), 23))]
        fc = fcol * tex ** .7 * (.52 + .60 * t + .05 * n[0] + .07 * n[1] + .06 * n[2])[..., None]
    if art.get("arches"):  # a wall of the house: pointed niches in a row, and a band of tiles along the top. [niche, band, band's stars, how wide a niche is]
        nc, bc, st, z, *glint = art["arches"]; u = np.abs((X / z) % 1 - .5) * 2; top_ = .70 - .30 * np.clip(u / .62, 0, 1) ** 2.2; niche = (u < .62) & (t < top_) & (t > .04); edge_ = (np.abs(u - .62) < .05) & (t < .40) | (np.abs(t - top_) < .035) & (u < .64)
        fc = np.where(niche[..., None], np.array(nc, np.float32) * (.62 + .5 * t + .10 * u)[..., None], fc)
        if glint: fc = np.where(niche[..., None], _facets(X * 3.2, below / PX * 3.2, nc, (250, 252, 255)), fc)  # each niche full of cut mirror
        fc = np.where(edge_[..., None], np.array(art["face"], np.float32) * 1.3, fc); band = (t > .76) & (t < .95); s_ = np.maximum(np.abs((X * 2.4) % 1 - .5), np.abs((t - .855) / .19)) ; di_ = np.abs((X * 2.4) % 1 - .5) + np.abs((t - .855) / .19)
        fc = np.where(band[..., None], np.where((di_ < .42)[..., None], np.array(st, np.float32), np.array(bc, np.float32)) * (.92 + .08 * tex), fc); fc = np.where((band & ((np.abs(t - .77) < .012) | (np.abs(t - .94) < .012)))[..., None], np.array((250, 240, 214), np.float32), fc)
    if art.get("columns"):  # stone columns, side by side, each lit on its left
        u = X * 2.3 + .35 * np.sin(np.floor(X * 2.3) * 2.7); e = u - np.floor(u); fc = fc * (np.where(e < .12, .52, np.where(e < .5, 1.22, .92)) * (1 + .10 * np.sin(np.floor(u) * 5.1)))[..., None]
    if art.get("bands"): fc = fc * .45 + streaks([art["bands"][0], .15, 1.7]) * tex ** .8 * (.45 + .5 * t)[..., None] * .55
    if art.get("vein"): v = np.clip(1 - np.abs(np.sin(X * 1.1 + below / PX * 2.6 + big * 1.4)) * 9, 0, 1)[..., None]; fc = fc * (1 - v * .7) + np.array(art["vein"], np.float32) * v * .7  # a seam of something that shines
    dist = near(wall); tp = np.array(art["top"], np.float32) * tex * (1 + .06 * grain[..., None])
    if art.get("cap"):  # outdoors, high ground under snow: soft drifts in the colour of the light, with blue in the hollows
        drift = small((11, 16)); drift = drift / drift.std(); fine = small((2.4, 5)); fine = fine / fine.std(); hollow = np.clip(-drift * .5 - .1, 0, 1)[..., None] * .30; cap = np.array(art["top"], np.float32) * (1 + .035 * drift + .012 * fine)[..., None]; cap = cap * (1 - hollow) + cap * np.array(art["cap"], np.float32) / 255 * hollow
        near_edge = np.exp(-np.maximum(0, dist) * 1.6)[..., None]; cap = cap * (1 + .05 * near_edge); k = np.clip(dist / .55, 0, 1)[..., None]; bank = np.array(art["cap"], np.float32) * .86; cap = bank + (cap - bank) * k ** .8; cap = np.where((np.abs(dist - .5) < .07)[..., None], np.minimum(255, cap * 1.12 + 10), cap)  # a snow bank all round: blue in its own shade, white along the top
    tp = cap if art.get("cap") else turf * .97 * (1 + .05 * big[..., None]) if art.get("open") else tp * (.40 + .60 * np.exp(-np.maximum(0, dist - .35) * .9))[..., None]
    if art.get("lift"):  # the high ground Lee can't reach: rougher, and washed towards its own colour, with a dark drop where it falls away below him
        tp = tp * (1 - .46) + np.array(art["top"], np.float32) * tex ** 1.2 * (1 + .09 * grain[..., None]) * .46; drop = np.clip(1 - above / (PX * .34), 0, 1); tp = tp * (1 - .58 * drop[..., None])
    if sea_: tp = tp * (1 - beach_ * .9) + np.array((66, 64, 70), np.float32) * (1 + .12 * grain[..., None]) * beach_ * .9
    a = np.where(wall[..., None], np.where(face[..., None], fc, tp), a)
    if art.get("rim"):  # the rings again, over the cliffs' feet and tops, so nothing chops them off
        k_ = np.where(face, .12, 1.)[..., None] * wall[..., None] * m_rim; a = a * (1 - k_) + col_rim * k_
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
def gate(im, d, k, col="5c626c"):  # "...-plain": no lock
    plain = col.endswith("-plain"); c = rgbof(col[:6]); q = ImageDraw.Draw(im)
    for x in (.12, .5, .88, 1.26, 1.64): shade(im, ((x - .05) * k, .05 * k, (x + .27) * k, 1.96 * k), c, lambda m: (m.rectangle((x * k, .26 * k, (x + .18) * k, 1.92 * k), fill=255), m.polygon(_p(k, (x - .02, .28), (x + .09, .06), (x + .2, .28)), fill=255)), .5, 1.35)
    for y in (.55, 1.45): shade(im, (0, (y - .05) * k, 2 * k, (y + .25) * k), c, lambda m: m.rectangle((.03 * k, y * k, 1.97 * k, (y + .17) * k), fill=255), .6, 1.3)
    if plain: return
    shade(im, (.72 * k, .86 * k, 1.28 * k, 1.4 * k), BRASS, lambda m: m.rounded_rectangle((.78 * k, .92 * k, 1.22 * k, 1.34 * k), 18, fill=255)); q = ImageDraw.Draw(im); q.ellipse((.94 * k, 1.0 * k, 1.06 * k, 1.12 * k), fill=INK); q.rectangle((.975 * k, 1.08 * k, 1.025 * k, 1.24 * k), fill=INK)


@thing(1.2, 3.6)
def gateside(im, d, k, _="1"):  # a gate across a passage that runs left to right: iron bars from a stone post at one side to a stone post at the other
    for y in (.75, 1.2, 1.65, 2.1, 2.55): shade(im, (.1 * k, y * k, 1.1 * k, (y + .5) * k), IRON, lambda m: m.polygon(_p(k, (.2, y), (1.0, y + .16), (1.0, y + .34), (.2, y + .18)), fill=255), .6, 1.35)
    for x in (.28, .74): shade(im, (x * k - 6, .5 * k, (x + .2) * k, 3.2 * k), IRON, lambda m: m.rectangle((x * k, .55 * k, (x + .15) * k, 3.15 * k), fill=255), .55, 1.3)
    for y in (.0, 2.75): shade(im, (0, y * k, 1.2 * k, (y + .85) * k), STONE, lambda m: m.rounded_rectangle((.06 * k, (y + .05) * k, 1.14 * k, (y + .8) * k), 26, fill=255), .6, 1.2); ImageDraw.Draw(im).line(_p(k, (.14, y + .3), (1.06, y + .3)), fill=(96, 90, 82), width=int(.03 * k))


@thing(3.4, 2.9)
def stonedoor(im, d, k, arg="shut"):  # an old stone doorway, shut tight, with a little moon carved over it. "open": the slab rolled back
    shade(im, (.1 * k, .1 * k, 3.3 * k, 2.9 * k), (150, 138, 122), lambda m: (m.pieslice((.2 * k, .15 * k, 3.2 * k, 3.6 * k), 180, 360, fill=255), m.rectangle((.2 * k, 1.8 * k, 3.2 * k, 2.86 * k), fill=255)), .65, 1.2); shade(im, (.6 * k, .6 * k, 2.8 * k, 2.88 * k), (186, 174, 154), lambda m: (m.pieslice((.68 * k, .7 * k, 2.72 * k, 3.1 * k), 180, 360, fill=255), m.rectangle((.68 * k, 1.85 * k, 2.72 * k, 2.86 * k), fill=255)), .75, 1.12); q = ImageDraw.Draw(im)
    q.line(_p(k, (1.7, 1.25), (1.7, 2.86)), fill=(96, 86, 74), width=int(.04 * k)); q.ellipse((1.5 * k, .3 * k, 1.9 * k, .7 * k), fill=(246, 226, 160), outline=INK, width=5); q.ellipse((1.62 * k, .27 * k, 1.96 * k, .63 * k), fill=(150, 138, 122))
    if arg == "open": q.pieslice((.68 * k, .7 * k, 2.72 * k, 3.1 * k), 180, 360, fill=(26, 40, 44)); q.rectangle((.68 * k, 1.85 * k, 2.72 * k, 2.88 * k), fill=(26, 40, 44)); q.polygon(_p(k, (.68, 1.7), (1.0, 1.5), (1.0, 2.88), (.68, 2.88)), fill=(186, 174, 154), outline=INK); q.polygon(_p(k, (2.72, 1.7), (2.4, 1.5), (2.4, 2.88), (2.72, 2.88)), fill=(150, 140, 124), outline=INK); return
    for a, b in (((.9, 2.0), (1.4, 2.0)), ((2.0, 2.3), (2.5, 2.3))): q.line(_p(k, a, b), fill=(140, 128, 110), width=int(.03 * k))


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
        x, y, n = r.uniform(.1, 3.9), r.uniform(.2, .6), r.uniform(.5, 1.7); q.line(_p(k, (x, y), (x, y + n)), fill=(*c, 70), width=4)
        for j in range(int(n / .12)): z = .013 + .008 * (j % 3); q.ellipse(((x - z) * k, (y + j * .12) * k, (x + z) * k, (y + j * .12 + 2 * z) * k), fill=(*c, 150))
    for i in range(46): x, y = r.uniform(.1, 3.9), r.uniform(.16, .62); _z = r.uniform(.022, .05); q.ellipse(((x - 2.2 * _z) * k, (y - 2.2 * _z) * k, (x + 2.2 * _z) * k, (y + 2.2 * _z) * k), fill=(*c, 60)); q.ellipse(((x - _z) * k, (y - _z) * k, (x + _z) * k, (y + _z) * k), fill=(226, 255, 250, 255))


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
def lightshaft(im, d, k, _="1"):  # daylight down a crack in the roof, melting into a soft pool where it lands
    w, h = im.size; yy, xx = np.mgrid[0:h, 0:w].astype(np.float32); u, v = (xx / k - 1.45) , yy / k / 4.9; half = .28 + .95 * v; e = np.clip(1 - np.abs(u - .1 * v) / half, 0, 1); e = e * e * (3 - 2 * e)
    al = 105 * e * np.clip(v * 7, 0, 1) * np.clip((1 - v) / .42, 0, 1); a = np.zeros((h, w, 4), np.float32); a[..., :3] = (255, 246, 206); a[..., 3] = al; im.alpha_composite(Image.fromarray(a.astype(np.uint8)))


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


# ---------------------------------------------------------------- creatures and people: paintings already in the repo, made into somebody new
PUB = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "public-godlee")
def _figure(im, k, src, x, y, w, sat=1., light=1., hue=0, crop=None, tint=None, flip=False, only=None):
    """Pastes a painted figure (a file under public-godlee) w tiles wide at x, y. sat, light, hue, tint: its new colours;
    only: a test on (r, g, b) arrays for which parts change."""
    q = Image.open(os.path.join(PUB, src)).convert("RGBA")
    if crop: q = q.crop(crop)
    if flip: q = q.transpose(Image.FLIP_LEFT_RIGHT)
    q = q.resize((int(w * k), int(q.height * w * k / q.width)), Image.LANCZOS); a = np.asarray(q).astype(np.float32).copy(); rgb = a[..., :3]
    new = cityart._hue(rgb, hue) if hue else rgb.copy(); lum = new.mean(-1, keepdims=True); new = lum + (new - lum) * sat
    if tint: new = new * (1 - tint[3]) + np.array(tint[:3], np.float32) * (lum / 150) * tint[3]
    m = only(rgb[..., 0], rgb[..., 1], rgb[..., 2])[..., None].astype(np.float32) if only else 1.
    if only: m = ndi.gaussian_filter(m, (2, 2, 0))
    a[..., :3] = np.clip(rgb * (1 - m) + new * light * m, 0, 255); im.alpha_composite(Image.fromarray(a.astype(np.uint8)), (int(x * k), int(y * k))); return q.height / k


MINE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "props", "gurgle", "")  # painted on the Mac
def _recolour(im, fn):
    """fn(rgb, r, g, b, lum) gives the new colours for the whole picture."""
    a = np.asarray(im).astype(np.float32).copy(); rgb = a[..., :3]; a[..., :3] = np.clip(fn(rgb, rgb[..., 0], rgb[..., 1], rgb[..., 2], rgb.mean(-1)), 0, 255); im.paste(Image.fromarray(a.astype(np.uint8)))


@thing(4, 4.7)
def lampcrab(im, d, k, arg="lit"):  # a hermit crab that lives in an old ship's lantern. "out": gone dark; "key": wearing a key as a hat; "soap": pink and slippery; "big": an old bruiser
    _figure(im, k, MINE + "lampcrab.webp", .15, .02, 3.7); soft = lambda m: ndi.gaussian_filter(m.astype(np.float32), 2)[..., None]
    yy, xx = np.mgrid[0:im.size[1], 0:im.size[0]].astype(np.float32); u, v = (xx / k - .15) / 3.7, (yy / k - .02) / 4.64; face = ((u - .47) / .33) ** 2 + ((v - .605) / .15) ** 2 < 1  # his own glow stays his own
    glass = lambda r, g, b, l: soft(~face & (r > 170) & (g > 150) & (b < g * .82) & (g > r * .72)); shell = lambda r, g, b, l: soft((r > 120) & (r > g * 1.45) & (g > b * .7)); metal = lambda r, g, b, l: soft((r > g) & (r < g * 1.45) & (r < 190) & (l > 30))
    if arg == "out": _recolour(im, lambda c, r, g, b, l: c * (1 - glass(r, g, b, l)) + (l[..., None] * .42 + np.array((26, 32, 40))) * glass(r, g, b, l))
    if arg == "soap": _recolour(im, lambda c, r, g, b, l: (lambda q, h: (lambda w: w * (1 - q) + (l[..., None] * .35 + np.array((140, 166, 172))) * q)(c * (1 - h) + (cityart._hue(c, -38) * .9 + 22) * h))(glass(r, g, b, l), shell(r, g, b, l)))
    if arg == "big": _recolour(im, lambda c, r, g, b, l: (lambda m, h: c * (1 - np.maximum(m, h)) + (l[..., None] * np.array((.62, .72, .84))) * m + (c * np.array((.72, .55, .62))) * h * (1 - m))(metal(r, g, b, l), shell(r, g, b, l)))
    q = ImageDraw.Draw(im)
    if arg == "key":  # a big iron key, tipped over the top like a hat
        key = Image.new("RGBA", im.size, (0, 0, 0, 0)); x, y = .55, .5; g = lambda m: (m.ellipse((x * k, (y - .42) * k, (x + .84) * k, (y + .42) * k), fill=255), m.rectangle(((x + .75) * k, (y - .12) * k, (x + 2.5) * k, (y + .12) * k), fill=255), m.rectangle(((x + 1.95) * k, y * k, (x + 2.12) * k, (y + .46) * k), fill=255), m.rectangle(((x + 2.3) * k, y * k, (x + 2.5) * k, (y + .54) * k), fill=255))
        shade(key, (.4 * k, 0, 3.3 * k, 1.2 * k), (168, 178, 190), g, .65, 1.25, 6); ImageDraw.Draw(key).ellipse(((x + .22) * k, (y - .2) * k, (x + .62) * k, (y + .2) * k), fill=(0, 0, 0, 0)); im.alpha_composite(key.rotate(-9, center=(1.9 * k, .6 * k), resample=Image.BICUBIC))
    if arg == "soap":
        for bx, by, z in ((.35, .6, .24), (.75, .2, .15), (3.35, .45, .27), (3.75, 1.3, .17), (3.7, 2.9, .14), (.2, 1.7, .15), (1.5, 1.95, .14), (2.35, 2.75, .12)): q.ellipse(((bx - z) * k, (by - z) * k, (bx + z) * k, (by + z) * k), fill=(240, 250, 255, 235), outline=(140, 184, 210), width=7); q.arc(((bx - z * .6) * k, (by - z * .6) * k, (bx + z * .3) * k, (by + z * .3) * k), 180, 270, fill=(255, 255, 255), width=8)
    if arg == "big":  # barnacles
        for bx, by, z in ((1.05, .85, .13), (2.7, 1.35, .15), (2.45, .5, .11), (3.2, 2.2, .12), (1.6, 3.65, .13), (2.4, 3.75, .1)): shade(im, ((bx - z) * k, (by - z) * k, (bx + z) * k, (by + z) * k), (214, 206, 188), lambda m: m.ellipse(((bx - z) * k, (by - z * .8) * k, (bx + z) * k, (by + z * .8) * k), fill=255), .7, 1.15, 4); ImageDraw.Draw(im).ellipse(((bx - z * .4) * k, (by - z * .35) * k, (bx + z * .4) * k, (by + z * .3) * k), fill=(70, 60, 56))


def _clonk(im, k, home):
    _figure(im, k, "battle/glcrab.webp", .1, .35, 5.0, sat=.95, light=1.02, hue=-6)
    shell = Image.new("RGBA", im.size, (0, 0, 0, 0)); home(shell, k); im.alpha_composite(shell)
    _figure(im, k, "battle/glcrab.webp", .1 + 5.0 * 150 / 431, .35 + 5.0 * 196 / 431, 5.0 * 130 / 431, sat=.95, light=1.05, hue=-6, crop=(150, 196, 280, 262))  # his face looks out from under it


@thing(5.2, 5.3)
def clonk(im, d, k, _="1"):  # Old Clonk, jammed into a green old ship's bell
    def bell(q, k):
        c = (92, 142, 122); prof = [(.42, .0), (.66, .1), (.86, .36), (.96, .9), (1.08, 1.4), (1.36, 1.84), (1.42, 2.0)]; e = [((2.6 + math.cos(t) * 1.68) * k, (2.42 + math.sin(t) * .34) * k) for t in np.linspace(0, math.pi, 24)]
        shade(q, (.8 * k, .1 * k, 4.4 * k, 3.0 * k), c, lambda m: m.polygon([((2.6 + a * 1.18) * k, (.42 + b) * k) for a, b in prof] + e + [((2.6 - a * 1.18) * k, (.42 + b) * k) for a, b in prof[::-1]], fill=255), .5, 1.35, 6)
        shade(q, (2.2 * k, .02 * k, 3.0 * k, .6 * k), c, lambda m: m.ellipse((2.3 * k, .06 * k, 2.9 * k, .56 * k), fill=255), .6, 1.3); g = ImageDraw.Draw(q)
        for y, w, h in ((1.0, 1.1, .16), (1.18, 1.13, .17), (2.2, 1.56, .3)): g.arc(((2.6 - w) * k, (y - h) * k, (2.6 + w) * k, (y + h) * k), 6, 174, fill=(56, 96, 82), width=int(.05 * k))
        for x, y, z in ((1.85, 1.75, .17), (3.35, 1.5, .13), (2.6, 1.85, .1), (3.1, 2.3, .1)): g.ellipse(((x - z) * k, (y - z * .7) * k, (x + z) * k, (y + z * .7) * k), fill=(196, 146, 70, 190))  # where the bronze still shows through
        g.line(_p(k, (1.95, .85), (1.8, 1.8)), fill=(170, 214, 192, 170), width=int(.08 * k))
    _clonk(im, k, bell)


@thing(5.2, 5.3)
def clonk2(im, d, k, _="1"):  # Old Clonk in his new copper pot, with room to spare
    def pot(q, k):
        shade(q, (.8 * k, .0 * k, 4.4 * k, 2.6 * k), (218, 122, 62), lambda m: m.pieslice((.92 * k, .06 * k, 4.28 * k, 4.3 * k), 180, 360, fill=255), .5, 1.4, 6); shade(q, (.7 * k, 2.0 * k, 4.5 * k, 2.42 * k), (238, 152, 88), lambda m: m.rounded_rectangle((.78 * k, 2.06 * k, 4.42 * k, 2.36 * k), 36, fill=255), .75, 1.2)
        e = ImageDraw.Draw(q); e.arc((1.25 * k, .4 * k, 3.2 * k, 3.4 * k), 195, 255, fill=(255, 220, 170), width=int(.13 * k)); [e.ellipse(((x - .05) * k, 2.16 * k, (x + .05) * k, 2.26 * k), fill=(140, 74, 36)) for x in (1.1, 1.7, 2.3, 2.9, 3.5, 4.1)]
    _clonk(im, k, pot)


@thing(3.2, 2.6)
def sealpup(im, d, k, arg="right"): _figure(im, k, MINE + "pup.webp", .05, .03, 3.1, flip=arg == "left")  # three weeks old, and still in his white fluff


@thing(3.2, 2.6)
def sealmum(im, d, k, _="1"):  # a grown grey seal: dark on top, pale underneath, speckled like a pebble
    _figure(im, k, MINE + "pup.webp", .05, .03, 3.1); r = np.random.default_rng(5); h, w = im.size[1], im.size[0]; n = ndi.gaussian_filter(r.standard_normal((h, w)), 7); n /= n.std(); yy = np.linspace(0, 1, h)[:, None]
    def coat(c, r_, g, b, l): fur = np.clip((l - 120) / 60, 0, 1)[..., None]; dark = (.50 + .30 * np.clip(yy * 1.5 - .35, 0, 1))[..., None]; spots = np.where((n > 1.35) & (yy < .8), .66, 1.)[..., None]; return c * (1 - fur) + (l[..., None] * np.array((.93, .97, 1.03)) * dark * spots) * fur
    _recolour(im, coat)


@thing(1.3, 2.1)
def bat(im, d, k, _="1"):  # asleep upside down, wrapped up in its own wings
    fur, wing = (128, 92, 70), (92, 70, 74); q = ImageDraw.Draw(im); [q.line(_p(k, (x, .02), (x + .03, .4)), fill=INK, width=int(.07 * k)) for x in (.52, .74)]
    shade(im, (.3 * k, .3 * k, 1.0 * k, 1.75 * k), fur, lambda m: m.ellipse((.34 * k, .32 * k, .96 * k, 1.7 * k), fill=255), .6, 1.25)
    for s in (-1, 1): shade(im, (.1 * k, .3 * k, 1.2 * k, 1.5 * k), wing, lambda m: m.polygon(_p(k, (.65 + s * .05, .34), (.65 + s * .38, .55), (.65 + s * .46, .95), (.65 + s * .3, 1.4), (.65 + s * .02, 1.28), (.65 - s * .06, .8)), fill=255), .6, 1.3); ImageDraw.Draw(im).line(_p(k, (.65 + s * .1, .42), (.65 + s * .32, 1.3)), fill=(60, 44, 48), width=int(.03 * k))
    for s in (-1, 1): shade(im, (.1 * k, 1.6 * k, 1.2 * k, 2.1 * k), fur, lambda m: m.polygon(_p(k, (.65 + s * .1, 1.72), (.65 + s * .3, 2.06), (.65 + s * .34, 1.6)), fill=255), .7, 1.2)
    shade(im, (.32 * k, 1.25 * k, .98 * k, 1.9 * k), (150, 110, 84), lambda m: m.ellipse((.36 * k, 1.3 * k, .94 * k, 1.86 * k), fill=255), .7, 1.2); q = ImageDraw.Draw(im)
    for x in (.53, .77): q.arc(((x - .08) * k, 1.5 * k, (x + .08) * k, 1.64 * k), 190, 350, fill=(40, 26, 22), width=int(.03 * k))
    q.ellipse((.6 * k, 1.42 * k, .7 * k, 1.49 * k), fill=(70, 40, 40))


@thing(2, 4.56)
def plunge(im, d, k, _="1"):  # Professor Plunge: a tin hat with a candle on it, round spectacles and a very large moustache
    top = .42; _figure(im, k, "battle/rc-clem.webp", .0, top, 1.94, hue=150, light=.95, sat=1.3, only=lambda r, g, b: (g > r * 1.02) & (g > b * 1.02)); w = 1.94 / 416; P = lambda x, y: (x * w, top + y * w); z = lambda n: max(2, int(n * w * k))
    a = np.asarray(im).astype(np.float32).copy(); yy, xx = np.mgrid[0:im.height, 0:im.width].astype(np.float32); X, Y = xx / k / w, (yy / k - top) / w; rgb = a[..., :3]; lum = rgb.mean(-1, keepdims=True); hair = (Y < 98) & (Y > 26) & (X < 175) & (lum[..., 0] < 92) & (X > 70) & ~((Y > 58) & (X > 100) & (X < 160)); hat = (Y < 84) & (rgb[..., 0] > rgb[..., 2] * 1.35) & (Y < 74 - (X - 60) * .22) & ((X < 82) | (Y < 62 - (X - 60) * .22)) & (lum[..., 0] > 40)
    rgb = np.where(hair[..., None], lum * .55 + 120, rgb); rgb = np.where(hat[..., None], lum * np.array((1.0, 1.06, 1.14)) * 1.05 + 12, rgb); a[..., :3] = np.clip(rgb, 0, 255); im.paste(Image.fromarray(a.astype(np.uint8)))
    cx, cy = P(112, 2); shade(im, ((cx - .09) * k, (cy - .22) * k, (cx + .09) * k, (cy + .06) * k), (250, 240, 214), lambda m: m.rectangle(((cx - .055) * k, (cy - .18) * k, (cx + .055) * k, (cy + .05) * k), fill=255), .85, 1.05, 3); _glow(im, k, cx, cy - .27, .15, (255, 210, 110), 170); q = ImageDraw.Draw(im); q.polygon([((cx + a_) * k, (cy + b_) * k) for a_, b_ in ((-.045, -.2), (0, -.36), (.045, -.2), (0, -.17))], fill=(255, 196, 70)); q.polygon([((cx + a_) * k, (cy + b_) * k) for a_, b_ in ((-.02, -.2), (0, -.28), (.02, -.2))], fill=(255, 250, 214))
    for x, y in ((112, 77), (148, 74)): px, py = P(x, y); r_ = 16 * w; q.ellipse(((px - r_) * k, (py - r_) * k, (px + r_) * k, (py + r_) * k), outline=INK, width=z(5)); q.ellipse(((px - r_ + .006) * k, (py - r_ + .006) * k, (px + r_ - .006) * k, (py + r_ - .006) * k), outline=(236, 190, 84), width=z(3))
    q.line([tuple(v * k for v in P(127, 74)), tuple(v * k for v in P(133, 73))], fill=(236, 190, 84), width=z(3))
    m_ = lambda s: [tuple(v * k for v in P(136 + s * x, 101 + y)) for x, y in ((0, -4), (10, -7), (24, 0), (36, 4), (48, -5), (46, 9), (34, 20), (16, 19), (0, 10))]
    for s in (-1, 1): shade(im, (0, (top + 88 * w) * k, 2 * k, (top + 126 * w) * k), (196, 190, 184), lambda m: m.polygon(m_(s), fill=255), .9, 1.12, 3)
    q = ImageDraw.Draw(im); [q.line([tuple(v * k for v in P(136 + s * x0, 101 + y0)), tuple(v * k for v in P(136 + s * x1, 101 + y1))], fill=(130, 122, 118), width=z(1.6)) for s in (-1, 1) for x0, y0, x1, y1 in ((8, 0, 30, 14), (10, 8, 24, 16), (20, 2, 40, 6))]


@thing(3, 1.2)
def driftwood(im, d, k, _="1"):  # a bleached old tree the sea has been playing with
    for x0, y0, x1, y1, z in ((.15, .85, 2.75, .62, .17), (1.0, .75, 1.5, .18, .09), (2.0, .68, 2.55, .22, .07), (.6, .82, .35, .4, .06)):
        n = 10; pts = [(x0 + (x1 - x0) * i / n, y0 + (y1 - y0) * i / n + .03 * math.sin(i * 1.7)) for i in range(n + 1)]; dx, dy = x1 - x0, y1 - y0; l = math.hypot(dx, dy); px, py = -dy / l, dx / l
        poly = [((x + px * z * (1 - .55 * i / n)) * k, (y + py * z * (1 - .55 * i / n)) * k) for i, (x, y) in enumerate(pts)] + [((x - px * z * (1 - .55 * i / n)) * k, (y - py * z * (1 - .55 * i / n)) * k) for i, (x, y) in reversed(list(enumerate(pts)))]; shade(im, (0, 0, 3 * k, 1.2 * k), (206, 190, 166), lambda m: m.polygon(poly, fill=255), .7, 1.15)
    q = ImageDraw.Draw(im); [q.line(_p(k, (.4 + i * .1, .74 + i * .05), (2.2 - i * .2, .62 + i * .045)), fill=(150, 132, 110), width=int(.02 * k)) for i in range(4)]


@thing(2.2, 2.2)
def cog(im, d, k, col="b88a44"):  # a spare cog as tall as Lee, leaning on nothing much
    c = rgbof(col); z = 1.0; shade(im, (0, 0, 2.2 * k, 2.2 * k), c, lambda m: ([m.polygon([((1.1 + math.cos(i * .5236 + e) * z * g) * k, (1.1 + math.sin(i * .5236 + e) * z * g) * k) for e, g in ((-.17, .78), (-.1, 1), (.1, 1), (.17, .78))], fill=255) for i in range(12)], m.ellipse((.28 * k, .28 * k, 1.92 * k, 1.92 * k), fill=255)), .5, 1.3); q = ImageDraw.Draw(im)
    for i in range(5): an = i * 1.2566; x, y = 1.1 + math.cos(an) * .5, 1.1 + math.sin(an) * .5; q.ellipse(((x - .2) * k, (y - .2) * k, (x + .2) * k, (y + .2) * k), fill=(40, 34, 34), outline=INK, width=6)
    shade(im, (.9 * k, .9 * k, 1.3 * k, 1.3 * k), IRON, lambda m: m.ellipse((.94 * k, .94 * k, 1.26 * k, 1.26 * k), fill=255))


@thing(3, 2)
def nets(im, d, k, _="1"):  # fishing nets hung up to dry, and never taken down
    for x in (.2, 2.7): shade(im, ((x - .08) * k, .05 * k, (x + .12) * k, 1.95 * k), WOOD, lambda m: m.rectangle(((x - .04) * k, .08 * k, (x + .08) * k, 1.92 * k), fill=255))
    q = ImageDraw.Draw(im); top = lambda t: .25 + .22 * math.sin(t * math.pi); bot = lambda t: 1.2 + .45 * math.sin(t * math.pi)
    for i in range(23): t = i / 22; q.line(_p(k, (.22 + 2.5 * t, top(t)), (.22 + 2.5 * min(1, t + .14), bot(min(1, t + .14)))), fill=(120, 142, 116), width=int(.022 * k)); q.line(_p(k, (.22 + 2.5 * t, top(t)), (.22 + 2.5 * max(0, t - .14), bot(max(0, t - .14)))), fill=(96, 118, 96), width=int(.022 * k))
    for i in range(6): t = (i + .5) / 6; shade(im, ((.12 + 2.5 * t) * k, (top(t) - .08) * k, (.34 + 2.5 * t) * k, (top(t) + .14) * k), ((214, 92, 60), (238, 224, 196))[i % 2], lambda m: m.ellipse(((.14 + 2.5 * t) * k, (top(t) - .06) * k, (.32 + 2.5 * t) * k, (top(t) + .12) * k), fill=255))


@thing(1.1, 1.7)
def lantern2(im, d, k, _="1"):  # a smuggler's lantern on an iron hook
    _glow(im, k, .55, 1.0, .5, (255, 206, 110), 150); q = ImageDraw.Draw(im); q.arc((.3 * k, .22 * k, .8 * k, 1.1 * k), 180, 360, fill=INK, width=int(.07 * k)); shade(im, (.3 * k, .65 * k, .8 * k, 1.4 * k), (255, 224, 130), lambda m: m.rounded_rectangle((.33 * k, .7 * k, .77 * k, 1.32 * k), 20, fill=255), .85, 1.1)
    for y in (.6, 1.28): shade(im, (.22 * k, y * k, .88 * k, (y + .18) * k), IRON, lambda m: m.rounded_rectangle((.26 * k, (y + .02) * k, .84 * k, (y + .15) * k), 14, fill=255))


@thing(2, 1.7)
def mushroom(im, d, k, col="e8504a"):  # as springy as a trampoline
    c = rgbof(col); shade(im, (.6 * k, .8 * k, 1.4 * k, 1.68 * k), (246, 232, 206), lambda m: m.polygon(_p(k, (.78, .8), (1.22, .8), (1.34, 1.62), (.66, 1.62)), fill=255), .75, 1.05); shade(im, (.06 * k, .1 * k, 1.94 * k, 1.15 * k), c, lambda m: (m.pieslice((.1 * k, .14 * k, 1.9 * k, 1.72 * k), 180, 360, fill=255), m.ellipse((.1 * k, .72 * k, 1.9 * k, 1.12 * k), fill=255)), .62, 1.3); q = ImageDraw.Draw(im)
    for x, y, z in ((.55, .55, .13), (1.05, .36, .15), (1.5, .66, .12), (.95, .82, .1), (.32, .86, .08)): q.ellipse(((x - z) * k, (y - z * .7) * k, (x + z) * k, (y + z * .7) * k), fill=(255, 246, 228))
    q.arc((.3 * k, .25 * k, 1.4 * k, 1.3 * k), 195, 250, fill=(255, 255, 255, 170), width=int(.06 * k))


@thing(2, 3.4)
def geyser(im, d, k, col="8fe0f0"):  # hot water going up like a fountain
    c = rgbof(col); shade(im, (.2 * k, 2.8 * k, 1.8 * k, 3.36 * k), (196, 168, 138), lambda m: m.ellipse((.24 * k, 2.86 * k, 1.76 * k, 3.32 * k), fill=255), .7, 1.15); q = ImageDraw.Draw(im); q.ellipse((.55 * k, 2.95 * k, 1.45 * k, 3.2 * k), fill=(70, 160, 180)); lay = Image.new("RGBA", im.size, (*c, 0)); g = ImageDraw.Draw(lay); r = np.random.default_rng(6)
    g.polygon(_p(k, (.72, 3.05), (.82, 1.0), (.5, .5), (1.0, .2), (1.5, .5), (1.18, 1.0), (1.28, 3.05)), fill=(*c, 225)); g.polygon(_p(k, (.88, 3.05), (.94, .9), (1.06, .9), (1.12, 3.05)), fill=(240, 254, 255, 235))
    for _ in range(26): x, y, z = r.normal(1, .38), r.uniform(.1, 1.1), r.uniform(.05, .17); g.ellipse(((x - z) * k, (y - z) * k, (x + z) * k, (y + z) * k), fill=(244, 254, 255, 215))
    im.alpha_composite(lay.filter(ImageFilter.GaussianBlur(k * .025)))


def _drown(im, k, dry=0):
    """Seen down through deep water: blue, faint and soft. dry: how many tiles at the top still stick out."""
    a = np.asarray(im).astype(np.float32).copy(); y = np.arange(a.shape[0])[:, None] / k; w = np.clip((y - dry) * 6, 0, 1); lum = a[..., :3].mean(-1, keepdims=True); a[..., :3] = a[..., :3] * (1 - .72 * w[..., None]) + (lum * .35 + np.array((16, 84, 118), np.float32)) * .72 * w[..., None]; a[..., 3] *= 1 - .45 * w; im.paste(Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)))


@thing(3.6, 2.5)
def coral(im, d, k, col="ff7a8c"):  # living coral: a whole town of tiny animals
    sunk = col.endswith("-sunk"); c = rgbof(col[:6]); r = np.random.default_rng(sum(c)); lay = Image.new("L", im.size, 0); g = ImageDraw.Draw(lay)
    def branch(x, y, an, l, w):
        if l < .12: g.ellipse(((x - w * .8) * k, (y - w * .8) * k, (x + w * .8) * k, (y + w * .8) * k), fill=255); return
        x1, y1 = x + math.cos(an) * l, y + math.sin(an) * l; g.line(_p(k, (x, y), (x1, y1)), fill=255, width=int(w * 2 * k)); g.ellipse(((x1 - w) * k, (y1 - w) * k, (x1 + w) * k, (y1 + w) * k), fill=255); [branch(x1, y1, an + s * r.uniform(.3, .65), l * r.uniform(.6, .78), w * .8) for s in (-1, 1)]
    for x, an in ((1.45, -1.9), (1.8, -1.55), (2.15, -1.2)): branch(x, 2.38, an, .52, .085)
    shade(im, (0, 0, 3.6 * k, 2.5 * k), c, lambda m: m.bitmap((0, 0), lay, fill=255), .7, 1.25)
    if sunk: _drown(im, k)


@thing(1.3, 1.1)
def glowshell(im, d, k, col="ffd6f0"):  # a shell with a light in it
    c = rgbof(col); shade(im, (.12 * k, .1 * k, 1.18 * k, 1.05 * k), c, lambda m: m.polygon([(.65 * k, 1.0 * k)] + [((.65 + math.cos(a) * .48) * k, (.68 + math.sin(a) * .52) * k) for a in np.linspace(math.pi * 1.02, math.pi * 1.98, 22)], fill=255), .85, 1.1); q = ImageDraw.Draw(im)
    for a in np.linspace(math.pi * 1.12, math.pi * 1.88, 6): q.line(_p(k, (.65, .98), (.65 + math.cos(a) * .45, .68 + math.sin(a) * .49)), fill=tuple(int(v * .78) for v in c), width=int(.025 * k))


@thing(6, 4.2)
def wreck(im, d, k, arg="dry"):  # the Saucy Sprat, on her side in the mud. "sunk": high tide, with only her mast showing
    q = ImageDraw.Draw(im); hull = _p(k, (.15, 1.75), (1.0, 1.55), (5.1, 1.95), (5.9, 1.35), (5.55, 2.85), (4.7, 3.75), (1.6, 3.95), (.65, 3.2)); q.line(_p(k, (2.9, 2.0), (1.75, .15)), fill=INK, width=int(.24 * k)); q.line(_p(k, (2.9, 2.0), (1.75, .15)), fill=(138, 100, 64), width=int(.16 * k)); q.line(_p(k, (1.35, .95), (2.95, .55)), fill=INK, width=int(.16 * k)); q.line(_p(k, (1.35, .95), (2.95, .55)), fill=(150, 110, 70), width=int(.1 * k))
    shade(im, (1.2 * k, .6 * k, 3.0 * k, 1.75 * k), (196, 186, 160), lambda m: m.polygon(_p(k, (1.42, 1.0), (2.9, .62), (2.75, 1.05), (2.95, 1.35), (2.5, 1.3), (2.3, 1.62), (2.05, 1.3), (1.75, 1.6)), fill=255), .7, 1.15)
    shade(im, (.1 * k, 1.3 * k, 5.95 * k, 4.0 * k), (136, 92, 56), lambda m: m.polygon(hull, fill=255), .5, 1.25, 6); q = ImageDraw.Draw(im); q.polygon(_p(k, (.55, 1.82), (1.05, 1.68), (4.95, 2.1), (5.5, 1.78), (4.9, 2.4), (1.1, 2.12)), fill=(58, 38, 26))
    for i in range(1, 6): t = i / 6; q.line(_p(k, (.4 + t * .9, 2.1 + t * 1.6), (2.8, 2.45 + t * 1.42), (5.65 - t * .85, 2.05 + t * 1.55)), fill=(84, 54, 32), width=int(.035 * k), joint="curve")
    q.line(_p(k, (.35, 2.2), (2.8, 2.55), (5.7, 2.1)), fill=(62, 124, 150), width=int(.15 * k), joint="curve"); q.polygon(_p(k, (2.95, 2.85), (3.5, 2.72), (3.95, 2.95), (3.8, 3.45), (3.3, 3.55), (2.9, 3.3)), fill=(30, 20, 18)); [q.line(_p(k, a, b), fill=(120, 82, 50), width=int(.07 * k)) for a, b in (((3.1, 2.75), (3.25, 3.05)), ((3.7, 2.8), (3.6, 3.1)), ((3.35, 3.55), (3.42, 3.25)))]
    for i, x in enumerate((1.0, 1.35, 4.5, 4.85)): q.ellipse(((x - .1) * k, (3.0 + .2 * (i % 2)) * k, (x + .1) * k, (3.18 + .2 * (i % 2)) * k), fill=(206, 196, 170), outline=INK, width=4)
    for x, y in ((.9, 3.6), (2.3, 3.95), (4.6, 3.75)): [q.line(_p(k, (x, y), (x + dx, y - .5)), fill=(76, 122, 60), width=int(.07 * k)) for dx in (-.16, 0, .18)]
    if arg == "sunk": _drown(im, k, 1.25)

# a place's own pictures live beside it, in advart_<id>.py
import glob, importlib, os  # noqa: E402
sys.modules.setdefault("advart", sys.modules[__name__])
for _f in sorted(glob.glob(os.path.join(os.path.dirname(os.path.abspath(__file__)), "advart_*.py"))): importlib.import_module(os.path.basename(_f)[:-3])


if __name__ == "__main__":
    base = set(MADE) - {"washing", "bunting", "vat", "skyboat", "chorten"}; specs = sys.argv[2:] or ["made/" + s for s in ("wheel", "raft", "raftup", "rowboat", "soapcrate", "plate", "gate", "moonlamp:1", "moonlamp:2l", "moonlamp:3l", "mural", "crystals", "glowthreads", "stalagmite", "rockpool", "weed", "starfish", "anchor", "rubble", "rotplank", "tideclock:0", "tideclock:1", "cauldron", "soapbars", "lightshaft", "pedestal:1", "hole")]
    S = Image.new("RGB", (1800, 1500), (70, 74, 84)); x = y = 0
    for s in specs:
        q = cityart.picture(s).copy(); q.thumbnail((290, 240)); S.paste(q, (x, y), q); x += 300
        if x > 1550: x = 0; y += 250
    S.save(sys.argv[1])
