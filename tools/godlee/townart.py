"""More things painted in code, for the medium towns (Higglebridge and Tidewhistle). Loaded by cityart.made() the first time a
town asks for one: "made/pumpkin", "made/swan"... Same tools and same look as cityart.py."""
import math
import numpy as np
from PIL import ImageDraw
from cityart import CLOTH, INK, shade, thing

WOOD, DARK, BRASS, IRON = (164, 112, 64), (104, 66, 38), (214, 166, 66), (120, 118, 122)


def ell(im, k, x, y, rx, ry, col, dark=.6, lite=1.25, line=4):
    shade(im, ((x - rx) * k - 9, (y - ry) * k - 9, (x + rx) * k + 9, (y + ry) * k + 9), col, lambda m: m.ellipse(((x - rx) * k, (y - ry) * k, (x + rx) * k, (y + ry) * k), fill=255), dark, lite, line)
def poly(im, k, pts, col, dark=.65, lite=1.2, line=4):
    p = [(x * k, y * k) for x, y in pts]; xs, ys = [q[0] for q in p], [q[1] for q in p]
    shade(im, (min(xs) - 9, min(ys) - 9, max(xs) + 9, max(ys) + 9), col, lambda m: m.polygon(p, fill=255), dark, lite, line)
def box(im, k, x0, y0, x1, y1, col, r=.05, dark=.65, lite=1.2):
    shade(im, (x0 * k - 9, y0 * k - 9, x1 * k + 9, y1 * k + 9), col, lambda m: m.rounded_rectangle((x0 * k, y0 * k, x1 * k, y1 * k), r * k, fill=255), dark, lite)
def eye(im, k, x, y, r=.035): d = ImageDraw.Draw(im); d.ellipse(((x - r) * k, (y - r) * k, (x + r) * k, (y + r) * k), fill=(34, 24, 20)); d.ellipse(((x - r * .5) * k, (y - r * .7) * k, (x + r * .1) * k, (y - r * .1) * k), fill=(255, 255, 255))


def bird(im, k, x, y, s, col=(242, 236, 222), bill=(238, 150, 46)):
    """A duck sitting down, facing left. x, y: the middle of its bottom edge; s: how long it is."""
    poly(im, k, [(x + s * .28, y - s * .34), (x + s * .58, y - s * .52), (x + s * .46, y - s * .16)], col)
    ell(im, k, x + s * .04, y - s * .24, s * .44, s * .24, col); ell(im, k, x + s * .12, y - s * .27, s * .25, s * .13, tuple(int(c * .86) for c in col), line=3)
    poly(im, k, [(x - s * .42, y - s * .66), (x - s * .66, y - s * .56), (x - s * .4, y - s * .52)], bill, line=3); ell(im, k, x - s * .3, y - s * .6, s * .18, s * .17, col); eye(im, k, x - s * .35, y - s * .64, s * .035)


@thing(3, 2.9)
def pumpkin(im, d, k, crew="1"):  # Big Maureen; with "1", her crew is on board
    top = .95
    for i in (-2, 2, -1, 1, 0): ell(im, k, 1.5 + i * .42, top + .98, .62 - abs(i) * .05, .9 - abs(i) * .06, (236, 128, 38), .55, 1.3, 5)
    poly(im, k, [(1.4, top + .2), (1.36, top - .14), (1.58, top - .2), (1.62, top + .2)], (106, 136, 62)); poly(im, k, [(1.6, top + .1), (2.0, top - .06), (2.2, top + .16), (1.9, top + .26)], (92, 142, 66))
    if crew == "1":
        bird(im, k, 1.3, top + .22, .85)
        for x in (.62, .92, 1.75, 2.05, 2.34): bird(im, k, x, top + .3 + abs(x - 1.5) * .12, .32, (250, 214, 84))
    elif crew == "2":  # her rosette
        poly(im, k, [(1.36, 2.0), (1.28, 2.55), (1.46, 2.42), (1.5, 2.0)], (196, 52, 58)); poly(im, k, [(1.54, 2.0), (1.6, 2.42), (1.76, 2.55), (1.66, 2.0)], (196, 52, 58)); ell(im, k, 1.52, 1.95, .3, .3, (206, 60, 66)); ell(im, k, 1.52, 1.95, .17, .17, (248, 226, 150))


@thing(1.1, .95)
def duck(im, d, k, col="f2ece0"): bird(im, k, .6, .88, .85, tuple(int(col[i:i + 2], 16) for i in (0, 2, 4)))


@thing(2.4, 1)
def ducklings(im, d, k, _="1"):
    bird(im, k, .62, .9, .85)
    for x in (1.28, 1.64, 2.0): bird(im, k, x, .92, .34, (250, 214, 84))


@thing(1.5, 1.5)
def swan(im, d, k, _="1"):
    w = (246, 244, 238); poly(im, k, [(1.0, .95), (1.44, .62), (1.38, 1.15)], w, .8, 1.05); ell(im, k, .86, 1.12, .52, .32, w, .78, 1.06); ell(im, k, .96, 1.05, .34, .2, (226, 226, 226), .85, 1.06, 3)
    pts = [(.46, 1.05), (.34, .82), (.42, .56), (.5, .4), (.4, .3)]
    for col, g in ((INK, .21), (w, .16)):
        for (ax, ay), (bx, by) in zip(pts, pts[1:]):
            for i in range(9): x, y = ax + (bx - ax) * i / 8, ay + (by - ay) * i / 8; ImageDraw.Draw(im).ellipse(((x - g / 2) * k, (y - g / 2) * k, (x + g / 2) * k, (y + g / 2) * k), fill=col)
    poly(im, k, [(.3, .22), (.04, .36), (.3, .38)], (234, 128, 44), line=3); ell(im, k, .38, .29, .13, .12, w, .85, 1.05, 3); eye(im, k, .33, .27, .025)


@thing(5, 2.4)
def barge(im, d, k, col="3a7a8a"):  # a canal boat, moored
    c = tuple(int(col[i:i + 2], 16) for i in (0, 2, 4)); poly(im, k, [(.1, 1.15), (4.9, 1.15), (4.6, 2.0), (4.3, 2.2), (.7, 2.2), (.35, 2.0)], c, .55, 1.25, 6)
    box(im, k, 1.0, .5, 3.7, 1.2, (188, 72, 54)); box(im, k, .9, .36, 3.8, .58, (232, 206, 150)); d = ImageDraw.Draw(im); d.line((.24 * k, 1.42 * k, 4.78 * k, 1.42 * k), fill=(244, 214, 120), width=16)
    for x in (1.35, 1.95, 2.55, 3.15): d.ellipse((x * k, .72 * k, (x + .3) * k, 1.02 * k), fill=(120, 190, 210), outline=(244, 214, 120), width=9)
    box(im, k, 4.0, .35, 4.12, 1.2, IRON); box(im, k, .45, .95, .85, 1.2, (240, 180, 60)); ell(im, k, .65, .9, .22, .14, (92, 142, 66))


@thing(2, 1.5)
def bench(im, d, k, _="1"):
    for x in (.22, 1.62): box(im, k, x, .6, x + .16, 1.45, IRON)
    for y in (.15, .4): box(im, k, .08, y, 1.92, y + .18, WOOD)
    box(im, k, .04, .8, 1.96, 1.04, WOOD)


@thing(2.4, 3)
def clockwork(im, d, k, _="1"):  # the inside of Old Backwards: face, cogs and pendulum
    box(im, k, .1, .1, 2.3, 2.95, (120, 80, 48)); box(im, k, .28, 1.4, 2.12, 2.8, (62, 42, 34)); ell(im, k, 1.2, .8, .6, .6, (244, 234, 206), .85, 1.05); d = ImageDraw.Draw(im)
    for i in range(12): a = i * math.pi / 6; x, y = 1.2 + math.sin(a) * .48, .8 - math.cos(a) * .48; d.ellipse(((x - .03) * k, (y - .03) * k, (x + .03) * k, (y + .03) * k), fill=INK)
    d.line((1.2 * k, .8 * k, 1.2 * k, .42 * k), fill=INK, width=18); d.line((1.2 * k, .8 * k, 1.42 * k, .95 * k), fill=INK, width=22)
    for x, y, r in ((.62, 1.75, .26), (1.86, 1.7, .2), (1.84, 2.25, .3)):
        for i in range(10): a = i * math.pi / 5; ell(im, k, x + math.sin(a) * r, y + math.cos(a) * r, .05, .05, BRASS, line=2)
        ell(im, k, x, y, r, r, BRASS); ell(im, k, x, y, r * .35, r * .35, (90, 62, 40), line=2)
    d = ImageDraw.Draw(im); d.line((1.2 * k, 1.4 * k, 1.05 * k, 2.4 * k), fill=(230, 200, 120), width=16); ell(im, k, 1.04, 2.45, .24, .24, BRASS)


@thing(3, 2.4)
def scales(im, d, k, _="1"):  # the Weigh House's great balance: feathers one side, a stone the other
    box(im, k, 1.4, .3, 1.6, 2.2, BRASS); box(im, k, .95, 2.1, 2.05, 2.35, WOOD); box(im, k, .3, .32, 2.7, .46, BRASS); ell(im, k, 1.5, .3, .16, .16, BRASS); d = ImageDraw.Draw(im)
    for x in (.5, 2.5):
        for s in (-.38, .38): d.line((x * k, .42 * k, (x + s) * k, 1.5 * k), fill=INK, width=7)
        poly(im, k, [(x - .45, 1.5), (x + .45, 1.5), (x + .25, 1.72), (x - .25, 1.72)], BRASS)
    ell(im, k, .5, 1.12, .42, .4, (244, 242, 236), .85, 1.06); ell(im, k, 2.5, 1.38, .2, .14, (128, 126, 122))


@thing(2.4, 1.8)
def millstone(im, d, k, _="1"):
    ell(im, k, 1.2, 1.35, 1.1, .4, (150, 146, 138)); ell(im, k, 1.2, 1.1, 1.0, .38, (186, 182, 172)); ell(im, k, 1.2, 1.06, .16, .07, (70, 60, 54)); box(im, k, 1.12, .1, 1.28, 1.08, WOOD); d = ImageDraw.Draw(im)
    for a in range(0, 360, 40): t = math.radians(a); d.line(((1.2 + math.cos(t) * .3) * k, (1.1 + math.sin(t) * .11) * k, (1.2 + math.cos(t) * .85) * k, (1.1 + math.sin(t) * .32) * k), fill=(126, 122, 114), width=8)
    ell(im, k, .3, 1.55, .26, .14, (248, 244, 234)); ell(im, k, 2.1, 1.58, .26, .13, (248, 244, 234))


@thing(3, 1.5)
def snailrace(im, d, k, _="1"):  # three snails on a track, in no hurry
    box(im, k, .05, .2, 2.95, 1.45, (120, 160, 84)); d = ImageDraw.Draw(im)
    for y in (.6, 1.02): d.line((.1 * k, y * k, 2.9 * k, y * k), fill=(240, 236, 220), width=9)
    for i in range(6): d.rectangle((2.6 * k, (.24 + i * .2) * k, 2.7 * k, (.34 + i * .2) * k), fill=(30, 26, 26)); d.rectangle((2.7 * k, (.34 + i * .2) * k, 2.8 * k, (.44 + i * .2) * k), fill=(30, 26, 26))
    for x, y, c in ((.9, .56, (206, 84, 60)), (1.5, .98, (72, 120, 176)), (.45, 1.4, (226, 172, 60))):
        ell(im, k, x + .1, y - .06, .3, .07, (222, 190, 140), line=3); ell(im, k, x, y - .2, .19, .19, c); ell(im, k, x, y - .2, .09, .09, tuple(min(255, int(v * 1.3)) for v in c), line=2); d = ImageDraw.Draw(im)
        for s in (.3, .38): d.line(((x + .3) * k, (y - .1) * k, (x + s) * k, (y - .3) * k), fill=INK, width=8)


@thing(1, 1)
def chalkline(im, d, k, _="1"):  # a line painted down the middle of a house, flat on the floor
    r = np.random.default_rng(2)
    for y in np.arange(0, 1, .1): x = .5 + r.uniform(-.02, .02); d.rounded_rectangle(((x - .09) * k, y * k, (x + .09) * k, (y + .1) * k), 9, fill=(246, 240, 226, 235))


@thing(1.4, 1.7)
def easel(im, d, k, _="1"):
    for a, b in ((.25, .55), (1.15, .85)): d.line((a * k, 1.65 * k, b * k, .1 * k), fill=INK, width=34); d.line((a * k, 1.65 * k, b * k, .1 * k), fill=WOOD, width=22)
    box(im, k, .1, .3, 1.3, 1.1, (246, 236, 208), dark=.9, lite=1.04); d = ImageDraw.Draw(im)
    for i, c in enumerate(CLOTH[:4]): d.line((.24 * k, (.45 + i * .16) * k, (1.15 - i * .12) * k, (.45 + i * .16) * k), fill=c, width=20)


@thing(1.5, 1.4)
def bigknot(im, d, k, _="1"):
    c = (206, 172, 116)
    for x, y, rx, ry in ((.55, .75, .42, .32), (.95, .75, .42, .32), (.75, .55, .3, .36)):
        for g, col in ((.1, INK), (.075, c)): ImageDraw.Draw(im).ellipse(((x - rx) * k, (y - ry) * k, (x + rx) * k, (y + ry) * k), outline=col, width=int(g * 2 * k))
    box(im, k, .1, 1.1, 1.4, 1.35, WOOD)


@thing(1.6, 1.3)
def cheese(im, d, k, _="1"):
    ell(im, k, .8, .95, .72, .3, (222, 164, 58)); box(im, k, .08, .55, 1.52, .95, (238, 186, 76), .02); ell(im, k, .8, .55, .72, .28, (250, 216, 118)); d = ImageDraw.Draw(im)
    for x, y, r in ((.5, .5, .08), (.9, .6, .1), (1.15, .46, .06), (.4, .84, .09), (.95, .95, .08), (1.3, .8, .07)): d.ellipse(((x - r) * k, (y - r * .7) * k, (x + r) * k, (y + r * .7) * k), fill=(196, 138, 44))


@thing(2, 1.5)
def candles(im, d, k, _="1"):
    box(im, k, .05, 1.1, 1.95, 1.4, WOOD)
    for x, h, c in ((.3, .7, (244, 236, 214)), (.7, .45, (226, 126, 96)), (1.05, .85, (246, 224, 150)), (1.4, .55, (150, 186, 200)), (1.72, .7, (244, 236, 214))):
        box(im, k, x - .1, 1.12 - h, x + .1, 1.12, c, .03, .8, 1.08); ell(im, k, x, 1.0 - h, .06, .11, (252, 196, 70), .95, 1.2, 2)


# ---- Tidewhistle ----
@thing(1.2, 1.4)
def bell(im, d, k, col="d6a642"):
    c = tuple(int(col[i:i + 2], 16) for i in (0, 2, 4)); ell(im, k, .6, 1.22, .13, .13, (120, 84, 40)); poly(im, k, [(.6 + math.sin(t) * w, y) for t, w, y in [(-1.57, .52, 1.15), (-1.57, .4, .9), (-1.57, .34, .5), (-1.57, .2, .24), (1.57, .2, .24), (1.57, .34, .5), (1.57, .4, .9), (1.57, .52, 1.15)]], c)
    ell(im, k, .6, .16, .11, .1, c); ImageDraw.Draw(im).line((.16 * k, 1.0 * k, 1.04 * k, 1.0 * k), fill=(255, 232, 160), width=9)


@thing(2.6, 2.6)
def bellrack(im, d, k, n="3"):  # the Bell Room's three hooks, empty ("0") or full
    for x in (.12, 2.28): box(im, k, x, .2, x + .2, 2.55, WOOD)
    box(im, k, .02, .12, 2.58, .36, WOOD)
    for x, s in ((.62, .72), (1.36, .5), (1.94, .32)):
        ImageDraw.Draw(im).line((x * k, .36 * k, x * k, .62 * k), fill=INK, width=12)
        if n != "0": poly(im, k, [(x - s * .52, .6 + s * 1.3), (x - s * .34, .6 + s * .9), (x - s * .28, .6 + s * .2), (x + s * .28, .6 + s * .2), (x + s * .34, .6 + s * .9), (x + s * .52, .6 + s * 1.3)], BRASS); ell(im, k, x, .6 + s * 1.36, s * .12, s * .12, (120, 84, 40), line=2)


@thing(4.4, 2.6)
def rowboat(im, d, k, col="c8503c"):
    c = tuple(int(col[i:i + 2], 16) for i in (0, 2, 4)); poly(im, k, [(.1, 1.3), (4.3, 1.3), (3.8, 2.1), (3.3, 2.35), (1.1, 2.35), (.6, 2.1)], c, .55, 1.25, 6); poly(im, k, [(.3, 1.36), (4.1, 1.36), (3.85, 1.62), (.55, 1.62)], DARK)
    for x in (1.2, 2.2, 3.1): box(im, k, x, 1.32, x + .22, 1.66, WOOD)
    d = ImageDraw.Draw(im); d.line((.9 * k, .5 * k, 2.6 * k, 1.9 * k), fill=INK, width=30); d.line((.9 * k, .5 * k, 2.6 * k, 1.9 * k), fill=(206, 164, 104), width=18)


@thing(5.8, 4)
def greyship(im, d, k, _="1"):  # the Armada's ship, tied to the shell: grey plates, no windows to speak of, and a needle on its nose
    HULL, DECK, PALE = (112, 114, 124), (138, 140, 150), (164, 166, 176); d = ImageDraw.Draw(im)
    box(im, k, 3.5, .75, 4.1, 1.7, HULL); box(im, k, 1.9, 1.25, 4.6, 2.3, DECK); box(im, k, 1.7, 1.1, 4.8, 1.34, PALE)
    for x in (2.2, 2.8, 3.4, 4.0): box(im, k, x, 1.6, x + .34, 1.86, (92, 74, 128))
    poly(im, k, [(.15, 2.1), (5.65, 2.1), (5.3, 3.3), (4.9, 3.8), (1.2, 3.8), (.7, 3.2)], HULL, .6, 1.2, 6); poly(im, k, [(.1, 2.02), (5.7, 2.02), (5.64, 2.26), (.2, 2.26)], PALE)
    for x in (1.5, 2.5, 3.5, 4.5): d.line((x * k, 2.3 * k, x * k, 3.7 * k), fill=(74, 76, 86), width=6)
    d.line((.75 * k, 2.95 * k, 5.35 * k, 2.95 * k), fill=(74, 76, 86), width=6)
    poly(im, k, [(.62, 2.05), (.74, .35), (.8, .35), (.92, 2.05)], (96, 90, 116)); ell(im, k, .77, .32, .12, .12, (176, 140, 236))


@thing(3, 2)
def boatribs(im, d, k, _="1"):  # a half-built boat on its blocks
    for x in (.6, 2.1): box(im, k, x, 1.6, x + .3, 1.95, DARK)
    poly(im, k, [(.1, .5), (2.9, .5), (2.55, 1.4), (2.2, 1.65), (.8, 1.65), (.45, 1.4)], (206, 160, 104)); d = ImageDraw.Draw(im)
    for y in (.75, 1.0, 1.25): d.line(((.2 + (y - .5) * .35) * k, y * k, (2.8 - (y - .5) * .35) * k, y * k), fill=DARK, width=9)
    for x in (.7, 1.2, 1.7, 2.2): box(im, k, x, .2, x + .12, .56, WOOD)


@thing(2.4, 1.6)
def rockpool(im, d, k, _="1"):
    ell(im, k, 1.2, 1.0, 1.12, .55, (150, 142, 132)); ell(im, k, 1.2, .96, .88, .4, (76, 160, 182), .85, 1.25)
    for a in range(5): t = a * 2 * math.pi / 5; poly(im, k, [(.85 + math.sin(t) * .22, .95 - math.cos(t) * .16), (.85 + math.sin(t + .6) * .08, .95 - math.cos(t + .6) * .06), (.85 + math.sin(t - .6) * .08, .95 - math.cos(t - .6) * .06)], (236, 122, 72), line=2)
    for x, y in ((1.5, .8), (1.68, 1.05), (1.4, 1.12)): ell(im, k, x, y, .1, .07, (190, 160, 200), line=2)


@thing(1.8, 2.2)
def telescope(im, d, k, _="1"):
    for x in (.4, .95, 1.5): d.line((.95 * k, 1.1 * k, x * k, 2.15 * k), fill=INK, width=30); d.line((.95 * k, 1.1 * k, x * k, 2.15 * k), fill=WOOD, width=18)
    poly(im, k, [(.2, 1.2), (.1, 1.0), (1.45, .15), (1.62, .45)], BRASS); poly(im, k, [(1.4, .1), (1.62, 0.02), (1.78, .4), (1.6, .5)], (150, 104, 48))


@thing(1.4, 1.1)
def cat(im, d, k, _="1"):  # Biscuit-Paws, asleep on a ball of wool
    ell(im, k, .72, .78, .6, .28, (196, 90, 110)); ell(im, k, .72, .55, .5, .26, (232, 146, 62)); poly(im, k, [(.2, .32), (.24, .1), (.36, .26)], (232, 146, 62), line=3); poly(im, k, [(.42, .24), (.54, .06), (.58, .3)], (232, 146, 62), line=3); ell(im, k, .38, .4, .22, .18, (240, 160, 78)); d = ImageDraw.Draw(im)
    for x in (.3, .46): d.arc(((x - .05) * k, .36 * k, (x + .05) * k, .44 * k), 0, 180, fill=INK, width=8)
    for x in (.75, .9, 1.05): d.arc((x * k, .34 * k, (x + .12) * k, .66 * k), 200, 330, fill=(180, 96, 34), width=12)


# ---- signs and doors ----
@thing(1.5, 1.7)
def signpost(im, d, k, _="1"):  # a fingerpost, pointing left
    box(im, k, .68, .1, .84, 1.65, WOOD); poly(im, k, [(.04, .52), (.28, .28), (1.4, .28), (1.4, .76), (.28, .76)], (214, 172, 112)); d = ImageDraw.Draw(im)
    for y, x1 in ((.44, 1.22), (.6, 1.0)): d.line((.4 * k, y * k, x1 * k, y * k), fill=DARK, width=14)


@thing(1, 1.8)
def loosedoor(im, d, k, _="1"):  # a door with no house
    box(im, k, .08, .06, .92, 1.74, (70, 122, 118)); d = ImageDraw.Draw(im)
    for x, y, a, b in ((.2, .2, .46, .8), (.54, .2, .8, .8), (.2, .98, .46, 1.58), (.54, .98, .8, 1.58)): d.rounded_rectangle((x * k, y * k, a * k, b * k), 10, outline=(40, 78, 76), width=9)
    ell(im, k, .8, .9, .06, .06, BRASS, line=2)


@thing(.4, 3.6)
def pole(im, d, k, _="1"):  # what a washing line or a string of flags is tied to
    box(im, k, .13, .1, .27, 3.55, WOOD); ell(im, k, .2, .1, .1, .08, (196, 72, 52), line=3)


# ---- more for Tidewhistle ----
@thing(2.4, 1.9)
def octopus(im, d, k, _="1"):  # in a rock pool, holding a tiny bell
    ell(im, k, 1.2, 1.4, 1.12, .46, (150, 142, 132)); ell(im, k, 1.2, 1.36, .9, .33, (76, 160, 182), .85, 1.25); c = (214, 98, 84)
    for s in (-1, 1):
        for i, (dx, dy) in enumerate(((.78, .1), (.6, .28), (.34, .36))):
            for col, g in ((INK, .17), (c, .12)):
                for j in range(15): t = j / 14; x, y = 1.2 + s * (dx * t + .08 * math.sin(t * 6 + i)), 1.12 + dy * t + .1 * math.sin(t * 5); ImageDraw.Draw(im).ellipse(((x - g / 2) * k, (y - g / 2) * k, (x + g / 2) * k, (y + g / 2) * k), fill=col)
    ell(im, k, 1.2, .72, .44, .5, c); eye(im, k, 1.04, .86, .075); eye(im, k, 1.36, .86, .075); d = ImageDraw.Draw(im); d.arc((1.1 * k, .92 * k, 1.3 * k, 1.06 * k), 20, 160, fill=INK, width=9)
    poly(im, k, [(1.86, .98), (2.14, .98), (2.24, 1.3), (1.76, 1.3)], BRASS); ell(im, k, 2.0, 1.33, .05, .05, (120, 84, 40), line=2)


@thing(2.6, 1.5)
def potrow(im, d, k, _="1"):  # pots on a shelf, one of them wonky
    box(im, k, .05, 1.2, 2.55, 1.42, WOOD)
    for x, w, h, c in ((.36, .26, .62, (190, 104, 70)), (.98, .3, .82, (78, 132, 148)), (1.66, .26, .5, (212, 168, 92)), (2.2, .24, .72, (168, 84, 70))):
        lean = .16 if x > 2 else 0; poly(im, k, [(x - w * .6 + lean, 1.2 - h), (x + w * .6 + lean, 1.2 - h), (x + w + lean * .6, 1.2 - h * .5), (x + w * .6, 1.2), (x - w * .6, 1.2), (x - w + lean * .6, 1.2 - h * .5)], c); ell(im, k, x + lean, 1.2 - h, w * .6, .06, (70, 48, 40), line=3)


@thing(1.2, 1.9)
def fiddle(im, d, k, _="1"):
    c = (184, 98, 44); ell(im, k, .6, 1.4, .42, .4, c); ell(im, k, .6, .95, .32, .3, c); box(im, k, .53, .12, .67, .95, DARK); ell(im, k, .6, .12, .1, .09, DARK); d = ImageDraw.Draw(im)
    for x in (.56, .6, .64): d.line((x * k, .2 * k, x * k, 1.6 * k), fill=(240, 232, 210), width=4)
    box(im, k, .42, 1.5, .78, 1.58, DARK); d = ImageDraw.Draw(im); d.line((.98 * k, .2 * k, 1.1 * k, 1.8 * k), fill=INK, width=20); d.line((.98 * k, .2 * k, 1.1 * k, 1.8 * k), fill=(214, 172, 112), width=10)


@thing(2, 1.3)
def sponges(im, d, k, _="1"):
    r = np.random.default_rng(5)
    for x, y, w, c in ((.5, .85, .4, (238, 196, 92)), (1.45, .88, .44, (232, 150, 96)), (.98, .55, .4, (246, 214, 128))):
        ell(im, k, x, y, w, w * .72, c); q = ImageDraw.Draw(im)
        for _i in range(16): a, z = r.uniform(0, 6.28), r.uniform(0, .75); X, Y, s = x + math.cos(a) * w * z, y + math.sin(a) * w * .7 * z, r.uniform(.02, .05); q.ellipse(((X - s) * k, (Y - s) * k, (X + s) * k, (Y + s) * k), fill=tuple(int(v * .68) for v in c))


@thing(1.8, 1.3)
def parcels(im, d, k, _="1"):
    for x0, y0, x1, y1, c in ((.1, .6, .95, 1.25, (206, 164, 108)), (.9, .7, 1.7, 1.25, (190, 142, 92)), (.45, .15, 1.2, .66, (220, 184, 130))):
        box(im, k, x0, y0, x1, y1, c); q = ImageDraw.Draw(im); m = (x0 + x1) / 2; q.line((m * k, y0 * k, m * k, y1 * k), fill=(176, 58, 50), width=11); q.line((x0 * k, (y0 + y1) / 2 * k, x1 * k, (y0 + y1) / 2 * k), fill=(176, 58, 50), width=11)


@thing(1.6, 1.3)
def songboard(im, d, k, _="1"):  # the words of the Goodnight Tune
    box(im, k, .05, .1, 1.55, 1.2, (84, 120, 140)); d = ImageDraw.Draw(im)
    for y, x1 in ((.34, 1.3), (.58, 1.15), (.82, 1.36), (1.02, .9)): d.line((.24 * k, y * k, x1 * k, y * k), fill=(246, 238, 214), width=13)


@thing(3.6, 2.6)
def lampboat(im, d, k, col="7a5a9a"):  # out at sea with its lamp lit
    c = tuple(int(col[i:i + 2], 16) for i in (0, 2, 4)); ell(im, k, 2.55, .72, .7, .62, (255, 226, 130)); im.putalpha(im.getchannel("A").point(lambda v: v * 2 // 5)); box(im, k, 2.48, .7, 2.6, 1.6, DARK)
    ell(im, k, 2.54, .7, .22, .26, (255, 206, 84)); poly(im, k, [(.1, 1.5), (3.5, 1.5), (3.1, 2.2), (2.7, 2.45), (.9, 2.45), (.5, 2.2)], c, .55, 1.25, 6); ell(im, k, 1.3, 1.0, .2, .2, (226, 172, 132)); poly(im, k, [(1.02, 1.55), (1.1, 1.2), (1.5, 1.2), (1.58, 1.55)], (60, 96, 120))


@thing(2.6, 2.2)
def slide(im, d, k, _="1"):  # the top of the groove down the shell, polished by trousers
    poly(im, k, [(.25, .2), (2.0, .2), (2.5, 2.1), (.9, 2.1)], (206, 128, 122)); poly(im, k, [(.55, .3), (1.72, .3), (2.2, 2.08), (1.2, 2.08)], (250, 206, 196), .9, 1.1); d = ImageDraw.Draw(im)
    for x in (.8, 1.1, 1.4): d.line((x * k, .42 * k, (x + .5) * k, 1.96 * k), fill=(255, 238, 232), width=9)
