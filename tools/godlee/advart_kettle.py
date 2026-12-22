"""The Underkettle's own things (adv_kettle.py): basalt, ice, black glass, lamps, the watchers' bell, pump, tank and lift."""
import math
import numpy as np
from PIL import ImageDraw
from advart import BRASS, IRON, STONE, WOOD, _glow, _p
from cityart import INK, rgbof, shade, thing

BASALT, ICE, COPPER = (88, 86, 96), (168, 220, 240), (196, 112, 66)
poly = lambda im, k, col, pts, d=.55, l=1.25, line=4: shade(im, (min(p[0] for p in pts) * k - 8, min(p[1] for p in pts) * k - 8, max(p[0] for p in pts) * k + 8, max(p[1] for p in pts) * k + 8), col, lambda m: m.polygon(_p(k, *pts), fill=255), d, l, line)
def pillar(im, k, x, foot, w, h, col, top=1.3):
    """A six-sided stone pillar: three faces and a flat top."""
    a, b, c, dx, dy = x - w / 2, x - w * .2, x + w * .26, w / 2, w * .16; t = foot - h
    for x0, x1, s, y0, y1 in ((a, b, .82, .0, .5), (b, c, 1.08, .5, .5), (c, x + w / 2, .6, .5, .0)): poly(im, k, tuple(min(255, v * s) for v in col), [(x0, t + dy * y0 * 2), (x1, t + dy * y1 * 2), (x1, foot - dy + dy * y1 * 2), (x0, foot - dy + dy * y0 * 2)], .7, 1.15, 3)
    poly(im, k, tuple(min(255, v * top) for v in col), [(a, t), (x - w * .22, t - dy), (x + w * .28, t - dy), (x + w / 2, t), (c, t + dy), (b, t + dy)], .92, 1.12, 3)


@thing(1.5, 2.1)
def basalt(im, d, k, _="1"):
    for x, f, w, h in ((.55, 1.5, .5, .9), (1.02, 1.55, .5, 1.25), (.3, 1.75, .46, .6), (.76, 1.85, .52, 1.0), (1.2, 1.88, .46, .5)): pillar(im, k, x, f, w, h, BASALT)


@thing(1.05, 1.15)
def basaltdrum(im, d, k, _="1"): pillar(im, k, .52, 1.08, .96, .72, (112, 110, 124), 1.35); q = ImageDraw.Draw(im); q.ellipse((.4 * k, .28 * k, .64 * k, .4 * k), outline=(70, 68, 80), width=8)


@thing(1.1, 1.1)
def hotstone(im, d, k, _="1"):
    _glow(im, k, .55, .6, .5, (255, 130, 40), 130); shade(im, (.08 * k, .14 * k, 1.02 * k, 1.04 * k), (104, 70, 62), lambda m: m.ellipse((.12 * k, .18 * k, .98 * k, 1.0 * k), fill=255), .5, 1.35); q = ImageDraw.Draw(im)
    for pts in (((.24, .5), (.42, .56), (.5, .44), (.7, .52), (.88, .44)), ((.42, .56), (.46, .78), (.62, .9)), ((.5, .44), (.46, .26)), ((.7, .52), (.76, .74))): q.line(_p(k, *pts), fill=(255, 120, 30), width=22, joint="curve"); q.line(_p(k, *pts), fill=(255, 220, 120), width=9, joint="curve")


@thing(1.02, 1)
def slab(im, d, k, _="1"): shade(im, (0, 0, 1.02 * k, 1 * k), (142, 128, 118), lambda m: m.rounded_rectangle((.03 * k, .05 * k, .99 * k, .95 * k), 22, fill=255), .75, 1.15)


@thing(1.1, 1.9)
def lavadrip(im, d, k, _="1"):  # a stump built up from drips of lava, like candle wax
    r = np.random.default_rng(5)
    for i, (y, w) in enumerate(((1.68, .42), (1.5, .36), (1.32, .33), (1.13, .27), (.94, .24), (.76, .19), (.58, .15), (.42, .1))): x = .55 + r.uniform(-.05, .05); shade(im, ((x - w) * k - 6, (y - .17) * k, (x + w) * k + 6, (y + .2) * k), (96 + i * 3, 74, 66), lambda m: m.ellipse(((x - w) * k, (y - .13) * k, (x + w) * k, (y + .15) * k), fill=255), .5, 1.35, 3)


@thing(1.5, 1.6)
def shutter(im, d, k, arg="0"):  # "1": wound up, with its crank on
    for x in (.1, 1.2): shade(im, (x * k, .1 * k, (x + .25) * k, 1.58 * k), STONE, lambda m: m.rectangle(((x + .03) * k, .15 * k, (x + .19) * k, 1.54 * k), fill=255))
    y0, y1 = (.1, .5) if arg == "1" else (.42, 1.45); shade(im, (.28 * k, y0 * k, 1.24 * k, (y1 + .06) * k), (150, 90, 62), lambda m: m.rectangle((.31 * k, (y0 + .03) * k, 1.2 * k, y1 * k), fill=255)); q = ImageDraw.Draw(im)
    for i in range(1, 4): y = y0 + (y1 - y0) * i / 4; q.line(_p(k, (.33, y), (1.18, y)), fill=(92, 54, 40), width=9)
    shade(im, (.6 * k, .1 * k, .92 * k, .42 * k), IRON, lambda m: m.ellipse((.64 * k, .14 * k, .88 * k, .38 * k), fill=255))
    if arg == "1": q = ImageDraw.Draw(im); [q.line(_p(k, (.76, .26), (1.16, .5), (1.16, .74)), fill=c, width=int(w * k), joint="curve") for c, w in ((INK, .13), (BRASS, .08))]


@thing(1.3, 3.1)
def ringer(im, d, k, arg="1"):  # one stone of the stone organ: 1 the longest, 5 the shortest; "l": ringing
    n = int(arg[0]); h = (2.55, 2.1, 1.65, 1.2, .78)[n - 1]; lit = arg.endswith("l")
    if lit: _glow(im, k, .65, 2.9 - h * .55, .6, (190, 205, 255), 150)
    pillar(im, k, .65, 2.98, .84, h, (150, 154, 190) if lit else (112, 114, 132), 1.35); q = ImageDraw.Draw(im); y = 2.98 - h * .5; c = (236, 240, 255) if lit else (62, 62, 78)
    for i in range(3 if lit else 1): r = .13 + i * .1; q.arc(((.63 - r) * k, (y - r) * k, (.63 + r) * k, (y + r) * k), 300, 60, fill=c, width=9); q.arc(((.63 - r) * k, (y - r) * k, (.63 + r) * k, (y + r) * k), 120, 240, fill=c, width=9)


@thing(2, 2.3)
def slabdoor(im, d, k, _="1"):
    shade(im, (0, .05 * k, 2 * k, 2.28 * k), (104, 104, 118), lambda m: m.rounded_rectangle((.04 * k, .1 * k, 1.96 * k, 2.22 * k), 30, fill=255), .6, 1.2, 5); q = ImageDraw.Draw(im); q.rounded_rectangle((.16 * k, .24 * k, 1.84 * k, 2.08 * k), 20, outline=(66, 66, 78), width=10)
    for i in range(5): x = .3 + i * .29; h = (1.35, 1.1, .85, .6, .36)[i]; q.rectangle((x * k, (1.84 - h) * k, (x + .2) * k, 1.84 * k), fill=(206, 210, 236), outline=(60, 60, 74), width=6)


@thing(2.2, 1.8)
def stonegate(im, d, k, _="1"):  # holds the lava back
    _glow(im, k, 1.1, .3, .6, (255, 120, 40), 120); shade(im, (.02 * k, .2 * k, 2.18 * k, 1.78 * k), (116, 98, 92), lambda m: m.rectangle((.08 * k, .28 * k, 2.12 * k, 1.72 * k), fill=255), .55, 1.2, 5); q = ImageDraw.Draw(im)
    for x in (.55, 1.1, 1.65): q.line(_p(k, (x, .32), (x, 1.68)), fill=(66, 54, 52), width=10)
    for y in (.62, 1.32): q.rectangle((.1 * k, y * k, 2.1 * k, (y + .14) * k), fill=IRON, outline=INK, width=5)


def _ice(im, k, pts, seed):
    poly(im, k, ICE, pts, .62, 1.3, 5); r = np.random.default_rng(seed); q = ImageDraw.Draw(im); x0, x1, y0, y1 = min(p[0] for p in pts), max(p[0] for p in pts), min(p[1] for p in pts), max(p[1] for p in pts)
    for i in range(9): x, y = r.uniform(x0 + .15, x1 - .3), r.uniform(y0 + .3, y1 - .4); q.line(_p(k, (x, y), (x + r.uniform(.05, .2), y + r.uniform(.15, .4))), fill=(236, 250, 255), width=int(r.integers(5, 12)))
    for i in range(5): x, y = r.uniform(x0 + .15, x1 - .3), r.uniform(y0 + .3, y1 - .4); q.line(_p(k, (x, y), (x + .16, y + .13), (x + .13, y + .35)), fill=(96, 164, 200), width=6)


@thing(2, 3.9)
def icewall(im, d, k, _="1"): _ice(im, k, [(.04, .5), (.3, .2), (.62, .42), (.95, .06), (1.3, .36), (1.62, .14), (1.96, .5), (1.96, 3.82), (.04, 3.82)], 3)


def _fall(im, k, w, h, frozen):
    """A waterfall coming over a broken edge of rock into its own spray: frozen, or running."""
    r = np.random.default_rng(3); n = 9; top = [(w * i / n, .16 + r.uniform(0, .2) + (.16 if i in (0, n) else 0)) for i in range(n + 1)]; sides = lambda y: (.12 + .07 * math.sin(y * 3.1), w - .12 - .07 * math.sin(y * 2.3 + 1))
    left = [(sides(y)[0], y) for y in np.linspace(h - .3, .4, 7)]; right = [(sides(y)[1], y) for y in np.linspace(.4, h - .3, 7)]; body = [(max(.12, min(w - .12, x)), y) for x, y in top] + right + left
    poly(im, k, (150, 208, 232) if frozen else (104, 186, 220), body, .72, 1.25, 3); q = ImageDraw.Draw(im)
    if frozen:
        for i in range(15): x = .25 + (w - .5) * i / 14; ln = r.uniform(.5, .95) * h; ww = r.uniform(.07, .15); y0 = .3 + r.uniform(0, .2); c = int(r.integers(-18, 24)); poly(im, k, (178 + c, 224 + c // 2, 242), [(x - ww, y0), (x + ww, y0), (x + ww * .7, y0 + ln * .6), (x, min(h - .12, y0 + ln)), (x - ww * .7, y0 + ln * .6)], .72, 1.25, 2); ImageDraw.Draw(im).line(_p(k, (x - ww * .3, y0 + .1), (x - .02, min(h - .3, y0 + ln * .7))), fill=(244, 252, 255), width=8)
    else:
        for i in range(int(w * h * 6)): x, y, ln = r.uniform(.2, w - .2), r.uniform(.3, h - .7), r.uniform(.25, .8); q.line(_p(k, (x, y), (x + r.uniform(-.02, .02), min(h - .3, y + ln))), fill=(232, 248, 255), width=int(r.integers(4, 13)))
    for i in range(n):  # the broken lip it comes over
        x, y = (top[i][0] + top[i + 1][0]) / 2, (top[i][1] + top[i + 1][1]) / 2; z = w / n * r.uniform(.5, .72); c = (228, 240, 248) if frozen else (120, 104, 98); shade(im, ((x - z) * k - 4, (y - .2) * k, (x + z) * k + 4, (y + .16) * k), c, lambda m: m.ellipse(((x - z) * k, (y - .17) * k, (x + z) * k, (y + .11) * k), fill=255), .7, 1.2, 2)
    for i in range(int(w * 9)): x, z = r.uniform(.05, w - .05), r.uniform(.1, .26); y = h - .22 + r.uniform(-.1, .08); _glow(im, k, x, y, z, (244, 251, 255), 90 if frozen else 150)


@thing(3.4, 3.4)
def icefall(im, d, k, arg="0"): _fall(im, k, 3.4, 3.4, arg == "0")


@thing(4.6, 2.5)
def icefallwide(im, d, k, arg="0"): _fall(im, k, 4.6, 2.5, arg == "0")


@thing(1.1, 1)
def flameplate(im, d, k, _="1"):  # where the warm stone goes: a flame cut in the stone
    shade(im, (0, 0, 1.1 * k, 1 * k), (164, 154, 150), lambda m: m.rounded_rectangle((.05 * k, .06 * k, 1.05 * k, .95 * k), 24, fill=255), .7, 1.15); q = ImageDraw.Draw(im); q.rounded_rectangle((.17 * k, .18 * k, .93 * k, .83 * k), 20, outline=(96, 88, 84), width=9)
    for w_, h_, c in ((.2, .5, (222, 104, 44)), (.12, .32, (250, 196, 90))): q.polygon(_p(k, (.55, .74 - h_), (.55 + w_ * .7, .74 - h_ * .5), (.55 + w_, .66), (.55 + w_ * .5, .76), (.55 - w_ * .5, .76), (.55 - w_, .66), (.55 - w_ * .5, .74 - h_ * .4)), fill=c)


@thing(1.1, 1)
def drumplate(im, d, k, _="1"):  # a worn ring where something round used to sit
    shade(im, (.02 * k, .02 * k, 1.08 * k, .98 * k), (96, 88, 88), lambda m: m.ellipse((.07 * k, .06 * k, 1.03 * k, .94 * k), fill=255), .7, 1.1); q = ImageDraw.Draw(im); q.ellipse((.2 * k, .18 * k, .9 * k, .82 * k), outline=(170, 160, 156), width=14)


@thing(1.1, 1.6)
def icespike(im, d, k, _="1"):
    for x, h, w in ((.28, .7, .16), (.8, .9, .17), (.54, 1.4, .22)): poly(im, k, ICE, [(x - w, 1.5), (x - w * .5, 1.5 - h * .6), (x, 1.5 - h), (x + w * .5, 1.5 - h * .55), (x + w, 1.5)], .6, 1.35, 3); ImageDraw.Draw(im).line(_p(k, (x - w * .2, 1.4), (x - .02, 1.6 - h)), fill=(240, 252, 255), width=9)


@thing(2.4, 1.7)
def hotspring(im, d, k, _="1"):
    shade(im, (0, .3 * k, 2.4 * k, 1.68 * k), (214, 232, 240), lambda m: m.ellipse((.05 * k, .36 * k, 2.35 * k, 1.64 * k), fill=255), .75, 1.15); shade(im, (.25 * k, .5 * k, 2.15 * k, 1.5 * k), (74, 190, 196), lambda m: m.ellipse((.3 * k, .54 * k, 2.1 * k, 1.44 * k), fill=255), .7, 1.35, 3)
    for x, y, r in ((.8, .5, .22), (1.3, .3, .28), (1.7, .55, .2), (1.0, .85, .16)): _glow(im, k, x, y, r, (255, 255, 255), 130)


@thing(1, 1)
def crust(im, d, k, _="1"):  # a thin skin of set lava, still bright in the cracks
    shade(im, (0, 0, 1 * k, 1 * k), (74, 60, 58), lambda m: m.polygon(_p(k, (.04, .12), (.5, .02), (.97, .1), (.98, .88), (.55, .98), (.03, .9)), fill=255), .7, 1.2, 3); q = ImageDraw.Draw(im)
    for pts in (((.04, .4), (.35, .48), (.5, .3), (.98, .42)), ((.35, .48), (.42, .97)), ((.5, .3), (.55, .02))): q.line(_p(k, *pts), fill=(240, 104, 34), width=13, joint="curve")


@thing(1.8, 1.9)
def glassrock(im, d, k, col="6a5a90"):  # obsidian: sharp, black, and full of reflections
    c = rgbof(col)
    for pts, s in (([(.1, 1.8), (.25, .9), (.6, .5), (.85, 1.1), (.8, 1.82)], .42), ([(.9, 1.82), (1.0, .8), (1.35, .3), (1.6, .95), (1.72, 1.8)], .5), ([(.5, 1.85), (.62, .8), (.95, .1), (1.2, .9), (1.25, 1.86)], .34)):
        poly(im, k, tuple(v * s for v in c), pts, .5, 1.5, 4); x, y = pts[2]; a, b = pts[1]; q = ImageDraw.Draw(im); q.polygon(_p(k, (a + .05, b + .08), (x, y + .08), (x + .02, y + .5), (a + .12, b + .55)), fill=tuple(int(min(255, v * .7 + 70)) for v in c)); q.line(_p(k, (x, y + .06), (x + .06, pts[0][1] - .3)), fill=(230, 226, 250), width=7)


@thing(1, 2)
def watchlamp(im, d, k, arg="1"):
    lit = arg.endswith("l")
    if lit: _glow(im, k, .5, .75, .46, (255, 214, 120), 190)
    shade(im, (.44 * k, 1.0 * k, .56 * k, 1.9 * k), IRON, lambda m: m.rectangle((.46 * k, 1.05 * k, .54 * k, 1.85 * k), fill=255)); poly(im, k, STONE, [(.26, 1.96), (.34, 1.74), (.66, 1.74), (.74, 1.96)])
    shade(im, (.24 * k, .4 * k, .76 * k, 1.12 * k), (255, 224, 140) if lit else (84, 92, 104), lambda m: m.rounded_rectangle((.29 * k, .48 * k, .71 * k, 1.04 * k), 20, fill=255), .8, 1.2); poly(im, k, BRASS, [(.2, .5), (.36, .26), (.64, .26), (.8, .5)]); poly(im, k, BRASS, [(.24, 1.02), (.76, 1.02), (.7, 1.14), (.3, 1.14)]); q = ImageDraw.Draw(im); q.arc((.4 * k, .06 * k, .6 * k, .32 * k), 180, 360, fill=INK, width=12)
    if lit: q.polygon(_p(k, (.42, .94), (.44, .76), (.5, .58), (.57, .76), (.58, .94)), fill=(255, 150, 50)); q.polygon(_p(k, (.46, .94), (.5, .74), (.54, .94)), fill=(255, 246, 200))


@thing(2.4, 1.9)
def tank(im, d, k, _="1"):
    shade(im, (.03 * k, .2 * k, 2.37 * k, 1.88 * k), (140, 132, 128), lambda m: m.rectangle((.08 * k, .42 * k, 2.32 * k, 1.82 * k), fill=255), .55, 1.2); q = ImageDraw.Draw(im)
    for y in (.8, 1.16, 1.5): q.line(_p(k, (.1, y), (2.3, y)), fill=(86, 80, 80), width=8)
    for x, y in ((.6, .98), (1.3, .98), (1.95, .98), (.9, 1.33), (1.65, 1.33), (.5, 1.66), (1.25, 1.66), (1.9, 1.66)): q.line(_p(k, (x, y - .17), (x, y + .17)), fill=(86, 80, 80), width=8)
    shade(im, (0, .15 * k, 2.4 * k, .62 * k), (176, 168, 162), lambda m: m.rectangle((.03 * k, .2 * k, 2.37 * k, .56 * k), fill=255), .85, 1.1); ImageDraw.Draw(im).rectangle((.2 * k, .28 * k, 2.2 * k, .48 * k), fill=(38, 58, 70))


@thing(1.6, 1.8)
def pump(im, d, k, _="1"):
    shade(im, (.3 * k, 1.3 * k, 1.2 * k, 1.78 * k), STONE, lambda m: m.rounded_rectangle((.34 * k, 1.38 * k, 1.16 * k, 1.74 * k), 20, fill=255)); shade(im, (.5 * k, .4 * k, 1 * k, 1.5 * k), (58, 116, 168), lambda m: m.rounded_rectangle((.55 * k, .46 * k, .95 * k, 1.46 * k), 26, fill=255), .5, 1.35); q = ImageDraw.Draw(im)
    for w, c in ((.17, INK), (.11, COPPER)): q.line(_p(k, (.9, .82), (1.28, .74), (1.44, .92)), fill=c, width=int(w * k), joint="curve")
    for w, c in ((.13, INK), (.08, BRASS)): q.line(_p(k, (.75, .4), (.16, .14)), fill=c, width=int(w * k)); q.line(_p(k, (.75, .3), (.75, .6)), fill=c, width=int(w * k))
    shade(im, (.05 * k, .03 * k, .3 * k, .28 * k), (196, 62, 48), lambda m: m.ellipse((.08 * k, .06 * k, .26 * k, .24 * k), fill=255))


@thing(5.2, 4.7)
def grumbridge(im, d, k, _="1"):  # Grumblecrust from above, fast asleep across the gap: his shell is the bridge
    G = (92, 96, 92)
    for x, y in ((.75, 1.3), (4.45, 1.3), (.75, 3.4), (4.45, 3.4)): shade(im, ((x - .5) * k, (y - .42) * k, (x + .5) * k, (y + .42) * k), (118, 104, 84), lambda m: m.ellipse(((x - .45) * k, (y - .36) * k, (x + .45) * k, (y + .36) * k), fill=255))
    shade(im, (1.95 * k, 3.7 * k, 3.25 * k, 4.7 * k), (130, 114, 90), lambda m: m.ellipse((2.02 * k, 3.72 * k, 3.18 * k, 4.62 * k), fill=255)); [poly(im, k, (70, 66, 64), [(x, 3.98), (x + s_ * .3, 4.12), (x + s_ * .42, 4.42), (x + s_ * .22, 4.24), (x + .02, 4.16)], .7, 1.2, 4) for x, s_ in ((2.12, -1), (3.08, 1))]; q = ImageDraw.Draw(im); [q.arc((x * k, 4.16 * k, (x + .24) * k, 4.34 * k), 10, 170, fill=INK, width=12) for x in (2.2, 2.76)]
    shade(im, (.6 * k, .05 * k, 4.6 * k, 4.15 * k), G, lambda m: m.ellipse((.68 * k, .1 * k, 4.52 * k, 4.08 * k), fill=255), .5, 1.35, 6); q = ImageDraw.Draw(im); s = .5
    for i in range(-3, 4):
        for j in range(-3, 4):
            x, y = 2.6 + i * s * 1.5, 2.1 + (j + (i % 2) * .5) * s * 1.732
            if ((x - 2.6) / 1.62) ** 2 + ((y - 2.1) / 1.68) ** 2 > 1: continue
            v = 1 + .1 * math.sin(i * 7 + j * 3); poly(im, k, tuple(c * v * 1.12 for c in G), [(x + math.cos(a * math.pi / 3) * s * .92, y + math.sin(a * math.pi / 3) * s * .92) for a in range(6)], .75, 1.2, 4)
    for x, y in ((1.05, 2.8), (1.4, 3.3), (4.0, 2.9), (3.6, 3.5), (1.2, 1.0)): shade(im, ((x - .25) * k, (y - .14) * k, (x + .25) * k, (y + .14) * k), (112, 144, 74), lambda m: m.ellipse(((x - .22) * k, (y - .11) * k, (x + .22) * k, (y + .11) * k), fill=255), .7, 1.2, 2)


@thing(1.6, 1.5)
def herring(im, d, k, _="1"):  # jars of pickled herring
    for x, y in ((.4, .62), (.85, .55), (1.25, .64), (.6, 1.1), (1.08, 1.14)):
        shade(im, ((x - .22) * k, (y - .32) * k, (x + .22) * k, (y + .34) * k), (166, 206, 206), lambda m: m.rounded_rectangle(((x - .18) * k, (y - .22) * k, (x + .18) * k, (y + .3) * k), 26, fill=255), .7, 1.25, 3); q = ImageDraw.Draw(im); q.rectangle(((x - .16) * k, (y - .32) * k, (x + .16) * k, (y - .2) * k), fill=(204, 74, 58), outline=INK, width=4); q.ellipse(((x - .13) * k, (y - .04) * k, (x + .06) * k, (y + .09) * k), fill=(112, 130, 160)); q.polygon(_p(k, (x + .04, y + .02), (x + .14, y - .06), (x + .14, y + .1)), fill=(112, 130, 160))


@thing(2, 2.7)
def watchbell(im, d, k, arg="0"):  # "1": with its new rope
    for x in (.12, 1.7): shade(im, (x * k, .2 * k, (x + .2) * k, 2.68 * k), WOOD, lambda m: m.rectangle(((x + .02) * k, .26 * k, (x + .16) * k, 2.62 * k), fill=255))
    shade(im, (0, .1 * k, 2 * k, .4 * k), WOOD, lambda m: m.rounded_rectangle((.04 * k, .14 * k, 1.96 * k, .34 * k), 14, fill=255)); q = ImageDraw.Draw(im); q.line(_p(k, (1, .34), (1, .52)), fill=INK, width=26)
    if arg == "1": _glow(im, k, 1, 1.1, .75, (255, 220, 130), 110)
    pts = [(.78, .56), (1.22, .56), (1.34, .8), (1.42, 1.32), (1.6, 1.62), (.4, 1.62), (.58, 1.32), (.66, .8)]; poly(im, k, (108, 150, 116) if arg == "0" else (190, 150, 74), pts, .5, 1.4, 5); q = ImageDraw.Draw(im); q.line(_p(k, (.56, 1.4), (1.44, 1.4)), fill=(60, 88, 70), width=9); q.ellipse((.88 * k, 1.56 * k, 1.12 * k, 1.8 * k), fill=(74, 70, 66), outline=INK, width=4)
    end = 2.5 if arg == "1" else 1.98; q.line(_p(k, (1, 1.78), (1.02, end)), fill=(220, 194, 140), width=22)
    if arg == "1": q.ellipse((.93 * k, 2.42 * k, 1.11 * k, 2.6 * k), fill=(196, 62, 48), outline=INK, width=4)
    else: q.line(_p(k, (1.01, 1.9), (1.02, 2.0)), fill=(30, 26, 24), width=24)


@thing(3, 3.6)
def steamlift(im, d, k, _="1"):  # a basket on a rail over a steam pipe
    for w, c in ((.42, INK), (.32, COPPER)): im_d = ImageDraw.Draw(im); im_d.line(_p(k, (2.45, .05), (2.45, 3.3)), fill=c, width=int(w * k))
    ImageDraw.Draw(im).line(_p(k, (2.37, .08), (2.37, 3.2)), fill=(236, 168, 120), width=14)
    for y in (.5, 1.6, 2.7): shade(im, (2.18 * k, y * k, 2.72 * k, (y + .18) * k), BRASS, lambda m: m.rectangle((2.21 * k, (y + .02) * k, 2.69 * k, (y + .15) * k), fill=255))
    q = ImageDraw.Draw(im); [q.line(_p(k, (x, .05), (x, 2.1)), fill=(210, 184, 130), width=14) for x in (.5, 1.7)]
    shade(im, (.12 * k, 1.9 * k, 2.1 * k, 3.4 * k), (176, 126, 74), lambda m: m.polygon(_p(k, (.18, 2.0), (2.02, 2.0), (1.86, 3.34), (.34, 3.34)), fill=255), .6, 1.2); q = ImageDraw.Draw(im)
    for y in (2.3, 2.6, 2.9, 3.15): q.line(_p(k, (.26, y), (1.96, y)), fill=(120, 82, 46), width=9)
    for x in range(8): a = .34 + x * .21; q.line(_p(k, (a, 2.05), (a + (.9 - a) * .1, 3.3)), fill=(134, 92, 52), width=7)
    shade(im, (.06 * k, 1.84 * k, 2.14 * k, 2.12 * k), (206, 158, 98), lambda m: m.rounded_rectangle((.1 * k, 1.9 * k, 2.1 * k, 2.06 * k), 18, fill=255)); shade(im, (2.7 * k, 1.1 * k, 3 * k, 1.45 * k), (196, 62, 48), lambda m: m.ellipse((2.72 * k, 1.14 * k, 2.96 * k, 1.38 * k), fill=255))


# ---------------------------------------------------------------- flat on the ground, and bright
def _blades(im, k, c, n, w, h, seed, tip=None):
    r = np.random.default_rng(seed); q = ImageDraw.Draw(im)
    for i in range(n):
        x = w * (.2 + .6 * i / max(1, n - 1)); l = r.uniform(-.22, .22) + (x / w - .5) * .3; u = h * r.uniform(.55, .9); col = tuple(int(min(255, v * r.uniform(.75, 1.2))) for v in c); q.line(_p(k, (x, h * .94), (x + l * .4, h * .94 - u * .55), (x + l, h * .94 - u)), fill=col, width=int(k * .05), joint="curve")
        if tip: z = .06; q.ellipse(((x + l - z) * k, (h * .94 - u - z) * k, (x + l + z) * k, (h * .94 - u + z) * k), fill=tip)


@thing(1, .7)
def tuft(im, d, k, col="8cc850"): _blades(im, k, rgbof(col), 9, 1, .7, sum(rgbof(col)))


@thing(1, .7)
def buttercups(im, d, k, _="1"): _blades(im, k, (96, 160, 60), 7, 1, .7, 6, (255, 220, 60))


@thing(1.1, .6)
def pebbles(im, d, k, col="c8a890"):
    c = rgbof(col); r = np.random.default_rng(sum(c))
    for i in range(5): x, y, z = r.uniform(.2, .9), r.uniform(.15, .45), r.uniform(.05, .13); shade(im, ((x - z) * k - 4, (y - z) * k - 4, (x + z) * k + 4, (y + z) * k + 4), tuple(v * r.uniform(.8, 1.1) for v in c), lambda m: m.ellipse(((x - z) * k, (y - z * .7) * k, (x + z) * k, (y + z * .7) * k), fill=255), .7, 1.2, 2)


@thing(1.1, 1.3)
def lupins(im, d, k, col="9a5ad0"):  # tall spikes of flowers, wide at the bottom and pointed at the top
    c = rgbof(col); r = np.random.default_rng(sum(c)); q = ImageDraw.Draw(im)
    for x0 in (.25, .8, .52): [q.line(_p(k, (x0, 1.2), (x0 + dx, .95 + abs(dx) * .3)), fill=(92, 150, 84), width=int(.06 * k)) for dx in (-.24, -.12, .12, .24)]
    for x, h in ((.25, .7), (.82, .8), (.53, 1.05)):
        q.line(_p(k, (x, 1.2), (x, 1.2 - h)), fill=(84, 140, 76), width=int(.04 * k)); n = int(h / .085)
        for j in range(n):
            y = 1.12 - h + j * .085 - .02; w = .03 + .1 * (j / n) ** .8
            for s in (-1, 0, 1): z = .045 + .012 * (j / n); v = .8 + .35 * r.random() + (.2 if s < 0 else 0); q.ellipse(((x + s * w - z) * k, (y - z) * k, (x + s * w + z) * k, (y + z) * k), fill=tuple(int(min(255, a * v)) for a in c))


@thing(1.1, .6)
def snowtuft(im, d, k, _="1"):
    for x, y, z in ((.35, .38, .2), (.7, .34, .26), (.55, .42, .2)): shade(im, ((x - z) * k, (y - z) * k, (x + z) * k, (y + z) * k), (238, 248, 255), lambda m: m.ellipse(((x - z) * k, (y - z * .6) * k, (x + z) * k, (y + z * .6) * k), fill=255), .86, 1.05, 1)


@thing(.8, .5)
def glasschip(im, d, k, _="1"):
    for a in ([(.1, .4), (.3, .1), (.42, .42)], [(.45, .42), (.6, .2), (.72, .4)]): poly(im, k, (58, 50, 74), a, .6, 1.5, 3); ImageDraw.Draw(im).line(_p(k, a[0], a[1]), fill=(240, 236, 255), width=6)


@thing(1.6, 1.5)
def mossrock(im, d, k, _="1"):
    shade(im, (.05 * k, .3 * k, 1.55 * k, 1.45 * k), (132, 128, 122), lambda m: m.polygon(_p(k, (.1, 1.38), (.16, .8), (.5, .42), (1.05, .36), (1.44, .78), (1.5, 1.38)), fill=255), .5, 1.25)
    shade(im, (.08 * k, .24 * k, 1.5 * k, 1.0 * k), (142, 206, 74), lambda m: m.polygon(_p(k, (.13, .92), (.18, .74), (.5, .36), (1.05, .3), (1.44, .7), (1.47, .95), (1.2, .78), (1.02, .98), (.75, .74), (.5, .96), (.32, .78)), fill=255), .7, 1.25, 3)


@thing(1.6, 1.5)
def bandrock(im, d, k, _="1"):
    out = _p(k, (.08, 1.4), (.2, .7), (.62, .22), (1.1, .3), (1.46, .85), (1.52, 1.4)); shade(im, (0, .15 * k, 1.6 * k, 1.46 * k), (246, 170, 150), lambda m: m.polygon(out, fill=255), .75, 1.15, 5); q = ImageDraw.Draw(im)
    for y, c in ((.62, (250, 214, 120)), (.86, (252, 236, 200)), (1.08, (158, 206, 156)), (1.28, (224, 122, 102))): x0, x1 = .24 - (y - .6) * .16, 1.3 + (y - .6) * .26; q.line(_p(k, (x0, y + .05), ((x0 + x1) / 2, y - .06), (x1, y + .06)), fill=c, width=int(.1 * k), joint="curve")


@thing(1.6, 2.9)
def ukgeyser(im, d, k, _="1"):  # a geyser, grumbling: a knobbly cup of pale stone, and water leaping out of it
    for i in range(13): a = i * .483; x, y = .8 + math.cos(a) * .58, 2.1 + math.sin(a) * .5; shade(im, ((x - .2) * k, (y - .18) * k, (x + .2) * k, (y + .18) * k), (240, 222, 188) if i % 2 else (250, 200, 120), lambda m: m.ellipse(((x - .17) * k, (y - .14) * k, (x + .17) * k, (y + .14) * k), fill=255), .75, 1.12, 3)
    shade(im, (.28 * k, 1.64 * k, 1.32 * k, 2.56 * k), (70, 196, 214), lambda m: m.ellipse((.3 * k, 1.67 * k, 1.3 * k, 2.53 * k), fill=255), .65, 1.4, 3); q = ImageDraw.Draw(im)
    for s_, w_, h_ in ((-1, .34, 1.0), (1, .34, 1.0), (-1, .17, 1.5), (1, .17, 1.5)): q.line([((.8 + s_ * w_ * t) * k, (2.05 - h_ * 4 * t * (1 - t) * .9) * k) for t in np.linspace(0, 1, 14)], fill=(238, 251, 255, 235), width=int(.075 * k), joint="curve")
    q.line(_p(k, (.8, 2.1), (.8, .45)), fill=(246, 253, 255, 240), width=int(.13 * k)); r = np.random.default_rng(2)
    for i in range(30): x, y, z = .8 + r.normal(0, .2), r.uniform(.25, 1.9), r.uniform(.02, .05); q.ellipse(((x - z) * k, (y - z) * k, (x + z) * k, (y + z) * k), fill=(255, 255, 255, 235))
    for x, y, z in ((.62, .5, .24), (1.0, .42, .26), (.8, .24, .2)): _glow(im, k, x, y, z, (255, 255, 255), 110)


@thing(1.6, 3)
def watchflag(im, d, k, arg="1"):  # one of the watchers' three flags: 1 red, 2 yellow, 3 blue;  "l": flying
    c = ((222, 62, 54), (246, 196, 48), (56, 120, 206))[int(arg[0]) - 1]; up = arg.endswith("l"); poly(im, k, STONE, [(.2, 2.95), (.3, 2.62), (.72, 2.62), (.82, 2.95)]); shade(im, (.42 * k, .1 * k, .62 * k, 2.8 * k), (226, 214, 196), lambda m: m.rectangle((.46 * k, .16 * k, .57 * k, 2.72 * k), fill=255)); shade(im, (.36 * k, .0, .68 * k, .28 * k), BRASS, lambda m: m.ellipse((.41 * k, .04 * k, .62 * k, .24 * k), fill=255), line=3)
    if up: poly(im, k, c, [(.58, .3), (.9, .22), (1.2, .36), (1.55, .26), (1.5, .74), (1.55, 1.12), (1.2, 1.2), (.9, 1.06), (.58, 1.16)], .72, 1.22); q = ImageDraw.Draw(im); q.ellipse((.86 * k, .5 * k, 1.22 * k, .86 * k), fill=(255, 250, 236)); q.pieslice((.92 * k, .56 * k, 1.16 * k, .84 * k), 0, 180, fill=c); q.rectangle((1.0 * k, .46 * k, 1.08 * k, .6 * k), fill=(255, 250, 236))
    else: shade(im, (.26 * k, 2.1 * k, .8 * k, 2.66 * k), c, lambda m: m.rounded_rectangle((.3 * k, 2.16 * k, .76 * k, 2.6 * k), 34, fill=255), .7, 1.15)


@thing(3, 2)
def snowstair(im, d, k, col="c4d4e0"):  # broad stone steps
    c = rgbof(col); n = 5
    for i in range(n): y = .06 + i * .38; w = .04 * (n - i); poly(im, k, tuple(v * (.86 + .05 * i) for v in c), [(w, y), (3 - w, y), (3 - w + .03, y + .24), (w - .03, y + .24)], .92, 1.1, 3); poly(im, k, tuple(v * .58 for v in c), [(w - .03, y + .24), (3 - w + .03, y + .24), (3 - w + .03, y + .37), (w - .03, y + .37)], .8, 1.1, 3)


@thing(2.6, 5.4)
def cliffstair(im, d, k, _="1"):  # steps cut in the black cliff, worn in the middle, with moss at the sides
    n = 13; r = np.random.default_rng(4)
    for i in range(n):
        y = .08 + i * .4; x0, x1 = .42 - i * .02 + r.uniform(-.05, .05), 2.18 + i * .02 + r.uniform(-.05, .05); v = 112 + i * 3; poly(im, k, (v + 16, v + 10, v), [(x0, y), (1.3, y + .05), (x1, y), (x1 + .02, y + .24), (1.3, y + .29), (x0 - .02, y + .24)], .85, 1.15, 3); poly(im, k, (58, 54, 54), [(x0 - .02, y + .24), (1.3, y + .29), (x1 + .02, y + .24), (x1 + .02, y + .39), (1.3, y + .43), (x0 - .02, y + .39)], .8, 1.1, 3)
    for i in range(26): s_ = -1 if i % 2 else 1; x, y, z = 1.3 + s_ * r.uniform(.9, 1.12), r.uniform(.2, 5.2), r.uniform(.06, .16); shade(im, ((x - z) * k - 3, (y - z) * k - 3, (x + z) * k + 3, (y + z) * k + 3), (122, 178, 74), lambda m: m.ellipse(((x - z) * k, (y - z * .6) * k, (x + z) * k, (y + z * .6) * k), fill=255), .7, 1.2, 2)


@thing(3, 2.2)
def farhill(im, d, k, _="1"):  # a striped hill, a long way off
    out = [(0, 2.15), (.5, 1.3), (1.05, .5), (1.4, .12), (1.8, .42), (2.4, 1.2), (3, 2.15)]; poly(im, k, (244, 160, 146), out, .8, 1.15, 4); q = ImageDraw.Draw(im)
    for y, c in ((.62, (250, 214, 126)), (.98, (252, 236, 204)), (1.34, (158, 206, 158)), (1.7, (224, 126, 106)), (2.0, (250, 206, 120))): f = (y - .12) / 2.03; x0, x1 = 1.4 - 1.34 * f, 1.4 + 1.54 * f; q.line(_p(k, (x0, y + .06), ((x0 + x1) / 2, y - .08), (x1, y + .07)), fill=c, width=int(.16 * k), joint="curve")


@thing(3.2, 2.6)
def snowpeak(im, d, k, _="1"):  # a snowy top, a long way up
    poly(im, k, (120, 150, 178), [(0, 2.55), (.7, 1.2), (1.25, .5), (1.55, .1), (2.0, .7), (2.5, 1.4), (3.2, 2.55)], .7, 1.2, 4); poly(im, k, (244, 250, 255), [(.62, 1.35), (1.25, .5), (1.55, .1), (2.0, .7), (2.55, 1.5), (2.2, 1.36), (1.95, 1.7), (1.6, 1.3), (1.25, 1.72), (.95, 1.25)], .9, 1.05, 3)
