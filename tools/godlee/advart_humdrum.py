"""Pictures for the Humdrums (adv_humdrum.py), the hollow mountain: shutters, vanes, a windmill, organ pipes of stone, a
great deal of knitting. Found by advart.py by its name."""
import math
import numpy as np
from PIL import Image, ImageDraw
import cityart
from cityart import INK, rgbof, shade, thing
from advart import BRASS, STONE, WOOD, _figure, _glow, _p

WOOLS = ("d8503c", "f2c24e", "3f8f8a", "f4ead2", "8a5aa8", "e88a3c", "5a86c0", "7aa84a")
def _rect(k, x0, y0, x1, y1): return (x0 * k, y0 * k, x1 * k, y1 * k)
def _box(im, k, x0, y0, x1, y1, col, r=.05, dark=.6, lite=1.2, line=4): shade(im, _rect(k, x0 - .04, y0 - .04, x1 + .04, y1 + .04), col, lambda m: m.rounded_rectangle(_rect(k, x0, y0, x1, y1), r * k, fill=255), dark, lite, line)
def _oval(im, k, x0, y0, x1, y1, col, dark=.6, lite=1.2, line=4): shade(im, _rect(k, x0 - .04, y0 - .04, x1 + .04, y1 + .04), col, lambda m: m.ellipse(_rect(k, x0, y0, x1, y1), fill=255), dark, lite, line)


@thing(1.9, 2.1)
def hdshutter(im, d, k, arg="0"):  # a round hole in a stone frame, with a slatted door across it. "1": open, and the wind coming through
    _oval(im, k, .08, .1, 1.62, 1.72, (150, 142, 134), .6, 1.25, 5); q = ImageDraw.Draw(im); q.ellipse(_rect(k, .26, .28, 1.44, 1.54), fill=(22, 26, 40))
    if arg == "0":
        shade(im, _rect(k, .24, .26, 1.46, 1.56), (176, 112, 62), lambda m: m.ellipse(_rect(k, .3, .32, 1.4, 1.5), fill=255), .65, 1.2); q = ImageDraw.Draw(im)
        for i in range(5): y = .5 + i * .2; h = .53 * math.sqrt(max(0, 1 - ((y - .91) / .6) ** 2)); q.line(_p(k, (.85 - h, y), (.85 + h, y)), fill=(96, 58, 32), width=int(.05 * k)); q.line(_p(k, (.85 - h, y + .045), (.85 + h, y + .045)), fill=(222, 164, 104), width=int(.022 * k))
    else:
        for i in range(4): y = .48 + i * .27; _box(im, k, .38, y, 1.32, y + .07, (190, 126, 72), .02)
        q = ImageDraw.Draw(im)
        for y, a in ((.68, 0), (.95, 1), (1.2, 0)): q.arc(_rect(k, .5 + a * .1, y - .1, 1.1 + a * .1, y + .1), 200, 350, fill=(214, 236, 250), width=int(.035 * k))
    _box(im, k, 1.52, 1.0, 1.84, 2.02, STONE, .05); q = ImageDraw.Draw(im); tip = (1.8, .52) if arg == "0" else (1.32, .62)
    q.line(_p(k, (1.68, 1.3), tip), fill=INK, width=int(.15 * k)); q.line(_p(k, (1.68, 1.3), tip), fill=(196, 202, 210), width=int(.09 * k)); x, y = tip; _oval(im, k, x - .11, y - .11, x + .11, y + .11, (214, 66, 52)); _oval(im, k, 1.58, 1.2, 1.78, 1.4, BRASS)


@thing(1.8, 2)
def hdvane(im, d, k, arg="0"):  # a great wooden arrow on a post: the wind goes the way it points
    _box(im, k, .5, 1.5, 1.3, 1.94, STONE, .1); _box(im, k, .81, .5, .99, 1.7, (140, 96, 58), .03)
    def arrow(m): p = [(.08, .56), (.5, .2), (.5, .4), (1.7, .4), (1.52, .56), (1.7, .72), (.5, .72), (.5, .92)]; m.polygon([((x if arg == "0" else 1.8 - x) * k, y * k) for x, y in p], fill=255)
    shade(im, _rect(k, 0, .14, 1.8, .98), (222, 92, 58) if arg == "0" else (64, 142, 168), arrow, .65, 1.25, 5); _oval(im, k, .79, .45, 1.01, .67, BRASS)


@thing(3, 3.4)
def hdmill(im, d, k, arg="0"):  # a windmill that winds up a gate. "1": going round
    shade(im, _rect(k, .8, 1.2, 2.2, 3.36), (158, 146, 134), lambda m: m.polygon(_p(k, (1.12, 1.4), (1.88, 1.4), (2.14, 3.3), (.86, 3.3)), fill=255), .55, 1.2, 5); _box(im, k, 1.3, 2.62, 1.7, 3.3, (106, 68, 42), .1); q = ImageDraw.Draw(im)
    for i in range(4):
        a = i * math.pi / 2 + (.3 if arg == "0" else .82); c, s = math.cos(a), math.sin(a); f = lambda u, v: ((1.5 + c * u - s * v) * k, (1.4 + s * u + c * v) * k)
        shade(im, (0, 0, 3 * k, 2.9 * k), rgbof(("f4ead2", "d8503c")[i % 2]), lambda m: m.polygon([f(.32, .03), (f(1.36, .03)), f(1.36, .42), f(.32, .3)], fill=255), .8, 1.1); q = ImageDraw.Draw(im); q.line([f(0, 0), f(1.4, 0)], fill=INK, width=int(.11 * k)); q.line([f(0, 0), f(1.4, 0)], fill=(168, 116, 68), width=int(.06 * k))
        for u in (.6, .85, 1.1): q.line([f(u, .03), f(u, .37)], fill=(120, 80, 50), width=int(.02 * k))
    _oval(im, k, 1.34, 1.24, 1.66, 1.56, BRASS)
    if arg == "1": [ImageDraw.Draw(im).arc(_rect(k, 1.5 - r, 1.4 - r, 1.5 + r, 1.4 + r), a, a + 36, fill=(226, 242, 252, 200), width=int(.03 * k)) for r in (1.02, 1.24) for a in (10, 100, 190, 280)]


@thing(1.5, 1)
def hdhole(im, d, k, _="1"):  # a slanting hole in the floor that the wind comes roaring out of
    _oval(im, k, .04, .06, 1.46, .95, (156, 146, 134), .65, 1.2, 5); q = ImageDraw.Draw(im); q.ellipse(_rect(k, .2, .2, 1.3, .8), fill=(18, 22, 36)); [q.arc(_rect(k, .35 + i * .08, .28 + i * .1, 1.05 + i * .1, .5 + i * .1), 190, 340, fill=(190, 218, 238), width=int(.025 * k)) for i in range(3)]


@thing(7, 4.6)
def hdpipes(im, d, k, col="b8794a"):  # pipes of stone the wind has worn, taller than houses, standing against the wall
    c = rgbof(col)
    for i, h in enumerate((2.6, 3.3, 3.9, 4.4, 4.1, 3.5, 3.0, 2.4)):
        x = .12 + i * .85; w = .74; top = 4.5 - h; v = 1 + .07 * (i % 3 - 1); cc = tuple(min(255, a * v) for a in c)
        shade(im, _rect(k, x - .05, top - .12, x + w + .05, 4.58), cc, lambda m: m.rectangle(_rect(k, x, top, x + w, 4.5), fill=255), .7, 1.15, 5); lay = Image.new("RGBA", (int(w * k), int(h * k))); g = np.zeros((lay.height, lay.width, 4), np.uint8); t = np.linspace(0, 1, lay.width); s = np.sin(t * math.pi) ** 1.4; g[..., :3] = np.where(s[None, :, None] > .5, 255, 0); g[..., 3] = (np.abs(s - .5) * 2 * np.where(s > .5, 46, 120))[None, :]; im.alpha_composite(Image.fromarray(g), (int(x * k), int(top * k)))
        _oval(im, k, x, top - .14, x + w, top + .16, cc, .8, 1.1, 5); q = ImageDraw.Draw(im); q.ellipse(_rect(k, x + .1, top - .08, x + w - .1, top + .1), fill=(26, 20, 24)); my = 4.5 - .85 - .1 * (i % 2); q.chord(_rect(k, x + .14, my - .16, x + w - .14, my + .3), 180, 360, fill=(26, 20, 24)); q.line(_p(k, (x + .1, my + .09), (x + w - .1, my + .09)), fill=tuple(int(min(255, a * 1.35)) for a in cc), width=int(.05 * k))
        for y in np.arange(top + .55, 4.3, .7): q.arc(_rect(k, x, y - .08, x + w, y + .08), 0, 180, fill=tuple(int(a * .6) for a in cc), width=int(.025 * k))


@thing(1.5, 3)
def hdpipe(im, d, k, arg="1"):  # one pipe to play: "1" long (low), "2" middling, "3" short (high); "1l": sounding
    n = int(arg[0]); lit = arg.endswith("l"); h = (2.7, 2.0, 1.35)[n - 1]; w = (.78, .64, .5)[n - 1]; x = .75 - w / 2; top = 2.76 - h; c = (238, 184, 92) if lit else (176, 128, 92)
    if lit: _glow(im, k, .75, 1.7, .66, (255, 214, 130), 150)
    _box(im, k, .2, 2.5, 1.3, 2.94, STONE, .08); shade(im, _rect(k, x - .05, top - .1, x + w + .05, 2.8), c, lambda m: m.rectangle(_rect(k, x, top, x + w, 2.7), fill=255), .55, 1.35, 5); _oval(im, k, x, top - .1, x + w, top + .12, c, .8, 1.15); q = ImageDraw.Draw(im); q.ellipse(_rect(k, x + .08, top - .06, x + w - .08, top + .07), fill=(26, 20, 24)); q.chord(_rect(k, x + .1, 2.1, x + w - .1, 2.44), 180, 360, fill=(26, 20, 24)); q.line(_p(k, (x + .06, 2.28), (x + w - .06, 2.28)), fill=(255, 226, 170), width=int(.05 * k))


@thing(3.4, 2.2)
def hdsampler(im, d, k, _="1"):  # Zimba's knitted picture of the tune: a long pipe, a middling one, a short one
    _box(im, k, .06, .06, 3.34, .2, (140, 96, 58), .05)
    shade(im, _rect(k, .1, .1, 3.3, 2.16), (242, 232, 208), lambda m: m.polygon([(.2 * k, .16 * k), (3.2 * k, .16 * k)] + [((3.2 - i * .15) * k, (2.08 if i % 2 else 1.96) * k) for i in range(21)], fill=255), .88, 1.05, 5); q = ImageDraw.Draw(im)
    for y in np.arange(.28, 1.95, .095):
        for x in np.arange(.26, 3.15, .1): q.line(_p(k, (x, y), (x + .04, y + .05), (x + .08, y)), fill=(222, 208, 178), width=5)
    for i, (x, h, c) in enumerate(((.72, 1.3, "d8503c"), (1.7, .92, "3f8f8a"), (2.68, .55, "8a5aa8"))): _box(im, k, x - .2, 1.72 - h, x + .2, 1.72, rgbof(c), .04, .85, 1.1); q = ImageDraw.Draw(im); q.chord(_rect(k, x - .13, 1.4, x + .13, 1.64), 180, 360, fill=(40, 26, 28))
    for x in (1.2, 2.18): q.polygon(_p(k, (x - .16, 1.04), (x + .02, 1.04), (x + .02, .92), (x + .2, 1.12), (x + .02, 1.32), (x + .02, 1.2), (x - .16, 1.2)), fill=(214, 140, 50), outline=INK)


@thing(2.3, 2.7)
def hdblanket(im, d, k, seed="1"):  # a patchwork blanket hung across a passage
    r = np.random.default_rng(int(seed) * 7 + 3); _box(im, k, .02, .06, 2.28, .2, (140, 96, 58), .06)
    edge = [(.12, .16), (2.18, .16), (2.2, 2.5), (1.75, 2.62), (1.3, 2.5), (.9, 2.62), (.45, 2.5), (.1, 2.56)]; m = Image.new("L", im.size, 0); ImageDraw.Draw(m).polygon(_p(k, *edge), fill=255); from PIL import ImageFilter; im.paste(INK, (0, 0), m.filter(ImageFilter.MaxFilter(11))); lay = Image.new("RGB", im.size); q = ImageDraw.Draw(lay); s = .42; last = None
    for j in range(7):
        for i in range(6):
            c = rgbof(WOOLS[int(r.integers(8))]); x, y = .1 + i * s, .14 + j * s; q.rectangle(_rect(k, x, y, x + s, y + s), fill=c)
            for u in np.arange(.04, s, .07):
                for v in np.arange(.03, s, .07): q.line(_p(k, (x + u, y + v), (x + u + .025, y + v + .035), (x + u + .05, y + v)), fill=tuple(int(a * .84) for a in c), width=4)
            q.rectangle(_rect(k, x, y, x + s, y + s), outline=(250, 240, 214), width=7)
    a = np.asarray(lay).astype(np.float32); xx = np.arange(im.width) / k; a *= (1 + .16 * np.sin(xx * 5.6 + .4))[None, :, None]; im.paste(Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)), (0, 0), m)


@thing(1.8, 1.2)
def hdwool(im, d, k, seed="1"):  # balls of wool
    r = np.random.default_rng(int(seed))
    for x, y, z in ((.42, .82, .34), (1.36, .84, .32), (.9, .86, .33), (.68, .44, .3), (1.16, .46, .29)):
        c = rgbof(WOOLS[int(r.integers(8))]); _oval(im, k, x - z, y - z, x + z, y + z, c, .6, 1.25); q = ImageDraw.Draw(im); a = float(r.uniform(0, 180))
        for i in range(4): o = i * .07 - .1; q.arc(_rect(k, x - z * .8 + o, y - z * .8, x + z * .8 + o, y + z * .8), a, a + 110, fill=tuple(int(v * .7) for v in c), width=6)


@thing(1.4, 1.7)
def hdtalkstone(im, d, k, _="1"):  # a stone to shout from: somebody has carved a wide open mouth on it
    shade(im, _rect(k, .05, .05, 1.35, 1.68), (136, 146, 166), lambda m: m.polygon(_p(k, (.2, 1.6), (.12, .7), (.34, .24), (.72, .1), (1.1, .26), (1.28, .74), (1.2, 1.6)), fill=255), .55, 1.3, 5); q = ImageDraw.Draw(im); lit = (190, 226, 246); q.ellipse(_rect(k, .4, .74, 1.0, 1.3), fill=(28, 32, 50), outline=lit, width=9); [q.ellipse(_rect(k, x - .09, .38, x + .09, .6), fill=(28, 32, 50), outline=lit, width=6) for x in (.48, .92)]


@thing(1.1, 1.3)
def ropeladder(im, d, k, _="1"):  # two posts, and a rope ladder going over the edge
    for x in (.12, .8): _box(im, k, x, .06, x + .18, .8, (140, 96, 58), .06)
    q = ImageDraw.Draw(im); [q.line(_p(k, (x, .4), (x, 1.28)), fill=(214, 184, 128), width=int(.06 * k)) for x in (.24, .86)]
    for y in (.56, .8, 1.04): _box(im, k, .2, y, .9, y + .1, (190, 138, 84), .03)


@thing(1.1, 1.15)
def hdboulder(im, d, k, _="1"):  # a round stone with a cap of moss
    _oval(im, k, .06, .1, 1.04, 1.1, (150, 146, 144), .5, 1.3, 5); shade(im, _rect(k, .1, .05, 1.0, .6), (112, 158, 72), lambda m: m.polygon(_p(k, (.13, .5), (.18, .28), (.4, .1), (.72, .1), (.94, .3), (.97, .48), (.8, .42), (.66, .54), (.5, .42), (.34, .56), (.24, .44)), fill=255), .7, 1.25, 3)


@thing(1.3, 1.1)
def hdfern(im, d, k, col="5c9a4a"):
    c = rgbof(col)
    for a in (-1.25, -.85, -.45, -.1, .3, .7, 1.1):
        L = .82 - .18 * abs(a); pts = [(.65 + math.sin(a) * L * t * (1 + .2 * t), 1.02 - math.cos(a) * L * t * (1.1 - .35 * t * abs(a))) for t in np.linspace(0, 1, 9)]; q = ImageDraw.Draw(im); q.line([(x * k, y * k) for x, y in pts], fill=INK, width=16); q.line([(x * k, y * k) for x, y in pts], fill=tuple(int(v * .7) for v in c), width=8)
        for i, (x, y) in enumerate(pts[1:], 1):
            z = .15 * (1 - i / 10); [q.ellipse(_rect(k, x + s * z * .7 - z * .6, y - z * .32, x + s * z * .7 + z * .6, y + z * .32), fill=tuple(int(min(255, v * (.85 + .05 * i))) for v in c), outline=(40, 66, 34), width=3) for s in (-1, 1)]


@thing(1.3, 1.1)
def hdfoxfire(im, d, k, col="8af0b0"):  # little toadstools that glow in the dark
    c = rgbof(col); _glow(im, k, .65, .6, .5, c, 110)
    for x, y, z in ((.3, .62, .17), (.66, .4, .24), (1.02, .66, .16), (.5, .84, .12)): _box(im, k, x - z * .25, y, x + z * .25, y + z * 1.7, (226, 240, 220), .03); shade(im, _rect(k, x - z - .03, y - z, x + z + .03, y + z), c, lambda m: m.pieslice(_rect(k, x - z, y - z * .8, x + z, y + z * .9), 180, 360, fill=255), .75, 1.2)


@thing(6, 2.6)
def hdnest(im, d, k, _="1"):  # a nest as big as a room, made of blankets
    r = np.random.default_rng(5)
    for row, (rx, ry, cy) in enumerate(((2.8, 1.1, 1.4), (2.3, .78, 1.3))):
        for i in range(22 - row * 4): a = i * 6.283 / (22 - row * 4) + row * .2; x, y = 3 + math.cos(a) * rx * .88, cy + math.sin(a) * ry * .8; _oval(im, k, x - .42, y - .24, x + .42, y + .26, rgbof(WOOLS[int(r.integers(8))]), .65, 1.2)
    q = ImageDraw.Draw(im); q.ellipse(_rect(k, 1.15, .75, 4.85, 1.95), fill=(120, 84, 78))
    for i in range(60): x, y = r.uniform(1.4, 4.6), r.uniform(.9, 1.8); q.arc(_rect(k, x - .2, y - .08, x + .2, y + .08), 180, 350, fill=rgbof(WOOLS[int(r.integers(8))]), width=7)


@thing(1.8, 2.6)
def hdsock(im, d, k, arg="0"):  # a windsock, which is a real sock. "1": the wind has got it
    _box(im, k, .2, .3, .34, 2.52, (150, 104, 62), .04); pts = _p(k, (.3, .36), (.7, .34), (.74, 1.2), (.7, 1.5), (.42, 1.56), (.36, 1.3)) if arg == "0" else _p(k, (.3, .34), (.32, .78), (1.1, .84), (1.42, 1.02), (1.68, .86), (1.5, .6), (1.1, .44))
    shade(im, _rect(k, .22, .26, 1.76, 1.62), (232, 224, 204), lambda m: m.polygon(pts, fill=255), .85, 1.1, 5); m = Image.new("L", im.size, 0); ImageDraw.Draw(m).polygon(pts, fill=255); s = Image.new("RGBA", im.size); q = ImageDraw.Draw(s)
    for i in range(5): q.rectangle(_rect(k, .2, .5 + i * .24, .8, .62 + i * .24) if arg == "0" else _rect(k, .5 + i * .24, .2, .62 + i * .24, 1.1), fill=(214, 72, 56, 255))
    im.paste(s, (0, 0), Image.fromarray(np.minimum(np.asarray(m), np.asarray(s)[..., 3])))


@thing(2.8, 1.9)
def hdrug(im, d, k, seed="1"):  # a round knitted rug
    r = np.random.default_rng(int(seed) + 40)
    for i in range(6): f = 1 - i * .165; _oval(im, k, 1.4 - 1.34 * f, .95 - .9 * f, 1.4 + 1.34 * f, .95 + .9 * f, rgbof(WOOLS[int(r.integers(8))]), .88, 1.04, 3)
    q = ImageDraw.Draw(im)
    for i in range(6):
        f = 1 - i * .165 - .08
        for a in np.arange(0, 6.28, .16 / max(f, .1)): x, y = 1.4 + math.cos(a) * 1.34 * f, .95 + math.sin(a) * .9 * f; q.line(_p(k, (x - .03, y - .02), (x, y + .03), (x + .03, y - .02)), fill=(60, 40, 34, 90), width=4)


@thing(2, 1.2)
def hdpebbles(im, d, k, col="8a8078"):
    c = rgbof(col); r = np.random.default_rng(sum(c))
    for i in range(9): x, y, z = r.uniform(.2, 1.8), r.uniform(.2, 1.0), r.uniform(.05, .15); v = r.uniform(.8, 1.2); _oval(im, k, x - z, y - z * .7, x + z, y + z * .7, tuple(min(255, a * v) for a in c), .6, 1.25, 2)


@thing(5, 3.4)
def hdrings(im, d, k, col="a8b4d0"):  # rings of sound, cut into the floor by somebody who once heard the mountain hum
    c = rgbof(col); q = ImageDraw.Draw(im)
    for i, f in enumerate((1, .82, .64, .46, .28, .12)): b = _rect(k, 2.5 - 2.4 * f, 1.7 - 1.6 * f, 2.5 + 2.4 * f, 1.7 + 1.6 * f); q.ellipse(b, outline=(30, 34, 52, 120), width=int(.075 * k)); q.ellipse(tuple(v + 7 for v in b), outline=(*c, 110), width=int(.03 * k))


@thing(1.5, 1.2)
def hdpoppies(im, d, k, col="4aa0ea"):  # blue poppies. They're real
    c = rgbof(col); r = np.random.default_rng(int(sum(c)))
    for i in range(7):
        x, y, z = .2 + i * .18, r.uniform(.2, .62), r.uniform(.13, .19); q = ImageDraw.Draw(im); q.line(_p(k, (x + r.uniform(-.05, .05), 1.12), (x, y)), fill=(70, 122, 58), width=int(.035 * k))
        for a in range(5): an = a * 1.2566 + i; q.ellipse(_rect(k, x + math.cos(an) * z * .6 - z * .62, y + math.sin(an) * z * .5 - z * .52, x + math.cos(an) * z * .6 + z * .62, y + math.sin(an) * z * .5 + z * .52), fill=tuple(int(min(255, v * (.9 + .08 * (a % 3)))) for v in c), outline=(34, 78, 140), width=3)
        q.ellipse(_rect(k, x - z * .32, y - z * .28, x + z * .32, y + z * .28), fill=(252, 208, 80))


@thing(5.6, 5.8)
def hdblossom(im, d, k, col="f4a0c0"):  # an old tree in full blossom
    c = rgbof(col); r = np.random.default_rng(11); shade(im, _rect(k, 2.1, 2.8, 3.6, 5.75), (128, 88, 66), lambda m: (m.polygon(_p(k, (2.55, 5.7), (2.7, 4.2), (2.3, 3.0), (2.6, 3.0), (2.95, 3.7), (3.3, 2.9), (3.55, 3.0), (3.15, 4.3), (3.3, 5.7)), fill=255)), .55, 1.2, 5)
    for x, y, z in ((1.3, 2.7, .95), (4.3, 2.7, .95), (2.8, 3.0, .9), (1.9, 1.7, 1.0), (3.7, 1.6, 1.05), (2.8, 1.1, .95), (2.8, 2.1, 1.1)): shade(im, _rect(k, x - z, y - z, x + z, y + z), c, lambda m: m.ellipse(_rect(k, x - z, y - z * .82, x + z, y + z * .82), fill=255), .74, 1.12, 5)
    q = ImageDraw.Draw(im)
    for i in range(420):
        a, f = r.uniform(0, 6.28), math.sqrt(r.uniform(0, 1)); x, y = 2.8 + math.cos(a) * f * 2.35, 2.0 + math.sin(a) * f * 1.6; z = r.uniform(.035, .08)
        if im.getpixel((int(x * k), int(y * k)))[3] > 200: q.ellipse(_rect(k, x - z, y - z, x + z, y + z), fill=[(255, 226, 236), (255, 246, 248), (232, 120, 162)][int(r.integers(3))])


@thing(3.4, 5)
def hdfalls(im, d, k, _="1"):  # a waterfall
    r = np.random.default_rng(3); shade(im, _rect(k, .3, .1, 3.1, 4.7), (128, 206, 236), lambda m: m.polygon(_p(k, (.7, .15), (2.7, .15), (2.9, 4.5), (.5, 4.5)), fill=255), .85, 1.15, 3); q = ImageDraw.Draw(im)
    for i in range(46): x, y, h = r.uniform(.65, 2.75), r.uniform(.2, 3.6), r.uniform(.4, 1.3); q.line(_p(k, (x, y), (x + r.uniform(-.04, .04), min(4.4, y + h))), fill=(250, 254, 255, 190), width=int(r.uniform(.03, .08) * k))
    for i in range(26): x, y, z = r.uniform(.3, 3.1), r.uniform(4.2, 4.75), r.uniform(.12, .26); q.ellipse(_rect(k, x - z, y - z * .7, x + z, y + z * .7), fill=(250, 254, 255, 235))


@thing(9, 5)
def hdrainbow(im, d, k, _="1"):  # sun behind you, water drops in front
    from PIL import ImageFilter; g = Image.new("RGBA", im.size, (0, 0, 0, 0)); q = ImageDraw.Draw(g)
    for i, c in enumerate(((236, 64, 60), (246, 146, 50), (250, 226, 80), (92, 196, 96), (70, 146, 230), (92, 84, 200), (150, 84, 196))): R = 4.3 - i * .17; q.arc(_rect(k, 4.5 - R, 4.6 - R, 4.5 + R, 4.6 + R), 180, 360, fill=(*c, 120), width=int(.19 * k))
    g = g.filter(ImageFilter.GaussianBlur(k * .05)); a = np.asarray(g).copy(); yy = np.arange(a.shape[0])[:, None] / k; a[..., 3] = (a[..., 3] * np.clip((4.6 - yy) / 1.6, 0, 1)).astype(np.uint8); im.alpha_composite(Image.fromarray(a))


@thing(3.4, 4.4)
def hdkite(im, d, k, arg="0"):  # a kite big enough to ride, tugging at its rope
    A, Bc = (("d8503c", "f2c24e"), ("3f8f8a", "f4ead2"), ("8a5aa8", "e88a3c"))[int(arg) % 3]; pts = [(1.7, .1), (3.2, 1.4), (1.7, 3.2), (.2, 1.4)]
    for i, (a, b) in enumerate(((0, 1), (1, 2), (2, 3), (3, 0))): shade(im, _rect(k, .1, .05, 3.3, 3.3), rgbof(A if i % 2 else Bc), lambda m: m.polygon(_p(k, pts[a], pts[b], (1.7, 1.4)), fill=255), .85, 1.12, 4)
    q = ImageDraw.Draw(im); [q.line(_p(k, a, b), fill=(96, 62, 38), width=int(.05 * k)) for a, b in ((pts[0], pts[2]), (pts[1], pts[3]))]; q.ellipse(_rect(k, 1.25, .95, 1.55, 1.25), fill=(40, 30, 30)); q.ellipse(_rect(k, 1.85, .95, 2.15, 1.25), fill=(40, 30, 30)); q.arc(_rect(k, 1.2, 1.2, 2.2, 2.0), 20, 160, fill=(40, 30, 30), width=int(.07 * k)); p = [(1.7 + .22 * math.sin(i * .9), 3.2 + i * .12) for i in range(10)]; q.line(_p(k, *p), fill=(96, 62, 38), width=int(.04 * k))
    for i in (2, 5, 8): x, y = p[i]; q.polygon(_p(k, (x, y), (x - .2, y - .1), (x - .2, y + .1)), fill=rgbof(A)); q.polygon(_p(k, (x, y), (x + .2, y - .1), (x + .2, y + .1)), fill=rgbof(Bc))


@thing(8, 6)
def hdjumper(im, d, k, _="1"):  # a jumper for the mountain. So far it has one sleeve
    for x in (.5, 7.3): _box(im, k, x, .2, x + .22, 5.9, (150, 104, 62), .06)
    _box(im, k, .1, .3, 7.9, .5, (150, 104, 62), .06); body = [(2.2, .6), (3.2, .5), (3.5, .85), (4.5, .85), (4.8, .5), (5.8, .6), (7.2, 3.2), (6.3, 3.7), (5.7, 2.6), (5.7, 5.5), (2.3, 5.5), (2.3, 1.9), (2.05, 1.8)]
    m = Image.new("L", im.size, 0); ImageDraw.Draw(m).polygon(_p(k, *body), fill=255); from PIL import ImageFilter; im.paste(INK, (0, 0), m.filter(ImageFilter.MaxFilter(13))); lay = Image.new("RGB", im.size, (214, 72, 56)); q = ImageDraw.Draw(lay)
    for i, y in enumerate(np.arange(.5, 5.6, .42)): q.rectangle(_rect(k, 0, y, 8, y + .42), fill=rgbof(("d8503c", "f4ead2", "3f8f8a", "f2c24e")[i % 4]))
    for x, y in ((3.0, 2.2), (4.0, 2.2), (5.0, 2.2)): q.polygon(_p(k, (x - .4, y + .5), (x, y - .3), (x + .4, y + .5)), fill=(120, 134, 170)); q.polygon(_p(k, (x - .14, y), (x, y - .3), (x + .14, y)), fill=(255, 255, 255))
    for y in np.arange(.5, 5.6, .14):
        for x in np.arange(2, 7.3, .15): q.line(_p(k, (x, y), (x + .05, y + .07), (x + .1, y)), fill=(110, 60, 56), width=3)
    im.paste(lay, (0, 0), m); q = ImageDraw.Draw(im); [q.line(_p(k, a, b), fill=(212, 216, 224), width=int(.09 * k)) for a, b in (((1.4, 1.2), (2.6, 2.2)), ((1.5, 2.4), (2.7, 1.5)))]; q.line(_p(k, *[(2.3 - .2 * i + .1 * math.sin(i), 1.9 + .4 * i) for i in range(9)]), fill=(216, 80, 60), width=int(.06 * k))


@thing(1.6, .9)
def hdheather(im, d, k, col="c060b0"):
    c = rgbof(col); r = np.random.default_rng(int(sum(c))); q = ImageDraw.Draw(im)
    for i in range(70): x = r.uniform(.12, 1.48); h = r.uniform(.25, .7) * (1 - abs(x - .8) * .7); q.line(_p(k, (x, .84), (x + r.uniform(-.08, .08), .84 - h)), fill=(84, 112, 66), width=5); [q.ellipse(_rect(k, x - .035, .84 - h + j * .07, x + .035, .9 - h + j * .07), fill=tuple(int(min(255, v * r.uniform(.8, 1.3))) for v in c)) for j in range(4)]


def _woolly(im, k, x, y, w, deep=1.):
    """One of the mountain's own beasts: a soft slate-blue coat, cream horns and face left as they are."""
    lay = Image.new("RGBA", im.size, (0, 0, 0, 0)); _figure(lay, k, "battle/gl-bellower.webp", x, y, w); a = np.asarray(lay).astype(np.float32).copy(); rgb = a[..., :3]; lum = rgb.mean(-1, keepdims=True); H = a.shape[0]; yy, xx = np.mgrid[0:H, 0:a.shape[1]].astype(np.float32); X, Y = (xx / k - x) / w, (yy / k - y) / w
    # his horns, outlined by hand on the painting (in its own pixels, 363 across)
    m = Image.new("L", im.size, 0); q = ImageDraw.Draw(m); u = w * k / 363
    for p in (((71, 12), (63, 12), (42, 18), (25, 32), (16, 50), (14, 65), (18, 78), (24, 87), (30, 73), (40, 59), (45, 48), (49, 38), (57, 26), (71, 17)), ((212, 0), (208, 8), (209, 25), (204, 37), (189, 49), (169, 54), (145, 58), (134, 66), (132, 78), (138, 94), (153, 106), (180, 98), (201, 89), (215, 76), (224, 55), (226, 33), (221, 14), (214, 1))): q.polygon([(x * k + a_ * u, y * k + b_ * u) for a_, b_ in p], fill=255)
    from PIL import ImageFilter
    horn = np.asarray(m.filter(ImageFilter.GaussianBlur(u * .8))).astype(np.float32)[..., None] / 255; eye = np.clip(1.5 - np.hypot(X - .33, Y - .42) / .036, 0, 1)[..., None]
    new = lum * np.array((.62, .76, 1.02)) + np.array((14, 18, 26)); new = new * deep; keep = np.maximum(horn, eye); a[..., :3] = np.clip(rgb * keep + new * (1 - keep), 0, 255); im.alpha_composite(Image.fromarray(a.astype(np.uint8)))


@thing(4.2, 4.9)
def hdthrum(im, d, k, _="1"): _woolly(im, k, .1, .1, 4.0, .86)  # the voice of the mountain


@thing(4.2, 4.9)
def hdhullo(im, d, k, _="1"): _woolly(im, k, .1, .1, 4.0, 1.12)


@thing(.3, 2.2)
def hdpost(im, d, k, _="1"): _box(im, k, .06, .06, .24, 2.16, (150, 104, 62), .05)  # holds up a washing line


@thing(3, 3.1)
def hdpardon(im, d, k, _="1"):  # a small lilac hushwing, wound up in blue wool
    _figure(im, k, "battle/canopy-glider.webp", .1, .02, 2.7, tint=(150, 124, 214, .72)); r = np.random.default_rng(6); q = ImageDraw.Draw(im)
    for i in range(15): a = r.uniform(-.5, .5); x, y, w, h = 1.42 + r.uniform(-.18, .18), 1.5 + (i - 7) * .1, r.uniform(.5, .72), r.uniform(.12, .24); [q.arc(_rect(k, x - w, y - h, x + w, y + h), 10 + a * 60, 200 + a * 60, fill=c, width=int(z * k)) for c, z in ((INK, .1), ((86, 146, 220), .065))]
    q.line(_p(k, (2.0, 2.1), (2.4, 2.5), (2.2, 2.85), (2.8, 3.0)), fill=(86, 146, 220), width=int(.06 * k), joint="curve")


if __name__ == "__main__":  # python3 tools/godlee/advart_humdrum.py battle: Thrum's picture for the fight
    import json, sys
    B = "public-godlee/battle/"; q = cityart.made("hdthrum"); q = q.crop(q.getbbox()); q.save(B + "hd-thrum.webp", quality=88, method=4); i = json.load(open(B + "index.json")); i["hd-thrum"] = {"file": "hd-thrum.webp", "rig": "beast", "h": 106, "left": True}; json.dump(i, open(B + "index.json", "w"), indent=1); print(q.size)
