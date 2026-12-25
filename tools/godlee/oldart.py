"""Things for the older places (tools/godlee/oldplaces.py lays them out): furniture, trees of every land, rocks, ship's gear, ruins.
Drawn like the rest of the city kit, and used the same way: made/bed:4a78a8, made/snowpine:2, made/bookcase3:jars.

See them: <venv>/python tools/godlee/oldart.py sheet.jpg [name ...]"""
import math
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
import cityart as A
from cityart import thing, shade, rgbof, INK, CLOTH, _dabs, ontop

WOOD, DARK, STONE, IRON, BRASS = (164, 112, 66), (112, 74, 46), (150, 142, 132), (84, 88, 96), (206, 162, 76)


def pen(im, k):
    """Short names for the three shapes everything is made of, in tiles: box, oval and outline, each lit from the top left."""
    def go(pts, c, f, dark, lite, line): xs, ys = [p[0] * k for p in pts], [p[1] * k for p in pts]; shade(im, (min(xs) - 6, min(ys) - 6, max(xs) + 6, max(ys) + 6), c, f, dark, lite, line)
    b = lambda x0, y0, x1, y1, c, r=.04, dark=.6, lite=1.22, line=4: go([(x0, y0), (x1, y1)], c, lambda m: m.rounded_rectangle((x0 * k, y0 * k, x1 * k, y1 * k), int(r * k), fill=255), dark, lite, line)
    o = lambda x0, y0, x1, y1, c, dark=.6, lite=1.25, line=4: go([(x0, y0), (x1, y1)], c, lambda m: m.ellipse((x0 * k, y0 * k, x1 * k, y1 * k), fill=255), dark, lite, line)
    p = lambda pts, c, dark=.6, lite=1.22, line=4: go(pts, c, lambda m: m.polygon([(x * k, y * k) for x, y in pts], fill=255), dark, lite, line)
    return b, o, p


def line(d, k, pts, c, w=.03): d.line([(x * k, y * k) for x, y in pts], fill=c, width=max(1, int(w * k)), joint="curve")
def glowing(im, k, x, y, r, c=(255, 196, 96), a=120):
    g = Image.new("RGBA", im.size, c + (0,)); ImageDraw.Draw(g).ellipse(((x - r) * k, (y - r) * k, (x + r) * k, (y + r) * k), fill=c + (a,)); im.alpha_composite(g.filter(ImageFilter.GaussianBlur(r * k * .35)))
def flame(d, k, x, y, h):
    for q, c in ((1, (236, 104, 40)), (.72, (250, 164, 56)), (.42, (255, 232, 140))): d.polygon([((x + dx * h * q) * k, (y - dy * h * q) * k) for dx, dy in ((-.34, .05), (-.36, .34), (-.16, .62), (-.12, .44), (.02, 1), (.16, .52), (.24, .66), (.36, .3), (.32, .05), (0, 0))], fill=c)


def teapot(im, d, k, x, y, w, c):  # a teapot w tiles wide, standing on y; says how wide it is
    b, o, p = pen(im, k); h = w * .62; d.arc(((x + .7 * w) * k, (y - h * .85) * k, (x + 1.0 * w) * k, (y - h * .2) * k), -100, 110, fill=INK, width=max(4, int(w * .09 * k)))
    p([(x + .26 * w, y - h * .3), (x + .02 * w, y - h * .86), (x + .1 * w, y - h * .92), (x + .34 * w, y - h * .6)], c, line=3); o(x + .18 * w, y - h * .84, x + .84 * w, y, c, line=3); b(x + .34 * w, y - h * .9, x + .68 * w, y - h * .78, A.dim3(c, .8), .02, .7, 1.2, 2); o(x + .46 * w, y - h * 1.06, x + .56 * w, y - h * .88, (240, 214, 130), .8, 1.2, 2); o(x + .3 * w, y - h * .62, x + .44 * w, y - h * .4, A.dim3(c, 1.35), 1, 1, 0); return w


# ---------------------------------------------------------------- in the house
def _bookcase(n):
    def draw(im, d, k, what="books"):
        b, o, p = pen(im, k); r = np.random.default_rng(n * 7 + len(what)); c = DARK if what not in ("grey", "drowned") else (104, 100, 98); b(.03, .1, n - .03, 1.98, c, .03, .7, 1.15); d.rectangle((.12 * k, .22 * k, (n - .12) * k, 1.86 * k), fill=A.dim3(c, .42))
        for s in range(3):
            y = .74 + s * .54; x = .16
            while x < n - .2:
                if what == "teapots": x += teapot(im, d, k, x, y, r.uniform(.4, .52), CLOTH[int(r.integers(len(CLOTH)))]) + .05; x += 9 * (x > n - .62); continue
                kind = what if what != "mixed" else ("books", "jars", "pots", "cloth")[int(r.integers(4))]
                if kind in ("books", "grey", "drowned"):
                    w = r.uniform(.07, .13); h = r.uniform(.28, .42)
                    if r.random() < .12: x += .12; continue
                    col = [(166, 62, 52), (62, 98, 140), (76, 122, 82), (196, 152, 70), (120, 76, 120), (214, 200, 170)][int(r.integers(6))]
                    if kind == "grey": col = tuple(int(sum(col) / 3 * .5 + 62) for _ in col)
                    if kind == "drowned": col = tuple(int(v * .5 + q) for v, q in zip(col, (20, 60, 66)))
                    if x + w < n - .12: d.rectangle((x * k, (y - h) * k, (x + w) * k, y * k), fill=col, outline=A.dim3(col, .55), width=4); d.line(((x + w * .2) * k, (y - h * .75) * k, (x + w * .8) * k, (y - h * .75) * k), fill=A.dim3(col, 1.35), width=5)
                    x += w
                else:
                    w = r.uniform(.24, .34)
                    if x + w > n - .12: break
                    if kind == "jars": col = [(150, 186, 120), (206, 120, 70), (120, 170, 190), (226, 190, 90)][int(r.integers(4))]; b(x, y - .3, x + w - .05, y, col, .05, .6, 1.35, 2); b(x + .02, y - .36, x + w - .07, y - .27, (214, 196, 150), .02, .7, 1.1, 2)
                    elif kind == "pots": o(x, y - .28, x + w - .02, y + .01, [(176, 96, 62), (96, 110, 130), (196, 176, 140)][int(r.integers(3))], .55, 1.3, 2); b(x + .06, y - .33, x + w - .08, y - .24, (90, 60, 46), .02, .7, 1.2, 2)
                    elif kind == "shells": p([(x, y - .02), (x + .03, y - .2), (x + w / 2, y - .28), (x + w - .06, y - .2), (x + w - .03, y - .02)], [(238, 206, 190), (232, 226, 210), (206, 170, 190)][int(r.integers(3))], .75, 1.15, 2)
                    else: q = CLOTH[int(r.integers(7))]; b(x, y - .14, x + w, y, q, .03, .7, 1.2, 2); b(x + .02, y - .26, x + w - .02, y - .13, CLOTH[int(r.integers(7))], .03, .7, 1.2, 2)
                    x += w + .03
            b(.08, y, n - .08, y + .09, c, .01, .8, 1.2, 2)
        b(0, .04, n, .18, c, .03, .8, 1.3)
        if what == "drowned": [line(d, k, [(x + math.sin(i * 1.1 + x * 9) * .05, 1.98 - i * .12) for i in range(int(r.integers(4, 11)))], (58, 128, 92), .05) for x in r.uniform(.05, n - .05, 5 * n)]
    return draw
for _n in (1, 2, 3): A.MADE[f"bookcase{_n}"] = (_n, 2.02, _bookcase(_n))


@thing(1.2, 2.15)
def bed(im, d, k, col="4a78a8"):  # a bed with a patchwork quilt, its foot towards us
    c = rgbof(col); b, o, p = pen(im, k); b(.04, .05, 1.16, .8, DARK, .12); b(.12, .35, 1.08, 1.98, (236, 230, 216), .08); b(.24, .42, .96, .82, (250, 246, 236), .14, .85, 1.05); b(.08, .82, 1.12, 1.96, c, .08, .62, 1.2)
    for i in range(4):
        for j in range(4):
            if (i + j) % 2: q = [A.dim3(c, 1.25), (232, 214, 170), A.dim3(c, .75), (206, 120, 96)][(i * 2 + j) % 4]; d.rectangle(((.12 + i * .245) * k, (.94 + j * .235) * k, (.35 + i * .245) * k, (1.16 + j * .235) * k), fill=tuple(min(255, v) for v in q)); d.rectangle(((.12 + i * .245) * k, (.94 + j * .235) * k, (.35 + i * .245) * k, (1.16 + j * .235) * k), outline=A.dim3(c, .6), width=2)
    b(.06, .78, 1.14, .94, (246, 240, 226), .06, .8, 1.05, 3); b(.03, 1.86, 1.17, 2.12, DARK, .05)


@thing(1.25, 1.3)
def cot(im, d, k, _="1"):  # Lochlann's cot, with a knitted blanket and a cloth moon over it
    b, o, p = pen(im, k); b(.1, .5, 1.15, 1.1, (246, 238, 222), .06); b(.18, .62, 1.08, 1.02, (150, 190, 214), .1, .75, 1.2); o(.24, .52, .58, .76, (250, 248, 240), .85, 1.05, 3)
    for i in range(8): b(.1 + i * .145, .74, .16 + i * .145, 1.2, (196, 146, 92), .02, .7, 1.2, 2)
    b(.04, .68, 1.21, .78, (206, 156, 100), .04); b(.04, 1.14, 1.21, 1.26, (206, 156, 100), .04); line(d, k, [(.2, .66), (.2, .1), (.62, .06), (.7, .16)], DARK, .05); d.pieslice((.58 * k, .14 * k, .84 * k, .4 * k), 60, 300, fill=(248, 212, 110), outline=INK[:3], width=3)


@thing(1.5, 1.6)
def armchair(im, d, k, col="2f6a50"):  # a big soft chair, much sat in
    c = rgbof(col); b, o, p = pen(im, k); b(.2, .08, 1.3, 1.1, c, .3); b(.3, .7, 1.2, 1.3, A.dim3(c, 1.12), .12); b(.04, .58, .4, 1.44, c, .16); b(1.1, .58, 1.46, 1.44, c, .16); b(.34, 1.16, 1.16, 1.46, A.dim3(c, .85), .06); [b(x, 1.42, x + .12, 1.56, DARK, .02, .7, 1.2, 2) for x in (.12, 1.26)]
    [d.ellipse(((x - .025) * k, (y - .025) * k, (x + .025) * k, (y + .025) * k), fill=A.dim3(c, .5)) for x, y in ((.55, .35), (.75, .3), (.95, .35), (.65, .55), (.85, .55))]; b(.5, .55, .98, .9, (226, 176, 84), .1, .75, 1.2, 3)


@thing(1.7, 2.2)
def hearth(im, d, k, col="968e84"):  # a stone fireplace with a good fire in it, and things on its shelf
    c = rgbof(col); b, o, p = pen(im, k); r = np.random.default_rng(5); b(.3, .02, 1.4, .8, A.dim3(c, .92), .03); b(.08, .62, 1.62, 2.12, c, .05)
    for y in range(6): [d.arc(((.1 + x * .3 + y % 2 * .15) * k, (.7 + y * .235) * k, (.38 + x * .3 + y % 2 * .15) * k, (.92 + y * .235) * k), 20, 160, fill=A.dim3(c, .62), width=5) for x in range(5)]
    d.pieslice((.38 * k, .98 * k, 1.32 * k, 1.9 * k), 180, 360, fill=(36, 24, 22)); d.rectangle((.38 * k, 1.42 * k, 1.32 * k, 2.06 * k), fill=(36, 24, 22)); glowing(im, k, .85, 1.8, .42, (255, 140, 50), 170); d = ImageDraw.Draw(im)
    for x0, x1 in ((.48, 1.06), (.66, 1.22)): line(d, k, [(x0, 1.98), (x1, 1.9)], (96, 60, 38), .1)
    for x, h in ((.68, .42), (.88, .62), (1.05, .4)): flame(d, k, x, 1.96, h)
    b(0, .56, 1.7, .74, DARK, .02); ontop(im, k, .35, .57, "jar"); ontop(im, k, .85, .57, "clock"); ontop(im, k, 1.32, .57, "mug"); b(.2, 2.04, 1.5, 2.18, A.dim3(c, .8), .03)


@thing(1.5, 2.0)
def forge(im, d, k, _="1"):  # a brick forge, white hot
    b, o, p = pen(im, k); p([(.45, .02), (1.05, .02), (1.4, .85), (.1, .85)], (120, 66, 52)); b(.06, .8, 1.44, 1.94, (152, 78, 58), .03)
    for y in range(5): [d.rectangle(((.08 + x * .28 + y % 2 * .14) * k, (.84 + y * .22) * k, (.33 + x * .28 + y % 2 * .14) * k, (1.02 + y * .22) * k), outline=(104, 50, 40), width=4) for x in range(-0, 5) if .33 + x * .28 + y % 2 * .14 < 1.44]
    d.rectangle((.26 * k, 1.0 * k, 1.24 * k, 1.6 * k), fill=(40, 22, 20)); glowing(im, k, .75, 1.42, .4, (255, 150, 60), 220); d = ImageDraw.Draw(im); [flame(d, k, x, 1.58, h) for x, h in ((.5, .34), (.76, .5), (1.0, .36))]; b(0, 1.58, 1.5, 1.72, IRON, .02)


@thing(1.4, 1.2)
def firepit(im, d, k, _="1"):  # a ring of stones with a fire in it
    b, o, p = pen(im, k); glowing(im, k, .7, .8, .5, (255, 170, 80), 90); r = np.random.default_rng(3)
    for i in range(11): a = i / 11 * 6.283 - 1.5; x, y = .7 + math.cos(a) * .5, .84 + math.sin(a) * .24; o(x - .14, y - .1, x + .14, y + .1, A.dim3(STONE, r.uniform(.8, 1.1)), .55, 1.2, 3) if math.sin(a) < .2 else None
    d = ImageDraw.Draw(im); [line(d, k, [(a, .94), (c, .76)], (92, 58, 38), .1) for a, c in ((.42, .9), (.98, .52))]; [flame(d, k, x, .92, h) for x, h in ((.52, .42), (.72, .7), (.9, .44))]
    for i in range(11):
        a = i / 11 * 6.283 - 1.5; x, y = .7 + math.cos(a) * .5, .84 + math.sin(a) * .24
        if math.sin(a) >= .2: o(x - .15, y - .11, x + .15, y + .11, A.dim3(STONE, r.uniform(.8, 1.1)), .55, 1.2, 3)


@thing(.95, 1.15)
def barrel(im, d, k, what="wood"):  # wood, water, apples, fish
    b, o, p = pen(im, k); p([(.14, .22), (.81, .22), (.9, .66), (.8, 1.08), (.15, 1.08), (.05, .66)], (160, 106, 62), .5, 1.25); [d.line((x * k, .26 * k, (x + (x - .475) * .12) * k, 1.06 * k), fill=(108, 68, 40), width=4) for x in (.26, .4, .55, .7)]
    for y in (.4, .86): b(.07, y, .88, y + .07, IRON, .02, .6, 1.3, 2)
    c = {"wood": (182, 128, 78), "water": (92, 152, 186), "apples": (70, 40, 28), "fish": (150, 176, 190)}[what]; o(.12, .1, .83, .34, (120, 78, 48)); o(.17, .13, .78, .31, c, .8, 1.1, 2)
    if what == "apples": [o(x - .09, y - .09, x + .09, y + .09, c, .6, 1.3, 2) for x, y, c in ((.3, .2, (204, 60, 48)), (.48, .15, (150, 184, 74)), (.64, .2, (206, 66, 50)), (.4, .25, (214, 84, 56)), (.56, .26, (200, 52, 44)))]
    if what == "fish": [o(x, y, x + .3, y + .1, (190, 206, 214), .6, 1.3, 2) for x, y in ((.2, .13), (.42, .17), (.28, .21))]


@thing(1.05, 1.1)
def crate(im, d, k, what="shut"):  # a wooden box: shut, straw, veg, coal, books
    b, o, p = pen(im, k); y0 = .34 if what != "shut" else .3
    if what != "shut":
        r = np.random.default_rng(len(what)); d.rectangle((.12 * k, .2 * k, .93 * k, .44 * k), fill=(70, 46, 30)); cols = dict(straw=[(226, 192, 104)], veg=[(222, 122, 50), (96, 148, 66), (206, 74, 60), (236, 214, 170)], coal=[(52, 50, 54), (72, 70, 76)], books=[(166, 62, 52), (62, 98, 140), (76, 122, 82)])[what]
        for i in range(9): x, y = .22 + i % 5 * .15, .24 + i // 5 * .1; o(x - .11, y - .1, x + .11, y + .1, cols[int(r.integers(len(cols)))], .6, 1.25, 2)
    else: p([(.12, .1), (.93, .1), (1.0, .34), (.05, .34)], (196, 144, 90), .85, 1.15)
    b(.05, y0, 1.0, 1.04, WOOD, .02); [d.line((.08 * k, y * k, .97 * k, y * k), fill=A.dim3(WOOD, .6), width=5) for y in (.52, .7, .87)]; [b(x, y0, x + .13, 1.04, A.dim3(WOOD, 1.1), .01, .7, 1.2, 2) for x in (.05, .87)]


@thing(1.15, 1.0)
def heap(im, d, k, what="hay"):  # hay, net, rope, tea, fleece
    b, o, p = pen(im, k); r = np.random.default_rng(len(what) * 3)
    if what == "hay":
        b(.05, .28, 1.1, .94, (222, 184, 92), .1, .6, 1.2); [line(d, k, [(x, y), (x + r.uniform(-.12, .12), y + r.uniform(-.05, .05))], [(186, 146, 62), (246, 216, 132)][int(r.integers(2))], .02) for x, y in zip(r.uniform(.15, 1.0, 90), r.uniform(.34, .9, 90))]; [b(x, .27, x + .05, .95, (150, 98, 54), .01, .8, 1.1, 1) for x in (.32, .78)]
    elif what == "tea":
        b(.08, .4, 1.07, .95, (150, 104, 62), .04); o(.1, .16, 1.05, .6, (64, 92, 52), .7, 1.2); [d.line((x * k, y * k, (x + .06) * k, (y + .03) * k), fill=[(40, 62, 36), (104, 134, 74)][int(r.integers(2))], width=6) for x, y in zip(r.uniform(.2, .92, 60), r.uniform(.24, .5, 60))]
    elif what == "rope":
        for y, q in ((.74, .52), (.56, .47), (.4, .42)): o(.57 - q, y - .22, .57 + q, y + .22, (198, 158, 98), .6, 1.2); [d.arc(((.57 - q) * k, (y - .22) * k, (.57 + q) * k, (y + .22) * k), s, s + 8, fill=(134, 98, 56), width=16) for s in range(0, 180, 16)]
        o(.33, .28, .8, .5, (92, 64, 40), .8, 1.1)
    elif what == "net":
        p([(.04, .94), (.12, .5), (.35, .26), (.7, .2), (1.0, .46), (1.12, .94)], (92, 126, 116), .55, 1.15); [line(d, k, [(x + math.sin(t * 2 + x * 5) * .03, .3 + t * .16) for t in range(5) if .3 + t * .16 > .28 + abs(x - .57) * .6], (188, 206, 186), .015) for x in np.arange(.12, 1.08, .09)]; [d.arc(((.02 + i * .04) * k, (.3 + i * .15) * k, (1.12 - i * .04) * k, (.62 + i * .15) * k), 190, 350, fill=(188, 206, 186), width=4) for i in range(4)]
        [o(x - .08, y - .08, x + .08, y + .08, (214, 112, 60), .6, 1.3, 3) for x, y in ((.22, .84), (.55, .9), (.9, .8))]
    else: [o(x - q, y - q * .8, x + q, y + q * .8, (236, 228, 212), .72, 1.06, 3) for x, y, q in ((.3, .72, .26), (.84, .72, .26), (.57, .78, .28), (.42, .48, .24), (.74, .48, .24), (.57, .32, .22))]


@thing(1.0, 1.5)
def houseplant(im, d, k, seed="1"):
    r = np.random.default_rng(int(seed) + 9); b, o, p = pen(im, k); p([(.24, .98), (.76, .98), (.68, 1.46), (.32, 1.46)], [(188, 104, 68), (92, 122, 150), (222, 206, 176)][int(seed) % 3]); b(.2, .9, .8, 1.04, [(204, 122, 82), (112, 142, 170), (236, 222, 194)][int(seed) % 3], .03)
    pts = []
    for a in np.linspace(-1.25, 1.25, 9):
        for t in np.linspace(.15, 1, 12): x, y = .5 + math.sin(a) * t * .44, .92 - math.cos(a) * t * .8 + t * t * abs(a) * .16; pts += [(x + r.uniform(-.05, .05), y + r.uniform(-.04, .04), .3 + t * .5 + r.uniform(-.15, .15)) for _ in range(4)]
    _dabs(im, r, pts, [(28, 66, 36), (46, 96, 46), (74, 132, 58), (118, 170, 78)], .07, k)
    if int(seed) % 2: [o(x - .07, y - .07, x + .07, y + .07, c, .8, 1.2, 2) for x, y, c in ((.3, .4, (232, 98, 88)), (.62, .22, (240, 176, 76)), (.72, .56, (232, 98, 88)))]


@thing(1.5, 1.45)
def cottagewindow(im, d, k, view="sea"):  # a small-paned window with curtains; view: sea, green, grey, snow, sand, works, reef
    b, o, p = pen(im, k); sky, land = dict(sea=((156, 206, 232), (62, 124, 158)), green=((166, 212, 232), (104, 158, 84)), grey=((176, 182, 188), (120, 122, 128)), snow=((190, 214, 234), (240, 244, 250)), sand=((170, 214, 236), (230, 196, 136)), works=((196, 186, 172), (126, 92, 80)), reef=((172, 212, 236), (240, 246, 250)))[view]
    b(.2, .14, 1.3, 1.24, (240, 232, 214), .03); d.rectangle((.29 * k, .23 * k, 1.21 * k, .78 * k), fill=sky); d.rectangle((.29 * k, .78 * k, 1.21 * k, 1.15 * k), fill=land); [d.ellipse(((x) * k, y * k, (x + .24) * k, (y + .1) * k), fill=(250, 252, 254)) for x, y in ((.42, .36), (.55, .32), (.86, .5))]
    if view == "sea": [line(d, k, [(x, y), (x + .14, y)], (150, 196, 216), .02) for x, y in ((.38, .88), (.7, .96), (.95, .86), (.5, 1.05))]; d.polygon([(.92 * k, .78 * k), (.99 * k, .56 * k), (1.06 * k, .78 * k)], fill=(250, 246, 236)); d.rectangle((.9 * k, .77 * k, 1.08 * k, .82 * k), fill=(150, 70, 52))
    if view in ("green", "sand", "snow", "reef"): d.ellipse((.2 * k, .66 * k, .85 * k, 1.1 * k), fill=A.dim3(land, .92)); d.ellipse((.7 * k, .7 * k, 1.35 * k, 1.1 * k), fill=A.dim3(land, .86)); d.rectangle((1.21 * k, .6 * k, 1.36 * k, 1.12 * k), fill=(240, 232, 214)); d.rectangle((.14 * k, .6 * k, .29 * k, 1.12 * k), fill=(240, 232, 214))
    line(d, k, [(.75, .22), (.75, 1.16)], (240, 232, 214), .06); line(d, k, [(.28, .68), (1.22, .68)], (240, 232, 214), .06); d.rectangle((.28 * k, .22 * k, 1.22 * k, 1.16 * k), outline=(120, 92, 66), width=5)
    c = dict(sea=(196, 84, 70), green=(214, 160, 74), grey=(120, 118, 126), snow=(156, 58, 60), sand=(56, 116, 160), works=(110, 118, 90), reef=(84, 122, 150))[view]
    for s in (0, 1): x = lambda v: v if not s else 1.5 - v; p([(x(.1), .12), (x(.5), .12), (x(.38), .6), (x(.27), 1.2), (x(.1), 1.24)], c, .65, 1.2, 3); line(d, k, [(x(.24), .16), (x(.2), 1.18)], A.dim3(c, .7), .02)
    b(.02, .06, 1.48, .15, DARK, .03, .7, 1.3, 3); b(.12, 1.2, 1.38, 1.32, (240, 232, 214), .02, .8, 1.05, 3)


@thing(1.0, .9)
def frame(im, d, k, n="1"):  # a picture on the wall: 1 a boat, 2 a family drawing, 3 a star, 4 a flower, 5 a goat
    b, o, p = pen(im, k); b(.06, .08, .94, .82, [BRASS, DARK, (196, 146, 92)][int(n) % 3], .02); d.rectangle((.15 * k, .17 * k, .85 * k, .73 * k), fill=(244, 236, 214)); n = int(n)
    if n == 1: d.rectangle((.15 * k, .52 * k, .85 * k, .73 * k), fill=(88, 146, 176)); d.polygon([(.34 * k, .5 * k), (.68 * k, .5 * k), (.6 * k, .6 * k), (.42 * k, .6 * k)], fill=(168, 74, 54)); d.polygon([(.5 * k, .22 * k), (.5 * k, .48 * k), (.68 * k, .48 * k)], fill=(250, 250, 246), outline=(120, 110, 100))
    if n == 2:  # crayon people, all sizes, holding hands
        for x, h, c in ((.24, .34, (70, 130, 90)), (.36, .32, (90, 90, 150)), (.48, .24, (50, 50, 56)), (.59, .2, (206, 66, 54)), (.68, .28, (226, 104, 160)), (.78, .3, (60, 60, 70))): line(d, k, [(x, .68), (x, .68 - h)], c, .045); d.ellipse(((x - .035) * k, (.62 - h) * k, (x + .035) * k, (.69 - h) * k), fill=(240, 196, 160)); line(d, k, [(x - .06, .58), (x + .06, .58)], c, .02)
        d.ellipse((.18 * k, .19 * k, .3 * k, .3 * k), fill=(248, 206, 70))
    if n == 3: d.rectangle((.15 * k, .17 * k, .85 * k, .73 * k), fill=(40, 54, 92)); d.polygon([((.5 + math.cos(i * math.pi / 5 - 1.57) * (.2 if i % 2 == 0 else .08)) * k, (.45 + math.sin(i * math.pi / 5 - 1.57) * (.2 if i % 2 == 0 else .08)) * k) for i in range(10)], fill=(250, 216, 110))
    if n == 4: line(d, k, [(.5, .7), (.48, .45)], (84, 130, 70), .03); [d.ellipse(((.48 + math.cos(a) * .1 - .06) * k, (.4 + math.sin(a) * .1 - .06) * k, (.48 + math.cos(a) * .1 + .06) * k, (.4 + math.sin(a) * .1 + .06) * k), fill=(226, 120, 130)) for a in np.linspace(0, 6.28, 7)[:-1]]; d.ellipse((.43 * k, .35 * k, .53 * k, .45 * k), fill=(246, 206, 90))
    if n == 5: d.rectangle((.15 * k, .56 * k, .85 * k, .73 * k), fill=(116, 160, 84)); d.ellipse((.32 * k, .38 * k, .62 * k, .58 * k), fill=(248, 246, 240), outline=INK[:3], width=3); d.ellipse((.58 * k, .28 * k, .72 * k, .44 * k), fill=(248, 246, 240), outline=INK[:3], width=3); [line(d, k, [(x, .56), (x, .66)], (90, 80, 70), .025) for x in (.38, .46, .54)]; line(d, k, [(.63, .3), (.58, .2)], (120, 104, 84), .025); line(d, k, [(.68, .3), (.7, .2)], (120, 104, 84), .025)


@thing(1.6, 1.0)
def hung(im, d, k, what="herbs"):  # along the back wall: herbs, pans, net, tools, onions, shells
    b, o, p = pen(im, k); b(.04, .08, 1.56, .16, DARK, .02, .7, 1.2, 3); r = np.random.default_rng(len(what)); d = ImageDraw.Draw(im)
    for i in range(5):
        x = .18 + i * .31; line(d, k, [(x, .14), (x, .32)], (120, 92, 60), .015)
        if what == "herbs": _dabs(im, r, [(x + r.uniform(-.09, .09) * t * 1.4, .28 + t * .5, r.uniform(.2, .9)) for t in r.uniform(0, 1, 40)], [[(74, 104, 60), (112, 142, 84)], [(140, 110, 150), (176, 146, 186)], [(170, 146, 80), (206, 184, 112)]][i % 3], .035, k)
        elif what == "pans": q = (.1, .13, .15, .12, .1)[i]; line(d, k, [(x, .16), (x, .44)], (70, 66, 70), .035); o(x - q, .4, x + q, .4 + q * 2, [(178, 108, 70), (96, 98, 106)][i % 2], .55, 1.4, 3)
        elif what == "tools": line(d, k, [(x, .16), (x, .72)], (150, 100, 60), .045); b(x - .12, .62, x + .12, .82, IRON, .02, .6, 1.4, 3) if i % 2 else p([(x - .1, .84), (x - .1, .6), (x, .52), (x + .1, .6), (x + .1, .84), (x, .72)], IRON, .6, 1.4, 3)
        elif what == "onions": [o(x - .075, .24 + j * .15, x + .075, .39 + j * .15, [(206, 140, 74), (226, 220, 204)][i % 2], .6, 1.3, 2) for j in range(4)]
        elif what == "shells": [p([(x - .08, .3 + j * .24), (x, .22 + j * .24), (x + .08, .3 + j * .24), (x, .4 + j * .24)], [(238, 206, 190), (226, 232, 226), (206, 170, 190)][(i + j) % 3], .75, 1.15, 2) for j in range(3)]
        else: [d.arc(((x - .2) * k, (.05 + j * .13) * k, (x + .2) * k, (.38 + j * .13) * k), 20, 160, fill=(96, 128, 118), width=5) for j in range(4)]; o(x - .06, .7, x + .06, .82, (214, 112, 60), .6, 1.3, 2)


@thing(2.6, 1.9)
def glow(im, d, k, col="ffc878"):  # a pool of light on the floor (lies flat)
    c = rgbof(col); [glowing(im, k, 1.3, .95, r, c, a) for r, a in ((.72, 46), (.45, 50))]


@thing(2, 1.75)
def anvil(im, d, k, _="1"):
    b, o, p = pen(im, k); b(.5, 1.05, 1.5, 1.68, (120, 82, 52), .12); [d.arc((.5 * k, (1.1 + i * .12) * k, 1.5 * k, (1.3 + i * .12) * k), 0, 180, fill=(84, 56, 36), width=4) for i in range(3)]; p([(.7, 1.1), (1.3, 1.1), (1.18, .86), (1.24, .72), (.76, .72), (.82, .86)], IRON); p([(.1, .56), (.5, .5), (1.6, .5), (1.6, .76), (.6, .76)], IRON, .7, 1.4); line(d, k, [(1.0, .5), (1.75, .2)], (150, 100, 60), .07); b(.86, .36, 1.16, .56, (120, 122, 130), .03)


# ---------------------------------------------------------------- trees and rocks of every land
@thing(1.9, 3.0)
def snowpine(im, d, k, seed="1"):  # a fir with snow lying on its boughs
    r = np.random.default_rng(int(seed) + 180); cx = .95; n = 7; tall = r.uniform(0, .3); shade(im, ((cx - .1) * k, 2.3 * k, (cx + .1) * k, 2.95 * k), (92, 66, 48), lambda m: m.polygon([((cx - .07) * k, 2.2 * k), ((cx + .07) * k, 2.2 * k), ((cx + .13) * k, 2.9 * k), ((cx - .13) * k, 2.9 * k)], fill=255), .5, 1.2, 5)
    for i in range(n - 1, -1, -1):
        t = i / (n - 1); y0 = .10 + tall + t * (1.95 - tall); w = .16 + t * .66 * r.uniform(.9, 1.08); h = .34 + t * .26; pts, snow = [], []
        for _ in range(int(90 + 260 * t)): u = r.uniform(-1, 1); v = r.uniform(0, 1); x = cx + u * w * (.25 + .75 * v); y = y0 + v * h + abs(u) ** 1.6 * h * .32; (snow if v < .42 + r.uniform(-.12, .14) else pts).append((x, y, .62 - v * .42 - u * .20 + r.uniform(-.06, .06)))
        _dabs(im, r, [(x, y + .05, 0) for x, y, _ in pts[::2]], [(16, 36, 42)], .07, k); _dabs(im, r, pts, [(24, 54, 54), (34, 74, 64), (48, 94, 74), (70, 118, 88)], .052, k); _dabs(im, r, snow, [(176, 198, 220), (206, 222, 236), (232, 240, 248), (252, 253, 255)], .056, k)


@thing(2.2, 2.7)
def appletree(im, d, k, seed="1"):
    im.alpha_composite(A.made(f"tree:{int(seed) + 7}").resize(im.size, Image.LANCZOS)); r = np.random.default_rng(int(seed)); b, o, p = pen(im, k)
    for i in range(9): a, q = r.uniform(0, 6.28), r.uniform(.15, .8); x, y = 1.1 + math.cos(a) * q, .98 + math.sin(a) * q * .8; o(x - .075, y - .07, x + .075, y + .08, [(214, 56, 44), (226, 84, 50), (190, 40, 44)][i % 3], .6, 1.35, 2)


@thing(2.4, 3.0)
def mangrove(im, d, k, seed="1"):  # a leaning tree on stilts, standing in the water
    r = np.random.default_rng(int(seed) + 60); cx = 1.2 + r.uniform(-.15, .15)
    for i in range(7): s = (i - 3) / 3; d.line([((cx + s * .1 + s * t ** .6 * .62) * k, (1.75 + t * (1.02 + r.uniform(-.08, .05))) * k) for t in np.linspace(0, 1, 9)], fill=(74 + i * 4, 56 + i * 3, 42), width=int(k * (.09 - abs(s) * .025)), joint="curve")
    d.ellipse(((cx - .8) * k, 2.62 * k, (cx + .8) * k, 2.96 * k), outline=(170, 214, 206, 150), width=6); shade(im, ((cx - .16) * k, 1.1 * k, (cx + .16) * k, 1.95 * k), (112, 86, 62), lambda m: m.polygon([((cx - .08) * k, 1.1 * k), ((cx + .08) * k, 1.1 * k), ((cx + .15) * k, 1.95 * k), ((cx - .15) * k, 1.95 * k)], fill=255), .5, 1.2, 4); pts = []
    for bx, by, br in [(cx, .85, .7)] + [(cx + math.cos(a) * .55, .92 + math.sin(a) * .34, r.uniform(.36, .5)) for a in np.linspace(0, 6.28, 7)[:-1] + r.uniform(0, 1)]:
        for _ in range(int(480 * br)): a, q = r.uniform(0, 6.28), br * math.sqrt(r.uniform(0, 1)); x, y = bx + math.cos(a) * q * 1.05, by + math.sin(a) * q * .8; pts.append((x, y, .52 - (x - bx) / br * .22 - (y - by) / br * .4 - (y - .9) * .16))
    _dabs(im, r, [(x, y + .05, 0) for x, y, _ in pts[::2]], [(18, 48, 40)], .085, k); _dabs(im, r, pts, [(24, 66, 48), (34, 88, 56), (50, 112, 62), (78, 142, 74), (118, 172, 92)], .066, k)


@thing(2.4, 3.0)
def palm(im, d, k, seed="1"):
    r = np.random.default_rng(int(seed) + 20); lean = r.uniform(-.25, .25); tx, ty = 1.2 + lean, .95; trunk = [(1.2 + lean * t ** 1.6, 2.9 - t * 1.95) for t in np.linspace(0, 1, 14)]
    for i, (x, y) in enumerate(trunk): q = .13 - i * .004; shade(im, ((x - q) * k, (y - .12) * k, (x + q) * k, (y + .1) * k), (150, 112, 72), lambda m: m.rounded_rectangle(((x - q) * k, (y - .1) * k, (x + q) * k, (y + .08) * k), 14, fill=255), .6, 1.2, 3)
    for a in np.linspace(-.35, 3.5, 9) + r.uniform(-.1, .1, 9):
        pts = [(tx + math.cos(a) * t * 1.05, ty - math.sin(a) * t * .55 + t * t * .55) for t in np.linspace(0, 1, 16)]; _dabs(im, r, [(x + r.uniform(-.03, .03), y + s * (.12 - abs(i / 15 - .4) * .12) + r.uniform(-.02, .02), .75 - i / 30 - s * .16) for i, (x, y) in enumerate(pts) for s in (-1, -.5, 0, .5, 1)], [(34, 72, 40), (56, 104, 48), (88, 140, 58), (138, 178, 84)], .085, k)
    b, o, p = pen(im, k); [o(tx + x - .08, ty + .02, tx + x + .08, ty + .2, (196, 122, 50), .6, 1.3, 2) for x in (-.13, 0, .13)]


@thing(2.2, 2.9)
def deadtree(im, d, k, seed="1"):  # a bare tree the grey has been at: limbs that bend and thin, roots gripping the ground
    r = np.random.default_rng(int(seed) + 33); parts = []
    def limb(x, y, a, l, w, deep=0):
        n = 7; turn = r.uniform(-.5, .5); pts = []
        for i in range(n + 1): t = i / n; pts.append((x, y, w * (1 - .42 * t))); b = a + turn * t; x, y = x + math.sin(b) * l / n, y - math.cos(b) * l / n
        parts.append(pts); x, y, w = pts[-1]
        if w < .016 or deep > 5: return
        for s_ in (-1, 1): limb(x, y, max(-1.45, min(1.45, a + turn + s_ * r.uniform(.28, .72))), min(l * r.uniform(.6, .8), max(.05, .9 * min(x, 2.2 - x, y))), w * r.uniform(.62, .78), deep + 1)
    limb(1.1, 2.62, r.uniform(-.08, .08), .8, .23)
    for a in (-1.25, -.5, .55, 1.2): parts.append([(1.1 + math.sin(a) * t * .42, 2.58 + abs(math.cos(a)) * t * .12 + t * .14, .15 * (1 - t) + .02) for t in np.linspace(0, 1, 7)])
    for off, col, k2 in ((0, (38, 36, 42), 1.35), (0, (92, 88, 94), 1), (-.22, (148, 144, 150), .32)):
        for pts in parts:
            for (x0, y0, w0), (x1, y1, w1) in zip(pts, pts[1:]): d.line(((x0 + off * w0) * k, y0 * k, (x1 + off * w1) * k, y1 * k), fill=col, width=max(1, int((w0 * k2 + (.012 if k2 > 1 else 0)) * k))); e = (w0 * k2 + (.012 if k2 > 1 else 0)) / 2; d.ellipse(((x0 + off * w0 - e) * k, (y0 - e) * k, (x0 + off * w0 + e) * k, (y0 + e) * k), fill=col)


@thing(1.5, 1.3)
def rock(im, d, k, arg="1"):  # rock:<n>[-rrggbb][-snow]: a boulder, its faces catching the light
    s, *more = arg.split("-"); r = np.random.default_rng(int(s) + 2); c = next((rgbof(m) for m in more if len(m) == 6), (146, 138, 128)); b, o, p = pen(im, k)
    top = [(.12 + r.uniform(0, .06), .95), (.2, .55 + r.uniform(-.1, .1)), (.48, .22 + r.uniform(-.06, .08)), (.86, .16 + r.uniform(-.04, .1)), (1.22, .42 + r.uniform(-.08, .08)), (1.4, .85), (1.3, 1.16), (.8, 1.24), (.26, 1.18)]; p(top, c, .45, 1.25, 4); m = (.72 + r.uniform(-.12, .12), .58 + r.uniform(-.06, .1)); m2 = (.9, .95 + r.uniform(-.06, .06))
    q = Image.new("RGBA", im.size, (0, 0, 0, 0)); e = ImageDraw.Draw(q); s2 = lambda pts, col: e.polygon([(x * k, y * k) for x, y in pts], fill=col); s2([top[1], top[2], m, top[0]], (255, 255, 255, 34)); s2([top[2], top[3], m], (255, 255, 255, 58)); s2([top[3], top[4], m2, m], (255, 255, 255, 12)); s2([top[4], top[5], top[6], m2], (0, 0, 20, 52)); s2([m2, top[6], top[7], top[8]], (0, 0, 20, 34)); im.alpha_composite(Image.composite(q, Image.new("RGBA", im.size, (0, 0, 0, 0)), im.getchannel("A").point(lambda v: 255 if v > 200 else 0)))
    line(ImageDraw.Draw(im), k, [m, m2], A.dim3(c, .6) + (255,), .02)
    if "snow" in more: _dabs(im, r, [(x, y, r.uniform(.3, 1)) for x, y in zip(r.uniform(.3, 1.2, 160), r.uniform(.12, .5, 160)) if y > .16 + abs(x - .78) * .42 and y < .46 + r.uniform(-.06, .04)], [(196, 212, 230), (228, 238, 248), (252, 253, 255)], .075, k)


@thing(3.2, 4.6)
def basalt(im, d, k, seed="1"):  # black columns, five and six sided, like a church organ
    r = np.random.default_rng(int(seed) + 4); n = 7
    for row in range(2):
        for i in range(n):
            w = 3.05 / n; x = .06 + i * w + (w / 2 if row == 0 and i < n - 1 else 0); h = (1.9 + 2.0 * math.sin((i + .5 + int(seed) % 3 - 1) / n * math.pi) + r.uniform(-.35, .35)) * (1 if row == 0 else .72); y = 4.5 - h; c = np.array([92, 92, 104]) * r.uniform(.8, 1.1)
            for f, (a, e) in enumerate(((0, .34), (.34, .74), (.74, 1))): d.rectangle(((x + a * w) * k, y * k, (x + e * w) * k, 4.55 * k), fill=tuple(int(v) for v in c * (.98, .78, .5)[f]))
            [d.line(((x + .02) * k, yy * k, (x + w - .02) * k, (yy + .02) * k), fill=tuple(int(v) for v in c * .5), width=3) for yy in np.arange(y + r.uniform(.3, .6), 4.5, r.uniform(.4, .65))]
            pts = [(x, y), (x + .3 * w, y - .09), (x + .74 * w, y - .09), (x + w, y), (x + .7 * w, y + .08), (x + .32 * w, y + .08)]; d.polygon([(a * k, b * k) for a, b in pts], fill=tuple(int(min(255, v * 1.55)) for v in c), outline=(34, 34, 42)); d.line((x * k, y * k, x * k, 4.55 * k), fill=(34, 34, 42), width=4); d.line(((x + w) * k, y * k, (x + w) * k, 4.55 * k), fill=(34, 34, 42), width=4)
    _dabs(im, r, [(x, 4.5 + r.uniform(-.1, .05), r.uniform(.2, .9)) for x in r.uniform(.05, 3.1, 60)], [(74, 96, 56), (108, 132, 70)], .06, k)


@thing(1.5, .85)
def tuft(im, d, k, kind="grass"):  # grass, dry, snow, reed, fern, daisies, shells, pebbles: small things that break up open ground (lie flat)
    r = np.random.default_rng(len(kind) * 5); cols = dict(grass=[(58, 108, 48), (98, 150, 62), (142, 186, 84)], dry=[(150, 140, 92), (190, 178, 122), (214, 206, 160)], snow=[(176, 170, 120), (206, 200, 150)], fern=[(40, 88, 52), (72, 128, 66)], daisies=[(70, 122, 54), (110, 160, 72)], reed=[(90, 124, 70), (134, 160, 88)]).get(kind)
    if cols:
        for i in range(30): x = r.uniform(.2, 1.3); h = r.uniform(.16, .4) * (1.7 if kind == "reed" else 1); s = r.uniform(-.14, .14); d.polygon([((x - .025) * k, .78 * k), ((x + s) * k, (.78 - h) * k), ((x + .025) * k, .78 * k)], fill=cols[int(r.integers(len(cols)))])
    if kind == "daisies": [(d.ellipse(((x - .06) * k, (y - .05) * k, (x + .06) * k, (y + .05) * k), fill=c), d.ellipse(((x - .02) * k, (y - .02) * k, (x + .02) * k, (y + .02) * k), fill=(246, 200, 70))) for x, y, c in ((.3, .5, (252, 250, 244)), (.62, .42, (252, 250, 244)), (.9, .54, (238, 170, 190)), (1.15, .46, (252, 250, 244)))]
    if kind in ("shells", "pebbles"): b, o, p = pen(im, k); [o(x - q, y - q * .7, x + q, y + q * .7, [(236, 214, 196), (226, 226, 218), (206, 170, 160)][i % 3] if kind == "shells" else [(120, 114, 108), (150, 146, 140), (96, 94, 96)][i % 3], .65, 1.25, 2) for i, (x, y, q) in enumerate(zip(r.uniform(.2, 1.3, 7), r.uniform(.4, .75, 7), r.uniform(.04, .1, 7)))]


@thing(1.3, 1.2)
def bush(im, d, k, arg="1"):
    s = int(arg.split("-")[0]); r = np.random.default_rng(s + 70); pts = []
    for bx, by, br in ((.65, .66, .4), (.36, .78, .28), (.95, .78, .28)):
        for _ in range(int(560 * br)): a, q = r.uniform(0, 6.28), br * math.sqrt(r.uniform(0, 1)); x, y = bx + math.cos(a) * q, by + math.sin(a) * q * .85; pts.append((x, y, .55 - (x - bx) / br * .22 - (y - by) / br * .42))
    pal = [(136, 138, 142), (110, 112, 118), (84, 86, 92)][::-1] if "grey" in arg else [(34, 72, 38), (52, 98, 46), (80, 132, 56), (120, 166, 74)]; _dabs(im, r, [(x, y + .04, 0) for x, y, _ in pts[::2]], [A.dim3(pal[0], .7)], .08, k); _dabs(im, r, pts, pal, .06, k)
    if "berry" in arg: [d.ellipse(((x - .035) * k, (y - .035) * k, (x + .035) * k, (y + .035) * k), fill=(206, 52, 60)) for x, y in zip(r.uniform(.25, 1.05, 14), r.uniform(.42, .95, 14))]


# ---------------------------------------------------------------- out of doors
@thing(1.1, 2.6)
def lamppost(im, d, k, lit="1"):
    b, o, p = pen(im, k); b(.49, .7, .61, 2.46, (74, 62, 56), .03); b(.36, 2.36, .74, 2.54, (74, 62, 56), .04)
    if lit == "1": glowing(im, k, .55, .5, .42, (255, 214, 120), 130)
    p([(.36, .32), (.74, .32), (.68, .74), (.42, .74)], (255, 226, 140) if lit == "1" else (120, 122, 128), .85, 1.1); p([(.3, .34), (.55, .1), (.8, .34)], (74, 62, 56)); [line(ImageDraw.Draw(im), k, [(x, .34), (x + (.55 - x) * .3, .74)], (74, 62, 56), .025) for x in (.36, .55, .74)]


@thing(2, 1.3)
def bench(im, d, k, _="1"):
    b, o, p = pen(im, k); [b(x, .8, x + .12, 1.24, DARK, .02, .7, 1.2, 3) for x in (.2, 1.68)]; [b(.08, y, 1.92, y + .15, WOOD, .03, .75, 1.2, 3) for y in (.2, .42)]; [b(x, .2, x + .1, .9, DARK, .02, .7, 1.2, 3) for x in (.24, 1.66)]; b(.04, .68, 1.96, .88, A.dim3(WOOD, 1.1), .03, .8, 1.2, 3)


@thing(1.4, 1.75)
def signpost(im, d, k, _="1"):
    b, o, p = pen(im, k); b(.62, .1, .78, 1.7, DARK, .03); p([(.7, .22), (1.2, .22), (1.36, .37), (1.2, .52), (.7, .52)], WOOD); p([(.72, .66), (.22, .66), (.06, .81), (.22, .96), (.72, .96)], A.dim3(WOOD, 1.1)); [line(d, k, [(x0, y), (x1, y)], (84, 54, 34), .03) for x0, x1, y in ((.82, 1.14, .33), (.82, 1.04, .42), (.28, .6, .77), (.34, .6, .86))]


@thing(1.3, 1.5)
def beehive(im, d, k, col="f2dc9a"):
    c = rgbof(col); b, o, p = pen(im, k); [b(x, 1.2, x + .12, 1.46, DARK, .02, .7, 1.2, 3) for x in (.24, .94)]; [b(.16, y, 1.14, y + .3, c, .02, .7, 1.12, 3) for y in (.94, .66, .38)]; p([(.06, .4), (.65, .08), (1.24, .4)], (150, 92, 62)); d.ellipse((.55 * k, 1.04 * k, .77 * k, 1.16 * k), fill=(60, 40, 28)); [(d.ellipse(((x - .035) * k, (y - .025) * k, (x + .035) * k, (y + .025) * k), fill=(240, 190, 50)), d.line((x * k, (y - .02) * k, x * k, (y + .02) * k), fill=(40, 30, 24), width=5)) for x, y in ((.2, .2), (1.1, .74), (.98, .16), (.1, .9))]


@thing(2.4, 1.6)
def icehole(im, d, k, _="1"):  # a fishing hole in the ice (lies flat)
    d.ellipse((.2 * k, .3 * k, 2.2 * k, 1.4 * k), fill=(236, 246, 252)); d.ellipse((.42 * k, .46 * k, 1.98 * k, 1.26 * k), fill=(150, 196, 216)); d.ellipse((.52 * k, .54 * k, 1.9 * k, 1.2 * k), fill=(34, 74, 104)); d.ellipse((.8 * k, .66 * k, 1.4 * k, .84 * k), fill=(70, 120, 150))


@thing(3.4, 1.9)
def sledge(im, d, k, _="1"):
    b, o, p = pen(im, k); [line(d, k, [(.2, 1.55 + s), (2.8, 1.55 + s), (3.15, 1.35 + s), (3.2, 1.05 + s)], (92, 60, 40), .08) for s in (-.2, .1)]; [b(x, 1.15, x + .1, 1.6, DARK, .02, .7, 1.2, 3) for x in (.5, 1.4, 2.3)]; b(.2, 1.0, 2.8, 1.22, WOOD, .04); b(.35, .55, 1.25, 1.05, (166, 70, 58), .1); b(1.2, .4, 1.95, 1.05, (222, 200, 160), .14); b(1.9, .65, 2.6, 1.05, (92, 116, 140), .08); [line(d, k, [(x, .5), (x + .1, 1.08)], (230, 214, 176), .03) for x in (.6, 1.5, 2.2)]


@thing(1.7, 3.6)
def pillar(im, d, k, arg="a49c90"):  # a stone column; -broken for a stump, -lit for a lamp bowl on top
    c = rgbof(arg.split("-")[0]); b, o, p = pen(im, k); top = 2.0 if "broken" in arg else .5; r = np.random.default_rng(4); b(.18, 3.1, 1.52, 3.54, A.dim3(c, .9), .04); b(.28, 2.96, 1.42, 3.16, c, .06)
    if "broken" in arg: p([(.38, 3.0), (.38, 2.2), (.56, 2.02), (.72, 2.16), (.92, 1.84), (1.1, 2.12), (1.32, 1.98), (1.32, 3.0)], c, .5, 1.25)
    else: b(.38, .6, 1.32, 3.0, c, .02, .5, 1.25); b(.26, .5, 1.44, .74, c, .04); b(.14, .3, 1.56, .54, A.dim3(c, 1.08), .03)
    [line(d, k, [(x, top + .32), (x, 2.94)], A.dim3(c, .62), .03) for x in (.54, .72, .9, 1.08, 1.22)]
    if "lit" in arg: glowing(im, k, .85, .16, .4, (255, 190, 100), 140); o(.5, .16, 1.2, .4, BRASS); d = ImageDraw.Draw(im); flame(d, k, .85, .24, .24)


@thing(1.2, 1.9)
def brazier(im, d, k, col="ff9a40"):
    b, o, p = pen(im, k); [line(d, k, [(.6, 1.0), (x, 1.84)], (62, 58, 62), .07) for x in (.24, .6, .96)]; glowing(im, k, .6, .6, .45, rgbof(col), 120); d = ImageDraw.Draw(im); [flame(d, k, x, .84, h) for x, h in ((.4, .4), (.6, .7), (.8, .42))]; p([(.14, .76), (1.06, .76), (.86, 1.1), (.34, 1.1)], (92, 84, 88), .5, 1.4); b(.1, .72, 1.1, .82, (110, 100, 102), .03)


@thing(1.4, 2.4)
def banner(im, d, k, col="5a3f8a"):  # the Armada's long flags
    c = rgbof(col); b, o, p = pen(im, k); b(.08, .06, .18, 2.36, (84, 80, 86), .02, .7, 1.3, 3); b(.08, .1, 1.3, .2, (84, 80, 86), .02, .7, 1.3, 3); p([(.26, .18), (1.22, .18), (1.22, 1.7), (.98, 1.5), (.74, 1.78), (.5, 1.52), (.26, 1.72)], c, .55, 1.2); o(.52, .5, .96, .94, (214, 210, 220), .7, 1.1, 3); o(.62, .44, 1.02, .84, c, .9, 1.0, 1)


@thing(.3, 1.9)
def post(im, d, k, _="1"): b, o, q = pen(im, k); b(.09, .06, .21, 1.86, (150, 104, 64), .02, .7, 1.25, 3); b(.03, .06, .27, .17, (120, 80, 50), .02, .8, 1.2, 2)


@thing(1.3, 2.6)
def pennant(im, d, k, col="e0b040"):  # a company's own flag, with a lantern on it
    c = rgbof(col); b, o, p = pen(im, k); b(.1, .06, .2, 2.54, (132, 90, 56), .02, .7, 1.3, 3); p([(.2, .16), (1.24, .28), (1.02, .6), (1.24, .94), (.2, 1.06)], c, .65, 1.2); b(.42, .44, .66, .8, (255, 238, 170), .04, .85, 1.05, 3); b(.38, .4, .7, .47, (90, 66, 50), .01, .8, 1.2, 2); b(.38, .77, .7, .84, (90, 66, 50), .01, .8, 1.2, 2)


@thing(1.1, 1.0)
def rubble(im, d, k, col="8a8890"):
    c = rgbof(col); r = np.random.default_rng(7); b, o, p = pen(im, k); [b(x, y, x + w, y + h, A.dim3(c, r.uniform(.8, 1.15)), .05, .55, 1.25, 3) for x, y, w, h in ((.3, .24, .4, .3), (.08, .5, .42, .32), (.5, .46, .46, .34), (.22, .72, .34, .22), (.62, .76, .36, .2))]


# ---------------------------------------------------------------- one-offs for a single place
@thing(4.2, 3.3)
def kennelhouse(im, d, k, _="1"):  # the critter kennel: three doors, for big critters, dogs and very small ones
    b, o, p = pen(im, k); r = np.random.default_rng(6); wall = (206, 160, 104)
    for i in range(13): b(.3 + i * .277, 1.7, .3 + i * .277 + .272, 3.04, A.dim3(wall, r.uniform(.9, 1.08)), .01, .72, 1.15, 3)
    p([(.02, 1.9), (.55, .95), (3.65, .95), (4.18, 1.9)], (190, 84, 56)); [line(d, k, [(.02 + i * .32, 1.88), (.55 + i * .238, .97)], (140, 58, 42), .02) for i in range(1, 13)]; [line(d, k, [(.55 - t * .53, .95 + t * .95), (3.65 + t * .53, .95 + t * .95)], (150, 62, 44), .02) for t in (.34, .67)]
    p([(1.2, 1.72), (2.1, .3), (3.0, 1.72), (2.86, 3.06), (1.34, 3.06)], A.dim3(wall, 1.08)); [line(d, k, [(x, .3 + abs(x - 2.1) * 1.58 + .1), (x, 3.0)], A.dim3(wall, .72), .018) for x in (1.45, 1.7, 1.95, 2.25, 2.5, 2.75)]
    [line(d, k, q, INK, .2) or line(d, k, q, (190, 84, 56), .14) for q in ([(1.0, 1.98), (2.1, .24)], [(3.2, 1.98), (2.1, .24)])]
    def arch(x, w, h):  # a dark way in, with straw just inside
        for c, g in (((112, 74, 46), .09), ((52, 38, 34), 0)): d.rounded_rectangle(((x - w / 2 - g) * k, (3.06 - h - g) * k, (x + w / 2 + g) * k, 3.06 * k + w * k), int((w / 2 + g) * k), fill=c, outline=INK, width=4)
        d.rectangle(((x - w / 2 - .12) * k, 3.06 * k, (x + w / 2 + .12) * k, 3.3 * k), fill=(0, 0, 0, 0)); [line(d, k, [(x + v, 3.05), (x + v + r.uniform(-.1, .1), 3.05 - r.uniform(.08, .22))], (232, 196, 104), .03) for v in r.uniform(-w / 2 + .05, w / 2 - .05, int(w * 26))]
    arch(2.1, .92, 1.3); arch(.86, .56, .74); arch(3.42, .36, .46)
    o(1.84, .84, 2.36, 1.36, (250, 232, 190), .8, 1.05); o(1.98, 1.08, 2.22, 1.28, (112, 74, 46), .9, 1.1, 1); [o(x - .05, y - .05, x + .05, y + .06, (112, 74, 46), .9, 1.1, 1) for x, y in ((1.94, 1.06), (2.04, .97), (2.16, .97), (2.26, 1.06))]
    [d.ellipse(((x - .06) * k, (y - .06) * k, (x + .06) * k, (y + .06) * k), fill=(250, 240, 214), outline=INK, width=2) for x in (3.24, 3.64) for y in (2.22, 2.32)]; line(d, k, [(3.24, 2.27), (3.64, 2.27)], (250, 240, 214), .07)
    o(2.74, 2.96, 3.18, 3.2, (78, 122, 176)); o(2.8, 2.98, 3.12, 3.1, (140, 206, 226), .9, 1.15, 2)


@thing(4.0, 3.3)
def glasshouse(im, d, k, _="1"):  # the herb garden: a little greenhouse with beds either side of its door
    b, o, p = pen(im, k); r = np.random.default_rng(3); frame = (244, 238, 220); leaf = ((86, 148, 74), (112, 170, 82), (64, 122, 74), (140, 178, 90))
    p([(.4, 1.4), (2, .25), (3.6, 1.4), (3.6, 2.9), (.4, 2.9)], (160, 208, 204), .85, 1.12)
    for i in range(26): x, y = r.uniform(.55, 3.45), r.uniform(1.75, 2.5); w = r.uniform(.1, .2); o(x - w, y - w, x + w, y + w * .8, leaf[i % 4], .7, 1.2, 2)
    for i in range(9): x, y = r.uniform(.6, 3.4), r.uniform(1.7, 2.3); o(x - .05, y - .05, x + .05, y + .05, ((214, 90, 74), (240, 196, 84), (190, 130, 200))[i % 3], .8, 1.2, 1)
    g = Image.new("RGBA", im.size, (0, 0, 0, 0)); q = ImageDraw.Draw(g); [q.polygon([(x * k, 2.5 * k), ((x + .3) * k, 2.5 * k), ((x + .75) * k, 1.0 * k), ((x + .45) * k, 1.0 * k)], fill=(255, 255, 255, 60)) for x in (.6, 2.55)]; im.alpha_composite(g); d = ImageDraw.Draw(im)
    b(.36, 2.5, 3.64, 2.98, (172, 104, 78), .02); [line(d, k, [(.38, y), (3.62, y)], (128, 74, 58), .02) for y in (2.66, 2.82)]
    [line(d, k, q, INK, .13) or line(d, k, q, frame, .085) for q in [[(x, 2.52), (x, 1.42 - (1.6 - abs(x - 2)) * .7)] for x in (.42, 1.0, 1.5, 2.5, 3.0, 3.58)] + [[(.4, 1.95), (3.6, 1.95)], [(.4, 1.42), (3.6, 1.42)], [(.3, 1.48), (2, .24)], [(3.7, 1.48), (2, .24)]]]
    b(1.52, 1.62, 2.48, 3.06, frame, .03); b(1.64, 1.74, 2.36, 2.34, (150, 200, 200), .03, .85, 1.15, 3); b(1.64, 2.46, 2.36, 2.96, (92, 150, 110), .03, .8, 1.15, 3); o(2.24, 2.36, 2.34, 2.46, BRASS, .8, 1.2, 2)
    for x0 in (.06, 2.62):
        for i in range(9): x = x0 + .14 + i * .13; line(d, k, [(x, 3.02), (x + r.uniform(-.06, .06), 2.76 - r.uniform(0, .16))], leaf[i % 4], .05); o(x - .08, 2.7 - r.uniform(0, .1), x + .08, 2.92, leaf[(i + 1) % 4], .7, 1.2, 2)
        b(x0, 2.96, x0 + 1.32, 3.22, WOOD, .02, .7, 1.2, 3)


@thing(2.8, 1.2)
def log(im, d, k, _="1"):  # a fallen tree, mossy on top, its rings showing at one end
    b, o, p = pen(im, k); r = np.random.default_rng(9); b(.3, .3, 2.7, 1.08, (124, 88, 58), .3, .55, 1.25); [line(d, k, [(.7 + r.uniform(0, .5), y), (2.1 + r.uniform(0, .4), y + .02)], (86, 58, 38), .025) for y in (.5, .62, .76, .9, .98)]
    for i in range(16): x = r.uniform(.55, 2.5); o(x - .16, .2 + r.uniform(0, .08), x + .16, .42 + r.uniform(0, .08), ((104, 146, 72), (126, 166, 84))[i % 2], .7, 1.2, 2)
    o(.06, .3, .66, 1.1, (214, 172, 116)); [d.arc(((.36 - q) * k, (.7 - q * 1.33) * k, (.36 + q) * k, (.7 + q * 1.33) * k), 0, 360, fill=(150, 108, 68), width=3) for q in (.07, .14, .21)]; b(1.7, .1, 1.86, .4, (124, 88, 58), .05, .6, 1.2, 3)


@thing(2.6, 4.6)
def slab(im, d, k, seed="1"):  # a tower of the Gloam: one smooth block, no windows, no door, a needle on top
    b, o, p = pen(im, k); r = np.random.default_rng(int(seed) + 4); h = r.uniform(1.1, 1.7); lean = r.uniform(-.06, .06); c = A.dim3((138, 138, 150), r.uniform(.9, 1.08)); e = 1.62 + r.uniform(-.1, .1)
    line(d, k, [(1.3 + lean, h), (1.3 + lean * 2, h - .95)], INK, .1); line(d, k, [(1.3 + lean, h), (1.3 + lean * 2, h - .93)], (120, 104, 156), .055); glowing(im, k, 1.3 + lean * 2, h - .95, .2, (176, 150, 255), 150)
    p([(.3 + lean, h + .1), (e + lean, h + .3), (e, 4.5), (.22, 4.2)], c, .8, 1.12); p([(e + lean, h + .3), (2.3 + lean, h), (2.4, 4.12), (e, 4.5)], A.dim3(c, .66), .85, 1.05); p([(.3 + lean, h + .1), (1.0 + lean, h - .12), (2.3 + lean, h), (e + lean, h + .3)], A.dim3(c, 1.2), .9, 1.1)
    [line(ImageDraw.Draw(im), k, [(.3 + lean * (1 - t), h + .1 + (4.1 - h) * t), (e + lean * (1 - t), h + .3 + (4.2 - h) * t), (2.32 + lean * (1 - t), h + (4.12 - h) * t)], A.dim3(c, .78), .02) for t in (.3, .62)]


@thing(1.0, 3.2)
def needle(im, d, k, _="1"):  # a needle spire: the grey pours out of it
    b, o, p = pen(im, k); glowing(im, k, .5, .5, .3, (176, 150, 255), 130); o(.08, 2.78, .92, 3.16, (92, 90, 104)); p([(.5, .08), (.68, 2.96), (.5, 3.04), (.32, 2.96)], (150, 148, 166), .7, 1.2); p([(.5, .08), (.68, 2.96), (.5, 3.04)], (96, 92, 116), .8, 1.1, 2); [b(.5 - w, y, .5 + w, y + .1, (112, 92, 158), .02, .7, 1.3, 2) for y, w in ((1.0, .13), (1.7, .17), (2.4, .2))]


@thing(2.2, 3.7)
def greywell(im, d, k, what="needle"):  # Greyford's well: the grey needle standing in it, or in two pieces with a flower in the bucket
    b, o, p = pen(im, k); q = np.random.default_rng(5); W = (164, 152, 138)
    b(.2, 2.5, 2.0, 3.42, W, .2); o(.2, 3.1, 2.0, 3.66, W, .6, 1.0); d.rectangle((.26 * k, 3.0 * k, 1.94 * k, 3.36 * k), fill=W)
    for r in range(4):
        for i in range(7): x = .24 + i * .27 - (r % 2) * .12; v = q.uniform(.82, 1.12); y = 2.72 + r * .2 + .1 * math.sin(max(0, min(1, (x - .1) / 1.8)) * math.pi); b(max(.22, x), y, min(1.98, x + .25), y + .18, tuple(int(c * v) for c in W), .05, .7, 1.2, 3)
    o(.12, 2.16, 2.08, 2.92, (182, 170, 154)); [line(d, k, [(1.1 + math.cos(t) * .78, 2.54 + math.sin(t) * .28), (1.1 + math.cos(t) * .97, 2.54 + math.sin(t) * .37)], (92, 82, 74), .025) for t in np.arange(0, 6.28, .42)]
    o(.34, 2.27, 1.86, 2.81, (54, 104, 124), .5, 1.1); [line(d, k, [(x, y), (x + .2, y + .03)], (150, 200, 210), .025) for x, y in ((.6, 2.62), (1.3, 2.68), (1.4, 2.45))]
    G, S = (158, 156, 176), (100, 96, 122)
    if what == "needle":
        glowing(im, k, 1.1, .9, .6, (176, 150, 255), 130); d = ImageDraw.Draw(im); b, o, p = pen(im, k); p([(1.1, .06), (1.34, 2.56), (1.1, 2.66), (.86, 2.56)], G); p([(1.1, .06), (1.34, 2.56), (1.1, 2.66)], S, .8, 1.1, 2)
        [b(1.1 - w, y, 1.1 + w, y + .11, (112, 92, 158), .02, .7, 1.3, 2) for y, w in ((.9, .13), (1.5, .18), (2.1, .24))]; o(.8, 2.5, 1.4, 2.7, (70, 122, 140), .8, 1.1, 0)
        return
    p([(.86, 2.62), (.92, 2.05), (1.02, 2.2), (1.1, 1.96), (1.2, 2.14), (1.3, 2.62)], G); p([(1.1, 1.96), (1.2, 2.14), (1.3, 2.62), (1.1, 2.66)], S, .8, 1.1, 2)  # its foot, snapped off
    p([(.02, 3.5), (1.0, 2.62), (1.16, 2.72), (1.06, 2.84), (1.2, 2.92)], G); p([(.02, 3.5), (1.06, 2.84), (1.2, 2.92)], S, .8, 1.1, 2)  # its point, fallen over the side
    p([(1.5, 2.0), (1.98, 2.0), (1.9, 2.46), (1.58, 2.46)], WOOD); b(1.5, 2.1, 1.97, 2.17, IRON, .01, .8, 1.2, 2); o(1.5, 1.92, 1.98, 2.08, (92, 62, 42)); line(d, k, [(1.74, 1.98), (1.72, 1.5)], (76, 134, 66), .05); o(1.56, 1.76, 1.72, 1.86, (96, 156, 78), .8, 1.2, 2)
    [o(1.72 + math.cos(t) * .13 - .09, 1.44 + math.sin(t) * .13 - .09, 1.72 + math.cos(t) * .13 + .09, 1.44 + math.sin(t) * .13 + .09, (238, 120, 110), .8, 1.2, 2) for t in np.arange(0, 6.2, 1.257)]; o(1.64, 1.36, 1.8, 1.52, (250, 212, 90), .8, 1.2, 2)


@thing(2.3, 2.3)
def reindeer(im, d, k, col="9a7658"):  # thick coat, pale ruff, antlers, feet like snowshoes
    b, o, p = pen(im, k); c = rgbof(col); D = tuple(int(v * .62) for v in c); P = (226, 214, 196)
    for x in (.52, 1.3): p([(x, 1.4), (x + .17, 1.4), (x + .14, 2.1), (x + .03, 2.1)], A.dim3(D, .8)); b(x - .01, 2.06, x + .2, 2.17, (58, 48, 44), .03)
    o(.18, .92, 1.62, 1.64, c); o(.42, 1.3, 1.4, 1.64, P, .8, 1.1, 0); o(.1, .98, .34, 1.22, P)
    for x in (.36, 1.16): p([(x, 1.4), (x + .2, 1.4), (x + .16, 2.16), (x + .03, 2.16)], D); b(x - .01, 2.12, x + .22, 2.24, (64, 54, 48), .03)
    for s, w in ((0, .055), (.16, .07)): [line(d, k, q, (112, 86, 62), w) for q in ([(1.64 + s, .72), (1.5 + s, .42), (1.62 + s, .12), (1.56 + s, .02)], [(1.53 + s, .46), (1.34 + s, .3)], [(1.58 + s, .24), (1.42 + s, .1)], [(1.62 + s, .62), (1.82 + s, .48)])]
    p([(1.3, 1.36), (1.34, 1.02), (1.6, .74), (1.86, .92), (1.66, 1.42)], P); o(1.52, .62, 1.94, .98, c); p([(1.76, .7), (2.14, .86), (2.16, 1.0), (2.02, 1.06), (1.74, .98)], c); o(2.04, .84, 2.2, 1.0, (70, 54, 50)); p([(1.6, .7), (1.42, .6), (1.5, .8)], D); o(1.78, .74, 1.87, .83, (30, 26, 26), 1, 1, 0); d.ellipse((1.8 * k, .755 * k, 1.83 * k, .785 * k), fill=(255, 255, 255))


@thing(4.6, 2.0)
def icebridge(im, d, k, _="1"):  # a bridge of blue ice, thin as a plank, with light in it
    b, o, p = pen(im, k); p([(.02, .3), (1.4, .2), (3.2, .22), (4.58, .3), (4.56, 1.5), (3.1, 1.4), (1.5, 1.42), (.04, 1.5)], (150, 206, 236), .82, 1.18); p([(.04, 1.5), (1.5, 1.42), (3.1, 1.4), (4.56, 1.5), (4.4, 1.72), (3.1, 1.56), (1.5, 1.58), (.2, 1.72)], (96, 158, 206), .8, 1.1)
    for a, c, w in (([(.3, .6), (1.3, .5), (2.2, .62)], (226, 246, 255), .05), ([(2.6, .9), (3.5, .8), (4.3, .92)], (226, 246, 255), .05), ([(1.1, 1.2), (1.9, 1.1)], (206, 236, 250), .04), ([(1.9, .24), (2.1, .7), (1.95, 1.0), (2.2, 1.4)], (104, 166, 212), .03), ([(3.3, .3), (3.2, .62), (3.5, .8)], (104, 166, 212), .03)): line(d, k, a, c, w)
    for x in (.5, 1.3, 2.4, 3.3, 4.0): p([(x, 1.56), (x + .16, 1.56), (x + .08, 1.86)], (190, 228, 246), .85, 1.1, 2)


@thing(1.5, 1.7)
def bigteapot(im, d, k, col="3f7f8a"):  # Nan's big teapot, on a little iron stove
    b, o, p = pen(im, k); b(.3, 1.0, 1.2, 1.62, (74, 72, 80), .05); b(.46, 1.18, 1.04, 1.44, (240, 150, 70), .04, .7, 1.2); [b(x, 1.16, x + .05, 1.46, (60, 58, 66), .01, .8, 1.1, 1) for x in (.6, .74, .88)]; b(.24, .94, 1.26, 1.06, (96, 94, 102), .03); teapot(im, d, k, .12, .98, 1.3, rgbof(col))


@thing(1.9, 2.3)
def swing(im, d, k, _="1"):  # a swing on a wooden frame
    b, o, p = pen(im, k)
    for x, s in ((.2, -1), (1.7, 1)): p([(x - .06, .16), (x + .06, .16), (x + s * .14 + .06, 2.24), (x + s * .14 - .06, 2.24)], WOOD)
    b(.06, .1, 1.84, .24, WOOD, .03); [line(d, k, [(x, .2), (x, 1.68)], INK, .06) or line(d, k, [(x, .2), (x, 1.68)], (214, 186, 132), .035) for x in (.68, 1.22)]; b(.58, 1.66, 1.32, 1.8, (196, 92, 70), .03)


@thing(1.2, 1.4)
def cage(im, d, k, _="1"):  # an iron cage with its door open and nobody in it
    b, o, p = pen(im, k); d.rectangle((.12 * k, .3 * k, 1.08 * k, 1.2 * k), fill=(40, 36, 46, 150)); b(.06, 1.14, 1.14, 1.34, IRON, .03); b(.06, .18, 1.14, .34, IRON, .03); [b(x, .3, x + .06, 1.2, (118, 122, 132), .02, .7, 1.3, 2) for x in (.1, .27, .44, .92, 1.04)]; p([(.6, .36), (.88, .46), (.88, 1.32), (.6, 1.16)], (74, 76, 86), .8, 1.1, 2); o(.5, .04, .7, .22, IRON, .7, 1.2, 3)


@thing(1.0, 3.4)
def ropeladder(im, d, k, _="1"):  # hanging down out of the light above, its end coiled on the floor
    b, o, p = pen(im, k); glowing(im, k, .5, .5, .45, (190, 240, 230), 90); d = ImageDraw.Draw(im)
    for x in (.24, .76): line(d, k, [(x, .04), (x + .03, 1.6), (x, 3.2)], INK, .1); line(d, k, [(x, .04), (x + .03, 1.6), (x, 3.2)], (214, 186, 132), .06)
    [b(.14, y, .86, y + .11, WOOD, .02, .7, 1.25, 3) for y in np.arange(.3, 3.2, .4)]


@thing(3.6, 1.7)
def mound(im, d, k, _="1"):  # old earth, dug over once and grown green, with a root across it
    b, o, p = pen(im, k); r = np.random.default_rng(12); P = [(1.8 - 1.75 * math.cos(t), 1.62 - 1.3 * math.sin(t) ** .8 * (1 + .05 * math.sin(t * 7))) for t in np.linspace(0, math.pi, 40)]; p(P, (128, 94, 66), .62, 1.25)
    for i in range(46): x = r.uniform(.4, 3.2); top = np.interp(x, [q[0] for q in P], [q[1] for q in P]); y = r.uniform(top + .12, 1.5); o(x - .05, y - .03, x + .05, y + .03, A.dim3((128, 94, 66), r.uniform(.7, 1.25)), .8, 1.2, 1)
    for i in range(60): x = r.uniform(.3, 3.3); top = np.interp(x, [q[0] for q in P], [q[1] for q in P]); line(d, k, [(x, top + .12), (x + r.uniform(-.08, .08), top - r.uniform(.02, .12))], ((104, 144, 80), (134, 168, 92), (84, 122, 74))[i % 3], .035)
    line(d, k, [(.2, 1.5), (.9, 1.12), (1.6, 1.2), (2.3, .98), (3.1, 1.3), (3.45, 1.56)], INK, .16); line(d, k, [(.2, 1.5), (.9, 1.12), (1.6, 1.2), (2.3, .98), (3.1, 1.3), (3.45, 1.56)], (112, 78, 54), .11); o(1.35, 1.24, 2.0, 1.6, (54, 38, 32), .8, 1.1, 3)


@thing(2.8, 7.2)
def mast(im, d, k, col="e8dcc0"):  # a ship's mast and full sail, seen from the deck
    c = rgbof(col); b, o, p = pen(im, k); b(1.28, .1, 1.52, 7.1, (140, 94, 58), .05); [b(.1, y, 2.7, y + .14, (112, 74, 46), .05) for y in (.7, 4.4)]; p([(.24, .84), (2.56, .84), (2.72, 2.6), (2.5, 4.42), (.3, 4.42), (.08, 2.6)], c, .74, 1.1); [line(d, k, [(x, .9), (x + (x - 1.4) * .16, 2.6), (x, 4.36)], A.dim3(c, .84), .025) for x in (.75, 1.4, 2.05)]
    p([(1.52, .16), (2.3, .3), (1.52, .5)], (196, 66, 54), .8, 1.2, 3); [line(d, k, [(x, 4.5), (1.4 + (x - 1.4) * .9, 6.8)], (92, 70, 48), .025) for x in (.2, 2.6)]


@thing(2, 1.9)
def wheel(im, d, k, _="1"):  # a ship's wheel on its stand
    b, o, p = pen(im, k); b(.82, .9, 1.18, 1.84, DARK, .04)
    for i in range(8): a = i * math.pi / 4; line(d, k, [(1, .84), (1 + math.cos(a) * .74, .84 + math.sin(a) * .74)], (112, 74, 46), .08)
    d.ellipse((.46 * k, .3 * k, 1.54 * k, 1.38 * k), outline=INK[:3], width=int(.17 * k)); d.ellipse((.48 * k, .32 * k, 1.52 * k, 1.36 * k), outline=(176, 120, 70), width=int(.12 * k)); o(.86, .7, 1.14, .98, BRASS)


@thing(5, 6.4)
def greatlens(im, d, k, lit="0"):  # the lighthouse lamp: rings of glass in a brass cage, on its turning iron stand
    b, o, p = pen(im, k); b(.9, 5.2, 4.1, 6.2, (74, 84, 96), .1); [o(1.1 + i * .62, 5.44, 1.5 + i * .62, 5.84, BRASS, .5, 1.3, 3) for i in range(5)]; b(.7, 4.9, 4.3, 5.3, BRASS, .06)
    if lit == "1": glowing(im, k, 2.5, 2.8, 2.2, (255, 220, 140), 150)
    p([(1.5, .55), (3.5, .55), (4.3, 1.9), (4.3, 3.8), (3.7, 4.95), (1.3, 4.95), (.7, 3.8), (.7, 1.9)], (176, 214, 226), .72, 1.18); q = ImageDraw.Draw(im, "RGBA")
    for i, y in enumerate((.95, 1.3, 1.62, 3.95, 4.25, 4.55)): w = 1.05 + .75 * math.sin(max(0, min(1, y / 5.2)) * math.pi); q.rounded_rectangle(((2.5 - w) * k, y * k, (2.5 + w) * k, (y + .2) * k), 14, fill=(236, 250, 252, 170), outline=(96, 140, 158, 255), width=4)
    for r in (.98, .78, .58, .38): q.ellipse(((2.5 - r) * k, (2.85 - r) * k, (2.5 + r) * k, (2.85 + r) * k), fill=(226, 246, 250, 90), outline=(92, 138, 158, 255), width=6)
    q.ellipse((2.28 * k, 2.63 * k, 2.72 * k, 3.07 * k), fill=(255, 244, 190) if lit == "1" else (246, 240, 214), outline=(150, 120, 60), width=6); q.polygon([(1.2 * k, 1.9 * k), (1.62 * k, 1.75 * k), (1.36 * k, 3.7 * k), (1.06 * k, 3.7 * k)], fill=(255, 255, 255, 110))
    for x0, x1, x2 in ((1.5, .7, 1.3), (2.05, 1.75, 1.95), (2.95, 3.25, 3.05), (3.5, 4.3, 3.7)): line(q, k, [(x0, .55), (x1, 1.9), (x1, 3.8), (x2, 4.95)], (150, 112, 52), .1); line(q, k, [(x0 - .02, .55), (x1 - .02, 1.9), (x1 - .02, 3.8)], (232, 196, 116), .035)
    b(1.3, .36, 3.7, .64, BRASS, .05); o(2.1, .02, 2.9, .5, BRASS)


@thing(4, 4.4)
def greatbell(im, d, k, _="1"):  # a bronze bell taller than a man, sunk a little into the floor, green with sea
    b, o, p = pen(im, k); r = np.random.default_rng(2); o(1.62, .06, 2.38, .7, (120, 96, 60)); p([(1.2, .7), (1.5, .42), (2.5, .42), (2.8, .7), (3.05, 1.7), (3.3, 2.9), (3.8, 3.7), (.2, 3.7), (.7, 2.9), (.95, 1.7)], (170, 122, 62), .4, 1.35, 6); o(.16, 3.4, 3.84, 4.16, (150, 104, 50), .5, 1.3, 6); o(.5, 3.58, 3.5, 4.04, (62, 44, 32), .8, 1.1, 3)
    [d.arc((x0 * k, y * k, x1 * k, (y + .5) * k), 15, 165, fill=(226, 180, 100), width=8) for x0, x1, y in ((1.12, 2.88, .62), (.92, 3.08, 1.6), (.62, 3.38, 2.7), (.56, 3.44, 2.8))]; _dabs(im, r, [(x, y, r.uniform(.1, .9)) for x, y in zip(r.uniform(.8, 3.2, 260), r.uniform(.6, 3.5, 260)) if abs(x - 2) < .8 + (y - .7) * .28 and r.random() < .55], [(84, 140, 120), (112, 168, 142)], .05, k); q = ImageDraw.Draw(im, "RGBA"); q.polygon([(1.35 * k, .8 * k), (1.62 * k, .76 * k), (1.4 * k, 2.9 * k), (1.02 * k, 2.9 * k)], fill=(255, 236, 180, 70))


@thing(5, 3.4)
def throne(im, d, k, _="1"):  # Umbrax's desk in the keep: papers, a cold lamp, a high-backed chair
    b, o, p = pen(im, k); p([(1.7, 2.2), (1.7, .5), (2.5, .06), (3.3, .5), (3.3, 2.2)], (74, 66, 92)); b(1.95, .7, 3.05, 2.1, (96, 72, 128), .1); b(.2, 1.7, 4.8, 2.2, (112, 100, 104), .04); b(.35, 2.18, 4.65, 3.3, (92, 82, 88), .03); [d.rectangle(((.6 + i * 1.35) * k, 2.4 * k, (1.65 + i * 1.35) * k, 3.12 * k), outline=(62, 54, 60), width=7) for i in range(3)]; ontop(im, k, .8, 1.96, "book"); ontop(im, k, 4.1, 1.98, "lamp"); [b(x, y, x + .5, y + .24, (232, 226, 212), .01, .9, 1.02, 2) for x, y in ((1.4, 1.74), (1.8, 1.82), (2.9, 1.76))]


@thing(4, 3.6)
def roothall(im, d, k, _="1"):  # great roots coming down through the roof
    r = np.random.default_rng(12)
    for i in range(9):
        x = r.uniform(.3, 3.7); pts = [(x + math.sin(t * 5 + i) * .16 * t + (x - 2) * t * .35, t * r.uniform(2.6, 3.5)) for t in np.linspace(0, 1, 16)]; w = r.uniform(.12, .3)
        for j in range(15): q = w * (1 - j / 17); d.line([(pts[j][0] * k, pts[j][1] * k), (pts[j + 1][0] * k, pts[j + 1][1] * k)], fill=(66, 48, 36), width=int(q * k * 1.3)); d.line([((pts[j][0] - q * .16) * k, pts[j][1] * k), ((pts[j + 1][0] - q * .16) * k, pts[j + 1][1] * k)], fill=(132, 100, 70), width=int(q * k * .55))


@thing(1.3, 1.2)
def mushrooms(im, d, k, col="6fd8c0"):  # they glow
    c = rgbof(col); glowing(im, k, .65, .6, .30, c, 120); b, o, p = pen(im, k)
    for x, y, q in ((.36, .78, .2), (.92, .84, .17), (.64, .56, .27)): b(x - q * .28, y, x + q * .28, min(1.16, y + q * 1.7), (226, 222, 200), .03, .7, 1.1, 3); p([(x + math.cos(a) * q, y + .04 - math.sin(a) * q * .85) for a in np.linspace(0, 3.14, 12)], c, .7, 1.25, 3); [o(x + dx * q - .025, y - .1 * q * 4 + abs(dx) * .06, x + dx * q + .025, y - .1 * q * 4 + abs(dx) * .06 + .04, (240, 255, 248), .9, 1.0, 1) for dx in (-.45, .05, .5)]


@thing(1.6, 1.7)
def spring(im, d, k, _="1"):  # a stone basin with water welling up
    b, o, p = pen(im, k); o(.06, .7, 1.54, 1.56, STONE); o(.2, .78, 1.4, 1.36, (70, 148, 176), .8, 1.25, 3); [d.arc(((.8 - q) * k, (1.05 - q * .45) * k, (.8 + q) * k, (1.05 + q * .45) * k), 0, 360, fill=(190, 230, 240), width=5) for q in (.16, .32, .46)]; [o(x - .05, y - .05, x + .05, y + .03, (226, 246, 250), .85, 1.1, 2) for x, y in ((.7, .98), (.88, 1.0), (.8, 1.08), (1.02, 1.12), (.56, 1.08))]


@thing(3.4, 2.3)
def rowboat(im, d, k, col="3f7a9a"):  # pulled up on the shore
    c = rgbof(col); b, o, p = pen(im, k); p([(.1, .9), (.5, 1.75), (1.1, 2.1), (2.5, 2.1), (3.0, 1.7), (3.32, .7), (2.6, 1.0), (.9, 1.05)], c); p([(.1, .9), (.9, 1.05), (2.6, 1.0), (3.32, .7), (2.6, .78), (.9, .8)], (112, 76, 50), .8, 1.1); [b(x, .84, x + .16, 1.06, WOOD, .01, .8, 1.2, 2) for x in (1.05, 1.8, 2.4)]; line(d, k, [(.35, 1.2), (.95, 1.36), (2.55, 1.32), (3.15, 1.0)], (240, 234, 216), .05); line(d, k, [(.7, .3), (2.4, 1.3)], (186, 140, 90), .06); o(.5, .14, .84, .42, (186, 140, 90))


@thing(3, 2.9)
def puffincliff(im, d, k, _="1"):  # a grassy ledge with puffins on it (lies flat against the cliff)
    b, o, p = pen(im, k)
    for x, y in ((.5, .9), (1.2, .6), (1.9, .95), (2.45, .55), (.95, 1.7), (1.75, 1.9), (2.5, 1.6)):
        b(x - .32, y + .3, x + .32, y + .44, (104, 134, 70), .06, .7, 1.2, 2); o(x - .13, y - .1, x + .13, y + .32, (40, 40, 48), .7, 1.3, 2); o(x - .08, y + .02, x + .1, y + .3, (246, 246, 244), .85, 1.05, 1); o(x - .1, y - .2, x + .12, y + .02, (40, 40, 48), .7, 1.3, 2); o(x - .05, y - .15, x + .12, y - .01, (244, 244, 242), .9, 1.02, 1); p([(x + .1, y - .13), (x + .24, y - .06), (x + .1, y)], (232, 110, 50), .8, 1.2, 1); d.ellipse(((x + .03) * k, (y - .1) * k, (x + .07) * k, (y - .06) * k), fill=(20, 20, 24))


@thing(1.6, 1.0)
def greypool(im, d, k, _="1"):  # Umbrax's pool: still, and the colour of nothing
    b, o, p = pen(im, k); o(.04, .1, 1.56, .94, (112, 108, 116)); o(.18, .2, 1.42, .82, (128, 130, 142), .8, 1.2, 3); [d.arc(((.8 - q) * k, (.52 - q * .42) * k, (.8 + q) * k, (.52 + q * .42) * k), 190, 320, fill=(196, 198, 210), width=4) for q in (.2, .38, .52)]


@thing(1.0, 1.75)
def bigdoor(im, d, k, arg="8a5a34"):  # a door in a stone arch; -dark: grey, shut and unfriendly
    c = rgbof(arg.split("-")[0]); b, o, p = pen(im, k); d.pieslice((.02 * k, .06 * k, .98 * k, 1.1 * k), 180, 360, fill=INK); p([(.03, .6), (.1, .3), (.3, .12), (.5, .07), (.7, .12), (.9, .3), (.97, .6), (.97, 1.72), (.03, 1.72)], (142, 136, 134)); p([(.16, .62), (.22, .4), (.36, .26), (.5, .22), (.64, .26), (.78, .4), (.84, .62), (.84, 1.72), (.16, 1.72)], c, .6, 1.2); d = ImageDraw.Draw(im)
    [line(d, k, [(x, .34), (x, 1.7)], A.dim3(c, .6), .025) for x in (.33, .5, .67)]; [b(.17, y, .83, y + .09, IRON, .01, .6, 1.4, 2) for y in (.7, 1.36)]; o(.68, 1.02, .78, 1.12, BRASS, .6, 1.4, 2)


@thing(1.0, 1.7)
def mirror(im, d, k, _="1"):  # a round mirror on a brass stand, for bending light
    b, o, p = pen(im, k); b(.44, .8, .56, 1.6, BRASS, .02); b(.24, 1.52, .76, 1.66, BRASS, .05); d.ellipse((.1 * k, .08 * k, .9 * k, .92 * k), fill=INK); o(.12, .1, .88, .9, BRASS); o(.2, .18, .8, .82, (190, 218, 230), .85, 1.15, 2); ImageDraw.Draw(im).polygon([(.32 * k, .6 * k), (.58 * k, .24 * k), (.68 * k, .3 * k), (.42 * k, .7 * k)], fill=(248, 252, 255))


@thing(4, 2.0)
def vents(im, d, k, _="1"):  # hot water coming up through the rock in four steaming bubbling pools
    b, o, p = pen(im, k)
    for x, y, q in ((.5, 1.4, .42), (1.5, 1.2, .5), (2.55, 1.35, .46), (3.45, 1.2, .44)): o(x - q, y - q * .55, x + q, y + q * .6, (104, 96, 92), .55, 1.2); o(x - q * .76, y - q * .4, x + q * .76, y + q * .4, (72, 186, 196), .85, 1.25, 3); [d.arc(((x - w) * k, (y - w * .4) * k, (x + w) * k, (y + w * .4) * k), 0, 360, fill=(190, 236, 238), width=4) for w in (q * .25, q * .5)]
    g = Image.new("RGBA", im.size, (255, 255, 255, 0)); e = ImageDraw.Draw(g); [e.ellipse(((x + j * .05 - .2 - j * .04) * k, (y - .4 - j * .26) * k, (x + j * .05 + .2 + j * .04) * k, (y - .02 - j * .26) * k), fill=(255, 255, 255, 110 - j * 26)) for x, y in ((.5, 1.4), (1.5, 1.2), (2.55, 1.35), (3.45, 1.2)) for j in range(4)]; im.alpha_composite(g.filter(ImageFilter.GaussianBlur(k * .09)))


@thing(20, 10)
def deck(im, d, k, _="1"):  # Captain Ami's ship from above: her whole deck, on the tiles where Lee can walk (ship, 20 x 10)
    b, o, p = pen(im, k); top = [(1.7, 5.5), (2.0, 4.1), (3.2, 2.8), (5.2, 1.9), (9, 1.7), (13, 1.8), (16, 2.6), (17.6, 3.7), (18.3, 5.0), (18.3, 5.6)]; bot = [(17.8, 6.3), (16, 7.3), (13.5, 8.05), (9, 8.2), (5.2, 8.1), (3.2, 7.2), (2.0, 6.4)]
    from scipy.interpolate import splev, splprep
    x, y = splev(np.linspace(0, 1, 160), splprep(np.array(top + bot + top[:1]).T, s=.02, per=True)[0]); out = list(zip(x, y)); w = Image.new("RGBA", im.size, (0, 0, 0, 0)); ImageDraw.Draw(w).polygon([(a * k, (e + .55) * k) for a, e in out], fill=(16, 40, 60, 150)); im.alpha_composite(w.filter(ImageFilter.GaussianBlur(k * .3)))
    p([(a, e + .42) for a, e in out], (120, 62, 44), .5, 1.1, 8); p(out, (196, 146, 92), .9, 1.12, 8); m = Image.new("L", im.size, 0); ImageDraw.Draw(m).polygon([(a * k, e * k) for a, e in out], fill=255); r = np.random.default_rng(6); lay = Image.new("RGBA", im.size, (0, 0, 0, 0)); e = ImageDraw.Draw(lay)
    for i in range(34):
        y0 = 1.4 + i * .21; [e.rectangle((x0 * k, y0 * k, (x0 + 2.6) * k, (y0 + .21) * k), fill=(90, 54, 28, int(r.integers(0, 46)))) for x0 in np.arange(-r.uniform(0, 2.6), 20, 2.6)]; e.line((0, y0 * k, 20 * k, y0 * k), fill=(104, 66, 38, 255), width=5); [e.line((x0 * k, y0 * k, x0 * k, (y0 + .21) * k), fill=(104, 66, 38, 255), width=5) for x0 in r.uniform(1, 19, 5)]
    im.paste(Image.alpha_composite(im, lay), (0, 0), m); d = ImageDraw.Draw(im); d.line([(a * k, e * k) for a, e in out + out[:2]], fill=INK, width=int(.3 * k), joint="curve"); d.line([(a * k, e * k) for a, e in out + out[:2]], fill=(150, 98, 60), width=int(.21 * k), joint="curve"); d.line([(a * k, (e - .05) * k) for a, e in out + out[:2]], fill=(198, 146, 94), width=int(.06 * k), joint="curve")
    for i in range(0, 160, 5): o(out[i][0] - .09, out[i][1] - .1, out[i][0] + .09, out[i][1] + .08, (214, 164, 104), .7, 1.2, 2)
    b(17.6, 3.95, 19.9, 5.95, WOOD, .02, .85, 1.1, 5); [line(ImageDraw.Draw(im), k, [(x, 4.0), (x, 5.9)], (104, 66, 38), .04) for x in np.arange(17.9, 19.9, .3)]


@thing(1.5, 1.5)
def capstan(im, d, k, _="1"):  # the drum that winds up the anchor, a rope round it
    b, o, p = pen(im, k); b(.3, .5, 1.2, 1.36, (138, 92, 56), .1); [d.arc((.3 * k, (.6 + i * .12) * k, 1.2 * k, (.84 + i * .12) * k), 0, 180, fill=(216, 182, 120), width=16) for i in range(4)]; [line(ImageDraw.Draw(im), k, [(.75, .5), (.75 + math.cos(a) * .72, .5 + math.sin(a) * .3)], (112, 74, 46), .08) for a in np.linspace(.3, 6.58, 7)[:-1]]; o(.36, .28, 1.14, .68, (176, 120, 70))


@thing(1.3, 2.0)
def dummy(im, d, k, _="1"):  # a straw practice post, much hit
    b, o, p = pen(im, k); b(.58, 1.2, .72, 1.94, DARK, .02); b(.08, .74, 1.22, .86, DARK, .03); b(.36, .56, .94, 1.4, (222, 184, 104), .14); o(.42, .1, .88, .56, (226, 192, 120)); [line(d, k, [(.36, y), (.94, y)], (150, 98, 54), .05) for y in (.72, 1.2)]; o(.47, .82, .83, 1.14, (240, 234, 216), .85, 1.05, 2); o(.54, .88, .76, 1.08, (204, 66, 54), .85, 1.1, 1); d.ellipse((.54 * k, .27 * k, .6 * k, .34 * k), fill=INK); d.ellipse((.7 * k, .27 * k, .76 * k, .34 * k), fill=INK); d.arc((.55 * k, .32 * k, .75 * k, .47 * k), 20, 160, fill=INK, width=6)


@thing(2.8, 5.4)
def lookout(im, d, k, _="1"):  # the watchtower: a timber platform on tall legs, with a ladder, a roof and a flag
    b, o, p = pen(im, k); [line(d, k, [(x0, 2.6), (x1, 5.3)], INK, .2) or line(d, k, [(x0, 2.6), (x1, 5.28)], (150, 104, 64), .13) for x0, x1 in ((.55, .25), (2.25, 2.55), (.95, .85), (1.85, 1.95))]; [line(d, k, q, (120, 80, 50), .08) for q in ([(.45, 3.3), (2.45, 4.5)], [(2.35, 3.3), (.35, 4.5)])]
    [line(d, k, [(x, 2.6), (x, 5.3)], (188, 136, 84), .07) for x in (1.2, 1.6)]; [line(d, k, [(1.2, y), (1.6, y)], (188, 136, 84), .06) for y in np.arange(2.8, 5.3, .24)]
    b(.35, .95, 2.45, 2.1, (92, 66, 52), .02); [b(x, .9, x + .14, 2.5, (150, 104, 64), .02, .7, 1.2, 3) for x in (.32, 2.34)]; b(1.05, 1.2, 1.75, 2.1, (255, 214, 130), .04, .85, 1.1, 3); [b(.24 + i * .39, 1.98, .24 + i * .39 + .36, 2.56, (176, 124, 76), .02, .7, 1.2, 3) for i in range(6)]; b(.14, 2.5, 2.66, 2.72, DARK, .02); b(.14, 1.9, 2.66, 2.04, (190, 138, 86), .02, .7, 1.2, 3)
    p([(.1, 1.02), (.7, .4), (2.1, .4), (2.7, 1.02)], (190, 84, 56)); [line(d, k, [(.1 + i * .33, 1.0), (.7 + i * .2, .42)], (140, 58, 42), .02) for i in range(1, 8)]; b(1.36, .02, 1.42, .44, DARK, .0, .8, 1.2, 1); p([(1.42, .04), (1.9, .14), (1.42, .26)], (232, 178, 58), .8, 1.2, 2)


@thing(4.2, 4.6)
def sailboat(im, d, k, col="2f6a8a"):  # Captain Ami's little boat, sails up
    b, o, p = pen(im, k); g = Image.new("RGBA", im.size, (0, 0, 0, 0)); ImageDraw.Draw(g).ellipse((.4 * k, 3.7 * k, 4.0 * k, 4.5 * k), fill=(12, 60, 84, 130)); im.alpha_composite(g.filter(ImageFilter.GaussianBlur(k * .1))); b(1.98, .1, 2.1, 3.5, DARK, .02); p([(2.16, .3), (3.7, 2.86), (2.16, 3.0)], (250, 242, 222), .8, 1.05); p([(1.92, .5), (.7, 2.86), (1.92, 2.98)], (232, 178, 78), .75, 1.1); [line(d, k, [(2.18, y), (2.18 + (y - .3) * .58, y + .02)], (212, 200, 172), .02) for y in (1.1, 1.8, 2.4)]
    p([(.2, 3.1), (4.05, 3.1), (3.4, 4.1), (.95, 4.1)], rgbof(col)); p([(.2, 3.02), (4.05, 3.02), (3.98, 3.22), (.28, 3.22)], (240, 230, 206), .8, 1.05); line(d, k, [(.6, 3.62), (3.7, 3.62)], (240, 230, 206), .06); [o(x, 3.36, x + .2, 3.54, (60, 50, 50), .8, 1.2, 2) for x in (1.2, 2.0, 2.8)]; p([(2.04, .08), (2.6, .2), (2.04, .34)], (204, 66, 54), .8, 1.2, 2)


@thing(3.0, 2.3)
def wellsplit(im, d, k, _="1"):  # the town well in two halves, its little roof on the ground
    b, o, p = pen(im, k); r = np.random.default_rng(4); g = Image.new("RGBA", im.size, (0, 0, 0, 0)); ImageDraw.Draw(g).ellipse((.2 * k, 1.6 * k, 2.8 * k, 2.26 * k), fill=(40, 30, 24, 110)); im.alpha_composite(g.filter(ImageFilter.GaussianBlur(k * .07)))
    w = Image.new("RGBA", im.size, (0, 0, 0, 0)); q = ImageDraw.Draw(w); B, O, P = pen(w, k)
    for x in (.72, 2.02): line(q, k, [(x, 1.1), (x, .16)], INK, .15); line(q, k, [(x, 1.1), (x, .16)], (150, 104, 64), .09)
    B(.6, 1.0, 2.2, 1.98, STONE, .1, .7, 1.05)
    for i in range(3):
        y = 1.1 + i * .29; x = .64 + (i % 2) * .1
        while x < 2.05: v = min(r.uniform(.26, .4), 2.16 - x); B(x, y, x + v - .03, y + .26, tuple(int(c) for c in np.array([(176, 164, 146), (154, 158, 164), (190, 160, 124)][int(r.integers(3))]) * r.uniform(.92, 1.08)), .06, .75, 1.2, 3); x += v
    O(.52, .82, 2.28, 1.24, (190, 180, 164), .75, 1.2); O(.72, .9, 2.08, 1.15, (46, 40, 42), .8, 1.1, 2)
    zig = [(1.42, 0), (1.42, .8), (1.3, 1.0), (1.48, 1.2), (1.32, 1.45), (1.46, 1.7), (1.36, 2.3)]  # split down the middle, and the halves lean apart
    for s, far in ((-1, 0), (1, 3)):
        m = Image.new("L", im.size, 0); ImageDraw.Draw(m).polygon([(x * k, y * k) for x, y in [(far, 0)] + zig + [(far, 2.3)]], fill=255); h = Image.new("RGBA", im.size, (0, 0, 0, 0)); h.paste(w, (0, 0), m); im.alpha_composite(h.rotate(-7 * s, Image.BICUBIC, center=((1.4 + s * .7) * k, 1.98 * k), translate=(int(s * .13 * k), 0)))
    p([(1.9, 1.62), (2.86, 1.3), (2.96, 1.94), (2.0, 2.16)], (190, 84, 56)); [line(d, k, [(1.9 + i * .19, 1.62 - i * .064), (2.0 + i * .19, 2.16 - i * .044)], (140, 58, 42), .025) for i in range(1, 5)]
    [b(x, y, x + w, y + w * .7, c, .05, .7, 1.2, 3) for x, y, w, c in ((.06, 1.96, .26, (176, 164, 146)), (.5, 2.04, .24, (154, 158, 164)), (1.2, 2.0, .3, (190, 160, 124)), (1.62, 2.08, .2, (154, 158, 164)), (1.32, 1.76, .2, (176, 164, 146)))]


@thing(3.4, 1.9)
def crater(im, d, k, lit="1"):  # where a piece of star came down: scorched earth thrown up in a ring
    b, o, p = pen(im, k); r = np.random.default_rng(6)
    if lit == "1": glowing(im, k, 1.7, .95, .62, (255, 214, 96), 150)
    o(.3, .42, 3.1, 1.7, (118, 92, 70), .75, 1.2); o(.52, .54, 2.88, 1.52, (78, 60, 50), .7, 1.1, 2); o(.8, .7, 2.6, 1.42, (48, 38, 38), .8, 1.1, 2)
    for i in range(26): a = i / 26 * 6.28 + r.uniform(-.1, .1); w = r.uniform(.1, .24); x, y = 1.7 + math.cos(a) * 1.32, 1.05 + math.sin(a) * .6; o(x - w / 2, y - w * .4, x + w / 2, y + w * .4, [(140, 116, 92), (112, 92, 78), (156, 136, 112)][i % 3], .65, 1.25, 2)
    if lit == "1": glowing(im, k, 1.7, 1.02, .5, (255, 220, 110), 190)
    c = (255, 220, 104) if lit == "1" else (140, 142, 150); p([(1.7 + math.sin(i * .628) * q * .34, 1.0 - math.cos(i * .628) * q * .32) for i in range(10) for q in [1 if i % 2 == 0 else .5]], c, .82, 1.25, 3)


@thing(2, 8)
def runner(im, d, k, col="4a3a78"):  # a long carpet up to somebody important
    b, o, p = pen(im, k); c = rgbof(col); b(.1, .06, 1.9, 7.94, c, .02, .86, 1.08); q = ImageDraw.Draw(im); gold = (196, 176, 132)
    for m, w in ((.2, 6), (.3, 3)): q.rectangle((m * k, m * k * .8, (2 - m) * k, (8 - m * .8) * k), outline=gold, width=w)
    for i in range(7): y = 1 + i; q.polygon([(1 * k, (y - .22) * k), (1.2 * k, y * k), (1 * k, (y + .22) * k), (.8 * k, y * k)], fill=A.dim3(c, .6), outline=gold, width=3)


@thing(19, 12)
def icelake(im, d, k, _="1"):  # a whole lake frozen over: snow banked round it, cracks and skate marks in the ice
    r = np.random.default_rng(8); ring = lambda q: [((9.5 + (8.6 * q) * math.cos(t) * (1 + .05 * math.sin(3 * t + 1) + .03 * math.sin(5 * t))) * k, (6 + (5.5 * q) * math.sin(t) * (1 + .06 * math.sin(2 * t + 2) + .03 * math.sin(7 * t))) * k) for t in np.linspace(0, 6.283, 90)]
    soft = Image.new("RGBA", im.size, (150, 176, 204, 0)); ImageDraw.Draw(soft).polygon(ring(1.03), fill=(150, 176, 204, 190)); im.alpha_composite(soft.filter(ImageFilter.GaussianBlur(k * .1)))
    n = lambda s: np.asarray(Image.fromarray(r.standard_normal((max(2, im.height // s), max(2, im.width // s))).astype(np.float32)).resize(im.size, Image.BICUBIC)); t = np.clip(n(int(k * 1.6)) * .25 + n(int(k * .5)) * .1, -1, 1)[..., None]
    ice = np.array([196, 222, 234]) + t * np.array([26, 18, 12]); a = Image.fromarray(np.clip(ice, 0, 255).astype(np.uint8)).convert("RGBA"); m = Image.new("L", im.size, 0); ImageDraw.Draw(m).polygon(ring(.985), fill=255); m = m.filter(ImageFilter.GaussianBlur(k * .03)); L = Image.new("RGBA", im.size, (0, 0, 0, 0)); q = ImageDraw.Draw(L)
    for i in range(26):  # cracks that fork
        x, y, h = r.uniform(3, 16) * k, r.uniform(2, 10) * k, r.uniform(0, 6.28)
        for j in range(int(r.integers(3, 8))): X, Y = x + math.cos(h) * k * .5, y + math.sin(h) * k * .32; q.line((x, y, X, Y), fill=(236, 248, 252, 200), width=max(2, int(k * .025))); q.line((x, y + k * .03, X, Y + k * .03), fill=(120, 164, 190, 110), width=max(1, int(k * .015))); x, y = X, Y; h += r.uniform(-.8, .8)
    for i in range(9): x, y, w = r.uniform(4, 14), r.uniform(2.5, 9), r.uniform(1.2, 2.6); q.arc((x * k, y * k, (x + w) * k, (y + w * .6) * k), int(r.integers(0, 180)), int(r.integers(200, 330)), fill=(240, 250, 253, 150), width=max(2, int(k * .03)))
    a.alpha_composite(L); im.paste(a, (0, 0), Image.fromarray((np.asarray(m) * (np.asarray(m) > 0)).astype(np.uint8)))


@thing(3.8, 5)
def seaarch(im, d, k, _="1"):  # two legs of rock with the sky between them: he walks through underneath
    r = np.random.default_rng(2); C = (150, 134, 114)
    out = [(.06, 4.9), (.0, 3.4), (.2, 2.0), (.5, 1.0), (1.1, .4), (1.9, .12), (2.8, .3), (3.4, .9), (3.7, 2.1), (3.78, 3.5), (3.72, 4.9), (2.66, 4.9), (2.62, 3.6), (2.5, 2.5), (2.2, 1.9), (1.8, 1.8), (1.4, 2.1), (1.2, 2.9), (1.16, 4.9)]
    shade(im, (0, 0, 3.8 * k, 5 * k), C, lambda m: m.polygon([(x * k, y * k) for x, y in out], fill=255), .5, 1.25, 5); m = im.getchannel("A"); L = Image.new("RGBA", im.size, (0, 0, 0, 0)); q = ImageDraw.Draw(L)
    for i in range(12): y = .35 + i * .4; q.line([(x * k, (y + .16 * math.sin(x * 2.2 + i) + r.uniform(-.03, .03)) * k) for x in np.linspace(0, 3.8, 24)], fill=(84, 70, 60, 150), width=int(k * .035)); q.line([(x * k, (y + .05 + .16 * math.sin(x * 2.2 + i)) * k) for x in np.linspace(0, 3.8, 24)], fill=(206, 190, 164, 110), width=int(k * .03))
    for x, y in ((.7, .85), (1.5, .3), (2.4, .22), (3.1, .7)): q.ellipse(((x - .3) * k, (y - .1) * k, (x + .3) * k, (y + .12) * k), fill=(112, 150, 72, 255))
    im.paste(Image.alpha_composite(im, L), (0, 0), m)


@thing(4, 2.4)
def drynet(im, d, k, col="3f7f8a"):  # a fishing net spread on the sand to dry, corks along one edge
    c = rgbof(col); L = Image.new("RGBA", im.size, (0, 0, 0, 0)); q = ImageDraw.Draw(L); at = lambda u, v: ((.25 + 3.5 * u + .22 * math.sin(v * 5 + 1) + .1 * math.sin(u * 9)) * k, (.3 + 1.75 * v + .2 * math.sin(u * 5.5) + .06 * math.sin(v * 11 + u * 4)) * k)
    for i in range(0, 25):
        for a, b in ((0, 1), (1, 0)): pts = [at(i / 24 + (t if a == 0 else -t) * .5, t) for t in np.linspace(0, 1, 18) if 0 <= i / 24 + (t if a == 0 else -t) * .5 <= 1]; len(pts) > 1 and q.line(pts, fill=c + (215,), width=max(2, int(k * .025)))
    for v in (0, 1): q.line([at(u, v) for u in np.linspace(0, 1, 40)], fill=(214, 190, 140, 255), width=int(k * .06))
    for u in (0, 1): q.line([at(u, v) for v in np.linspace(0, 1, 30)], fill=(214, 190, 140, 255), width=int(k * .045))
    for u in np.linspace(.04, .96, 9): x, y = at(u, 0); q.ellipse((x - k * .11, y - k * .08, x + k * .11, y + k * .09), fill=(216, 112, 62, 255), outline=(120, 56, 34, 255), width=max(1, int(k * .02)))
    sh = Image.new("RGBA", im.size, (70, 48, 26, 0)); sh.putalpha(L.getchannel("A").point(lambda v: v // 3)); im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(k * .03)), (0, int(k * .06))); im.alpha_composite(L)


@thing(1.6, 2.6)
def wallcrack(im, d, k, _="1"):  # a crack in the great wall, just wide enough for one person, with cold light behind it
    r = np.random.default_rng(6); mid = [(.8 + r.uniform(-.13, .13), y) for y in np.linspace(.06, 2.56, 12)]; wide = lambda y: .02 + .17 * (y / 2.56) ** 1.3
    side = lambda m, s, j: [(x + s * wide(y) * m + r.uniform(-j, j), y) for x, y in mid]; poly = lambda q, pts, c: q.polygon([(x * k, y * k) for x, y in pts], fill=c)
    g = Image.new("RGBA", im.size, (184, 170, 255, 0)); q = ImageDraw.Draw(g); q.line([(x * k, y * k) for x, y in mid], fill=(184, 170, 255, 150), width=int(k * .34)); im.alpha_composite(g.filter(ImageFilter.GaussianBlur(k * .13))); d = ImageDraw.Draw(im)
    poly(d, side(1.55, -1, .02) + side(1.55, 1, .02)[::-1], (44, 40, 52)); poly(d, side(1, -1, .01) + side(1, 1, .01)[::-1], (96, 84, 150)); poly(d, side(.45, -1, .0) + side(.45, 1, .0)[::-1], (224, 218, 255))
    for i in range(9):  # smaller cracks running off it through the blocks
        x, y = mid[int(r.integers(1, 11))]; s_ = 1 if i % 2 else -1; pts = [(x + s_ * wide(y), y)]
        for _i in range(4): x, y = pts[-1]; pts.append((x + s_ * r.uniform(.04, .14), y + r.uniform(-.12, .1)))
        d.line([(x * k, y * k) for x, y in pts], fill=(48, 44, 56), width=max(2, int(k * .022)))


@thing(3.2, 2.2)
def omelette(im, d, k, _="1"):  # Daddy's giant pan, on stones over embers, with eight thousand eggs in it
    r = np.random.default_rng(3); b, o, p = pen(im, k); el = lambda x, y, a, c, col, **e: ImageDraw.Draw(im).ellipse(((x - a) * k, (y - c) * k, (x + a) * k, (y + c) * k), fill=col, **e)
    for x in np.linspace(.3, 2.9, 8): el(x, 1.86 + .12 * math.sin(x * 2), .17, .13, (112, 106, 100), outline=(60, 54, 52), width=3)
    for i in range(26): el(r.uniform(.5, 2.7), r.uniform(1.72, 1.98), .05, .035, [(255, 170, 60), (236, 96, 40), (255, 220, 120)][i % 3])
    el(1.6, 1.12, 1.5, .84, (44, 44, 50)); el(1.6, 1.0, 1.5, .82, (86, 86, 94)); el(1.6, 1.02, 1.38, .72, (36, 36, 40)); el(1.6, 1.06, 1.28, .64, (214, 150, 48)); el(1.6, 1.02, 1.25, .61, (250, 206, 84))
    for i in range(70): a, q = r.uniform(0, 6.28), r.uniform(0, .95) ** .5; x, y = 1.6 + 1.15 * q * math.cos(a), 1.02 + .54 * q * math.sin(a); c = [(86, 148, 66), (232, 170, 60), (255, 232, 150), (196, 74, 56)][i % 4]; el(x, y, r.uniform(.02, .06), r.uniform(.015, .04), c)


OURS = {n: v for n, v in A.MADE.items() if getattr(v[2], "__module__", "") == __name__}


if __name__ == "__main__":
    import sys
    if sys.argv[1:] == ["--props"]:  # the story's own things, for the actors who are things
        for f, n, h in (("wellbroken", "wellsplit", 260), ("starcrater", "crater", 220), ("starcrater-grey", "crater:0", 220)): q = A.picture("made/" + n); q.resize((round(q.width * h / q.height), h), Image.LANCZOS).save(f"public-godlee/painted/people/{f}.webp", quality=90, method=6)
        sys.exit()
    names = sys.argv[2:] or [n for n, v in A.MADE.items() if getattr(v[2], "__module__", "") == __name__]; S = Image.new("RGB", (1900, 230 * math.ceil(len(names) / 10)), (150, 166, 128)); d = ImageDraw.Draw(S)
    for i, n in enumerate(names): q = A.made(n).copy(); q.thumbnail((184, 206)); S.paste(q, (i % 10 * 190 + 3, i // 10 * 230 + 18), q); d.text((i % 10 * 190 + 3, i // 10 * 230 + 3), n, fill=(0, 0, 0))
    S.save(sys.argv[1], quality=90)
