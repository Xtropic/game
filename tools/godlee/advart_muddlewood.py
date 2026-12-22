"""Pictures for the Muddlewood (adv_muddlewood.py), a forest in blazing autumn colours: trees, giant toadstools to bounce on,
signposts, tracks, treehouses, lanterns, leaf piles. Found by advart.py by its name."""
import math
import numpy as np
from PIL import Image, ImageDraw
import cityart
from cityart import INK, rgbof, shade, thing
from advart import BRASS, _figure, _glow, _p
from advart_humdrum import _box, _oval, _rect

LEAF = ("d8402c", "ee7a2a", "f2b632", "e85a7a", "c8344c", "f09a4a", "a8c04a")


@thing(2.4, 3)
def mwtree(im, d, k, arg="0"):  # one tree. "0".."6": its colour; "4b": another shape
    n = int(arg[0]); c = rgbof(LEAF[n]); r = np.random.default_rng(sum(map(ord, arg)) * 7); _box(im, k, 1.02, 1.9, 1.38, 2.9, (124, 82, 56), .06, .55, 1.15, 4)
    blobs = ((.72, 1.5, .62), (1.7, 1.5, .62), (1.2, 1.75, .6), (.9, .95, .62), (1.55, .9, .6), (1.2, .6, .5), (1.2, 1.2, .72)) if len(arg) < 2 else ((1.2, 1.85, .8), (1.2, 1.4, .72), (1.2, .95, .6), (1.2, .55, .42))
    for x, y, z in blobs: v = r.uniform(.92, 1.08); shade(im, _rect(k, x - z, y - z, x + z, y + z), tuple(min(255, a * v) for a in c), lambda m: m.ellipse(_rect(k, x - z, y - z * .84, x + z, y + z * .84), fill=255), .66, 1.2, 4)
    q = ImageDraw.Draw(im); hi = tuple(min(255, int(a * 1.18 + 26)) for a in c); lo = tuple(int(a * .78) for a in c)
    for i in range(150):
        x, y, z = r.uniform(.1, 2.3), r.uniform(.1, 2.4), r.uniform(.03, .07)
        if im.getpixel((int(x * k), int(y * k)))[3] > 200: q.ellipse(_rect(k, x - z, y - z * .7, x + z, y + z * .7), fill=hi if i % 3 else lo)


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
def mwspecs(im, d, k, _="1"):  # a pair of spectacles made of twigs
    q = ImageDraw.Draw(im)
    for w, c in ((.13, INK[:3]), (.08, (170, 116, 66))): [q.ellipse(_rect(k, x - .28, .14, x + .28, .7), outline=c, width=int(w * k)) for x in (.42, 1.18)]; q.arc(_rect(k, .62, .24, .98, .6), 200, 340, fill=c, width=int(w * k))
    [q.ellipse(_rect(k, x - .2, .22, x + .2, .62), fill=(200, 236, 250, 120)) for x in (.42, 1.18)]


if __name__ == "__main__":  # python3 tools/godlee/advart_muddlewood.py battle: Bramblebeard's picture for the fight
    import json
    B = "public-godlee/battle/"; q = cityart.made("mwbadger"); q = q.crop(q.getbbox()); q.save(B + "mw-guardian.webp", quality=88, method=4); i = json.load(open(B + "index.json")); i["mw-guardian"] = {"file": "mw-guardian.webp", "rig": "beast", "h": 92, "left": True}; json.dump(i, open(B + "index.json", "w"), indent=1); print(q.size)
