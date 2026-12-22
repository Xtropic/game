"""Sunmarch, the desert caravan city (Part 6, g60 on): the Grand Bazaar, the Lanes of the Wind Towers, the Observatory Quarter
and the Caravan Gate, in a ring round the old square and the Garden of Four Streams. Drawn and wired by cities.py; its
buildings, camels, palms and carpets are painted here too, in art()."""
import json, math, os

MAPS = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "data", "maps")

SM, GD, QN, DN = "gl-sunmarch", "gl-garden", "gl-qanat", "gl-sm-dunes"
BZ, LN, OB, CG = "gl-sm-bazaar", "gl-sm-lanes", "gl-sm-stars", "gl-sm-gate"

# ---------------------------------------------------------------- the houses
# w: tiles wide; H: wall height; l: how much of the width is the side wall; wall: plaster; roof: flat, dome, domes, vault, stars (a bath-house
# roof of glass eyes), step (a parapet cut in steps); cap: the dome's colour; tw: wind towers [(across, back, height)]; door, dp (where along the front);
# frame: tile, brick or None; win: wood, glass or slit; rows: storeys; band: tile, zig or None; awn: an awning's colour; bal: a balcony
CREAM, OCHRE, ROSE, CLAY, WHITE, HONEY, SAND = (238, 218, 180), (222, 178, 112), (226, 172, 142), (200, 138, 92), (244, 236, 218), (232, 194, 130), (228, 204, 160)
TURQ, BLUE, MUD, GREEN, WOOD, RED, SAFF = (52, 160, 168), (44, 96, 160), (214, 170, 112), (70, 132, 96), (150, 96, 52), (176, 62, 46), (226, 158, 46)
H = {
    # the Grand Bazaar
    "carpethall": dict(w=5.2, H=2.5, wall=OCHRE, roof="domes", cap=MUD, door=BLUE, frame="tile", win="glass", rows=2, band="tile"),
    "coppers": dict(w=4.2, H=2.3, wall=CLAY, roof="vault", door=WOOD, frame="brick", win="slit", rows=1, awn=SAFF, band="zig", dp=.6),
    "spicehouse": dict(w=4.2, H=2.6, wall=HONEY, roof="step", door=GREEN, frame=None, win="wood", rows=2, awn=RED),
    "breadhouse": dict(w=4.2, H=2.0, wall=CREAM, roof="dome", cap=MUD, door=WOOD, frame="brick", win="wood", rows=1, dp=.35),
    "kebab": dict(w=3.2, H=2.7, wall=ROSE, roof="flat", door=RED, frame=None, win="glass", rows=2, band="zig"),
    "teahouse": dict(w=5.2, H=2.3, wall=WHITE, roof="dome", cap=TURQ, door=BLUE, frame="tile", win="glass", rows=1, band="tile", dp=.5),
    "tailor": dict(w=3.2, H=3.0, wall=SAND, roof="step", door=BLUE, frame=None, win="wood", rows=2, awn=TURQ),
    "potter": dict(w=4.2, H=2.1, wall=CLAY, roof="domes", cap=CLAY, door=GREEN, frame="brick", win="slit", rows=1),
    "scales": dict(w=3.2, H=2.5, wall=CREAM, roof="flat", door=GREEN, frame="tile", win="glass", rows=2, bal=1),
    "sweets": dict(w=4.2, H=2.4, wall=ROSE, roof="vault", door=WOOD, frame=None, win="glass", rows=1, awn=(206, 110, 140), band="tile", dp=.62),
    "slippers": dict(w=3.2, H=2.3, wall=HONEY, roof="dome", cap=(196, 120, 70), door=RED, frame=None, win="wood", rows=1, dp=.6),
    "lampshop": dict(w=4.2, H=2.7, wall=OCHRE, roof="step", door=BLUE, frame="tile", win="glass", rows=2, bal=1, dp=.32),
    "melons": dict(w=4.2, H=2.3, wall=SAND, roof="domes", cap=MUD, door=GREEN, frame=None, win="wood", rows=1, awn=GREEN, dp=.38),
    "keys": dict(w=3.2, H=2.6, wall=OCHRE, roof="step", door=RED, frame="brick", win="slit", rows=2, dp=.6),
    "cushions": dict(w=4.2, H=2.6, wall=WHITE, roof="vault", door=BLUE, frame="tile", win="glass", rows=2, dp=.55),
    "nuts": dict(w=3.2, H=2.2, wall=CLAY, roof="dome", cap=TURQ, door=WOOD, frame=None, win="wood", rows=1, awn=SAFF),
    # the Lanes of the Wind Towers
    "badgir": dict(w=5.2, H=2.7, wall=OCHRE, roof="step", door=BLUE, frame="tile", win="glass", rows=2, band="zig", tw=[(.32, .5, 3.7), (.8, .6, 2.6)]),
    "poet": dict(w=4.2, H=2.6, wall=CREAM, roof="flat", door=TURQ, frame="tile", win="glass", rows=2, bal=1, tw=[(.75, .55, 1.7)]),
    "bath": dict(w=5.2, H=1.9, wall=HONEY, roof="stars", door=GREEN, frame="tile", win=None, rows=1, band="tile", dp=.5),
    "granny": dict(w=4.2, H=2.3, wall=SAND, roof="dome", cap=MUD, door=WOOD, frame="brick", win="wood", rows=1, tw=[(.2, .7, 2.1)]),
    "cats": dict(w=4.2, H=2.5, wall=ROSE, roof="flat", door=GREEN, frame=None, win="wood", rows=2, tw=[(.5, .6, 2.2)], dp=.6),
    "tall1": dict(w=3.2, H=3.6, wall=CLAY, roof="step", door=WOOD, frame=None, win="slit", rows=2, tw=[(.55, .5, 1.6)]),
    "tall2": dict(w=3.2, H=3.4, wall=CREAM, roof="flat", door=RED, frame="brick", win="wood", rows=2, bal=1, tw=[(.3, .6, 1.9)], dp=.62),
    "chess": dict(w=4.2, H=2.2, wall=OCHRE, roof="vault", door=BLUE, frame="brick", win="glass", rows=1, tw=[(.85, .75, 1.8)]),
    "twins": dict(w=4.2, H=2.8, wall=WHITE, roof="step", door=GREEN, frame="tile", win="wood", rows=2, tw=[(.25, .55, 1.6), (.72, .55, 1.6)]),
    "leaning": dict(w=3.2, H=3.0, wall=HONEY, roof="flat", door=TURQ, frame=None, win="glass", rows=2, band="tile", tw=[(.5, .5, 2.4)], dp=.38),
    "rosehouse": dict(w=4.2, H=2.4, wall=ROSE, roof="dome", cap=(206, 128, 120), door=WOOD, frame="tile", win="wood", rows=1, tw=[(.15, .8, 1.9)], dp=.6),
    "quiet": dict(w=4.2, H=2.6, wall=CLAY, roof="domes", cap=MUD, door=GREEN, frame=None, win="slit", rows=2, tw=[(.9, .8, 2.0)]),
    "music": dict(w=4.2, H=2.3, wall=CREAM, roof="domes", cap=TURQ, door=RED, frame=None, win="glass", rows=1, band="zig", tw=[(.12, .8, 1.9)], dp=.5),
    "weaver": dict(w=4.2, H=2.7, wall=OCHRE, roof="flat", door=GREEN, frame="brick", win="wood", rows=2, bal=1, tw=[(.6, .55, 2.2)], dp=.32),
    "sleepers": dict(w=4.2, H=2.2, wall=WHITE, roof="step", door=BLUE, frame=None, win="slit", rows=1, tw=[(.4, .6, 2.0)], band="tile", dp=.62),
    # the Observatory Quarter
    "library": dict(w=6.2, H=3.4, wall=WHITE, roof="dome", cap=TURQ, door=BLUE, frame="tile", win="glass", rows=2, band="tile", dp=.5),
    "papermill": dict(w=5.2, H=2.0, wall=SAND, roof="vault", door=WOOD, frame="brick", win="wood", rows=1, band="zig", dp=.42),
    "school": dict(w=5.2, H=2.3, wall=CREAM, roof="domes", cap=TURQ, door=GREEN, frame="tile", win="glass", rows=1, band="tile", dp=.5),
    "lens": dict(w=4.2, H=2.6, wall=HONEY, roof="step", door=BLUE, frame="brick", win="glass", rows=2, bal=1),
    "starlodge": dict(w=4.2, H=2.3, wall=WHITE, roof="flat", door=TURQ, frame=None, win="wood", rows=1, band="tile", dp=.6),
    "inkmaker": dict(w=3.2, H=2.7, wall=ROSE, roof="step", door=BLUE, frame=None, win="slit", rows=2, awn=BLUE),
    "clockhouse": dict(w=4.2, H=2.5, wall=OCHRE, roof="dome", cap=BLUE, door=RED, frame="brick", win="glass", rows=2, band="zig"),
    "translators": dict(w=5.2, H=2.4, wall=ROSE, roof="domes", cap=TURQ, door=BLUE, frame="tile", win="glass", rows=2, dp=.48),
    "globes": dict(w=4.2, H=2.3, wall=CREAM, roof="vault", door=RED, frame="brick", win="glass", rows=1, band="tile", dp=.55),
    "kites": dict(w=3.2, H=2.6, wall=OCHRE, roof="dome", cap=TURQ, door=GREEN, frame=None, win="wood", rows=2, dp=.42),
    # the Caravan Gate
    "stables": dict(w=5.2, H=1.9, wall=CLAY, roof="flat", door=WOOD, frame="brick", win="slit", rows=1, awn=(120, 140, 84), dp=.5),
    "cistern": dict(w=4.6, H=1.2, wall=SAND, roof="dome", cap=MUD, door=BLUE, frame="tile", win=None, rows=1, tw=[(.08, .9, 2.6), (.95, .9, 2.6)], dp=.5),
    "vet": dict(w=4.2, H=2.3, wall=WHITE, roof="vault", door=GREEN, frame=None, win="wood", rows=1, awn=GREEN, dp=.6),
    "ropes": dict(w=4.2, H=2.6, wall=OCHRE, roof="step", door=RED, frame="brick", win="wood", rows=2, bal=1),
    "guards": dict(w=3.2, H=3.2, wall=CLAY, roof="step", door=BLUE, frame=None, win="slit", rows=2, band="zig"),
    "bakers2": dict(w=4.2, H=2.0, wall=HONEY, roof="domes", cap=MUD, door=WOOD, frame=None, win="glass", rows=1, awn=SAFF, dp=.35),
    "letters": dict(w=3.2, H=2.5, wall=CREAM, roof="dome", cap=GREEN, door=TURQ, frame="tile", win="glass", rows=2),
    # round the old square: the wind-tower house, the house with the blue door, the brass-maker's, and the one that's shut
    "sqwind": dict(w=5.2, H=2.3, wall=CREAM, roof="flat", door=GREEN, frame="brick", win="wood", rows=2, band="zig", tw=[(.05, .75, 2.5)], dp=.315),
    "sqblue": dict(w=5.2, H=2.4, wall=WHITE, roof="dome", cap=TURQ, door=BLUE, frame="tile", win="glass", rows=2, tw=[(.95, .3, 1.7)], dp=.315),
    "sqbrass": dict(w=5.2, H=2.1, wall=OCHRE, roof="domes", cap=MUD, door=RED, frame="brick", win="glass", rows=1, awn=SAFF, band="tile", tw=[(.95, .3, 1.7)], dp=.315),
    "sqsilk": dict(w=5.2, H=2.5, wall=ROSE, roof="step", door=TURQ, frame="tile", win="slit", rows=2, bal=1, tw=[(.05, .75, 2.0)], dp=.315),
}
# plain houses whose doors are round the other side: they fill the streets
FILL = {
    "f1": dict(w=3.2, H=2.9, wall=SAND, roof="flat", win="wood", rows=2, tw=[(.6, .6, 1.7)]), "f2": dict(w=3.2, H=2.6, wall=CLAY, roof="dome", cap=MUD, win="slit", rows=2),
    "f3": dict(w=3.2, H=3.2, wall=CREAM, roof="step", win="glass", rows=2, bal=1, tw=[(.3, .6, 1.5)]), "f4": dict(w=3.2, H=2.4, wall=OCHRE, roof="vault", win="wood", rows=1, band="zig"),
    "f5": dict(w=3.2, H=2.8, wall=ROSE, roof="step", win="slit", rows=2, tw=[(.75, .6, 1.8)]), "f6": dict(w=3.2, H=2.5, wall=HONEY, roof="domes", cap=MUD, win="glass", rows=1, band="tile"),
    "f7": dict(w=3.2, H=3.0, wall=WHITE, roof="flat", win="wood", rows=2, bal=1, tw=[(.25, .55, 2.0)]),
}
SR, SL = .15, .40  # how steeply the front and the side wall run back
def side(o): return o.get("l", .27 * o["w"])
def doorat(name): o = H[name]; l = side(o); return (l + (o["w"] - l) * o.get("dp", .45)) / o["w"]


def art(A):
    """Adds Sunmarch's own drawings to cityart.MADE (k: pixels to a tile)."""
    import numpy as np
    from PIL import Image, ImageDraw, ImageFilter
    from scipy import ndimage as ndi
    import sunmarch_rooms as R
    INK, shade = A.INK, A.shade; T = A.thing; dark = lambda c, f: tuple(int(min(255, v * f)) for v in c[:3])
    def grain(h, w, s, r): return np.asarray(Image.fromarray(ndi.gaussian_filter(r.standard_normal((max(2, h // s), max(2, w // s))), 1).astype(np.float32)).resize((w, h), Image.BICUBIC)) * 3.2
    def plaster(w, h, col, seed, lit=1.0):
        r = np.random.default_rng(seed); w, h = int(w), int(h); y = np.linspace(0, 1, h)[:, None]
        v = lit * (1 + .030 * grain(h, w, 60, r) + .022 * grain(h, w, 14, r) + .02 * grain(h, w, 4, r) - .16 * np.exp(-(1 - y) * 7) - .10 * np.exp(-y * 9)); a = np.clip(np.array(col, np.float32) * v[..., None] * [1, .99, .97], 0, 255)
        im = Image.fromarray(a.astype(np.uint8)).convert("RGBA"); d = ImageDraw.Draw(im)
        for _ in range(int(w * h / 26000)): x, z, n = r.uniform(0, w), r.uniform(0, h), r.uniform(6, 26); d.line((x, z, x + n, z + r.uniform(-5, 5)), fill=dark(col, .82 * lit), width=3)  # chopped straw in the mud
        for _ in range(int(w * h / 190000) + 1):  # where the plaster has gone, the bricks show
            x, z = r.uniform(.05, .85) * w, r.uniform(.45, .9) * h
            for j in range(3):
                for i in range(int(r.integers(1, 4))): d.rounded_rectangle((x + i * 44 + (j % 2) * 20, z + j * 20, x + i * 44 + 38 + (j % 2) * 20, z + j * 20 + 15), 4, fill=dark(col, (.80 + .06 * ((i + j) % 2)) * lit), outline=dark(col, .66 * lit), width=2)
        return im
    def archpts(x, y, w, h, rise=None):  # a pointed Persian arch standing on y, centred on x
        rise = rise or w * .62; p = []
        for i in range(-14, 15): t = 1 - abs(i) / 14; p.append((x + (i / 14) * w / 2, y - (h - rise) - rise * (.80 * math.sin(t * math.pi / 2) ** .75 + .20 * t)))
        return [(x - w / 2, y)] + p + [(x + w / 2, y)]
    def tiles(d, x0, y0, x1, y1, s, pal=((38, 88, 156), (236, 230, 212), (56, 164, 172), (232, 178, 70))):  # glazed tilework: stars and crosses
        d.rectangle((x0, y0, x1, y1), fill=pal[0]); ny = max(1, round((y1 - y0) / s)); sy = (y1 - y0) / ny; nx = max(1, round((x1 - x0) / s)); sx = (x1 - x0) / nx
        for j in range(ny):
            for i in range(nx):
                cx, cy, r = x0 + (i + .5) * sx, y0 + (j + .5) * sy, min(sx, sy) * .46; c = pal[2] if (i + j) % 2 else pal[1]
                d.polygon([(cx + math.cos(a * math.pi / 8) * (r if a % 2 == 0 else r * .62), cy + math.sin(a * math.pi / 8) * (r if a % 2 == 0 else r * .62)) for a in range(16)], fill=c); d.ellipse((cx - r * .26, cy - r * .26, cx + r * .26, cy + r * .26), fill=pal[3])
        d.rectangle((x0, y0, x1, y1), outline=dark(pal[0], .6), width=5)
    def zig(d, x0, y0, x1, y1, col):  # a band of patterned brick
        d.rectangle((x0, y0, x1, y1), fill=dark(col, .80)); s = y1 - y0; n = max(1, int((x1 - x0) / s)); s2 = (x1 - x0) / n
        for i in range(n): d.polygon([(x0 + i * s2, y1 - 4), (x0 + (i + .5) * s2, y0 + 4), (x0 + (i + 1) * s2, y1 - 4)], fill=dark(col, 1.12)); d.polygon([(x0 + (i + .28) * s2, y1 - 4), (x0 + (i + .5) * s2, y0 + s * .45), (x0 + (i + .72) * s2, y1 - 4)], fill=dark(col, .62))
        d.line((x0, y0, x1, y0), fill=dark(col, .55), width=5); d.line((x0, y1, x1, y1), fill=dark(col, .55), width=5)
    def door(d, x, y, w, h, col, frame, wall, k):
        if frame:
            m = w * .34; box = (x - w / 2 - m, y - h - m * 1.25, x + w / 2 + m, y)
            if frame == "tile": tiles(d, *box, m * .92)
            else: d.rectangle(box, fill=dark(wall, .78), outline=dark(wall, .5), width=5); [d.line((box[0], y - j * 22, box[2], y - j * 22), fill=dark(wall, .62), width=3) for j in range(1, int((h + m) / 22))]
        d.polygon(archpts(x, y, w + 26, h + 18), fill=INK); d.polygon(archpts(x, y, w, h), fill=dark(col, .9)); d.line((x, y, x, y - h + 8), fill=dark(col, .4), width=7)
        for s in (-1, 1):  # two leaves, panels, studs and a ring each
            x0, x1 = sorted((x + s * w * .07, x + s * w * .42))
            for q0, q1 in ((.08, .36), (.42, .64)): d.rectangle((x0, y - h * q1, x1, y - h * q0), fill=dark(col, 1.12), outline=dark(col, .5), width=5)
            d.ellipse((x + s * w * .12 - 9, y - h * .40 - 9, x + s * w * .12 + 9, y - h * .40 + 9), outline=(232, 190, 92), width=6)
        d.rectangle((x - w * .62, y - 12, x + w * .62, y + 2), fill=dark(wall, .72), outline=INK, width=3)
    def window(d, x, y, w, h, kind, wall):
        if kind == "slit": d.polygon(archpts(x, y, w * .5, h * .9), fill=INK); d.polygon(archpts(x, y - 5, w * .5 - 14, h * .9 - 12), fill=(66, 44, 34)); return
        d.polygon(archpts(x, y + 7, w + 24, h + 20), fill=dark(wall, .62)); d.polygon(archpts(x, y, w, h), fill=(58, 38, 28))
        if kind == "glass":  # little panes of coloured glass in a wooden lattice
            cols = ((204, 62, 50), (236, 178, 60), (46, 128, 176), (76, 156, 98)); n = 4; s = w / n
            for i in range(n):
                for j in range(int(h / s) + 1):
                    cx, cy = x - w / 2 + (i + .5) * s, y - (j + .5) * s
                    if cy > y - h + s * .5 or abs(cx - x) < w * .2: d.rectangle((cx - s * .36, cy - s * .36, cx + s * .36, cy + s * .36), fill=cols[(i * 3 + j) % 4]) if cy > y - h + s * .3 else None
        else:
            lay = Image.new("RGB", d.im.size, (58, 38, 28)); e = ImageDraw.Draw(lay); m = Image.new("L", d.im.size, 0); ImageDraw.Draw(m).polygon(archpts(x, y, w, h), fill=255)
            for i in range(-12, 13): e.line((x + i * w * .13, y, x + i * w * .13 + h * .6, y - h), fill=(166, 112, 64), width=5); e.line((x + i * w * .13, y, x + i * w * .13 - h * .6, y - h), fill=(166, 112, 64), width=5)
            d._image.paste(lay, (0, 0), m)
        d.line(archpts(x, y, w, h), fill=INK, width=6); d.rectangle((x - w * .6, y - 2, x + w * .6, y + 11), fill=(150, 100, 58), outline=INK, width=3)
    def ball(im, cx, y, rx, h, col, tile=False, light=1.0, rib=0):  # a dome standing on y
        n = 60; p = [(cx + rx * i / n, y - h * (.90 * max(0, 1 - abs(i / n) ** 2.3) ** .52 + .10 * (1 - abs(i / n)))) for i in range(-n, n + 1)]; bot = [(cx + rx * math.cos(a / 20 * math.pi), y + rx * .16 * math.sin(a / 20 * math.pi)) for a in range(21)]
        m = Image.new("L", im.size, 0); ImageDraw.Draw(m).polygon(p + bot, fill=255); x0, y0, x1, y1 = int(cx - rx - 8), int(y - h - 12), int(cx + rx + 9), int(y + rx * .16 + 9); x0, y0 = max(0, x0), max(0, y0); m = m.crop((x0, y0, x1, y1)); w_, h_ = m.size
        yy, xx = np.mgrid[0:h_, 0:w_].astype(np.float32); u, v = (xx + x0 - cx) / rx, (yy + y0 - y) / h; nz = np.sqrt(np.clip(1 - u ** 2 - np.clip(-v, 0, 1) ** 2 * .8, 0, 1)); li = np.clip(.52 + .30 * nz - .30 * u - .32 * v * (1 - .3 * nz), .38, 1.32) * light
        r = np.random.default_rng(int(rx)); a = np.array(col, np.float32) * (li + .035 * grain(h_, w_, 22, r))[..., None]; lay = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)); d = ImageDraw.Draw(lay)
        if rib:
            for i in range(-rib, rib + 1): d.line([(cx - x0 + rx * math.sin(i / (rib + .5) * math.pi / 2) * max(0, 1 - t ** 2.3) ** .52, y - y0 - h * t + rx * .16 * math.cos(i / (rib + .5) * math.pi / 2) * (1 - t)) for t in (j / 16 for j in range(17))], fill=dark(col, .62 if tile else .8), width=6 if tile else 4)
        if tile:
            for z, c in ((.10, (238, 232, 214)), (.17, (232, 178, 70))): d.arc((cx - x0 - rx, y - y0 - h * z * 1.4 - rx * .16, cx - x0 + rx, y - y0 - h * z * 1.4 + rx * .16), 4, 176, fill=c, width=int(h * .035) + 3)
        im.paste(INK, (x0, y0), m.filter(ImageFilter.MaxFilter(9))); im.paste(lay, (x0, y0), m)
    def finial(d, x, y, s): d.line((x, y, x, y - s), fill=INK, width=11); d.line((x, y, x, y - s), fill=(232, 186, 84), width=6); [d.ellipse((x - r * s, y - z * s - r * s, x + r * s, y - z * s + r * s), fill=(236, 192, 88), outline=INK, width=3) for z, r in ((.28, .15), (.62, .10))]
    def box(im, x, y, l, r, h, face, sidef):  # a block whose near bottom corner is x, y
        shear(im, sidef, x - l, y, False); shear(im, face, x, y, True); d = ImageDraw.Draw(im)
        A_, B_, C_ = (x - l, y - SL * l), (x, y), (x + r, y - SR * r); up = lambda p: (p[0], p[1] - h)
        d.line([A_, B_, C_, up(C_), up(B_), up(A_), A_], fill=INK, width=7, joint="curve"); d.line((B_, up(B_)), fill=dark((120, 84, 54), 1), width=5)
    def shear(im, flat, x, y, right):
        w, h = flat.size; s = SR if right else SL; up = int(s * w)
        if right: q = flat.transform((w, h + up), Image.AFFINE, (1, 0, 0, s, 1, -s * w), Image.BICUBIC); im.alpha_composite(q, (int(x), int(y - h - up)))
        else: q = flat.transform((w, h + up), Image.AFFINE, (1, 0, 0, -s, 1, 0), Image.BICUBIC); im.alpha_composite(q, (int(x), int(y - h - up)))
    def tower(im, x, y, k, h, col, seed):  # a wind tower: tall slots at the top to catch the breeze, poles sticking out for the builders to stand on
        l, r = .34 * k, .56 * k; hh = h * k; F, S_ = plaster(r, hh, col, seed), plaster(l, hh, col, seed + 1, .78)
        for f, w, n in ((F, r, 4), (S_, l, 3)):
            d = ImageDraw.Draw(f); t = hh * .46; d.rectangle((0, 0, w, 16), fill=dark(col, .7)); d.rectangle((w * .06, hh * .07, w * .94, t), fill=dark(col, .62)); g = w * .88 / n
            for i in range(n): d.polygon(archpts(w * .06 + (i + .5) * g, t - 8, g * .62, t - hh * .10, g * .5), fill=(52, 34, 26))
            d.rectangle((0, t, w, t + 14), fill=dark(col, 1.12), outline=dark(col, .6), width=3); d.rectangle((0, hh * .04, w, hh * .07), fill=dark(col, 1.15))
        box(im, x, y, l, r, hh, F, S_); d = ImageDraw.Draw(im)
        d.polygon([(x - l - 7, y - hh - SL * l), (x, y - hh + 5), (x + r + 7, y - hh - SR * r), (x + r - l, y - hh - SR * r - SL * l - 5)], fill=dark(col, 1.1), outline=INK, width=6)
        for z in (.40, .22):
            for f in (.2, .5, .8): X, Y = x + r * f, y - hh * z - SR * r * f; d.line((X, Y, X + 6, Y + 26), fill=INK, width=15); d.line((X, Y, X + 6, Y + 24), fill=(150, 100, 58), width=9)
    def vaultroof(im, x, y, l, r, col):  # a long barrel roof, humped between the walls
        n = 24; p0, p1 = (x - l, y - SL * l), (x, y); hump = l * .62
        arc = lambda ox, oy: [(p0[0] + (p1[0] - p0[0]) * i / n + ox, p0[1] + (p1[1] - p0[1]) * i / n + oy - math.sin(i / n * math.pi) ** .8 * hump) for i in range(n + 1)]
        a, b = arc(0, 0), arc(r, -SR * r); d = ImageDraw.Draw(im)
        for i in range(n): t = i / n; d.polygon([a[i], a[i + 1], b[i + 1], b[i]], fill=dark(col, .74 + .46 * math.sin(min(1, t * 1.15) * math.pi) - .12 * t))
        for j in range(1, 6): e = arc(r * j / 6, -SR * r * j / 6); d.line(e, fill=dark(col, .74), width=4)
        d.polygon(a, fill=dark(col, .80)); d.line(a, fill=INK, width=8); d.line(b, fill=INK, width=7); d.line((a[-1], b[-1]), fill=INK, width=6)
        d.ellipse((x - l * .62, y - SL * l * .5 - hump * .62, x - l * .38, y - SL * l * .5 - hump * .62 + l * .24), fill=(52, 34, 26), outline=dark(col, .55), width=6)
    def rise(o): return SL * side(o) + SR * (o["w"] - side(o))
    def head(o):  # how far things stick up above the back of the roof
        w = o["w"]; t = max([.1] + [z + .1 for _u, _v, z in o.get("tw", [])]); return max(t, {"dome": w * .21, "domes": w * .10, "vault": side(o) * .42, "stars": w * .16}.get(o["roof"], .18)) + .25
    def house(o, seed):
        w = o["w"]; l = side(o); r = w - l; h = o["H"]; TW, TH = w + .3, h + rise(o) + head(o) + .1
        def fn(im, d, k, _=None):
            col = o["wall"]; rw, lw, hh = int(r * k), int(l * k), int(h * k); F, S_ = plaster(rw, hh, col, seed), plaster(lw, hh, col, seed + 50, .76); f, g = ImageDraw.Draw(F), ImageDraw.Draw(S_); dx = rw * o.get("dp", .45); rows = o["rows"]
            top = .10 * k
            if o.get("band"):
                b = .26 * k; (tiles(f, 0, top, rw, top + b, b * .96), tiles(g, 0, top, lw, top + b, b * .96, ((30, 68, 122), (186, 180, 164), (44, 126, 132), (180, 138, 54)))) if o["band"] == "tile" else (zig(f, 0, top, rw, top + b, col), zig(g, 0, top, lw, top + b, dark(col, .78)))
            dw, dh = .62 * k, min(1.22 * k, hh * .62); dh = dh if rows == 1 or h > 2.4 else hh * .5
            door(f, dx, hh, dw, dh, o["door"], o.get("frame"), col, k) if "door" in o else None; ww, wh = .40 * k, .56 * k
            if o.get("win"):
                clear = dw * .5 + (.30 * k if o.get("frame") else .1 * k) + ww * .75
                if "door" not in o: clear = -1
                for i in range(int(r / .95) + 1):
                    x = rw * (i + .5) / (int(r / .95) + 1)
                    if abs(x - dx) > clear: window(f, x, hh - .52 * k, ww, wh, o["win"], col)
                    if rows == 2 and hh > 2.2 * k: window(f, x, hh - 1.72 * k + (0 if hh > 2.55 * k else .10 * k), ww * .92, wh * .82, o["win"], col)
                for x in ([.5] if lw < 1.1 * k else [.3, .72]):
                    window(g, lw * x, hh - .60 * k, ww * .8, wh * .9, "slit", dark(col, .78))
                    if rows == 2 and hh > 2.2 * k: window(g, lw * x, hh - 1.70 * k, ww * .8, wh * .82, "slit", dark(col, .78))
            if o.get("bal"):  # a wooden bay window, high over the street
                x = rw * (.76 if o.get("dp", .45) < .5 else .27); y = hh - 1.30 * k; bw, bh_ = .50 * k, .86 * k; f.polygon([(x - bw, y), (x + bw, y), (x + bw - 40, y + 60), (x - bw + 40, y + 60)], fill=(84, 52, 32), outline=INK, width=5); f.rectangle((x - bw, y - bh_, x + bw, y), fill=(150, 98, 54), outline=INK, width=6)
                for i in range(3): window(f, x + (i - 1) * bw * .62, y - .12 * k, .24 * k, .52 * k, "glass", (190, 134, 80))
                f.polygon([(x - bw - 26, y - bh_ + 12), (x + bw + 26, y - bh_ + 12), (x + bw - 10, y - bh_ - 44), (x - bw + 10, y - bh_ - 44)], fill=(122, 74, 42), outline=INK, width=6); f.rectangle((x - bw - 30, y + 60, x + bw, y + 78), fill=dark(col, .78))
            X, Y = (l + .1) * k, (TH - .06) * k; box(im, X, Y, lw, rw, hh, F, S_); d = ImageDraw.Draw(im); at = lambda u, v, z=0: (X + u * rw - v * lw, Y - hh - u * SR * rw - v * SL * lw - z * k)
            roof = [at(0, 0), at(1, 0), at(1, 1), at(0, 1)]; d.polygon(roof, fill=dark(col, .88)); inn = [at(.05, .10), at(.95, .10), at(.95, .92), at(.05, .92)]
            if o["roof"] == "vault": vaultroof(im, X, Y - hh, lw, rw, dark(col, 1.04))
            else:
                d.polygon(roof, fill=dark(col, 1.10), outline=INK, width=7); d.polygon(inn, fill=dark(col, .80)); d.polygon([at(.05, .92), at(.95, .92), at(.95, .80), at(.05, .80)], fill=dark(col, .62)); d.line(inn + inn[:1], fill=dark(col, .55), width=5)
            if o["roof"] == "step":  # a parapet cut in steps, along the front and the side
                for n, a, b in ((max(3, int(r / .5)), (0, 0), (1, 0)), (max(2, int(l / .5)), (0, 1), (0, 0))):
                    for i in range(n):
                        t0, t1 = (i + .12) / n, (i + .88) / n; m = (t0 + t1) / 2; P = lambda t, z: at(a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t, z); lit = 1.06 if b[0] else .80
                        d.polygon([P(t0, -.02), P(t0, .10), P(m - .1 / n, .10), P(m - .1 / n, .20), P(m + .1 / n, .20), P(m + .1 / n, .10), P(t1, .10), P(t1, -.02)], fill=dark(col, lit), outline=INK, width=5)
            tws = sorted(o.get("tw", []), key=lambda t: -t[1])
            for i, (u, v, z) in enumerate(tws):
                if v >= .5: tower(im, *at(u, v * .75), k, z, dark(col, 1.02), seed + 7 + i)
            if o["roof"] == "dome":
                x, y = at(.5, .5); R = min(w * .27, 1.35) * k; hd = R * (.86 if o["cap"] != MUD else .74); q = ImageDraw.Draw(im); q.ellipse((x - R * 1.1, y - R * .10, x + R * 1.1, y + R * .30), fill=dark(col, .66)); shade(im, (x - R - 6, y - .14 * k, x + R + 6, y + R * .24), dark(col, 1.0), lambda m: (m.rectangle((x - R, y - .10 * k, x + R, y + .02 * k), fill=255), m.ellipse((x - R, y - R * .16, x + R, y + R * .20), fill=255)))
                ball(im, x, y - .06 * k, R * .96, hd, o["cap"], tile=o["cap"] in (TURQ, BLUE, GREEN), rib=5); finial(ImageDraw.Draw(im), x, y - .06 * k - hd + 6, .3 * k)
            if o["roof"] == "domes":
                n = 3 if w > 4 else 2
                for v in (.70, .28):
                    for i in range(n - 1, -1, -1): x, y = at((i + .5) / n, v); R = r / n * .43 * k; ball(im, x, y + R * .1, R, R * .78, o["cap"], tile=o["cap"] == TURQ, rib=3); q = ImageDraw.Draw(im); q.ellipse((x - 9, y - R * .72 - 6, x + 9, y - R * .72 + 8), fill=INK)
            if o["roof"] == "stars":
                x, y = at(.5, .5); R = w * .30 * k; ball(im, x, y, R, R * .56, dark(col, 1.04)); q = ImageDraw.Draw(im)
                for a, b in ((-.55, .22), (-.2, .3), (.2, .3), (.55, .22), (-.36, .42), (0, .5), (.36, .42)): q.ellipse((x + a * R - 24, y - b * R - 18, x + a * R + 24, y - b * R + 18), fill=(120, 206, 206), outline=INK, width=6); q.ellipse((x + a * R - 12, y - b * R - 12, x + a * R, y - b * R - 3), fill=(236, 250, 246))
                for u, v in ((.1, .2), (.9, .8), (.9, .15)): X2, Y2 = at(u, v); ball(im, X2, Y2, .3 * k, .22 * k, dark(col, 1.0))
            q = ImageDraw.Draw(im)
            if o.get("awn"):  # a striped awning over the door
                u0, u1 = o.get("dp", .45) - .27, o.get("dp", .45) + .27; z = -h + dh / k + .30; a = at(u0, 0, z), at(u1, 0, z); b = (a[1][0] - .22 * k, a[1][1] + .56 * k), (a[0][0] - .22 * k, a[0][1] + .56 * k); n = 8
                for i in range(n):
                    t, s = i / n, (i + 1) / n; L = lambda p, q_, f: (p[0] + (q_[0] - p[0]) * f, p[1] + (q_[1] - p[1]) * f); c = o["awn"] if i % 2 == 0 else (246, 234, 206)
                    q.polygon([L(*a, t), L(*a, s), L(b[1], b[0], s), L(b[1], b[0], t)], fill=c); e0, e1 = L(b[1], b[0], t), L(b[1], b[0], s); q.pieslice((e0[0], (e0[1] + e1[1]) / 2 - 22, e1[0], (e0[1] + e1[1]) / 2 + 26), 0, 180, fill=dark(c, .88))
                q.line([*a, *b, a[0]], fill=INK, width=6)
            for i, (u, v, z) in enumerate(tws):
                if v < .5: tower(im, *at(u, v), k, z, dark(col, 1.02), seed + 7 + i)
            for t, s in ((.06, 1), (.94, .9)):  # a pot plant or two by the wall
                if abs(t - o.get("dp", .45)) * r > .75 and (seed + int(t * 10)) % 3:
                    x, y = X + t * rw, Y - t * SR * rw + 4; q.polygon([(x - 30, y - 52), (x + 30, y - 52), (x + 22, y), (x - 22, y)], fill=(178, 92, 58), outline=INK, width=5)
                    for j in range(9): a = -2.8 + j * .31; q.line((x, y - 50, x + math.cos(a) * 52, y - 60 + math.sin(a) * 62), fill=(74, 130, 70) if j % 2 else (106, 160, 84), width=11)
        return TW, TH, fn
    for i, (name, o) in enumerate({**H, **FILL}.items()): A.MADE["sm-" + name] = house(o, 11 + i * 13)

    def cyl(im, cx, y, R, h, flat, light=1.0):  # wraps a flat wall round a round tower
        a = np.asarray(flat).astype(np.float32); fh, fw = a.shape[:2]; R, h = int(R), int(h); xs = np.arange(-R, R); u = (np.arcsin(np.clip(xs / R, -1, 1)) / math.pi + .5) * (fw - 1); drop = (np.sqrt(np.clip(1 - (xs / R) ** 2, 0, 1)) * R * .20).astype(int); mx = int(R * .20) + 1
        out = np.zeros((h + mx, 2 * R, 4), np.float32); col = a[:, u.astype(int)]; li = np.clip(1.10 - .36 * ((xs / R + .35) ** 2) - .14 * (xs / R), .45, 1.12) * light
        col = np.asarray(Image.fromarray(np.clip(col, 0, 255).astype(np.uint8)).resize((2 * R, h))).astype(np.float32); col[..., :3] *= li[None, :, None]
        for i in range(2 * R): out[drop[i]:drop[i] + h, i] = col[:, i]
        q = Image.fromarray(np.clip(out, 0, 255).astype(np.uint8), "RGBA"); ink = q.getchannel("A").filter(ImageFilter.MaxFilter(9)); p = (int(cx - R), int(y - h)); im.paste(INK, p, ink); im.alpha_composite(q, p)
    def lid(d, cx, y, R, col): d.ellipse((cx - R, y - R * .20, cx + R, y + R * .20), fill=dark(col, .72), outline=INK, width=7); d.ellipse((cx - R * .9, y - R * .16, cx + R * .9, y + R * .17), fill=dark(col, .9))
    def sphere(im, x, y, R, k):  # an armillary sphere: brass rings for the sky's circles
        q = ImageDraw.Draw(im); ring = lambda rx, ry, a: [(x + rx * math.cos(t / 30 * math.pi) * math.cos(a) - ry * math.sin(t / 30 * math.pi) * math.sin(a), y + rx * math.cos(t / 30 * math.pi) * math.sin(a) + ry * math.sin(t / 30 * math.pi) * math.cos(a)) for t in range(62)]
        for rx, ry, a in ((R, R, 0), (R, R * .26, -.4), (R * .28, R, -.4), (R * .92, R * .22, .25), (R * .80, R * .20, -.4)): q.line(ring(rx, ry, a), fill=INK, width=20); q.line(ring(rx, ry, a), fill=(226, 176, 74), width=11)
        q.line((x - R * .45, y + R * 1.02, x + R * .45, y - R * 1.02), fill=(150, 104, 44), width=9); q.ellipse((x - R * .16, y - R * .16, x + R * .16, y + R * .16), fill=(60, 124, 178), outline=INK, width=6)

    @T(7.4, 8.4)
    def sm_observatory(im, d, k, _="1"):  # a great round tower, tiled and arched, with the sky's rings on its roof
        cx = 3.7 * k; col = WHITE
        for R, y, h, n in ((3.55, 7.6, 1.0, 0), (3.2, 6.8, 3.1, 9), (2.5, 3.9, 1.7, 7)):
            W, h_ = int(R * k * math.pi), int(h * k); F = plaster(W, h_, col if n else SAND, int(R * 10)); f = ImageDraw.Draw(F)
            if n:
                tiles(f, 0, .06 * k, W, .40 * k, .34 * k); tiles(f, 0, h_ - .26 * k, W, h_ - .04 * k, .22 * k); s = W / n
                for i in range(n):
                    c = (i + .5) * s; big = i == n // 2 and h > 3; aw, ah = (s * .62, h_ - .66 * k); f.rectangle((c - s * .42, .5 * k, c + s * .42, h_ - .26 * k if not big else h_), fill=(48, 92, 152), outline=INK, width=6); f.polygon(archpts(c, h_ - (.26 * k if not big else 0), aw, ah), fill=dark(HONEY, .78), outline=INK, width=6); f.polygon(archpts(c, h_ - (.26 * k if not big else 0), aw * .72, ah * .8), fill=(74, 50, 40))
                    if big: door(f, c, h_, .74 * k, 1.35 * k, BLUE, None, col, k)
                    else: window(f, c, h_ - .70 * k, .34 * k, .6 * k, "glass", col)
            cyl(im, cx, y * k, R * k, h_, F); lid(ImageDraw.Draw(im), cx, (y - h) * k, R * k, col)
        q = ImageDraw.Draw(im)
        for i in range(-3, 4): X = cx + math.sin(i * .42) * 3.0 * k; q.line((X, 3.7 * k + .52 * k * math.cos(i * .42), X, 3.3 * k + .52 * k * math.cos(i * .42)), fill=INK, width=12)
        sphere(im, cx, 1.25 * k, 1.0 * k, k); q.rectangle((cx - .1 * k, 2.2 * k, cx + .1 * k, 2.42 * k), fill=(150, 104, 44), outline=INK, width=5)
        for j, w in enumerate((1.5, 1.8, 2.1)): q.polygon([(cx - w / 2 * k, (7.55 + j * .24) * k), (cx + w / 2 * k, (7.55 + j * .24) * k), (cx + (w / 2 + .1) * k, (7.79 + j * .24) * k), (cx - (w / 2 + .1) * k, (7.79 + j * .24) * k)], fill=dark(SAND, 1 - j * .04), outline=INK, width=5)

    @T(10.4, 5.2)
    def sm_caravanserai(im, d, k, _="1"):  # a long inn round a courtyard: a row of arches and a tall tiled gate
        HONEY, OCHRE = ((226, 178, 142), (204, 142, 102)) if _ == "rose" else ((232, 194, 130), (222, 178, 112))
        F = plaster(10 * k, 2.7 * k, HONEY, 5); f = ImageDraw.Draw(F); h_ = 2.7 * k; d.polygon([(.2 * k, 2.4 * k), (1.0 * k, .95 * k), (9.4 * k, .95 * k), (10.2 * k, 2.4 * k)], fill=dark(HONEY, 1.1), outline=INK, width=7); d.polygon([(1.3 * k, 2.2 * k), (1.75 * k, 1.35 * k), (8.65 * k, 1.35 * k), (9.1 * k, 2.2 * k)], fill=dark(HONEY, .58), outline=INK, width=5)
        for i in range(8): x = (.62 + i * 1.25) * k; ball(im, x + .2 * k, 1.75 * k - (.0) * k, .46 * k, .34 * k, dark(HONEY, 1.0), rib=2) if i not in (3, 4) else None
        zig(f, 0, .08 * k, 10 * k, .34 * k, HONEY)
        for i in range(8):
            if i in (3, 4): continue
            x = (.65 + i * 1.243) * k; f.rectangle((x - .5 * k, .5 * k, x + .5 * k, h_), fill=dark(HONEY, .88), outline=dark(HONEY, .6), width=5); f.polygon(archpts(x, h_, .8 * k, 1.95 * k), fill=INK); f.polygon(archpts(x, h_, .74 * k, 1.88 * k), fill=(96, 64, 44)); window(f, x, h_ - 1.15 * k, .3 * k, .42 * k, "glass", HONEY); f.rectangle((x - .37 * k, h_ - .5 * k, x + .37 * k, h_ - .42 * k), fill=(150, 98, 56)); f.rectangle((x - .3 * k, h_ - .8 * k, x + .02 * k, h_ - .5 * k), fill=A.CLOTH[i % 7], outline=INK, width=4)
        im.alpha_composite(F, (int(.2 * k), int(2.4 * k))); q = ImageDraw.Draw(im); q.rectangle((.2 * k, 2.4 * k, 10.2 * k, 5.1 * k), outline=INK, width=8)
        G_ = plaster(3.0 * k, 3.9 * k, OCHRE, 8); g = ImageDraw.Draw(G_); tiles(g, .06 * k, .08 * k, 2.94 * k, 3.9 * k, .32 * k); g.rectangle((.42 * k, .46 * k, 2.58 * k, 3.9 * k), fill=(44, 92, 150), outline=INK, width=6); g.polygon(archpts(1.5 * k, 3.9 * k, 1.9 * k, 3.2 * k), fill=dark(HONEY, .74), outline=INK, width=7); g.polygon(archpts(1.5 * k, 3.9 * k, 1.5 * k, 2.6 * k), fill=(70, 46, 36)); door(g, 1.5 * k, 3.9 * k, 1.1 * k, 1.8 * k, WOOD, None, HONEY, k)
        im.alpha_composite(G_, (int(3.7 * k), int(1.2 * k))); q.rectangle((3.7 * k, 1.2 * k, 6.7 * k, 5.1 * k), outline=INK, width=8); [finial(q, x * k, 1.2 * k, .34 * k) for x in (3.85, 6.55)]

    def arcade(n):  # a row of open shops under arches, with a roof of little domes: what fills a street between its houses
        def fn(im, d, k, seed="1"):
            sd = int(seed); r = np.random.default_rng(sd); col = (OCHRE, HONEY, SAND, CREAM, CLAY)[sd % 5]; W = n * k; top = 1.55 * k; bot = 3.78 * k
            d.polygon([(.05 * k, top), (.30 * k, .55 * k), (W - .30 * k, .55 * k), (W - .05 * k, top)], fill=dark(col, 1.0), outline=INK, width=6)
            for z, sc in ((.92, .78), (1.42, 1.0)):
                for i in range(n): ball(im, (i + .5) * k + (0 if sc == 1 else .02 * k), z * k, .40 * k * sc, .40 * k * sc, dark(col, 1.03), rib=3); q = ImageDraw.Draw(im); q.ellipse(((i + .5) * k - 9, (z - .39 * sc) * k - 7, (i + .5) * k + 9, (z - .39 * sc) * k + 5), fill=INK)
            F = plaster(W - .06 * k, bot - top, col, sd + 90); f = ImageDraw.Draw(F); w, h_ = F.size; (tiles(f, 0, .06 * k, w, .26 * k, .2 * k) if sd % 3 == 0 else zig(f, 0, .06 * k, w, .28 * k, col))
            for i in range(n):
                x = (i + .5) * w / n; f.polygon(archpts(x, h_, .84 * k, 1.84 * k), fill=INK); f.polygon(archpts(x, h_, .78 * k, 1.77 * k), fill=(74, 48, 36)); c = A.CLOTH[(sd * 2 + i * 3) % 7]; g = (sd + i * 2) % 5; y = h_ - .62 * k
                f.ellipse((x - .11 * k, y - .92 * k, x + .11 * k, y - .66 * k), fill=(255, 206, 104)); f.rectangle((x - .36 * k, y, x + .36 * k, h_ - .06 * k), fill=(140, 92, 54), outline=INK, width=5); f.polygon([(x - .36 * k, y), (x + .36 * k, y), (x + .36 * k, y + .30 * k), (x, y + .42 * k), (x - .36 * k, y + .30 * k)], fill=c, outline=INK, width=4)
                if g == 0: [f.polygon([(x + (j - 1) * .23 * k - 32, y), (x + (j - 1) * .23 * k + 32, y), (x + (j - 1) * .23 * k, y - .26 * k)], fill=q_, outline=INK, width=4) for j, q_ in enumerate(((226, 172, 44), (190, 60, 38), (120, 138, 62)))]                    # spices
                elif g == 1: [f.rounded_rectangle((x - .30 * k, y - (j + 1) * .11 * k, x + .30 * k, y - j * .11 * k), 12, fill=A.CLOTH[(sd + j + i) % 7], outline=INK, width=4) for j in range(4)]                                                                         # folded cloth
                elif g == 2: [f.ellipse((x + dx * k - .10 * k, y - dy * k - .10 * k, x + dx * k + .10 * k, y - dy * k + .10 * k), fill=q_, outline=INK, width=4) for dx, dy, q_ in ((-.22, .10, (226, 126, 50)), (0, .10, (206, 54, 44)), (.22, .10, (226, 126, 50)), (-.11, .27, (206, 54, 44)), (.11, .27, (232, 178, 58)))]  # fruit
                elif g == 3: [(f.ellipse((x + dx * k - .10 * k, y - .24 * k, x + dx * k + .10 * k, y), fill=q_, outline=INK, width=4), f.rectangle((x + dx * k - 9, y - .40 * k, x + dx * k + 9, y - .20 * k), fill=q_, outline=INK, width=3)) for dx, q_ in ((-.23, (208, 116, 62)), (0, (54, 160, 168)), (.23, (230, 180, 80)))]  # jugs
                else: [f.ellipse((x + dx * k - .13 * k, y - .30 * k, x + dx * k + .13 * k, y - .04 * k), fill=q_, outline=INK, width=4) for dx, q_ in ((-.2, (230, 180, 80)), (.12, (208, 116, 62)))]                                                                          # brass trays
            im.alpha_composite(F, (int(.03 * k), int(top))); q = ImageDraw.Draw(im); q.rectangle((.03 * k, top, W - .03 * k, bot), outline=INK, width=7)
        return n, 3.82, fn
    for n in (3, 4, 5): A.MADE[f"sm-arcade{n}"] = arcade(n)

    @T(2.7, 5.0)
    def sm_round(im, d, k, _="1"):  # a round tower of the city wall
        F = plaster(1.15 * k * math.pi, 3.7 * k, HONEY, 3); f = ImageDraw.Draw(F); W, hh = F.size; zig(f, 0, .55 * k, W, .85 * k, HONEY); [window(f, W * x, 2.0 * k, .4 * k, .6 * k, "slit", HONEY) for x in (.3, .5, .7)]; [f.line((0, y * k, W, y * k), fill=dark(HONEY, .78), width=4) for y in (1.3, 2.4, 3.0)]
        cyl(im, 1.35 * k, 4.65 * k, 1.15 * k, 3.7 * k, F); lid(ImageDraw.Draw(im), 1.35 * k, .95 * k, 1.15 * k, HONEY); q = ImageDraw.Draw(im)
        for i in range(-3, 4): x = 1.35 * k + math.sin(i * .48) * 1.08 * k; y = .95 * k + math.cos(i * .48) * .23 * k; s = .13 * k * math.cos(i * .40); q.polygon([(x - s, y + 9), (x - s, y - .28 * k), (x, y - .42 * k), (x + s, y - .28 * k), (x + s, y + 9)], fill=dark(HONEY, 1.1 - .06 * i), outline=INK, width=5)

    @T(4, 1.9)
    def sm_wall(im, d, k, _="1"):  # a length of the city wall
        F = plaster(4 * k, 1.5 * k, HONEY, int(_)); f = ImageDraw.Draw(F); [f.line((0, y * k, 4 * k, y * k), fill=dark(HONEY, .84), width=4) for y in (.35, .75, 1.15)]; zig(f, 0, .10 * k, 4 * k, .30 * k, HONEY); im.alpha_composite(F, (0, int(.4 * k))); q = ImageDraw.Draw(im); q.line((0, .4 * k, 4 * k, .4 * k), fill=INK, width=6); q.line((0, 1.89 * k, 4 * k, 1.89 * k), fill=INK, width=6)
        for i in range(8): x = (.25 + i * .5) * k; q.polygon([(x - .17 * k, .42 * k), (x - .17 * k, .18 * k), (x, .04 * k), (x + .17 * k, .18 * k), (x + .17 * k, .42 * k)], fill=dark(HONEY, 1.06), outline=INK, width=5)

    @T(5, 3.0)
    def sm_arch(im, d, k, name="turq"):  # a gate across a street: hung overhead, with the name of where it leads
        col = WHITE if name.startswith("white") else OCHRE; name = name.partition("=")[2]; H_ = 2.9 * k
        F = plaster(5 * k, H_, col, 4); m = Image.new("L", F.size, 255); q = ImageDraw.Draw(m); q.polygon(archpts(2.5 * k, H_ + 4, 3.9 * k, 1.95 * k, 1.5 * k), fill=0); f = ImageDraw.Draw(F); tiles(f, .06 * k, .12 * k, 4.94 * k, .44 * k, .32 * k)
        under = plaster(5 * k, H_, dark(col, .62), 5); mu = Image.new("L", F.size, 0); q = ImageDraw.Draw(mu); q.polygon(archpts(2.5 * k, H_ + 4, 3.9 * k, 1.95 * k, 1.5 * k), fill=255); q.polygon(archpts(2.68 * k, H_ + 4, 3.8 * k, 1.80 * k, 1.42 * k), fill=0); under.putalpha(mu)  # how thick the wall is, seen under the arch
        f.line(archpts(2.5 * k, H_ + 4, 4.0 * k, 2.02 * k, 1.55 * k), fill=(48, 150, 158), width=24); F.putalpha(m); im.alpha_composite(under); im.alpha_composite(F); q = ImageDraw.Draw(im); q.line(archpts(2.5 * k, H_ + 4, 3.9 * k, 1.95 * k, 1.5 * k), fill=INK, width=8)
        q.line([(3, H_), (3, 3), (5 * k - 3, 3), (5 * k - 3, H_)], fill=INK, width=8)
        for x in (.0, 4.42): shade(im, (x * k, 2.55 * k, (x + .58) * k, 2.98 * k), dark(col, .92), lambda m_: m_.rectangle(((x + .02) * k, 2.62 * k, (x + .56) * k, 2.95 * k), fill=255), .75, 1.1)
        if name: R.plate(im, 2.5 * k, .74 * k, 3.1 * k, .46 * k, name.replace("_", " "))

    @T(6, 2.6)
    def sm_sail(im, d, k, col="c8503a"):  # a striped shade cloth slung across a lane
        c = A.rgbof(col); p = lambda u, v: ((.1 + u * 5.8) * k, (.15 + v * 2.1 + .32 * math.sin(u * math.pi) - .10 * math.sin(v * math.pi)) * k); n = 12
        for i in range(n): u0, u1 = i / n, (i + 1) / n; d.polygon([p(u0, v / 8) for v in range(9)] + [p(u1, v / 8) for v in range(8, -1, -1)], fill=(*(c if i % 2 else (246, 230, 196)), 150))
        for v in (0, 1): d.line([p(u / 20, v) for u in range(21)], fill=(*INK[:3], 230), width=7)
        for u in (0, 1): d.line([p(u, v / 8) for v in range(9)], fill=(*INK[:3], 230), width=7)
        for u, v in ((0, 0), (1, 0), (0, 1), (1, 1)): x, y = p(u, v); d.ellipse((x - 12, y - 12, x + 12, y + 12), fill=(150, 100, 58), outline=INK, width=4)

    @T(2.8, 3.5)
    def sm_palm(im, d, k, seed="1"):
        r = np.random.default_rng(int(seed)); x0, y0 = 1.4 * k, 3.4 * k; lean = r.uniform(-.25, .25); d.ellipse((x0 - .3 * k, y0 - .1 * k, x0 + .3 * k, y0 + .08 * k), fill=(120, 82, 46)); at = lambda t: (x0 + lean * k * t ** 1.6, y0 - 2.15 * k * t)
        for i in range(19): t = i / 19; x, y = at(t); w = (.17 - .07 * t) * k; d.polygon([(x - w, y), (x + w, y), (x + w * 1.22, y - .13 * k), (x - w * 1.22, y - .13 * k)], fill=((150, 106, 62), (134, 92, 52))[i % 2], outline=INK, width=4)
        cx, cy = at(1)
        for back in (1, 0):
            for i in range(11):
                a = -math.pi / 2 + (i - 5) * .52 + r.uniform(-.1, .1); L = r.uniform(1.0, 1.3) * k
                if back != (i % 2): continue
                pts = [(cx + math.cos(a) * L * t, cy + math.sin(a) * L * t * .75 + (t ** 2.1) * L * (.62 if abs(math.cos(a)) > .3 else .3)) for t in (j / 14 for j in range(15))]
                for j in range(1, 15):
                    (x, y), (u, v) = pts[j - 1], pts[j]; g = math.sin(j / 15 * math.pi) * .26 * k + 8; c = ((62, 124, 62), (84, 150, 74), (116, 176, 86))[(j + i + 1 - back) % 3] if not back else ((44, 98, 54), (56, 112, 58))[j % 2]
                    d.polygon([(x, y), (u, v), (u + g * .25, v + g), (x - 2, y + g * .4)], fill=c); d.polygon([(x, y), (u, v), (u - math.copysign(g * .3, -math.cos(a)), v - g * .45), (x, y - 5)], fill=c)
                d.line(pts, fill=(150, 170, 80), width=6)
        for i in range(12): x, y = cx + r.uniform(-.24, .24) * k, cy + r.uniform(.06, .4) * k; d.ellipse((x - 13, y - 15, x + 13, y + 15), fill=((196, 104, 40), (222, 142, 52))[i % 2], outline=INK, width=3)

    @T(1.1, 2.9)
    def sm_cypress(im, d, k, _="1"):
        r = np.random.default_rng(2); d.rectangle((.48 * k, 2.4 * k, .62 * k, 2.86 * k), fill=(112, 76, 46), outline=INK, width=4)
        for i in range(230): t = r.uniform(0, 1) ** .8; w = (.05 + .42 * math.sin(min(1, t * 1.25) * math.pi / 2) * (1 if t < .86 else .8)); x, y = .55 + r.uniform(-w, w), .1 + t * 2.45; s = .06 + .035 * t; g = int(r.integers(26)) + int((.55 - x) * 50); d.polygon([(x * k, (y - s * 2) * k), ((x + s) * k, (y + s) * k), ((x - s) * k, (y + s) * k)], fill=(44 + g, 96 + g, 62 + g // 2), outline=(26, 62, 44))

    @T(2.2, 2.4)
    def sm_pome(im, d, k, _="1"):  # a pomegranate tree
        r = np.random.default_rng(int(_)); d.line((1.1 * k, 2.3 * k, 1.05 * k, 1.3 * k), fill=INK, width=44); d.line((1.1 * k, 2.3 * k, 1.05 * k, 1.3 * k), fill=(134, 94, 58), width=32)
        for i in range(150): a, q = r.uniform(0, 6.3), r.uniform(0, 1) ** .5; x, y, s = 1.1 + math.cos(a) * q * .92, .95 + math.sin(a) * q * .72, r.uniform(.1, .16); g = int((1.4 - y) * 34) + int(r.integers(16)); d.ellipse(((x - s) * k, (y - s * .8) * k, (x + s) * k, (y + s * .8) * k), fill=(56 + g, 112 + g, 52 + g // 2), outline=(34, 72, 40), width=2)
        for i in range(11): a, q = i * 2.4, (i + 1) ** .5 / 3.7; x, y = 1.1 + math.cos(a) * q * .8, 1.0 + math.sin(a) * q * .62; d.ellipse((x * k - 25, y * k - 25, x * k + 25, y * k + 25), fill=(206, 54, 44), outline=INK, width=4); d.ellipse((x * k - 15, y * k - 16, x * k - 3, y * k - 5), fill=(244, 142, 110)); d.polygon([(x * k - 9, y * k + 22), (x * k + 9, y * k + 22), (x * k, y * k + 36)], fill=(206, 120, 50))

    @T(4.2, 2.4)
    def sm_pool(im, d, k, _="1"):  # a courtyard pool edged in blue tiles, brimming or nearly dry
        dry = _ == "dry"
        o, i = [(.5, .1), (3.7, .1), (4.15, 2.3), (.05, 2.3)], [(.82, .38), (3.38, .38), (3.72, 1.92), (.48, 1.92)]; s = lambda p: [(x * k, y * k) for x, y in p]; shade(im, (0, 0, 4.2 * k, 2.4 * k), (206, 190, 158), lambda m: m.polygon(s(o), fill=255), .85, 1.1); q = ImageDraw.Draw(im)
        for t in range(13): x = .62 + t * .245; [q.rectangle(((x + dx) * k, y * k, (x + dx + .16) * k, (y + .15) * k), fill=((38, 96, 160), (54, 164, 172))[t % 2]) for y, dx in ((.17, 0), (2.02, 0))]
        shade(im, (.4 * k, .3 * k, 3.8 * k, 2 * k), (196, 170, 132) if dry else (60, 158, 176), lambda m: m.polygon(s(i), fill=255), .72, 1.1 if dry else 1.3); q = ImageDraw.Draw(im); q.polygon(s([(.82, .38), (3.38, .38), (3.42, .56), (.78, .56)]), fill=(140, 116, 90) if dry else (34, 88, 130))
        if dry: q.rectangle((.8 * k, .56 * k, 3.4 * k, .64 * k), fill=(120, 150, 150)); shade(im, (1.1 * k, 1.1 * k, 3.1 * k, 1.8 * k), (92, 160, 172), lambda m: m.ellipse((1.2 * k, 1.2 * k, 3.0 * k, 1.74 * k), fill=255), .8, 1.2); R.cracks(ImageDraw.Draw(im), .7 * k, .8 * k, 3.5 * k, 1.8 * k, k); return
        [q.arc((x * k, y * k, (x + .7) * k, (y + .22) * k), 190, 350, fill=(196, 236, 234), width=6) for x, y in ((.9, .8), (2.2, 1.0), (1.4, 1.4), (2.7, 1.5))]

    @T(2.8, 3.0)
    def sm_fountain(im, d, k, _="1"):  # an eight-sided tiled fountain, playing or dry
        dry = _ == "dry"
        pts = lambda r, y, f: [((1.4 + r * math.cos(a * math.pi / 4 + math.pi / 8)) * k, (y + r * f * math.sin(a * math.pi / 4 + math.pi / 8)) * k) for a in range(8)]; shade(im, (0, 1.2 * k, 2.8 * k, 3 * k), (216, 200, 168), lambda m: (m.polygon(pts(1.36, 2.25, .5), fill=255), m.polygon(pts(1.36, 1.95, .5), fill=255), m.rectangle((.14 * k, 1.9 * k, 2.66 * k, 2.35 * k), fill=255)), .7, 1.12); q = ImageDraw.Draw(im); [q.rectangle(((.35 + i * .3) * k, 2.36 * k, (.55 + i * .3) * k, 2.6 * k), fill=((38, 96, 160), (54, 164, 172))[i % 2]) for i in range(7)]
        shade(im, (.1 * k, 1.3 * k, 2.7 * k, 2.6 * k), (186, 158, 122) if dry else (64, 164, 182), lambda m: m.polygon(pts(1.14, 1.92, .46), fill=255), .75, 1.1 if dry else 1.3); shade(im, (1.1 * k, .8 * k, 1.7 * k, 2 * k), (224, 212, 184), lambda m: (m.rectangle((1.28 * k, 1.0 * k, 1.52 * k, 1.95 * k), fill=255), m.ellipse((.85 * k, .82 * k, 1.95 * k, 1.16 * k), fill=255))); q = ImageDraw.Draw(im)
        if dry: R.cracks(q, .5 * k, 1.75 * k, 2.3 * k, 2.3 * k, k); q.ellipse((1.36 * k, 1.2 * k, 1.44 * k, 1.32 * k), fill=(120, 200, 216), outline=INK, width=3); return
        for a in range(-3, 4): q.line([((1.4 + a * .16 * t) * k, (.95 - .85 * math.sin(t * 2.4) * (1 - abs(a) * .12) + .35 * t * t) * k) for t in (j / 14 * 1.35 for j in range(15))], fill=(206, 240, 244), width=9)

    @T(3.4, 2.1)
    def sm_rack(im, d, k, seed="1"):  # carpets hung over a pole
        r = np.random.default_rng(int(seed))
        for x in (.12, 3.2): d.line((x * k, .1 * k, x * k, 2.05 * k), fill=INK, width=34); d.line((x * k, .1 * k, x * k, 2.05 * k), fill=(140, 94, 54), width=22)
        d.line((0, .2 * k, 3.4 * k, .2 * k), fill=INK, width=30); d.line((0, .2 * k, 3.4 * k, .2 * k), fill=(168, 118, 70), width=18)
        for i in range(2):
            x0, w, h = .3 + i * 1.46, 1.34, 1.6 + .12 * i; c, c2, c3 = (A.CLOTH[(int(seed) + i * 2 + j) % 7] for j in (0, 1, 3)); shade(im, (x0 * k - 6, .1 * k, (x0 + w) * k + 6, (h + .3) * k), c, lambda m: m.rectangle((x0 * k, .14 * k, (x0 + w) * k, (h + .2) * k), fill=255), .8, 1.1); q = ImageDraw.Draw(im); B = lambda a: ((x0 + a) * k, (.14 + a) * k, (x0 + w - a) * k, (h + .2 - a) * k)
            q.rectangle(B(.08), outline=(244, 226, 178), width=9); q.rectangle(B(.17), outline=c2, width=26); cx, cy = (x0 + w / 2) * k, (h / 2 + .17) * k
            for s, cc in ((.42, c2), (.32, (244, 226, 178)), (.22, c3), (.11, c2)): q.polygon([(cx + math.cos(a * math.pi / 8) * s * k * (1 if a % 2 == 0 else .78) * .82, cy + math.sin(a * math.pi / 8) * s * k * (1 if a % 2 == 0 else .78) * 1.25) for a in range(16)], fill=cc)
            for a, b in ((-1, -1), (1, -1), (-1, 1), (1, 1)): X, Y = cx + a * w * .30 * k, cy + b * h * .36 * k; q.polygon([(X, Y - 26), (X + 22, Y), (X, Y + 26), (X - 22, Y)], fill=(244, 214, 130))
            for f in range(14): X = (x0 + .04 + f * w / 14.3) * k; q.line((X, (h + .2) * k, X, (h + .3) * k), fill=(244, 230, 200), width=7)

    @T(2.4, 1.5)
    def sm_rolls(im, d, k, seed="0"):  # rolled-up carpets in a pile
        for x, y, c in ((.45, 1.15, 0), (1.15, 1.18, 2), (1.85, 1.15, 5), (.8, .72, 3), (1.5, .72, 1), (1.15, .32, 6)):
            c = A.CLOTH[(c + int(seed)) % 7]; shade(im, ((x - .4) * k, (y - .32) * k, (x + .4) * k, (y + .34) * k), c, lambda m: m.ellipse(((x - .33) * k, (y - .28) * k, (x + .33) * k, (y + .28) * k), fill=255)); q = ImageDraw.Draw(im); [q.arc(((x - s) * k, (y - s * .85) * k, (x + s) * k, (y + s * .85) * k), 20, 330, fill=(246, 228, 184) if i % 2 == 0 else dark(c, .6), width=9) for i, s in enumerate((.25, .17, .09))]

    @T(2.6, 1.9)
    def sm_copper(im, d, k, _="1"):  # trays, pots and long-necked jugs of beaten copper
        cu, br = (208, 116, 62), (230, 180, 80); shade(im, (0, 1.05 * k, 2.6 * k, 1.9 * k), (142, 96, 58), lambda m: (m.rectangle((.05 * k, 1.12 * k, 2.55 * k, 1.36 * k), fill=255), m.rectangle((.15 * k, 1.3 * k, .3 * k, 1.86 * k), fill=255), m.rectangle((2.3 * k, 1.3 * k, 2.45 * k, 1.86 * k), fill=255)))
        for x, y, r, c in ((.55, .62, .48, cu), (1.95, .58, .42, br)): shade(im, ((x - r) * k, (y - r) * k, (x + r) * k, (y + r) * k), c, lambda m: m.ellipse(((x - r) * k, (y - r) * k, (x + r) * k, (y + r) * k), fill=255), .7, 1.35); q = ImageDraw.Draw(im); [q.ellipse(((x - r * s) * k, (y - r * s) * k, (x + r * s) * k, (y + r * s) * k), outline=dark(c, .62), width=6) for s in (.8, .5)]; [q.line((x * k, y * k, (x + r * .48 * math.cos(a)) * k, (y + r * .48 * math.sin(a)) * k), fill=dark(c, .62), width=5) for a in (i * math.pi / 4 for i in range(8))]
        for x, h, c in ((1.1, .95, br), (1.5, .62, cu), (.25, .5, br), (2.35, .7, cu)): b = 1.16; shade(im, ((x - .24) * k, (b - h - .1) * k, (x + .3) * k, (b + .02) * k), c, lambda m: (m.ellipse(((x - .2) * k, (b - h * .55) * k, (x + .2) * k, b * k), fill=255), m.polygon([((x - .07) * k, (b - h * .4) * k), ((x + .07) * k, (b - h * .4) * k), ((x + .05) * k, (b - h) * k), ((x - .05) * k, (b - h) * k)], fill=255), m.ellipse(((x - .08) * k, (b - h - .06) * k, (x + .08) * k, (b - h + .06) * k), fill=255)), .62, 1.4); ImageDraw.Draw(im).arc(((x + .06) * k, (b - h * .8) * k, (x + .3) * k, (b - h * .2) * k), 270, 90, fill=dark(c, .7), width=11)

    @T(2.6, 1.8)
    def sm_jars(im, d, k, _="1"):  # tall clay water jars on a stand
        for x, y, s in ((.55, 1.3, 1.0), (1.35, 1.24, 1.1), (2.1, 1.32, .95)):
            shade(im, ((x - .42) * k, (y - .95 * s) * k, (x + .42) * k, (y + .4) * k), (196, 124, 82), lambda m: (m.ellipse(((x - .36 * s) * k, (y - .62 * s) * k, (x + .36 * s) * k, (y + .34) * k), fill=255), m.rectangle(((x - .15 * s) * k, (y - .86 * s) * k, (x + .15 * s) * k, (y - .4 * s) * k), fill=255), m.ellipse(((x - .21 * s) * k, (y - .95 * s) * k, (x + .21 * s) * k, (y - .78 * s) * k), fill=255)), .58, 1.28); q = ImageDraw.Draw(im); q.arc(((x - .36 * s) * k, (y - .5 * s) * k, (x + .36 * s) * k, (y - .1 * s) * k), 15, 165, fill=(238, 214, 170), width=9); q.ellipse(((x - .15 * s) * k, (y - .92 * s) * k, (x + .15 * s) * k, (y - .82 * s) * k), fill=(110, 200, 222) if _ == "full" else (74, 46, 34)); [q.line(((x + .1 * s) * k, (y - .86 * s) * k, (x + .2 * s) * k, (y - .4 * s) * k), fill=(130, 210, 230), width=10)] if _ == "full" else None

    @T(2.8, 1.7)
    def sm_seat(im, d, k, col="1"):  # a wooden day-bed with a rug, cushions and tea
        wood = (156, 104, 60); [shade(im, (x * k - 4, .9 * k, (x + .18) * k, 1.68 * k), wood, lambda m: m.rectangle((x * k, .9 * k, (x + .14) * k, 1.64 * k), fill=255)) for x in (.1, 2.55)]; c = A.CLOTH[int(col)]; shade(im, (0, .3 * k, 2.8 * k, 1.4 * k), c, lambda m: m.polygon([(.3 * k, .45 * k), (2.5 * k, .45 * k), (2.75 * k, 1.12 * k), (.05 * k, 1.12 * k)], fill=255), .82, 1.12); q = ImageDraw.Draw(im); q.polygon([(.42 * k, .55 * k), (2.38 * k, .55 * k), (2.55 * k, 1.02 * k), (.25 * k, 1.02 * k)], outline=(246, 228, 184), width=9); [q.polygon([(x * k, .66 * k), ((x + .14) * k, .8 * k), (x * k, .94 * k), ((x - .14) * k, .8 * k)], fill=(246, 214, 130)) for x in (.75, 1.4, 2.05)]
        shade(im, (0, 1.05 * k, 2.8 * k, 1.36 * k), wood, lambda m: m.rectangle((.05 * k, 1.12 * k, 2.75 * k, 1.3 * k), fill=255)); [shade(im, (x * k - 6, .12 * k, (x + .62) * k, .62 * k), A.CLOTH[(int(col) + j) % 7], lambda m: m.rounded_rectangle((x * k, .16 * k, (x + .56) * k, .58 * k), 40, fill=255)) for x, j in ((.4, 2), (1.1, 3), (1.8, 5))]; shade(im, (1.2 * k, .62 * k, 1.75 * k, .95 * k), (228, 178, 82), lambda m: m.ellipse((1.24 * k, .68 * k, 1.7 * k, .9 * k), fill=255)); q = ImageDraw.Draw(im); [q.rectangle((x * k, .64 * k, (x + .08) * k, .78 * k), fill=(196, 92, 44), outline=INK, width=3) for x in (1.34, 1.52)]

    @T(1, 2.1)
    def sm_lamp(im, d, k, _="1"):  # a brass lantern full of star-shaped holes, on a post
        d.rectangle((.45 * k, .7 * k, .55 * k, 2.05 * k), fill=(128, 88, 54), outline=INK, width=4); g = Image.new("RGBA", im.size, (255, 206, 104, 0)); ImageDraw.Draw(g).ellipse((0, .05 * k, k, 1.1 * k), fill=(255, 206, 104, 80)); im.alpha_composite(g.filter(ImageFilter.GaussianBlur(k * .07))); br = (222, 168, 68)
        shade(im, (.2 * k, .1 * k, .8 * k, .95 * k), br, lambda m: (m.polygon([(.28 * k, .36 * k), (.72 * k, .36 * k), (.78 * k, .6 * k), (.66 * k, .86 * k), (.34 * k, .86 * k), (.22 * k, .6 * k)], fill=255), m.polygon([(.5 * k, .06 * k), (.74 * k, .36 * k), (.26 * k, .36 * k)], fill=255)), .65, 1.3); q = ImageDraw.Draw(im)
        for x, y, s in ((.38, .56, .07), (.62, .56, .07), (.5, .72, .06), (.5, .46, .05)): q.polygon([((x + math.cos(a * math.pi / 5 - math.pi / 2) * (s if a % 2 == 0 else s * .45)) * k, (y + math.sin(a * math.pi / 5 - math.pi / 2) * (s if a % 2 == 0 else s * .45)) * k) for a in range(10)], fill=(255, 244, 180))

    @T(5.6, 3.2)
    def sm_sundial(im, d, k, _="1"):  # the great sundial: a stone floor of hours, and a wedge whose shadow walks round it
        st = (222, 208, 176); shade(im, (0, .5 * k, 5.6 * k, 3.2 * k), dark(st, .84), lambda m: m.ellipse((.05 * k, .72 * k, 5.55 * k, 3.15 * k), fill=255)); shade(im, (0, .4 * k, 5.6 * k, 3 * k), st, lambda m: m.ellipse((.05 * k, .55 * k, 5.55 * k, 2.98 * k), fill=255), .9, 1.08); q = ImageDraw.Draw(im); cx, cy = 2.8 * k, 1.9 * k
        for a, b in ((2.5, 1.10), (2.1, .92)): q.ellipse((cx - a * k, cy - .13 * k - b * k, cx + a * k, cy - .13 * k + b * k), outline=(44, 98, 158), width=14)
        for i in range(13): a = math.pi + i * math.pi / 12; q.line((cx + math.cos(a) * .9 * k, cy - .1 * k + math.sin(a) * .4 * k, cx + math.cos(a) * 2.1 * k, cy - .13 * k + math.sin(a) * .92 * k), fill=(150, 124, 90), width=8); X, Y = cx + math.cos(a) * 2.3 * k, cy - .13 * k + math.sin(a) * 1.01 * k; q.ellipse((X - 24, Y - 16, X + 24, Y + 16), fill=(232, 178, 70), outline=INK, width=4)
        q.polygon({"east": [(cx, cy + .5 * k), (cx + 1.9 * k, cy - .1 * k), (cx + .1 * k, cy - .4 * k)], "west": [(cx, cy + .5 * k), (cx - 1.9 * k, cy - .1 * k), (cx - .1 * k, cy - .4 * k)], "north": [(cx - .3 * k, cy - .3 * k), (cx + .3 * k, cy - .3 * k), (cx + .16 * k, cy - .95 * k), (cx - .16 * k, cy - .95 * k)]}[_ if _ != "1" else "west"], fill=(58, 48, 74, 175)); shade(im, (cx - .3 * k, 0, cx + .4 * k, cy + .8 * k), (238, 226, 198), lambda m: m.polygon([(cx - .06 * k, cy + .7 * k), (cx + .1 * k, cy + .7 * k), (cx + .1 * k, .1 * k), (cx - .06 * k, .16 * k)], fill=255), .7, 1.1); shade(im, (cx - .1 * k, 0, cx + .5 * k, cy + .8 * k), (190, 166, 126), lambda m: m.polygon([(cx + .1 * k, .1 * k), (cx + .34 * k, cy - .3 * k), (cx + .1 * k, cy + .7 * k)], fill=255), .8, 1.05)

    @T(2.2, 2.8)
    def sm_rings(im, d, k, _="1"):  # an armillary sphere on a stone foot
        shade(im, (.4 * k, 1.8 * k, 1.8 * k, 2.8 * k), (220, 204, 172), lambda m: (m.polygon([(.85 * k, 1.9 * k), (1.35 * k, 1.9 * k), (1.5 * k, 2.45 * k), (.7 * k, 2.45 * k)], fill=255), m.rectangle((.5 * k, 2.42 * k, 1.7 * k, 2.72 * k), fill=255))); sphere(im, 1.1 * k, 1.05 * k, .9 * k, k)

    @T(3.6, 1.9)
    def sm_paper(im, d, k, _="1"):  # sheets of new paper hung up to dry
        for x in (.1, 3.45): d.line((x * k, .05 * k, x * k, 1.85 * k), fill=INK, width=26); d.line((x * k, .05 * k, x * k, 1.85 * k), fill=(140, 94, 54), width=16)
        for y in (.15, 1.0):
            A.rope(d, k, .1 * k, y * k, 3.45 * k, y * k, .06 * k)
            for i in range(5): x = .28 + i * .63; c = ((250, 244, 226), (244, 232, 202), (238, 240, 236))[(i + int(y * 2)) % 3]; shade(im, (x * k - 6, y * k, (x + .5) * k + 6, (y + .74) * k), c, lambda m: m.polygon([(x * k, (y + .05) * k), ((x + .5) * k, (y + .05) * k), ((x + .52) * k, (y + .68) * k), ((x - .01) * k, (y + .71) * k)], fill=255), .88, 1.04)

    @T(4, 2.6)
    def sm_rug(im, d, k, seed="1"):  # a carpet on the floor, to walk on
        sd = int(seed); c, c2, c3, pale = A.CLOTH[sd % 7], A.CLOTH[(sd + 1) % 7], A.CLOTH[(sd + 3) % 7], (246, 228, 184)
        for f in range(20): y = (.14 + f * .122) * k; d.line((.02 * k, y, 3.98 * k, y), fill=pale, width=7)
        shade(im, (.1 * k, 0, 3.9 * k, 2.6 * k), c, lambda m: m.rectangle((.16 * k, .06 * k, 3.84 * k, 2.54 * k), fill=255), .86, 1.08); q = ImageDraw.Draw(im); B = lambda a: ((.16 + a) * k, (.06 + a) * k, (3.84 - a) * k, (2.54 - a) * k)
        q.rectangle(B(.09), outline=pale, width=9); q.rectangle(B(.15), outline=c2, width=48); q.rectangle(B(.34), outline=pale, width=9)
        for i in range(15): [q.polygon([((.36 + i * .234) * k, (y - .055) * k), ((.42 + i * .234) * k, y * k), ((.36 + i * .234) * k, (y + .055) * k), ((.30 + i * .234) * k, y * k)], fill=pale) for y in (.295, 2.305)]
        for sx, sy, cc in ((1.02, .72, c2), (.84, .58, pale), (.64, .44, c3), (.36, .26, pale), (.18, .13, c2)): q.polygon([((2 + math.cos(a * math.pi / 8) * sx * (1 if a % 2 == 0 else .80)) * k, (1.3 + math.sin(a * math.pi / 8) * sy * (1 if a % 2 == 0 else .80)) * k) for a in range(16)], fill=cc)
        for x, y in ((.86, .72), (3.14, .72), (.86, 1.88), (3.14, 1.88)): q.ellipse(((x - .13) * k, (y - .13) * k, (x + .13) * k, (y + .13) * k), fill=c3, outline=pale, width=8)
    def tent(c1, c2):
        def fn(im, d, k, _="1"):
            shade(im, (0, .3 * k, 4.6 * k, 3.3 * k), (236, 218, 180), lambda m: m.polygon([(.35 * k, 1.5 * k), (4.25 * k, 1.5 * k), (4.45 * k, 3.2 * k), (.15 * k, 3.2 * k)], fill=255), .7, 1.05); q = ImageDraw.Draw(im); n = 14
            for i in range(0, n, 2): t0, t1 = i / n, (i + 1) / n; q.polygon([((.35 + 3.9 * t0) * k, 1.5 * k), ((.35 + 3.9 * t1) * k, 1.5 * k), ((.15 + 4.3 * t1) * k, 3.2 * k), ((.15 + 4.3 * t0) * k, 3.2 * k)], fill=(*c1, 255))
            top = [(.02, 1.62), (1.15, .45), (2.3, .1), (3.45, .45), (4.58, 1.62)]; shade(im, (0, 0, 4.6 * k, 1.9 * k), c2, lambda m: m.polygon([(x * k, y * k) for x, y in top] + [((4.58 - j * .456) * k, (1.62 + (.18 if j % 2 else .02)) * k) for j in range(11)], fill=255), .72, 1.25); q = ImageDraw.Draw(im); [q.line((2.3 * k, .12 * k, x * k, 1.62 * k), fill=dark(c2, .62), width=6) for x in (.9, 1.8, 2.8, 3.7)]
            q.polygon([(2.3 * k, 1.55 * k), (1.62 * k, 3.2 * k), (2.98 * k, 3.2 * k)], fill=(62, 40, 32), outline=INK, width=6); q.polygon([(2.3 * k, 1.55 * k), (1.62 * k, 3.2 * k), (1.3 * k, 3.2 * k)], fill=dark(c1, 1.1), outline=INK, width=5); q.polygon([(2.3 * k, 1.55 * k), (2.98 * k, 3.2 * k), (3.3 * k, 3.2 * k)], fill=dark(c1, .9), outline=INK, width=5); q.ellipse((2.12 * k, 2.5 * k, 2.48 * k, 2.86 * k), fill=(255, 206, 104)); q.line((2.3 * k, .14 * k, 2.3 * k, 0), fill=INK, width=14)
        return fn
    for name, a, b in (("red", (178, 62, 46), (206, 158, 74)), ("blue", (44, 88, 148), (226, 190, 120)), ("dark", (84, 62, 52), (122, 92, 70)), ("green", (74, 124, 84), (232, 214, 170)), ("purple", (126, 70, 116), (222, 168, 82))): A.MADE["sm-tent-" + name] = (4.6, 3.3, tent(a, b))

    @T(4, 1.3)
    def sm_trough(im, d, k, _="1"):
        wet = (70, 160, 176) if _ != "dry" else (150, 122, 90)
        shade(im, (0, .2 * k, 4 * k, 1.3 * k), (190, 164, 122), lambda m: m.rounded_rectangle((.05 * k, .3 * k, 3.95 * k, 1.24 * k), 30, fill=255), .65, 1.15); shade(im, (.1 * k, .2 * k, 3.9 * k, .8 * k), wet, lambda m: m.rounded_rectangle((.22 * k, .38 * k, 3.78 * k, .72 * k), 20, fill=255), .7, 1.25)

    @T(2.2, 1.7)
    def sm_sacks(im, d, k, _="1"):  # a caravan's bales, roped up
        for x, y, w, c in ((.55, 1.2, .95, (206, 178, 130)), (1.55, 1.22, 1.0, (182, 92, 62)), (1.05, .6, .95, (84, 118, 140))): shade(im, ((x - w / 2) * k - 6, (y - .5) * k, (x + w / 2) * k + 6, (y + .44) * k), c, lambda m: m.rounded_rectangle(((x - w / 2) * k, (y - .4) * k, (x + w / 2) * k, (y + .4) * k), 60, fill=255), .62, 1.2); q = ImageDraw.Draw(im); [q.line(((x + dx) * k, (y - .4) * k, (x + dx) * k, (y + .4) * k), fill=(92, 64, 42), width=9) for dx in (-.22, .22)]; q.line(((x - w / 2) * k, y * k, (x + w / 2) * k, y * k), fill=(92, 64, 42), width=9)

    def camel(sit, coat, rug, hat=False):
        def fn(im, d, k, _="1"):
            """A one-humped camel, facing left, in smooth overlapping shapes."""
            def blob(fn_, c, l=1.0): shade(im, (0, 0, *im.size), dark(c, l), fn_, .62, 1.22, 5)
            y = .62 if sit else 0; P = lambda pts: [(a * k, (b + y) * k) for a, b in pts]
            if not sit:
                for x, z in ((1.42, .84), (2.72, .84)): blob(lambda m: m.polygon(P([(x - .10, 1.7), (x + .16, 1.7), (x + .09, 2.35), (x + .13, 3.0), (x - .10, 3.0), (x - .05, 2.35)]), fill=255), coat, z * .85)
                for x in (1.16, 2.52): blob(lambda m: (m.polygon(P([(x - .12, 1.66), (x + .2, 1.66), (x + .1, 2.38), (x + .13, 3.0), (x - .11, 3.0), (x - .06, 2.38)]), fill=255), m.ellipse(((x - .16) * k, 2.92 * k, (x + .18) * k, 3.12 * k), fill=255)), coat)
            blob(lambda m: (m.ellipse((1.0 * k, (1.0 + y) * k, 3.05 * k, (2.05 + y) * k), fill=255), m.polygon(P([(1.35, 1.25), (1.72, .72), (2.02, .50), (2.32, .70), (2.8, 1.25)]), fill=255), m.ellipse((1.68 * k, (.46 + y) * k, 2.36 * k, (1.2 + y) * k), fill=255), m.polygon(P([(1.15, 1.75), (.92, 1.62), (.66, 1.30), (.60, .72), (.84, .66), (.98, 1.06), (1.28, 1.24)]), fill=255), m.ellipse((.50 * k, (.36 + y) * k, .98 * k, (.80 + y) * k), fill=255), m.polygon(P([(.62, .40), (.22, .55), (.12, .70), (.20, .84), (.62, .80)]), fill=255), m.ellipse((.08 * k, (.55 + y) * k, .40 * k, (.86 + y) * k), fill=255), m.polygon(P([(.74, .42), (.80, .24), (.92, .44)]), fill=255)), coat)
            q = ImageDraw.Draw(im)
            if sit:
                for x in (1.02, 2.2): blob(lambda m: m.rounded_rectangle((x * k, (1.78 + y) * k, (x + .98) * k, (2.08 + y) * k), 44, fill=255), coat, .94)
            blob(lambda m: m.polygon(P([(1.5, 1.02), (1.74, .66), (2.02, .47), (2.3, .66), (2.56, 1.02), (2.66, 1.62), (1.42, 1.62)]), fill=255), rug); q = ImageDraw.Draw(im); q.line(P([(1.47, 1.5), (2.62, 1.5)]), fill=(246, 214, 130), width=15); q.line(P([(1.55, 1.12), (2.55, 1.12)]), fill=(246, 230, 196), width=11)
            for i in range(9): a = 1.48 + i * .14; q.line(P([(a, 1.62), (a, 1.78)]), fill=(246, 214, 130) if i % 2 else (206, 70, 50), width=11)
            for i in range(4): a = 1.66 + i * .24; q.polygon(P([(a, 1.2), (a + .08, 1.31), (a, 1.42), (a - .08, 1.31)]), fill=(246, 214, 130))
            q.line(P([(3.0, 1.35), (3.16, 1.62), (3.12, 1.86)]), fill=INK, width=20); q.line(P([(3.0, 1.35), (3.16, 1.62), (3.12, 1.86)]), fill=dark(coat, .8), width=11); q.ellipse((3.04 * k, (1.82 + y) * k, 3.20 * k, (2.02 + y) * k), fill=dark(coat, .55))
            q.ellipse((.50 * k, (.52 + y) * k, .60 * k, (.61 + y) * k), fill=(40, 26, 20)); q.arc((.44 * k, (.47 + y) * k, .66 * k, (.66 + y) * k), 180, 350, fill=INK, width=12); [q.line(P([(.50 + i * .035, .50), (.45 + i * .035, .43)]), fill=INK, width=5) for i in range(4)]; q.arc((.10 * k, (.62 + y) * k, .46 * k, (.82 + y) * k), 20, 120, fill=INK, width=7); q.ellipse((.15 * k, (.62 + y) * k, .20 * k, (.66 + y) * k), fill=INK)
            q.line(P([(.36, .48), (.42, .82)]), fill=(190, 54, 44), width=11); q.line(P([(.40, .60), (.90, .52)]), fill=(190, 54, 44), width=9); [q.ellipse(((a - .05) * k, (b + y - .05) * k, (a + .05) * k, (b + y + .05) * k), fill=c, outline=INK, width=3) for a, b, c in ((.70, 1.10, (232, 178, 70)), (.78, 1.26, (54, 164, 172)), (.90, 1.40, (206, 70, 50)), (1.04, 1.52, (232, 178, 70)))]
            if hat:
                q.polygon(P([(.52, .40), (.98, .36), (.94, .26), (.86, .06), (.66, .06), (.58, .28)]), fill=(214, 96, 130), outline=INK, width=6); q.polygon(P([(.40, .44), (1.10, .38), (1.06, .30), (.46, .34)]), fill=(240, 160, 184), outline=INK, width=5); [q.ellipse(((a - .06) * k, (.24 + y) * k, (a + .06) * k, (.36 + y) * k), fill=(250, 224, 110), outline=INK, width=3) for a in (.64, .76, .88)]
        return (3.3, 2.78 if sit else 3.2, fn)
    A.MADE["sm-camel"] = camel(0, (214, 164, 102), (178, 58, 46)); A.MADE["sm-camel-sit"] = camel(1, (198, 146, 92), (44, 92, 150)); A.MADE["sm-camel-pale"] = camel(0, (238, 216, 176), (54, 140, 146)); A.MADE["sm-camel-dark"] = camel(1, (142, 94, 60), (226, 158, 46)); A.MADE["sm-camel-hat"] = camel(1, (232, 200, 150), (150, 74, 130), True)

    @T(1.5, 1.15)
    def sm_cat(im, d, k, col="d8a070"):  # a cat, asleep
        c = A.rgbof(col); shade(im, (0, 0, 1.5 * k, 1.15 * k), c, lambda m: (m.ellipse((.25 * k, .36 * k, 1.4 * k, 1.08 * k), fill=255), m.ellipse((.06 * k, .40 * k, .62 * k, .94 * k), fill=255), m.polygon([(.10 * k, .56 * k), (.12 * k, .26 * k), (.32 * k, .44 * k)], fill=255), m.polygon([(.36 * k, .44 * k), (.56 * k, .26 * k), (.58 * k, .56 * k)], fill=255)), .66, 1.2); q = ImageDraw.Draw(im); q.arc((.5 * k, .62 * k, 1.36 * k, 1.12 * k), 20, 175, fill=dark(c, .6), width=17)
        for x in (.2, .42): q.arc((x * k, .60 * k, (x + .13) * k, .70 * k), 10, 170, fill=INK, width=7)
        q.polygon([(.31 * k, .72 * k), (.37 * k, .72 * k), (.34 * k, .76 * k)], fill=(206, 100, 90)); [q.arc((x * k, .38 * k, (x + .3) * k, .8 * k), 200, 320, fill=dark(c, .68), width=10) for x in (.72, .9, 1.06)]
    import sunmarch_rooms; sunmarch_rooms.art(A, T, plaster, archpts, tiles, zig)  # everything indoors, and fires, hay, rocks and pennants
    for n in [n for n in A.MADE if n.startswith("sm_")]: A.MADE[n.replace("_", "-")] = A.MADE.pop(n)


# ---------------------------------------------------------------- townsfolk: painted figures in new clothes; camels and cats drawn above
FOLK = {**{k.replace("_", "-"): v for k, v in dict(
    **{f"sm_man{i}": dict(of="farrokh", hue=h, light=l, skinhue=(5, 33), skinat=[(.28, .03, .6, .15), (.0, .49, .19, .6), (.76, .3, .9, .38), (.08, .945, .8, 1)], head=0) for i, h, l in ((1, 170, .85), (2, 60, .95), (3, 215, .8), (4, -25, .8), (5, 110, .8), (6, 265, .85))},  # the long robe, sash and turban of the caravan people
    sm_elder1=dict(of="rc-kaveh", hue=175, light=1.15, skinhue=(5, 34), skinmin=180, skinat=[(.28, .08, .9, .27), (.0, .4, .3, .52), (.55, .46, .85, .6), (.15, .92, .95, 1)]), sm_elder2=dict(of="rc-kaveh", hue=300, light=1.1, skinhue=(5, 34), skinmin=180, skinat=[(.0, .4, .3, .52), (.55, .46, .85, .6), (.15, .92, .95, 1)]), sm_elder3=dict(of="rc-kaveh", hue=22, light=1.35, skinhue=(5, 34), skinmin=180, skinat=[(.0, .4, .3, .52), (.55, .46, .85, .6), (.15, .92, .95, 1)]),
    sm_woman1=dict(of="rc-shirin", hue=60, light=1.1), sm_woman2=dict(of="rc-shirin", hue=265, light=1.15), sm_woman3=dict(of="rc-nasrin", hue=140, skinhue=(5, 30), skinmin=205, skinat=[(.28, .04, .68, .23), (.13, .5, .6, .64)], head=0), sm_woman4=dict(of="rc-nasrin", hue=-50, skinhue=(5, 30), skinmin=205, skinat=[(.28, .04, .68, .23), (.13, .5, .6, .64)], head=0), sm_woman5=dict(of="rc-roya", hue=175), sm_woman6=dict(of="rc-roya", hue=250), sm_woman7=dict(of="rc-roya", hue=45, light=.95),
    sm_gran1=dict(of="rc-nasrin", hue=235, light=.8, skinhue=(5, 30), skinmin=205, skinat=[(.28, .04, .68, .23), (.13, .5, .6, .64)], head=0), sm_gran2=dict(of="rc-shirin", hue=125, light=.95), sm_gran3=dict(of="rc-nasrin", hue=85, light=.8, skinhue=(5, 30), skinmin=205, skinat=[(.28, .04, .68, .23), (.13, .5, .6, .64)], head=0),
    sm_kid1=dict(of="rc-flick", hue=300, h=1.2), sm_kid2=dict(of="rc-flick", hue=165, h=1.2), sm_kid3=dict(of="rc-flick", hue=70, h=1.05), sm_kid4=dict(of="rc-flick", hue=0, h=1.15),
    sm_pouri=dict(of="rc-nasrin", hue=190, light=1.05, skinhue=(5, 30), skinmin=205, skinat=[(.28, .04, .68, .23), (.13, .5, .6, .64)], head=0, battle=True), sm_darya=dict(of="rc-shirin", hue=185, light=1.2, battle=True)).items()},
    **{f"sm-{k}": dict(made="sm-" + p, h=h) for k, p, h in (("camel1", "camel", 2.7), ("camel2", "camel-sit", 2.25), ("camel3", "camel-pale", 2.7), ("camel4", "camel-dark", 2.25), ("camel5", "camel-hat", 2.4), ("cat1", "cat:d8a070", .72), ("cat2", "cat:e8dcc8", .72), ("cat3", "cat:6a6058", .72), ("jars", "jars", 1.1), ("carpetkid", "carpetwalk", 1.35))},
    "sm-chest": dict(made="chest", h=.95)}


def build(C):
    C.place("sunmarch", "Sunmarch", land="sunmarch", region="sun", cold=["The bazaar has gone quiet. That's your doing.", "My tea is for friends. You used to be one.", "Walk on, Lee. We've nothing to sell you today.", "We remember who marched on us."])
    # things sold or found only here
    C.item("dates", name="Stuffed dates", heal=.35, text="Sweet, sticky, and with a walnut hidden in the middle, like a present.")
    C.item("sherbet", name="Rose sherbet", heal=.3, text="Cold water, sugar and rose petals. The word sherbet comes from the old desert word for a drink.")
    C.item("pebblebread", name="Pebble bread", heal=.45, text="Baked on a bed of hot little stones, so it's all bumps. Check for pebbles before you bite.")
    C.charm("gl-astrolabe", slot="charm", name="Pocket astrolabe", mods={"wits": 2, "finesse": 1}, note="A brass map of the sky that turns. Point it at a star, and it tells you the time.")
    C.charm("gl-starlamp", slot="charm", name="Star-hole lantern", mods={"presence": 2, "heart": 1}, note="Hundreds of tiny star-shaped holes. Light it, and the whole room is full of sky.")
    C.charm("gl-claycup", slot="charm", name="Sweating clay cup", mods={"grit": 2, "wits": 1}, note="It leaks a tiny bit, on purpose. That's what keeps your drink cool.")
    C.charm("gl-scales", slot="charm", name="Little brass scales", mods={"wits": 2}, note="Whatever you do to one side, do to the other. That's most of algebra.")
    C.charm("gl-desertrose", slot="charm", name="Desert rose", mods={"grit": 2}, note="It's not a flower. It's a crystal called gypsum that grew in wet sand, in the shape of petals.")
    C.charm("gl-camelbell", slot="charm", name="Camel bell", mods={"nerve": 1, "presence": 1}, note="Clonk. Clonk. So a caravan can find its own tail in the dark.")
    C.charm("gl-bluetile", slot="charm", name="Turquoise tile", mods={"heart": 2}, note="Glaze is a thin skin of glass, melted on in a kiln. The blue comes from copper.")
    C.charm("gl-paperbird", slot="charm", name="Folded paper bird", mods={"finesse": 2}, note="Made from an old shirt. No, really: the best paper starts as rags.")
    bazaar(C); lanes(C); stars(C); gate(C); ways(C); lead(C); oldtown(C); signs(C); grey(C); quests(C); remember(C); furnish(C)


def wet(C, who, yes, no):
    """Water talk: one thing once the qanat runs again, another while the well is still dry."""
    return C.G["iff"]({"flag": "glQanat"}, C.lines(f"sunmarch-{who}", yes), C.lines(f"sunmarch-{who}", no))


def put(m, name, x, y, **k): return m.house("made/sm-" + name, x, y, int(H[name]["w"]), door=doorat(name), **k)


def fill(m, name, x, y, deep=3): m.prop("made/sm-" + name, x, y, int(FILL[name]["w"]) + .1 if name in FILL else int(name[6]), deep=deep, solid=int(FILL[name]["w"]) if name in FILL else int(name[6]))


def ways(C):
    """The gates from the old square (north, south and south-east; the story's own roads are left alone) and from the Garden (west and north)."""
    C.patch(SM, {**{(x, y): "trail" for x in (8, 9) for y in range(1, 8)}, (8, 0): "exit", (9, 0): "exit", **{(x, y): "trail" for x in (24, 25) for y in range(17, 21)}, (24, 21): "exit", (25, 21): "exit", **{(x, 18): "trail" for x in range(26, 31)}, (31, 18): "exit"})
    C.way(SM, 8, 0, LN, 23, 32, "up"); C.way(SM, 9, 0, LN, 24, 32, "up"); C.way(SM, 24, 21, BZ, 23, 1); C.way(SM, 25, 21, BZ, 24, 1); C.way(SM, 31, 18, CG, 1, 10, "right")
    C.patch(GD, {**{(x, y): "trail" for x in (22, 23) for y in (1, 2)}, (22, 0): "exit", (23, 0): "exit", (0, 14): "exit", (0, 15): "exit"})
    C.way(GD, 22, 0, OB, 23, 32, "up"); C.way(GD, 23, 0, OB, 24, 32, "up"); C.way(GD, 0, 14, LN, 46, 20, "left"); C.way(GD, 0, 15, LN, 46, 21, "left")


def lead(C):
    """The gold needle: while the story waits in the old square, it shows the way there from every street and room."""
    for g in ("g61", "g62"):
        C.G["goals"][g].update({LN: [23, 32], BZ: [23, 1], CG: [1, 10], OB: [23, 32], GD: [14, 20], **{mid: [ex, h - 1] for mid, ex, h, _r in C.rooms.values()}, **{"gl-in-" + r_: [4, 5] for r_ in ("windtower", "bluedoor", "brass", "seedhouse")}})


def oldtown(C):
    """The old square and the Garden of Four Streams, painted afresh in the city's own style. Not one of their tiles is moved."""
    def paint(mid, items, keep=(), **art):
        d = json.load(open(os.path.join(MAPS, mid + ".json"))); kinds = [[d["legend"][c] for c in r] for r in d["rows"]]
        cov = [[x, y] for y, r in enumerate(kinds) for x, t in enumerate(r) if (t in ("tree", "well", "stall", "cave", "crate", "roof", "wall", "door", "stonewall") or (t == "rock" and 0 < x < 31 and 0 < y < 21)) and (x, y) not in keep]
        C.roomart[mid] = dict(**{"edge": "dunes", **art}, region="sun", px=96, quality=76, stair=STAIR, covered=cov, items=[dict(pic=p if "/" in p else "made/sm-" + p, x=round(x, 3), y=y, w=w, dy=k.pop("dy", .12), **k) for p, x, y, w, k in items])
    def I(p, x, y, w, **k): return p, x, y, w, k
    def arch(x, y, w=4, p="arch"): return I(p, x, y, w, hang=True, dy=-.05)
    paint(SM, [I("caravanserai:rose", 9.8, 5, 12.4), *[I(n, x - .13, y, 5.25) for n, x, y in (("sqwind", 3, 6), ("sqblue", 23, 6), ("sqbrass", 3, 15), ("sqsilk", 23, 15))], I("well:dry", 14.6, 10, 1.8, when={"not": "glQanat"}), I("well", 14.6, 10, 1.8, when={"flag": "glQanat"}), *[I("puddle", x, y, 1.6, flat=True, when={"stage": "g62"}) for x, y in ((13.6, 11), (16.2, 9), (15.4, 12))], I("qanat", 14.3, 18, 2.4, flat=True, dy=.1),
               *[I(f"palm:{i + 1}", x - .9, y, 2.8) for i, (x, y) in enumerate(((10, 9), (21, 9), (10, 12), (21, 12)))], *[I(p, x - .3, 14, 1.6) for p, x in (("cloudspire/cut_basketstall|hue=200", 11), ("clanghammer/stall_pots|hue=150", 13), ("cloudspire/cut_teastall|hue=330", 18), ("cloudspire/cut_basketstall|hue=60,flip=1", 20))],
               *[I("rocks", x - .2, y, 1.4) for x, y in ((29, 17), (2, 18))], arch(7, 0, 4, "arch:turq=THE_LANES"), arch(23, 20, 4, "arch:turq=GRAND_BAZAAR"), I("sign:CARAVAN GATE>", 27.2, 17, 2.4, hang=True, dy=.05), I("sign:WATER GARDEN>", 26.5, 1, 2.4, hang=True, dy=.05), I("pennantpoles:1", 10.1, 7, 5, hang=True, dy=-.1), I("pennantpoles:3", 16.9, 7, 5, hang=True, dy=-.1)],
          grade={"rock": ((216, 160, 96), 1, 1.0), "cobble": ((226, 190, 142), .85, 1.12), "path": ((226, 186, 130), .4, 1.05)})
    # the tunnel under the town: warm sandstone, daylight falling down the old shafts, a tiled channel, and (till Lee pulls it out) the grey needle
    paint(QN, [*[I("shaftlight", x, 5, 2.6, hang=True, dy=-.2) for x in (2.2, 6.6, 10.6)], I("rill12:dry", 2, 5, 12, flat=True, dy=.25, when={"not": "glQanat"}), I("rill12", 2, 5, 12, flat=True, dy=.25, when={"flag": "glQanat"}), I("needle", 12.5, 1, 2, noshadow=True, when={"not": "glQanat"}), I("sacks", 4.6, 3, 1.7),
               *[I("tunnellamp", x, 1, 1, flat=True, dy=.3) for x in (4, 8)]], channels=True, edge=None, indoors=True,
          grade={"rock": ((206, 150, 98), .9, 1.0), "cavefloor": ((238, 206, 156), .9, 1.12), "cobble": ((238, 206, 156), .9, 1.12), "path": ((238, 206, 156), .9, 1.12)})
    # open desert for the night crossing: no houses, a gravel track, and Azar's camels in a line
    import cities
    m = cities.District(C, DN, "The open desert", 32, 16, (15, 8), fill="rock", edge="dunes", quality=76, grade={"rock": ((216, 160, 96), 1, 1.0), "path": ((214, 176, 124), .6, 1.0)})
    m.land(4, 5, 28, 11, "%", 1.4, 4); m.rect(5, 6, 27, 8, "."); [m.prop("made/sm-" + p, x, y, w, solid=3) for p, x, y, w in (("camel", 18, 9, 3.1), ("camel-pale", 10, 9, 3.1), ("camel-sit", 23, 9, 2.9))]; [rock(m, x, y) for x, y in ((8, 10), (12, 11), (25, 6))]
    for sky, w_ in (("night", {"eq": {"light": "night"}}), ("day", {"not": "mirage.on", "eq": {"light": "day"}}), ("lake", {"flag": "mirage.on", "eq": {"light": "day"}})): m.prop("made/sm-sky:" + sky, 5, 4, 20, solid=0, dy=.2, when=w_, lit=True, noshadow=True)  # the horizon, and what's over it
    m.write(); C.roomart[DN] = m.art
    trees = [(7, 6), (11, 6), (19, 6), (23, 6), (7, 14), (11, 14), (19, 14), (23, 14)]; gd = json.load(open(os.path.join(MAPS, GD + ".json"))); assert all(gd["legend"][gd["rows"][y][x]] == "tree" for x, y in trees)
    paint(GD, [*[I(f"wall:{1 + i % 3}", 4 + i * 4, 3, 4) for i in range(6)], I("yakhchal", 1.35, 10, 3.2), I("pigeontower", 27.8, 16, 2.4), *[I(f"{p}{s_}", *b, flat=fl, dy=dy, when=w_) for s_, w_ in ((":dry", {"not": "glQanat"}), ("", {"flag": "glQanat"})) for p, b, fl, dy in (("rill9", (5, 10, 9), True, .25), ("rill11", (16, 10, 11), True, .25), ("rillv6", (14.75, 9, 1.5), True, .1), ("rillv6", (14.75, 17, 1.5), True, .1), ("fountain", (14.55, 10, 1.9), False, .12))],
               *[I("palm:%d" % (i % 3 + 1), x - .9, y, 2.8) if i in (0, 3, 5, 6) else I("pome:%d" % (i % 3 + 1), x - .6, y, 2.2) for i, (x, y) in enumerate(trees)], arch(21, 1, 4, "arch:turq=OBSERVATORY"), arch(13, 18, 4, "arch:white=OLD_SQUARE"), I("sign:<THE LANES", .6, 17, 2.4, hang=True, dy=.05)],
          channels=True, keep={(x, y) for x in (4, 27) for y in range(4, 18)} | {(x, 18) for x in range(4, 28)},
          grade={"rock": ((216, 160, 96), 1, 1.0), "cobble": ((230, 208, 172), .85, 1.15), "path": ((226, 186, 130), .4, 1.05)})


def citywall(m, y, x0, x1, seed=1):
    m.rect(x0, y, x1, y, "L"); m.covered += [[x, y] for x in range(x0, x1 + 1)]; n = round((x1 - x0 + 1) / 4); w = (x1 - x0 + 1) / n
    for i in range(n): m.prop(f"made/sm-wall:{seed + i % 3}", x0 + i * w, y, w, solid=0)


STAIR = ((226, 196, 146), (150, 106, 66), (250, 228, 184))  # sandstone treads, their shadow, their lit edge
def sign(m, text, x, y):
    """A signpost beside the road: <TEXT or TEXT> says which way."""
    m.prop("made/sm-sign:" + text, x - .7, y, 2.4, solid=0); m.put(x, y, "L"); m.covered.append([x, y])
def jars(m, x, y):
    """Street jars: empty, till Lee has got the water shared out."""
    m.prop("made/sm-jars", x, y, 2.4, solid=2, when={"not": "sunmarch.done"}); m.prop("made/sm-jars:full", x, y, 2.4, solid=0, when={"flag": "sunmarch.done"})
def rock(m, x, y): m.prop("made/sm-rocks", x - .2, y, 1.4, solid=0); m.put(x, y, "L"); m.covered.append([x, y])


def bazaar(C):
    m = C.district(BZ, "The Grand Bazaar", start=(23, 5), fill="rock", edge="dunes", grade={"rock": ((216, 160, 96), 1, 1.0), "cobble": ((226, 176, 120), .8, 1.12), "path": ((226, 186, 130), .4, 1.05)}, shade=[(3, 16.9, 22, 21.5, .36), (26, 16.9, 45, 21.5, .36), (21.9, 5, 26.1, 26, .18)], quality=72)
    m.land(1, 4, 46, 32, "%", 1.2, 3); m.rect(3, 4, 44, 31, ":"); m.rect(23, 0, 24, 4, "."); m.rect(0, 17, 3, 18, "."); m.rect(44, 17, 47, 18, ".")
    m.exit([(23, 0)], SM, 24, 20, "up"); m.exit([(24, 0)], SM, 25, 20, "up"); m.exit([(0, 17)], LN, 1, 20, "right"); m.exit([(0, 18)], LN, 1, 21, "right"); m.exit([(47, 17)], CG, 1, 24, "right"); m.exit([(47, 18)], CG, 1, 25, "right")
    # the city wall, with a towered gate to the old square
    citywall(m, 4, 3, 20); citywall(m, 4, 27, 44, 2); m.rect(2, 4, 2, 16, "S"); m.rect(2, 19, 2, 32, "S"); m.rect(45, 4, 45, 16, "S"); m.rect(45, 19, 45, 32, "S"); citywall(m, 32, 3, 44, 3)
    m.prop("made/sm-round", 19.9, 5, 2.4, solid=0); m.prop("made/sm-round", 25.7, 5, 2.4, solid=0); [m.put(x, 5, "S") or m.covered.append([x, 5]) for x in (20, 21, 26, 27)]; m.hang("made/sm-arch:turq=OLD_SQUARE", 21.6, 5, 4.8, 1.3)
    for n, x, y in (("arcade3:1", 13, 9), ("arcade3:4", 19, 9), ("arcade4:3", 37, 9), ("arcade3:2", 8, 16), ("arcade3:6", 15, 16), ("arcade3:8", 31, 16), ("arcade3:5", 37, 16), ("arcade4:4", 7, 25), ("arcade3:3", 15, 25), ("arcade4:7", 18, 25), ("arcade3:9", 30, 25), ("arcade5:1", 37, 25)): fill(m, n, x, y)
    # shops along the top street
    put(m, "carpethall", 3, 9, room="carpets"); put(m, "spicehouse", 9, 9, room="spices"); put(m, "kebab", 16, 9, knock=["*Smoke comes out of the keyhole. \"IT'S MEANT TO DO THAT!\" somebody shouts."])
    put(m, "teahouse", 28, 9, room="teahouse"); put(m, "tailor", 33, 9, knock=["*A tailor pokes his head out. He measures Lee's nose, writes it down, and shuts the door."]); put(m, "potter", 41, 9, room="potter")
    # the covered lanes, crossing in the middle
    put(m, "breadhouse", 4, 16, room="bread"); put(m, "slippers", 11, 16, knock=["*Hundreds of slippers, all lefts. A note: THE RIGHTS ARRIVE ON THURSDAY."]); put(m, "lampshop", 18, 16, knock=["*A lamp shop. A sign says: CLOSED WHEN DARK. Lee thinks that might be a mistake."])
    put(m, "sweets", 27, 16, knock=["*The sweet-maker is stretching a rope of toffee as long as the street. \"Can't stop!\" she shouts. \"If I stop, it wins!\""]); put(m, "scales", 34, 16, room="scales"); put(m, "coppers", 40, 16, room="coppers")
    # the back streets
    put(m, "melons", 3, 25, knock=["*Somebody inside is knocking on melons. Knock. Knock. \"Come in!\" says somebody else, every single time."]); put(m, "keys", 12, 25, knock=["*The key-maker's shop. Shut. He's locked himself out."])
    put(m, "cushions", 26, 25, knock=["*WHUMP. Giggling. WHUMP. Somebody is testing the cushions very, very carefully."]); put(m, "nuts", 34, 25, knock=["*Pistachios, floor to ceiling. The door won't open. The pistachios are leaning on it."])
    for x, y, p in ((4, 20, "clanghammer/stall_coal|hue=35"), (7, 20, "cloudspire/cut_basketstall|hue=200"), (12, 20, "cloudspire/cut_teastall|hue=330,flip=1"), (15, 20, "clanghammer/stall_pots|hue=150"), (18, 20, "cloudspire/cut_basketstall|hue=60,flip=1"),
                    (28, 20, "cloudspire/cut_basketstall|hue=280"), (31, 20, "clanghammer/stall_coal|hue=100,flip=1"), (36, 20, "clanghammer/stall_pots|hue=210,flip=1"), (39, 20, "cloudspire/cut_teastall|hue=140"), (42, 20, "cloudspire/cut_basketstall|hue=20,flip=1"),): m.prop(p, x, y, 2.1, solid=2)
    for x, y in ((3, 14), (12, 14), (27, 14), (36, 14)): m.hang("made/sm-pennants:1", x, y + 3, 5, 2.8)
    m.hang("made/sm-arch", 21.5, 14, 5, 1.6); m.hang("made/sm-arch:white", 21.5, 23, 5, 1.6)
    m.prop("made/sm-fountain:dry", 22.6, 28, 2.8, solid=3, deep=2, when={"not": "glQanat"}); m.prop("made/sm-fountain", 22.6, 28, 2.8, solid=0, when={"flag": "glQanat"})
    m.prop("made/sm-bowl", 22.75, 28, .7, solid=0, dy=-.42, when={"flag": "quest.smjars.4"}, noshadow=True)  # Behrooz's copper bowl, afloat
    # the carpet yard, bottom left; the copper yard, bottom right: each behind a wall
    for x0, x1, gaps in ((3, 20, (9, 10, 18)), (27, 44, (30, 38, 39))): [m.put(x, 28, "S") for x in range(x0, x1 + 1) if x not in gaps]
    [m.put(x, y, "S") for x in (20, 27) for y in (29, 30)]
    for x, y, s in ((3, 30, 1), (7, 30, 4), (11, 30, 2), (15, 30, 5)): m.prop(f"made/sm-rack:{s}", x, y, 3.3, solid=3)
    m.prop("made/sm-rolls", 7, 12, 2.2); m.prop("made/sm-seat:4", 40, 12, 2.7)
    for x, y in ((28, 30), (32, 30), (36, 30)): m.prop("made/sm-copper", x, y, 2.6)
    m.prop("made/spices", 13, 12, 2); jars(m, 38, 12); m.prop("made/sm-sacks", 34, 12, 2.1); m.prop("made/crates", 41, 30, 2); m.rect(3, 31, 44, 31, "S")
    m.prop("made/sm-seat:1", 27, 12, 2.7); m.prop("made/sm-seat:0", 31, 12, 2.7)
    for x, y in ((21, 12), (26, 12), (22, 26), (25, 26), (5, 11), (43, 26), (22, 15), (25, 15)): m.prop("made/sm-lamp", x, y, 1)
    for x, y in ((8, 10), (36, 10), (14, 16), (33, 17), (11, 26), (33, 26), (22, 10), (25, 10)): m.prop("made/planter", x, y, 1)

    C.room("carpets", "The Carpet Hall", ["kkk__kkk", "________", "_s____s_", "________", "_s____s_", "________"]); C.room("spices", "The House of a Hundred Smells", ["kkkk_kk", "_______", "_ttt__x", "_______", "x_____x", "_______"])
    C.room("teahouse", "The Leaning Teapot", ["m_ckk__m", "________", "_t____t_", "________", "_t____t_", "________"]); C.room("potter", "The Potter's House", ["kk_kk_c", "_______", "_tt____", "_______", "k_____k", "_______"])
    C.room("bread", "The Pebble Bakery", ["cc__kk", "______", "_tt__y", "______", "x_____", "______"]); C.room("scales", "The House of Fair Weights", ["kkk_k", "_____", "_ttt_", "_____", "_____"]); C.room("coppers", "The Coppersmith's Shop", ["kk_c_kk", "_______", "__tt__s", "_______", "x_____x", "_______"])

    sign(m, "<THE LANES", 3, 19); sign(m, "CARAVAN GATE>", 44, 19)
    P = C.person
    P("gatekid", BZ, 22, 7, "sm-kid3", "Bijan, who knows the way", ["Four lanes, one middle! That's the whole secret of the bazaar. If you're lost, go to the middle.", "Left for the Lanes. Right for the Caravan Gate. Straight on for sweets. I always go straight on."], warm=True)
    P("pouri", BZ, 27, 10, "sm-pouri", "Pouri the trader", ["Everything in this street belongs to somebody else. It just doesn't know it yet."])
    P("saffron", BZ, 15, 12, "sm-woman1", "Laleh the spice-seller", ["Smell this one. Cumin! Now this. Cinnamon! That's tree bark, all rolled up. You've been eating a tree.", "L:And this one?", "That's my foot powder. Put it back."])
    P("soupman", BZ, 17, 12, "sm-man6", "Karim, who sells soup", ["A man stood here sniffing my soup all day. So I said, \"Pay me for the smell!\"", "*Karim folds his arms.", "And the judge said, \"Fair enough.\" She rattled some coins in her hand. \"There. The sound of money, for the smell of soup.\"", "I've been thinking about it for nine years."])
    P("counter", BZ, 24, 16, "sm-elder2", "Grandfather Homayun, who sits in the middle", ["This spot has a name. It means \"four ways\". Sit here long enough, and everybody you know walks past.", "L:How long have you sat here?", "Since I was looking for my wife. She's over there. She knows where I am. We're both very happy."])
    P("mirab2", BZ, 22, 29, "sm-elder1", "Behrooz, the water-master", ["*A little copper bowl is floating in the fountain. It fills, slowly, slowly, and sinks. Bloop.", "That's the potters' turn over. Next! ...Forty years I've done this. I'd forgotten how much I like the bloop."], when={"flag": "quest.smjars.4"})
    P("knots", BZ, 6, 29, "sm-gran2", "Bibi Mahin the carpet-mender", ["Knot, knot, knot, snip. One big carpet can have a million knots, every one tied by hand. This one's older than me.", "The mice made this hole in one night. It'll take me till spring. I don't hate mice. I just think about them a lot."])
    P("carpetkid", BZ, 19, 27, "sm-carpetkid", "Sohrab, who is under a carpet", ["*A carpet is walking about by itself. It has feet.", "I'm looking for the flying one. You have to try them ALL. It's science."], warm=True)
    P("tapper", BZ, 34, 29, "sm-man1", "Javad, who taps", ["*Tink tink tink. TONK. Tink tink tink. TONK.", "Every time you hit copper, it gets harder. Hit it too much and it cracks. So you warm it up, and it goes soft again.", "L:What are you making?", "WHAT?"])
    P("melonman", BZ, 7, 26, "sm-man2", "Farhad the melon man", ["A ripe melon sounds deep. Like this. *Donk.* Not ripe? *Dink.*", "*Lee taps the melon. Donk. He taps Charlee. Charlee is not ripe."])
    P("shopper", BZ, 40, 27, "sm-woman5", "Auntie Simin, with nine bags", ["I came out for one onion.", "*Lee looks at the nine bags.", "I forgot the onion."])
    P("cat1", BZ, 30, 26, "sm-cat1", "A cat on nobody's cushion", ["*A cat is asleep on the best cushion in the bazaar. The price tag is on the cat."], warm=True)
    P("carpetman", "in:carpets", 4, 1, "sm-man3", "Master Ardeshir of the Carpet Hall", ["Look closely. This whole carpet is a garden. See the four streams? The trees? The ducks?", "People who lived in the desert rolled up a garden and took it with them. Then, on a cold floor, in the winter: spring!", "L:That one's got a duck upside down.", "...I was hoping nobody would see that."])
    P("spicer", "in:spices", 4, 1, "sm-woman6", "Mother Anar of the hundred smells", ["Red, yellow, brown, green. This is pepper. This is turmeric. It dyes your fingers yellow for a week. This one's a secret."])
    P("teapourer", "in:teahouse", 5, 1, "sm-man5", "Uncle Teymur, who pours", ["The higher you pour it, the more it cools on the way down. Watch! *He lifts the pot up over his head.", "*It goes in the glass. Mostly. Charlee is now slightly tea.", "Put the sugar between your teeth, and drink the tea THROUGH it. Grown-ups will tell you not to. They all do it."])
    P("teaguest2", "in:teahouse", 1, 3, "sm-elder2", "A man telling a very long story", ["...so THEN the fish said to the king... no, wait. It was the king who said it to the fish. I'll start again.", "*The whole table groans. Nobody leaves."])
    P("teaguest3", "in:teahouse", 6, 3, "sm-man2", "A man who has heard it before", ["This is the fourteenth time. Last time, the fish was a goat."])
    P("teaguest4", "in:teahouse", 2, 5, "sm-woman2", "A woman who came in for one glass", ["I only came in for one glass of tea. I can't go till I know what the fish said."])
    P("potter", "in:potter", 3, 1, "sm-woman7", "Golbahar the potter", ["Round and round, and you hardly touch it. The clay does the going up. I just tell it when to stop.", "*Lee has a go. He makes a bowl. Then a plate. Then a sort of sad hat."])
    P("baker", "in:bread", 3, 1, "sm-man4", "Nader the baker", ["No tray! I throw the dough onto hot pebbles. Hundreds of them. That's how the bread gets its bumps.", "Pick the stones out before you eat it. My uncle didn't. He rattled till Friday."])
    P("weigher", "in:scales", 3, 1, "sm-gran3", "Madam Roshan of the scales", ["If it doesn't balance, it isn't fair. That goes for apples, and for brothers."])
    P("copper", "in:coppers", 3, 1, "sm-elder3", "Usta Davud the coppersmith", ["Copper pots cook best. The heat runs right through them. But copper's not good to eat off, so I line the inside with shiny tin."])
    C.shop("gl-spice", "spicer", "The House of a Hundred Smells", "Please don't lick the shelves.", [["dates", 10], ["sherbet", 12], ["willowbark", 10], ["salve", 14], ["gl-desertrose", 75]], "Mother Anar sells stuffed dates, rose sherbet, and odd things people have dug up in the desert.")
    C.shop("gl-pebble", "baker", "The Pebble Bakery", "Free pebble with every loaf.", [["pebblebread", 15], ["dates", 10], ["bandage", 6]], "Nader sells pebble bread, still hot and still bumpy.")
    C.shop("gl-coppersmith", "copper", "The Coppersmith's Shop", "If it goes ting, it's ours.", [["gl-copper", 58], ["gl-spring", 28], ["gl-camelbell", 55], ["gl-bluetile", 70], ["up:1", 24], ["up:2", 68]], "Usta Davud sells bells, tiles and coils, and he'll tune up Lee's wrench while he's at it.")

    C.board("bzboard", BZ, 19, 12, ["*NOTICE: Will the person who bought half a carpet please come back for the other half.", "*LOST: my place in the queue. I was behind the man with the goose.", "*TODAY'S RULE: No camels in the covered lanes. This means YOU, Pudding."])
    C.thing("fount", BZ, 24, 29, "The four-ways fountain", [C.G["iff"]({"flag": "glQanat"}, C.lines(None, ["*The fountain sings to itself. There's no pump. The water starts higher up, in the mountains, and it still wants to get back to where it was."]), C.lines(None, ["*The fountain has stopped. One last drip hangs off the spout, thinks about it, and drops."]))])
    F = C.find
    F("bzcorner", BZ, 3, 6, "*Behind the Carpet Hall is a gap just big enough for a boy and a dog. Somebody has been saving coins in an old slipper.", 40)
    F("bzpots", BZ, 44, 5, "*Round the back of the potter's house are all the pots that went wrong. In the wonkiest one of all: rose sherbet, still cold.", "sherbet")
    F("bzwall", BZ, 26, 7, "*Between the tower and the tea house, someone has left a chest, and gone off and forgotten which tower.", 45, "sm-chest", "A forgotten chest")
    F("bzyard", BZ, 19, 30, "*Under the last carpet on the last rack, where nobody ever looks: a purse with a very old knot in it.", 35)
    F("bzcopper", BZ, 44, 30, "*A copper pot is lying in the corner, upside down. Lee lifts it up. Six stuffed dates and one very surprised beetle.", "dates")
    F("bzpipe", BZ, 3, 21, "*A dead end. But the bricks at the end are loose, and behind the bricks is a tin of honey salve, and a note: FOR WHOEVER GETS LOST.", "salve")
    F("bzpots2", "in:potter", 5, 4, "*On the bottom shelf, inside a jug shaped like a cow: a little pile of coins. The cow looks relieved.", 20)
    C.wild(BZ, "sand", 13, ["sand-brineback", "dune-strider"], "gl-spar6")


def lanes(C):
    m = C.district(LN, "The Lanes of the Wind Towers", start=(23, 31), fill="rock", edge="dunes", grade={"rock": ((216, 160, 96), 1, 1.0), "cobble": ((240, 200, 150), .85, 1.08), "path": ((230, 192, 140), .4, 1.05)}, shade=[(2, 9.9, 46, 12, .20), (2, 19.6, 46, 22, .22), (22, 22, 26, 31, .20), (9, 13, 15, 19.6, .12), (33, 13, 38, 19.6, .12), (2, 4, 46, 6.5, .22)], quality=72)
    m.rect(2, 5, 45, 31, ":"); m.rect(23, 31, 24, 33, "."); m.rect(0, 20, 3, 21, "."); m.rect(44, 20, 47, 21, "."); m.rect(44, 10, 47, 11, ".")
    m.exit([(23, 33)], SM, 8, 1); m.exit([(24, 33)], SM, 9, 1); m.exit([(0, 20)], BZ, 1, 17, "right"); m.exit([(0, 21)], BZ, 1, 18, "right"); m.exit([(47, 20)], GD, 1, 14, "right"); m.exit([(47, 21)], GD, 1, 15, "right"); m.exit([(47, 10)], OB, 1, 8, "right"); m.exit([(47, 11)], OB, 1, 9, "right")
    # walls first: courtyards that open one into another, each by a single gap
    def V(x, y0, y1, *gaps): [m.put(x, y, "S") for y in range(y0, y1 + 1) if y not in gaps]
    def E(y, x0, x1, *gaps): [m.put(x, y, "S") for x in range(x0, x1 + 1) if x not in gaps]
    E(4, 2, 45); V(1, 4, 19); V(1, 22, 32); V(46, 4, 9); V(46, 12, 19); V(46, 22, 32); E(32, 2, 22); E(32, 25, 45)
    V(8, 12, 19, 13); V(15, 12, 19, 17, 18); V(32, 12, 19, 13); V(38, 14, 19, 17)
    E(12, 2, 14, 11, 12); E(12, 16, 31, 23, 24); E(12, 33, 45, 42)
    E(22, 2, 21, 6, 17); E(22, 26, 45, 30, 41); V(12, 23, 31, 30); V(35, 23, 31, 24); V(21, 23, 31, 28); V(26, 23, 31, 25)
    V(24, 5, 6)  # the back lane behind the top houses has only three ways in
    for n, x, y in (("f1", 11, 9), ("f2", 18, 9), ("f3", 31, 9), ("f4", 41, 9), ("f5", 9, 28), ("f6", 32, 28), ("f7", 42, 28)): fill(m, n, x, y)
    put(m, "cats", 3, 9, room="cats"); put(m, "tall1", 8, 9, knock=["*Somebody very high up shouts, \"WHO IS IT?\" By the time Lee has answered, they've forgotten the question."]); put(m, "twins", 14, 9, knock=["*Two doors in one. \"Not here, try next door!\" says a voice. \"Not HERE, try next door!\" says exactly the same voice."])
    put(m, "badgir", 21, 9, room="badgir"); put(m, "rosehouse", 27, 9, room="rose"); put(m, "leaning", 34, 9, knock=["*The house leans a bit. The man at the window leans the other way, to help."]); put(m, "quiet", 37, 9, knock=["*Shh. A sign says: EVERYBODY SLEEPS AT NOON. Then, underneath: EVEN YOU."])
    put(m, "granny", 3, 18, room="granny"); put(m, "chess", 10, 18, room="chess"); put(m, "tall2", 34, 18, knock=["*A basket comes down on a rope. There's a note in it. ONE LEMON PLEASE. The basket goes back up, disappointed."]); put(m, "poet", 40, 18, room="poet")
    put(m, "bath", 4, 28, room="bath"); put(m, "music", 15, 28, room="music"); put(m, "weaver", 28, 28, knock=["*Clack, swish. Clack, swish. The weaver has run out of blue. He's not happy. He's making it a sunset instead."]); put(m, "sleepers", 38, 28, knock=["*Lee can hear three different kinds of snoring. It's nearly a tune."])
    # the Court of the Four Winds, in the middle
    m.prop("made/sm-pool:dry", 21.9, 16, 4.2, solid=4, deep=2, when={"not": "glQanat"}); m.prop("made/sm-pool", 21.9, 16, 4.2, solid=0, when={"flag": "glQanat"})
    for x, y in ((17, 15), (29, 15)): m.prop("made/sm-pome", x, y, 2.1, solid=2)
    m.prop("made/sm-seat:3", 18, 18, 2.7); m.prop("made/sm-seat:5", 27, 18, 2.7)
    for x, y, s in ((5, 14, 1), (17, 24, 3), (43, 15, 2)): m.prop(f"made/sm-pome:{s}", x, y, 2.1, solid=2)
    for x, y, s in ((2, 25, 1), (44, 25, 2), (31, 25, 3)): m.prop(f"made/sm-palm:{s}", x - .9, y, 2.8, solid=0); m.put(x, y, "L"); m.covered.append([x, y])
    jars(m, 12, 14); jars(m, 36, 14); m.prop("made/sm-seat:1", 39, 25, 2.7); m.prop("made/sm-rack:3", 28, 31, 3.3, solid=3); m.prop("made/sm-sacks", 17, 31, 2.1); m.prop("made/crates", 42, 31, 2)
    for x, y in ((22, 21), (25, 25), (22, 29), (19, 11), (32, 11), (3, 11), (43, 21), (13, 21), (33, 21), (9, 25)): m.prop("made/sm-lamp", x, y, 1)
    for x, y in ((9, 14), (13, 15), (26, 14), (34, 14), (45, 14), (13, 24), (27, 24), (45, 28), (3, 24), (18, 14), (28, 14)): m.prop("made/planter", x, y, 1)
    m.hang("made/sm-arch", 21.1, 22, 5, 1.4); m.hang("made/sm-arch:white=OLD_SQUARE", 21.1, 31, 5, 1.0); m.hang("made/washing:21", 2.6, 13, 5, 1.9); m.hang("made/washing:22", 39.6, 23, 5, 1.7); m.hang("made/washing:23", 27, 24, 4.6, 1.8); m.hang("made/sm-pennants:1", 21.6, 13, 5, 2.4); m.hang("made/washing:24", 33.5, 12, 4.4, 1.8)
    for x, y, w in ((22.2, 12, 3.6), (10.2, 12, 3.6), (41.5, 12, 2), (5.5, 22, 2), (16.5, 22, 2), (29.5, 22, 2), (40.5, 22, 2)): m.hang("made/sm-arch", x, y, w, -.05)

    C.room("cats", "The House of Too Many Cats", ["b_kk_b", "______", "_t__y_", "______", "m____m", "______"]); C.room("badgir", "Under the Wind Tower", ["m_kwk_m", "_______", "_______", "tt___tt", "_______", "_______"])
    C.room("rose", "The Rosewater House", ["cc_kkk", "______", "_mm_mm", "______", "x_____", "______"]); C.room("granny", "Bibi Gol's Kitchen", ["ck_kk", "_____", "_tt__", "_____", "b____", "_____"]); C.room("chess", "The Chess Room", ["__kk__", "_t__t_", "______", "_t__t_", "______", "______"])
    C.room("poet", "The Poet's House", ["kkk_b", "_____", "_t__m", "_____", "_____"]); C.room("bath", "The Bath-house of Stars", ["m_www_m", "__www__", "__www__", "_______", "b_____b", "_______"]); C.room("music", "The House That Hums", ["k__kk_", "______", "_t___x", "______", "______"])

    sign(m, "<GRAND BAZAAR", 3, 19); sign(m, "WATER GARDEN>", 44, 19); sign(m, "OBSERVATORY>", 45, 9)
    P = C.person
    P("shade", LN, 19, 19, "sm-elder2", "Uncle Siavash, who moves his chair", ["I've moved this chair eleven times today. I follow the shade.", "L:Doesn't the shade ever stop?", "Never. It thinks it's running away. But look: it always comes back in the morning."])
    P("lost", LN, 23, 26, "sm-man2", "A man with a map, upside down", ["I came here to buy a spoon. That was on Monday.", "The lanes twist on purpose, you know. Hot wind can't run round corners. It gives up.", "L:Straight on, through the arch, and you're out.", "Oh! But I've made so many friends."])
    P("windgirl", LN, 27, 11, "sm-kid4", "Niloufar, watching the towers", ["See the tall slots? The wind goes in at the top and falls down inside. My nose is always the first to know.", "If there's no wind, the hot air inside floats UP and out, and pulls cool air in at the bottom. So it works even when it isn't working!"], warm=True)
    P("sweeper", LN, 39, 11, "sm-woman5", "Tahmineh, who sweeps up the desert", ["Every day the desert comes in. Every day I put it out again.", "Sand is only rocks that got tired. Tiny bits of quartz, mostly. The same stuff that's in a crystal."])
    P("hide1", LN, 14, 16, "sm-kid3", "Parviz, counting", ["Ninety-eight. Ninety-nine. A hundred! Coming, ready or not!", "*He opens his eyes, and looks at Lee.", "Found you! ...Were you playing? You were REALLY good."], warm=True)
    P("hide2", LN, 44, 30, "sm-kid1", "Mina, hiding", ["Shhh. I've been hiding since breakfast. I'm winning.", "L:I think he's looking for you.", "I KNOW. I can see him from here. He's walked past nine times."], warm=True)
    P("lemon", LN, 33, 20, "sm-woman2", "Soraya, who lives opposite", ["That basket comes down every day and asks for a lemon. So yesterday I gave it a lemon.", "Today it came down and said, THANK YOU. NOW I NEED TWO."])
    P("courtgran", LN, 28, 19, "sm-gran1", "Bibi Touba, sitting down", ["Lean in, I'll tell you a secret. A house here is plain on the outside. All the pretty bits are INSIDE, round the courtyard.", "People should be like that too. And some of them are."])
    P("cat2", LN, 11, 13, "sm-cat2", "A cat in a patch of sun", ["*This cat is asleep. It opens one eye, sees Charlee, and closes it again. Not worth it."], warm=True)
    P("cat3", LN, 5, 24, "sm-cat3", "A cat with an appointment", ["*The cat is waiting outside the bath-house. Cats hate water. This one seems to have forgotten."], warm=True)
    P("mending", LN, 32, 29, "sm-man1", "Kamran, up to his elbows in mud", ["Mud, water and chopped straw. That's a wall, that is. The straw holds it together so it doesn't crack.", "Every spring we put a new coat on. The houses round here have been getting dressed for hundreds of years."])
    P("catlady", "in:cats", 3, 1, "sm-gran3", "Khanom Pari, and cats", ["This is Noodle. That's Biscuit. That's Not Biscuit. That's Seventeen.", "L:How many have you got?", "None. They've got me."])
    P("badgir", "in:badgir", 3, 2, "sm-woman3", "Shahrzad of the wind tower", ["Stand here. No, HERE. Right under it. *A cool wind drops down on Lee's head.", "The tower catches the wind, right up where it's fresh, and pours it down into the room. No fire, no engine. Just a clever hole."])
    P("rosemaker", "in:rose", 2, 1, "sm-woman4", "Ziba, who catches smells", ["We pick the roses before the sun comes up. That's when they smell the most.", "Then we boil them. The smell floats up with the steam. We cool the steam, and it turns back into water. Rose water!", "L:So you've put a smell in a bottle.", "That's the best way anyone's ever said it."])
    P("bibigol", "in:granny", 2, 1, "sm-gran2", "Bibi Gol, who is cooking", ["Sit! Eat! You're too thin. The dog's too thin. Everybody's too thin.", "The best bit of the rice is the crunchy bit at the bottom of the pot. Families have fallen out over it. Here. Quick. Before my sister sees.", {"heal": True}, "*Lee eats it. It's the best thing that has ever happened to rice. Everyone feels better."])
    P("chessman", "in:chess", 2, 2, "sm-elder1", "Old Rostam at the chess board", ["Do you know why we say \"checkmate\"? It's from the old words here. \"Shah mat.\" The king is stuck.", "I've been playing my brother since we were seven. It's his move. It's been his move for two years."])
    P("chessbro", "in:chess", 3, 2, "sm-man5", "His brother", ["Don't rush me."])
    P("poet", "in:poet", 2, 1, "sm-woman6", "Golnar the poet", ["In this city, everyone knows poems. The baker does. The judge does. If you forget a line, the whole street helps.", "I'm writing one now. It's about the moon. \"O moon, you are round.\" ...It gets better."])
    P("bathman", "in:bath", 1, 1, "sm-man6", "Bahman of the bath-house", ["The fire's under the FLOOR. Hot smoke runs through little tunnels under your feet. Warm toes in a stone house!", "See the glass eyes in the roof? They let the light in, and keep the heat in. And on a clear night, stars."])
    P("lute", "in:music", 3, 2, "sm-man4", "Behzad, who is tuning", ["A short string is high. A long string is low. A tight string is higher still. PING. ...And that's too tight.", "*He holds up two halves of a string, sadly. It's his ninth today."])
    C.shop("gl-rose", "rosemaker", "The Rosewater House", "Smells nice. Even the cat.", [["sherbet", 11], ["salve", 13], ["gl-bluetile", 72], ["gl-paperbird", 68]], "Ziba sells rose sherbet and rose salve, and a few pretty things from round the city.")

    C.board("lnboard", LN, 27, 21, ["*HOW NOT TO GET LOST: Keep one hand on the wall. If the wall ends, start again.", "*LOST: a small boy. Very good at hiding. Dinner is ready. FOUND: he smelled the dinner.", "*Please don't shout into the wind towers. We can hear you in the bath."])
    C.thing("pool", LN, 20, 16, "The pool of the Four Winds", [C.G["iff"]({"flag": "glQanat"}, C.lines(None, ["*The pool is full, and very still. When the wind comes over the water, it comes out cooler. The whole courtyard is breathing."]), C.lines(None, ["*There's only a hand's depth left in the pool. Somebody has put up a sign: FOR THE BIRDS."]))])
    F = C.find
    F("lnback", LN, 13, 6, "*Behind the houses is a lane that isn't on any map. In it is a chest that isn't in any house.", 50, "sm-chest", "A chest that isn't on the map")
    F("lnroof", LN, 30, 6, "*Something fell off a roof last night, when everyone was sleeping up there to keep cool. It's a cushion with a pocket. In the pocket: coins.", 40)
    F("lncat", LN, 2, 18, "*A cat was sitting on something shiny. The cat has gone for lunch.", 25)
    F("lnyard", LN, 13, 31, "*The smallest courtyard in the city. There's just room for one boy, one dog, and one jar of rose salve.", "salve")
    F("lnwell", LN, 36, 30, "*A dead end, with a painted door on it. Not a real door. Somebody painted it for a joke, and hid a purse behind the painted doormat.", 45)
    F("lnpome", LN, 45, 17, "*Under the pomegranate tree, wrapped in a leaf: stuffed dates. There's a bite out of one. It's a very small bite.", "dates")
    C.hat("sm-mirror", "A round felt cap sewn all over with tiny mirrors", "Sunmarch, the Lanes of the Wind Towers, in a dead end")
    F("mirrorcap", LN, 34, 30, "*Round the last corner, something is winking in the sun. It's a tiny cap covered in tiny mirrors. Lee can see forty very small Lees.", "hat.sm-mirror")
    C.wild(LN, "sand", 13, ["dune-strider", "sand-brineback"], "gl-spar6")


def stars(C):
    m = C.district(OB, "The Observatory Quarter", stair=STAIR, channels=True, start=(23, 31), fill="rock", edge="dunes", grade={"rock": ((216, 160, 96), 1, 1.0), "cobble": ((226, 216, 196), .8, 1.18), "path": ((232, 206, 160), .5, 1.1), "grass": ((116, 156, 84), .3, 1.05)}, quality=72)
    m.land(1, 1, 46, 32, "%", 1.2, 9); m.rect(2, 3, 45, 31, "%"); m.rect(3, 15, 44, 23, ":"); m.rect(22, 24, 25, 33, ":"); m.rect(0, 8, 14, 9, "."); m.rect(13, 8, 14, 15, "."); m.rect(3, 29, 44, 30, "."); m.rect(44, 26, 47, 27, "."); m.rect(43, 16, 44, 30, "."); m.rect(16, 15, 31, 15, ":")
    m.exit([(23, 33)], GD, 22, 1); m.exit([(24, 33)], GD, 23, 1); m.exit([(0, 8)], LN, 46, 10, "left"); m.exit([(0, 9)], LN, 46, 11, "left"); m.exit([(47, 26)], CG, 30, 1); m.exit([(47, 27)], CG, 31, 1)
    # the great observatory and its scholars' houses
    m.house("made/sm-observatory", 20, 14, 7, door=.5, deep=5, room="observatory"); put(m, "library", 5, 14, room="library"); put(m, "school", 38, 14, room="school"); put(m, "clockhouse", 29, 14, knock=["*Tick. Drip. Tick. Drip. It's a clock that runs on water. \"It's never late!\" says somebody. \"But it does get a bit damp.\""])
    put(m, "papermill", 4, 28, room="paper"); put(m, "inkmaker", 12, 28, knock=["*A hand comes out of the letter box. It is completely blue. It waves."]); put(m, "lens", 28, 28, room="lens"); put(m, "starlodge", 36, 28, knock=["*It's the middle of the day, so all the star-gazers are in bed. A sign says: PLEASE KNOCK AFTER DARK."])
    put(m, "translators", 4, 6, knock=["*Four people are reading one book out loud, in four languages, at the same time. They all get to the joke together."]); put(m, "globes", 32, 28, knock=["*Globes, big and small. \"The world is ROUND,\" says somebody. \"So it keeps rolling off my desk.\""]); put(m, "kites", 16, 28, knock=["*A kite-maker's. Lee knocks. Something goes RRRIP. \"...Come back tomorrow,\" says a very small voice."])
    for n, x, y in (("arcade4:3", 33, 14), ("arcade3:6", 16, 14), ("f3", 10, 6), ("f6", 13, 6)): fill(m, n, x, y)
    # the sundial in the square, with its three shadow stones, and gardens in straight lines
    f = "city.shadow"  # its shadow swings round as Lee gets each stone right
    for way_, w_ in (("west", {"not": [f + ".1", f + ".done"]}), ("north", {"flag": f + ".1", "not": [f + ".2", f + ".done"]}), ("east", {"flag": f + ".2"})): m.prop("made/sm-sundial:" + way_, 21.2, 20, 5.6, solid=6 if way_ == "west" else 0, deep=2, when=w_)
    for x, y, k_ in ((19, 19, ".1"), (23, 17, ".2"), (28, 18, ".done")): m.prop("made/sm-stone", x, y, 1, solid=0, when={"not": f + k_}); m.prop("made/sm-stone:lit", x, y, 1, solid=0, when={"flag": f + k_})
    m.rect(5, 18, 14, 22, ","); m.rect(33, 18, 41, 22, ","); m.rect(5, 20, 14, 20, "L"); m.rect(33, 20, 41, 20, "L"); m.covered += [[x, 20] for x in (*range(5, 15), *range(33, 42)) if x not in (9, 10, 37)]; m.rect(9, 18, 10, 22, ":"); m.rect(37, 18, 37, 22, ":")
    for x in (5, 11, 33, 38): m.prop("made/sm-rill4:dry", x, 20, 4, solid=0, dy=.25, flat=True, when={"not": "glQanat"}); m.prop("made/sm-rill4", x, 20, 4, solid=0, dy=.25, flat=True, when={"flag": "glQanat"})  # the channels, dry until the qanat runs
    m.rect(6, 18, 8, 18, "m"); m.rect(11, 22, 13, 22, "m"); m.rect(34, 22, 36, 22, "m"); m.rect(39, 18, 41, 18, "m")
    for x in (20, 27):
        for y in (25, 27): m.prop("made/sm-cypress", x, y, 1.1, solid=1)
    for x, y in ((4, 17), (15, 17), (32, 17), (42, 17), (4, 23), (15, 23), (32, 23), (42, 23)): m.prop("made/sm-cypress", x, y, 1.1, solid=1)
    for x, y, s in ((6, 19, 1), (12, 19, 2), (39, 22, 3), (34, 19, 1)): m.prop(f"made/sm-pome:{s}", x, y, 2.1, solid=2)
    m.prop("made/sm-rings", 17, 17, 1.9, solid=2); m.prop("made/sm-rings", 28.1, 17, 1.9, solid=2)
    for x in (8, 13): m.prop("made/sm-paper", x, 31, 3.5, solid=4)
    jars(m, 9, 27); m.prop("made/sm-seat:1", 33, 31, 2.7); m.prop("made/sm-seat:5", 28, 31, 2.7); m.prop("made/crates", 40, 31, 2)
    for x, y in ((21, 24), (26, 24), (21, 29), (26, 29), (18, 21), (29, 22), (12, 10), (12, 14)): m.prop("made/sm-lamp", x, y, 1)
    # the star terrace: up the steps, top right, for looking at the sky
    m.rect(33, 3, 45, 6, ":"); m.wall(33, 7, 45, 7); m.rect(32, 3, 32, 7, "S"); m.stairs(40, 7, 41, 7); m.prop("made/sm-rings", 36, 5, 1.8, solid=2); m.prop("made/sm-seat:0", 42, 4, 2.7); m.prop("made/sm-lamp", 34, 4, 1); m.prop("made/sm-lamp", 39, 4, 1)
    # and rough ground behind, with palms
    for x, y, s in ((2, 6, 1), (18, 5, 1), (21, 5, 3), (27, 5, 2), (30, 8, 3), (3, 12, 2), (17, 9, 3), (45, 22, 1), (2, 26, 2), (44, 9, 1)): m.prop(f"made/sm-palm:{s}", x - .9, y, 2.8, solid=0); m.put(x, y, "L"); m.covered.append([x, y])
    [rock(m, x, y) for x, y in ((24, 4), (30, 5), (45, 12))]; m.rect(32, 9, 43, 11, ","); m.prop("made/sm-pool:dry", 35, 11, 4.2, solid=4, deep=2, when={"not": "glQanat"}); m.prop("made/sm-pool", 35, 11, 4.2, solid=0, when={"flag": "glQanat"}); m.prop("made/sm-pome:2", 32, 11, 2.1, solid=2); m.prop("made/sm-pome:3", 41, 11, 2.1, solid=2); m.dots("m", (34, 9), (40, 9), (33, 9))  # the scholars' own little garden

    C.room("observatory", "Inside the Observatory", ["k_kkkkk_k", "_________", "__t___t__", "_________", "_________", "t_______t", "_________", "_________"]); C.room("library", "The House of Borrowed Books", ["kkkk_kkkk", "_________", "_tt___tt_", "_________", "kk_____kk", "_________", "_________"])
    C.room("school", "The School of the Missing Thing", ["kk___kk", "_______", "_t_t_t_", "_______", "_t_t_t_", "_______"]); C.room("paper", "The Paper Makers", ["ww_kk_c", "_______", "_tt__x_", "_______", "x_____x", "_______"]); C.room("lens", "The Bent-Light Workshop", ["kk_kk", "_____", "_tt__", "_____", "x____"])

    sign(m, "<THE LANES", 3, 10); sign(m, "CARAVAN GATE>", 45, 25); sign(m, "WATER GARDEN", 21, 31)
    P = C.person
    P("mahvash", "in:observatory", 4, 2, "sm-woman3", "Mahvash, Mistress of the Stars", ["Shh. The stars are asleep. They're up all night, you know."])
    P("starclerk", "in:observatory", 7, 4, "sm-man5", "Kourosh, who writes down stars", ["One thousand and twenty-two. That's how many stars there are in the great star book. I'm checking every single one, and how bright it is.", "This smudge isn't a star. It's a little cloud. We don't know what it is yet.", "L:I do! That's a galaxy. It's BILLIONS of stars, really, really far away.", "*Kourosh sits down on the floor for a bit."])
    P("librarian", "in:library", 4, 1, "sm-gran1", "Khanom Dana, who minds the books", ["We send people all over the world to borrow books. Then we copy them out, in our own words, and send them back.", "That's how a good idea stays alive. You pass it on. Like a cold. But better."])
    P("reader", "in:library", 5, 3, "sm-kid2", "Omid, who has read the end first", ["Don't tell anyone, but I always read the last page first. In THIS one, they find it in the well."], warm=True)
    P("teacher", "in:school", 3, 1, "sm-woman4", "Mistress Farzaneh, who teaches numbers", ["When we don't know a number, we just call it \"the Thing\". Then we chase it till it's got nowhere to hide."])
    P("pupil", "in:school", 5, 3, "sm-kid3", "Arash the small, doing sums", ["If I have three pomegranates and I give you one, what have I got?", "L:Two?", "A sad face. I love pomegranates."], warm=True)
    P("yahya", "in:paper", 3, 1, "sm-elder1", "Master Yahya the paper maker", ["Old shirts! Torn sheets! Socks! We soak them, and bash them to mush, and scoop the mush up on a flat sieve. When it dries: paper.", "So be nice to your vest. One day it could be a poem."])
    P("lensgrinder", "in:lens", 3, 1, "sm-man3", "Haytham, who bends light", ["Light goes in straight lines. But push it through a fat bit of glass, and it bends.", "You don't see with a beam that comes OUT of your eyes, you know. People used to think so. Light bounces off things and comes IN.", "*Lee stares very hard at a biscuit. No beam. Fair enough."])
    P("dialman", OB, 28, 20, "sm-man1", "Iraj, who sweeps the sundial", ["The best clock in the world. It never needs winding up, and it's never once been wrong.", "L:What about at night?", "At night it has a rest. Like everybody else."])
    P("gazer", OB, 38, 5, "sm-woman2", "Parvaneh, on the star terrace", ["Do you know the stars called Aldebaran, and Altair, and Deneb? Those are old desert words. \"The follower.\" \"The flying one.\" \"The tail.\"", "People here looked up, and gave them names, and the names went all round the world."])
    P("sleeper", OB, 44, 5, "sm-man6", "A star-gazer, fast asleep", ["*He's fast asleep with a telescope-shaped thing under his arm. It's a rolling pin. It has been a very long night."])
    P("dryer", OB, 12, 30, "sm-woman5", "Nargol, hanging up paper", ["Don't sneeze! That's two hundred pages. If the wind gets up, the whole city gets a letter with nothing in it.", "When it's dry, I rub each one with a smooth stone till it shines. Then the pen slides."])
    P("gardener2", OB, 10, 19, "sm-elder3", "Baba Rahim, who waters in straight lines", ["Straight lines, four corners, one stream in the middle. If you're lost in the desert, it's nice to come home to something tidy."])
    P("arguer1", OB, 18, 23, "sm-gran2", "A scholar", ["The earth is a ball! When there's an eclipse, its shadow on the moon is always round.", "And we've measured how big it is. With a mountain, a sunny day and some very careful sums."])
    P("arguer2", OB, 19, 23, "sm-man2", "Another scholar", ["I AGREE with her. I just like shouting."])
    P("bird", OB, 35, 30, "sm-kid4", "Taraneh, folding", ["I'm folding a hundred birds. This is a hundred and four. I can't stop."], warm=True)
    C.shop("gl-paper", "yahya", "The Paper Makers", "Every sheet used to be somebody's trousers.", [["gl-paperbird", 65], ["gl-loupe", 60], ["sherbet", 12]], "Master Yahya sells paper birds and little lenses, and keeps sherbet for thirsty scholars.")
    C.shop("gl-lenses", "lensgrinder", "The Bent-Light Workshop", "Mind the rainbows.", [["gl-lens", 68], ["gl-quartz", 108], ["gl-desertrose", 72]], "Haytham sells lenses, crystals, and desert roses that never need watering.")

    C.board("obboard", OB, 30, 24, ["*THE THREE SHADOW STONES. Look at the great sundial. Touch the stone its shadow points to. Then watch the sun go round, and do it again. And again.", "*A HINT, because people keep asking: a shadow always points AWAY from the sun.", "*Tonight: STARS. Tomorrow night: MORE STARS. Bring a cushion."])
    # the shadow stones: the sun comes up in the east, so the morning shadow points west; at noon, north; in the evening, east
    G = C.G; f = "city.shadow"; iff, sett = G["iff"], G["sett"]; said = lambda *t: C.lines(None, list(t))
    C.thing("stonew", OB, 19, 19, "The west stone", [iff({"flag": f + ".done"}, said("*The west stone is glowing, warm and steady."), said("*Lee puts his hand on the west stone. The sun comes up in the EAST, so the morning shadow falls this way. It starts to glow.", "*And look! The sun slides up the sky, and the shadow on the great sundial swings round.") + [sett(**{f + ".1": True, f + ".2": False})])])
    C.thing("stonen", OB, 23, 17, "The north stone", [iff({"flag": f + ".done"}, said("*The north stone is glowing, warm and steady."), [iff({"flag": f + ".1"}, said("*Noon! The sun's as high as it goes, and the shadow's as short as it gets. The north stone glows too.", "*Down slides the sun, and round goes the shadow...") + [sett(**{f + ".2": True})], said("*Nothing. The shadow isn't pointing here. Not yet."))])])
    C.thing("stonee", OB, 28, 18, "The east stone", [iff({"flag": f + ".done"}, said("*The east stone is glowing, warm and steady."), [iff({"flag": f + ".2"}, said("*The sun goes down in the west, and the shadow stretches out east, long and thin. The last stone glows...", "*...and with a rumble, a little drawer slides out of the great sundial. It's full of old coins, and one crystal rose.") + [sett(**{f + ".done": True}), *C.gives([50, "gl-desertrose"])],
            said("*Nothing. The shadow isn't pointing here, and now all the stones have gone dark. Back to the morning!") + [sett(**{f + ".1": False, f + ".2": False})])])]); C.finds.append(f + ".done")
    F = C.find
    F("obback", OB, 23, 6, "*Right round the back of the observatory, somebody has dropped a whole week's pocket money. They must have been looking up.", 45)
    F("obpalms", OB, 7, 3, "*Behind the translators' house is a rock, and under the rock, a chest. Whoever hid it drew an X on it. Then they drew an arrow pointing at the X. Subtle.", 55, "sm-chest", "A chest with an X on it")
    F("obterrace", OB, 45, 3, "*The highest corner of the star terrace. Somebody left their midnight snack. Pebble bread, wrapped in a star map.", "pebblebread")
    F("obpaper", OB, 17, 31, "*Behind the drying paper, a page has blown off. It says: DEAR FINDER, HAVE THESE. SIGNED, THE WIND.", 30)
    F("obgarden", OB, 41, 21, "*In the far corner of the garden, where the bees go, is a honey salve. The bees seem very proud of it.", "salve")
    F("obbook", "in:library", 8, 5, "*Somebody has used a coin for a bookmark. And another. And another. Whoever it was never got past page nine.", 20)
    C.wild(OB, "sand", 14, ["dune-strider", "sand-brineback"], "gl-spar6")


def gate(C):
    m = C.district(CG, "The Caravan Gate", stair=STAIR, start=(4, 11), fill="rock", edge="dunes", grade={"rock": ((216, 160, 96), 1, 1.0), "path": ((222, 180, 122), .5, .98), "cobble": ((214, 178, 128), .8, 1.05), "grass": ((150, 160, 80), .4, 1.0)}, quality=72)
    m.land(1, 1, 38, 32, "%", 1.0, 13); m.rect(2, 3, 37, 31, "%"); m.land(38, 12, 46, 25, "%", 1.4, 6); m.rect(37, 14, 40, 22, "%")
    m.rect(0, 10, 34, 11, "."); m.rect(0, 24, 34, 25, "."); m.rect(30, 0, 31, 24, "."); m.rect(31, 17, 42, 19, "."); m.rect(15, 12, 16, 23, ".")
    m.exit([(0, 10)], SM, 30, 18, "left"); m.exit([(0, 11)], SM, 30, 18, "left"); m.exit([(0, 24)], BZ, 46, 17, "left"); m.exit([(0, 25)], BZ, 46, 18, "left"); m.exit([(30, 0)], OB, 46, 26, "left"); m.exit([(31, 0)], OB, 46, 27, "left")
    # the city wall down the east side: up the steps, along the top, and a view over the dunes; the great gate in the middle
    for y0, y1, s in ((3, 14, 8), (22, 31, 27)):
        m.rect(35, y0, 35, y1, "S"); m.rect(36, y0, 37, y1, ":"); m.rect(38, y0, 38, y1, "S"); m.rect(35, y0 - 1, 38, y0 - 1, "S"); m.rect(35, y1, 38, y1, "S"); m.stairs(35, s, 35, s + 1, across=True)
    citywall(m, 3, 2, 29, 2); citywall(m, 3, 32, 34); citywall(m, 32, 2, 34, 1); [m.put(1, y, "S") for y in range(3, 33) if y not in (10, 11, 24, 25)]; m.hang("made/sm-arch:turq=OBSERVATORY", 28.6, 3, 4.8, -.05); m.rect(2, 31, 34, 31, "S")
    m.prop("made/sm-round", 35.2, 15, 2.7, solid=0); m.prop("made/sm-round", 35.2, 22, 2.7, solid=0); [m.put(x, 15, "S") or m.covered.append([x, 15]) for x in (35, 36, 37)]; [m.covered.append([x, 22]) for x in (35, 36, 37)]
    m.house("made/sm-caravanserai", 4, 8, 10, door=.5, deep=4, room="inn"); put(m, "stables", 16, 8, room="stables"); put(m, "vet", 24, 8, room="vet")
    put(m, "cistern", 4, 17, room="cistern"); put(m, "ropes", 9, 17, knock=["*Rope, rope, rope. One rope goes up through the ceiling. Somebody at the top shouts, \"DON'T PULL TH-\" Lee has pulled it."]); put(m, "guards", 32, 8, knock=["*The guards' house. Four helmets, four spears, and four pairs of very fluffy slippers."])
    put(m, "bakers2", 18, 16, knock=["*Travelling bread. It's baked hard, so it lasts for weeks. Lee knocks on the door with one. The door dents."]); put(m, "letters", 26, 16, room="letters")
    for n, x, y in (("arcade4:5", 22, 16), ("f2", 13, 17), ("f1", 21, 8)): fill(m, n, x, y)
    for name, x, y, k in (("red", 3, 22, "*A tent full of cushions. A tent full of snoring. The two things are probably connected."), ("blue", 9, 22, "*\"Come in, come in!\" says a voice. Then: \"No, wait. I've sat on the tent pole.\""), ("dark", 19, 22, "*This tent is woven from goat hair. When it rains, the hair swells up and shuts all the holes. Clever goats."),
                          ("green", 4, 29, "*Three old ladies are playing cards for buttons. One of them has ALL the buttons."), ("purple", 25, 29, "*A sign: LOST CAMELS FOUND. Under it, in smaller writing: HAS ANYBODY SEEN MY CAMEL?")): m.house("made/sm-tent-" + name, x, y, 4, door=.5, knock=[k], wide=1.12)
    [m.prop("made/sm-trough" + d_, x, y, 3.9, solid=n_, when=w_) for x, y in ((20, 12), (25, 21)) for d_, n_, w_ in ((":dry", 4, {"not": "glQanat"}), ("", 0, {"flag": "glQanat"}))]
    for x, y in ((9, 26), (22, 28), (30, 27)): m.prop("made/sm-fire", x - .15, y, 1.3, solid=0); m.put(x, y, "F"); m.covered.append([x, y])
    for i, (x, y) in enumerate(((20, 9), (28, 12), (29, 21), (14, 9))): m.prop(f"made/sm-hay:{i}", x - .1, y, 1.2, solid=0); m.put(x, y, "y"); m.covered.append([x, y])
    m.prop("made/sm-sacks", 13, 13, 2.1); m.prop("made/sm-sacks", 32, 12, 2.1); m.prop("made/sm-sacks", 11, 29, 2.1); jars(m, 2, 14)
    m.prop("made/sm-seat:1", 11, 27, 2.7); m.prop("made/sm-rack:2", 14, 30, 3.3, solid=3); m.prop("made/sm-rack:6", 19, 30, 3.3, solid=3); m.prop("made/sm-rolls:4", 31, 30, 2.2)
    for x, y, s in ((2, 5, 1), (29, 7, 2), (14, 21, 3), (33, 23, 1), (2, 30, 3), (33, 30, 2), (43, 15, 2)): m.prop(f"made/sm-palm:{s}", x - .9, y, 2.8, solid=0); m.put(x, y, "L"); m.covered.append([x, y])
    for x, y in ((29, 9), (32, 16), (34, 16), (34, 21), (7, 12), (17, 26), (12, 23)): m.prop("made/sm-lamp", x, y, 1)
    m.put(39, 23, "%"); [rock(m, x, y) for x, y in ((44, 21), (39, 13))]; m.hang("made/sm-pennantpoles:1", 18, 23, 5, -.05)

    for p, x, y, w in (("camel-sit", 21, 9, 2.9), ("camel-pale", 24, 19, 3.1), ("camel-dark", 8, 30, 2.9), ("camel", 40, 22, 3.1)): m.prop("made/sm-" + p, x, y, w, solid=3)  # the camel yards

    C.room("inn", "The Sleeping Camel Inn", ["b_b_c_b_b", "_________", "_________", "b_ttt___b", "_________", "yy_____xx", "_________"], rest=True); C.room("stables", "The Camel Stables", ["y_y_y_yy", "________", "yyy_____", "________", "x____yyy", "________"]); C.room("vet", "The Camel Doctor", ["kk_kk_", "______", "_tt__y", "______", "x_____", "______"])
    C.room("cistern", "The Water House", ["w_www_w", "_______", "x__xx_x", "_______", "_______", "_______"]); C.room("letters", "The Letter-writer's", ["kkk_k", "_____", "_tt__", "_____", "_____"])

    sign(m, "<OLD SQUARE", 3, 9); sign(m, "<GRAND BAZAAR", 3, 26)
    P = C.person
    P("darya", CG, 6, 19, "sm-darya", "Darya, who sells water", [])
    P("gatewatch", CG, 33, 20, "sm-man3", "Captain Bahador of the gate", ["Out there? Sand. Then more sand. Then, for a change, sand.", "One day's walk, and there's an inn. One more day, there's another. All the way across. That's what an inn like ours is FOR."])
    P("wallman", CG, 36, 6, "sm-elder2", "Old Shapur, who watches the dunes", ["Listen. On a hot dry day, when the sand slides, that big dune SINGS. Mmmmmmm. Deep, like a giant humming.", "L:Is it a monster?", "It's just sand! Millions of round grains, all rubbing past each other at once. I used to be scared. Now I hum along."])
    P("mirab", CG, 36, 24, "sm-elder1", "Behrooz, the old water-master", ["You can see the whole city from up here. You can see everybody's empty jars."], when={"not": "quest.smjars.4"})
    P("walkid", CG, 37, 27, "sm-kid1", "Laila, waiting for the caravan", ["My mum's on the night caravan. She's bringing me a present. See that big dune? She'll come round that.", "I'm not worried. I've just come to look. Every day. At the same time."], warm=True)
    P("rostam", CG, 18, 13, "sm-man2", "Rahman the camel driver", ["Eleven days on a camel. ELEVEN. Do you know which bit of me hurts? All of it. But one bit more."])
    P("hamid", CG, 26, 24, "sm-kid2", "Hamid, the proudest boy in Sunmarch", ["This is Pudding. She is the best camel in the world. She has bitten nearly everybody."])
    P("pudding", CG, 28, 24, "sm-camel2", "Pudding the camel", ["*Pudding looks at Lee. She chews. She looks at Charlee. She chews the other way.", "*Then she blows a very large raspberry."], warm=True, when={"not": "quest.smcamel.3"})
    P("pudding2", CG, 29, 24, "sm-camel5", "Pudding, the most beautiful camel in the world", ["*Pudding turns her head, very slowly, so that Lee can see her best side. Then the other side. That's her best side too."], warm=True, when={"flag": "quest.smcamel.4"})
    # the contest: a carpet, a crowd and a rival, only while it's on
    on = {"flag": "quest.smcamel.3", "not": "quest.smcamel.4"}
    for x in (18, 22): m.prop("made/sm-runner", x, 25, 4, solid=0, dy=0, flat=True, when=on)
    P("fan1", CG, 22, 26, "sm-woman1", "Somebody in the crowd", ["Ooh, look at her EYELASHES."], when=on)
    P("fan2", CG, 24, 26, "sm-kid4", "A very small fan", ["PUDDING! PUDDING! PUDDING! ...I came for the pudding. What's everybody looking at?"], warm=True, when=on)
    P("fan3", CG, 25, 26, "sm-man1", "A nervous man", ["That's my hat she's looking at. Why is she looking at my hat?"], when=on)
    P("rival", CG, 18, 24, "sm-camel3", "Thursday, who also wants to win", ["*Thursday has come second eleven years in a row. There has never been a first."], warm=True, when=on)
    P("judge", CG, 20, 26, "sm-gran3", "The camel judge", [C.G["iff"](on, C.lines("sunmarch-judge", ["Is that her? On the carpet, in the hat? Oh my. Go and stand by her, and we'll begin."]), C.lines("sunmarch-judge", ["I have judged camels for forty years. I've been sneezed on by the very best."]))])
    P("camelA", CG, 23, 13, "sm-camel1", "A camel called Tuesday", ["*Camels walk both left legs first, then both right legs. So riding one feels like being in a small boat.", "*Tuesday sways, just standing still. She's practising."], warm=True)
    P("camelB", CG, 18, 18, "sm-camel4", "A camel called Wednesday", ["*Wednesday has two rows of eyelashes, and can shut her nose. Both are for keeping out sand.", "*She is shutting her nose now. It may be because of Charlee."], warm=True)
    P("camelC", CG, 40, 16, "sm-camel3", "A camel ready to go", ["*Big, soft, flat feet. They spread out, so she doesn't sink in the sand. Snowshoes, for a desert."], warm=True)
    P("caravan", CG, 41, 20, "sm-woman1", "Banafsheh, packing for the desert", ["See the last camel? She wears the bell. While I can hear it, I know nobody's been left behind. If it stops, we ALL stop.", "Rule one: check your boots for scorpions. Rule two: check your BED for scorpions. There isn't a rule three. You're already awake."])
    P("zari", CG, 8, 26, "sm-gran1", "Maman Zari, who feeds the caravans", ["Barley, beans, herbs, noodles. One pot, forty drivers, no leftovers. Last week they ate the ladle."])
    P("sandman", CG, 25, 11, "sm-elder3", "Mirza, who collects sand", ["Red sand. White sand. Pink sand. This jar's from the far side of the desert. This jar's from my shoe.", "Look at it close up, and every grain is a tiny jewel. I've got nine million jewels. I'm the richest man in Sunmarch."])
    P("twinA", CG, 11, 24, "sm-kid4", "Azadeh, digging", ["I'm digging to the other side of the world. I started yesterday.", "*The hole is as deep as a bucket. In fact it has a bucket in it."], warm=True)
    P("innkeep", "in:inn", 5, 2, "sm-woman5", "Mother Homa of the inn", ["Travellers sleep here, camels sleep there. Sometimes they get mixed up. We don't talk about it.", {"heal": True}, "*Lee has a lie-down and a bowl of soup. Everyone feels a great deal better."])
    P("guest", "in:inn", 7, 4, "sm-man5", "A traveller with sand in his ears", ["I've walked for forty days. I've seen the singing dunes, and a lake that wasn't there.", "L:A mirage! It's really the sky. Hot air by the ground bends the light.", "I KNOW that now. I was already in my swimming trunks."])
    P("stablegirl", "in:stables", 4, 2, "sm-woman7", "Roxana, who runs the stables", ["Camels don't smell. YOU smell. That's what they told me to tell you."])
    P("doctor", "in:vet", 3, 1, "sm-woman2", "Doctor Mehri, camel doctor", ["Say aah. ...Not you. The camel. ...No, really not you.", "Camels chew their food, swallow it, then bring it back up and chew it again. So don't stand in front of one that's just had lunch."])
    P("writer", "in:letters", 3, 1, "sm-man4", "Faramarz, who writes other people's letters", ["People tell me what they want to say, and I write it down nicely. This one's from a camel driver to his mum.", "\"Dear Mum. Sand. Love, Yusuf.\" I've made it a bit longer."])
    C.shop("gl-caravan", "zari", "Maman Zari's Cook-tent", "Eat now. The desert doesn't do lunch.", [["pebblebread", 16], ["dates", 9], ["salve", 15], ["gl-robe", 135]], "Maman Zari sells food for the road, and loose robes to keep the sun off.")
    C.shop("gl-camel", "doctor", "The Camel Doctor", "It works on people too. Mostly.", [["salve", 13], ["willowbark", 9], ["bandage", 5], ["gl-camelbell", 52]], "Doctor Mehri sells salves, bandages and bells.")
    # words that depend on whether the qanat is running
    fix = lambda who, yes, no: next(a for a in C.actors if a["id"] == f"sunmarch-{who}")["talk"][0]["else"].insert(0, wet(C, who, yes, no))
    fix("darya", ["The water's back! I can sell it again! I mean, share it. I mean, sell it cheaply."], ["The well's dry, so every drop counts. We've still got what's in the water house. It's dark and cool in there, and the water keeps for months."])
    fix("mirab", ["Don't you start. \"The water's back, Behrooz! Come down, Behrooz!\" I've heard it all before."], ["I looked after the water for forty years. Then a grey ship came over, and it stopped. Just like that. I'm not coming down till it's back."])
    fix("bathman", ["Fresh water, all the way from the mountains! In you go. Mind the elbows."], ["No new water till the qanat runs. This is last week's. We're all sharing it. It's mostly elbows."])
    fix("gardener2", ["Listen! The channel's full again. Hear it? It's saying hello to everybody."], ["The channel's dry. So I carry a cup to each tree. One each. The big one's sulking."])

    C.board("cgboard", CG, 12, 12, ["*TODAY: THE MOST BEAUTIFUL CAMEL IN THE WORLD. A contest! See the judge, by the tents. No biting.", "*LAST YEAR'S WINNER: nobody. It bit the judge.", "*WANTED: a cook. The last one was eaten. SORRY: that should say, the last ONION was eaten."])
    C.thing("view", CG, 37, 9, "The view over the dunes", ["*From up here, the desert goes on for ever. The wind has combed it into long, long waves.", "*The dunes are walking. The wind blows sand up one side, and it slides down the other. A few steps every year. They're in no hurry."])
    F = C.find
    F("cgwall", CG, 36, 4, "*The very end of the city wall. A soldier must have sat here, a long time ago. He left a little row of coins, and a drawing of a camel with a rude face.", 50)
    F("cgsouth", CG, 36, 30, "*At this end of the wall there's a chest, bolted shut. The bolt is made of cheese. Charlee opens it.", 55, "sm-chest", "A chest on the wall")
    F("cgdune", CG, 45, 18, "*Out past the gate, half buried in the first dune: a crystal, shaped just like a rose. It grew there, all by itself, in the sand.", "gl-desertrose")
    F("cgtents", CG, 2, 28, "*Behind the last tent, somebody has buried a jar to keep it cool. Rose sherbet! Lee buries the empty jar again, very politely.", "sherbet")
    F("cginn", CG, 15, 5, "*Behind the inn is where the camels keep things they've taken from people. Three hats, one shoe, and somebody's purse.", 40)
    F("cgbales", CG, 34, 14, "*Something has rolled down behind the guard house. It's a honey salve, and it's been hiding from the guards.", "salve")
    F("cgstall", "in:stables", 7, 3, "*Something in the hay goes clink. Camels don't clink.", 25)
    C.wild(CG, "sand", 14, ["sand-brineback", "dune-strider"], "gl-spar6")


def ships(C, who, dry, back, armada, after, only=False):
    """What somebody says first about the grey ships: while the well is dry; once it's back; once the Armada has gone west; after the end."""
    late = [f"g{i}" for i in range(72, 109)]; a = next(a for a in C.actors if a["id"] == f"sunmarch-{who}"); iff = C.G["iff"]; L = lambda t: C.lines(a["id"], t)
    line = iff({"stage": ["g109", "g110"]}, L(after), [iff({"stage": late}, L(armada), [iff({"flag": "glQanat"}, L(back), L(dry))])])
    if only: a["talk"] = [iff({"stage": ["g109", "g110"]}, L(after), [line, *a["talk"]])]; return  # at the end they say that and nothing else
    (a["talk"][0]["else"] if "else" in a["talk"][0] else a["talk"]).insert(0, line)


SIGN = {"carpets": "cloth", "spices": "jars", "teahouse": "tea", "potter": "pots", "bread": "bread", "scales": "weights", "coppers": "copper", "cats": "cat", "badgir": "wind", "rose": "rose", "granny": "soup", "chess": "knight", "poet": "quill", "bath": "drop", "music": "lutes", "observatory": "star",
        "library": "books", "school": "sum", "paper": "paper", "lens": "glass", "inn": "bed", "stables": "camel", "vet": "bottles", "cistern": "drop", "letters": "letter"}
def signs(C):
    """A picture sign hung beside every door that opens."""
    for room, (mid, x, y) in C.doors.items():
        m = C.maps[mid]; far = 1.0 if room == "observatory" else .62; m.hang(f"made/sm-shopsign:{SIGN[room]}", x + far, y, 1.05, 1.15)


def grey(C):
    ships(C, "wallman", ["A grey ship sat over the mountains for a whole week. It let something down on a rope. And then, no water."], ["It's gone! North, over the pass. It didn't even wave. I waved. I've been brought up properly."], ["Every grey ship I ever counted went over last night, going west. I ran out of fingers. Then I ran out of toes."], ["Nothing up there but birds. I count those now. They're much harder. They won't keep still."])
    ships(C, "counter", ["When the grey ships went over, the whole bazaar went quiet. In sixty years, I'd never heard it quiet."], ["Hear that? Shouting! Arguing! Somebody's dropped a tray! Isn't it LOVELY?"], ["Some people have packed their bags. Not me. If the grey comes, it'll find me here, in the middle, with a cup of tea."], ["Everybody I know has walked past today. Every one of them. I've been counting."])
    ships(C, "gazer", ["When a grey ship goes over at night, the stars go out, one by one, and come back on again. That's how I know where they are."], ["No grey ship tonight! I'll see all my stars again. I'm going to say good evening to every single one."], ["So many ships. For a whole hour I couldn't see a single star. I sat here and said their names instead."], ["All the stars are back. I've checked. Twice. It took all night, and I didn't mind a bit."])
    ships(C, "courtgran", ["A grey ship's shadow is cold. It went right across the courtyard, and all the birds stopped."], ["The birds are singing again. Too early, and rather loudly. I've decided to like it."], ["We sit out here together now, in the evenings, the whole street. It's harder to be frightened in a crowd."], ["We still sit out here together. We were only going to do it till the ships went. Then nobody wanted to stop."])
    ships(C, "walkid", ["Mum says the caravans go the long way round now, so the grey ships can't see them. It takes AGES."], ["Now the wells are full, the caravans can come the quick way. So it might be today!"], ["The grown-ups are whispering. When they whisper, I look at the big dune even harder."], ["She CAME! She came round the big dune, just like I said! She's having a sleep. I'm guarding her."], only=True)


def remember(C):
    """What people say once every jar is full."""
    for who, t in (("bibigol", ["Behrooz comes to dinner every night now. Three bowls! He says he can hear the rice cooking."]), ("baker", ["Behrooz sinks his bowl, and I knead my dough. Bloop, thump. Bloop, thump. We're nearly a band."]), ("wallman", ["It's quiet up here without Behrooz. He moaned all day long. I do miss it."])):
        a = next(a for a in C.actors if a["id"] == f"sunmarch-{who}"); a["talk"] = [C.G["iff"]({"flag": "sunmarch.done", "not": f"heard.{who}"}, C.lines(a["id"], t) + [C.G["sett"](**{f"heard.{who}": True})], a["talk"])]


def quests(C):
    # ---- the story's own thread: Azar sends Lee; the water is back, but it still has to be shared
    C.recruit("pouri", "Pouri", "Trader", "back", ["r.speech", "r.sling"], "trade", "sm-pouri", ("talker", ["presence"], ["might"]))
    C.quest("smjars", "Every jar in the city", "pouri", ["Did Azar send you? Good. The water's back, and look! Every jar in the street's still EMPTY.", "People are scared. They think the grey ships will come and take it again. So they all want to grab it at once, or they won't touch it at all.", "There's only one man who knows how to share water out. Behrooz, the water-master. He went up on the city wall when the well ran dry, and he hasn't come down."],
        [dict(todo="Find Behrooz, the old water-master. He's up on the south end of the city wall, at the Caravan Gate.", who="mirab", talk=["The water's back? I've been told that eleven times. Eleven times I ran down those steps. Eleven dry wells.", "L:Didn't anybody come up and sit with you?", "They were busy being frightened. I don't blame them.", "L:...Somebody should have come up.", "*He looks at Lee for quite a long time.", "I'll believe it when I taste it."]),
         dict(todo="Fill a cup with new water, for Behrooz. The camels' trough at the Caravan Gate has a spout, near the dark tent.", at=(CG, 24, 21), look="glint", name="The spout by the trough", talk=["*Clean, cold water is pouring out of the spout. It makes Lee's fingers ache. Four camels watch him fill the cup.", "*Then he carries it very, very slowly, with his tongue sticking out. One of the camels does the same."]),
         dict(todo="Take the cup to Behrooz, up on the city wall (Caravan Gate, south end).", who="mirab", talk=["*He sips it. He shuts his eyes. He doesn't say anything at all.", "Mountain water. ...Right. RIGHT! Where's my bowl?", "*It's a little copper bowl, with a tiny hole in the bottom. He floats it in a bucket. It fills up, slowly, slowly... and sinks. Bloop.", "One bloop, one turn. That's how we've always shared the water. Nobody can argue with a bowl. We've got twelve bloops before dark, and three thirsty streets."],
              ask=("Three streets, twelve bloops, and everybody gets the same. How many each?", "4", ["3", "12"], ["Four each! Twelve shared by three. Now go and tell them it's their turn. Tell them there's no need to push.", "I'll be at the big fountain, in the bazaar. That's where the bowl goes.", "*He picks up his chair. He looks at the steps for a moment. Then he goes down them.", {"fade": "Down off the wall, at last."}], "Hmm. Then somebody goes thirsty, or we run out of bloops. Share twelve out between three.")),
         dict(todo="Tell three streets it's their turn for water: Baba Rahim the gardener (Observatory Quarter), Bibi Gol (a pot on her sign, the Lanes, left), and Nader the baker (a loaf on his sign, Grand Bazaar, left).", parts=[
            dict(who="baker", talk=["Four bloops? For us? I thought the big houses would take it all!", "I'll only need three. No, really. Give one to the camels. They've been very good about it."]),
            dict(who="bibigol", talk=["Behrooz is DOWN? Off the WALL? Has he eaten?", "*She fills a jar with water, and then a much bigger one with soup."]),
            dict(who="gardener2", talk=["Four bloops. Listen to it go! In at the top, and every tree gets a drink, one after another, all the way down.", "That's the clever bit. The first tree can't keep it. It has to let it go by."])]),
         dict(todo="Go and tell Behrooz it worked. He's by the fountain, at the bottom of the Grand Bazaar.", who="mirab2", talk=["Hush. Listen. Hear that? Jars. Filling up. All over the city.", "It's a funny thing about water. Everybody grabs, and there isn't enough. Everybody takes a turn, and there's some left over.", "You came up all those steps, boy. Nobody else did. If you ever light that great lamp of yours for US, we'll come. And I'll bring the water. Cold. For everybody."])],
        ["Every jar! Every single jar, right down to the wonky ones! And NOBODY pushed!", {"set": {"sunmarch.done": True}}, "Behrooz says he'll come, if you ever light that lamp for us. Well, so will I. I've got four hundred jars, and I know where to get camels."], [90, "gl-starlamp"],
        ["He goes home for his dinner now. Every night. Bibi Gol makes sure of it."], yes="I'll find him", recruit="pouri", when={"flag": "glQanat"},
        wait=["Everything in this street belongs to somebody else. It just doesn't know it yet.", "Jars for sale! Lovely jars! Nothing to put IN them, till the well runs again. That's why they're cheap."],
        join="Your lighthouse needs a trader. And it's the biggest lamp there is. If things go grey, I want to be standing next to the lamp.", join_later=["If you ever run a big place, with lots of things to buy, come and get me. You'd be robbed without me."])

    # ---- a shadow and a star ----
    C.quest("smshadow", "Follow the shortest shadow", "mahvash", ["My teacher's teacher's teacher hid something in this city, and left a riddle. Nobody's solved it. I've tried for twenty years.", "I'm very good at stars. I'm terrible at riddles. It starts at the great sundial, just outside. Would you like a go?"],
        [dict(todo="Look for the riddle on the great sundial, outside the observatory.", at=(OB, 24, 21), look="glint", name="Tiny writing on the sundial", talk=["*Round the rim, in letters as small as ants: \"WHEN I AM SHORTEST, FOLLOW ME.\"", "L:It's a shadow! A shadow's talking!"],
              ask=("When is a shadow shortest?", "At noon, when the sun is highest", ["In the early morning", "At sunset"], ["L:The sun's nearly on top of you, so your shadow's all squashed up by your feet. Noon!", "L:But which WAY does it point? I need somebody who really, really knows about shade."], "*Lee thinks about the last time his shadow was long and thin. That was near bedtime. So when is it short?")),
         dict(todo="Ask somebody who follows the shade all day long. He sits in the big courtyard, in the Lanes of the Wind Towers.", who="shade", talk=["Which way does the noon shadow point? Ha! At LAST. Somebody's asked me something.", "The sun climbs up in the east, goes across the SOUTH, and slides down in the west. Now you tell me."],
              ask=("Where does the shadow point at noon?", "North, away from the sun", ["South, at the sun", "Round and round"], ["North! Every single day. I've checked. I've had time.", "And if you want a place to start from, start where the four ways meet, in the bazaar. That's where everything starts."], "No, no. The sun's in the south, my friend. And a shadow always runs AWAY from the sun.")),
         dict(todo="Start in the middle of the Grand Bazaar, where the four lanes meet. Go north, up to the gate, and look by the towers.", at=(BZ, 25, 7), look="glint", name="A brick with a sun on it", talk=["*North from the crossing. Past the tea. Past the lamps. And there, low down by the tower: a brick with a sun on it.", "*It slides out. Behind it is a round brass box, shut tight. On the lid is a picture of the night sky, and one star is missing.", "*\"WHICH OF US NEVER MOVES? SHOW ME THE STAR, FROM THE HIGHEST SEAT.\""]),
         dict(todo="Take the box up to the star terrace (Observatory Quarter, top right).", at=(OB, 36, 6), look="glint", name="The brass rings on the terrace", talk=[{"fade": "Night, on the star terrace."}, {"set": {"light": "night"}}, "*The stars come out. It gets cold. Charlee makes a good blanket.", "*Slowly, slowly, the whole sky turns, like a wheel. Because the EARTH is turning. But one star, right in the middle of the wheel, stays still.", "L:That's the one! But there are THOUSANDS up there. How do I find it?"],
              ask=("How does Lee find the star that never moves?", "Find the Plough, and follow the line its last two stars make", ["Pick the brightest one", "Shut his eyes and point"], ["*Up from the end of the Plough, five times as far again... there! The North Star.", "*Lee presses the North Star on the lid. Click.", "*Inside, on blue velvet, is a brass astrolabe, no bigger than a biscuit. A whole sky you can hold in your hand.", {"fade": "Morning."}, {"set": {"light": "day"}}], ["*Lee watches that one for a while. It slides across the sky with all the others. Bother.", "*He's sure he saw a picture of the way to find it. It was on the wall, in the observatory.", {"fade": "Morning. Lee comes down for breakfast."}, {"set": {"light": "day"}}]))],
        ["An astrolabe! With it you can find the time, and the way home, and how tall a tower is, just by looking at a star.", "*She looks at it for a long time. Then she gives it back.", "It's not for me. It was for whoever followed the shadow. She'd have liked you."], [70, "gl-astrolabe"],
        ["Twenty years! And it was behind the TEA HOUSE."], yes="I love riddles")

    # ---- a mystery with a true answer: who's drinking the water? ----
    C.recruit("darya", "Darya", "Water-finder", "front", ["r.bucket", "r.tonic"], "heal", "sm-darya", ("healer", ["wits"], ["presence"]))
    C.quest("smwater", "Who's drinking the water?", "darya", ["There's a THIEF. Every night I fill my big clay jars, right up to the top. I put the lids on. I lock the door.", "And every morning, there's a cup missing from every jar. Lids on. Door locked. Nobody's been in!", "I've got three suspects and no clues. Will you be my detective?"],
        [dict(todo="Look at the jars in the water house (the Caravan Gate, on the left, with two wind towers).", at=("in:cistern", 3, 2), look="glint", name="The clay jars", talk=["*Lee gets out his magnifying glass. It's really a bottle top. He looks through it anyway.", "L:Clue one. No drips on the floor. Clue two. The jar feels WET on the outside.", "L:Clue three. It's boiling hot today, but this water's freezing. That's funny. Who cooled it down?"]),
         dict(todo="Ask three experts: the potter (Grand Bazaar, top right), the stable girl (Caravan Gate), and the lady under the great wind tower (the Lanes).", parts=[
            dict(who="potter", talk=["Darya's jars? I made those. Plain clay, no glaze. Plain clay's full of holes, but they're much too small to see.", "Glaze is like a coat of glass. I put that on when I want to keep water IN. She said she wanted hers plain. She said the water tastes nicer."]),
            dict(who="stablegirl", talk=["Was it a camel? Ha! A thirsty camel can drink a hundred litres in ten minutes. That's a whole BATH.", "If a camel had got in, there wouldn't be a cup missing. There'd be a cup LEFT."]),
            dict(who="badgir", talk=["Feel the wind from the tower? Now lick your hand, and hold it up.", "*Lee licks his hand. It goes cold!", "When water dries up into the air, it takes some heat away with it. That's why we hang a wet mat under the tower. Cold air, for free!"])]),
         dict(todo="Go back to the jars in the water house, and work it out.", at=("in:cistern", 3, 2), look="glint", name="The clay jars", talk=["L:Tiny holes. A wet outside. Cold water. And drying takes the heat away..."],
              ask=("Who's drinking the water?", "The air! It soaks through the clay and dries up", ["A very small camel", "A ghost with a straw"], ["L:The water creeps out through the tiny holes. Then the hot wind dries it up. And that takes the heat away, and THAT'S what keeps the rest cold!", "L:The jar isn't being robbed. It's SWEATING. Just like us!"], "*Lee thinks about it. But there were no footprints. And why would a thief leave the water COLDER than he found it?"))],
        ["The AIR? It was the air the whole time? And that's why it's always so lovely and cold?", "*She pats the biggest jar, very gently.", "One cup a night. That's not stealing. That's wages."], [70, "gl-claycup"],
        ["I've told all my customers. \"One cup for the wind.\" They think it's a poem."], yes="I'll find the thief", recruit="darya",
        join="Salt water all round you, and not a drop to drink? You need somebody who knows about water. And who's nearly a detective.", join_later=["If you ever live somewhere with a really good mystery, send for me. I'll bring my own water."])

    # ---- something silly with a camel ----
    C.hat("sm-bonnet", "A pink camel bonnet, with holes for the ears", "Sunmarch, the most beautiful camel in the world")
    C.quest("smcamel", "The most beautiful camel in the world", "hamid", ["There's a beauty contest. For CAMELS. It's real! People come from all over. And Pudding's going to win.", "*Lee looks at Pudding. There's a sock in her mouth. It isn't her sock.", "She just needs... a bit of help. She needs tassels, a wash that smells nice, and a song to walk in to. I can't leave her. She eats people's tents. Please?"],
        [dict(todo="Get Pudding ready: tassels (the mender in the carpet yard, Grand Bazaar), something that smells nice (the Rosewater House: a rose on its sign, the Lanes, top), and a song (the House That Hums: a lute on its sign, the Lanes, bottom left).", parts=[
            dict(who="knots", talk=["Tassels? For a camel? For PUDDING? She ate my chair!", "...Oh, all right. Red ones. And tell her I still want the chair back."]),
            dict(who="rosemaker", talk=["A whole CAMEL? You'll want the big bottle. You'll want the bucket.", "*She thinks a bit.", "You'll want the bucket and a very long brush."]),
            dict(who="lute", talk=["A song for a camel. Hmm. Camel drivers really do sing to their camels, you know. The camels walk in time to it.", "*He plays a slow, swaying tune. Clonk-a-clonk, clonk-a-clonk. Charlee walks round in a circle to it. It works!"])]),
         dict(todo="Give Pudding her wash, her tassels and her song. She's by the trough, next to Hamid.", who="pudding", talk=["*Lee scrubs. Hamid scrubs. Pudding smells of roses at one end. Nobody wants to do the other end. Charlee does the other end.", "*On go the tassels. On goes a hat. She looks in the trough and sees herself.", "*Pudding stops chewing. She lifts up her chin. She flutters both rows of eyelashes. She KNOWS."]),
         dict(todo="It's time! Go to Pudding on the red carpet, in front of the judge (Caravan Gate).", at=(CG, 23, 24), look="sm-camel5", name="Pudding, looking her best", talk=[{"mood": "funny"}, "*The music plays. Clonk-a-clonk. Pudding walks past the judge like a queen going to a very good party.", "*\"Lovely neck,\" says the judge. \"Good, droopy lips. Splendid feet. One last question, for the handler.\""],
              ask=("\"Why does a camel have such long, beautiful eyelashes?\"", "To keep the sand out of her eyes", ["To flirt with other camels", "To sweep the floor"], ["*\"Correct! Beautiful AND useful. The best things are both.\" The judge pins a gold ribbon on Pudding.", "*Pudding eats the ribbon.", {"sfx": "burp"}, "*The judge pins on another ribbon. Pudding eats the judge's list of winners.", "*\"Well,\" says the judge. \"That settles it. There's nobody else on the list.\""], "*The judge raises one eyebrow. Pudding blinks at Lee, slowly, as if she's trying to help. There's a lot of sand about."))],
        ["SHE WON! Pudding won! She's the most beautiful camel in the WORLD!", "*Pudding burps. It smells of roses and ribbon.", "She won't wear the bonnet now. She says she doesn't need it. Well, she sat on me. Do you know anybody very small, who likes hats?"], [80, "hat.sm-bonnet"],
        ["She wants to be looked at ALL the time now. If you stop looking, she sits on you."], yes="Anything for Pudding")

    # ---- the missing Thing: a chase after a number ----
    C.quest("smthing", "The missing Thing", "teacher", ["Do you like hide and seek? This is hide and seek with NUMBERS.", "I've hidden three of them, all over the city. Three friends of mine will each give you a puzzle. In every puzzle there's a number missing. We call it the Thing.", "Find all three Things, and bring them back to me. Then you can open my box."],
        [dict(todo="Find the three missing numbers: ask Madam Roshan at the scales (Grand Bazaar), Old Rostam at the chess board (a horse on the sign, the Lanes, left), and the letter-writer (a letter on the sign, Caravan Gate, in the middle).", parts=[
            dict(who="weigher", talk=["Ah, Farzaneh sent you! Look at the scales. On this side: one bag of nuts, and 2 loose nuts. On that side: 7 nuts. It balances perfectly."],
                 ask=("How many nuts are in the bag?", "5", ["9", "7"], ["Yes! Take 2 off THIS side and 2 off THAT side, and it still balances. So the bag is 5. Whatever you do to one side, do to the other."], "Hmm. Then it would tip over. Take the 2 loose nuts off. Now, to be fair, take 2 off the other side...")),
            dict(who="chessman", talk=["A puzzle? Good. It's still his move, so I've got time. I took some of my brother's pieces. Then I took the same again. Now I've got 8 of them."],
                 ask=("How many did he take the first time?", "4", ["8", "2"], ["Four! Two Things make 8, so one Thing is half of that. You're quick. Will you play my brother? I'd be so grateful."], "No. The same, twice, makes 8. So what's half of it?")),
            dict(who="writer", talk=["I've got one! Yesterday I wrote some letters. Today I wrote 3 more than that. And today I wrote 9."],
                 ask=("How many did he write yesterday?", "6", ["12", "3"], ["Six! And five of them just said \"send socks\"."], "No, no. Today was MORE. So yesterday was less. Take 3 away from the 9."))]),
         dict(todo="Take the three numbers, 5, 4 and 6, back to the school in the Observatory Quarter.", who="teacher", talk=["5, 4 and 6! Splendid. Now for the box. The lock wants one more number. Put all your Things together, and then take away what you started with."],
              ask=("5 and 4 and 6, all added up. And Lee started with nothing at all, so take away zero.", "15", ["14", "546"], ["*Click! The lid pops open.", "And don't laugh at zero. It means \"nothing\", and it's the cleverest number there is. Try writing a hundred without it."], "Ooh, close. Count it on your fingers. Borrow the dog's toes if you run out."))],
        ["Do you know what you've just done? ALGEBRA. That's an old word from round here. It means putting broken bits back together.", "A clever man wrote a book about it, long ago, and the whole world borrowed it.", "L:That was algebra? But it was FUN.", "Shh. Don't tell the others."], [60, "gl-scales"],
        ["The Thing is always hiding somewhere. That's what makes it fun."], yes="Hide and seek!")


# a room's own rugs and big things (picture, column, the row it stands on, width[, lift]), counted inside the walls; the rest of its
# furniture is worked out from its plan by sunmarch_rooms.py
ROOMART = {
    "carpets": [("gardenrug", 2.35, 4.6, 3.3), ("rack:1", .2, 2, 2.2), ("rack:4", 5.6, 2, 2.2), ("rack:2", .2, 4, 2.2), ("rack:5", 5.6, 4, 2.2)],
    "spices": [("kilim:6", 1.4, 4.7, 4), ("made/spices", 1.3, 2.1, 2.4)], "teahouse": [("rug:3", 2.6, 4.4, 2.8), ("seat:1", .1, 2, 2.4), ("seat:0", 5.5, 2, 2.4), ("seat:5", .1, 4, 2.4), ("seat:3", 5.5, 4, 2.4)],
    "potter": [("jars", .9, 2, 2.2)], "bread": [("kilim:2", 1.6, 4.6, 2.9)], "scales": [("rug:0", .95, 3.9, 3.1), ("balance", 1, 2, 3)], "coppers": [("rug:5", 1.7, 4.7, 3.6), ("copper", 1.7, 2, 2.6)],
    "cats": [("rug:3", 1.45, 4.6, 3.1), ("cat:6a6058", .08, .02, .85, .62), ("cat:e8dcc8", 5.08, .02, .85, .62), ("cat:b0785a", 4.05, 2.02, .9, .55)], "badgir": [("rug:1", 2.1, 4.7, 2.8), ("seat:6", -.1, 3, 2.2), ("seat:2", 4.9, 3, 2.2)],
    "rose": [("rug:5", 1.45, 4.6, 3.1)], "granny": [("kilim:0", 1.2, 4.7, 3.2), ("seat:3", .8, 2, 2.3)], "chess": [("rug:1", 1.9, 4.8, 2.2)], "poet": [("rug:5", 1.0, 3.9, 3)], "bath": [("pool", 1.55, 2, 3.9)], "music": [("kilim:2", 1.45, 3.9, 3.1)],
    "observatory": [("rug:1", 2.3, 6.6, 4.4), ("rings", 1.7, 2, 1.6), ("rings", 5.7, 2, 1.6)], "library": [("rug:0", 2.4, 5.7, 4.2)], "paper": [("paper", .8, 2, 2.4)], "lens": [("kilim:1", 1.15, 3.9, 2.7)],
    "inn": [("kilim:6", 2.4, 5.8, 4.2)], "stables": [("camel-sit", 0, 2, 3), ("camel-dark", 5, 4, 3)], "vet": [("rug:3", 1.45, 4.6, 3.1)], "cistern": [("jars", 0, 2, 1.4), ("jars", 2.75, 2, 2.4), ("jars", 5.6, 2, 1.4)], "letters": [("rug:6", 1.0, 3.9, 3)],
    "windtower": [("kilim:4", 1.55, 2.85, 2.6)], "bluedoor": [("rug:1", 1.55, 2.85, 2.6)], "brass": [("rug:0", 1.55, 2.85, 2.6), ("copper", .8, 2, 2.4)], "seedhouse": [("kilim:3", 1.55, 2.85, 2.6)],
}
def furnish(C): import sunmarch_rooms; sunmarch_rooms.dress(C, ROOMART)
