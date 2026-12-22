"""The House of a Thousand Mornings' own things (adv_morning.py): mirrors, sun-locks, coloured glass, domes, wind towers, orange
trees and fountains, after old Persian buildings and gardens; Hodhod the hoopoe; and the Simurgh made of mirrors."""
import math
import numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage as ndi
from advart import BRASS, IRON, STONE, WOOD, _figure, _glow, _p
from advart_kettle import poly
from cityart import INK, rgbof, shade, thing

TURQ, LAPIS, SAND, CREAM = (54, 178, 184), (44, 84, 168), (222, 184, 128), (250, 238, 210)
GLASS = {"gold": (255, 200, 60), "red": (232, 66, 60), "blue": (62, 128, 236), "green": (60, 190, 110)}
def star(q, k, x, y, r, col, line=5, n=8):
    p = [((x + math.cos(i * math.pi / n) * r * (1 if i % 2 == 0 else .74)) * k, (y + math.sin(i * math.pi / n) * r * (1 if i % 2 == 0 else .74)) * k) for i in range(2 * n)]; q.polygon(p, fill=col, outline=INK, width=line)


@thing(1.2, 1.7)
def suneye(im, d, k, way="right"):  # a round hole in a tiled stone, with sunshine pouring in
    shade(im, (.06 * k, .3 * k, 1.14 * k, 1.68 * k), SAND, lambda m: m.rounded_rectangle((.1 * k, .36 * k, 1.1 * k, 1.64 * k), 30, fill=255), .7, 1.15); q = ImageDraw.Draw(im); star(q, k, .6, .94, .46, TURQ); _glow(im, k, .6, .94, .4, (255, 226, 120), 210); q = ImageDraw.Draw(im); q.ellipse((.36 * k, .7 * k, .84 * k, 1.18 * k), fill=(255, 250, 220), outline=(214, 160, 60), width=9)


def _mirror(im, k, kind, y0=0., frame=BRASS):
    """A tall mirror seen a little from above, standing cornerwise: 'a' lies like /, 'b' like \\."""
    s = 1 if kind == "a" else -1; X = lambda x: .7 + s * (x - .7); a, b = (.2, 1.5 + y0), (1.2, 1.04 + y0); h = .98
    q = ImageDraw.Draw(im); q.polygon(_p(k, (X(.12), 1.62 + y0), (X(.3), 1.72 + y0), (X(1.3), 1.2 + y0), (X(1.14), 1.08 + y0)), fill=(80, 60, 44, 110))
    poly(im, k, frame, [(X(a[0] - .06), a[1] + .08), (X(b[0] + .06), b[1] + .06), (X(b[0] + .06), b[1] - h - .02), (X((a[0] + b[0]) / 2), (a[1] + b[1]) / 2 - h - .28), (X(a[0] - .06), a[1] - h)], .6, 1.3, 5)
    pts = [(X(a[0] + .05), a[1] - .04), (X(b[0] - .05), b[1] - .02), (X(b[0] - .05), b[1] - h + .1), (X((a[0] + b[0]) / 2), (a[1] + b[1]) / 2 - h - .1), (X(a[0] + .05), a[1] - h + .12)]; poly(im, k, (196, 232, 240), pts, .8, 1.22, 3); q = ImageDraw.Draw(im)
    for t, w in ((.25, .1), (.42, .05), (.72, .07)): x, y = a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t; q.line(_p(k, (X(x), y - .16), (X(x + .16), y - h * .86)), fill=(255, 255, 255, 230), width=int(w * k))


@thing(1.4, 1.9)
def sunmirror(im, d, k, kind="a"): _mirror(im, k, kind); shade(im, (.4 * k, 1.3 * k, 1.0 * k, 1.86 * k), TURQ, lambda m: m.ellipse((.44 * k, 1.36 * k, .96 * k, 1.8 * k), fill=255), .7, 1.2, 4)


@thing(1.4, 1.9)
def cartmirror(im, d, k, kind="a"): _mirror(im, k, kind, 0., (206, 96, 70)); q = ImageDraw.Draw(im); [q.ellipse(((x - .16) * k, 1.48 * k, (x + .16) * k, 1.8 * k), fill=WOOD, outline=INK, width=8) for x in (.36, 1.04)]


@thing(1.05, 1.4)
def mirrorcart(im, d, k, _="1"):  # the mirror on wheels, folded face down for moving
    shade(im, (.02 * k, .34 * k, 1.03 * k, 1.2 * k), (206, 96, 70), lambda m: m.rounded_rectangle((.06 * k, .4 * k, .99 * k, 1.12 * k), 22, fill=255), .65, 1.2); shade(im, (.12 * k, .42 * k, .93 * k, .96 * k), (196, 232, 240), lambda m: m.rounded_rectangle((.17 * k, .48 * k, .88 * k, .9 * k), 14, fill=255), .85, 1.2, 3); q = ImageDraw.Draw(im); q.line(_p(k, (.3, .84), (.5, .54)), fill=(255, 255, 255), width=20); [q.ellipse(((x - .15) * k, 1.02 * k, (x + .15) * k, 1.32 * k), fill=WOOD, outline=INK, width=8) for x in (.26, .79)]


@thing(1.4, 1.6)
def sunlock(im, d, k, arg="gold"):  # a stone sun with a glass middle; "+": lit
    lit = arg.endswith("+"); c = GLASS[arg.rstrip("+")]
    if lit: _glow(im, k, .7, .74, .66, c, 200)
    shade(im, (.24 * k, 1.12 * k, 1.16 * k, 1.58 * k), SAND, lambda m: m.polygon(_p(k, (.4, 1.16), (1.0, 1.16), (1.12, 1.54), (.28, 1.54)), fill=255), .65, 1.1); q = ImageDraw.Draw(im); star(q, k, .7, .74, .62, (250, 206, 96) if lit else (190, 162, 122), 7, 8); star(q, k, .7, .74, .44, TURQ if lit else (110, 142, 142), 5, 8)
    v = c if lit else tuple(int(x * .45 + 50) for x in c); q.ellipse((.44 * k, .48 * k, .96 * k, 1.0 * k), fill=v, outline=INK, width=7); q.ellipse((.54 * k, .56 * k, .72 * k, .7 * k), fill=tuple(min(255, x + 90) for x in v))


@thing(1.4, 2.1)
def glasspane(im, d, k, col="red"):  # a turning frame of coloured glass
    for x in (.12, 1.12): shade(im, ((x - .03) * k, .24 * k, (x + .2) * k, 2.06 * k), WOOD, lambda m: m.rectangle((x * k, .3 * k, (x + .16) * k, 2.02 * k), fill=255))
    c = GLASS[col]; poly(im, k, WOOD, [(.06, .42), (.7, .06), (1.34, .42), (1.34, .56), (.06, .56)]); shade(im, (.26 * k, .5 * k, 1.14 * k, 1.8 * k), c, lambda m: m.rectangle((.28 * k, .54 * k, 1.12 * k, 1.76 * k), fill=255), .85, 1.25, 4); q = ImageDraw.Draw(im)
    for i in range(3):
        for j in range(4): x, y = .42 + i * .28, .72 + j * .3; q.polygon(_p(k, (x, y - .15), (x + .14, y), (x, y + .15), (x - .14, y)), fill=tuple(min(255, v + 50) for v in c) if (i + j) % 2 else tuple(int(v * .82) for v in c), outline=(92, 60, 36), width=7)


@thing(1.2, 1.6)
def prism(im, d, k, _="1"):  # a great wedge of clear glass on a stand
    _glow(im, k, .6, .7, .5, (220, 240, 255), 120); poly(im, k, SAND, [(.2, 1.56), (.32, 1.2), (.88, 1.2), (1.0, 1.56)]); poly(im, k, (214, 240, 250), [(.12, 1.2), (.6, .16), (1.08, 1.2)], .8, 1.2, 5); q = ImageDraw.Draw(im); q.line(_p(k, (.6, .22), (.74, 1.16)), fill=(255, 255, 255), width=10)
    for i, c in enumerate(((235, 80, 70), (250, 170, 50), (250, 230, 90), (90, 200, 120), (80, 140, 240), (170, 100, 230))): q.line(_p(k, (.66 + i * .012, .7 + i * .075), (.98 + i * .012, .98 + i * .038)), fill=(*c, 210), width=12)


@thing(5, 4.6)
def dome(im, d, k, col="36b2b8"):  # a tiled dome, up to its shoulders in sand
    c = rgbof(col); shade(im, (.25 * k, 3.2 * k, 4.75 * k, 4.5 * k), (228, 196, 146), lambda m: m.rectangle((.4 * k, 3.3 * k, 4.6 * k, 4.4 * k), fill=255), .7, 1.12, 5); prof = [(2.5, .5), (2.95, .78), (3.6, 1.25), (4.15, 1.95), (4.35, 2.7), (4.2, 3.4), (.8, 3.4), (.65, 2.7), (.85, 1.95), (1.4, 1.25), (2.05, .78)]; poly(im, k, c, prof, .5, 1.45, 6); q = ImageDraw.Draw(im)
    for i in range(9):  # tiled ribs, closer at the edges as on a round thing
        a = -1.25 + i * .3125; x = 2.5 + math.sin(a) * 1.8; q.line([((2.5 + (x - 2.5) * f) * k, (.55 + g) * k) for f, g in ((0, 0), (.45, .5), (.8, 1.2), (1, 2.0), (.95, 2.8))], fill=tuple(int(v * .72) for v in c), width=9, joint="curve")
    for y, r, n in ((1.7, 1.25, 5), (2.45, 1.6, 7)):
        for i in range(n): a = -1.05 + 2.1 * i / (n - 1); star(q, k, 2.5 + math.sin(a) * r, y + .06 * math.cos(a), .17 * (.45 + .55 * math.cos(a)), (250, 232, 170), 4)
    q.rectangle((.55 * k, 3.36 * k, 4.45 * k, 3.72 * k), fill=LAPIS, outline=INK, width=6)
    for i in range(10): star(q, k, .78 + i * .38, 3.54, .14, (250, 238, 210), 3)
    shade(im, (2.32 * k, .02 * k, 2.68 * k, .62 * k), BRASS, lambda m: (m.ellipse((2.38 * k, .22 * k, 2.62 * k, .5 * k), fill=255), m.polygon(_p(k, (2.44, .3), (2.5, .03), (2.56, .3)), fill=255)), line=3)
    sand = [(0, 4.6), (0, 4.34)] + [(i * .125, 4.3 - .62 * math.exp(-((i * .125 - .42) / .42) ** 2) - .66 * math.exp(-((i * .125 - 4.55) / .44) ** 2) - .16 * math.exp(-((i * .125 - 2.3) / .8) ** 2)) for i in range(41)] + [(5, 4.6)]; ImageDraw.Draw(im).polygon(_p(k, *sand), fill=(244, 214, 160))
    a = np.array(im); h, w = a.shape[:2]; yy, xx = np.mgrid[0:h, 0:w] / k; low = np.clip((yy - 3.9) * 4, 0, 1); keep = np.clip(np.minimum(np.minimum(xx, 5 - xx) / .7, (4.6 - yy) / .4), 0, 1); a[..., 3] = (a[..., 3] * (1 - low + low * keep)).astype(np.uint8); im.paste(Image.fromarray(a))  # the sand it stands in has no edge


@thing(2, 4)
def windtower(im, d, k, _="1"):  # a badgir: slots at the top catch the breeze and send it down inside
    shade(im, (.2 * k, .3 * k, 1.8 * k, 3.96 * k), (226, 190, 136), lambda m: (m.rectangle((.34 * k, .7 * k, 1.66 * k, 3.9 * k), fill=255), m.rectangle((.24 * k, .42 * k, 1.76 * k, 1.9 * k), fill=255)), .6, 1.2, 5); q = ImageDraw.Draw(im)
    for i in range(4): x = .38 + i * .34; q.rounded_rectangle((x * k, .62 * k, (x + .22) * k, 1.62 * k), 28, fill=(92, 62, 44), outline=INK, width=5)
    q.rectangle((.24 * k, 1.72 * k, 1.76 * k, 1.96 * k), fill=TURQ, outline=INK, width=5); [star(q, k, .42 + i * .29, 1.84, .1, CREAM, 3) for i in range(5)]
    for y in (.32, .5): q.line(_p(k, (.1, y), (1.9, y)), fill=WOOD, width=17)
    for y in (2.6, 3.2): q.line(_p(k, (.4, y), (1.6, y)), fill=(196, 156, 104), width=8)


@thing(2, 2.5)
def orangetree(im, d, k, _="1"):
    shade(im, (.8 * k, 1.5 * k, 1.2 * k, 2.4 * k), (134, 94, 60), lambda m: m.polygon(_p(k, (.9, 1.5), (1.1, 1.5), (1.18, 2.36), (.82, 2.36)), fill=255)); r = np.random.default_rng(3)
    for x, y, z in ((.6, 1.15, .46), (1.4, 1.15, .46), (1, .7, .55), (1, 1.25, .5)): shade(im, ((x - z) * k - 5, (y - z) * k - 5, (x + z) * k + 5, (y + z) * k + 5), (64, 142, 70), lambda m: m.ellipse(((x - z) * k, (y - z * .9) * k, (x + z) * k, (y + z * .9) * k), fill=255), .6, 1.35, 3)
    q = ImageDraw.Draw(im)
    for i in range(60): x, y = r.uniform(.3, 1.7), r.uniform(.3, 1.6); q.ellipse(((x - .06) * k, (y - .03) * k, (x + .06) * k, (y + .03) * k), fill=(96, 176, 86, 190)) if ((x - 1) / .8) ** 2 + ((y - 1) / .7) ** 2 < 1 else None
    for x, y in ((.5, 1.0), (.8, .6), (1.25, .5), (1.55, 1.0), (1.05, 1.0), (.75, 1.4), (1.3, 1.4), (.38, 1.32)): shade(im, ((x - .13) * k, (y - .13) * k, (x + .13) * k, (y + .13) * k), (250, 146, 34), lambda m: m.ellipse(((x - .1) * k, (y - .1) * k, (x + .1) * k, (y + .1) * k), fill=255), .75, 1.25, 3)


@thing(1.1, 3)
def cypress(im, d, k, _="1"): poly(im, k, (52, 116, 72), [(.55, .06), (.78, .8), (.94, 1.7), (.88, 2.5), (.66, 2.84), (.44, 2.84), (.22, 2.5), (.16, 1.7), (.32, .8)], .5, 1.45, 5); q = ImageDraw.Draw(im); [q.line(_p(k, (.55 + s * .1, .7 + i * .3), (.55 + s * (.2 + .03 * i), 1.0 + i * .3)), fill=(98, 164, 104), width=10) for i in range(6) for s in (-1, 1)]; q.rectangle((.49 * k, 2.78 * k, .61 * k, 2.98 * k), fill=(110, 76, 50))


@thing(1.4, 1.2)
def rosebush(im, d, k, col="e85a80"):
    c = rgbof(col); [shade(im, ((x - z) * k - 5, (y - z) * k - 5, (x + z) * k + 5, (y + z) * k + 5), (74, 148, 78), lambda m: m.ellipse(((x - z) * k, (y - z * .85) * k, (x + z) * k, (y + z * .85) * k), fill=255), .6, 1.3, 3) for x, y, z in ((.42, .74, .34), (.98, .74, .34), (.7, .52, .38))]
    for x, y in ((.34, .62), (.62, .4), (.92, .42), (1.1, .74), (.72, .72), (.48, .9), (.92, .92)): shade(im, ((x - .13) * k, (y - .13) * k, (x + .13) * k, (y + .13) * k), c, lambda m: m.ellipse(((x - .1) * k, (y - .09) * k, (x + .1) * k, (y + .09) * k), fill=255), .75, 1.3, 3); q = ImageDraw.Draw(im); [q.arc(((x + dx - .055) * k, (y + dy - .05) * k, (x + dx + .055) * k, (y + dy + .05) * k), t, t + 130, fill=tuple(int(v * .72) for v in c), width=5) for dx, dy, t in ((0, .02, 20), (-.025, -.02, 140), (.03, -.02, 260))]; q.ellipse(((x - .02) * k, (y - .02) * k, (x + .02) * k, (y + .02) * k), fill=(244, 206, 110))  # petals folded round a gold middle


@thing(1.8, 2.2)
def jet(im, d, k, _="1"):  # a fountain playing
    q = ImageDraw.Draw(im)
    for s in (-1, 1):
        for w, h in ((.25, 1.5), (.45, 1.15), (.68, .8)): q.line([((.9 + s * w * t) * k, (1.85 - h * 4 * t * (1 - t) * .9 - .1) * k) for t in np.linspace(0, 1, 16)], fill=(236, 250, 255, 225), width=int(.05 * k), joint="curve")
    q.line(_p(k, (.9, 1.8), (.9, .22)), fill=(244, 252, 255, 235), width=int(.1 * k)); r = np.random.default_rng(2)
    for i in range(34): x, y, z = .9 + r.normal(0, .32), r.uniform(.15, 1.7), r.uniform(.015, .04); q.ellipse(((x - z) * k, (y - z) * k, (x + z) * k, (y + z) * k), fill=(255, 255, 255, 230))
    for w in (.3, .55, .8): q.ellipse(((.9 - w) * k, (1.86 - w * .3) * k, (.9 + w) * k, (1.86 + w * .3) * k), outline=(236, 250, 255, 190), width=9)


@thing(1.4, 1.3)
def samovar(im, d, k, _="1"):  # a brass urn for tea, on a low table with a carpet
    shade(im, (.04 * k, .86 * k, 1.36 * k, 1.28 * k), (176, 54, 50), lambda m: m.rounded_rectangle((.08 * k, .92 * k, 1.32 * k, 1.24 * k), 16, fill=255), .8, 1.15); q = ImageDraw.Draw(im); [star(q, k, .28 + i * .28, 1.08, .1, (250, 210, 110), 3) for i in range(4)]
    shade(im, (.4 * k, .22 * k, 1.0 * k, .98 * k), BRASS, lambda m: (m.ellipse((.44 * k, .3 * k, .96 * k, .82 * k), fill=255), m.rectangle((.58 * k, .7 * k, .82 * k, .94 * k), fill=255)), .55, 1.4); shade(im, (.52 * k, .02 * k, .88 * k, .34 * k), LAPIS, lambda m: m.ellipse((.55 * k, .06 * k, .85 * k, .3 * k), fill=255)); q = ImageDraw.Draw(im); q.line(_p(k, (.92, .6), (1.14, .64), (1.14, .74)), fill=BRASS, width=14)


@thing(2, 2.3)
def sundoor(im, d, k, _="1"):  # a carved door of cedar with a brass sun across the middle
    shade(im, (.02 * k, .02 * k, 1.98 * k, 2.28 * k), (72, 132, 150), lambda m: m.polygon(_p(k, (.06, 2.24), (.06, .8), (1, .06), (1.94, .8), (1.94, 2.24)), fill=255), .7, 1.15, 5); shade(im, (.18 * k, .3 * k, 1.82 * k, 2.24 * k), (152, 98, 58), lambda m: m.polygon(_p(k, (.24, 2.22), (.24, .92), (1, .34), (1.76, .92), (1.76, 2.22)), fill=255), .7, 1.2, 4); q = ImageDraw.Draw(im); q.line(_p(k, (1, .4), (1, 2.2)), fill=INK, width=8)
    star(q, k, 1, 1.32, .5, (236, 184, 74), 7); star(q, k, 1, 1.32, .3, TURQ, 5); q.ellipse((.86 * k, 1.18 * k, 1.14 * k, 1.46 * k), fill=(250, 226, 140), outline=INK, width=5)


@thing(.9, 3)
def sundoorside(im, d, k, _="1"):
    for y in (.1, .68, 1.26, 1.84, 2.42): shade(im, (.2 * k, y * k, .7 * k, (y + .56) * k), (152, 98, 58), lambda m: m.rounded_rectangle((.26 * k, y * k, .64 * k, (y + .5) * k), 16, fill=255), .6, 1.25); star(ImageDraw.Draw(im), k, .45, y + .25, .15, (236, 184, 74), 4)


@thing(1, 2.4)
def carpetrope(im, d, k, _="1"):  # a carpet hung over a rope: closed, but politely
    q = ImageDraw.Draw(im); q.line(_p(k, (.5, .1), (.5, 2.3)), fill=INK, width=20); shade(im, (.14 * k, .3 * k, .86 * k, 2.2 * k), (184, 52, 50), lambda m: m.rectangle((.18 * k, .34 * k, .82 * k, 2.14 * k), fill=255), .8, 1.15); q = ImageDraw.Draw(im); q.rectangle((.27 * k, .46 * k, .73 * k, 2.02 * k), outline=(248, 210, 116), width=9); [star(q, k, .5, y, .17, c, 4) for y, c in ((.78, LAPIS), (1.24, (248, 210, 116)), (1.7, LAPIS))]


@thing(2.4, 1.6)
def awning(im, d, k, _="1"):  # a shade cloth stretched so tight that it bounces
    q = ImageDraw.Draw(im); [q.line(_p(k, (x, .5), (x, 1.55)), fill=INK, width=24) or q.line(_p(k, (x, .5), (x, 1.55)), fill=WOOD, width=15) for x in (.16, 2.24)]
    for i in range(6): x = .1 + i * .37; poly(im, k, (226, 92, 66) if i % 2 else CREAM, [(x, .34), (x + .37, .34), (x + .37, .98), (x + .18, 1.12), (x, .98)], .8, 1.12, 3)


@thing(3, 3.6)
def waterlift(im, d, k, _="1"):  # a cage on a rope, with a barrel of water for a weight
    for x in (.2, 2.6): shade(im, ((x - .04) * k, .1 * k, (x + .26) * k, 3.5 * k), WOOD, lambda m: m.rectangle((x * k, .16 * k, (x + .2) * k, 3.46 * k), fill=255))
    shade(im, (.04 * k, .06 * k, 2.96 * k, .4 * k), WOOD, lambda m: m.rounded_rectangle((.08 * k, .1 * k, 2.92 * k, .34 * k), 14, fill=255)); q = ImageDraw.Draw(im); [q.line(_p(k, (x, .34), (x, y)), fill=(214, 190, 140), width=14) for x, y in ((1.05, 1.7), (2.2, 1.0))]
    shade(im, (1.92 * k, .92 * k, 2.5 * k, 1.7 * k), LAPIS, lambda m: m.rounded_rectangle((1.96 * k, .98 * k, 2.46 * k, 1.64 * k), 30, fill=255)); shade(im, (.42 * k, 1.66 * k, 1.72 * k, 3.4 * k), (232, 190, 104), lambda m: (m.rectangle((.46 * k, 1.7 * k, 1.68 * k, 1.9 * k), fill=255), m.rectangle((.46 * k, 3.1 * k, 1.68 * k, 3.36 * k), fill=255))); q = ImageDraw.Draw(im); [q.line(_p(k, (x, 1.86), (x, 3.14)), fill=(196, 146, 66), width=16) for x in (.52, .8, 1.07, 1.34, 1.62)]


@thing(2.2, 2.6)
def bigwindow(im, d, k, _="1"):  # an orosi: a sash window of hundreds of bits of coloured glass
    shade(im, (.02 * k, .02 * k, 2.18 * k, 2.58 * k), WOOD, lambda m: m.polygon(_p(k, (.06, 2.54), (.06, .9), (1.1, .06), (2.14, .9), (2.14, 2.54)), fill=255), .7, 1.15, 5); r = np.random.default_rng(6); q = ImageDraw.Draw(im); cs = list(GLASS.values()) + [(170, 100, 220), (255, 150, 60)]
    for i in range(9):
        for j in range(11):
            x, y = .22 + i * .22, .42 + j * .2
            if y > .98 - .82 * (1 - abs(x - 1.1) / 1.04) and .2 < x < 2.02 and y < 2.42: q.polygon(_p(k, (x, y - .11), (x + .1, y), (x, y + .11), (x - .1, y)), fill=cs[int(r.integers(len(cs)))], outline=(96, 62, 36), width=4)


@thing(10, 9.4)
def medallion(im, d, k, _="1"):  # the great round star in the middle of the hall: sixteen points inside sixteen points
    q = ImageDraw.Draw(im); q.ellipse((.1 * k, .1 * k, 9.9 * k, 9.3 * k), fill=(250, 214, 120), outline=INK, width=14); q.ellipse((.4 * k, .38 * k, 9.6 * k, 9.02 * k), fill=(30, 62, 136), outline=(250, 238, 210), width=12)
    def ring(r, n, col, dent, line=9, turn=0.): q.polygon([((5 + math.cos(i * math.pi / n + turn) * r * (1 if i % 2 == 0 else dent)) * k, (4.7 + math.sin(i * math.pi / n + turn) * r * .94 * (1 if i % 2 == 0 else dent)) * k) for i in range(2 * n)], fill=col, outline=(250, 238, 210), width=line)
    ring(4.5, 16, (46, 160, 176), .82); ring(3.75, 16, (36, 84, 164), .80, turn=math.pi / 16); ring(3.05, 16, (240, 184, 84), .80); ring(2.4, 8, (28, 58, 128), .76); ring(1.75, 8, (54, 178, 184), .74, turn=math.pi / 8); ring(1.05, 8, (250, 232, 180), .7)
    for i in range(16): a = i * math.pi / 8 + math.pi / 16; star(q, k, 5 + math.cos(a) * 4.15, 4.7 + math.sin(a) * 3.9, .2, (250, 214, 120), 5)


# ---------------------------------------------------------------- creatures: paintings already in the repo, made into somebody new
@thing(3, 3)
def hodhod(im, d, k, _="1"):  # a hoopoe: peach body, black and white bars, a fan of a crest and a long curved bill
    _figure(im, k, "battle/gl-spirecrest.webp", .55, .1, 1.95, hue=-22, sat=.8, light=1.12); a = np.asarray(im).astype(np.float32).copy(); yy, xx = np.mgrid[0:im.height, 0:im.width].astype(np.float32) / k; al = a[..., 3] > 60
    wing = al & (((xx - 1.95) * .8 + (yy - 1.75) * .6) ** 2 / .62 + ((xx - 1.95) * -.6 + (yy - 1.75) * .8) ** 2 / .07 < 1); bar = np.sin((xx * .85 + yy * .55) * 21) > 0; a[..., :3] = np.where(wing[..., None], np.where(bar[..., None], a[..., :3] * .16, 238 + a[..., :3] * .06), a[..., :3])
    im.paste(Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))); lay = Image.new("RGBA", im.size, (0, 0, 0, 0)); q = ImageDraw.Draw(lay); x0, y0 = 1.05, .74
    for i in range(7): t = -2.55 + i * .30; x1, y1 = x0 + math.cos(t) * .66, y0 + math.sin(t) * .6; q.line(_p(k, (x0, y0), (x1, y1)), fill=INK, width=int(.19 * k)); q.line(_p(k, (x0, y0), (x1, y1)), fill=(246, 160, 104), width=int(.14 * k)); q.ellipse(((x1 - .1) * k, (y1 - .1) * k, (x1 + .1) * k, (y1 + .1) * k), fill=(34, 28, 30))
    out = Image.alpha_composite(lay, im); im.paste(out); q = ImageDraw.Draw(im); pts = [((.70 - .66 * t) * k, (1.03 + .30 * t * t) * k) for t in np.linspace(0, 1, 12)]; q.line(pts, fill=(60, 50, 50), width=int(.075 * k), joint="curve")


def _mosaic(a, n, seed, tint):
    """Turns a picture into cut mirror pieces: each shard one flat, bright colour with a pale edge."""
    h, w = a.shape[:2]; r = np.random.default_rng(seed); pts = np.stack([r.uniform(0, h, n), r.uniform(0, w, n)], 1); seeds = np.zeros((h, w), bool); lab = np.zeros((h, w), int)
    for i, (y, x) in enumerate(pts.astype(int)): seeds[y, x] = True; lab[y, x] = i
    d, (iy, ix) = ndi.distance_transform_edt(~seeds, return_indices=True); L = lab[iy, ix]; lum = a[..., :3].mean(-1); on = a[..., 3] > 90; tot = np.bincount(L[on], minlength=n); mean = np.bincount(L[on], lum[on], minlength=n) / np.maximum(tot, 1)
    pal = np.array(tint, np.float32); pick = pal[r.integers(len(pal), size=n)]; shine = r.uniform(.72, 1.3, n); col = pick[L] * ((.26 + mean / 330) * shine)[L][..., None]; e = (L != np.roll(L, 2, 0)) | (L != np.roll(L, 2, 1)); col = np.where(e[..., None], col * .4 + np.array((250, 252, 255)) * .6, col)
    g = (r.random(n) > .88)[L]; col = np.where(g[..., None], np.minimum(255, col * .3 + 190), col); return np.dstack([np.clip(col, 0, 255), a[..., 3]])


@thing(2.2, 4.2)
def pillar(im, d, k, _="1"):  # a tiled column: a stone foot, a band of stars, and a crown like a honeycomb
    d.ellipse((.1 * k, 3.5 * k, 2.1 * k, 4.15 * k), fill=(70, 40, 40, 90)); shade(im, (.2 * k, 3.2 * k, 2.0 * k, 4.0 * k), (236, 200, 164), lambda m: (m.rectangle((.28 * k, 3.4 * k, 1.92 * k, 3.72 * k), fill=255), m.ellipse((.28 * k, 3.5 * k, 1.92 * k, 3.96 * k), fill=255), m.ellipse((.28 * k, 3.18 * k, 1.92 * k, 3.6 * k), fill=255)), .65, 1.15, 5)
    shade(im, (.44 * k, .8 * k, 1.76 * k, 3.6 * k), (198, 84, 82), lambda m: (m.rectangle((.5 * k, .9 * k, 1.7 * k, 3.4 * k), fill=255), m.ellipse((.5 * k, 3.24 * k, 1.7 * k, 3.54 * k), fill=255)), .5, 1.3, 5); q = ImageDraw.Draw(im)
    for y in (1.25, 2.75): q.rectangle((.5 * k, y * k, 1.7 * k, (y + .44) * k), fill=LAPIS, outline=INK, width=6); [star(q, k, 1.1 + x, y + .22, r, CREAM, 4) for x, r in ((-.42, .13), (0, .18), (.42, .13))]
    for i in range(3): q.line(_p(k, (.74 + i * .36, 1.75), (.74 + i * .36, 2.7)), fill=(232, 130, 110), width=12)
    for j, (y, w) in enumerate(((.78, 1.3), (.5, 1.64), (.22, 1.98))):
        n = 4 + j
        for i in range(n): x = 1.1 - w / 2 + (i + .5) * w / n; poly(im, k, (TURQ, (250, 226, 170), TURQ)[j], [(x - w / n / 2, y - .12), (x + w / n / 2, y - .12), (x + w / n / 2, y + .1), (x, y + .24), (x - w / n / 2, y + .1)], .75, 1.2, 4)


def _shards(im, k, pts, seed=5):
    r = np.random.default_rng(seed); q = ImageDraw.Draw(im)
    for x, y, z in pts:
        a = r.uniform(0, 6.28); p = [((x + math.cos(a + t) * z * r.uniform(.6, 1.1)) * k, (y + math.sin(a + t) * z * r.uniform(.5, 1)) * k) for t in (0, 1.7, 3.3, 4.7)]
        q.polygon(p, fill=((236, 250, 255), (178, 220, 238), (255, 226, 150), (250, 196, 170), (200, 214, 246))[r.integers(5)], outline=(96, 116, 150), width=3); q.line((p[0], p[1]), fill=(255, 255, 255), width=5)
@thing(4.4, 2.2)
def mirrorheap(im, d, k, _="1"):  # thousands of pieces of broken mirror, in a glittering heap
    d.ellipse((.2 * k, 1.5 * k, 4.2 * k, 2.16 * k), fill=(40, 40, 80, 80)); r = np.random.default_rng(4); pts = []
    for i in range(420): x = r.normal(2.2, .8); h = max(0, 1.5 * math.exp(-((x - 2.2) / .85) ** 2)); y = 1.94 - r.uniform(0, 1) * h; pts.append((min(4.1, max(.3, x)), y, r.uniform(.07, .17)))
    _shards(im, k, sorted(pts, key=lambda p: p[1])); _glow(im, k, 2.2, 1.2, .8, (255, 244, 200), 70)
@thing(4.8, 5.4)
def mirrorswirl(im, d, k, _="1"):  # the same pieces in the air, finding their places: a bird, nearly
    b = Image.open("public-godlee/battle/mm-simurgh.webp").convert("RGBA"); al = np.asarray(b)[..., 3]; r = np.random.default_rng(6); s = 4.2 / b.height; pts = []
    while len(pts) < 520:
        x, y = r.integers(b.width), r.integers(b.height)
        if al[y, x] > 128: f = r.normal(0, .10), r.normal(0, .10); pts.append((.65 + x * s + f[0], .9 + y * s + f[1], r.uniform(.05, .12)))
    for i in range(110): t = i / 110; a = t * 19; w = .5 + 1.5 * t; pts.append((2.4 + math.cos(a) * w, 5.1 - t * 4.6 + math.sin(a) * .28, r.uniform(.04, .1)))
    _glow(im, k, 2.4, 2.9, 1.7, (255, 232, 160), 120); _shards(im, k, [p for p in pts if .1 < p[0] < 4.7 and .1 < p[1] < 5.3])


@thing(1, 1)
def sandstep(im, d, k, way="h"):  # one tile of shallow sandstone steps, going down (h) or sideways (v)
    for i in range(3):
        a, b = i / 3 * k, (i + 1) / 3 * k
        for (p, q), c in (((a, b), (236, 200, 150)), ((b - .07 * k, b), (168, 122, 82)), ((a, a + .03 * k), (252, 226, 184))): d.rectangle((0, p, k, q) if way == "h" else (p, 0, q, k), fill=c)


@thing(1.1, 2.6)
def polishladder(im, d, k, _="1"):  # the ladder that somebody ought to have come and held
    q = ImageDraw.Draw(im); [q.line(_p(k, (x0, .1), (x1, 2.5)), fill=c, width=int(w * k)) for x0, x1 in ((.36, .16), (.74, .94)) for w, c in ((.13, INK), (.085, WOOD))]
    for i in range(6): y = .4 + i * .38; g = .19 + (y - .1) / 2.4 * .2; [q.line(_p(k, (.55 - g, y), (.55 + g, y)), fill=c, width=int(w * k)) for w, c in ((.11, INK), (.07, (190, 138, 84)))]


@thing(1.2, 1.2)
def sunplate(im, d, k, _="1"):  # a worn brass sun in the floor
    d.rounded_rectangle((.06 * k, .06 * k, 1.14 * k, 1.14 * k), 26, fill=(204, 176, 130), outline=(120, 86, 54), width=8); star(d, k, .6, .6, .46, (232, 186, 84), 6); star(d, k, .6, .6, .26, (252, 232, 160), 4)


@thing(1, 1.7)
def spade(im, d, k, _="1"):  # stuck in the sand, for now
    shade(im, (.4 * k, .1 * k, .62 * k, 1.3 * k), WOOD, lambda m: m.rectangle((.45 * k, .2 * k, .56 * k, 1.24 * k), fill=255), line=4); q = ImageDraw.Draw(im); q.rounded_rectangle((.3 * k, .08 * k, .7 * k, .22 * k), 20, fill=WOOD, outline=INK, width=6)
    poly(im, k, (170, 180, 192), [(.28, 1.02), (.73, 1.02), (.73, 1.5), (.28, 1.5)], .7, 1.25, 5); q = ImageDraw.Draw(im); q.polygon(_p(k, (.04, 1.68), (.2, 1.46), (.5, 1.36), (.8, 1.46), (.97, 1.68)), fill=(244, 214, 160))


@thing(2.4, 2)
def housesign(im, d, k, _="1"):  # a signpost like Sunmarch's own
    shade(im, (1.1 * k, .5 * k, 1.3 * k, 2 * k), WOOD, lambda m: m.rectangle((1.13 * k, .5 * k, 1.27 * k, 1.95 * k), fill=255), .7, 1.1); poly(im, k, (222, 180, 116), [(.06, .12), (2.02, .12), (2.36, .52), (2.02, .92), (.06, .92)], .85, 1.1, 5); q = ImageDraw.Draw(im);
    from PIL import ImageFont
    f = next((p for p in ("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", "/System/Library/Fonts/Supplemental/Arial Bold.ttf") if __import__("os").path.exists(p)), None); z = ImageFont.truetype(f, int(.33 * k)) if f else ImageFont.load_default(int(.33 * k))
    for i, w in enumerate(("HOUSE OF", "MORNINGS")): q.text((1.12 * k, (.35 + i * .35) * k), w, fill=(70, 40, 26), font=z, anchor="mm")


@thing(1.2, 2.3)
def gatepost(im, d, k, _="1"):  # one side of the garden's east gate, tiled like Sunmarch's arches, with a gold sun on top
    shade(im, (.1 * k, .5 * k, 1.1 * k, 2.28 * k), (240, 230, 208), lambda m: (m.rectangle((.2 * k, .7 * k, 1.0 * k, 2.24 * k), fill=255), m.rectangle((.12 * k, 2.02 * k, 1.08 * k, 2.26 * k), fill=255), m.rectangle((.12 * k, .56 * k, 1.08 * k, .78 * k), fill=255)), .7, 1.12, 5)
    q = ImageDraw.Draw(im); q.rectangle((.2 * k, .84 * k, 1.0 * k, 1.2 * k), fill=LAPIS, outline=INK, width=5); star(q, k, .6, 1.02, .16, CREAM, 3); star(q, k, .6, .34, .28, (250, 206, 96), 5)


@thing(2.6, 1.6)
def shaft(im, d, k, _="1"):  # the hole the water-lift goes down, with a stone rim
    d.rounded_rectangle((.04 * k, .04 * k, 2.56 * k, 1.56 * k), 24, fill=(206, 176, 132), outline=(120, 86, 54), width=8)
    for i in range(6): v = 62 - i * 9; d.rectangle(((.2 + i * .04) * k, (.18 + i * .11) * k, (2.4 - i * .04) * k, 1.42 * k), fill=(v + 12, v + 4, v))


@thing(1.3, 2)
def clothpost(im, d, k, _="1"):  # a post with a long strip of indigo cloth on it, and writing
    shade(im, (.2 * k, .1 * k, .42 * k, 1.96 * k), WOOD, lambda m: m.rectangle((.25 * k, .16 * k, .38 * k, 1.92 * k), fill=255), line=5); poly(im, k, (56, 66, 156), [(.3, .3), (1.16, .38), (1.1, .9), (1.2, 1.36), (.98, 1.28), (.78, 1.4), (.34, 1.3)], .7, 1.3, 5); q = ImageDraw.Draw(im)
    for i in range(4): q.line([((.46 + j * .06) * k, (.56 + i * .19 + .025 * math.sin(j * 2.3 + i)) * k) for j in range(9 - (i == 3) * 4)], fill=(250, 238, 210), width=9)


@thing(3, 3)
def glintcat(im, d, k, _="1"):
    _figure(im, k, "battle/sandcat.webp", .1, .1, 2.8, hue=8, sat=1.35, light=1.05); a = np.asarray(im).astype(np.float32).copy(); r = np.random.default_rng(8); q = ImageDraw.Draw(im)
    for _ in range(900):
        x, y = r.uniform(.4, 2.8), r.uniform(1.25, 2.7); i, j = int(y * k), int(x * k)
        if a[i, j, 3] > 200 and a[max(0, i - 30):i + 30, max(0, j - 30):j + 30, 3].min() > 200 and r.random() < .16: z = r.uniform(.03, .06); q.polygon(_p(k, (x, y - z), (x + z, y), (x, y + z), (x - z, y)), fill=[(206, 240, 250), (255, 246, 206), (150, 220, 226)][int(r.integers(3))], outline=(140, 110, 80), width=3)


@thing(3, 2.4)
def mirrorback(im, d, k, _="1"):
    _figure(im, k, "battle/gl-coal-beetle.webp", .1, .1, 2.8); a = np.asarray(im).astype(np.float32); lum = a[..., :3].mean(-1, keepdims=True); yy, xx = np.mgrid[0:im.height, 0:im.width] / k; back = np.clip(1.4 - np.hypot((xx - 1.85) / .95, (yy - .85) / .62), 0, 1) ** .4; m = _mosaic(a, 260, 9, [(150, 226, 230), (214, 240, 246), (110, 196, 214)])[..., :3]
    a2 = a.copy(); a2[..., :3] = np.clip(a[..., :3] * (1 - back[..., None]) + (m * .75 + lum * 1.1) * back[..., None], 0, 255); im.paste(Image.fromarray(a2.astype(np.uint8)))


def battle():
    """The creatures' pictures for a fight:  python3 -c "import sys; sys.path.insert(0, 'tools/godlee'); import advart_morning as a; a.battle()" """
    import json
    import cityart
    d = "public-godlee/battle/"; idx = json.load(open(d + "index.json"))
    for look, pic, h, px in (("mm-glintcat", "glintcat", 28, 420), ("mm-mirrorback", "mirrorback", 24, 420)):
        q = cityart.made(pic); q = q.crop(q.getbbox()); q.thumbnail((px, px)); q.save(d + look + ".webp", quality=88, method=4); idx[look] = {"file": look + ".webp", "rig": "beast", "h": h, "left": True}
    json.dump(idx, open(d + "index.json", "w"), indent=1)
