"""Pictures for the Muddlewood (adv_muddlewood.py), a forest in blazing autumn colours: trees, giant toadstools to bounce on,
signposts, tracks, treehouses, lanterns, leaf piles. Found by advart.py by its name."""
import math
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
import cityart
from cityart import INK, rgbof, shade, thing
from advart import BRASS, _figure, _glow, _p
from advart_humdrum import _box, _oval, _rect

LEAF = ("d8402c", "ee7a2a", "f2b632", "e85a7a", "c8344c", "f09a4a", "a8c04a", "a05ac0", "c86ad0", "7a58c8", "f8e07a", "f0a0b4", "8a2438", "e8b83a")


@thing(2.4, 3)
def mwtree(im, d, k, arg="0", bare=False):  # one tree. "0".."13": its colour; "4b": another shape
    n = int(arg.rstrip("b")); c = rgbof(LEAF[n]); r = np.random.default_rng(sum(map(ord, arg)) * 7)
    if not bare: _box(im, k, 1.02, 1.9, 1.38, 2.9, (124, 82, 56), .06, .55, 1.15, 4)
    blobs = ((.72, 1.5, .62), (1.7, 1.5, .62), (1.2, 1.75, .6), (.9, .95, .62), (1.55, .9, .6), (1.2, .6, .5), (1.2, 1.2, .72)) if not arg.endswith("b") else ((1.2, 1.85, .8), (1.2, 1.4, .72), (1.2, .95, .6), (1.2, .55, .42))
    for x, y, z in blobs: v = r.uniform(.92, 1.08); shade(im, _rect(k, x - z, y - z, x + z, y + z), tuple(min(255, a * v) for a in c), lambda m: m.ellipse(_rect(k, x - z, y - z * .84, x + z, y + z * .84), fill=255), .66, 1.2, 4)
    q = ImageDraw.Draw(im); hi = tuple(min(255, int(a * 1.18 + 26)) for a in c); lo = tuple(int(a * .78) for a in c)
    for i in range(150):
        x, y, z = r.uniform(.1, 2.3), r.uniform(.1, 2.4), r.uniform(.03, .07)
        if im.getpixel((int(x * k), int(y * k)))[3] > 200: q.ellipse(_rect(k, x - z, y - z * .7, x + z, y + z * .7), fill=hi if i % 3 else lo)


@thing(2.4, 2.6)
def mwcrown(im, d, k, arg="0"): mwtree(im, d, k, arg, bare=True)  # the top of a tree, seen from up among the branches


def decks(im, raw, A, PX):
    """The treetop walkways: a wooden edge you could fall off, a long drop under it, and a rope rail all round."""
    q = ImageDraw.Draw(im, "RGBA"); th, tw = len(raw), len(raw[0]); flat = lambda x, y: 0 <= x < tw and 0 <= y < th and raw[y][x] in ("plank", "exit", "door"); on = lambda x, y: flat(x, y) or (0 <= x < tw and 0 <= y < th and raw[y][x] in ("stall", "campfire") and flat(x - 1, y) + flat(x + 1, y) + flat(x, y - 1) + flat(x, y + 1) > 1); rope, post = (232, 206, 150, 255), (112, 74, 46, 255)
    # everywhere that isn't deck, the forest floor, far below: soft russet and gold, out of focus
    r = np.random.default_rng(7); far = Image.new("RGB", (im.width // 8, im.height // 8), (112, 62, 52)); f = ImageDraw.Draw(far)
    for _ in range(im.width * im.height // 9000): x, y, z = r.uniform(0, far.width), r.uniform(0, far.height), r.uniform(3, 11); f.ellipse((x - z, y - z * .7, x + z, y + z * .7), fill=[(146, 78, 50), (124, 58, 56), (168, 104, 54), (92, 54, 58), (134, 92, 52)][int(r.integers(5))])
    hole = Image.new("L", im.size, 255); h = ImageDraw.Draw(hole); [h.rectangle(((x + A if x else 0) * PX, (y + A) * PX, ((x + A + 1) if x < tw - 1 else tw + 2 * A) * PX - 1, (y + A + 1) * PX - 1), fill=0) for y in range(th) for x in range(tw) if on(x, y)]
    im.paste(far.filter(ImageFilter.GaussianBlur(3)).resize(im.size, Image.BICUBIC), (0, 0), hole)
    for y in range(th):
        for x in range(tw):
            if not on(x, y): continue
            X, Y, E = (x + A) * PX, (y + A) * PX, int(PX)
            if not on(x, y + 1):
                for i in range(E): q.line((X, Y + E + i, X + E, Y + E + i), fill=(38, 22, 30, int(170 * (1 - i / E) ** 1.4)))
                q.rectangle((X, Y + E, X + E, Y + E + PX * .30), fill=(150, 100, 60, 255)); q.rectangle((X, Y + E, X + E, Y + E + PX * .07), fill=(206, 152, 96, 255)); [q.ellipse((X + E * f - PX * .10, Y + E + PX * .08, X + E * f + PX * .10, Y + E + PX * .28), fill=(188, 134, 82, 255), outline=(92, 58, 38, 255), width=2) for f in (.2, .5, .8)]
    def rail(x0, y0, x1, y1):  # in pixels: posts at both ends, two sagging ropes
        for up, w in ((.40, 5), (.20, 4)):
            pts = [(x0 + (x1 - x0) * t, y0 + (y1 - y0) * t - PX * up + math.sin(t * math.pi) * PX * .07) for t in np.linspace(0, 1, 9)]; q.line(pts, fill=(84, 54, 40, 255), width=w + 4, joint="curve"); q.line(pts, fill=rope, width=w, joint="curve")
        for px, py in ((x0, y0), (x1, y1)): q.rounded_rectangle((px - PX * .055, py - PX * .5, px + PX * .055, py + PX * .04), 4, fill=post, outline=(66, 42, 30, 255), width=2)
    for y in range(th):
        for x in range(tw):
            if not on(x, y): continue
            X, Y, E = (x + A) * PX, (y + A) * PX, PX
            if not on(x, y - 1) and y: rail(X, Y + 4, X + E, Y + 4)
            if not on(x - 1, y) and x: rail(X + 3, Y, X + 3, Y + E)
            if not on(x + 1, y) and x < tw - 1: rail(X + E - 3, Y, X + E - 3, Y + E)
    for y in range(th):
        for x in range(tw):
            if on(x, y) and not on(x, y + 1): X, Y = (x + A) * PX, (y + A + 1) * PX; rail(X, Y, X + PX, Y)
    return im


@thing(2.5, 3.6)
def mwbridge(im, d, k, arg="v"):  # a rope bridge, hung between two decks
    q = ImageDraw.Draw(im)
    for i in range(9): y = .1 + i * .38; _box(im, k, .28, y, 2.22, y + .28, (196 - i % 3 * 12, 142 - i % 3 * 9, 86), .04, .8, 1.1, 3)
    q = ImageDraw.Draw(im)
    for x in (.24, 2.26):
        for dx, w in ((0, .06), (.1 if x > 1 else -.1, .045)): p = [((x + dx) * k + math.sin(t * 9) * .02 * k, t * 3.6 * k) for t in np.linspace(0, 1, 20)]; q.line(p, fill=INK, width=int((w + .04) * k)); q.line(p, fill=(232, 206, 150), width=int(w * k))
        for i in range(10): y = .08 + i * .38; q.line(_p(k, (x, y), (x + (.1 if x > 1 else -.1), y + .12)), fill=(232, 206, 150), width=int(.03 * k))


@thing(3.6, 2.5)
def mwbridgeh(im, d, k, _="1"): im.alpha_composite(cityart.made("mwbridge:v").rotate(90, expand=True).resize(im.size))


@thing(2.5, 1.6)
def mwbranch(im, d, k, _="1"):  # a springy branch: jump on the end of it
    q = ImageDraw.Draw(im); p = _p(k, (.05, 1.45), (.6, 1.2), (1.2, 1.08), (2.05, 1.12)); q.line(p, fill=INK, width=int(.3 * k), joint="curve"); q.line(p, fill=(150, 100, 62), width=int(.22 * k), joint="curve"); q.line([(x, y - .05 * k) for x, y in p], fill=(196, 146, 94), width=int(.05 * k), joint="curve")
    q.line(_p(k, (.95, 1.1), (1.1, .78)), fill=INK, width=int(.12 * k)); q.line(_p(k, (.95, 1.1), (1.1, .78)), fill=(150, 100, 62), width=int(.07 * k))
    for x, y, t, c in ((1.1, .8, -70, 2), (1.1, .85, -140, 1), (1.45, 1.0, -60, 13), (1.6, 1.05, -25, 0), (1.75, 1.02, -95, 2), (2.0, 1.08, -40, 1), (2.0, 1.12, 20, 2), (1.55, 1.15, 50, 1), (.55, 1.1, -110, 13)):  # pointed leaves, each on its own stalk
        a = math.radians(t); u, v = math.cos(a), math.sin(a); pt = lambda f, g: (x + u * f - v * g, y + v * f + u * g); q.polygon(_p(k, pt(.04, 0), pt(.16, .11), pt(.3, .09), pt(.46, 0), pt(.3, -.09), pt(.16, -.11)), fill=rgbof(LEAF[c]), outline=INK, width=4); q.line(_p(k, (x, y), pt(.36, 0)), fill=INK, width=3)
    for i in range(3): q = ImageDraw.Draw(im); q.arc(_rect(k, 1.2 - i * .12, .1 + i * .16, 1.9 + i * .12, .5 + i * .16), 200, 340, fill=(255, 255, 255, 200), width=int(.035 * k))


@thing(1.5, 2)
def mwstove(im, d, k, _="1"):  # a round iron stove, with a pan of chestnuts on it
    _glow(im, k, .75, 1.15, .6, (255, 170, 70), 120); _box(im, k, .95, .05, 1.13, .8, (84, 88, 98), .03); _box(im, k, .2, .72, 1.3, 1.72, (74, 78, 90), .28, .55, 1.35, 5); _box(im, k, .12, .66, 1.38, .82, (104, 110, 122), .06); _box(im, k, .48, .98, 1.02, 1.42, (255, 176, 70), .08, .9, 1.1); q = ImageDraw.Draw(im); [q.line(_p(k, (x, .98), (x, 1.42)), fill=(60, 62, 72), width=int(.05 * k)) for x in (.62, .75, .88)]
    for x in (.3, 1.2): _box(im, k, x - .06, 1.68, x + .06, 1.92, (60, 62, 72), .02)
    _oval(im, k, .28, .5, .86, .72, (60, 60, 68)); [_oval(im, k, x - .07, .5, x + .07, .62, (150, 84, 44), .7, 1.2, 2) for x in (.42, .57, .72)]


@thing(2.2, 1.5)
def mwbench(im, d, k, _="1"):  # with a little brass plaque
    for x in (.25, 1.95): _box(im, k, x - .08, .5, x + .08, 1.42, (112, 78, 52), .02)
    for y in (.28, .52, .88): _box(im, k, .06, y, 2.14, y + .18, (198, 142, 86), .04)
    _box(im, k, .9, .3, 1.3, .46, BRASS, .02)


@thing(1.5, 1.1)
def mwpan(im, d, k, _="1"):  # a forgotten camp: a frying pan and one sock
    _oval(im, k, .1, .35, .95, .9, (70, 72, 82)); _oval(im, k, .2, .42, .85, .8, (46, 48, 56), .9, 1.1, 2); q = ImageDraw.Draw(im); q.line(_p(k, (.9, .6), (1.42, .42)), fill=INK, width=int(.13 * k)); q.line(_p(k, (.9, .6), (1.42, .42)), fill=(90, 92, 104), width=int(.08 * k)); shade(im, _rect(k, .95, .6, 1.45, 1.08), (216, 72, 56), lambda m: m.polygon(_p(k, (1.0, .66), (1.18, .64), (1.2, .86), (1.42, .9), (1.4, 1.04), (1.02, 1.02)), fill=255), .8, 1.1, 3)


@thing(1.5, 1.6)
def mwhat(im, d, k, _="1"):  # a woolly acorn-cup hat, hung on a bush
    for x, y, z in ((.45, 1.15, .4), (1.05, 1.15, .4), (.75, .95, .45)): _oval(im, k, x - z, y - z * .8, x + z, y + z * .8, rgbof(LEAF[6]), .7, 1.15, 3)
    shade(im, _rect(k, .3, .1, 1.2, .85), (150, 98, 58), lambda m: (m.pieslice(_rect(k, .36, .22, 1.14, 1.3), 180, 360, fill=255), m.rectangle(_rect(k, .70, .08, .80, .3), fill=255)), .7, 1.2, 4); q = ImageDraw.Draw(im); [q.arc(_rect(k, .44 + i * .13, .3 + (i % 2) * .12, .62 + i * .13, .5 + (i % 2) * .12), 200, 340, fill=(206, 152, 98), width=5) for i in range(5)]


@thing(1, 1)
def mwslide(im, d, k, arg="v"):  # a stretch of polished wooden slide
    g = Image.new("RGBA", im.size, (0, 0, 0, 0)); q = ImageDraw.Draw(g); q.rectangle(_rect(k, .1, 0, .9, 1), fill=(222, 168, 104), outline=None); q.rectangle(_rect(k, .3, 0, .42, 1), fill=(246, 208, 150))
    for x in (.06, .84): q.rectangle(_rect(k, x, 0, x + .1, 1), fill=(150, 100, 62)); q.line(_p(k, (x, 0), (x, 1)), fill=INK, width=5); q.line(_p(k, (x + .1, 0), (x + .1, 1)), fill=INK, width=5)
    im.alpha_composite(g if arg == "v" else g.rotate(90))


@thing(1.1, 1.3)
def mwowl(im, d, k, _="1"):  # a tawny owl, asleep
    _oval(im, k, .15, .2, .95, 1.22, (156, 106, 66), .7, 1.2, 4); _oval(im, k, .32, .55, .78, 1.12, (226, 196, 150), .9, 1.05, 2)
    for x in (.36, .74): _oval(im, k, x - .17, .32, x + .17, .62, (232, 208, 168), .95, 1.05, 2); ImageDraw.Draw(im).arc(_rect(k, x - .1, .38, x + .1, .54), 10, 170, fill=(60, 38, 28), width=int(.035 * k))
    q = ImageDraw.Draw(im); q.polygon(_p(k, (.55, .5), (.48, .6), (.55, .7), (.62, .6)), fill=(236, 170, 60)); [q.arc(_rect(k, .4 + (i % 3) * .1, .72 + (i // 3) * .12, .52 + (i % 3) * .1, .82 + (i // 3) * .12), 0, 180, fill=(150, 100, 64), width=4) for i in range(9)]


@thing(2.4, 2.2)
def mwcap(im, d, k, col="e04634"):  # a giant toadstool, as springy as a mattress
    c = rgbof(col); shade(im, _rect(k, .75, 1.0, 1.65, 2.16), (250, 238, 214), lambda m: m.polygon(_p(k, (.95, 1.0), (1.45, 1.0), (1.6, 2.05), (1.4, 2.14), (1.0, 2.14), (.8, 2.05)), fill=255), .7, 1.08, 5); _oval(im, k, .5, 1.0, 1.9, 1.42, (240, 214, 180), .8, 1.05)
    shade(im, _rect(k, .04, .06, 2.36, 1.3), c, lambda m: (m.pieslice(_rect(k, .08, .1, 2.32, 2.2), 180, 360, fill=255), m.ellipse(_rect(k, .08, .95, 2.32, 1.32), fill=255)), .7, 1.3, 6)
    for x, y, z in ((.55, .72, .15), (1.15, .36, .19), (1.8, .66, .17), (1.2, .92, .13), (.3, 1.05, .09), (2.08, 1.06, .1), (.8, 1.1, .08), (1.6, 1.08, .09)): _oval(im, k, x - z, y - z * .72, x + z, y + z * .72, (255, 250, 238), .9, 1.03, 2)


@thing(2, 2.4)
def mwsign(im, d, k, arg="r"):  # one of Twig's signs. l r u: which way it says; the words are smudged
    _box(im, k, .88, .4, 1.12, 2.34, (136, 94, 58), .04); pts = {"r": [(.2, .5), (1.45, .5), (1.9, .82), (1.45, 1.14), (.2, 1.14)], "l": [(1.8, .5), (.55, .5), (.1, .82), (.55, 1.14), (1.8, 1.14)], "u": [(.45, 1.5), (.45, .72), (1.0, .1), (1.55, .72), (1.55, 1.5)]}[arg[0]]
    shade(im, _rect(k, .06, .06, 1.94, 1.54), (248, 226, 150), lambda m: m.polygon(_p(k, *pts), fill=255), .78, 1.12, 5); q = ImageDraw.Draw(im); y = .82 if arg[0] != "u" else 1.1
    q.line([((.55 + i * .1) * k, (y + .1 * math.sin(i * 1.9)) * k) for i in range(9)], fill=(178, 58, 44), width=int(.06 * k), joint="curve"); [q.ellipse(_rect(k, a - .05, b - .05, a + .05, b + .06), fill=(64, 130, 160)) for a, b in ((.6, y + .24), (1.2, y - .2), (1.42, y + .2))]


@thing(1, 1)
def mwprint(im, d, k, arg="w0"):  # tracks, two by two. w whisperling (four round toes and a leaf-shaped heel), b badger (five toes in a row), f fox (four toes), d deer (two halves). Then 0 up 1 right 2 down 3 left
    kind, turn = arg[0], int(arg[1]); g = Image.new("RGBA", im.size, (0, 0, 0, 0)); q = ImageDraw.Draw(g); c = (92, 52, 34, 220); e = lambda x, y, a, b: q.ellipse(_rect(k, x - a, y - b, x + a, y + b), fill=c)
    for x, y in ((.3, .68), (.68, .26)):
        if kind == "w": [e(x + math.cos(t) * .13, y - .06 - math.sin(t) * .12, .042, .05) for t in (.5, 1.2, 1.94, 2.64)]; q.polygon(_p(k, (x, y - .08), (x + .09, y + .03), (x, y + .18), (x - .09, y + .03)), fill=c)
        elif kind == "b": [e(x - .14 + i * .07, y - .12, .032, .05) for i in range(5)]; e(x, y + .04, .15, .09)
        elif kind == "f": [e(x + a, y + b, .042, .055) for a, b in ((-.1, -.04), (-.04, -.13), (.04, -.13), (.1, -.04))]; e(x, y + .07, .07, .06)
        else: [q.polygon(_p(k, (x + s * .02, y - .16), (x + s * .1, y + .02), (x + s * .08, y + .14), (x + s * .02, y + .12)), fill=c) for s in (-1, 1)]
    im.alpha_composite(g.rotate(-90 * turn))


@thing(2.6, 1.6)
def mwpile(im, d, k, arg="0"):  # a pile of leaves. "1": with two bright eyes in it
    r = np.random.default_rng(5); _oval(im, k, .1, .4, 2.5, 1.56, (196, 96, 44), .7, 1.1); q = ImageDraw.Draw(im)
    for i in range(170):
        a, f = r.uniform(0, 6.28), math.sqrt(r.uniform(0, 1)); x, y = 1.3 + math.cos(a) * f * 1.18, .96 + math.sin(a) * f * .56 - (1 - f) * .22; t = r.uniform(0, 3.14); z = r.uniform(.08, .15); cs, sn = math.cos(t) * z, math.sin(t) * z; q.polygon(_p(k, (x - cs, y - sn), (x + sn * .5, y - cs * .5), (x + cs, y + sn), (x - sn * .5, y + cs * .5)), fill=rgbof(LEAF[int(r.integers(7))]), outline=(120, 50, 26))
    if arg == "1": _oval(im, k, .95, .62, 1.65, 1.12, (60, 34, 26)); q = ImageDraw.Draw(im); [(q.ellipse(_rect(k, x - .1, .74, x + .1, .98), fill=(255, 244, 200)), q.ellipse(_rect(k, x - .05, .78, x + .05, .94), fill=(40, 26, 24))) for x in (1.14, 1.46)]


@thing(5, 6)
def mwhouse(im, d, k, _="1"):  # a house in a tree
    _box(im, k, 1.9, 2.6, 3.1, 5.9, (132, 90, 60), .1, .5, 1.15, 6)
    for x, y, z, c in ((.9, 1.5, .85, 1), (4.1, 1.5, .85, 2), (1.5, .8, .8, 0), (3.5, .8, .8, 1), (2.5, .6, .85, 2)): shade(im, _rect(k, x - z, y - z, x + z, y + z), rgbof(LEAF[c]), lambda m: m.ellipse(_rect(k, x - z, y - z * .85, x + z, y + z * .85), fill=255), .7, 1.18, 5)
    shade(im, _rect(k, .7, 1.1, 4.3, 2.3), (176, 74, 56), lambda m: m.polygon(_p(k, (2.5, 1.12), (4.2, 2.24), (.8, 2.24)), fill=255), .7, 1.2, 5); _box(im, k, 1.15, 2.1, 3.85, 3.7, (206, 152, 92), .05, .8, 1.12, 5); q = ImageDraw.Draw(im); [q.line(_p(k, (1.18, y), (3.82, y)), fill=(150, 102, 60), width=int(.03 * k)) for y in (2.45, 2.8, 3.15, 3.5)]
    _box(im, k, 2.2, 2.6, 2.85, 3.68, (112, 68, 44), .16); [(_oval(im, k, x - .26, 2.55, x + .26, 3.05, (255, 226, 130), .9, 1.05)) for x in (1.62, 3.4)]; _box(im, k, .6, 3.66, 4.4, 3.92, (156, 108, 66), .04)
    for x in (.7, 1.3, 3.7, 4.2): _box(im, k, x, 3.2, x + .1, 3.7, (156, 108, 66), .02)
    q = ImageDraw.Draw(im); [q.line(_p(k, (x, 3.9), (x, 5.8)), fill=(222, 192, 136), width=int(.05 * k)) for x in (3.3, 3.8)]; [q.line(_p(k, (3.3, y), (3.8, y)), fill=(176, 126, 78), width=int(.08 * k)) for y in np.arange(4.2, 5.8, .35)]


@thing(1.1, 2)
def mwlantern(im, d, k, arg="0"):  # a paper lantern on a stick
    n = arg[0]; c = rgbof({"0": "7a7280", "1": "ffc850", "2": "ff8a6a", "3": "8ae0c0"}[n]); _box(im, k, .5, .4, .6, 1.95, (126, 86, 54), .02)
    if n != "0": _glow(im, k, .55, .62, .5, c, 170)
    _oval(im, k, .18, .2, .92, 1.06, c, .82, 1.15); q = ImageDraw.Draw(im); [q.arc(_rect(k, .55 - w, .2, .55 + w, 1.06), 90, 270 if w > 0 else 90, fill=tuple(int(v * .75) for v in c), width=5) for w in (.2, .34)]; _box(im, k, .38, .14, .72, .24, (90, 60, 44), .02); _box(im, k, .38, 1.02, .72, 1.12, (90, 60, 44), .02)


@thing(2.4, 1.4)
def mwlog(im, d, k, _="1"):  # a hollow log. Knock on it and the whole wood hears
    _box(im, k, .3, .3, 2.3, 1.26, (146, 102, 68), .3, .55, 1.2, 5); _oval(im, k, .05, .28, .8, 1.28, (206, 164, 112), .85, 1.1); q = ImageDraw.Draw(im); q.ellipse(_rect(k, .17, .44, .68, 1.12), fill=(52, 34, 28)); [q.line(_p(k, (x, y), (x + .5, y + .02)), fill=(104, 70, 48), width=int(.03 * k)) for x, y in ((.95, .55), (1.5, .75), (1.1, 1.02))]; _oval(im, k, 1.5, .16, 1.9, .4, (112, 160, 72)); _oval(im, k, 1.8, .22, 2.2, .44, (132, 176, 80))


@thing(2, 2)
def mwroots(im, d, k, _="1"):  # a gate of living roots, knotted shut
    q = ImageDraw.Draw(im)
    for i, (a, b, s) in enumerate(((.15, .5, .25), (.6, .2, -.2), (1.0, 1.4, .3), (1.45, 1.1, -.3), (1.8, 1.6, .2), (.35, 1.2, .35))):
        pts = [((a + (b - a) * t + s * math.sin(t * 6)) * k, (.08 + 1.86 * t) * k) for t in np.linspace(0, 1, 22)]; q.line(pts, fill=INK, width=int(.25 * k), joint="curve"); q.line(pts, fill=(150 - i * 7, 106 - i * 5, 68), width=int(.18 * k), joint="curve"); q.line([(x - .03 * k, y) for x, y in pts], fill=(190, 144, 96), width=int(.04 * k), joint="curve")
    for x, y in ((.4, .5), (1.3, .9), (.8, 1.4), (1.6, 1.5)): _oval(im, k, x - .12, y - .07, x + .12, y + .07, (232, 120, 44), .8, 1.1, 2)


@thing(3.4, 2.4)
def mwbadger(im, d, k, arg="0"):  # Bramblebeard, the guardian: a badger as big as a cart, with moss on his back. "1": in his spectacles
    from scipy import ndimage as ndi
    _figure(im, k, "battle/ottercat.webp", .05, .02, 2.75, sat=.12, light=.95); a = np.asarray(im).astype(np.float32).copy(); rgb = a[..., :3]; lum = rgb.mean(-1); H, W = lum.shape; yy, xx = np.mgrid[0:H, 0:W].astype(np.float32); X, Y = (xx / k - .05) / 2.75, (yy / k - .02) / 2.75; body = a[..., 3] > 60
    # a badger's face: white, with a dark stripe from the nose through the eye to the ear
    soft = lambda m, s=.02: ndi.gaussian_filter(m.astype(np.float32), s * k)[..., None]; head = body & (((X - .13) / .19) ** 2 + ((Y - .13) / .13) ** 2 < 1); band = np.abs(Y - (.175 - X * .42)) < .030 + X * .03; w = soft(head & ~band, .035); b = soft(head & band & (X > .02), .02)
    a[..., :3] = rgb * (1 - w) + np.clip(lum[..., None] * .6 + 118, 0, 255) * w; a[..., :3] = a[..., :3] * (1 - b * .72)
    im.paste(Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))); r = np.random.default_rng(2); al = np.asarray(im)[..., 3]
    for i in range(90):
        x = r.uniform(.95, 2.45); col = np.nonzero(al[:, int(x * k)] > 200)[0]
        if not len(col): continue
        y = col[0] / k + abs(r.normal(0, .16)); z = r.uniform(.05, .12); _oval(im, k, x - z, y - z * .5, x + z, y + z * .6, (int(r.uniform(84, 130)), int(r.uniform(140, 180)), 66), .75, 1.15, 1)
    for x, c in ((1.3, "e04634"), (1.9, "f2b632")): col = np.nonzero(al[:, int(x * k)] > 200)[0]; y = col[0] / k; _box(im, k, x - .03, y - .16, x + .03, y + .04, (244, 232, 210), .01, .9, 1.1, 2); shade(im, _rect(k, x - .15, y - .32, x + .15, y - .02), rgbof(c), lambda m: m.pieslice(_rect(k, x - .13, y - .28, x + .13, y + .02), 180, 360, fill=255), .8, 1.15, 2)
    if arg == "1": q = cityart.made("mwspecs"); q = q.resize((int(.62 * k), int(.31 * k)), Image.LANCZOS).rotate(18, expand=True, resample=Image.BICUBIC); im.alpha_composite(q, (int(.12 * k), int(.14 * k)))


@thing(1.6, 1.7)
def mwbasket(im, d, k, _="1"):  # big enough for a boy and a dog
    q = ImageDraw.Draw(im); [q.line(_p(k, (.8, .04), (x, .85)), fill=(214, 184, 128), width=int(.06 * k)) for x in (.2, 1.4)]
    shade(im, _rect(k, .06, .7, 1.54, 1.66), (190, 136, 78), lambda m: m.polygon(_p(k, (.1, .8), (1.5, .8), (1.34, 1.62), (.26, 1.62)), fill=255), .65, 1.2, 5); q = ImageDraw.Draw(im); [q.line(_p(k, (.16 + i * .02, .95 + i * .15), (1.44 - i * .02, .95 + i * .15)), fill=(134, 88, 50), width=int(.03 * k)) for i in range(5)]; _oval(im, k, .06, .68, 1.54, .94, (212, 160, 98), .85, 1.1)


@thing(1.5, 1)
def mwleaves(im, d, k, arg="0"):  # a few fallen leaves
    r = np.random.default_rng(int(arg) + 20); q = ImageDraw.Draw(im)
    for i in range(7): x, y, t, z = r.uniform(.2, 1.3), r.uniform(.2, .8), r.uniform(0, 3.14), r.uniform(.07, .12); cs, sn = math.cos(t) * z, math.sin(t) * z; q.polygon(_p(k, (x - cs, y - sn), (x + sn * .5, y - cs * .5), (x + cs, y + sn), (x - sn * .5, y + cs * .5)), fill=rgbof(LEAF[int(r.integers(6))]), outline=(120, 50, 26))


@thing(2.5, 2.2)
def mwwhisper(im, d, k, _="1"):  # a whisperling: russet fur, a feathery tail and ears like leaves
    _figure(im, k, "battle/gl-treeloper.webp", .05, .1, 2.35, hue=-38, sat=1.15, light=1.15); q = ImageDraw.Draw(im)
    for x, y, t, z in ((.30, .20, -.5, .30), (.66, .16, .5, .30)): pts = [(x + math.sin(t) * z * u + math.cos(t) * w * z, y + .12 - math.cos(t) * z * u + math.sin(t) * w * z) for u, w in ((-.2, 0), (.3, .42), (.8, .3), (1.15, 0), (.8, -.3), (.3, -.42))]; shade(im, (0, 0, 1.2 * k, .7 * k), (240, 150, 50), lambda m: m.polygon(_p(k, *pts), fill=255), .8, 1.15, 3); q = ImageDraw.Draw(im); q.line(_p(k, pts[0], pts[3]), fill=(170, 80, 34), width=int(.02 * k))


@thing(1.6, .8)
def mwspecs(im, d, k, arg="1"):  # a pair of spectacles made of twigs
    q = ImageDraw.Draw(im)
    for w, c in ((.13, INK[:3]), (.08, (170, 116, 66))): [q.ellipse(_rect(k, x - .28, .14, x + .28, .7), outline=c, width=int(w * k)) for x in (.42, 1.18)]; q.arc(_rect(k, .62, .24, .98, .6), 200, 340, fill=c, width=int(w * k))
    [q.ellipse(_rect(k, x - .2, .22, x + .2, .62), fill=(200, 236, 250, 120) if arg != "dusty" else (150, 146, 142, 235)) for x in (.42, 1.18)]


@thing(2.4, 1.5)
def mwfrogs(im, d, k, arg="5"):  # frogs on a lily pad
    _oval(im, k, .06, .55, 2.34, 1.42, (92, 168, 84)); q = ImageDraw.Draw(im); q.polygon(_p(k, (1.2, 1.0), (1.75, 1.5), (2.15, 1.38)), fill=(0, 0, 0, 0))
    for i in range(int(arg)):
        x, y = (.45, .82, 1.2, 1.58, 1.95, 1.2)[i], (.86, .66, .92, .66, .84, 1.24)[i]
        _oval(im, k, x - .2, y - .16, x + .2, y + .14, (126, 206, 74), .75, 1.2, 3)
        for s in (-1, 1): _oval(im, k, x + s * .1 - .065, y - .26, x + s * .1 + .065, y - .12, (150, 222, 96), .9, 1.1, 2); q = ImageDraw.Draw(im); q.ellipse(_rect(k, x + s * .1 - .026, y - .22, x + s * .1 + .026, y - .16), fill=(30, 26, 40))
        q.arc(_rect(k, x - .1, y - .1, x + .1, y + .06), 20, 160, fill=(40, 60, 30), width=max(2, int(.02 * k)))


if __name__ == "__main__":  # python3 tools/godlee/advart_muddlewood.py battle: Bramblebeard's picture for the fight
    import json
    B = "public-godlee/battle/"; q = cityart.made("mwbadger"); q = q.crop(q.getbbox()); q.save(B + "mw-guardian.webp", quality=88, method=4); i = json.load(open(B + "index.json")); i["mw-guardian"] = {"file": "mw-guardian.webp", "rig": "beast", "h": 92, "left": True}; json.dump(i, open(B + "index.json", "w"), indent=1); print(q.size)
