"""Inside Sunmarch's houses: every room has its own back wall, floor, stocked shelves and furniture (Mathew: no two alike).
art(A) draws the pieces, called from city_sunmarch.art; dress(C) works out from each room's plan what stands where."""
import json, math, os

MAPS = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "data", "maps")
WOOD, DARK, PALE, GOLD = (150, 98, 56), (62, 38, 26), (246, 230, 194), (232, 184, 78)

# each room: wall colour, floor stone (colour, how strongly), what fills the shelves and sits on the tables, and what is on the back wall:
# (picture, how far along the wall 0..1). band: the strip along the foot of the wall
ROOM = {
    "carpets": dict(wall=(222, 184, 126), floor=(214, 176, 128), shelf="cloth", band="tile", deco=(("hang:1", .5),)),
    "spices": dict(wall=(226, 170, 96), floor=(206, 146, 96), shelf="jars", band="zig", deco=(("strings", .70),)),
    "teahouse": dict(wall=(120, 176, 172), floor=(226, 208, 176), shelf="tea", band="tile", deco=(("window", .22), ("window", .78))),
    "potter": dict(wall=(206, 150, 112), floor=(196, 136, 100), shelf="pots", band=None, deco=(("niche:jug", .37), ("niche:pot", .68))),
    "bread": dict(wall=(238, 220, 186), floor=(216, 180, 136), shelf="bread", table="bread", band="zig", deco=(("peel", .52),)),
    "scales": dict(wall=(150, 178, 140), floor=(224, 206, 170), shelf="weights", band="tile", deco=(("window", .68),)),
    "coppers": dict(wall=(190, 122, 88), floor=(186, 136, 100), shelf="copper", band="zig", deco=(("trays", .5),)),
    "cats": dict(wall=(232, 190, 176), floor=(228, 196, 156), shelf="baskets", table="milk", band=None, deco=(("catdoor", .24), ("window", .76))),
    "badgir": dict(wall=(236, 224, 196), floor=(206, 206, 190), shelf="books", band="lattice", deco=(("shaft", .5),)),
    "rose": dict(wall=(232, 176, 176), floor=(230, 206, 186), shelf="bottles", band="tile", deco=(("still", .36),)),
    "granny": dict(wall=(240, 206, 140), floor=(210, 168, 122), shelf="jars", band="zig", deco=(("strings", .5),)),
    "chess": dict(wall=(142, 158, 180), floor=(208, 192, 170), shelf="books", table="chess", band="checks", deco=(("niche:knight", .2), ("niche:rook", .8))),
    "poet": dict(wall=(226, 208, 226), floor=(222, 196, 158), shelf="books", table="ink", band="writing", deco=(("moon", .72),)),
    "bath": dict(wall=(110, 164, 176), floor=(196, 214, 206), shelf="towels", band="tile", deco=(("starholes", .5),)),
    "music": dict(wall=(206, 146, 120), floor=(216, 178, 134), shelf="lutes", table="lute", band="zig", deco=(("tar", .30), ("tar", .44))),
    "observatory": dict(wall=(46, 66, 112), floor=(204, 206, 210), shelf="scrolls", table="chart", band="tile", deco=(("stars", .5),)),
    "library": dict(wall=(208, 214, 200), floor=(212, 190, 156), shelf="books", table="book", band="tile", deco=(("window", .5),)),
    "school": dict(wall=(236, 224, 184), floor=(222, 192, 146), shelf="books", table="slate", band="numbers", deco=(("sums", .5),)),
    "paper": dict(wall=(232, 224, 204), floor=(202, 186, 162), shelf="paper", band=None, deco=(("window", .3), ("niche:jug", .78))),
    "lens": dict(wall=(128, 142, 152), floor=(206, 190, 166), shelf="glass", table="lens", band="lattice", deco=(("rainbow", .5),)),
    "inn": dict(wall=(222, 180, 130), floor=(214, 178, 132), shelf="cloth", table="feast", band="zig", deco=(("window", .28), ("hang:3", .5), ("window", .72))),
    "stables": dict(wall=(196, 150, 106), floor=(222, 192, 138), shelf="tack", band=None, deco=(("tack", .28), ("slits", .72))),
    "vet": dict(wall=(206, 226, 208), floor=(228, 214, 186), shelf="bottles", table="bottles", band="tile", deco=(("chartcamel", .82),)),
    "cistern": dict(wall=(150, 170, 174), floor=(176, 188, 184), shelf="jars", band="wet", deco=(("arches", .5),)),
    "letters": dict(wall=(196, 208, 226), floor=(220, 194, 154), shelf="scrolls", table="ink", band="writing", deco=(("pigeon", .68),)),
    # the houses round the old square, and the garden's
    "windtower": dict(wall=(232, 216, 182), floor=(214, 206, 184), shelf="books", table="feast", band="lattice", deco=(("shaft", .56),)),
    "bluedoor": dict(wall=(126, 160, 196), floor=(224, 200, 162), shelf="lutes", table="lute", band="tile", deco=(("window", .42), ("tar", .66))),
    "brass": dict(wall=(200, 146, 100), floor=(200, 156, 112), shelf="copper", band="zig", deco=(("trays", .5),)),
    "seedhouse": dict(wall=(206, 214, 170), floor=(216, 186, 144), shelf="jars", table="bottles", band="zig", deco=(("strings", .5),)),
}
def mapid(name): return next(m for m in (f"gl-in-sunmarch-{name}", f"gl-in-{name}") if os.path.exists(os.path.join(MAPS, m + ".json")))


def plate(im, x, y, w, h, text, col=(38, 74, 128), ink=(252, 240, 208)):
    """A painted name board, centred on x, y: letters big enough to read from the sofa."""
    from PIL import ImageDraw, ImageFont
    q = ImageDraw.Draw(im); q.rounded_rectangle((x - w / 2, y - h / 2, x + w / 2, y + h / 2), 18, fill=col, outline=DARK, width=7); q.rounded_rectangle((x - w / 2 + 12, y - h / 2 + 12, x + w / 2 - 12, y + h / 2 - 12), 10, outline=GOLD, width=5); z = h * .8
    while ImageFont.load_default(size=int(z)).getlength(text) > w - 60: z *= .95
    q.text((x, y), text, fill=ink, font=ImageFont.load_default(size=int(z)), anchor="mm", stroke_width=2, stroke_fill=ink)


def cracks(q, x0, y0, x1, y1, k):
    """Dried-up mud."""
    for i in range(7):
        x, y = x0 + (x1 - x0) * ((i * .37 + .1) % 1), y0 + (y1 - y0) * ((i * .61 + .2) % 1); p = [(x, y)]
        for j in range(3): x += k * .12 * math.cos(i * 2.1 + j); y += k * .06 * math.sin(i * 3.3 + j * 2); p.append((x, y))
        q.line(p, fill=(132, 100, 72), width=6)


def art(A, T, plaster, archpts, tiles, zig):
    import numpy as np
    from PIL import Image, ImageDraw, ImageFilter
    INK, shade, CLOTH = A.INK, A.shade, A.CLOTH; dark = lambda c, f: tuple(int(min(255, v * f)) for v in c[:3]); D = ImageDraw.Draw

    # ------------------------------------------------ small goods, standing on y (pixels), s pixels wide
    def pot(im, x, y, s, c, neck=.34, tall=1.0):
        h = s * tall; shade(im, (x - s * .5 - 4, y - h - 4, x + s * .5 + 4, y + 4), c, lambda m: (m.ellipse((x - s * .42, y - h * .72, x + s * .42, y), fill=255), m.rectangle((x - s * neck * .5, y - h * .95, x + s * neck * .5, y - h * .5), fill=255), m.rectangle((x - s * neck * .75, y - h, x + s * neck * .75, y - h * .9), fill=255)), .6, 1.25, 3)
    def book(im, x, y, w, h, c): shade(im, (x, y - h, x + w, y), c, lambda m: m.rectangle((x, y - h, x + w, y), fill=255), .7, 1.15, 3); q = D(im); [q.line((x + 2, y - h * f, x + w - 2, y - h * f), fill=GOLD, width=4) for f in (.2, .8)]
    def loaf(im, x, y, s): shade(im, (x - s * .55, y - s * .4, x + s * .55, y + 4), (216, 152, 78), lambda m: m.ellipse((x - s * .5, y - s * .36, x + s * .5, y), fill=255), .7, 1.25, 3); q = D(im); [q.ellipse((x + dx * s - 5, y - s * dy - 4, x + dx * s + 5, y - s * dy + 4), fill=(170, 106, 50)) for dx, dy in ((-.25, .2), (0, .27), (.22, .17), (-.05, .1))]
    def disc(im, x, y, s, c): shade(im, (x - s * .5, y - s, x + s * .5, y), c, lambda m: m.ellipse((x - s * .46, y - s * .94, x + s * .46, y), fill=255), .68, 1.35, 3); D(im).ellipse((x - s * .3, y - s * .78, x + s * .3, y - s * .17), outline=dark(c, .62), width=5)
    def scroll(im, x, y, s, c): shade(im, (x - s * .5, y - s * .34, x + s * .5, y), c, lambda m: m.rounded_rectangle((x - s * .46, y - s * .3, x + s * .46, y), 12, fill=255), .8, 1.1, 3); D(im).rectangle((x - s * .06, y - s * .3, x + s * .06, y), fill=(196, 62, 48))
    def lute(im, x, y, h, c=(176, 104, 54)): shade(im, (x - h * .3, y - h, x + h * .3, y + 3), c, lambda m: (m.ellipse((x - h * .2, y - h * .42, x + h * .2, y), fill=255), m.ellipse((x - h * .14, y - h * .58, x + h * .14, y - h * .28), fill=255), m.rectangle((x - h * .035, y - h, x + h * .035, y - h * .4), fill=255)), .65, 1.3, 3); q = D(im); q.ellipse((x - h * .11, y - h * .34, x + h * .11, y - h * .1), fill=(242, 222, 178), outline=INK, width=3); q.line((x, y - h * .95, x, y - h * .08), fill=PALE, width=3)
    def glass(im, x, y, s): q = D(im); q.ellipse((x - s * .42, y - s * .86, x + s * .42, y), fill=(188, 224, 232), outline=GOLD, width=9); q.ellipse((x - s * .48, y - s * .92, x + s * .48, y + s * .05), outline=INK, width=3); q.arc((x - s * .28, y - s * .7, x + s * .1, y - s * .3), 180, 280, fill=(255, 255, 255), width=8)
    def goods(im, kind, i, x, y, s, r):  # one place on a shelf
        clay = ((196, 124, 82), (178, 100, 62), (214, 158, 108))[i % 3]
        if kind == "cloth": [shade(im, (x - s * .46, y - s * .2 * (j + 1), x + s * .46, y - s * .2 * j), CLOTH[(i * 2 + j) % 7], lambda m: m.rounded_rectangle((x - s * .44, y - s * .2 * (j + 1) + 2, x + s * .44, y - s * .2 * j), 9, fill=255), .75, 1.12, 3) for j in range(4 - i % 2)]
        elif kind == "jars": pot(im, x, y, s * .72, ((214, 96, 44), (226, 178, 58), (150, 84, 48), (120, 146, 74), (54, 140, 150))[i % 5], .5, 1.05)
        elif kind == "tea": pot(im, x, y, s * .8, ((244, 238, 224), (52, 128, 150), (206, 90, 70))[i % 3], .3, .82); D(im).arc((x + s * .2, y - s * .5, x + s * .5, y - s * .16), 270, 90, fill=INK, width=8)
        elif kind == "pots": pot(im, x, y, s * (.68 + .16 * (i % 2)), clay if i % 4 else (56, 146, 156), .3 + .12 * (i % 3), .9 + .15 * (i % 2))
        elif kind == "bread": loaf(im, x, y, s * .9); loaf(im, x + s * .05, y - s * .24, s * .74)
        elif kind == "weights": h = (.8, .62, .46, .34)[i % 4] * s; shade(im, (x - h * .5, y - h - 2, x + h * .5, y), (214, 166, 74), lambda m: (m.polygon([(x - h * .32, y - h * .7), (x + h * .32, y - h * .7), (x + h * .44, y), (x - h * .44, y)], fill=255), m.ellipse((x - h * .16, y - h, x + h * .16, y - h * .66), fill=255)), .62, 1.3, 3)
        elif kind == "copper": (disc(im, x, y, s * .92, ((208, 116, 62), (230, 180, 80))[i % 4 // 2]) if i % 2 else pot(im, x, y, s * .78, (208, 116, 62), .26, 1.05))
        elif kind == "baskets":
            shade(im, (x - s * .46, y - s * .46, x + s * .46, y), (198, 150, 88), lambda m: m.polygon([(x - s * .44, y - s * .42), (x + s * .44, y - s * .42), (x + s * .34, y), (x - s * .34, y)], fill=255), .7, 1.2, 3); q = D(im); [q.line((x - s * .4, y - s * f, x + s * .4, y - s * f), fill=(140, 96, 50), width=4) for f in (.14, .28)]
            if i % 2 == 0: f = ((216, 160, 112), (106, 96, 88), (232, 220, 200))[i // 2 % 3]; shade(im, (x - s * .3, y - s * .84, x + s * .3, y - s * .38), f, lambda m: (m.ellipse((x - s * .24, y - s * .72, x + s * .24, y - s * .3), fill=255), m.polygon([(x - s * .22, y - s * .56), (x - s * .19, y - s * .84), (x - s * .04, y - s * .68)], fill=255), m.polygon([(x + s * .22, y - s * .56), (x + s * .19, y - s * .84), (x + s * .04, y - s * .68)], fill=255), m.rectangle((x - s * .5, y - s * .41, x + s * .5, y), fill=0)), .7, 1.2, 3); q = D(im); [q.ellipse((x + dx * s - 5, y - s * .58, x + dx * s + 5, y - s * .52), fill=INK) for dx in (-.1, .1)]
        elif kind == "books": w = s / 4.2; [book(im, x - s * .47 + j * w, y, w - 3, s * (.66 + .07 * ((i * 3 + j * 5) % 4)), ((150, 58, 44), (46, 92, 142), (70, 118, 80), (176, 124, 54), (112, 66, 110), (206, 186, 146))[(i * 3 + j * 2) % 6]) for j in range(4)]
        elif kind == "bottles": g = ((232, 142, 160), (120, 180, 150), (238, 196, 110), (150, 180, 214))[i % 4]; pot(im, x - s * .2, y, s * .46, g, .3, 1.75); pot(im, x + s * .24, y, s * .42, dark(g, .86), .34, 1.35)
        elif kind == "towels": scroll(im, x, y, s * .9, (240, 236, 224)); scroll(im, x, y - s * .28, s * .9, (90, 164, 176))
        elif kind == "lutes": lute(im, x, y, s * 1.02, ((176, 104, 54), (140, 74, 44), (206, 146, 78))[i % 3])
        elif kind == "scrolls": [scroll(im, x + (j == 2) * 0, y - s * .28 * j, s * .92, ((244, 228, 190), (232, 210, 166), (248, 240, 216))[(i + j) % 3]) for j in range(3 - i % 2)]
        elif kind == "paper": [D(im).rectangle((x - s * .44, y - s * .1 * (j + 1), x + s * .44, y - s * .1 * j), fill=((250, 244, 228), (240, 228, 200))[j % 2], outline=(150, 120, 84), width=3) for j in range(6 - i % 3)]
        elif kind == "glass": glass(im, x, y, s * (.92 - .2 * (i % 3)))
        else: pot(im, x, y, s * .7, clay)
    def shelf(n):
        def fn(im, d, k, kind="books"):  # an open cupboard, stocked
            r = np.random.default_rng(n * 7 + len(kind)); w = n * k; shade(im, (.03 * k, .06 * k, w - .03 * k, 1.95 * k), (128, 82, 46), lambda m: m.rectangle((.06 * k, .1 * k, w - .06 * k, 1.92 * k), fill=255), .75, 1.12)
            q = D(im); q.rectangle((.14 * k, .2 * k, w - .14 * k, 1.8 * k), fill=(72, 44, 30)); q.rectangle((.02 * k, .04 * k, w - .02 * k, .18 * k), fill=(170, 114, 66), outline=INK, width=4)
            for j, y in enumerate((.72, 1.25, 1.78)):
                m_ = max(2, round(n * 2.1)); s = (w - .28 * k) / m_
                for i in range(m_): goods(im, kind, i + j * (m_ + 1), .14 * k + (i + .5) * s, y * k, min(s * .92, .5 * k), r)
                D(im).rectangle((.1 * k, y * k, w - .1 * k, (y + .07) * k), fill=(166, 110, 64), outline=INK, width=3)
        return fn
    for n in range(1, 6): A.MADE[f"sm-shelf{n}"] = (n, 2.0, shelf(n))

    # ------------------------------------------------ low tables
    def table(n):
        def fn(im, d, k, kind="book"):
            w = n * k; T0, T1 = .52 * k, .98 * k; c = (164, 108, 62)
            for x in (.12, n - .26): shade(im, (x * k, T1, (x + .15) * k, 1.38 * k), dark(c, .8), lambda m: m.rectangle((x * k, T1, (x + .14) * k, 1.36 * k), fill=255), .7, 1.0)
            shade(im, (0, T0 - 4, w, T1 + .18 * k), c, lambda m: (m.polygon([(.12 * k, T0), (w - .12 * k, T0), (w - .03 * k, T1), (.03 * k, T1)], fill=255), m.rectangle((.03 * k, T1, w - .03 * k, T1 + .15 * k), fill=255)), .74, 1.16); q = D(im); q.line((.03 * k, T1, w - .03 * k, T1), fill=dark(c, .55), width=5)
            q.line([(.05 * k + i * .1 * k, T1 + (.05 + .05 * (i % 2)) * k) for i in range(int((n - .05) * 10))], fill=GOLD, width=5); y = .86 * k; cx = w / 2; S_ = .5 * k
            spots = [(i + .5) * k for i in range(n)]
            if kind == "chess":
                X0, X1, Y0, Y1 = cx - .4 * k, cx + .4 * k, .5 * k, .95 * k; q.rectangle((X0 - 10, Y0 - 8, X1 + 10, Y1 + 8), fill=(96, 58, 34), outline=INK, width=4)
                for i in range(8):
                    for j in range(8): q.rectangle((X0 + (X1 - X0) * i / 8, Y0 + (Y1 - Y0) * j / 8, X0 + (X1 - X0) * (i + 1) / 8, Y0 + (Y1 - Y0) * (j + 1) / 8), fill=((240, 220, 178), (126, 76, 46))[(i + j) % 2])
                for i, j, c2 in ((1, 1, 0), (3, 0, 0), (5, 1, 0), (6, 2, 0), (2, 6, 1), (4, 5, 1), (6, 7, 1), (0, 7, 1)): px, py = X0 + (X1 - X0) * (i + .5) / 8, Y0 + (Y1 - Y0) * (j + .8) / 8; shade(im, (px - 14, py - 44, px + 14, py + 3), ((60, 44, 40), (250, 240, 216))[c2], lambda m: (m.polygon([(px - 11, py), (px + 11, py), (px + 4, py - 26), (px - 4, py - 26)], fill=255), m.ellipse((px - 9, py - 42, px + 9, py - 22), fill=255)), .7, 1.2, 2)
            elif kind == "bread": [loaf(im, x + dx * k, y - dy * k, .5 * k) for x in spots for dx, dy in ((-.2, .1), (.22, .12), (0, 0))]
            elif kind == "milk": pot(im, cx - .2 * k, y, .4 * k, (244, 238, 226), .5, .9); q = D(im); q.ellipse((cx + .02 * k, .68 * k, cx + .4 * k, .88 * k), fill=(200, 126, 84), outline=INK, width=4); q.ellipse((cx + .07 * k, .7 * k, cx + .35 * k, .83 * k), fill=(252, 248, 238))
            elif kind == "ink":
                q.polygon([(cx - .36 * k, .58 * k), (cx + .2 * k, .56 * k), (cx + .24 * k, .9 * k), (cx - .4 * k, .92 * k)], fill=(250, 240, 212), outline=INK, width=4); [q.line([(cx - .3 * k + i * 9, (.64 + j * .07) * k + 6 * math.sin(i * 1.7 + j)) for i in range(14)], fill=(60, 60, 96), width=4) for j in range(4)]; pot(im, cx + .34 * k, .84 * k, .2 * k, (44, 70, 120), .5, .9); D(im).line((cx + .34 * k, .7 * k, cx + .46 * k, .36 * k), fill=(196, 160, 96), width=9)
            elif kind == "slate": q.rectangle((cx - .3 * k, .56 * k, cx + .3 * k, .9 * k), fill=(70, 78, 84), outline=(150, 100, 58), width=9); [q.line(p, fill=(240, 240, 232), width=5) for p in (((cx - .2 * k, .68 * k), (cx - .1 * k, .68 * k)), ((cx - .15 * k, .63 * k), (cx - .15 * k, .73 * k)), ((cx + .02 * k, .66 * k), (cx + .14 * k, .66 * k)), ((cx + .02 * k, .71 * k), (cx + .14 * k, .71 * k)), ((cx - .2 * k, .81 * k), (cx + .2 * k, .81 * k)))]
            elif kind in ("book", "chart"):
                for i, x in enumerate(spots):
                    p = [(x - .34 * k, .6 * k), (x, .66 * k), (x + .34 * k, .6 * k), (x + .36 * k, .88 * k), (x, .94 * k), (x - .36 * k, .88 * k)]; q.polygon(p, fill=(250, 240, 214) if kind == "book" else (52, 82, 140), outline=INK, width=4); q.line((x, .66 * k, x, .94 * k), fill=dark(WOOD, .7), width=5)
                    if kind == "book": [q.line((x + s * .06 * k, (.70 + j * .06) * k, x + s * .28 * k, (.66 + j * .06) * k), fill=(110, 90, 80), width=4) for s in (-1, 1) for j in range(4)]
                    else: [q.ellipse((x + a * k - 6, b * k - 6, x + a * k + 6, b * k + 6), fill=(255, 236, 160)) for a, b in ((-.24, .7), (-.12, .8), (.1, .74), (.24, .82), (.2, .68))]
            elif kind == "lens": [glass(im, x, .92 * k, .46 * k) for x in spots]
            elif kind == "lute": lute(im, cx, .94 * k, .86 * k)
            elif kind == "bottles": [goods(im, "bottles", i, (i * .5 + .3) * k, y, .36 * k, None) for i in range(max(1, n * 2 - 1))]
            elif kind == "feast":
                for i in range(n * 2): x = (i * .5 + .27) * k; (loaf(im, x, y, .4 * k) if i % 3 == 0 else (disc(im, x, y, .42 * k, (230, 180, 80)), [D(im).ellipse((x + a * k - 9, .72 * k - 9, x + a * k + 9, .72 * k + 9), fill=(196, 60, 60)) for a in (-.08, 0, .08)]) if i % 3 == 1 else pot(im, x, y, .36 * k, (84, 150, 160), .3, 1.1))
        return fn
    for n in range(1, 5): A.MADE[f"sm-table{n}"] = (n, 1.42, table(n))

    @T(3, 2.3)
    def sm_balance(im, d, k, _="1"):  # great brass scales on a counter
        sh = im.copy(); table(3)(im, d, k, "none"); q = D(im); br = (226, 176, 76); shade(im, (1.2 * k, .1 * k, 1.8 * k, 1.35 * k), br, lambda m: (m.rectangle((1.45 * k, .2 * k, 1.55 * k, .85 * k), fill=255), m.polygon([(1.2 * k, .9 * k), (1.8 * k, .9 * k), (1.6 * k, .78 * k), (1.4 * k, .78 * k)], fill=255), m.ellipse((1.42 * k, .08 * k, 1.58 * k, .24 * k), fill=255)), .65, 1.3)
        shade(im, (.4 * k, .18 * k, 2.6 * k, .32 * k), br, lambda m: m.rounded_rectangle((.45 * k, .22 * k, 2.55 * k, .29 * k), 9, fill=255), .7, 1.25); q = D(im)
        for x in (.62, 2.38): [q.line((x * k, .28 * k, (x + dx) * k, .66 * k), fill=INK, width=5) for dx in (-.3, .3)]; shade(im, ((x - .36) * k, .62 * k, (x + .36) * k, .84 * k), br, lambda m: m.pieslice(((x - .34) * k, .46 * k, (x + .34) * k, .82 * k), 0, 180, fill=255), .65, 1.3); q = D(im)
        [q.ellipse(((x - .06) * k, .54 * k, (x + .06) * k, .65 * k), fill=(176, 112, 60), outline=INK, width=3) for x in (.5, .62, .74)]; shade(im, (2.18 * k, .4 * k, 2.58 * k, .66 * k), (206, 178, 130), lambda m: (m.ellipse((2.2 * k, .42 * k, 2.56 * k, .66 * k), fill=255), m.rectangle((2.32 * k, .36 * k, 2.44 * k, .5 * k), fill=255)))

    # ------------------------------------------------ beds, ovens, hay, baskets, basins, fires, rocks
    @T(1, 1.7)
    def sm_bed(im, d, k, i="0"):  # a rope bed with a woven blanket
        c = CLOTH[int(i) % 7]; c2 = CLOTH[(int(i) + 2) % 7]; [d.rectangle((x * k, .3 * k, (x + .1) * k, 1.66 * k), fill=WOOD, outline=INK, width=4) for x in (.03, .87)]; shade(im, (.06 * k, .2 * k, .94 * k, 1.54 * k), (242, 232, 208), lambda m: m.rounded_rectangle((.09 * k, .24 * k, .91 * k, 1.5 * k), 22, fill=255), .8, 1.08)
        shade(im, (.16 * k, .24 * k, .84 * k, .62 * k), c2, lambda m: m.rounded_rectangle((.2 * k, .28 * k, .8 * k, .56 * k), 30, fill=255), .8, 1.15); shade(im, (.06 * k, .7 * k, .94 * k, 1.54 * k), c, lambda m: m.rounded_rectangle((.08 * k, .72 * k, .92 * k, 1.5 * k), 18, fill=255), .72, 1.12); q = D(im); [q.rectangle((.09 * k, y * k, .91 * k, (y + .06) * k), fill=cc) for y, cc in ((.8, PALE), (.94, c2), (1.2, PALE), (1.34, c2))]; q.line([(.1 * k + j * .1 * k, (1.08 + .05 * (j % 2)) * k) for j in range(9)], fill=GOLD, width=7)

    def oven(n):
        def fn(im, d, k, _="1"):  # a clay oven with its fire showing
            for i in range(n):
                X = i * k; c = (206, 142, 98); shade(im, (X + .02 * k, .2 * k, X + .98 * k, 1.75 * k), c, lambda m: (m.pieslice((X + .05 * k, .25 * k, X + .95 * k, 1.75 * k), 180, 360, fill=255), m.rectangle((X + .05 * k, .98 * k, X + .95 * k, 1.7 * k), fill=255)), .62, 1.2); q = D(im); q.polygon(archpts(X + .5 * k, 1.55 * k, .56 * k, .72 * k), fill=INK); q.polygon(archpts(X + .5 * k, 1.52 * k, .46 * k, .62 * k), fill=(96, 34, 20))
                for w, h, cc in ((.38, .46, (226, 92, 36)), (.26, .34, (250, 160, 50)), (.13, .2, (255, 232, 150))): q.polygon([(X + (.5 - w / 2) * k, 1.52 * k), (X + (.5 - w * .3) * k, (1.52 - h * .7) * k), (X + (.5 - w * .1) * k, (1.52 - h * .4) * k), (X + .52 * k, (1.52 - h) * k), (X + (.5 + w * .25) * k, (1.52 - h * .5) * k), (X + (.5 + w / 2) * k, 1.52 * k)], fill=cc)
                q.rectangle((X + .02 * k, 1.56 * k, X + .98 * k, 1.72 * k), fill=(176, 116, 78), outline=INK, width=4); [q.line((X + .08 * k, y * k, X + .92 * k, y * k), fill=dark(c, .7), width=4) for y in (.86,)]
        return fn
    for n in (1, 2): A.MADE[f"sm-oven{n}"] = (n, 1.78, oven(n))

    @T(1.25, 1.15)
    def sm_hay(im, d, k, _="1"):  # an armful of fodder, tied round the middle
        r = np.random.default_rng(int(_)); c = (224, 184, 92); shade(im, (.05 * k, .15 * k, 1.2 * k, 1.1 * k), dark(c, .9), lambda m: (m.ellipse((.1 * k, .3 * k, 1.15 * k, 1.08 * k), fill=255), m.ellipse((.3 * k, .16 * k, .95 * k, .8 * k), fill=255)), .62, 1.15)
        for i in range(150): a, q_ = r.uniform(0, 6.3), r.uniform(0, 1) ** .5; x, y = .625 + math.cos(a) * q_ * .48, .66 + math.sin(a) * q_ * .38; b = r.uniform(-.9, .9) + (x - .625) * 2; L = r.uniform(.1, .2); d2 = D(im); d2.line((x * k, y * k, (x + math.sin(b) * L) * k, (y - math.cos(b) * L) * k), fill=((250, 220, 130), (206, 160, 70), (236, 200, 104), (178, 132, 54))[i % 4], width=6)
        D(im).arc((.2 * k, .3 * k, 1.05 * k, .92 * k), 15, 165, fill=(140, 84, 44), width=13)

    @T(1, 1.15)
    def sm_basket(im, d, k, kind="fruit"):
        if kind == "fruit": [shade(im, ((x - .14) * k, (y - .14) * k, (x + .14) * k, (y + .14) * k), c, lambda m: m.ellipse(((x - .12) * k, (y - .12) * k, (x + .12) * k, (y + .12) * k), fill=255), .7, 1.25, 3) for x, y, c in ((.3, .38, (206, 62, 48)), (.52, .3, (232, 168, 54)), (.72, .38, (206, 62, 48)), (.42, .46, (232, 168, 54)), (.62, .47, (190, 52, 60)))]
        elif kind == "rags": [shade(im, ((x - .2) * k, .2 * k, (x + .2) * k, .62 * k), CLOTH[i], lambda m: m.ellipse(((x - .17) * k, .24 * k, (x + .17) * k, .62 * k), fill=255), .75, 1.15, 3) for i, x in enumerate((.28, .5, .72))]
        else: [shade(im, ((x - .1) * k, .1 * k, (x + .1) * k, .6 * k), (236, 214, 170), lambda m: m.rounded_rectangle(((x - .07) * k, .14 * k, (x + .07) * k, .6 * k), 12, fill=255), .75, 1.1, 3) for x in (.3, .48, .66)]
        c = (198, 146, 84); shade(im, (.05 * k, .45 * k, .95 * k, 1.12 * k), c, lambda m: m.polygon([(.08 * k, .5 * k), (.92 * k, .5 * k), (.8 * k, 1.08 * k), (.2 * k, 1.08 * k)], fill=255), .66, 1.2); q = D(im)
        for j in range(5): [q.line(((.14 + j * .02 + i * .13) * k, (.58 + j * .1) * k, (.22 + j * .02 + i * .13) * k, (.58 + j * .1) * k), fill=dark(c, .62), width=8) for i in range(6 - (j > 2))]
        q.rounded_rectangle((.05 * k, .46 * k, .95 * k, .56 * k), 12, fill=dark(c, 1.1), outline=INK, width=4)

    def basin(n):
        def fn(im, d, k, _="1"):  # a stone basin of water, edged in tiles
            w = n * k
            if n == 1:  # a round one
                shade(im, (0, .15 * k, k, 1.12 * k), (202, 190, 164), lambda m: (m.ellipse((.04 * k, .2 * k, .96 * k, .78 * k), fill=255), m.polygon([(.05 * k, .5 * k), (.95 * k, .5 * k), (.7 * k, 1.08 * k), (.3 * k, 1.08 * k)], fill=255)), .62, 1.15); shade(im, (.1 * k, .24 * k, .9 * k, .72 * k), (62, 156, 178), lambda m: m.ellipse((.14 * k, .28 * k, .86 * k, .68 * k), fill=255), .7, 1.3); q = D(im); q.arc((.3 * k, .38 * k, .62 * k, .52 * k), 190, 350, fill=(206, 238, 238), width=6); return
            shade(im, (.02 * k, .1 * k, w - .02 * k, 1.12 * k), (202, 190, 164), lambda m: m.rounded_rectangle((.05 * k, .14 * k, w - .05 * k, 1.08 * k), 26, fill=255), .7, 1.12); shade(im, (.12 * k, .2 * k, w - .12 * k, .68 * k), (62, 156, 178), lambda m: m.rounded_rectangle((.16 * k, .24 * k, w - .16 * k, .66 * k), 20, fill=255), .7, 1.3); q = D(im); [q.arc(((x + .2) * k, .34 * k, (x + .62) * k, .5 * k), 190, 350, fill=(206, 238, 238), width=6) for x in range(n)]; m_ = n * 5; [q.rectangle((.1 * k + i * (w - .2 * k) / m_, .8 * k, .1 * k + (i + .82) * (w - .2 * k) / m_, .94 * k), fill=((44, 98, 160), (236, 230, 212), (54, 164, 172))[i % 3]) for i in range(m_)]
        return fn
    for n in (1, 2, 3): A.MADE[f"sm-basin{n}"] = (n, 1.15, basin(n))

    @T(1.3, 1.5)
    def sm_fire(im, d, k, _="1"):  # a ring of stones, a fire, and somebody's kettle
        [shade(im, ((.65 + .5 * math.cos(a) - .15) * k, (1.12 + .26 * math.sin(a) - .13) * k, (.65 + .5 * math.cos(a) + .15) * k, (1.12 + .26 * math.sin(a) + .13) * k), (190, 156, 116), lambda m: m.ellipse(((.65 + .5 * math.cos(a) - .13) * k, (1.12 + .26 * math.sin(a) - .1) * k, (.65 + .5 * math.cos(a) + .13) * k, (1.12 + .26 * math.sin(a) + .11) * k), fill=255), .65, 1.15, 3) for a in (j * math.pi / 4.5 + 3.4 for j in range(9))]
        q = D(im); [q.line((x0 * k, y0 * k, x1 * k, y1 * k), fill=c, width=w) for w, c in ((34, INK), (24, (120, 74, 42))) for x0, y0, x1, y1 in ((.36, 1.2, .9, .98), (.4, .98, .94, 1.2))]
        for w, h, cc in ((.56, .84, (222, 84, 34)), (.4, .62, (248, 150, 44)), (.2, .36, (255, 230, 140))): q.polygon([((.65 + a * w) * k, (1.12 - b * h) * k) for a, b in ((-.5, 0), (-.46, .35), (-.26, .7), (-.2, .45), (.02, 1), (.16, .55), (.3, .78), (.5, .3), (.46, 0))], fill=cc)

    @T(1.5, 1.05)
    def sm_rocks(im, d, k, _="1"):  # wind-smoothed sandstone
        for x, y, w, h, c in ((.92, .62, .52, .52, (206, 150, 98)), (.5, .72, .46, .4, (222, 170, 116)), (1.2, .84, .26, .2, (214, 160, 106))):
            shade(im, ((x - w) * k, (y - h) * k, (x + w) * k, (y + h) * k), c, lambda m: m.polygon([((x + a * w) * k, (y + b * h) * k) for a, b in ((-.9, .55), (-.8, -.1), (-.45, -.7), (.05, -.95), (.55, -.65), (.85, -.05), (.92, .55), (.4, .7), (-.4, .7))], fill=255), .6, 1.22); q = D(im); [q.line([((x + a * w) * k, (y + b * h + .03 * math.sin(a * 5)) * k) for a in (-.7, -.3, .1, .5, .8)], fill=dark(c, .74), width=5) for b in (-.25, .1, .4)]

    @T(1.1, 1.75)
    def sm_rosepot(im, d, k, _="1"):
        r = np.random.default_rng(int(_)); [D(im).ellipse(((x - .14) * k, (y - .12) * k, (x + .14) * k, (y + .12) * k), fill=(56 + g, 116 + g, 62), outline=(34, 72, 40), width=2) for x, y, g in ((.55 + r.uniform(-.38, .38), .62 + r.uniform(-.42, .42), int(r.integers(40))) for _i in range(46))]
        for i in range(8): x, y = .55 + .34 * math.cos(i * 2.4) * (i + 2) ** .5 / 3, .6 + .34 * math.sin(i * 2.4) * (i + 2) ** .5 / 3; c = ((226, 92, 120), (244, 168, 182), (206, 60, 90))[i % 3]; shade(im, ((x - .12) * k, (y - .12) * k, (x + .12) * k, (y + .12) * k), c, lambda m: m.ellipse(((x - .1) * k, (y - .1) * k, (x + .1) * k, (y + .1) * k), fill=255), .75, 1.2, 3); q = D(im); q.arc(((x - .055) * k, (y - .055) * k, (x + .055) * k, (y + .055) * k), 30, 330, fill=dark(c, .62), width=6)
        shade(im, (.2 * k, 1.0 * k, .9 * k, 1.72 * k), (54, 140, 156), lambda m: (m.polygon([(.26 * k, 1.12 * k), (.84 * k, 1.12 * k), (.74 * k, 1.68 * k), (.36 * k, 1.68 * k)], fill=255), m.rectangle((.2 * k, 1.04 * k, .9 * k, 1.18 * k), fill=255)), .62, 1.25); q = D(im); q.line([((.28 + i * .068) * k, (1.36 + .07 * (i % 2)) * k) for i in range(9)], fill=PALE, width=8)

    @T(5, 1.0)
    def sm_pennants(im, d, k, seed="1"):  # little three-cornered flags of dyed cloth, for a feast day
        p = A.rope(d, k, 0, k * .08, 5 * k, k * .08, k * .34); cols = ((214, 86, 58), (240, 190, 74), (52, 152, 160), (244, 232, 204), (150, 74, 120))
        for i in range(1, 24): x, y = p[i]; c = cols[(i + int(seed)) % 5]; shade(im, (x - 28, y - 6, x + 30, y + k * .34), c, lambda m: m.polygon([(x - 24, y), (x + 24, y), (x, y + k * .3)], fill=255), .78, 1.12, 2)

    @T(5, 2.8)
    def sm_pennantpoles(im, d, k, seed="1"):  # the same, strung between two poles
        for x in (.08, 4.92): d.line((x * k, .04 * k, x * k, 2.76 * k), fill=INK, width=30); d.line((x * k, .04 * k, x * k, 2.75 * k), fill=(158, 106, 62), width=19); d.ellipse((x * k - 20, 0, x * k + 20, 38), fill=GOLD, outline=INK, width=4)
        im.alpha_composite(A.made("sm-pennants:" + seed).resize((int(4.84 * k), int(1.0 * k)), Image.LANCZOS), (int(.08 * k), int(.08 * k)))

    # ------------------------------------------------ rugs that aren't the star rug
    @T(4, 2.6)
    def sm_gardenrug(im, d, k, _="1"):  # a garden carpet: four beds, four streams, a pool in the middle, trees, and ducks (one upside down)
        [d.line((x0 * k, (.12 + f * .124) * k, x1 * k, (.12 + f * .124) * k), fill=PALE, width=7) for f in range(20) for x0, x1 in ((.01, .16), (3.84, 3.99))]; shade(im, (.1 * k, 0, 3.9 * k, 2.6 * k), (168, 52, 48), lambda m: m.rectangle((.14 * k, .05 * k, 3.86 * k, 2.55 * k), fill=255), .88, 1.06); q = D(im); q.rectangle((.24 * k, .15 * k, 3.76 * k, 2.45 * k), outline=GOLD, width=10); q.rectangle((.36 * k, .27 * k, 3.64 * k, 2.33 * k), fill=(60, 112, 86), outline=PALE, width=8)
        bl = (70, 152, 190); q.rectangle((1.86 * k, .3 * k, 2.14 * k, 2.3 * k), fill=bl); q.rectangle((.39 * k, 1.17 * k, 3.61 * k, 1.43 * k), fill=bl); q.polygon([(2 * k + math.cos(a * math.pi / 4) * .42 * k, 1.3 * k + math.sin(a * math.pi / 4) * .36 * k) for a in range(8)], fill=bl, outline=PALE, width=8)
        for j in range(7): [q.arc((x * k, y * k, (x + .16) * k, (y + .08) * k), 180, 360, fill=(206, 236, 240), width=5) for x, y in ((.5 + j * .44, 1.27), (1.92, .4 + j * .28))]
        for bx in (.72, 1.42, 2.58, 3.28):
            for by in (.62, .98, 1.72, 2.08): (q.polygon([(bx * k, (by - .16) * k), ((bx + .1) * k, (by + .1) * k), ((bx - .1) * k, (by + .1) * k)], fill=(132, 182, 98)) if (round(bx * 10) + round(by * 10)) % 2 else [q.ellipse(((bx + a) * k - 12, (by + b) * k - 12, (bx + a) * k + 12, (by + b) * k + 12), fill=c) for a, b, c in ((0, 0, GOLD), (-.07, 0, (232, 120, 130)), (.07, 0, (232, 120, 130)), (0, -.07, (232, 120, 130)), (0, .07, (232, 120, 130)))])
        for x, y, s in ((1.2, 1.3, 1), (2.9, 1.3, -1), (2.0, 1.95, 1)): q.ellipse(((x - .1) * k, (y - .05 * s - .05) * k, (x + .1) * k, (y - .05 * s + .07) * k), fill=(250, 244, 226)); q.ellipse(((x + .05) * k, (y - .12 * s - .045) * k, (x + .14) * k, (y - .12 * s + .045) * k), fill=(250, 244, 226)); q.polygon([((x + .13) * k, (y - .13 * s) * k), ((x + .2) * k, (y - .11 * s) * k), ((x + .13) * k, (y - .09 * s) * k)], fill=(236, 150, 50))

    @T(4, 2.6)
    def sm_kilim(im, d, k, seed="1"):  # a flat-woven rug in bands of diamonds
        s = int(seed); [d.line((x0 * k, (.12 + f * .124) * k, x1 * k, (.12 + f * .124) * k), fill=PALE, width=7) for f in range(20) for x0, x1 in ((.01, .16), (3.84, 3.99))]; shade(im, (.1 * k, 0, 3.9 * k, 2.6 * k), CLOTH[s % 7], lambda m: m.rectangle((.14 * k, .05 * k, 3.86 * k, 2.55 * k), fill=255), .88, 1.08); q = D(im)
        for i in range(7):
            x0 = .2 + i * .52; c, c2 = CLOTH[(s + i * 2 + 1) % 7], CLOTH[(s + i + 3) % 7]
            if i % 2 == 0: q.rectangle((x0 * k, .06 * k, (x0 + .44) * k, 2.54 * k), fill=dark(c, .95)); [q.polygon([((x0 + .22) * k, (y - .17) * k), ((x0 + .4) * k, y * k), ((x0 + .22) * k, (y + .17) * k), ((x0 + .04) * k, y * k)], fill=PALE) or q.polygon([((x0 + .22) * k, (y - .09) * k), ((x0 + .31) * k, y * k), ((x0 + .22) * k, (y + .09) * k), ((x0 + .13) * k, y * k)], fill=c2) for y in (.36, .83, 1.3, 1.77, 2.24)]
            else: [q.line([((x0 + dx + .06 * (j % 2)) * k, (.07 + j * .1235) * k) for j in range(21)], fill=PALE if n_ % 2 else c2, width=9) for n_, dx in enumerate((.08, .18, .28))]

    # ------------------------------------------------ the old square and the garden
    @T(2.4, 2.0)
    def sm_sign(im, d, k, text="THE LANES>"):  # a signpost; < or > says which way it points
        shade(im, (1.1 * k, .5 * k, 1.3 * k, 2 * k), WOOD, lambda m: m.rectangle((1.13 * k, .5 * k, 1.27 * k, 1.95 * k), fill=255), .7, 1.1); t = text.strip("<>"); L, Rr = text.startswith("<"), text.endswith(">"); p = [(.34 if L else .06, .12), (2.06 if Rr else 2.34, .12), *([(2.37, .52)] if Rr else []), (2.06 if Rr else 2.34, .92), (.34 if L else .06, .92), *([(.03, .52)] if L else [])]
        shade(im, (0, .05 * k, 2.4 * k, 1 * k), (222, 180, 116), lambda m: m.polygon([(x * k, y * k) for x, y in p], fill=255), .85, 1.1); q = D(im); words = t.split(" ") if len(t) > 9 else [t]; cx = (1.3 if L else 1.1 if Rr else 1.2) * k; z = (.36 if len(words) > 1 else .44) * k
        while max(font(z).getlength(w_) for w_ in words) > 1.72 * k: z *= .95
        for i, w_ in enumerate(words): q.text((cx, (.52 + (i - (len(words) - 1) / 2) * .36) * k), w_, fill=(70, 40, 26), font=font(z), anchor="mm", stroke_width=3, stroke_fill=(70, 40, 26))

    @T(1, 1.0)
    def sm_stone(im, d, k, lit=""):  # a shadow stone, with a little sun cut in it
        if lit: g = Image.new("RGBA", im.size, (255, 214, 110, 0)); D(g).ellipse((0, .05 * k, k, .98 * k), fill=(255, 214, 110, 150)); im.alpha_composite(g.filter(ImageFilter.GaussianBlur(k * .08)))
        c = (250, 206, 110) if lit else (176, 170, 164); shade(im, (.1 * k, .2 * k, .9 * k, .98 * k), c, lambda m: (m.ellipse((.14 * k, .26 * k, .86 * k, .76 * k), fill=255), m.rectangle((.14 * k, .5 * k, .86 * k, .74 * k), fill=255), m.ellipse((.14 * k, .5 * k, .86 * k, .96 * k), fill=255)), .62, 1.2); q = D(im); s_ = (255, 250, 214) if lit else (118, 110, 106); x, y = .5 * k, .5 * k; q.ellipse((x - .11 * k, y - .08 * k, x + .11 * k, y + .08 * k), fill=s_); [q.line((x + math.cos(a) * .15 * k, y + math.sin(a) * .11 * k, x + math.cos(a) * .25 * k, y + math.sin(a) * .18 * k), fill=s_, width=9) for a in (i * math.pi / 4 for i in range(8))]

    def rill(n, up):
        def fn(im, d, k, dry=""):  # a straight stone channel, running or dry
            w, h = (1.5 * k, n * k) if up else (n * k, 1.5 * k); st = (232, 212, 174); bed = (190, 158, 118) if dry else (58, 158, 186); shade(im, (0, 0, w, h), st, lambda m: m.rectangle((3, 3, w - 3, h - 3), fill=255), .88, 1.08, 2); q = D(im); a = .24 * k
            b = (a, 0, w - a, h) if up else (0, a, w, h - a); q.rectangle(b, fill=bed); lip = dark(bed, .62)
            if up: q.rectangle((a, 0, a + .1 * k, h), fill=lip); q.line((a, 0, a, h), fill=INK, width=5); q.line((w - a, 0, w - a, h), fill=INK, width=5)
            else: q.rectangle((0, a, w, a + .14 * k), fill=lip); q.line((0, a, w, a), fill=INK, width=5); q.line((0, h - a, w, h - a), fill=INK, width=5)
            for i in range(n * 2): z = i * .5 * k; [q.line((x, z, x + a, z) if up else (z, x, z, x + a), fill=dark(st, .72), width=4) for x in ((0, w - a) if up else (0, h - a))]
            for i in range(n):
                if dry: (cracks(q, .3 * k, (i + .1) * k, 1.1 * k, (i + .9) * k, k) if up else cracks(q, (i + .1) * k, .45 * k, (i + .8) * k, 1.1 * k, k)) if i % 2 == 0 else None
                else: [q.arc((x_, y_, x_ + .5 * k, y_ + .2 * k), 190, 350, fill=(206, 240, 244), width=6) for x_, y_ in (((.4 + .15 * (i % 2)) * k, (i + .3) * k), ((.55 - .1 * (i % 2)) * k, (i + .75) * k))] if up else [q.arc((x_, y_, x_ + .5 * k, y_ + .2 * k), 190, 350, fill=(206, 240, 244), width=6) for x_, y_ in (((i + .1) * k, .5 * k), ((i + .45) * k, .85 * k))]
        return fn
    for n in (4, 9, 11, 12): A.MADE[f"sm-rill{n}"] = (n, 1.5, rill(n, False))
    A.MADE["sm-rillv6"] = (1.5, 6, rill(6, True))
    @T(1.8, 2.4)
    def sm_well(im, d, k, _="1"):  # the town well: a tiled ring, a winch and a bucket; dry, or brimming
        wet = _ != "dry"
        st = (226, 206, 168); shade(im, (.05 * k, 1.2 * k, 1.75 * k, 2.38 * k), st, lambda m: (m.ellipse((.1 * k, 1.22 * k, 1.7 * k, 1.86 * k), fill=255), m.rectangle((.1 * k, 1.54 * k, 1.7 * k, 2.02 * k), fill=255), m.ellipse((.1 * k, 1.7 * k, 1.7 * k, 2.34 * k), fill=255)), .66, 1.12); q = D(im); q.ellipse((.28 * k, 1.31 * k, 1.52 * k, 1.78 * k), fill=(56, 156, 190) if wet else (40, 32, 34), outline=INK, width=5); [q.arc((x * k, y * k, (x + .5) * k, (y + .16) * k), 190, 350, fill=(214, 242, 246), width=7) for x, y in ((.45, 1.42), (.85, 1.55))] if wet else None
        [q.polygon([((.9 + .8 * math.sin(a)) * k, (1.72 + .3 * math.cos(a)) * k), ((.9 + .8 * math.sin(a + .22)) * k, (1.72 + .3 * math.cos(a + .22)) * k), ((.9 + .8 * math.sin(a + .22)) * k, (1.92 + .3 * math.cos(a + .22)) * k), ((.9 + .8 * math.sin(a)) * k, (1.92 + .3 * math.cos(a)) * k)], fill=((44, 98, 160), (238, 230, 208), (54, 164, 172))[i % 3]) for i, a in enumerate(j * .25 - 1.2 for j in range(10))]
        for x in (.2, 1.6): shade(im, ((x - .1) * k, .2 * k, (x + .1) * k, 1.6 * k), WOOD, lambda m: m.rectangle(((x - .07) * k, .25 * k, (x + .07) * k, 1.58 * k), fill=255), .7, 1.15)
        shade(im, (.02 * k, .32 * k, 1.78 * k, .6 * k), (166, 112, 64), lambda m: m.rounded_rectangle((.06 * k, .36 * k, 1.74 * k, .56 * k), 20, fill=255), .7, 1.2); q = D(im); [q.line((x * k, .36 * k, (x + .05) * k, .56 * k), fill=(226, 196, 140), width=9) for x in (.72, .8, .88, .96)]; q.line((.9 * k, .5 * k, .9 * k, 1.06 * k), fill=(206, 172, 116), width=9)
        shade(im, (.7 * k, 1.0 * k, 1.1 * k, 1.42 * k), (150, 92, 50), lambda m: m.polygon([(.72 * k, 1.04 * k), (1.08 * k, 1.04 * k), (1.02 * k, 1.38 * k), (.78 * k, 1.38 * k)], fill=255), .7, 1.2); D(im).line((.73 * k, 1.16 * k, 1.07 * k, 1.16 * k), fill=GOLD, width=9)

    @T(20, 4)
    def sm_sky(im, d, k, what="night"):  # the desert's horizon: stars turning round the one that stays still; or a hot blue morning, with a lake that isn't there
        W, H = im.size; night = what == "night"; y = np.linspace(0, 1, H)[:, None, None]; a, b = ((10, 14, 48), (58, 48, 104)) if night else ((120, 184, 222), (244, 226, 180)); im.paste(Image.fromarray(np.clip(np.array(a) * (1 - y) + np.array(b) * y + np.zeros((H, W, 3)), 0, 255).astype(np.uint8)), (0, 0)); q = D(im); r = np.random.default_rng(6)
        if night:
            px, py = 11.6 * k, 2.35 * k
            for R in np.arange(.5, 9, .55): q.arc((px - R * k, py - R * k, px + R * k, py + R * k), 0, 360, fill=(70, 78, 140), width=3)
            for _i in range(620): x, z, s_ = r.uniform(0, W), H * r.uniform(0, 1) ** 1.1, r.uniform(3, 9) * (2 if r.uniform() < .06 else 1); q.ellipse((x - s_, z - s_, x + s_, z + s_), fill=((255, 250, 226), (206, 222, 255), (255, 226, 190))[_i % 3])
            pl = [(0, -3), (-.65, -2), (-.6, -1.4), (-.5, -.55), (.15, -.35), (.15, .75), (-.55, .8)]; P = [(px + (4.05 + a_) * .62 * k, py + (1.05 - b_) * .3 * k) for a_, b_ in pl]; q.line(P + [P[3]], fill=(120, 140, 200), width=5)  # the Plough, its last two stars in line with the still one
            for (X, Y), s_ in [(p_, 24) for p_ in P] + [((px, py), 28), ((7.2 * k, 2.95 * k), 66)]:  # the still one is no brighter than the Plough; the brightest is somewhere else, low over the dunes
                q.polygon([(X + math.cos(t * math.pi / 4) * (s_ if t % 2 == 0 else s_ * .34), Y + math.sin(t * math.pi / 4) * (s_ if t % 2 == 0 else s_ * .34)) for t in range(8)], fill=(255, 252, 226))
        dune = [(0, H)] + [(x, H - (.34 + .16 * math.sin(x / k * .9) + .1 * math.sin(x / k * 2.3 + 1)) * k) for x in range(0, W + 1, 24)] + [(W, H)]
        if what == "lake": q.ellipse((6.4 * k, H - .95 * k, 14.4 * k, H - .3 * k), fill=(150, 210, 232)); [q.line((x * k, H - z * k, (x + 1.1) * k, H - z * k), fill=(236, 250, 252), width=9) for x, z in ((7.6, .72), (9.4, .56), (11.2, .78), (12.4, .6), (8.6, .46))]; dune = [(x, max(z, H - .42 * k) if 0 < x < W else z) for x, z in dune]
        q.polygon(dune, fill=(54, 42, 74) if night else (232, 184, 112)); q.line(dune[1:-1], fill=(96, 78, 116) if night else (252, 218, 150), width=9)

    @T(1.05, 1.25)
    def sm_shopsign(im, d, k, what="bread"):  # a picture sign on an iron arm
        d.line((0, .1 * k, .95 * k, .1 * k), fill=INK, width=22); d.line((0, .1 * k, .95 * k, .1 * k), fill=(96, 84, 78), width=11); [d.line((x * k, .1 * k, x * k, .28 * k), fill=INK, width=9) for x in (.25, .8)]
        shade(im, (.05 * k, .22 * k, 1.03 * k, 1.23 * k), (250, 236, 202), lambda m: m.rounded_rectangle((.09 * k, .26 * k, .99 * k, 1.19 * k), 34, fill=255), .9, 1.05); q = D(im); q.rounded_rectangle((.14 * k, .31 * k, .94 * k, 1.14 * k), 24, outline=(44, 98, 160), width=9); X, Y, S = .54 * k, 1.05 * k, .62 * k; r = np.random.default_rng(3)
        if what in ("cloth", "jars", "tea", "pots", "bread", "weights", "copper", "lutes", "books", "paper", "glass", "bottles"): goods(im, what, 0 if what != "copper" else 1, X, Y, S, r)
        elif what in ("cat", "camel"): t = A.made("sm-cat:d8a070" if what == "cat" else "sm-camel"); w_ = int(.7 * k); t = t.resize((w_, int(t.height * w_ / t.width)), Image.LANCZOS); im.alpha_composite(t, (int(X - w_ / 2), int(.73 * k - t.height / 2)))
        elif what == "wind": [q.line([((.26 + i * .06) * k, (.52 + j * .17 + .05 * math.sin(i * 1.1 + j)) * k) for i in range(10)], fill=(56, 140, 176), width=17) for j in range(3)]
        elif what == "rose": q.line((X, .7 * k, X, Y), fill=(62, 124, 62), width=16); q.ellipse((X - .22 * k, .4 * k, X + .22 * k, .84 * k), fill=(222, 82, 112), outline=INK, width=5); [q.arc((X - z * k, (.62 - z) * k, X + z * k, (.62 + z) * k), 30, 320, fill=(150, 40, 70), width=8) for z in (.14, .07)]; q.ellipse((X, .84 * k, X + .2 * k, .96 * k), fill=(84, 150, 74), outline=INK, width=3)
        elif what == "soup": pot(im, X, Y, .6 * k, (208, 116, 62), .6, .75); q = D(im); [q.arc((X + z * k, .38 * k, X + (z + .1) * k, .56 * k), 90, 270, fill=(130, 120, 120), width=8) for z in (-.16, 0, .14)]
        elif what == "knight": q.polygon([(X - .2 * k, Y), (X + .22 * k, Y), (X + .18 * k, .66 * k), (X + .04 * k, .42 * k), (X - .02 * k, .5 * k), (X - .26 * k, .68 * k), (X - .2 * k, .78 * k), (X - .04 * k, .74 * k)], fill=(74, 52, 44), outline=INK, width=4)
        elif what == "quill": q.polygon([(X - .22 * k, Y), (X + .1 * k, .4 * k), (X + .26 * k, .42 * k), (X + .12 * k, .72 * k)], fill=(120, 90, 160), outline=INK, width=5); q.line((X - .24 * k, 1.07 * k, X + .2 * k, .46 * k), fill=INK, width=7)
        elif what == "drop": q.polygon([(X, .38 * k), (X + .22 * k, .8 * k), (X - .22 * k, .8 * k)], fill=(62, 156, 190)); q.ellipse((X - .235 * k, .6 * k, X + .235 * k, 1.06 * k), fill=(62, 156, 190)); q.arc((X - .13 * k, .7 * k, X + .13 * k, .96 * k), 100, 180, fill=(236, 250, 252), width=11)
        elif what == "star": q.polygon([(X + math.cos(t * math.pi / 5 - math.pi / 2) * (.32 if t % 2 == 0 else .13) * k, .74 * k + math.sin(t * math.pi / 5 - math.pi / 2) * (.32 if t % 2 == 0 else .13) * k) for t in range(10)], fill=(240, 184, 60), outline=INK, width=5)
        elif what == "sum": q.text((X, .73 * k), "1+2", fill=(40, 74, 128), font=font(.38 * k), anchor="mm", stroke_width=4, stroke_fill=(40, 74, 128))
        elif what == "bed": q.rectangle((.24 * k, .72 * k, .86 * k, .9 * k), fill=(196, 62, 48), outline=INK, width=5); q.rectangle((.24 * k, .6 * k, .42 * k, .76 * k), fill=(250, 246, 236), outline=INK, width=5); [q.line((x * k, .56 * k, x * k, 1.02 * k), fill=INK, width=13) for x in (.23, .87)]; q.text((.68 * k, .54 * k), "z z", fill=(60, 90, 150), font=font(.2 * k), anchor="mm")
        elif what == "letter": q.rectangle((.24 * k, .52 * k, .84 * k, .96 * k), fill=(255, 252, 240), outline=INK, width=6); q.line((.24 * k, .52 * k, X, .78 * k, .84 * k, .52 * k), fill=INK, width=6); q.ellipse((X - .06 * k, .72 * k, X + .06 * k, .84 * k), fill=(196, 50, 48))

    @T(.7, .5)
    def sm_bowl(im, d, k, _="1"): shade(im, (.03 * k, .1 * k, .67 * k, .46 * k), (214, 122, 66), lambda m: m.pieslice((.06 * k, -.12 * k, .64 * k, .44 * k), 0, 180, fill=255), .7, 1.3); q = D(im); q.ellipse((.06 * k, .08 * k, .64 * k, .24 * k), fill=(120, 60, 36), outline=INK, width=4); q.ellipse((.16 * k, .13 * k, .54 * k, .23 * k), fill=(110, 200, 222))

    @T(1.7, 1.35)
    def sm_carpetwalk(im, d, k, _="1"):  # a carpet, going for a walk on somebody's feet
        for x in (.62, 1.0): d.line((x * k, 1.0 * k, x * k, 1.24 * k), fill=INK, width=34); d.line((x * k, 1.0 * k, x * k, 1.24 * k), fill=(214, 164, 124), width=22); d.ellipse(((x - .16) * k, 1.18 * k, (x + .1) * k, 1.33 * k), fill=(150, 62, 46), outline=INK, width=4)
        t = A.made("sm-rug:1").resize((int(1.6 * k), int(1.0 * k)), Image.LANCZOS); w_, h_ = t.size; a_ = np.array(t); out = Image.new("RGBA", (w_, h_ + int(.2 * k))); 
        for x in range(0, w_, 4): z = int((.16 * abs(x / w_ - .5) ** 1.3 * 2.4) * k); out.alpha_composite(t.crop((x, 0, min(w_, x + 4), h_)), (x, min(z, int(.2 * k))))
        im.alpha_composite(out, (int(.05 * k), int(.05 * k)))

    @T(1.6, .8)
    def sm_puddle(im, d, k, _="1"): d.ellipse((.1 * k, .15 * k, 1.1 * k, .7 * k), fill=(84, 160, 184, 150)); d.ellipse((.7 * k, .08 * k, 1.5 * k, .5 * k), fill=(84, 160, 184, 150)); d.arc((.3 * k, .25 * k, .8 * k, .45 * k), 190, 340, fill=(230, 246, 248, 220), width=6)

    @T(2, 2.8)
    def sm_needle(im, d, k, _="1"):  # the Armada's grey needle, driven into the rock
        g = Image.new("RGBA", im.size, (130, 140, 150, 0)); D(g).ellipse((.1 * k, .3 * k, 1.9 * k, 2.7 * k), fill=(130, 140, 150, 90)); im.alpha_composite(g.filter(ImageFilter.GaussianBlur(k * .15))); shade(im, (.7 * k, .05 * k, 1.3 * k, 2.6 * k), (150, 156, 164), lambda m: m.polygon([(1.0 * k, 2.55 * k), (.76 * k, .5 * k), (.86 * k, .1 * k), (1.14 * k, .1 * k), (1.24 * k, .5 * k)], fill=255), .5, 1.35); q = D(im)
        for y in (.5, .9, 1.3): q.line((.8 * k + (y - .5) * .1 * k, y * k, 1.2 * k - (y - .5) * .1 * k, y * k), fill=(84, 90, 100), width=12)
        q.ellipse((.9 * k, .22 * k, 1.1 * k, .4 * k), fill=(214, 226, 236), outline=INK, width=4); [q.line((1.0 * k, 2.45 * k, (1.0 + dx) * k, 2.72 * k), fill=(80, 60, 48), width=8) for dx in (-.5, -.25, .28, .55)]

    @T(2.6, 5.4)
    def sm_shaftlight(im, d, k, _="1"):  # daylight, falling down a shaft
        g = Image.new("RGBA", im.size, (255, 240, 190, 0)); D(g).polygon([(.95 * k, 0), (1.65 * k, 0), (2.45 * k, 5.0 * k), (.15 * k, 5.0 * k)], fill=(255, 240, 190, 84)); D(g).ellipse((.15 * k, 4.6 * k, 2.45 * k, 5.35 * k), fill=(255, 244, 204, 120)); im.alpha_composite(g.filter(ImageFilter.GaussianBlur(k * .1)))

    @T(1, 1.1)
    def sm_tunnellamp(im, d, k, _="1"):  # an oil lamp in a niche
        g = Image.new("RGBA", im.size, (255, 206, 104, 0)); D(g).ellipse((0, 0, k, k), fill=(255, 206, 104, 130)); im.alpha_composite(g.filter(ImageFilter.GaussianBlur(k * .1))); d2 = D(im); d2.polygon(archpts(.5 * k, .95 * k, .5 * k, .7 * k), fill=(120, 78, 48), outline=INK, width=5); d2.ellipse((.34 * k, .74 * k, .66 * k, .92 * k), fill=(200, 126, 84), outline=INK, width=4); d2.polygon([(.44 * k, .76 * k), (.5 * k, .45 * k), (.56 * k, .76 * k)], fill=(255, 220, 130))

    @T(2.4, 2.1)
    def sm_qanat(im, d, k, _="1"):  # the way down to the water tunnel: brick sides, and steps going down into the dark
        st = (214, 168, 112); shade(im, (.02 * k, .05 * k, 2.38 * k, 2.08 * k), st, lambda m: m.rounded_rectangle((.06 * k, .1 * k, 2.34 * k, 2.04 * k), 30, fill=255), .72, 1.12); q = D(im); [q.rectangle((x * k, y * k, (x + .28) * k, (y + .13) * k), outline=dark(st, .64), width=4) for y in (.14, .28, 1.9) for x in (.1 + i * .3 for i in range(7))]; [q.rectangle((x * k, y * k, (x + .24) * k, (y + .13) * k), outline=dark(st, .64), width=4) for x in (.1, 2.05) for y in (.44 + i * .145 for i in range(10))]
        q.rectangle((.4 * k, .44 * k, 2.0 * k, 2.04 * k), fill=(34, 26, 26), outline=INK, width=6)
        for i in range(6): y = 2.02 - i * .26; f = 1 - i * .15; q.polygon([((.42 + i * .045) * k, y * k), ((1.98 - i * .045) * k, y * k), ((1.94 - i * .045) * k, (y - .16) * k), ((.46 + i * .045) * k, (y - .16) * k)], fill=dark((234, 196, 142), f)); q.polygon([((.46 + i * .045) * k, (y - .16) * k), ((1.94 - i * .045) * k, (y - .16) * k), ((1.93 - i * .045) * k, (y - .26) * k), ((.47 + i * .045) * k, (y - .26) * k)], fill=dark((150, 104, 66), f))

    @T(3.5, 5.0)
    def sm_yakhchal(im, d, k, _="1"):  # an ice house: a tall stepped dome of thick mud, with a little door in the shade
        c = (222, 178, 122); n = 9
        for i in range(n):
            t0, t1 = i / n, (i + 1) / n; w0 = 1.68 * (1 - t0 ** 1.5) ** .75 + .16; y0, y1 = 4.75 - 4.2 * t0, 4.75 - 4.2 * t1 - .12; w1 = w0 * .96
            shade(im, ((1.75 - w0 - .05) * k, y1 * k - 20, (1.75 + w0 + .05) * k, y0 * k + 60), dark(c, .94 + .02 * (i % 3)), lambda m: (m.polygon([((1.75 - w0) * k, y0 * k), ((1.75 + w0) * k, y0 * k), ((1.75 + w1) * k, y1 * k), ((1.75 - w1) * k, y1 * k)], fill=255), m.ellipse(((1.75 - w0) * k, (y0 - w0 * .12) * k, (1.75 + w0) * k, (y0 + w0 * .12) * k), fill=255)), .6, 1.2, 3)
        q = D(im); q.ellipse((1.6 * k, .36 * k, 1.9 * k, .52 * k), fill=(60, 42, 34), outline=INK, width=4); door_ = archpts(1.75 * k, 4.86 * k, .62 * k, 1.05 * k); q.polygon(archpts(1.75 * k, 4.9 * k, .86 * k, 1.28 * k), fill=dark(c, .7), outline=INK, width=5); q.polygon(door_, fill=(86, 124, 140), outline=INK, width=5); [q.line((x * k, 4.2 * k, x * k, 4.84 * k), fill=(56, 88, 104), width=6) for x in (1.62, 1.75, 1.88)]

    @T(2.4, 5.2)
    def sm_pigeontower(im, d, k, _="1"):  # a pigeon tower over the seed store: hundreds of little nesting holes
        c = (238, 212, 166)
        for w, y0, y1, l in ((1.12, 5.0, 1.7, 1.0), (.72, 1.75, .72, 1.03)): shade(im, ((1.2 - w - .04) * k, (y1 - .2) * k, (1.2 + w + .04) * k, (y0 + .2) * k), dark(c, l), lambda m: (m.rectangle(((1.2 - w) * k, y1 * k, (1.2 + w) * k, y0 * k), fill=255), m.ellipse(((1.2 - w) * k, (y0 - w * .12) * k, (1.2 + w) * k, (y0 + w * .12) * k), fill=255), m.ellipse(((1.2 - w) * k, (y1 - w * .12) * k, (1.2 + w) * k, (y1 + w * .12) * k), fill=255)), .62, 1.12)
        q = D(im); [q.rectangle(((1.2 - w) * k, y * k, (1.2 + w) * k, (y + .13) * k), fill=(176, 86, 56), outline=INK, width=4) for w, y in ((1.12, 1.86), (1.12, 3.62), (.72, .86))]
        for j in range(6): [q.polygon(archpts((1.2 + math.sin((i - 3) * .42) * 1.02) * k, (2.38 + j * .22) * k, .115 * k, .15 * k), fill=(74, 48, 38)) for i in range(7)]
        [shade(im, ((x - .13) * k, .28 * k, (x + .13) * k, .8 * k), c, lambda m: (m.rectangle(((x - .1) * k, .5 * k, (x + .1) * k, .8 * k), fill=255), m.pieslice(((x - .12) * k, .34 * k, (x + .12) * k, .66 * k), 180, 360, fill=255)), .7, 1.1, 3) for x in (.6, 1.2, 1.8)]
        q = D(im); X, Y = .72 * k, 5.06 * k; q.polygon(archpts(X, Y, .74 * k, 1.2 * k), fill=dark(c, .62), outline=INK, width=5); q.polygon(archpts(X, Y, .56 * k, 1.02 * k), fill=(70, 132, 96), outline=INK, width=5); q.line((X, Y, X, 4.1 * k), fill=(40, 80, 58), width=6); q.polygon(archpts(1.62 * k, 4.6 * k, .34 * k, .5 * k), fill=(74, 48, 38), outline=INK, width=5)
        for x, y in ((.36, 1.56), (1.96, 1.54), (1.45, .24)): q.ellipse(((x - .12) * k, (y - .07) * k, (x + .1) * k, (y + .07) * k), fill=(238, 238, 242), outline=INK, width=3); q.ellipse(((x + .04) * k, (y - .15) * k, (x + .15) * k, (y - .04) * k), fill=(206, 212, 224), outline=INK, width=3)

    @T(4, 1.7)
    def sm_runner(im, d, k, _="1"):  # a length of red carpet laid down the road
        shade(im, (0, 0, 4 * k, 1.7 * k), (190, 52, 46), lambda m: m.rectangle((0, .05 * k, 4 * k, 1.65 * k), fill=255), .92, 1.05, 2); q = D(im)
        for y in (.16, 1.5): q.rectangle((0, y * k, 4 * k, (y + .07) * k), fill=GOLD); [q.polygon([((i * .4 + .2) * k, (y + (.22 if y < 1 else -.18)) * k), ((i * .4 + .28) * k, (y + (.3 if y < 1 else -.1)) * k), ((i * .4 + .2) * k, (y + (.38 if y < 1 else -.02)) * k), ((i * .4 + .12) * k, (y + (.3 if y < 1 else -.1)) * k)], fill=PALE) for i in range(10)]

    # ------------------------------------------------ back walls, one to a room, two tiles high
    def deco(im, what, x, k, col):  # x: pixels
        q = D(im); name, _, a = what.partition(":"); warm = (255, 232, 170)
        def arch(x_, y_, w_, h_, fill): q.polygon(archpts(x_, y_ + 10, w_ + 26, h_ + 24), fill=dark(col, .62)); q.polygon(archpts(x_, y_, w_, h_), fill=fill); q.line(archpts(x_, y_, w_, h_), fill=INK, width=5)
        if name == "window":
            arch(x, 1.05 * k, .8 * k, .92 * k, (66, 44, 34)); lay = Image.new("RGB", im.size, (66, 44, 34)); e = D(lay); m = Image.new("L", im.size, 0); D(m).polygon(archpts(x, 1.05 * k, .8 * k, .92 * k), fill=255); s = .13 * k; cols = ((214, 72, 56), (246, 190, 70), (56, 140, 190), (88, 168, 108), (250, 232, 180))
            for i in range(-4, 4): [e.rectangle((x + i * s + 5, j * s + 5, x + (i + 1) * s - 5, (j + 1) * s - 5), fill=cols[(i * 2 + j * 3) % 5]) for j in range(9)]
            im.paste(lay, (0, 0), m); D(im).line(archpts(x, 1.05 * k, .8 * k, .92 * k), fill=INK, width=7); g = Image.new("RGBA", im.size, (255, 226, 150, 0)); D(g).polygon([(x - .4 * k, 1.05 * k), (x + .4 * k, 1.05 * k), (x + .9 * k, 2 * k), (x - .5 * k, 2 * k)], fill=(255, 226, 150, 46)); im.alpha_composite(g)
        elif name == "niche":
            arch(x, 1.14 * k, .6 * k, .9 * k, dark(col, .55))
            if a in ("jug", "pot"): pot(im, x, 1.12 * k, .42 * k, (54, 140, 156) if a == "jug" else (206, 116, 66), .3, 1.3)
            else: c = (244, 232, 204) if a == "knight" else (74, 52, 44); shade(im, (x - .2 * k, .4 * k, x + .2 * k, 1.12 * k), c, lambda m: (m.rectangle((x - .16 * k, 1.0 * k, x + .16 * k, 1.1 * k), fill=255), m.polygon([(x - .12 * k, 1.0 * k), (x + .12 * k, 1.0 * k), (x + .1 * k, .62 * k), (x + .02 * k, .48 * k), (x - .16 * k, .66 * k), (x - .12 * k, .74 * k), (x - .02 * k, .72 * k)], fill=255) if a == "knight" else (m.rectangle((x - .09 * k, .6 * k, x + .09 * k, 1.0 * k), fill=255), m.rectangle((x - .14 * k, .5 * k, x + .14 * k, .64 * k), fill=255), m.rectangle((x - .04 * k, .5 * k, x + .04 * k, .55 * k), fill=0))))
        elif name == "hang": q2 = A.made("sm-gardenrug" if a == "1" else f"sm-kilim:{a}").resize((int(1.75 * k), int(1.12 * k)), Image.LANCZOS); q.line((x - 1.0 * k, .16 * k, x + 1.0 * k, .16 * k), fill=INK, width=22); q.line((x - 1.0 * k, .16 * k, x + 1.0 * k, .16 * k), fill=WOOD, width=13); im.alpha_composite(q2, (int(x - .875 * k), int(.16 * k)))
        elif name == "strings":  # strings of dried chillies, limes and herbs
            q.line((x - .8 * k, .2 * k, x + .8 * k, .2 * k), fill=(110, 72, 44), width=12)
            for i in range(6): X = x + (i - 2.5) * .28 * k; q.line((X, .2 * k, X, 1.0 * k), fill=(110, 80, 50), width=5); [q.ellipse((X - 17 + 9 * (j % 2), (.3 + j * .12) * k - 14, X + 15 + 9 * (j % 2), (.3 + j * .12) * k + 16), fill=((200, 48, 36), (232, 190, 90), (92, 138, 74))[i % 3], outline=INK, width=3) for j in range(6 - i % 2)]
        elif name == "peel": q.line((x - .7 * k, .75 * k, x + .4 * k, .35 * k), fill=INK, width=24); q.line((x - .7 * k, .75 * k, x + .4 * k, .35 * k), fill=(186, 134, 80), width=15); shade(im, (x + .3 * k, .1 * k, x + .85 * k, .55 * k), (196, 146, 90), lambda m: m.ellipse((x + .32 * k, .14 * k, x + .82 * k, .5 * k), fill=255))
        elif name == "trays": [disc(im, x + dx * k, (.62 + s * .5) * k, s * k, c) for dx, s, c in ((-1.5, .72, (208, 116, 62)), (-.62, .9, (230, 180, 80)), (.42, .96, (208, 116, 62)), (1.4, .74, (230, 180, 80)))]
        elif name == "catdoor": arch(x, 1.3 * k, .42 * k, .46 * k, (50, 34, 28)); [q.ellipse((x + dx * k - 8, 1.08 * k - 9, x + dx * k + 8, 1.08 * k + 9), fill=(236, 214, 96)) for dx in (-.08, .08)]; q.rectangle((x - .6 * k, .3 * k, x + .5 * k, .38 * k), fill=WOOD, outline=INK, width=4)
        elif name == "shaft":  # the foot of the wind tower, with cool air coming down
            arch(x, 1.3 * k, 1.5 * k, 1.24 * k, (92, 116, 128)); [q.line([((x / k + dx + .05 * math.sin(t * .9 + dx * 9)) * k, (.3 + t * .085) * k) for t in range(11)], fill=(204, 226, 230), width=8) for dx in (-.4, -.14, .14, .4)]
        elif name == "still":  # the rosewater still: a copper pot, a pipe, a cool jar
            shade(im, (x - .8 * k, .3 * k, x - .1 * k, 1.25 * k), (208, 116, 62), lambda m: (m.ellipse((x - .78 * k, .56 * k, x - .12 * k, 1.24 * k), fill=255), m.ellipse((x - .62 * k, .32 * k, x - .28 * k, .72 * k), fill=255))); q = D(im); p = [(x - .45 * k, .36 * k), (x + .1 * k, .2 * k), (x + .5 * k, .62 * k)]; q.line(p, fill=INK, width=27, joint="curve"); q.line(p, fill=(230, 180, 80), width=17, joint="curve"); pot(im, x + .5 * k, 1.25 * k, .5 * k, (244, 170, 186), .3, 1.25)
        elif name == "moon": q.ellipse((x - .4 * k, .16 * k, x + .4 * k, .96 * k), fill=(250, 238, 196), outline=INK, width=5); [q.ellipse((x + a * k, b * k, x + (a + s) * k, (b + s) * k), fill=(232, 214, 166)) for a, b, s in ((-.2, .34, .16), (.06, .56, .2), (-.12, .7, .1))]
        elif name == "starholes":  # star-shaped glass eyes, and beams of light
            for i in range(9):
                X, Y = x + (i - 4) * .74 * k, (.34 + .3 * (i % 2)) * k; g = Image.new("RGBA", im.size, (255, 246, 206, 0)); D(g).polygon([(X - 20, Y), (X + 20, Y), (X + 110, 2 * k), (X - 10, 2 * k)], fill=(255, 246, 206, 50)); im.alpha_composite(g); D(im).polygon([(X + math.cos(a * math.pi / 8) * (44 if a % 2 == 0 else 22), Y + math.sin(a * math.pi / 8) * (44 if a % 2 == 0 else 22)) for a in range(16)], fill=(255, 248, 214), outline=INK, width=4)
        elif name == "tar": lute(im, x, 1.22 * k, 1.05 * k)
        elif name == "stars":  # a painted night sky, with the Plough and the North Star
            r = np.random.default_rng(4); [q.ellipse((X - s, Y - s, X + s, Y + s), fill=(236, 226, 180)) for X, Y, s in ((r.uniform(0, im.width), r.uniform(.05, 1.2) * k, r.uniform(2, 6)) for _i in range(110))]; pl = [(0, -3), (-.65, -2), (-.6, -1.4), (-.5, -.55), (.15, -.35), (.15, .75), (-.55, .8), (-.5, -.55)]; at_ = lambda a, b: (x + (a * .27 + .5) * k, (.13 + (1.05 - b) * .22) * k); P = [at_(*p_) for p_ in pl]; q.line(P, fill=(130, 160, 210), width=6)
            ns = at_(-4.05, 1.05); q.line((P[5], P[6], ns), fill=(84, 110, 160), width=4)
            for X, Y in P[:7] + [ns]: s = 38 if (X, Y) == ns else 22; q.polygon([(X + math.cos(a * math.pi / 4) * (s if a % 2 == 0 else s * .36), Y + math.sin(a * math.pi / 4) * (s if a % 2 == 0 else s * .36)) for a in range(8)], fill=(255, 244, 190))
        elif name == "sums": q.rectangle((x - 1.05 * k, .14 * k, x + 1.05 * k, 1.12 * k), fill=(58, 76, 72), outline=(150, 100, 58), width=20); f = lambda s, a, b, z: q.text(((x / k + a) * k, b * k), s, fill=(242, 240, 226), font=font(z * k)); f("? + 2 = 7", -.86, .24, .36); f("2 x ? = 8", -.86, .64, .36)
        elif name == "rainbow":
            q.line((x - 1.1 * k, 0, x - 1.1 * k, .45 * k), fill=INK, width=7)
            for i, c in enumerate(((214, 64, 54), (236, 142, 50), (244, 212, 80), (92, 170, 96), (62, 124, 190), (120, 84, 170))): R = (1.0 - i * .075) * k; q.arc((x + .35 * k - R, 1.12 * k - R, x + .35 * k + R, 1.12 * k + R), 180, 360, fill=c, width=int(.08 * k))  # a glass globe full of water hangs in the sun, and throws a rainbow on the wall
            glass(im, x - 1.1 * k, .92 * k, .56 * k)
        elif name == "tack": [(q.line((X, .2 * k, X, .36 * k), fill=INK, width=12), q.ellipse((X - .2 * k, .34 * k, X + .2 * k, .95 * k), outline=INK, width=25), q.ellipse((X - .185 * k, .355 * k, X + .185 * k, .935 * k), outline=c, width=15), [q.ellipse((X + math.cos(t) * .18 * k - 12, .66 * k + math.sin(t) * .27 * k - 12, X + math.cos(t) * .18 * k + 12, .66 * k + math.sin(t) * .27 * k + 12), fill=GOLD, outline=INK, width=3) for t in (.5, 1.57, 2.6)]) for X, c in ((x - .5 * k, (190, 60, 48)), (x, (48, 100, 160)), (x + .5 * k, (190, 60, 48)))]
        elif name == "slits": [arch(x + dx * k, .9 * k, .2 * k, .6 * k, (255, 232, 168)) for dx in (-.7, -.2, .3, .8)]
        elif name == "chartcamel":  # the doctor's chart: camel, with arrows
            q.rectangle((x - .42 * k, .12 * k, x + .42 * k, 1.16 * k), fill=(250, 240, 212), outline=INK, width=5); c_ = A.made("sm-camel").resize((int(.72 * k), int(.7 * k)), Image.LANCZOS); im.alpha_composite(c_, (int(x - .36 * k), int(.3 * k))); q = D(im); [q.line((x + a * k, b * k, x + c * k, e * k), fill=(196, 62, 48), width=5) for a, b, c, e in ((.02, .2, .04, .38), (-.34, .22, -.26, .36), (.3, 1.08, .2, .92))]
        elif name == "arches": [arch(x + dx * k, 1.3 * k, 1.1 * k, 1.12 * k, (54, 76, 88)) for dx in (-2.4, -.8, .8, 2.4)]
        elif name == "pigeon": arch(x, 1.05 * k, .7 * k, .8 * k, (150, 200, 226)); shade(im, (x - .3 * k, .5 * k, x + .3 * k, 1.05 * k), (206, 212, 222), lambda m: (m.ellipse((x - .24 * k, .7 * k, x + .16 * k, 1.03 * k), fill=255), m.ellipse((x + .02 * k, .52 * k, x + .24 * k, .76 * k), fill=255), m.polygon([(x - .16 * k, .84 * k), (x - .34 * k, .72 * k), (x - .3 * k, .96 * k)], fill=255))); q = D(im); q.ellipse((x + .13 * k, .59 * k, x + .17 * k, .64 * k), fill=INK); q.polygon([(x + .23 * k, .62 * k), (x + .32 * k, .66 * k), (x + .22 * k, .69 * k)], fill=(226, 150, 60)); q.rectangle((x - .06 * k, .98 * k, x + .1 * k, 1.05 * k), fill=(250, 240, 212), outline=INK, width=3)
    def font(z):
        from PIL import ImageFont
        return ImageFont.load_default(size=int(z))
    def back(tw, o):
        def fn(im, d, k, _="1"):
            W, col = tw * k, o["wall"]; im.paste(plaster(W, 2 * k, col, sum(col)), (0, 0)); q = D(im); q.rectangle((0, 0, W, .07 * k), fill=dark(col, 1.2)); b = o["band"]; Y0, Y1 = 1.42 * k, 1.82 * k
            if b == "tile": tiles(q, 0, Y0, W, Y1, .4 * k)
            elif b == "zig": zig(q, 0, Y0, W, Y1, col)
            elif b == "lattice": q.rectangle((0, Y0, W, Y1), fill=dark(col, .62)); [q.line((x_, Y0, x_ + s * .4 * k, Y1), fill=dark(col, 1.1), width=9) for x_ in range(-int(.4 * k), int(W + .4 * k), int(.2 * k)) for s in (-1, 1)]; [q.line((0, y, W, y), fill=INK, width=5) for y in (Y0, Y1)]
            elif b == "checks": [q.rectangle((i * .2 * k, Y0 + j * .2 * k, (i + 1) * .2 * k, Y0 + (j + 1) * .2 * k), fill=((240, 226, 190), (84, 58, 48))[(i + j) % 2]) for i in range(tw * 5) for j in range(2)]
            elif b == "wet": [q.line([(x_, (1.56 + j * .13) * k + 9 * math.sin(x_ / 40 + j * 2)) for x_ in range(0, int(W), 14)], fill=((60, 130, 156), (116, 178, 190))[j % 2], width=13) for j in range(3)]
            elif b == "writing": q.rectangle((0, Y0, W, Y1), fill=(38, 74, 128)); [q.line([(x_ + i * 7, 1.62 * k + 24 * math.sin(i * .8 + x_) * (1 - .3 * (i % 3))) for i in range(11)], fill=(250, 240, 214), width=9) for x_ in range(20, int(W) - 80, 96)]; [q.line((0, y, W, y), fill=GOLD, width=9) for y in (Y0, Y1)]  # a flowing line of pen strokes: decoration, not real letters
            elif b == "numbers": q.rectangle((0, Y0, W, Y1), fill=(52, 146, 150)); f_ = font(.34 * k); [q.text((x_ + 20, 1.43 * k), str((i * 7 + 3) % 10), fill=(252, 244, 218), font=f_) for i, x_ in enumerate(range(0, int(W), int(.36 * k)))]
            for what, at in o["deco"]: deco(im, what, at * W, k, col)
        return fn
    A.MADE["sm-backdrop"] = None
    for name, o in ROOM.items():
        tw = len(json.load(open(os.path.join(MAPS, mapid(name) + ".json")))["rows"][0]); A.MADE["sm-back-" + name] = (tw, 2, back(tw, o))
    A.MADE.pop("sm-backdrop")


def dress(C, special):
    """special: {room: [(picture, column, foot row, width[, lift]), ...]}: a room's own rugs and big things, counted inside the walls.
    Whatever those don't cover is furnished from the plan: every shelf stocked, every table laid, by the room's trade."""
    for r, o in ROOM.items():
        mid, region = mapid(r), "sun"; rows = json.load(open(os.path.join(MAPS, mid + ".json")))["rows"]; tw = len(rows[0]); covered = []; own, laid = [], []
        for p, x, y, w, *lift in special.get(r, []):
            flat = p.startswith(("rug", "kilim", "gardenrug")); it = dict(pic=p if p.startswith("made/") else "made/sm-" + p, x=x + 1, y=y + 1, w=w, dy=-lift[0] if lift else .1); (laid if flat else own).append({**it, **({"flat": True} if flat else {})})
            if not flat and not p.startswith("cat:"): covered += [[xx, int(y) + 1] for xx in range(int(x + 1.3), int(x + w + .7) + 1) if xx < tw - 1 and rows[int(y) + 1][xx] not in "_#e"]
        done = {tuple(c) for c in covered}; items = [dict(pic="made/sm-back-" + r, x=0, y=0, w=tw, dy=0, flat=True)] + laid; n_ = 0
        for y, row in enumerate(rows):
            x = 0
            while x < tw:
                c = row[x]; n = 1
                if c in "#_e" or (x, y) in done: x += 1; continue
                while c in "ktcw" and x + n < tw and row[x + n] == c and (x + n, y) not in done: n += 1
                n_ += 1; f = lambda pic, dx=0, w=n, dy=.02: items.append(dict(pic="made/" + pic, x=x + dx, y=y, w=w, dy=dy))
                if c == "k": f(f"sm-shelf{n}:{o['shelf']}")
                elif c == "t": f(f"sm-table{n}:{o.get('table', 'book')}")
                elif c == "c": f(f"sm-oven{n}")
                elif c == "w": f(f"sm-basin{n}")
                elif c == "b": f(f"sm-bed:{n_}")
                elif c == "y": f(f"sm-hay:{n_}", -.1, 1.2)
                elif c == "m": f("sm-rosepot:%d" % n_ if r == "rose" else "planter")
                elif c in "xs": f("sm-basket:" + {"paper": "rags", "bread": "loaves", "letters": "loaves"}.get(r, "fruit"))
                covered += [[x + i, y] for i in range(n)]; x += n
        C.roomart[mid] = dict(region=region, px=96, grade={"cobble": (o["floor"], .85, 1.08)}, covered=covered, items=items + own, inside=True)
