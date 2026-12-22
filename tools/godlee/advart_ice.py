"""The Bluedeep's own pictures (adv_bluedeep.py): ice, frost, the old expedition's things, and the mammoth in the ice.
advart.py loads this file. See them: python3 tools/godlee/advart.py sheet.jpg made/icepillar made/mammoth ..."""
import json, math
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
from scipy import ndimage as ndi
from cityart import INK, rgbof, shade, thing

ICE, PALE, DEEP, WOOD, BRASS, FELT = (142, 204, 232), (228, 246, 255), (58, 118, 168), (150, 104, 64), (214, 164, 70), (206, 190, 164)
P = lambda k, *pts: [(x * k, y * k) for x, y in pts]


def poly(im, k, pts, col, dark=.6, lite=1.25, line=4):
    xs, ys = [p[0] for p in pts], [p[1] for p in pts]; shade(im, ((min(xs) - .05) * k, (min(ys) - .05) * k, (max(xs) + .05) * k, (max(ys) + .05) * k), col, lambda m: m.polygon(P(k, *pts), fill=255), dark, lite, line)
def oval(im, k, x, y, a, b, col, dark=.6, lite=1.25, line=4): shade(im, ((x - a - .05) * k, (y - b - .05) * k, (x + a + .05) * k, (y + b + .05) * k), col, lambda m: m.ellipse(((x - a) * k, (y - b) * k, (x + a) * k, (y + b) * k), fill=255), dark, lite, line)
def over(im, fn, blur=0):
    """Draws see-through things on a layer of their own."""
    g = Image.new("RGBA", im.size, (0, 0, 0, 0)); fn(ImageDraw.Draw(g)); im.alpha_composite(g.filter(ImageFilter.GaussianBlur(blur)) if blur else g)
def shine(im, k, pts, a=170): over(im, lambda d: d.polygon(P(k, *pts), fill=(255, 255, 255, a)), k * .012)


@thing(1.2, 2.3)
def icepillar(im, d, k, _="1"):  # ice from floor to roof, grown drip by drip
    poly(im, k, [(.12, .06), (1.08, .04), (.92, .5), (.8, 1.0), (.86, 1.6), (1.04, 2.14), (.62, 2.24), (.14, 2.16), (.34, 1.6), (.4, 1.0), (.28, .5)], ICE, .62, 1.3, 5)
    for x, h in ((.2, .75), (.98, .85), (.5, .55)): poly(im, k, [(x - .08, .08), (x + .08, .08), (x, h)], PALE, .75, 1.1, 3)
    shine(im, k, [(.44, .2), (.56, .2), (.54, 1.0), (.5, 2.0), (.38, 2.0), (.46, 1.0)]); over(im, lambda q: [q.arc(((.3 - .02 * i) * k, (.5 + .33 * i) * k, (.92 + .02 * i) * k, (.72 + .33 * i) * k), 15, 165, fill=(*DEEP, 120), width=7) for i in range(5)])


@thing(1.1, .8)
def icestump(im, d, k, _="1"):  # where a pillar was, and will be again: a wet ring on the ice
    over(im, lambda q: (q.ellipse((.06 * k, .12 * k, 1.04 * k, .74 * k), fill=(*DEEP, 110)), q.ellipse((.17 * k, .2 * k, .93 * k, .66 * k), fill=(*ICE, 190)), q.arc((.1 * k, .14 * k, 1.0 * k, .7 * k), 190, 330, fill=(255, 255, 255, 220), width=9), q.ellipse((.42 * k, .34 * k, .68 * k, .5 * k), outline=(*DEEP, 150), width=6)))


@thing(1.6, 1.85)
def draught(im, d, k, col="4aa8e0"):  # a wheel on a brass pipe: red, warm air from the springs; blue, freezing air from above
    c = rgbof(col); warm = c[0] > c[2]; poly(im, k, [(.2, 1.3), (1.4, 1.3), (1.5, 1.8), (.1, 1.8)], (120, 128, 140)); poly(im, k, [(.6, .8), (1.0, .8), (1.0, 1.5), (.6, 1.5)], BRASS, .55, 1.3); q = ImageDraw.Draw(im)
    for w, f in ((.18, INK), (.11, c)):
        q.ellipse(P(k, (.16, .06), (1.44, 1.3))[0] + P(k, (.16, .06), (1.44, 1.3))[1], outline=f, width=int(w * k))
        for i in range(2): a = i * math.pi / 2 + .785; q.line(P(k, (.8 - math.cos(a) * .55, .68 - math.sin(a) * .53), (.8 + math.cos(a) * .55, .68 + math.sin(a) * .53)), fill=f, width=int(w * .8 * k))
    oval(im, k, .8, .68, .33, .33, (250, 238, 214) if warm else (232, 246, 255), .85, 1.05); q = ImageDraw.Draw(im)
    if warm:
        for f, z in (((226, 84, 30), 1), ((255, 188, 60), .55)): q.polygon(P(k, (.8 - .19 * z, .82), (.8 - .15 * z, .82 - .22 * z), (.8 - .04 * z, .82 - .14 * z), (.82, .82 - .4 * z), (.8 + .12 * z, .82 - .2 * z), (.8 + .19 * z, .82)), fill=f); q.ellipse(((.8 - .19 * z) * k, (.82 - .1 * z) * k, (.8 + .19 * z) * k, (.82 + .1 * z) * k), fill=f)
    else:
        for i in range(3):
            a = i * math.pi / 3 + .52; x, y = math.cos(a) * .25, math.sin(a) * .25; q.line(P(k, (.8 - x, .68 - y), (.8 + x, .68 + y)), fill=(38, 112, 176), width=14)
            for s in (-1, 1):
                for t in (-.5, .5): q.line(P(k, (.8 + s * x * .6, .68 + s * y * .6), (.8 + s * (x * .6 + math.cos(a + t) * .11), .68 + s * (y * .6 + math.sin(a + t) * .11))), fill=(38, 112, 176), width=9)


@thing(1.25, 1.3)
def iceboulder(im, d, k, arg="1"):  # a boulder the glacier has carried, with a cap of snow
    r = np.random.default_rng(int(arg) * 7); n = 11; g = [(118, 124, 134), (134, 126, 118), (104, 116, 126), (128, 132, 140)][int(arg) % 4]
    pts = [(.62 + math.cos(i * 6.283 / n) * (.5 + r.uniform(-.06, .05)), .72 + math.sin(i * 6.283 / n) * (.46 + r.uniform(-.06, .04))) for i in range(n)]; poly(im, k, pts, g, .5, 1.3, 5)
    q = ImageDraw.Draw(im); q.line(P(k, (.4, .75), (.55, .92), (.5, 1.08)), fill=(60, 66, 78), width=8); q.line(P(k, (.85, .62), (.78, .82)), fill=(60, 66, 78), width=7)
    poly(im, k, [(.16, .56), (.24, .34), (.46, .2), (.76, .2), (1.0, .36), (1.1, .56), (.96, .5), (.86, .6), (.7, .5), (.56, .6), (.4, .5), (.28, .62)], (246, 250, 255), .84, 1.03, 4)


@thing(1.7, 1.7)
def frostflower(im, d, k, col="cfeaff"):  # hoar frost: feathers of ice, grown straight out of damp air
    c = rgbof(col); r = np.random.default_rng(sum(c)); over(im, lambda q: q.ellipse((.2 * k, .3 * k, 1.5 * k, 1.6 * k), fill=(*c, 70)), k * .12)
    for i in range(9):
        a = -math.pi * (.06 + .88 * i / 8); L = r.uniform(.62, .98) * (1.05 if 2 < i < 6 else .85); x0, y0 = .85, 1.5; x1, y1 = x0 + math.cos(a) * L, y0 + math.sin(a) * L * 1.35; nx, ny = -math.sin(a), math.cos(a)
        for w, f in ((.05, (92, 140, 186, 255)), (.026, (250, 254, 255, 255))):
            q = ImageDraw.Draw(im); q.line(P(k, (x0, y0), (x1, y1)), fill=f, width=int(w * k))
            for j in range(3, 10):
                t = j / 10; z = .2 * (1 - t) + .04; X, Y = x0 + (x1 - x0) * t, y0 + (y1 - y0) * t
                for s in (-1, 1): q.line(P(k, (X, Y), (X + (nx * s * .8 + math.cos(a) * .7) * z, Y + (ny * s * .8 + math.sin(a) * .7) * z)), fill=f, width=int(w * .75 * k))
    poly(im, k, [(.3, 1.5), (.6, 1.38), (1.1, 1.38), (1.42, 1.5), (1.2, 1.64), (.5, 1.64)], (240, 248, 255), .85, 1.03, 3)


@thing(3, 3)
def iceflower(im, d, k, col="ffb3dc"):  # a giant flower of ice, taller than Lee: broad see-through petals with frost along their veins
    c = np.array(rgbof(col), float); r = np.random.default_rng(int(c.sum())); over(im, lambda q: q.ellipse((.3 * k, .3 * k, 2.7 * k, 2.9 * k), fill=(*map(int, c), 60)), k * .16)
    for ring, n, L, y0 in ((0, 7, 1.32, 1.62), (1, 6, .98, 1.68), (2, 5, .6, 1.72)):
        for i in sorted(range(n), key=lambda i: -abs(i - (n - 1) / 2)):
            a = -math.pi * (.03 + .94 * (i + .5 * (ring % 2) * .5) / (n - 1)) + r.uniform(-.05, .05); a = max(-math.pi * 1.02, min(.06, a)); x, y = 1.5, y0; w = .30 * L; pt = lambda t, s_: (x + math.cos(a) * L * t - math.sin(a) * w * s_, y + math.sin(a) * L * t * .98 + math.cos(a) * w * s_)
            pts = [pt(0, 0), pt(.3, .75), pt(.62, 1), pt(.85, .6), pt(1, 0), pt(.85, -.6), pt(.62, -1), pt(.3, -.75)]; f = tuple(int(v) for v in np.clip(c * (.86 + ring * .09) + ring * 14, 0, 255)); poly(im, k, pts, f, .72, 1.28, 3)
            over(im, lambda q: ([q.line(P(k, pt(0, 0), pt(.94, 0)), fill=(255, 255, 255, 230), width=9)] + [q.line(P(k, pt(t, 0), pt(t + .16, s_ * .7 * (1.1 - t))), fill=(255, 255, 255, 190), width=6) for t in (.2, .36, .52, .68) for s_ in (-1, 1)]))
    oval(im, k, 1.5, 1.66, .2, .17, (255, 226, 130), .8, 1.2, 3); poly(im, k, [(1.38, 1.8), (1.62, 1.8), (1.72, 2.76), (1.28, 2.76)], (150, 214, 220), .7, 1.2, 3)
    for s_ in (-1, 1): poly(im, k, [(1.5, 2.6), (1.5 + s_ * .5, 2.15), (1.5 + s_ * .86, 2.3), (1.5 + s_ * .5, 2.62)], (150, 220, 212), .7, 1.2, 3)
    poly(im, k, [(.8, 2.8), (1.15, 2.64), (1.85, 2.64), (2.2, 2.8), (1.9, 2.94), (1.1, 2.94)], (255, 250, 253), .88, 1.02, 3)


@thing(2.4, 3.2)
def serac(im, d, k, col="7fd8ea"):  # a tower of glacier ice
    c = rgbof(col); r = np.random.default_rng(sum(c))
    for x, h, w in ((.55, 1.7, .42), (1.75, 2.0, .46), (1.15, 2.95, .55)): t = 3.05 - h; poly(im, k, [(x - w, 3.05), (x - w * .8, t + h * .4), (x - w * .3, t + .05), (x + w * .15, t), (x + w * .75, t + h * .35), (x + w, 3.05)], c, .62, 1.3); shine(im, k, [(x - w * .55, t + h * .45), (x - w * .2, t + .15), (x - .02, t + .3), (x - w * .15, 2.95), (x - w * .6, 2.95)], 150); poly(im, k, [(x - w * .5, t + .26), (x - w * .25, t + .02), (x + w * .15, t - .02), (x + w * .5, t + .28), (x + w * .1, t + .2)], (255, 255, 255), .92, 1, 2)
    poly(im, k, [(.02, 3.08), (.5, 2.84), (1.2, 2.94), (1.9, 2.82), (2.38, 3.08), (1.6, 3.18), (.7, 3.18)], (252, 252, 255), .9, 1.02, 2)


@thing(4, 3.3)
def icefall(im, d, k, arg="1"):  # a waterfall that has frozen in the middle of falling: blue where it's thick, green where there's iron in it
    r = np.random.default_rng(int(arg) * 11); cols = [(64, 148, 214), (92, 190, 226), (70, 196, 172), (126, 218, 190), (178, 236, 240)]; xs = np.linspace(.2, 3.8, 15)
    for pas in range(2):
        for x in xs + r.uniform(-.1, .1, 15): h = r.uniform(2.1, 2.95) * (1 - .22 * abs(x - 2) / 2) - pas * .7; w = r.uniform(.15, .26); y = .1 + r.uniform(0, .12); poly(im, k, [(x - w * .7, y), (x + w * .7, y), (x + w, y + h * .55), (x + w * .6, y + h * .85), (x, y + h), (x - w * .6, y + h * .85), (x - w, y + h * .55)], cols[int(r.integers(5))], .68, 1.3, 2); shine(im, k, [(x - w * .45, y + .1), (x - w * .1, y + .1), (x - w * .1, y + h * .8), (x - w * .4, y + h * .7)], 120)
    over(im, lambda q: q.polygon(P(k, (.05, 3.2), (.3, 2.92), (.8, 2.8), (1.5, 2.9), (2.1, 2.76), (2.9, 2.9), (3.5, 2.8), (3.95, 3.18), (3.0, 3.27), (1.2, 3.27)), fill=(246, 253, 255, 255)), 9)
    poly(im, k, [(.05, .26), (.4, .02), (1.4, .1), (2.4, 0), (3.5, .06), (3.95, .26), (3.2, .3), (2.2, .24), (1.0, .32)], (255, 255, 255), .92, 1, 2)


@thing(1.7, 1.5)
def fern(im, d, k, col="4fae4a"):
    c = rgbof(col)
    for i in range(9):
        a = -math.pi * (.04 + .92 * i / 8); L = .82; pts = [(.85 + math.cos(a) * L * t, 1.36 + math.sin(a) * L * t * 1.25 + .34 * t * t) for t in np.linspace(0, 1, 9)]; q = ImageDraw.Draw(im); q.line(P(k, *pts), fill=(34, 84, 40), width=13, joint="curve")
        for j, (x, y) in enumerate(pts[1:]): z = .2 * (1 - j / 9); [q.polygon(P(k, (x, y - .03), (x + s_ * z * .5 + math.cos(a) * .08, y - z * .9), (x + math.cos(a) * .1, y + .03)), fill=tuple(int(v * (.85 + .07 * j)) for v in c), outline=(34, 84, 40)) for s_ in (-1, 1)]


@thing(2, 3)
def snowpine(im, d, k, col="2f7f66"):
    c = rgbof(col); over(im, lambda q: q.ellipse((.3 * k, 2.7 * k, 1.8 * k, 2.98 * k), fill=(70, 90, 140, 70)), 8); poly(im, k, [(.9, 2.4), (1.1, 2.4), (1.14, 2.9), (.86, 2.9)], (116, 80, 54))
    for y, w, h in ((2.6, .86, 1.0), (2.0, .7, .9), (1.4, .54, .85), (.86, .36, .72)): poly(im, k, [(1 - w, y), (1 - w * .5, y - h * .45), (1, y - h), (1 + w * .5, y - h * .45), (1 + w, y), (1 + w * .4, y - .1), (1, y + .03), (1 - w * .4, y - .1)], c, .62, 1.25, 3); poly(im, k, [(1 - w * .72, y - h * .26), (1 - w * .3, y - h * .66), (1, y - h), (1 + w * .3, y - h * .66), (1 + w * .66, y - h * .3), (1 + w * .2, y - h * .44), (1 - w * .1, y - h * .3), (1 - w * .4, y - h * .42)], (250, 253, 255), .9, 1.02, 2)


@thing(7, 2.6)
def crevasse(im, d, k, arg="1"):  # a crack in the glacier, going down into the blue
    r = np.random.default_rng(int(arg) * 5); xs = np.linspace(.15, 6.85, 14); mid = [1.3 + .5 * math.sin(x * .9 + int(arg)) + r.uniform(-.12, .12) for x in xs]; wd = [.42 * math.sin(math.pi * (i + .3) / 13.6) ** .7 + r.uniform(0, .08) for i in range(14)]
    for grow, c in ((.16, (255, 255, 255)), (.07, (150, 212, 240)), (0, (60, 142, 200))): poly(im, k, [(x, m - w - grow) for x, m, w in zip(xs, mid, wd)] + [(x, m + w + grow) for x, m, w in list(zip(xs, mid, wd))[::-1]], c, .9, 1.05, 1)
    poly(im, k, [(x, m - w * .1) for x, m, w in zip(xs, mid, wd)] + [(x, m + w * .85) for x, m, w in list(zip(xs, mid, wd))[::-1]], (18, 70, 130), .8, 1.2, 1)


@thing(6, 3)
def iceridge(im, d, k, col="8fd4f0"):  # slabs of ice squeezed up on end
    c = rgbof(col); r = np.random.default_rng(sum(c) + 3)
    for i in range(11): x = .4 + i * .52 + r.uniform(-.1, .1); h = r.uniform(1.0, 2.5) * math.sin(math.pi * (i + 1) / 12) + .35; w = r.uniform(.36, .52); l = r.uniform(-.35, .35); t = 2.8 - h; poly(im, k, [(x - w, 2.8), (x - w * .8 + l, t + .2), (x + w * .2 + l, t), (x + w * .9 + l, t + .3), (x + w, 2.8)], tuple(int(min(255, v * r.uniform(.86, 1.12))) for v in c), .66, 1.28, 3); shine(im, k, [(x - w * .6 + l, t + .3), (x - w * .1 + l, t + .14), (x - w * .1, 2.7), (x - w * .55, 2.7)], 110)
    over(im, lambda q: q.polygon(P(k, (.02, 2.95), (.6, 2.66), (1.8, 2.76), (3.1, 2.62), (4.4, 2.78), (5.4, 2.64), (5.98, 2.95)), fill=(252, 253, 255, 255)), 8)


@thing(9, 5)
def peak(im, d, k, col="c8dcf4"):  # a mountain a long way off
    c = rgbof(col)
    for x, h, w in ((6.6, 3.1, 2.3), (2.3, 2.8, 2.2), (4.3, 4.6, 3.2)): t = 4.9 - h; poly(im, k, [(x - w, 4.9), (x - w * .45, t + h * .42), (x, t), (x + w * .5, t + h * .5), (x + w, 4.9)], c, .78, 1.1, 2); poly(im, k, [(x - w * .36, t + h * .34), (x, t), (x + w * .4, t + h * .4), (x + w * .2, t + h * .34), (x + w * .06, t + h * .48), (x - w * .12, t + h * .32)], (255, 255, 255), .95, 1, 1); poly(im, k, [(x, t), (x + w * .5, t + h * .5), (x + w, 4.9), (x + w * .15, 4.9), (x + w * .06, t + h * .48)], tuple(int(v * .84) for v in c), .85, 1.05, 1)
    over(im, lambda q: q.rectangle((0, 4.3 * k, 9 * k, 5 * k), fill=(255, 255, 255, 235)), k * .24); a = np.array(im); a[..., 3] = (a[..., 3] * np.clip((im.height - np.arange(im.height)) / (.9 * k), 0, 1)[:, None] * np.clip(np.minimum(np.arange(im.width), im.width - np.arange(im.width)) / (.7 * k), 0, 1)[None]).astype(np.uint8); im.paste(Image.fromarray(a, "RGBA"))


@thing(13.2, 3.4)
def earthbank(im, d, k, _="1"):  # frozen ground: hard brown earth with roots in it, and ice wedges where cracks have filled, sliver by sliver
    r = np.random.default_rng(4); xs = np.linspace(.15, 13.05, 34); top = [.62 + 1.9 * (abs(x - 6.6) / 6.5) ** 5 + .16 * math.sin(x * 1.7) + r.uniform(-.06, .06) for x in xs]; foot = [3.16 + .10 * math.sin(x * 2.3) for x in xs]
    poly(im, k, list(zip(xs, top)) + list(zip(xs, foot))[::-1], (156, 108, 68), .6, 1.18, 4); M = np.asarray(im)[..., 3] > 0
    def on(fn, blur=0): g = Image.new("RGBA", im.size, (0, 0, 0, 0)); fn(ImageDraw.Draw(g)); g = g.filter(ImageFilter.GaussianBlur(blur)) if blur else g; a = np.array(g); a[..., 3] = np.where(M, a[..., 3], 0); im.alpha_composite(Image.fromarray(a, "RGBA"))
    on(lambda q: [q.line(P(k, (x, y), (x + w / 2, y + r.uniform(-.09, .09)), (x + w, y + r.uniform(-.1, .1))), fill=(96, 64, 42, 105), width=int(r.integers(6, 16)), joint="curve") for x, y, w in zip(r.uniform(.2, 12, 60), r.uniform(.8, 3.1, 60), r.uniform(.6, 1.8, 60))], 3)
    on(lambda q: [q.ellipse(((x - z) * k, (y - z * .7) * k, (x + z) * k, (y + z * .7) * k), fill=(196, 160, 116, 200), outline=(98, 66, 44, 255), width=4) for x, y, z in zip(r.uniform(.6, 12.6, 26), r.uniform(1.3, 3.0, 26), r.uniform(.05, .14, 26))])
    on(lambda q: [q.line(P(k, (x, y), (x + a, y + .3), (x + b, y + .62), (x + b * 1.6, y + .85)), fill=(214, 186, 142, 255), width=8, joint="curve") for x, y, a, b in zip(r.uniform(.8, 12.4, 26), r.uniform(.7, 1.3, 26), r.uniform(-.1, .1, 26), r.uniform(-.25, .25, 26))])
    for x, z in ((3.1, .34), (6.9, .42), (10.2, .3)): poly(im, k, [(x - z, .74), (x + z, .72), (x + z * .4, 1.7), (x + .03, 2.75), (x - z * .35, 1.6)], (186, 228, 244), .78, 1.2, 3)
    poly(im, k, [(x, t - .16 - .08 * math.sin(x * 3)) for x, t in zip(xs, top)] + [(x, t + .13 + .1 * abs(math.sin(x * 2.1))) for x, t in list(zip(xs, top))[::-1]], (252, 253, 255), .93, 1.02, 2)
    over(im, lambda q: q.polygon(P(k, *[(x, f - .12 - .10 * abs(math.sin(x * 1.3))) for x, f in zip(xs, foot)], (13.1, 3.36), (.1, 3.36)), fill=(244, 251, 255, 255)), 7)


@thing(3, 7)
def gully(im, d, k, _="1"):  # the top of the long slide
    poly(im, k, [(.5, .3), (2.4, .2), (2.7, 2.4), (2.5, 4.6), (2.9, 7.2), (.1, 7.2), (.6, 4.6), (.2, 2.4)], (150, 214, 238), .85, 1.12, 3); over(im, lambda q: [q.line(P(k, (.9 + i * .3, .4), (.75 + i * .4, 2.4), (1.0 + i * .28, 4.6), (.6 + i * .5, 7.1)), fill=(255, 255, 255, 170), width=12, joint="curve") for i in range(4)], 3)


@thing(1, .6)
def cheeseplate(im, d, k, _="1"): oval(im, k, .5, .4, .44, .17, (236, 232, 226), .8, 1.05, 3); poly(im, k, [(.2, .38), (.74, .1), (.82, .34), (.24, .48)], (250, 204, 84), .75, 1.12, 3); q = ImageDraw.Draw(im); [q.ellipse(((x - .035) * k, (y - .025) * k, (x + .035) * k, (y + .025) * k), fill=(214, 156, 50)) for x, y in ((.42, .38), (.6, .3), (.7, .22))]


@thing(2.4, 2.6)
def bluesign(im, d, k, _="1"):  # the signpost at the foot of the glacier path, blue rags on it for good luck
    poly(im, k, [(1.08, .5), (1.32, .5), (1.32, 2.5), (1.08, 2.5)], WOOD); poly(im, k, [(.2, .55), (1.9, .55), (2.3, .85), (1.9, 1.15), (.2, 1.15)], (92, 178, 220), .75, 1.2); poly(im, k, [(.9, 1.05), (1.15, .68), (1.3, .84), (1.45, .7), (1.7, 1.05)], (255, 255, 255), .92, 1.02, 2)
    for x, y in ((1.02, 1.2), (1.34, 1.3), (1.1, 1.5)): poly(im, k, [(x, y), (x + .16, y), (x + .22, y + .55), (x + .1, y + .46), (x - .04, y + .58)], (58, 128, 206), .75, 1.2, 2)


@thing(10, 7)
def sunbeams(im, d, k, _="1"):  # sunshine coming through her ice and lying across the ground in ribbons of blue and gold
    for i, (x, c) in enumerate(((1.6, (120, 226, 255)), (3.4, (255, 236, 150)), (5.2, (140, 232, 255)), (6.9, (255, 244, 190)), (8.3, (120, 220, 255)))): over(im, lambda q: q.polygon(P(k, (x - .5, 0), (x + .5, 0), (x + .5 + (x - 5) * .42, 6.7), (x - 1.0 + (x - 5) * .42, 6.7)), fill=(*c, 105)), k * .12)
    a = np.array(im).astype(np.float32); a[..., 3] *= np.clip(1 - np.arange(im.height)[:, None] / im.height, 0, 1) ** .7 * np.clip(np.minimum(np.arange(im.width), im.width - 1 - np.arange(im.width))[None] / (k * 1.6), 0, 1); im.paste(Image.fromarray(a.astype(np.uint8), "RGBA"))


@thing(5, 1.9)
def icicles(im, d, k, seed="1"):  # a fringe of icicles, hung overhead
    r = np.random.default_rng(int(seed)); x = .15
    while x < 4.8: h = r.uniform(.35, 1.75); w = .07 + h * .055; poly(im, k, [(x - w, .02), (x + w, .02), (x + w * .5, h * .5), (x, h), (x - w * .55, h * .5)], ICE, .75, 1.35, 3); shine(im, k, [(x - w * .45, .1), (x - w * .1, .1), (x - .01, h * .75)], 190); x += w * 2 + r.uniform(.02, .28)


@thing(1.8, 1.2)
def sledge(im, d, k, _="1"):  # the old expedition's sledge, with its load tied on
    q = ImageDraw.Draw(im)
    for y in (.82, 1.05): q.line(P(k, (.08, y - .22), (.2, y), (1.72, y)), fill=INK, width=int(.12 * k), joint="curve"); q.line(P(k, (.08, y - .22), (.2, y), (1.72, y)), fill=(186, 132, 78), width=int(.07 * k), joint="curve")
    poly(im, k, [(.2, .62), (1.7, .62), (1.62, .9), (.26, .9)], WOOD); poly(im, k, [(.32, .3), (.9, .22), (1.58, .32), (1.6, .68), (.3, .68)], (178, 78, 62), .6, 1.2); q = ImageDraw.Draw(im)
    for x in (.6, 1.0, 1.35): q.line(P(k, (x, .26), (x + .03, .7)), fill=(240, 224, 186), width=int(.05 * k))


@thing(1.1, 1)
def slab(im, d, k, _="1"):  # a slab that sinks under something heavy, with a sledge scratched on it
    poly(im, k, [(.05, .12), (.95, .06), (1.05, .9), (.1, .95)], (132, 140, 154), .7, 1.15); q = ImageDraw.Draw(im); q.line(P(k, (.24, .52), (.32, .64), (.86, .64)), fill=(240, 214, 120), width=16, joint="curve"); q.rectangle((.38 * k, .36 * k, .8 * k, .55 * k), outline=(240, 214, 120), width=12)


@thing(3, 2.3)
def floe(im, d, k, _="1"):  # a slab of ice big enough to stand on: the pale edge under the water is most of it
    over(im, lambda q: q.polygon(P(k, (.05, .9), (.5, .5), (2.4, .42), (2.95, .95), (2.7, 1.8), (1.6, 2.25), (.5, 1.95)), fill=(120, 226, 232, 150)), k * .04)
    poly(im, k, [(.3, .72), (.8, .42), (2.1, .38), (2.7, .74), (2.62, 1.1), (1.7, 1.42), (.6, 1.3)], (132, 200, 226), .65, 1.15); poly(im, k, [(.3, .7), (.8, .4), (2.1, .36), (2.7, .72), (2.5, .98), (1.65, 1.2), (.66, 1.1)], (244, 251, 255), .86, 1.03, 3)
    over(im, lambda q: (q.line(P(k, (.9, .6), (1.4, .72), (1.7, .62)), fill=(*ICE, 220), width=8), q.line(P(k, (1.9, .9), (2.2, .8)), fill=(*ICE, 220), width=8)))


@thing(4.2, 3)
def iceberg(im, d, k, _="1"):  # a berg in a pond, clear enough to see how much of it is under water
    over(im, lambda q: q.polygon(P(k, (.3, 1.2), (3.9, 1.15), (4.1, 1.7), (3.3, 2.5), (2.2, 2.95), (1.1, 2.6), (.15, 1.8)), fill=(112, 214, 226, 175)), k * .05)
    poly(im, k, [(1.0, 1.28), (1.25, .72), (1.7, .3), (2.1, .55), (2.6, .42), (3.1, 1.24), (2.4, 1.4), (1.5, 1.4)], (236, 247, 255), .72, 1.05); shine(im, k, [(1.7, .34), (2.0, .58), (1.7, 1.2), (1.35, 1.2)], 120)


@thing(2.4, 3.2)
def meltfall(im, d, k, _="1"):  # meltwater falling down a shaft from the sunny top of the glacier
    over(im, lambda q: (q.polygon(P(k, (.75, 0), (1.65, 0), (1.95, 2.7), (.45, 2.7)), fill=(196, 238, 248, 190)), q.ellipse((.1 * k, 2.35 * k, 2.3 * k, 3.1 * k), fill=(226, 250, 255, 210))), k * .05); r = np.random.default_rng(3)
    over(im, lambda q: [q.line(P(k, (x, .05), (1.2 + (x - 1.2) * 1.5, 2.6)), fill=(255, 255, 255, int(r.integers(120, 240))), width=int(r.integers(5, 14))) for x in r.uniform(.8, 1.6, 12)]); over(im, lambda q: [q.ellipse(((x - .1) * k, (y - .07) * k, (x + .1) * k, (y + .07) * k), fill=(255, 255, 255, 220)) for x, y in zip(r.uniform(.3, 2.1, 16), r.uniform(2.5, 2.95, 16))], 3)


@thing(1.5, 1.5)
def corerack(im, d, k, _="1"):  # long sticks of ice drilled out of the glacier, oldest at the bottom
    for x in (.12, 1.28): poly(im, k, [(x, .1), (x + .1, .1), (x + .1, 1.45), (x, 1.45)], WOOD)
    for i in range(5): y = .2 + i * .24; c = [int(a + (b - a) * i / 4) for a, b in zip((240, 249, 255), (86, 160, 212))]; shade(im, (.05 * k, (y - .04) * k, 1.46 * k, (y + .22) * k), c, lambda m: m.rounded_rectangle((.1 * k, y * k, 1.42 * k, (y + .18) * k), 26, fill=255), .75, 1.15, 3); q = ImageDraw.Draw(im); [q.line(P(k, (x, y + .02), (x, y + .16)), fill=(90, 130, 170), width=4) for x in np.arange(.3, 1.35, .24 - i * .03)]


@thing(.9, 2)
def stake(im, d, k, _="1"):  # a measuring pole, red and white
    for i in range(6): poly(im, k, [(.4, .12 + i * .29), (.52, .12 + i * .29), (.52, .41 + i * .29), (.4, .41 + i * .29)], (206, 62, 48) if i % 2 == 0 else (246, 244, 238), .75, 1.1, 3)
    poly(im, k, [(.52, .14), (.86, .24), (.52, .38)], (240, 178, 58), .8, 1.1, 3); poly(im, k, [(.18, 1.94), (.3, 1.78), (.62, 1.78), (.76, 1.94)], (244, 249, 255), .86, 1.03, 3)


@thing(1, 1.35)
def routestone(im, d, k, _="1"):  # a cairn with a lamp in it, that knows the way
    for x, y, a, b in ((.5, 1.18, .42, .15), (.48, .94, .33, .14), (.52, .72, .25, .12)): oval(im, k, x, y, a, b, (136, 140, 150), .55, 1.25)
    over(im, lambda q: q.ellipse((.12 * k, .05 * k, .88 * k, .78 * k), fill=(255, 214, 110, 120)), k * .07); poly(im, k, [(.38, .3), (.62, .3), (.66, .6), (.34, .6)], (255, 226, 134), .85, 1.1, 4); poly(im, k, [(.32, .3), (.5, .14), (.68, .3)], BRASS, .6, 1.2, 3)


@thing(2.4, 1.9)
def glaciertable(im, d, k, _="1"):  # a flat rock on a leg of ice: its own shade has kept the ice under it from melting
    poly(im, k, [(.9, .85), (1.5, .85), (1.6, 1.75), (.8, 1.75)], ICE, .7, 1.25); shine(im, k, [(1.0, .9), (1.14, .9), (1.12, 1.7), (.96, 1.7)]); poly(im, k, [(.08, .62), (.5, .36), (1.7, .28), (2.32, .56), (2.2, .86), (1.1, .98), (.3, .9)], (122, 118, 120), .55, 1.3, 5); poly(im, k, [(.4, .46), (.7, .3), (1.6, .24), (2.0, .4), (1.3, .5)], (246, 250, 255), .88, 1.02, 3)


@thing(1.7, 1.7)
def stove(im, d, k, _="1"):  # a little iron stove with a kettle on
    over(im, lambda q: q.ellipse((.1 * k, .5 * k, 1.6 * k, 1.7 * k), fill=(255, 160, 70, 90)), k * .14); poly(im, k, [(1.12, .02), (1.28, .02), (1.28, .8), (1.12, .8)], (74, 78, 88)); shade(im, (.28 * k, .68 * k, 1.42 * k, 1.56 * k), (84, 88, 98), lambda m: m.rounded_rectangle((.34 * k, .74 * k, 1.36 * k, 1.5 * k), 40, fill=255), .55, 1.3, 5)
    shade(im, (.5 * k, .94 * k, 1.1 * k, 1.4 * k), (255, 166, 60), lambda m: m.rounded_rectangle((.56 * k, 1.0 * k, 1.04 * k, 1.34 * k), 20, fill=255), .85, 1.15); q = ImageDraw.Draw(im); [q.line(P(k, (x, 1.0), (x, 1.34)), fill=INK, width=9) for x in (.68, .8, .92)]; oval(im, k, .66, .58, .22, .17, (188, 96, 60)); q = ImageDraw.Draw(im); q.arc((.5 * k, .28 * k, .82 * k, .6 * k), 180, 360, fill=INK, width=10); q.line(P(k, (.86, .56), (1.0, .46)), fill=INK, width=14)


@thing(1.5, 1.15)
def oldchest(im, d, k, arg="0"):  # Sarnai's chest. "1": open
    if arg == "1": over(im, lambda q: q.ellipse((.1 * k, 0, 1.4 * k, .9 * k), fill=(255, 226, 140, 150)), k * .08); poly(im, k, [(.12, .36), (.2, .06), (1.3, .06), (1.38, .36)], (104, 70, 44)); poly(im, k, [(.14, .36), (1.36, .36), (1.3, .56), (.2, .56)], (255, 220, 130), .9, 1.1)
    else: shade(im, (.06 * k, .08 * k, 1.44 * k, .7 * k), (156, 72, 52), lambda m: m.rounded_rectangle((.1 * k, .14 * k, 1.4 * k, .9 * k), 60, fill=255), .7, 1.2)
    poly(im, k, [(.1, .52), (1.4, .52), (1.36, 1.08), (.14, 1.08)], (156, 72, 52)); q = ImageDraw.Draw(im); [q.rectangle((x * k, .54 * k, (x + .1) * k, 1.06 * k), fill=BRASS, outline=INK, width=4) for x in (.26, 1.14)]; oval(im, k, .75, .68, .12, .13, BRASS)


@thing(4, 3.2)
def icearch(im, d, k, _="1"):  # the way into the glacier: a blue mouth under the ice
    poly(im, k, [(.05, 3.1), (.1, 1.5), (.6, .5), (1.5, .06), (2.6, .08), (3.5, .6), (3.92, 1.6), (3.95, 3.1)], (196, 230, 246), .7, 1.1, 6)
    for i in range(5): z = i * .13; c = [int(a + (b - a) * i / 4) for a, b in zip((112, 190, 228), (14, 44, 84))]; ImageDraw.Draw(im).polygon(P(k, (.55 + z, 3.12), (.6 + z, 1.75 + z * .7), (1.0 + z * .8, .95 + z), (1.7 + z * .2, .55 + z), (2.4 - z * .2, .57 + z), (3.0 - z * .8, 1.0 + z), (3.42 - z, 1.8 + z * .7), (3.45 - z, 3.12)), fill=tuple(c))
    for x, h in ((.8, .7), (1.15, .5), (1.6, .75), (2.1, .45), (2.55, .8), (2.95, .55), (3.2, .75)): y = .62 + abs(x - 2) ** 2 * .45; poly(im, k, [(x - .08, y), (x + .08, y), (x, y + h)], PALE, .8, 1.08, 3)


@thing(1, 1)
def thinice(im, d, k, _="1"):  # a plate of ice no thicker than a biscuit
    over(im, lambda q: q.rounded_rectangle((.02 * k, .04 * k, .98 * k, .98 * k), 40, fill=(206, 238, 248, 225), outline=(255, 255, 255, 255), width=8)); over(im, lambda q: [q.line(P(k, *p), fill=(74, 134, 172, 255), width=7) for p in (((.5, .5), (.2, .16)), ((.5, .5), (.86, .3)), ((.5, .5), (.62, .92)), ((.5, .5), (.1, .66)), ((.35, .33), (.4, .1)))])


@thing(1.3, 1)
def mossballs(im, d, k, _="1"):  # glacier mice: balls of moss that roll about on the ice
    r = np.random.default_rng(5)
    for x, y, z in ((.34, .52, .24), (.88, .4, .2), (.76, .74, .2)): oval(im, k, x, y, z, z * .88, (96, 142, 62), .55, 1.35); q = ImageDraw.Draw(im); [q.line(P(k, (x + a, y + b), (x + a + .02, y + b - .05)), fill=(156, 194, 96), width=6) for a, b in zip(r.uniform(-z * .7, z * .7, 22), r.uniform(-z * .6, z * .6, 22))]


@thing(3, .9)
def scratches(im, d, k, _="1"):  # scratches in the bedrock, all one way: stones dragged along under the ice
    r = np.random.default_rng(8); over(im, lambda q: [q.line(P(k, (x, y), (x + L, y - L * .12)), fill=(*((214, 220, 230) if i % 3 else (40, 44, 54)), int(r.integers(70, 150))), width=int(r.integers(4, 11))) for i, (x, y, L) in enumerate(zip(r.uniform(.05, 1.2, 17), r.uniform(.2, .85, 17), r.uniform(.7, 1.75, 17)))], 2)


@thing(2.6, 1.7)
def hotspring(im, d, k, _="1"):
    poly(im, k, [(.08, .9), (.4, .42), (1.2, .24), (2.1, .32), (2.54, .8), (2.3, 1.35), (1.4, 1.62), (.5, 1.46)], (120, 108, 100), .55, 1.25, 5); oval(im, k, 1.3, .92, .95, .48, (66, 176, 176), .75, 1.35); over(im, lambda q: [q.ellipse(((x - z) * k, (y - z * .7) * k, (x + z) * k, (y + z * .7) * k), fill=(255, 255, 255, 95)) for x, y, z in ((.8, .4, .3), (1.5, .3, .36), (1.9, .55, .24), (1.2, .7, .22))], k * .07)


@thing(2, 3)
def wedge(im, d, k, _="1"):  # an ice wedge: a crack in frozen ground that has filled with ice, a sliver every winter
    poly(im, k, [(.45, .05), (1.55, .05), (1.25, 1.2), (1.05, 2.9), (.92, 2.9), (.75, 1.2)], (176, 214, 230), .7, 1.2, 5); over(im, lambda q: [q.line(P(k, (.55 + i * .15, .1), (.98 + i * .01, 2.8)), fill=(92, 134, 160, 170), width=5) for i in range(7)])


@thing(9.6, 5.6)
def mammoth(im, d, k, _="1"):
    """She stands in clear old ice, seen from the side: long hair, a high domed head, a hump, small ears, great curling tusks."""
    r = np.random.default_rng(14); W, H = im.size; frame = [(.1, 5.5), (.05, 2.2), (.5, .9), (1.6, .3), (3.4, .08), (5.6, .05), (7.6, .25), (9.0, .9), (9.55, 2.3), (9.5, 5.5)]
    M = Image.new("L", im.size, 0); ImageDraw.Draw(M).polygon(P(k, *frame), fill=255); M = M.filter(ImageFilter.GaussianBlur(k * .1)).point(lambda v: 255 if v > 127 else 0)
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32); x, y = xx / k, yy / k; glow = np.exp(-(((x - 4.7) / 3.9) ** 2 + ((y - 2.7) / 2.5) ** 2)); small = lambda s, z: np.asarray(Image.fromarray(ndi.gaussian_filter(r.standard_normal((H // 12, W // 12)), s).astype(np.float32)).resize((W, H), Image.BICUBIC)) * z
    lo, hi, sun = np.array((44, 138, 190), np.float32), np.array((188, 244, 250), np.float32), np.array((255, 240, 176), np.float32); gold = np.exp(-(((x - 2.6) / 2.4) ** 2 + ((y - .9) / 1.7) ** 2))[..., None]  # the sun is behind it, up to the left
    a = lo + (hi - lo) * (glow[..., None] * .95); a = a + (sun - a) * gold * .85 + (small(9, 150) + small(3, 26))[..., None]
    base = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)).convert("RGBA")
    L = Image.new("RGBA", im.size, (0, 0, 0, 0)); q = ImageDraw.Draw(L); hair, dark, lite = (96, 60, 38, 255), (62, 38, 28, 255), (146, 98, 60, 255)
    body = [(1.55, 4.95), (1.5, 3.4), (1.62, 2.6), (2.1, 2.02), (3.0, 1.75), (4.0, 1.5), (4.75, 1.18), (5.2, 1.3), (5.5, 1.42), (5.75, 1.0), (6.15, .72), (6.6, .78), (6.95, 1.15), (7.12, 1.75), (7.2, 2.4), (7.0, 2.9), (6.5, 3.15), (6.2, 3.7), (6.1, 4.95), (5.2, 4.95), (5.1, 4.2), (4.4, 4.35), (3.2, 4.3), (2.6, 4.2), (2.5, 4.95)]
    def smooth(pts, n=6):
        out = []; N = len(pts)
        for i in range(N):
            p0, p1, p2, p3 = (np.array(pts[(i + j - 1) % N]) for j in range(4))
            for t in np.linspace(0, 1, n, endpoint=False): out.append(tuple(.5 * (2 * p1 + (p2 - p0) * t + (2 * p0 - 5 * p1 + 4 * p2 - p3) * t * t + (3 * p1 - p0 - 3 * p2 + p3) * t ** 3)))
        return out
    q.polygon(P(k, *smooth(body)), fill=hair)
    trunk = [(6.85, 2.2), (7.25, 2.9), (7.35, 3.6), (7.2, 4.25), (7.35, 4.65), (7.7, 4.7)]
    for i in range(len(trunk) - 1):
        for t in np.linspace(0, 1, 14): X, Y = (trunk[i][j] + (trunk[i + 1][j] - trunk[i][j]) * t for j in (0, 1)); z = .34 - .045 * (i + t); q.ellipse(((X - z) * k, (Y - z) * k, (X + z) * k, (Y + z) * k), fill=hair)
    B = np.asarray(L)[..., 3] > 0  # long hair, strand over strand, hanging in a skirt
    for i in range(1500):
        X, Y = r.uniform(1.5, 7.3), r.uniform(.8, 4.3); 
        if not B[min(H - 1, int(Y * k)), min(W - 1, int(X * k))]: continue
        n = r.uniform(.35, .8) * (1.15 if Y > 3 else .8); s = r.uniform(-.1, .05) - (.12 if X < 2.2 else 0); c = [dark, hair, lite, (122, 78, 48, 255)][int(r.integers(4))]; q.line(P(k, (X, Y), (X + s * .4, Y + n * .5), (X + s, Y + n)), fill=c, width=int(r.integers(5, 14)), joint="curve")
    q.ellipse(P(k, (5.95, 1.72), (6.32, 2.3))[0] + P(k, (5.95, 1.72), (6.32, 2.3))[1], fill=dark); q.arc(P(k, (5.95, 1.72), (6.32, 2.3))[0] + P(k, (5.95, 1.72), (6.32, 2.3))[1], 90, 300, fill=lite, width=14)  # a small ear
    q.arc(P(k, (6.62, 1.72), (6.9, 1.96))[0] + P(k, (6.62, 1.72), (6.9, 1.96))[1], 10, 170, fill=(30, 20, 18, 255), width=14)  # her eye is shut
    for off, tone in ((.28, (206, 196, 168)), (0, (250, 240, 212))):
        c = [(6.75 + off, 2.65), (7.0 + off, 3.4), (7.55 + off, 3.98), (8.25 + off * .6, 3.95), (8.6 + off * .3, 3.35), (8.45, 2.75)]; pts = []
        for t in np.linspace(0, 1, 70):
            v = [np.array(p, float) for p in c]
            while len(v) > 1: v = [v[i] * (1 - t) + v[i + 1] * t for i in range(len(v) - 1)]
            pts.append((v[0], .17 * (1 - t) ** .6 + .02))
        for grow, f in ((.035, (70, 52, 40, 255)), (0, (*tone, 255))):
            for (X, Y), z in pts: q.ellipse(((X - z - grow) * k, (Y - z - grow) * k, (X + z + grow) * k, (Y + z + grow) * k), fill=f)
    for X in (1.75, 2.15, 5.35, 5.75): q.ellipse(((X - .2) * k, 4.82 * k, (X + .26) * k, 5.05 * k), fill=(74, 50, 38, 255))
    L = L.filter(ImageFilter.GaussianBlur(k * .012)); m = np.asarray(L).astype(np.float32); t = np.clip(.74 - .3 * np.abs(small(8, 6)) - .16 * np.clip((y - 3.6) / 1.6, 0, 1), .4, .8); veil = np.asarray(base).astype(np.float32); m[..., :3] = m[..., :3] * t[..., None] + veil[..., :3] * (1 - t)[..., None]
    base.alpha_composite(Image.fromarray(m.astype(np.uint8), "RGBA"))
    over(base, lambda q: [q.line(P(k, *p), fill=(255, 255, 255, 120), width=9) for p in (((.6, 1.9), (1.3, 2.7), (1.1, 3.9)), ((3.0, .3), (3.4, 1.0), (4.1, 1.15)), ((8.3, .8), (8.8, 1.6), (8.7, 2.5)), ((2.9, 4.6), (3.7, 5.1), (4.7, 4.9)))], 3)
    over(base, lambda q: [q.ellipse(((X - z) * k, (Y - z) * k, (X + z) * k, (Y + z) * k), outline=(236, 252, 255, 190), width=5) for X, Y, z in zip(r.uniform(.3, 9.3, 60), r.uniform(.4, 5.2, 60), r.uniform(.02, .07, 60))]); [over(base, lambda q: q.polygon(P(k, (2.3 + i * .5, .2), (2.7 + i * .5, .2), (.4 + i * 2.1, 5.5), (-.5 + i * 2.1, 5.5)), fill=(255, 248, 206, 46)), k * .08) for i in range(4)]
    rim = np.asarray(M.filter(ImageFilter.MinFilter(31))).astype(np.int16); ring = (np.asarray(M).astype(np.int16) - rim) > 0; b = np.asarray(base).copy(); b[ring, :3] = (b[ring, :3] * .35 + np.array((206, 236, 246)) * .65).astype(np.uint8); b[..., 3] = np.asarray(M); im.alpha_composite(Image.fromarray(b, "RGBA"))


@thing(9.6, 5.6)
def frostveil(im, d, k, _="1"):  # frost ferns growing back over the edges of her ice, once it's cold again
    r = np.random.default_rng(3)
    def fern(x, y, a, L, w):
        if L < .12: return
        x1, y1 = x + math.cos(a) * L, y + math.sin(a) * L; over_.line(P(k, (x, y), (x1, y1)), fill=(255, 255, 255, 190), width=max(2, int(w * k)))
        for t in (.35, .55, .75, .92):
            for s in (-1, 1): fern(x + (x1 - x) * t, y + (y1 - y) * t, a + s * .85, L * .36 * (1.15 - t * .6), w * .62)
    g = Image.new("RGBA", im.size, (0, 0, 0, 0)); over_ = ImageDraw.Draw(g)
    for i in range(46):
        t = i / 46 * 2 * math.pi; x, y = 4.8 + math.cos(t) * 4.62, 2.95 + math.sin(t) * 2.5; fern(x, y, t + math.pi + r.uniform(-.5, .5), r.uniform(.5, 1.25), .022)
    im.alpha_composite(g)


@thing(1.9, 1.5)
def oldhole(im, d, k, _="1"):  # the bottom end of the long slide
    oval(im, k, .95, .75, .88, .68, (196, 230, 246), .7, 1.1, 5); [ImageDraw.Draw(im).ellipse(((.95 - .66 + i * .09) * k, (.78 - .5 + i * .06) * k, (.95 + .66 - i * .09) * k, (.78 + .5 - i * .06) * k), fill=c) for i, c in enumerate(((112, 190, 228), (70, 146, 194), (38, 96, 150), (16, 48, 90)))]


@thing(1.15, 2.1)
def icedoor(im, d, k, _="1"):  # a door of ice in an iron frame
    poly(im, k, [(.03, .05), (1.12, .05), (1.12, 2.05), (.03, 2.05)], (96, 104, 118), .6, 1.2, 5); poly(im, k, [(.16, .2), (.99, .2), (.99, 2.0), (.16, 2.0)], ICE, .7, 1.25); shine(im, k, [(.3, .25), (.5, .25), (.36, 1.9), (.2, 1.9)], 130); q = ImageDraw.Draw(im); [q.line(P(k, (.16, y), (.99, y)), fill=(96, 104, 118), width=18) for y in (.75, 1.4)]


@thing(1.6, 1.4)
def mossroller(im, d, k, _="1"):  # a little round critter with a coat of living moss
    r = np.random.default_rng(6); q = ImageDraw.Draw(im)
    for x in (.52, 1.02): oval(im, k, x, 1.24, .17, .1, (150, 104, 74))
    R = .56; oval(im, k, .78, .72, R, R * .96, (92, 144, 66), .5, 1.35, 5)
    for i in range(330): a, z = r.uniform(0, 6.283), math.sqrt(r.uniform(0, 1)) * R * .97; X, Y = .78 + math.cos(a) * z, .72 + math.sin(a) * z * .96; ImageDraw.Draw(im).line(P(k, (X, Y), (X + (X - .78) * .14, Y + (Y - .72) * .14 - .03)), fill=((60, 104, 48), (128, 178, 84), (170, 208, 112), (100, 152, 70))[int(r.integers(4))], width=int(r.integers(5, 11)))
    oval(im, k, .52, .78, .32, .28, (240, 220, 186), .85, 1.06, 4)
    for x in (.38, .64): oval(im, k, x, .72, .078, .095, (38, 28, 30), 1, 1, 1); q = ImageDraw.Draw(im); q.ellipse(((x - .045) * k, .645 * k, (x + .005) * k, .7 * k), fill=(255, 255, 255))
    q = ImageDraw.Draw(im); q.ellipse((.46 * k, .81 * k, .56 * k, .875 * k), fill=(214, 110, 100)); q.arc((.42 * k, .83 * k, .6 * k, .95 * k), 20, 160, fill=(94, 58, 50), width=9)
    for x in (.27, .75): over(im, lambda g: g.ellipse(((x - .06) * k, .82 * k, (x + .06) * k, .9 * k), fill=(240, 130, 120, 130)), 4)
    for x, y, l in ((.7, .2, -.1), (.86, .18, .12)): q = ImageDraw.Draw(im); q.line(P(k, (x, y + .04), (x + l * .5, y - .1)), fill=(74, 116, 50), width=14); oval(im, k, x + l * .6, y - .12, .055, .05, (250, 214, 90), .8, 1.1, 3)


from cityart import MADE  # noqa: E402
def _mirror(name): w, h, fn = MADE[name]; MADE[name + "_m"] = (w, h, lambda im, d, k, *a: (fn(im, d, k, *a), im.paste(im.transpose(Image.FLIP_LEFT_RIGHT)))[1])
for _n in ("iceflower", "serac", "iceridge", "crevasse", "snowpine", "fern", "peak", "icefall"): _mirror(_n)  # the same thing the other way round, so a field of them isn't one shape stamped out


# ---------------------------------------------------------------- people and beasts, made from pictures the game already has
BATTLE, PROPS = "public-godlee/battle/", "tools/godlee/props/frostmoor/"
def _pic(name): return np.array(Image.open(BATTLE + name + ".webp").convert("RGBA")).astype(np.float32)
def _tint(a, col, much, light=1.0):
    """Turns a painting towards one colour, keeping its light and shade."""
    lum = a[..., :3].mean(-1, keepdims=True); b = a.copy(); b[..., :3] = np.clip((a[..., :3] * (1 - much) + np.array(col, np.float32) * lum / 150 * much) * light, 0, 255); return b
def _im(a): return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8), "RGBA")


def rimewing(): a = _pic("mistwing"); r, b = a[..., 0], a[..., 2]; m = np.clip((b - r - 20) / 40, 0, 1)[..., None]; c = _tint(a, (170, 160, 236), .85, 1.05); a[..., :3] = a[..., :3] * (1 - m) + c[..., :3] * m; return _im(a)
def rimebeetle(): return _im(_tint(_pic("gl-clay-beetle"), (96, 190, 226), .82, 1.18))
def frostmoth(): a = _pic("gl-gloamer"); s = a[..., :3].max(-1) - a[..., :3].min(-1); m = np.clip((s - 30) / 40, 0, 1)[..., None]; c = _tint(a, (104, 200, 224), .9, 1.1); a[..., :3] = a[..., :3] * (1 - m) + c[..., :3] * m; return _im(a)
def grumble(): return _im(_tint(_pic("gl-bellower"), (186, 196, 214), .72, 1.04))
def grumbleice():
    """Old Grumble with three weeks of ice on him: a crust on his back, icicles off his fringe, his eyes shut."""
    im = grumble(); w, h = im.size; a = np.asarray(im); al = a[..., 3] > 100; crust = Image.new("RGBA", im.size, (0, 0, 0, 0)); q = ImageDraw.Draw(crust); r = np.random.default_rng(4); x0, x1 = int(w * .40), int(w * .985)
    tops = [(x, int(np.argmax(al[:, x]))) for x in range(x0, x1, 5) if al[:, x].any()]; part = lambda x: math.sin(max(0, min(1, (x - x0) / (x1 - x0))) * math.pi) ** .45
    low = [(x, y + int(h * part(x) * (.24 + .07 * math.sin(x * .05) + .03 * math.sin(x * .17)))) for x, y in tops][::-1]; q.polygon([(x, y + 1) for x, y in tops] + low, fill=(178, 222, 246, 235)); q.line(low, fill=(74, 132, 184, 255), width=4)
    for x, y in low[6:-4:8]: n = r.uniform(.08, .2) * h * part(x); z = w * .017; q.polygon([(x - z, y - 8), (x + z, y - 8), (x, y + n)], fill=(214, 241, 255, 245), outline=(74, 132, 184, 255))
    for i in range(18): x, y = tops[int(r.integers(8, len(tops) - 8))]; q.line([(x, y + 14), (x + r.uniform(-12, 12), y + 14 + h * r.uniform(.04, .1))], fill=(255, 255, 255, 235), width=4)
    crust = np.array(crust); crust[..., 3] = np.where(al | (np.arange(h)[:, None] > h * .3), crust[..., 3], 0); im.alpha_composite(Image.fromarray(crust, "RGBA")); q = ImageDraw.Draw(im)
    ex, ey = int(w * .325), int(h * .375); lid = Image.new("RGBA", im.size, (0, 0, 0, 0)); ImageDraw.Draw(lid).ellipse((ex - w * .046, ey - h * .046, ex + w * .046, ey + h * .042), fill=(176, 174, 180, 255)); im.alpha_composite(lid.filter(ImageFilter.GaussianBlur(3))); q = ImageDraw.Draw(im); q.arc((ex - w * .044, ey - h * .05, ex + w * .044, ey + h * .03), 15, 165, fill=(56, 50, 58), width=5)
    for fx, fy, n in ((.10, .585, .09), (.15, .60, .16), (.20, .595, .10), (.255, .58, .17), (.31, .56, .11)): x, y = w * fx, h * fy; q.polygon([(x - w * .017, y), (x + w * .017, y), (x, y + h * n)], fill=(214, 241, 255, 250), outline=(74, 132, 184, 255))
    return im
def nergui():
    """Nergui, who measures the glacier: an orange hat with ear flaps, wooden snow goggles (two thin slits keep out the glare), and a moustache with frost on it."""
    from cityart import _hue
    a = _pic("rc-bjarki"); rgb = a[..., :3]; sat = (rgb.max(-1) - rgb.min(-1)) / np.maximum(rgb.max(-1), 1); H, W = a.shape[:2]; Y, X = np.mgrid[0:H, 0:W]
    m = ((Y > 160) & (Y < 480) & (X > 90) & (rgb[..., 0] < 205) & (sat < .55)).astype(np.float32)[..., None]; a[..., :3] = rgb * (1 - m) + np.clip(_tint(a, (70, 120, 178), .8, 1.12)[..., :3], 0, 255) * m
    im = Image.new("RGBA", (W, H + 62), (0, 0, 0, 0)); im.paste(_im(a), (0, 62)); z = 3; big = im.crop((150, 0, 360, 250)).resize((210 * z, 250 * z), Image.LANCZOS); q = ImageDraw.Draw(big); T = lambda *p: [((x - 150) * z, (y + 62) * z) for x, y in p]
    big.paste((0, 0, 0, 0), (0, 0, 210 * z, int((64 + 62) * z)))
    for x0, x1, f in ((190, 216, 1), (296, 322, -1)): q.polygon(T((x0, 70), (x1, 70), (x1 - 3 * f if f < 0 else x1 - 2, 142), ((x0 + x1) / 2, 156), (x0 + 3, 140)), fill=(214, 104, 40), outline=(70, 34, 20), width=7)
    q.polygon(T((196, 74), (200, 34), (222, 6), (256, -8), (290, 6), (311, 34), (316, 74)), fill=(236, 126, 48), outline=(70, 34, 20), width=8); q.polygon(T((222, 70), (232, 10), (256, -6), (246, 30), (244, 70)), fill=(250, 158, 80))
    for i in range(17): t = i / 16; x, y = T((190 + 132 * t, 73 - 6 * math.sin(t * math.pi)))[0]; r0 = 13 * z; q.ellipse((x - r0, y - r0, x + r0, y + r0), fill=(70, 34, 20))
    for i in range(17): t = i / 16; x, y = T((190 + 132 * t, 73 - 6 * math.sin(t * math.pi)))[0]; r0 = 11 * z; c = (250, 240, 222) if i % 2 else (238, 226, 204); q.ellipse((x - r0, y - r0, x + r0, y + r0), fill=c)
    x, y = T((256, -14))[0]; q.ellipse((x - 48, y - 42, x + 48, y + 42), fill=(250, 240, 222), outline=(70, 34, 20), width=7)
    q.polygon(T((209, 98), (252, 100), (302, 104), (301, 128), (274, 131), (256, 121), (246, 121), (228, 127), (210, 121)), fill=(196, 148, 92), outline=(70, 40, 24), width=7); q.line(T((213, 103), (298, 108)), fill=(226, 184, 128), width=8)
    q.line(T((217, 111), (243, 113)), fill=(34, 22, 18), width=13); q.line(T((262, 115), (293, 117)), fill=(34, 22, 18), width=13)
    q.polygon(T((247, 137), (232, 135), (216, 142), (207, 156), (222, 152), (236, 152), (247, 146), (260, 154), (276, 156), (292, 162), (284, 146), (268, 138)), fill=(236, 240, 246), outline=(84, 74, 78), width=6); q.arc((*T((237, 148))[0], *T((258, 164))[0]), 15, 165, fill=(130, 60, 52), width=8)
    im.paste(big.resize((210, 250), Image.LANCZOS), (150, 0)); return im
def tuya():
    """A herder's girl for the snow: the Cloudspire girl's figure with thick woollen leggings instead of bare knees."""
    pi = json.load(open("public-godlee/painted/index.json"))["_people"]["figs"]["cs-girl1"]; x, y, w, h = pi["r"]; a = np.array(Image.open("public-godlee/painted/people/" + pi["file"]).convert("RGBA").crop((x, y, x + w, y + h))).astype(np.float32); r, g, b = a[..., 0], a[..., 1], a[..., 2]; Y = np.arange(h)[:, None] / h
    m = ((Y > .74) & (r > 165) & (r > g + 12) & (g > b))[..., None]; a[..., :3] = np.where(m, a[..., :3].mean(-1, keepdims=True) * np.array((.52, .36, .30)), a[..., :3]); return _im(a)
def mossy(): im = Image.new("RGBA", (480, 420), (0, 0, 0, 0)); __import__("cityart").MADE["mossroller"][2](im, ImageDraw.Draw(im), 300); return im.crop(im.getbbox())
LOOKS = {"bd-tuya": (tuya, None), "bd-nergui": (nergui, dict(rig="person", h=54)), "bd-rimewing": (rimewing, dict(rig="beast", h=30)), "bd-rimebeetle": (rimebeetle, dict(rig="beast", h=24, left=True)), "bd-frostmoth": (frostmoth, dict(rig="beast", h=30, left=True)),
         "bd-grumble": (grumble, dict(rig="beast", h=66, left=True)), "bd-grumbleice": (grumbleice, None), "bd-mossroller": (mossy, dict(rig="beast", h=22, left=True))}


def figures():
    """Writes them all as battle pictures (public-godlee/battle), and lists them."""
    ix = json.load(open(BATTLE + "index.json"))
    for name, (fn, how) in LOOKS.items():
        im = fn()
        if not how: im.save(PROPS + name + ".webp", quality=90, method=4); continue  # only ever a map figure: packed on to the folk sheet from here (the page may hold only 512 files)
        im.save(BATTLE + name + ".webp", quality=88, method=4); ix[name] = dict(file=name + ".webp", **how); print(name, im.size)
    json.dump(ix, open(BATTLE + "index.json", "w"), indent=1)
    # Nergui walks the maps and joins the lighthouse, so he has a picture of his own there too, with Bjarki's walking legs (his hat makes him a little taller)
    D = "public-godlee/painted/"; pi = json.load(open(D + "index.json")); rig = json.load(open(D + "people/rig.json")); old = rig["rc-bjarki.webp"]; im = nergui(); h = round(old["h"] * im.height / (im.height - 62)); up = h - old["h"]; im.resize((old["w"], h), Image.LANCZOS).save(D + "people/bd-nergui.webp", quality=88, method=4)
    rig["bd-nergui.webp"] = {**old, "h": h, **{q: old[q] + up for q in ("crotch", "knee", "bot")}}; pi["_people"]["figs"]["bd-nergui"] = dict(file="bd-nergui.webp", h=round(1.85 * h / old["h"], 2)); json.dump(pi, open(D + "index.json", "w"), indent=1); json.dump(rig, open(D + "people/rig.json", "w"))


if __name__ == "__main__": figures()
