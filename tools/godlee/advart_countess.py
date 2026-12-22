"""Pictures for the Groaning Countess, painted with cityart's brushes: sails, capstans, coral-lagoon things and a ballroom.
python3 tools/godlee/advart_countess.py  makes the ship's own critters for the battle line."""
import math, os, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import cityart
from cityart import INK, made, rgbof, shade, thing
WOOD, PALE, DARK, BRASS, IRON, CREAM, GOLD = (176, 118, 70), (214, 160, 100), (122, 78, 48), (222, 172, 70), (112, 116, 128), (246, 236, 212), (236, 190, 84)


def bar(im, a, b, w, col, k):
    (x0, y0), (x1, y1) = a, b; n = math.hypot(x1 - x0, y1 - y0) or 1; dx, dy = -(y1 - y0) / n * w / 2, (x1 - x0) / n * w / 2; p = [((x0 + dx) * k, (y0 + dy) * k), ((x1 + dx) * k, (y1 + dy) * k), ((x1 - dx) * k, (y1 - dy) * k), ((x0 - dx) * k, (y0 - dy) * k)]
    xs, ys = [q[0] for q in p], [q[1] for q in p]; shade(im, (min(xs) - 8, min(ys) - 8, max(xs) + 8, max(ys) + 8), col, lambda m: m.polygon(p, fill=255), .7, 1.2, 3)
def disc(im, x, y, r, col, k, ry=None, lo=.6, hi=1.3): ry = ry or r; shade(im, ((x - r) * k - 8, (y - ry) * k - 8, (x + r) * k + 8, (y + ry) * k + 8), col, lambda m: m.ellipse(((x - r) * k, (y - ry) * k, (x + r) * k, (y + ry) * k), fill=255), lo, hi, 3)
def box(im, x0, y0, x1, y1, col, k, r=.05, lo=.65, hi=1.2): shade(im, (x0 * k - 8, y0 * k - 8, x1 * k + 8, y1 * k + 8), col, lambda m: m.rounded_rectangle((x0 * k, y0 * k, x1 * k, y1 * k), int(r * k), fill=255), lo, hi, 4)
def poly(im, pts, col, k, lo=.6, hi=1.25, line=4): xs, ys = [p[0] for p in pts], [p[1] for p in pts]; shade(im, (min(xs) * k - 8, min(ys) * k - 8, max(xs) * k + 8, max(ys) * k + 8), col, lambda m: m.polygon([(x * k, y * k) for x, y in pts], fill=255), lo, hi, line)
def rope(im, pts, k, w=.06, col=(214, 182, 126)): q = ImageDraw.Draw(im); P = [(x * k, y * k) for x, y in pts]; q.line(P, fill=INK, width=int((w + .035) * k), joint="curve"); q.line(P, fill=col, width=int(w * k), joint="curve")
def glow(im, x, y, r, col, k, a=110): g = Image.new("RGBA", im.size, (*col, 0)); ImageDraw.Draw(g).ellipse(((x - r) * k, (y - r) * k, (x + r) * k, (y + r) * k), fill=(*col, a)); im.alpha_composite(g.filter(ImageFilter.GaussianBlur(k * r * .35)))


@thing(1.6, 1.8)
def capstan(im, d, k, _="1"):  # a drum on its end, with bars to lean on
    box(im, .2, 1.4, 1.4, 1.75, DARK, k); poly(im, [(.42, .7), (1.18, .7), (1.05, 1.1), (1.2, 1.5), (.4, 1.5), (.55, 1.1)], WOOD, k)
    for a, b in (((.04, .62), (1.56, .42)), ((.1, .38), (1.5, .66))): bar(im, a, b, .13, PALE, k)
    disc(im, .8, .54, .42, WOOD, k, .24); disc(im, .8, .5, .14, BRASS, k, .09)
@thing(1.6, 1.8)
def winch(im, d, k, _="1"):
    for x in (.2, 1.4): bar(im, (x, 1.75), (x, .6), .17, WOOD, k)
    box(im, .22, .72, 1.38, 1.28, (206, 170, 112), k, .2); [rope(im, [(x, .74), (x + .05, 1.26)], k, .045) for x in (.4, .55, .7, .85, 1.0, 1.15)]; rope(im, [(1.1, .75), (1.5, .02)], k); bar(im, (1.4, .95), (1.4, .5), .09, IRON, k); disc(im, 1.4, .48, .1, (206, 60, 48), k)
@thing(1.6, 2.1)
def sailrope(im, d, k, _="1"):
    bar(im, (.8, 2.05), (.8, .9), .18, WOOD, k); bar(im, (.35, 1.2), (1.25, 1.2), .12, PALE, k); rope(im, [(.45, 0), (.5, .7), (.62, 1.2), (.45, 1.65)], k, .07); rope(im, [(1.15, 0), (1.1, .7), (.98, 1.2), (1.15, 1.65)], k, .07, (226, 96, 74)); disc(im, .45, 1.7, .11, (214, 182, 126), k); disc(im, 1.15, 1.7, .11, (226, 96, 74), k)
@thing(1.6, 2.1)
def helm(im, d, k, _="1"):  # a ship's wheel
    poly(im, [(.6, 1.2), (1.0, 1.2), (1.2, 2.05), (.4, 2.05)], DARK, k); q = ImageDraw.Draw(im)
    for i in range(8): a = i * math.pi / 4 + .2; bar(im, (.8 + .1 * math.cos(a), .82 + .1 * math.sin(a)), (.8 + .74 * math.cos(a), .82 + .74 * math.sin(a)), .1, PALE, k); disc(im, .8 + .74 * math.cos(a), .82 + .74 * math.sin(a), .07, WOOD, k)
    for w, c in ((.2, INK), (.13, WOOD)): q = ImageDraw.Draw(im); o = (.2 - w) / 2; q.ellipse(((.26 + o) * k, (.28 + o) * k, (1.34 - o) * k, (1.36 - o) * k), outline=c, width=int(w * k))
    disc(im, .8, .82, .17, BRASS, k)
def _barrel(im, x, y, k, col=(196, 128, 72)): box(im, x - .36, y - .5, x + .36, y + .5, col, k, .2); [bar(im, (x - .37, y + t), (x + .37, y + t), .08, IRON, k) for t in (-.26, .26)]
def _crate(im, x, y, k, s=.9, col=(206, 150, 92)): box(im, x - s / 2, y - s / 2, x + s / 2, y + s / 2, col, k, .03); q = ImageDraw.Draw(im); b = s / 2 - .08; q.rectangle(((x - b) * k, (y - b) * k, (x + b) * k, (y + b) * k), outline=DARK, width=11); q.line(((x - b) * k, (y + b) * k, (x + b) * k, (y - b) * k), fill=DARK, width=14)
@thing(3.2, 2.9)
def cargo(im, d, k, _="1"): [_crate(im, *p, k) for p in ((.6, 1.0), (1.55, .85), (2.55, 1.0))]; [_barrel(im, x, 2.2, k, c) for x, c in ((.55, (196, 128, 72)), (2.6, (92, 144, 170)))]; _crate(im, 1.58, 2.15, k, 1.0, (222, 120, 84)); rope(im, [(.1, 1.7), (1.6, 1.45), (3.1, 1.7)], k)
@thing(2.2, 7.4)
def cargotall(im, d, k, _="1"):
    for i in range(6): y = .9 + i * 1.18; (_barrel(im, .6, y, k), _crate(im, 1.55, y, k)) if i % 2 else (_crate(im, .6, y, k, .92, (222, 120, 84) if i % 4 else (206, 150, 92)), _barrel(im, 1.55, y, k, (92, 144, 170)))
def _planks(im, k, w, h, n, col): [box(im, 0, i * h / n, w, (i + 1) * h / n - .02, tuple(int(c * (1 - .07 * (i % 2))) for c in col), k, .03, .85, 1.12) for i in range(n)]
@thing(5.8, 2.4)
def yard(im, d, k, _="1"): _planks(im, k, 5.8, 2.2, 5, PALE); [rope(im, [(.05, y), (5.75, y)], k, .08) for y in (.05, 2.2)]
@thing(3.6, 5.6)
def net(im, d, k, _="1"): [rope(im, [(.2, y), (3.4, y)], k, .09) for y in np.arange(.2, 5.5, .42)]; [rope(im, [(x, .05), (x, 5.5)], k, .09) for x in np.arange(.25, 3.5, .5)]
@thing(3.6, 10.6)
def netlong(im, d, k, _="1"): [rope(im, [(.2, y), (3.4, y)], k, .09) for y in np.arange(.2, 10.5, .42)]; [rope(im, [(x, .05), (x, 10.5)], k, .09) for x in np.arange(.25, 3.5, .5)]
@thing(26, 11.5)
def hull(im, d, k, _="1"):  # the Countess herself, crooked on her reef, with her sails still striped
    for x, h, c in ((8, 5.6, "e8584e"), (15, 6.6, "f0b83c"), (21, 5.0, "3f8fd0")):
        bar(im, (x, 8), (x + .5, 7.4 - h), .34, WOOD, k); w = 2.7
        for i in range(6): x0, x1 = x + .4 - w + i * w / 3, x + .4 - w + (i + 1) * w / 3; poly(im, [(x0, 7.8 - h), (x1, 7.8 - h), (x1 + .25, 6.2), (x0 + .25, 6.35)], rgbof(c) if i % 2 else (250, 244, 228), k, .82, 1.1)
        bar(im, (x - 2.6, 7.75 - h), (x + 3.4, 7.65 - h), .2, WOOD, k); poly(im, [(x + .5, 7.35 - h), (x + 1.7, 7.6 - h), (x + .5, 7.85 - h)], rgbof(c), k)
    poly(im, [(.6, 5.6), (3.2, 6.6), (22.5, 6.7), (25.6, 5.0), (25.0, 9.4), (22.8, 11.1), (5.0, 11.3), (2.4, 9.6)], (196, 104, 70), k, .6, 1.2, 6)
    for i, t in enumerate(np.arange(.2, 1, .2)): rope(im, [(.6 + 1.9 * t, 5.7 + 4.1 * t), (12, 6.8 + 4.3 * t), (25.4 - 1.2 * t, 5.5 + 4.2 * t)], k, .05, (138, 70, 50))
    poly(im, [(.4, 5.3), (3.2, 6.25), (22.5, 6.35), (25.8, 4.6), (25.7, 5.3), (22.6, 7.0), (3.0, 6.95), (.6, 5.9)], GOLD, k)
    for x in np.arange(5, 22, 2.1): disc(im, x, 8.5, .42, BRASS, k); disc(im, x, 8.5, .28, (120, 206, 232), k, None, .8, 1.3)
    box(im, 20.6, 7.3, 24.2, 7.9, CREAM, k, .1, .9, 1.04); ImageDraw.Draw(im).text((20.85 * k, 7.38 * k), "GROANING COUNTESS"[:17], fill=(120, 44, 52), font=__import__("PIL.ImageFont", fromlist=["x"]).load_default(int(.29 * k)))
def _ladder(im, k, h): [rope(im, [(x, 0), (x, h)], k, .07) for x in (.2, .9)]; [bar(im, (.12, y), (.98, y), .12, PALE, k) for y in np.arange(.25, h, .4)]
@thing(1.1, 6)
def ropeladderlow(im, d, k, _="1"): _ladder(im, k, 5.9)
@thing(1.1, 2.6)
def ropeladderhigh(im, d, k, _="1"): _ladder(im, k, 2.5)
@thing(3.4, 3.95)
def palm(im, d, k, _="1"):
    g = Image.new("RGBA", im.size, (0, 0, 0, 0)); ImageDraw.Draw(g).ellipse((1.0 * k, 3.5 * k, 2.25 * k, 3.8 * k), fill=(40, 30, 30, 105)); im.alpha_composite(g.filter(ImageFilter.GaussianBlur(k * .07)))
    P = [(1.55 + .35 * math.sin(t * 2.2), 3.7 - 2.6 * t) for t in np.linspace(0, 1, 14)]
    for a, b, i in zip(P, P[1:], range(20)): bar(im, a, b, .3 - .008 * i, (186, 138, 88) if i % 2 else (164, 116, 70), k)
    x, y = P[-1]
    for a in (-2.9, -2.35, -1.75, -1.2, -.55, -.05, .35, 3.4):
        L = [(x + math.cos(a) * r, y + math.sin(a) * r * .75 + r * r * .42) for r in np.linspace(0, 1.3, 9)]; R = [(px + .02, py + .24 * math.sin(i / 8 * math.pi)) for i, (px, py) in enumerate(L)]; poly(im, L + R[::-1], (74, 160, 84), k, .7, 1.3, 3)
    [disc(im, x + dx, y + .15, .14, (140, 92, 54), k) for dx in (-.15, .14)]
@thing(22, 13)
def deckbelow(im, d, k, _="1"):  # the ship's own deck, a long way down
    g = Image.new("RGBA", im.size, (0, 0, 0, 0)); q = ImageDraw.Draw(g); P = [(1, 6.5), (3, 3.6), (17, 3.4), (21.4, 6.5), (17, 9.6), (3, 9.4)]; q.polygon([(x * k, y * k) for x, y in P], fill=(214, 154, 94, 205), outline=(176, 74, 58, 230), width=int(.25 * k))
    for y in np.arange(4, 9.3, .5): q.line((2.6 * k, y * k, 17.6 * k, y * k), fill=(150, 104, 70, 90), width=int(.05 * k))
    q.rectangle((4 * k, 6 * k, 16 * k, 7 * k), fill=(244, 230, 204, 210)); [q.ellipse(((x - .4) * k, 6.1 * k, (x + .4) * k, 6.9 * k), fill=(120, 80, 56, 170)) for x in (7, 13)]; im.alpha_composite(g.filter(ImageFilter.GaussianBlur(k * .05)))
@thing(3.4, .8)
def hullplank(im, d, k, n="1"): box(im, .04, .06, 3.36, .72, {"1": (150, 96, 60), "2": (134, 84, 52), "3": (150, 62, 74)}[n], k, .04, .85, 1.12); [disc(im, x, .39, .05, (84, 60, 48), k) for x in (.2, 3.2)]; q = ImageDraw.Draw(im); [q.line((.3 * k, y * k, 3.0 * k, (y + .03) * k), fill=(112, 70, 44), width=5) for y in (.27, .5)]
def _lining(im, k, w, n): c = {"1": (150, 96, 60), "2": (138, 86, 54), "3": (150, 58, 72), "4": (136, 50, 66)}[n]; box(im, .01, .01, w - .01, .99, c, k, .03, .86, 1.1); q = ImageDraw.Draw(im); [q.line((.2 * k, y * k, (w - .25) * k, (y + .03) * k), fill=tuple(int(v * .84) for v in c), width=4) for y in (.3, .66)]; [disc(im, x, y, .045, (96, 62, 48), k) for x in (.16, w - .16) for y in (.25, .75)]
@thing(4, 1)
def lining4(im, d, k, n="1"): _lining(im, k, 4, n)
@thing(3, 1)
def lining3(im, d, k, n="1"): _lining(im, k, 3, n)
@thing(2, 1)
def lining2(im, d, k, n="1"): _lining(im, k, 2, n)
@thing(5, 4)
def compassrose(im, d, k, _="1"):  # painted on the deck, a bit worn
    q = ImageDraw.Draw(im); q.ellipse((.5 * k, .1 * k, 4.5 * k, 3.9 * k), outline=(62, 104, 146, 210), width=int(.12 * k)); q.ellipse((.8 * k, .38 * k, 4.2 * k, 3.62 * k), outline=(196, 74, 62, 200), width=int(.06 * k))
    for i in range(8):
        a = i * math.pi / 4; r = (1.75, 1.0)[i % 2]; P = lambda t, z: ((2.5 + math.cos(t) * z) * k, (2 + math.sin(t) * z * .95) * k); q.polygon([P(a, r), P(a + .4, .42), (2.5 * k, 2 * k)], fill=(196, 74, 62, 215) if i % 2 == 0 else (62, 104, 146, 205)); q.polygon([P(a, r), P(a - .4, .42), (2.5 * k, 2 * k)], fill=(250, 240, 214, 215))
@thing(8, 2.8)
def sockline(im, d, k, _="1"):  # forty single socks, drying
    for x in (.15, 7.85): bar(im, (x, 2.75), (x, .3), .14, WOOD, k)
    dip = lambda x: .45 + .35 * math.sin((x - .15) / 7.7 * math.pi); rope(im, [(x, dip(x)) for x in np.linspace(.15, 7.85, 20)], k, .05)
    for i, c in enumerate(((232, 88, 78), (64, 146, 208), (240, 184, 60), (92, 176, 112), (196, 122, 224), (244, 146, 70), (250, 240, 220), (232, 88, 78), (64, 146, 208), (92, 176, 112))): x = .7 + i * .72; y = dip(x); poly(im, [(x - .13, y), (x + .13, y), (x + .13, y + .55), (x + .36, y + .68), (x + .3, y + .88), (x - .06, y + .86), (x - .13, y + .7)], c, k, .85, 1.15, 3); bar(im, (x - .13, y + .14), (x + .13, y + .14), .08, (250, 246, 232), k)
@thing(1, 1.1)
def deckchair(im, d, k, col="e8584e"): c = rgbof(col); [bar(im, a, b, .08, PALE, k) for a, b in (((.12, 1.02), (.8, .2)), ((.2, .55), (.88, 1.02)))]; [poly(im, [(x, .2), (x + .13, .2), (x + .06, .82), (x - .07, .82)], c if i % 2 else (252, 246, 230), k, .85, 1.1, 2) for i, x in enumerate((.28, .4, .52, .64))]
@thing(1.4, 1.4)
def mopbucket(im, d, k, _="1"): bar(im, (.5, .8), (1.2, .06), .09, PALE, k); poly(im, [(.15, .6), (.95, .6), (.85, 1.3), (.25, 1.3)], (96, 164, 190), k); disc(im, .55, .6, .4, (190, 232, 244), k, .12); [disc(im, x, .52, .09, (250, 252, 255), k) for x in (.35, .55, .72)]
@thing(.9, 4)
def boathook(im, d, k, _="1"): bar(im, (.45, 3.95), (.45, .5), .12, PALE, k); poly(im, [(.14, 2.05), (.76, 2.05), (.78, 2.95), (.12, 3.0)], (250, 244, 230), k, .88, 1.05, 3); [poly(im, [(.13, y), (.77, y), (.77, y + .12), (.13, y + .12)], (244, 130, 150), k, .9, 1.1, 1) for y in (2.2, 2.7)]; [bar(im, (.45, y), (.45, y + .3), .13, (232, 88, 78), k) for y in (1.0, 1.7)]; q = ImageDraw.Draw(im); q.arc((.42 * k, .08 * k, .82 * k, .6 * k), 180, 60, fill=INK, width=int(.15 * k)); q.arc((.44 * k, .1 * k, .8 * k, .58 * k), 184, 56, fill=GOLD, width=int(.1 * k)); poly(im, [(.36, .55), (.54, .55), (.45, .02)], GOLD, k)
def _boots(im, k, spots):
    P = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "public-godlee", "battle", "gl-bootcrab.webp"); crab = Image.open(P).convert("RGBA"); arr = np.asarray(crab).astype(np.float32); dyed = {}
    for x, foot, h, hue, flip in spots:
        if hue not in dyed: a = arr.copy(); a[..., :3] = a[..., :3] if hue is None else cityart._hue(a[..., :3], hue); dyed[hue] = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8), "RGBA")
        q = dyed[hue].resize((int(crab.width * h * k / crab.height), int(h * k)), Image.LANCZOS); im.alpha_composite(q.transpose(Image.FLIP_LEFT_RIGHT) if flip else q, (int(x * k), int((foot - h) * k)))
HUES = (150, 60, 220, 300, 100, 190, 260)
@thing(17.2, 2.95)
def march(im, d, k, _="1"):  # (bare at the left, because the view trails behind him) boot, boot, boot, boot: four rows of them, very nearly in step
    _boots(im, k, [(5.05, 2.3, 1.15, None, False)] + [(6.3 + i * 1.0 + (j % 2) * .5, 1.35 + j * .5 - (.0, .16, .06, .22, .1)[(i * 3 + j) % 5], .86 + .07 * ((i * 5 + j * 3) % 4), HUES[(i * 3 + j * 2) % 7], False) for j in range(4) for i in range(10)])
@thing(4.6, 2.3)
def party(im, d, k, n="1"):  # a knot of dancers, facing every way
    n = int(n); _boots(im, k, [(.05 + i * .85 + (j % 2) * .4, 1.4 + j * .8 - .14 * ((i + j + n) % 3), .86 + .06 * ((i + n) % 4), HUES[(i * 3 + j + n) % 7], (i + j + n) % 2) for j in range(2) for i in range(5)][:9])
def _panel(im, k, n, w):  # the inside wall of a ship: upright boards, a rail and a skirting board
    c, r = ((206, 150, 96), (150, 96, 58)) if n == "1" else ((190, 66, 84), GOLD); [box(im, i * .5 + .01, .15, (i + 1) * .5 - .01, 2.8, tuple(int(v * (1 - .06 * (i % 2))) for v in c), k, .02, .8, 1.12) for i in range(2 * w)]; box(im, 0, 0, w, .26, r, k, .03); box(im, 0, 1.85, w, 2.02, r, k, .02); box(im, 0, 2.7, w, 3, r, k, .03)
@thing(2, 3)
def panel(im, d, k, n="1"): _panel(im, k, n, 2)
@thing(1, 3)
def panelhalf(im, d, k, n="1"): _panel(im, k, n, 1)
@thing(24, 2.4)
def hullshadow(im, d, k, _="1"): g = Image.new("RGBA", im.size, (10, 50, 80, 0)); ImageDraw.Draw(g).ellipse((1 * k, .3 * k, 23 * k, 2.1 * k), fill=(10, 50, 80, 120)); im.alpha_composite(g.filter(ImageFilter.GaussianBlur(k * .25)))
@thing(6, 3)
def ripples(im, d, k, n="1"):  # sunlight on a sea a long way down
    r = np.random.default_rng(int(n)); g = Image.new("RGBA", im.size, (0, 0, 0, 0)); q = ImageDraw.Draw(g)
    for i in range(9): x, y, w = r.uniform(.2, 4.6), r.uniform(.3, 2.7), r.uniform(.5, 1.2); q.line([((x + w * t) * k, (y + .09 * math.sin(t * 9)) * k) for t in np.linspace(0, 1, 14)], fill=(236, 252, 255, 170), width=int(.05 * k), joint="curve")
    im.alpha_composite(g.filter(ImageFilter.GaussianBlur(2)))
@thing(8, 5)
def isle(im, d, k, _="1"):  # the beach, no bigger than a biscuit, and forty dots on it, all in rows
    g = Image.new("RGBA", im.size, (0, 0, 0, 0)); q = ImageDraw.Draw(g); q.ellipse((.2 * k, .5 * k, 7.8 * k, 4.6 * k), fill=(140, 226, 226, 200)); q.ellipse((.8 * k, .9 * k, 7.2 * k, 4.1 * k), fill=(252, 236, 200, 255)); [q.ellipse(((x - .32) * k, (y - .3) * k, (x + .32) * k, (y + .3) * k), fill=(84, 164, 92, 255)) for x, y in ((1.8, 1.8), (5.9, 1.7), (6.2, 3.1))]
    im.alpha_composite(g.filter(ImageFilter.GaussianBlur(5))); q = ImageDraw.Draw(im); [q.ellipse(((2.6 + i * .3 - .06) * k, (2.0 + j * .32 - .06) * k, (2.6 + i * .3 + .06) * k, (2.0 + j * .32 + .06) * k), fill=(206, 86, 66)) for i in range(10) for j in range(4)]
@thing(8, 5)
def rug(im, d, k, col="3f6fb0"):
    c = rgbof(col); q = ImageDraw.Draw(im)
    for r, f in ((0, (92, 40, 52)), (.1, GOLD), (.32, c), (.75, CREAM), (.9, c), (1.5, GOLD), (1.62, (176, 58, 72))): q.ellipse(((.1 + r) * k, (.1 + r * .8) * k, (7.9 - r) * k, (4.9 - r * .8) * k), fill=f)
    for i in range(20): a = i * math.pi / 10; x, y = 4 + 3.32 * math.cos(a), 2.5 + 1.98 * math.sin(a); q.ellipse(((x - .1) * k, (y - .1) * k, (x + .1) * k, (y + .1) * k), fill=(252, 232, 160))
    P = [(4 + (1.7 if i % 2 == 0 else .8) * math.cos(i * math.pi / 8), 2.5 + (1.05 if i % 2 == 0 else .5) * math.sin(i * math.pi / 8)) for i in range(16)]; q.polygon([(x * k, y * k) for x, y in P], fill=GOLD, outline=INK)
@thing(9, 1.6)
def bunting(im, d, k, _="1"):
    dip = lambda x: .1 + .6 * math.sin(x / 9 * math.pi); rope(im, [(x, dip(x)) for x in np.linspace(.05, 8.95, 24)], k, .05)
    for i in range(12): x = .4 + i * .72; y = dip(x + .25); poly(im, [(x, y), (x + .5, y), (x + .25, y + .62)], [(232, 88, 78), (64, 146, 208), (240, 184, 60), (92, 176, 112)][i % 4], k, .85, 1.12, 3)
@thing(5, 4)
def sunpatch(im, d, k, _="1"): g = Image.new("RGBA", im.size, (255, 248, 200, 0)); ImageDraw.Draw(g).polygon([(1 * k, .4 * k), (4.4 * k, .2 * k), (3.9 * k, 3.5 * k), (.5 * k, 3.7 * k)], fill=(255, 248, 200, 74)); im.alpha_composite(g.filter(ImageFilter.GaussianBlur(k * .22)))
@thing(4.4, 2)
def crewtents(im, d, k, _="1"):  # tents made from old sails, crab-sized
    for x, c in ((.75, "e8584e"), (2.2, "3f8fd0"), (3.65, "f0b83c")):
        poly(im, [(x, .2), (x + .7, 1.9), (x - .7, 1.9)], (250, 244, 228), k, .8, 1.08); [poly(im, [(x, .2), (x + a, 1.9), (x + b, 1.9)], rgbof(c), k, .8, 1.15, 2) for a, b in ((-.7, -.42), (.42, .7))]; poly(im, [(x, .9), (x + .2, 1.9), (x - .2, 1.9)], (92, 62, 48), k)
def _house(im, k, w): box(im, .05, 1.0, w - .05, 2.75, (240, 226, 196), k, .04, .8, 1.06); box(im, 0, .5, w, 1.15, (206, 82, 66), k, .08); [(disc(im, x, 1.9, .32, BRASS, k), disc(im, x, 1.9, .21, (120, 206, 232), k, None, .8, 1.3)) for x in np.arange(.9, w - .5, 1.5)]
@thing(5.8, 2.8)
def deckhouse(im, d, k, _="1"): _house(im, k, 5.8)
@thing(9.7, 2.8)
def deckhouselong(im, d, k, _="1"): _house(im, k, 9.7)
@thing(19.2, 2.8)
def deckhousewide(im, d, k, _="1"): _house(im, k, 19.2)
@thing(3.2, 1.9)
def hammock(im, d, k, _="1"):  # a stripy sock between two posts
    for x in (.15, 3.05): bar(im, (x, 1.85), (x, .35), .14, WOOD, k)
    rope(im, [(.15, .5), (.6, .8)], k, .05); rope(im, [(3.05, .5), (2.6, .8)], k, .05); P = lambda y0, dip: [(x, y0 + dip * math.sin((x - .6) / 2 * math.pi)) for x in np.linspace(.6, 2.6, 11)]; top, low = P(.8, .3), P(.85, .75)
    for i in range(10): poly(im, [top[i], top[i + 1], low[i + 1], low[i]], (232, 88, 78) if i % 2 else (252, 246, 230), k, .85, 1.1, 2)
@thing(1.6, 1.2)
def gullnest(im, d, k, _="1"):
    disc(im, .8, .72, .7, (176, 132, 82), k, .4); disc(im, .8, .62, .5, (112, 78, 50), k, .24); disc(im, .8, .46, .3, (206, 226, 214), k, .38, .8, 1.15); [disc(im, .8 + a, .46 + b, .035, (128, 112, 96), k) for a, b in ((-.12, -.1), (.1, -.18), (.14, .05), (-.05, .08), (-.17, .1))]
    r = np.random.default_rng(4); [bar(im, (.8 + math.cos(a) * .62, .74 + math.sin(a) * .33), (.8 + math.cos(a + .5) * .7, .78 + math.sin(a + .5) * .38), .06, (206, 164, 104), k) for a in r.uniform(0, 3.14, 12)]
@thing(1.9, 3.4)
def doorway(im, d, k, n="1"):  # a golden door standing open, with the ballroom's lamps behind it
    f = lambda m, a: (m.pieslice((a * k, a * k, (1.9 - a) * k, (1.9 - a) * k), 180, 360, fill=255), m.rectangle((a * k, .94 * k, (1.9 - a) * k, 3.34 * k), fill=255)); shade(im, (0, 0, 1.9 * k, 3.4 * k), GOLD, lambda m: f(m, .03), .75, 1.2, 5); shade(im, (0, 0, 1.9 * k, 3.4 * k), (168, 52, 72) if n == "1" else (96, 158, 78), lambda m: f(m, .28), .7, 1.3, 4)
    glow(im, .95, 1.9, .75, (255, 224, 130), k, 170); disc(im, .95, .18, .13, (150, 214, 232), k)
@thing(1.9, 2.6)
def porthole(im, d, k, _="1"):  # a round window standing open, with a rope tied to it
    disc(im, .95, .95, .9, BRASS, k); disc(im, .95, .95, .68, (120, 206, 232), k, None, .85, 1.3); [disc(im, .95 + .79 * math.cos(a), .95 + .79 * math.sin(a), .06, (150, 104, 48), k) for a in np.arange(0, 6.28, .785)]; q = ImageDraw.Draw(im); q.pieslice((.3 * k, .3 * k, 1.6 * k, 1.6 * k), 20, 160, fill=(250, 236, 200)); q = ImageDraw.Draw(im); [(q.ellipse(((.95 - r) * k, (2.2 - r * .42) * k, (.95 + r) * k, (2.2 + r * .42) * k), outline=INK, width=int(.15 * k)), q.ellipse(((.95 - r + .025) * k, (2.2 - r * .42 + .025) * k, (.95 + r - .025) * k, (2.2 + r * .42 - .025) * k), outline=(222, 188, 130), width=int(.1 * k))) for r in (.62, .46, .3)]
def _beam(n, up): return lambda im, d, k, _="1": [box(im, *((.02, i - .05, .44, i + 1.05) if up else (i - .05, .02, i + 1.05, .44)), (150, 96, 58), k, .01, .75, 1.15) for i in range(n)]
for _n in (2, 4, 5, 12): cityart.MADE[f"beamh{_n}"] = (_n, .46, _beam(_n, False))  # one long beam, along the edge of a pool
for _n in (2, 4, 7, 9, 14): cityart.MADE[f"beamv{_n}"] = (.46, _n, _beam(_n, True))
@thing(3, 3.4)
def ziprope(im, d, k, _="1"):  # a post, and a rope going away down to the beach
    P = [(2.62 - 2.5 * t, .5 + 2.7 * t + .35 * math.sin(t * math.pi)) for t in np.linspace(0, 1, 16)]; rope(im, P, k, .1); a = np.asarray(im).astype(np.float32).copy(); a[..., 3] *= np.clip((np.arange(a.shape[1]) / k - .1) / .9, 0, 1)[None, :]; im.paste(Image.fromarray(a.astype(np.uint8), "RGBA")); bar(im, (2.7, 1.35), (2.7, .2), .2, WOOD, k); disc(im, 2.7, .22, .15, GOLD, k); disc(im, 2.3, .82, .12, (206, 82, 66), k)
@thing(2.6, 2.6)
def tingull(im, d, k, _="1"):  # a gull the size of a pony, in a biscuit tin
    [bar(im, (x, 2.5), (x, 2.05), .1, (240, 160, 110), k) for x in (1.3, 1.65)]; poly(im, [(1.9, 1.3), (2.55, 1.05), (2.45, 1.4), (1.95, 1.75)], (60, 64, 74), k); disc(im, 1.45, 1.55, .82, (250, 250, 248), k, .62, .82, 1.04); disc(im, 1.68, 1.5, .58, (176, 186, 198), k, .4); disc(im, .8, .95, .42, (250, 250, 248), k, .44, .85, 1.04)
    poly(im, [(.5, .95), (.02, 1.08), (.5, 1.2)], (246, 190, 60), k); disc(im, .68, .92, .075, (40, 34, 40), k); bar(im, (.54, .78), (.82, .84), .05, (60, 50, 54), k); poly(im, [(.34, .12), (1.24, .12), (1.28, .72), (.3, .72)], (206, 82, 66), k); poly(im, [(.3, .36), (1.27, .36), (1.27, .54), (.3, .54)], CREAM, k, .9, 1.05, 2); disc(im, .79, .14, .46, (222, 226, 234), k, .1)
@thing(3.4, 1.7)
def lifeboat(im, d, k, _="1"):  # a little rowing boat on its chocks, with a blanket folded in it
    [poly(im, [(x, 1.25), (x + .5, 1.25), (x + .6, 1.65), (x - .1, 1.65)], DARK, k) for x in (.75, 2.1)]; disc(im, 1.7, .62, 1.55, (120, 78, 50), k, .36); poly(im, [(1.1, .42), (2.2, .42), (2.3, .82), (1.0, .82)], (92, 144, 190), k, .9, 1.1, 3); poly(im, [(1.05, .6), (2.25, .6), (2.27, .7), (1.03, .7)], (250, 240, 220), k, .95, 1.05, 1)
    L = [(1.7 - 1.62 * math.cos(t), .62 + .34 * math.sin(t)) for t in np.linspace(0, math.pi, 17)]; poly(im, L + [(2.9, 1.2), (2.3, 1.42), (1.1, 1.42), (.5, 1.2)], (250, 244, 228), k, .72, 1.05); rope(im, [(x, y + .1) for x, y in L], k, .12, (206, 82, 66))
@thing(1.2, 1.5)
def worldsign(im, d, k, _="1"): bar(im, (.6, 1.45), (.6, .8), .12, GOLD, k); box(im, .04, .06, 1.16, .9, CREAM, k, .06, .92, 1.04); disc(im, .6, .4, .22, (86, 164, 206), k); [poly(im, P, (122, 186, 92), k, .9, 1.1, 1) for P in ([(.46, .34), (.56, .26), (.62, .38), (.52, .46)], [(.62, .46), (.72, .4), (.74, .52), (.66, .56)])]; [bar(im, (.2, y), (1.0, y), .035, (120, 60, 60), k) for y in (.7, .78)]
@thing(7, 1.3)
def lamps(im, d, k, _="1"):  # a string of little glass lamps, all lit
    dip = lambda x: .12 + .34 * abs(math.sin(x / 7 * math.pi * 2)); rope(im, [(x, dip(x)) for x in np.linspace(.05, 6.95, 40)], k, .045, GOLD)
    for i in range(12): x = .6 + i * .527; y = dip(x) + .22; c = ((255, 214, 110), (255, 150, 130), (150, 214, 250), (190, 240, 150))[i % 4]; glow(im, x, y + .05, .36, c, k, 150); disc(im, x, y, .13, c, k, .16, .95, 1.1)
@thing(1.4, 1.7)
def emptypost(im, d, k, _="1"): bar(im, (.7, 1.65), (.7, .15), .16, WOOD, k); bar(im, (.35, .28), (1.05, .28), .12, WOOD, k); bar(im, (.7, .34), (.7, .48), .07, GOLD, k)
@thing(1.4, 1.7)
def handlepost(im, d, k, _="1"):  # the hatch handle, hung on its hook
    bar(im, (.7, 1.65), (.7, .15), .16, WOOD, k); bar(im, (.35, .28), (1.05, .28), .12, WOOD, k); q = ImageDraw.Draw(im)
    for w, c in ((.2, INK), (.13, GOLD)): o = (.2 - w) / 2; q.ellipse(((.34 + o) * k, (.34 + o) * k, (1.06 - o) * k, (1.06 - o) * k), outline=c, width=int(w * k))
    bar(im, (.7, .98), (.7, 1.3), .16, BRASS, k); poly(im, [(.95, 1.0), (1.32, 1.08), (1.28, 1.34), (.91, 1.26)], CREAM, k, .92, 1.04, 2)
@thing(9, 14)
def mast(im, d, k, _="1"):
    bar(im, (4.5, 13.95), (4.5, .3), .46, WOOD, k); w = 3.9; g = Image.new("RGBA", im.size, (0, 0, 0, 0)); ImageDraw.Draw(g).ellipse((3.8 * k, 13.65 * k, 5.4 * k, 13.98 * k), fill=(40, 30, 30, 110)); im.alpha_composite(g.filter(ImageFilter.GaussianBlur(k * .06)))
    for i in range(8): x0, x1 = .6 + i * w / 4, .6 + (i + 1) * w / 4; poly(im, [(x0, 1.1), (x1, 1.1), (x1, 1.75 + .12 * math.sin(i * 1.9)), (x0, 1.75 + .12 * math.sin((i - 1) * 1.9))], (232, 88, 78) if i % 2 else (252, 246, 230), k, .82, 1.1)
    bar(im, (.3, 1.0), (8.7, 1.0), .24, WOOD, k); bar(im, (4.5, 1.2), (4.5, .3), .4, WOOD, k); disc(im, 4.5, .28, .22, GOLD, k); [rope(im, [(4.5 + s * 3.9, 1.1), (4.5 + s * .5, 13.4)], k, .04) for s in (-1, 1)]
def _fade(im, k, y0, y1): a = np.asarray(im).astype(np.float32).copy(); h = a.shape[0]; t = np.clip(1 - (np.arange(h) / k - y0) / (y1 - y0), 0, 1); a[..., 3] *= t[:, None]; im.paste(Image.fromarray(a.astype(np.uint8), "RGBA"))
@thing(9, 8)
def mastdown(im, d, k, n="1"):  # what holds a platform up: a thick edge, two braces, and the mast going down and down until the sea haze hides it
    poly(im, [(4.05, .2), (4.95, .2), (4.72, 7.9), (4.28, 7.9)], WOOD, k, .6, 1.2); [bar(im, (x, .5), (4.5 + s_ * .2, 3.1), .3, (150, 100, 62), k) for x, s_ in ((1.0, -1), (8.0, 1))]
    for y in (3.0, 3.35, 5.2): bar(im, (4.0, y), (5.0, y), .14, (214, 182, 126), k)
    _fade(im, k, 2.6, 7.6); box(im, .03, 0, 8.97, .5, (168, 114, 70), k, .04)
    if n == "3": _fade(im, k, 2.2, 4.6)
    if n == "2": a = np.asarray(im).copy(); a[:int(1.02 * k), int(3.95 * k):int(5.95 * k), 3] = 0; im.paste(Image.fromarray(a, "RGBA"))
@thing(9, 9)
def bigsail(im, d, k, col="e8584e"):
    c = rgbof(col); bar(im, (4.5, 8.95), (4.5, .1), .4, WOOD, k); _fade(im, k, 6.2, 8.9)
    for i in range(8):
        a, b = .3 + i * 1.05, .3 + (i + 1) * 1.05; dip = lambda x: .5 * math.sin((x - .3) / 8.4 * math.pi); poly(im, [(a, .8), (b, .8), (b, 5.2 + dip(b)), (a, 5.2 + dip(a))], c if i % 2 else (252, 246, 230), k, .8, 1.12)
    bar(im, (.1, .7), (8.9, .7), .26, WOOD, k)
@thing(1.4, 1.8)
def shipbell(im, d, k, _="1"): [bar(im, (x, 1.75), (x, .3), .13, WOOD, k) for x in (.2, 1.2)]; bar(im, (.1, .26), (1.3, .26), .15, WOOD, k); poly(im, [(.55, .4), (.85, .4), (.95, .85), (1.08, 1.12), (.32, 1.12), (.45, .85)], GOLD, k); disc(im, .7, 1.2, .08, (130, 90, 44), k)
@thing(2, 1.4)
def orangebox(im, d, k, _="1"): r = np.random.default_rng(3); [disc(im, .35 + i % 6 * .26 + r.uniform(-.03, .03), .5 - i // 6 * .16, .17, (244, 148, 46), k) for i in range(11)]; box(im, .1, .55, 1.9, 1.32, (214, 164, 104), k); bar(im, (.12, .94), (1.88, .94), .05, DARK, k)
@thing(6.1, 1.1)
def shiprail(im, d, k, _="1"): [poly(im, [(x - .1, .25), (x + .1, .25), (x + .06, .95), (x - .06, .95)], (250, 240, 218), k) for x in np.arange(.3, 6, .5)]; bar(im, (0, .2), (6.1, .2), .22, (206, 82, 66), k); bar(im, (0, .95), (6.1, .95), .14, WOOD, k)
@thing(2.4, 2)
def hatch(im, d, k, _="1"): box(im, .05, .05, 2.35, 1.95, DARK, k); box(im, .22, .2, 2.18, 1.8, (44, 32, 34), k); [bar(im, (.2, y), (2.2, y), .1, PALE, k) for y in (.55, .95, 1.35)]; [bar(im, (x, .2), (x, 1.8), .1, PALE, k) for x in (.7, 1.2, 1.7)]
@thing(3, 5)
def shrouds(im, d, k, _="1"): [rope(im, [(.2 + i * .62, 4.9), (1.3 + i * .12, .05)], k, .07) for i in range(5)]; [rope(im, [(.25 + t * 1.05, 4.9 - t * 4.8), (2.7 - t * .95, 4.9 - t * 4.8)], k, .06) for t in np.arange(.08, .95, .1)]
@thing(1.2, 1.8)
def spyglass(im, d, k, _="1"): [bar(im, (.6, .8), (x, 1.75), .1, WOOD, k) for x in (.2, .6, 1.0)]; bar(im, (.1, .95), (.85, .5), .24, BRASS, k); bar(im, (.75, .56), (1.12, .34), .3, GOLD, k)
@thing(1.4, .9)
def shellbits(im, d, k, _="1"):
    for x, y, c in ((.3, .4, (250, 206, 196)), (.75, .6, (252, 236, 206)), (1.1, .35, (236, 188, 214))): poly(im, [(x + .15 * math.cos(a), y - .15 * math.sin(a)) for a in np.linspace(0, math.pi, 9)] + [(x, y + .08)], c, k, .8, 1.12, 2)
@thing(4.4, 2.2)
def bigraft(im, d, k, _="1"): _planks(im, k, 4.4, 2.1, 5, (206, 150, 92)); [rope(im, [(x, 0), (x + .06, 2.1)], k, .1) for x in (.5, 3.8)]
@thing(2.6, 3.4)
def orangetree(im, d, k, _="1"):
    bar(im, (1.3, 3.35), (1.3, 1.9), .28, (150, 104, 66), k); r = np.random.default_rng(6)
    for x, y, z in ((.75, 1.5, .62), (1.9, 1.5, .62), (1.3, .85, .72), (1.3, 1.65, .7)): disc(im, x, y, z, (72, 150, 74), k, z * .9)
    for i in range(16): a, q = r.uniform(0, 6.28), r.uniform(.1, .95); disc(im, 1.3 + math.cos(a) * q, 1.3 + math.sin(a) * q * .85, .13, (248, 152, 44), k)
@thing(1.4, 1.1)
def wateringcan(im, d, k, _="1"): bar(im, (.75, .7), (1.12, .3), .11, (96, 164, 150), k); box(im, .2, .4, .8, 1.02, (112, 184, 168), k, .08); q = ImageDraw.Draw(im); q.arc((.05 * k, .1 * k, .7 * k, .75 * k), 150, 330, fill=INK, width=int(.09 * k)); disc(im, 1.12, .3, .1, (96, 164, 150), k)
@thing(1.3, .9)
def fallenoranges(im, d, k, _="1"): [disc(im, x, y, .12, c, k) for x, y, c in ((.3, .5, (248, 152, 44)), (.62, .66, (240, 130, 36)), (.95, .42, (250, 172, 66)))]; poly(im, [(.42, .3), (.6, .2), (.7, .32), (.52, .4)], (84, 160, 80), k, .8, 1.2, 2)
@thing(1.5, 1.5)
def globe(im, d, k, _="1"):  # the world, in a brass ring
    disc(im, .75, .75, .66, BRASS, k); disc(im, .75, .75, .55, (86, 164, 206), k); q = ImageDraw.Draw(im)
    for P in ([(.4, .5), (.6, .36), (.78, .48), (.7, .68), (.5, .72)], [(.82, .8), (1.0, .7), (1.12, .84), (1.0, 1.04), (.86, 1.0)], [(.5, .95), (.62, .88), (.68, 1.06), (.56, 1.14)]): q.polygon([(x * k, y * k) for x, y in P], fill=(122, 186, 92), outline=INK)
    bar(im, (.22, 1.2), (1.28, .3), .05, GOLD, k)
@thing(18.4, 10.6)
def globetrack(im, d, k, _="1"):  # a brass groove in the floor: right, down and back to the middle, on to the left, down, and right again into its hollow
    P = [(1.5, .9), (17.5, .9), (17.5, 4.9), (9.5, 4.9), (1.5, 4.9), (1.5, 8.9), (17.5, 8.9)]
    for w, c in ((.62, INK), (.5, GOLD), (.26, (112, 66, 44))): q = ImageDraw.Draw(im); q.line([(x * k, y * k) for x, y in P], fill=c, width=int(w * k), joint="curve")
    q = ImageDraw.Draw(im)
    for x, y, dx, dy in ((7, .9, 1, 0), (12, .9, 1, 0), (17.5, 3, 0, 1), (13.5, 4.9, -1, 0), (5, 4.9, -1, 0), (1.5, 7, 0, 1), (6, 8.9, 1, 0), (12, 8.9, 1, 0)): q.polygon([((x + dx * .5) * k, (y + dy * .5) * k), ((x - dx * .2 - dy * .32) * k, (y - dy * .2 + dx * .32) * k), ((x - dx * .2 + dy * .32) * k, (y - dy * .2 - dx * .32) * k)], fill=(252, 226, 130), outline=INK)
    disc(im, 9.5, 4.9, .5, GOLD, k); disc(im, 9.5, 4.9, .34, (112, 66, 44), k); q.ellipse((16.78 * k, 7.95 * k, 18.22 * k, 9.5 * k), fill=(84, 46, 38), outline=GOLD, width=int(.12 * k))
@thing(2.6, 3.4)
def glasswindow(im, d, k, col="e8584e"):  # coloured glass, with the sun behind it
    c = rgbof(col); shade(im, (0, 0, 2.6 * k, 3.4 * k), GOLD, lambda m: (m.pieslice((.1 * k, .1 * k, 2.5 * k, 2.6 * k), 180, 360, fill=255), m.rectangle((.1 * k, 1.35 * k, 2.5 * k, 3.3 * k), fill=255)), .8, 1.15); q = ImageDraw.Draw(im); r = np.random.default_rng(sum(c)); pal = [c, (252, 240, 196), tuple(min(255, int(v * .6 + 100)) for v in c), (250, 206, 96), (150, 214, 232)]
    m = Image.new("L", im.size, 0); g = ImageDraw.Draw(m); g.pieslice((.28 * k, .28 * k, 2.32 * k, 2.42 * k), 180, 360, fill=255); g.rectangle((.28 * k, 1.35 * k, 2.32 * k, 3.12 * k), fill=255); lay = Image.new("RGBA", im.size, (70, 40, 40, 255)); L = ImageDraw.Draw(lay)
    for i in range(6):
        for j in range(8): x, y = .3 + i * .35, .3 + j * .37; L.polygon([((x + .17) * k, y * k), ((x + .34) * k, (y + .18) * k), ((x + .17) * k, (y + .35) * k), (x * k, (y + .18) * k)], fill=pal[int(r.integers(5))] + (255,)); L.polygon([((x + .36) * k, (y + .2) * k), ((x + .5) * k, (y + .36) * k), ((x + .36) * k, (y + .52) * k), ((x + .2) * k, (y + .36) * k)], fill=pal[int(r.integers(5))] + (255,))
    im.paste(lay, (0, 0), m)
@thing(2.2, 5)
def rafttied(im, d, k, n="1"):  # hatch covers, lying along the bank with a rope round them
    [box(im, i * .44, .05, (i + 1) * .44 - .02, 4.6, tuple(int(c * (1 - .07 * (i % 2))) for c in (206, 150, 92)), k, .03, .85, 1.12) for i in range(5)]; [rope(im, [(0, y), (2.2, y + .06)], k, .1) for y in (.6, 4.0)]
    if n == "1": rope(im, [(1.9, 4.0), (2.05, 4.5), (1.7, 4.95)], k, .1, (226, 96, 74))
@thing(3.6, 2)
def farship(im, d, k, _="1"):  # the Countess from a long way off, hazy
    q = made("hull"); q = q.resize((int(3.4 * k), int(q.height * 3.4 * k / q.width)), Image.LANCZOS); a = np.asarray(q).astype(np.float32).copy(); a[..., :3] = a[..., :3] * .62 + np.array([120, 196, 216]) * .38; g = Image.new("RGBA", im.size, (0, 0, 0, 0)); ImageDraw.Draw(g).ellipse((.1 * k, 1.35 * k, 3.5 * k, 1.8 * k), fill=(230, 250, 252, 120)); im.alpha_composite(g.filter(ImageFilter.GaussianBlur(k * .08))); im.alpha_composite(Image.fromarray(a.astype(np.uint8), "RGBA"), (int(.1 * k), int(.12 * k)))
@thing(1.4, 1.6)
def tinysign(im, d, k, _="1"): bar(im, (.7, 1.55), (.7, .8), .12, WOOD, k); box(im, .1, .1, 1.3, .95, CREAM, k, .05); poly(im, [(.35, .55), (.95, .55), (.85, .75), (.45, .75)], (206, 82, 66), k, .9, 1.1, 2); poly(im, [(.62, .2), (.62, .5), (.86, .5)], (64, 146, 208), k, .9, 1.1, 2); [disc(im, .25 + i * .15, .85, .025, INK, k) for i in range(7)]
@thing(1, .46)
def trimh(im, d, k, n="1"): box(im, -.05, .02, 1.05, .44, ((150, 96, 58), GOLD)[n == "2"], k, .01, .75, 1.15)
@thing(.46, 1)
def trimv(im, d, k, n="1"): box(im, .02, -.05, .44, 1.05, ((150, 96, 58), GOLD)[n == "2"], k, .01, .75, 1.15)
@thing(4, 5)
def glasslight(im, d, k, col="e8584e"):  # its colours, lying on the floor
    c = rgbof(col); g = Image.new("RGBA", im.size, (0, 0, 0, 0)); q = ImageDraw.Draw(g)
    for i in range(3):
        for j in range(5): x, y = .5 + i * .9 + j * .12, .2 + j * .9; q.polygon([((x + .4) * k, y * k), ((x + .85) * k, (y + .42) * k), ((x + .5) * k, (y + .84) * k), ((x + .05) * k, (y + .42) * k)], fill=[c, (252, 226, 130), (150, 214, 232)][(i + j) % 3] + (74 - j * 8,))
    im.alpha_composite(g.filter(ImageFilter.GaussianBlur(k * .05)))
@thing(2.4, 1.9)
def goldtable(im, d, k, _="1"): poly(im, [(.2, .7), (2.2, .7), (2.35, 1.8), (.05, 1.8)], CREAM, k, .8, 1.05); disc(im, 1.2, .65, 1.08, (250, 244, 230), k, .32, .9, 1.04); [disc(im, x, .55, .13, GOLD, k, .16) for x in (.7, 1.2, 1.7)]
@thing(3.4, 2.6)
def piano(im, d, k, _="1"): box(im, .1, .2, 3.3, 1.5, (92, 44, 52), k, .08); box(im, .05, 1.4, 3.35, 1.85, (112, 54, 62), k); box(im, .3, 1.5, 3.1, 1.74, (250, 246, 236), k, .02, .95, 1.03); q = ImageDraw.Draw(im); [q.rectangle((x * k, 1.5 * k, (x + .09) * k, 1.65 * k), fill=(40, 30, 34)) for x in np.arange(.4, 3.0, .2)]; [bar(im, (x, 2.55), (x, 1.85), .16, (92, 44, 52), k) for x in (.3, 3.1)]; [disc(im, x, 2.25, .14, GOLD, k, .08) for x in (.9, 1.4, 1.9, 2.4)]
@thing(5, 3)
def chandelier(im, d, k, _="1"):
    rope(im, [(2.5, 0), (2.5, 2.05)], k, .06, GOLD); [rope(im, [(2.5, .15), (x, 1.05)], k, .045, GOLD) for x in (.45, 4.55)]; q = ImageDraw.Draw(im); q.arc((.3 * k, -.6 * k, 4.7 * k, 2.1 * k), 0, 180, fill=INK, width=int(.17 * k)); q.arc((.33 * k, -.57 * k, 4.67 * k, 2.07 * k), 0, 180, fill=GOLD, width=int(.11 * k))
    for i in range(7): x = .5 + i * .667; y = .75 + 1.3 * math.sqrt(max(0, 1 - ((x - 2.5) / 2.2) ** 2)); glow(im, x, y - .3, .32, (255, 226, 140), k); disc(im, x, y - .28, .11, (255, 244, 196), k, .16, .95, 1.05); disc(im, x, y + .25, .1, (178, 226, 244), k, .2)
@thing(.9, 4.4)
def golddoor(im, d, k, _="1"): box(im, .08, .1, .82, 4.3, GOLD, k, .1); [box(im, .2, y, .7, y + .8, (206, 150, 58), k, .05) for y in (.4, 1.45, 2.5, 3.4 - .02)]; disc(im, .45, 2.35, .12, (150, 214, 232), k)


def critters():
    """Stand-ins for the battle line, made from paintings already here (the Mac's painter may send better: docs/pictures-wanted-adv-mine-ship.md)."""
    import json
    B = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "public-godlee", "battle"); idx = json.load(open(f"{B}/index.json")); P = os.path.join(os.path.dirname(os.path.abspath(__file__)), "props", "countess")
    op = lambda n: Image.open(f"{B}/{n}.webp").convert("RGBA")
    def dye(im, hue, sat=1., light=1.): a = np.asarray(im).astype(np.float32).copy(); o = cityart._hue(a[..., :3], hue); m = o.mean(-1, keepdims=True); a[..., :3] = np.clip((m + (o - m) * sat) * light, 0, 255); return Image.fromarray(a.astype(np.uint8), "RGBA")
    crab = op("gl-reef-crab"); w = 400; crab = crab.resize((w, int(crab.height * w / crab.width)), Image.LANCZOS); im = Image.new("RGBA", (560, 700), (0, 0, 0, 0)); k2 = 200  # the boot is drawn big, then shrunk
    boot = Image.new("RGBA", (1120, 1400), (0, 0, 0, 0)); LACE = (240, 222, 178)
    poly(boot, [(1.75, 2.75), (4.35, 2.75), (4.3, 4.3), (4.45, 5.6), (4.4, 6.5), (.5, 6.5), (.35, 5.8), (.6, 5.25), (1.2, 4.95), (1.8, 4.55)], (164, 100, 60), k2, .6, 1.25, 6); poly(boot, [(.32, 6.3), (4.5, 6.3), (4.55, 6.75), (3.2, 6.75), (3.05, 6.62), (.3, 6.62)], (84, 54, 44), k2)
    shade(boot, (.4 * k2, 5.1 * k2, 1.6 * k2, 6.4 * k2), (188, 124, 78), lambda m: m.pieslice((.45 * k2, 5.2 * k2, 2.3 * k2, 7.3 * k2), 180, 262, fill=255), .7, 1.25, 4); box(boot, 1.55, 2.5, 4.5, 3.1, (206, 144, 92), k2, .22)
    for y in (3.45, 3.9, 4.35): rope(boot, [(1.9, y), (2.75, y + .2)], k2, .09, LACE); rope(boot, [(1.9, y + .22), (2.75, y - .02)], k2, .09, LACE)
    rope(boot, [(2.3, 4.65), (1.75, 5.0), (1.95, 5.35)], k2, .08, LACE); rope(boot, [(2.3, 4.65), (2.8, 4.95), (2.65, 5.3)], k2, .08, LACE); boot = boot.resize((560, 700), Image.LANCZOS)
    top = 268 - int(crab.height * .62); im.alpha_composite(crab, (92, top)); m = np.asarray(im).copy(); m[290:, :, 3] = 0; im = Image.fromarray(m, "RGBA"); im.alpha_composite(boot)  # he looks out over the top
    claw = crab.crop((0, int(crab.height * .5), int(w * .44), crab.height)); im.alpha_composite(claw, (92, top + int(crab.height * .5))); im = im.crop(im.getchannel("A").getbbox())
    out = {"gl-bootcrab": (im, "gl-reef-crab"), "gl-bossparrot": (dye(op("mistwing"), 165, 1.5, 1.05), "mistwing"), "gl-coralnewt": (dye(op("gl-tide-newt"), 150, 1.1, 1.12), "gl-tide-newt"), "gl-captaincrab": (Image.open(f"{P}/gl-captaincrab.webp").convert("RGBA"), None)}
    out["gl-tingull"] = (made("tingull").resize((520, 520), Image.LANCZOS), None)
    for n, (q, like) in out.items():
        if os.path.exists(f"{P}/{n}.webp"): q = Image.open(f"{P}/{n}.webp").convert("RGBA")
        q.save(f"{B}/{n}.webp", quality=88, method=4); idx[n] = dict(file=n + ".webp", rig="beast", h={"gl-captaincrab": 80, "gl-tingull": 60, "gl-bossparrot": 28}.get(n, 26), left=True)
    json.dump(idx, open(f"{B}/index.json", "w"), indent=1)


if __name__ == "__main__": critters()
