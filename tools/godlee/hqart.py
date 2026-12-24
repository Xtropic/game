"""Pictures only the lighthouse's own rooms use (hqrooms.py): the trapdoor, the cellar ladder, a lit tunnel, and the old keeper's brass gulls."""
from cityart import ImageDraw, INK, np, shade, thing


@thing(1.0, .52)
def trapdoor(im, d, k, _="1"):  # a trapdoor, shut, lying flat in a wooden floor
    shade(im, (.01 * k, .02 * k, .99 * k, .51 * k), (92, 62, 40), lambda m: m.rounded_rectangle((.02 * k, .03 * k, .98 * k, .5 * k), 7, fill=255), .75, 1.1, 4)
    for i in range(4): c = (176, 124, 76) if i % 2 else (188, 136, 86); shade(im, ((.07 + i * .215) * k, .07 * k, (.285 + i * .215) * k, .46 * k), c, lambda m, i=i: m.rectangle(((.075 + i * .215) * k, .075 * k, (.28 + i * .215) * k, .455 * k), fill=255), .85, 1.1, 2)
    for y in (.12, .36): d.rectangle((.09 * k, y * k, .91 * k, (y + .035) * k), fill=(74, 66, 64))
    d.ellipse((.42 * k, .19 * k, .58 * k, .33 * k), outline=(86, 60, 20), width=11); d.ellipse((.43 * k, .195 * k, .57 * k, .32 * k), outline=(236, 192, 92), width=6)


@thing(1.0, 2.6)
def ladder(im, d, k, _="1"):  # a wooden ladder up through the ceiling, with light coming down it
    for i in range(12): d.polygon([(.18 * k, 0), (.82 * k, 0), ((.98 - i * .02) * k, 2.6 * k), ((.02 + i * .02) * k, 2.6 * k)], fill=(255, 236, 170, 10 + i))
    for y in np.arange(.22, 2.5, .3): shade(im, (.18 * k, y * k, .82 * k, (y + .12) * k), (186, 134, 82), lambda m, y=y: m.rounded_rectangle((.2 * k, y * k, .8 * k, (y + .09) * k), 6, fill=255), .75, 1.2, 3)
    for x in (.14, .74): shade(im, (x * k, 0, (x + .13) * k, 2.58 * k), (152, 104, 62), lambda m, x=x: m.rectangle(((x + .01) * k, 0, (x + .11) * k, 2.56 * k), fill=255), .7, 1.2, 4)


@thing(3.4, 2.6)
def tunnel(im, d, k, _="1"):  # a tunnel in a cliff with a lamp burning in it: a way in, not a dark hole
    arch = lambda m, a: (m.pieslice(((.2 + a) * k, (.15 + a) * k, (3.2 - a) * k, (3.3 - a) * k), 180, 360, fill=255), m.rectangle(((.2 + a) * k, 1.72 * k, (3.2 - a) * k, 2.58 * k), fill=255))
    shade(im, (.2 * k, .15 * k, 3.2 * k, 2.6 * k), (150, 142, 132), lambda m: arch(m, 0), .7, 1.2, 5); shade(im, (.5 * k, .45 * k, 2.9 * k, 2.6 * k), (112, 84, 58), lambda m: arch(m, .32), .75, 1.25, 4)
    for i in range(14): r = 1.05 - i * .07; d.ellipse(((1.7 - r) * k, (1.45 - r) * k, (1.7 + r) * k, (1.45 + r) * k), fill=(min(255, 128 + i * 9), min(236, 96 + i * 10), min(170, 62 + i * 7)))
    im2 = im.copy(); d.rectangle((0, 2.5 * k, 3.4 * k, 2.6 * k), fill=(0, 0, 0, 0)); d.polygon([(.95 * k, 2.58 * k), (2.45 * k, 2.58 * k), (2.0 * k, 1.75 * k), (1.4 * k, 1.75 * k)], fill=(214, 180, 128)); del im2
    a = np.linspace(np.pi, 2 * np.pi, 11)
    for i, t in enumerate(a): x, y = 1.7 + np.cos(t) * 1.36, 1.70 + np.sin(t) * 1.40; c = 158 + (i * 37) % 26; shade(im, ((x - .2) * k, (y - .17) * k, (x + .2) * k, (y + .17) * k), (c, c - 6, c - 16), lambda m, x=x, y=y: m.rounded_rectangle(((x - .18) * k, (y - .15) * k, (x + .18) * k, (y + .15) * k), 22, fill=255), .7, 1.2, 4)
    for s in (.34, 3.06): shade(im, ((s - .2) * k, 1.85 * k, (s + .2) * k, 2.58 * k), (150, 144, 134), lambda m, s=s: (m.rounded_rectangle(((s - .18) * k, 1.88 * k, (s + .18) * k, 2.2 * k), 16, fill=255), m.rounded_rectangle(((s - .19) * k, 2.23 * k, (s + .19) * k, 2.56 * k), 16, fill=255)), .7, 1.2, 4)
    d.line((1.7 * k, .62 * k, 1.7 * k, .92 * k), fill=(70, 60, 56), width=9); d.rounded_rectangle((1.58 * k, .92 * k, 1.82 * k, 1.24 * k), 10, fill=(255, 240, 176), outline=INK, width=7); d.polygon([(1.54 * k, .94 * k), (1.86 * k, .94 * k), (1.7 * k, .80 * k)], fill=(96, 84, 78), outline=INK)


@thing(.62, .62)
def brassgull(im, d, k, _="1"):  # one of the old keeper's gulls, on its peg
    shade(im, (.04 * k, .12 * k, .6 * k, .5 * k), (226, 178, 78), lambda m: (m.ellipse((.14 * k, .24 * k, .48 * k, .46 * k), fill=255), m.ellipse((.09 * k, .14 * k, .26 * k, .31 * k), fill=255), m.polygon([(.42 * k, .30 * k), (.59 * k, .27 * k), (.46 * k, .42 * k)], fill=255)), .55, 1.5, 4)
    d.polygon([(.1 * k, .21 * k), (.01 * k, .25 * k), (.1 * k, .26 * k)], fill=(206, 120, 44)); d.ellipse((.14 * k, .19 * k, .175 * k, .225 * k), fill=INK); d.arc((.22 * k, .26 * k, .5 * k, .44 * k), 20, 150, fill=(140, 98, 34), width=7)
    for x in (.27, .34): d.line((x * k, .45 * k, x * k, .56 * k), fill=(150, 104, 40), width=8)


@thing(6.6, .9)
def gullrail(im, d, k, _="1"):  # a brass rail with ten pegs, on a board
    shade(im, (.02 * k, .1 * k, 6.58 * k, .86 * k), (126, 84, 52), lambda m: m.rounded_rectangle((.04 * k, .12 * k, 6.56 * k, .84 * k), 18, fill=255), .75, 1.2, 5)
    d.rounded_rectangle((.14 * k, .66 * k, 6.46 * k, .75 * k), 8, fill=(222, 178, 82), outline=INK, width=4)
    for i in range(10): x = .4 + i * .645; d.ellipse(((x - .05) * k, .56 * k, (x + .05) * k, .68 * k), fill=(240, 202, 110), outline=INK, width=4)


@thing(1.0, 1.15)
def kettle(im, d, k, _="1"):  # Nan's kettle on its little stove, steaming
    shade(im, (.12 * k, .62 * k, .88 * k, 1.12 * k), (78, 74, 78), lambda m: (m.rounded_rectangle((.14 * k, .64 * k, .86 * k, 1.02 * k), 16, fill=255), m.rectangle((.2 * k, 1.0 * k, .28 * k, 1.1 * k), fill=255), m.rectangle((.72 * k, 1.0 * k, .8 * k, 1.1 * k), fill=255)), .6, 1.4, 4)
    d.rounded_rectangle((.34 * k, .74 * k, .66 * k, .94 * k), 12, fill=(255, 160, 60), outline=INK, width=5); d.ellipse((.42 * k, .78 * k, .58 * k, .95 * k), fill=(255, 224, 120))
    shade(im, (.2 * k, .26 * k, .82 * k, .66 * k), (196, 96, 66), lambda m: (m.ellipse((.24 * k, .30 * k, .76 * k, .66 * k), fill=255), m.polygon([(.7 * k, .44 * k), (.92 * k, .30 * k), (.9 * k, .38 * k), (.72 * k, .56 * k)], fill=255)), .55, 1.45, 4)
    d.arc((.30 * k, .10 * k, .70 * k, .50 * k), 190, 350, fill=(60, 50, 48), width=16); d.ellipse((.46 * k, .24 * k, .54 * k, .32 * k), fill=(60, 50, 48))
    for i, (x, y, r) in enumerate(((.93, .22, .05), (.90, .12, .065), (.95, .04, .04))): d.ellipse(((x - r) * k, (y - r) * k, (x + r) * k, (y + r) * k), fill=(255, 255, 255, 150))


@thing(9, 2)
def glasswall(im, d, k, _="1"):  # the glasshouse's back wall: white frames, with the sky and the sea behind them
    for i in range(40): t = i / 40; d.rectangle((0, t * 2 * k, 9 * k, (t + .03) * 2 * k), fill=tuple(int(a + (b - a) * min(1, t * 1.5)) for a, b in zip((116, 184, 230), (214, 236, 246))))
    for x, y, w in ((.6, .35, 1.3), (3.4, .22, 1.6), (6.4, .42, 1.4)): [d.ellipse(((x + a * w) * k, (y + b) * k, (x + (a + .5) * w) * k, (y + b + .24) * k), fill=(252, 254, 255)) for a, b in ((0, .08), (.25, 0), (.5, .07))]
    d.rectangle((0, 1.32 * k, 9 * k, 2 * k), fill=(58, 150, 190)); [d.arc((x * k, (1.42 + (i % 3) * .17) * k, (x + .3) * k, (1.5 + (i % 3) * .17) * k), 200, 340, fill=(196, 232, 242), width=6) for i, x in enumerate(np.arange(.1, 8.8, .37))]
    for x in range(10): shade(im, ((x - .06) * k, 0, (x + .06) * k, 2 * k), (244, 244, 238), lambda m, x=x: m.rectangle(((x - .05) * k, 0, (x + .05) * k, 2 * k), fill=255), .8, 1.05, 3)
    for y in (.02, .98, 1.88): shade(im, (0, y * k, 9 * k, (y + .1) * k), (244, 244, 238), lambda m, y=y: m.rectangle((0, y * k, 9 * k, (y + .1) * k), fill=255), .8, 1.05, 3)
    for x in range(9): d.line(((x + .2) * k, .8 * k, (x + .55) * k, .22 * k), fill=(255, 255, 255, 120), width=16)


@thing(2.6, 1.5)
def herbrow(im, d, k, seed="1"):  # a shelf of pots with herbs growing in them
    r = np.random.default_rng(int(seed) + 3); shade(im, (.02 * k, 1.28 * k, 2.58 * k, 1.48 * k), (138, 94, 58), lambda m: m.rounded_rectangle((.04 * k, 1.3 * k, 2.56 * k, 1.46 * k), 8, fill=255), .7, 1.2, 4)
    for i in range(4):
        x = .38 + i * .61; g = ((84, 150, 70), (120, 168, 84), (70, 134, 90), (140, 160, 96))[i]
        for _ in range(46): a, q = r.uniform(3.3, 6.1), r.uniform(.1, .5); X, Y = x + np.cos(a) * q * .62, .86 + np.sin(a) * q; s = r.uniform(.035, .06); v = int(r.integers(-22, 26)); d.line((x * k, .92 * k, X * k, Y * k), fill=(70, 110, 56), width=4); d.ellipse(((X - s) * k, (Y - s) * k, (X + s) * k, (Y + s) * k), fill=tuple(int(np.clip(c + v, 0, 255)) for c in g))
        if i % 2: [d.ellipse(((x + e - .03) * k, (.46 + abs(e)) * k, (x + e + .03) * k, (.52 + abs(e)) * k), fill=((196, 130, 206) if i == 1 else (250, 244, 226))) for e in (-.18, -.06, .08, .2)]
        shade(im, ((x - .24) * k, .86 * k, (x + .24) * k, 1.32 * k), (190, 100, 66), lambda m, x=x: (m.polygon([((x - .2) * k, .98 * k), ((x + .2) * k, .98 * k), ((x + .15) * k, 1.31 * k), ((x - .15) * k, 1.31 * k)], fill=255), m.rounded_rectangle(((x - .23) * k, .88 * k, (x + .23) * k, 1.0 * k), 8, fill=255)), .65, 1.25, 4)


@thing(3, 1.2)
def carrotbed(im, d, k, _="1"):  # a raised bed of carrots, one of them with big ideas
    shade(im, (.02 * k, .5 * k, 2.98 * k, 1.18 * k), (150, 106, 66), lambda m: m.rounded_rectangle((.04 * k, .52 * k, 2.96 * k, 1.16 * k), 16, fill=255), .7, 1.2, 5); d.rounded_rectangle((.14 * k, .58 * k, 2.86 * k, .94 * k), 14, fill=(92, 62, 42))
    for i in range(7):
        x = .36 + i * .38; big = 1.55 if i == 4 else 1
        d.polygon([((x - .06 * big) * k, .70 * k), ((x + .06 * big) * k, .70 * k), ((x + .03) * k, .84 * k), ((x - .03) * k, .84 * k)], fill=(238, 130, 44)); d.ellipse(((x - .065 * big) * k, (.70 - .05 * big) * k, (x + .065 * big) * k, .75 * k), fill=(246, 144, 54))
        for a in (-.5, -.25, 0, .25, .5): X, Y = x + a * .3 * big, .68 - (.36 - abs(a) * .18) * big; d.line((x * k, .68 * k, X * k, Y * k), fill=(74, 146, 62), width=11); [d.line(((x + (X - x) * t) * k, (.68 + (Y - .68) * t) * k, (x + (X - x) * t + s * .05) * k, (.68 + (Y - .68) * t - .05) * k), fill=(98, 172, 76), width=7) for t in (.45, .65, .85) for s in (-1, 1)]


@thing(.62, .8)
def yellowdoor(im, d, k, _="1"):  # Perrin's painting: a yellow front door
    shade(im, (.02 * k, .02 * k, .6 * k, .78 * k), (120, 82, 54), lambda m: m.rounded_rectangle((.02 * k, .02 * k, .6 * k, .78 * k), 8, fill=255), .75, 1.2, 4); d.rectangle((.08 * k, .08 * k, .54 * k, .72 * k), fill=(196, 222, 232))
    d.rectangle((.08 * k, .58 * k, .54 * k, .72 * k), fill=(150, 190, 120)); d.rectangle((.19 * k, .15 * k, .43 * k, .64 * k), fill=(250, 246, 232)); d.rectangle((.22 * k, .18 * k, .40 * k, .64 * k), fill=(250, 202, 44), outline=(176, 126, 20), width=4)
    d.ellipse((.36 * k, .40 * k, .39 * k, .43 * k), fill=INK); d.rectangle((.27 * k, .24 * k, .35 * k, .32 * k), fill=(170, 214, 232), outline=(176, 126, 20), width=3); [d.ellipse((x * k, .58 * k, (x + .06) * k, .64 * k), fill=(224, 84, 84)) for x in (.10, .46)]


@thing(.9, .55)
def bottle(im, d, k, _="1"):  # a green bottle on the sand, with a letter rolled up in it
    shade(im, (.04 * k, .14 * k, .86 * k, .48 * k), (110, 184, 150), lambda m: (m.rounded_rectangle((.05 * k, .15 * k, .62 * k, .46 * k), 30, fill=255), m.polygon([(.56 * k, .20 * k), (.80 * k, .26 * k), (.80 * k, .36 * k), (.56 * k, .42 * k)], fill=255)), .7, 1.4, 4)
    d.rounded_rectangle((.14 * k, .23 * k, .52 * k, .38 * k), 10, fill=(250, 240, 208), outline=(170, 146, 96), width=3); d.line((.33 * k, .23 * k, .33 * k, .38 * k), fill=(206, 62, 54), width=7); d.rectangle((.79 * k, .26 * k, .88 * k, .36 * k), fill=(176, 124, 76), outline=INK, width=3)


@thing(1.0, 1.1)
def doorsign(im, d, k, _="1"):  # a board on a post, with a great deal of writing on it
    shade(im, (.44 * k, .5 * k, .56 * k, 1.08 * k), (128, 88, 54), lambda m: m.rectangle((.45 * k, .5 * k, .55 * k, 1.07 * k), fill=255), .7, 1.2, 4)
    shade(im, (.03 * k, .06 * k, .97 * k, .66 * k), (236, 214, 164), lambda m: m.rounded_rectangle((.04 * k, .07 * k, .96 * k, .65 * k), 12, fill=255), .85, 1.1, 5)
    for y, a, b in ((.17, .14, .86), (.31, .2, .8), (.45, .14, .7)): d.line((a * k, y * k, b * k, y * k), fill=(170, 48, 40), width=13)
    d.line((.74 * k, .45 * k, .86 * k, .41 * k), fill=(60, 90, 160), width=9)


@thing(1.0, 1.25)
def pottednewt(im, d, k, _="1"):  # the mossy newt, wearing a flower pot
    from PIL import Image
    p = Image.open("public-godlee/battle/gl-newt.webp").convert("RGBA"); p = p.crop(p.getbbox()); w = int(.96 * k); p = p.resize((w, round(p.height * w / p.width))); im.alpha_composite(p, (int(.02 * k), int(1.24 * k) - p.height))
    shade(im, (.2 * k, .02 * k, .8 * k, .56 * k), (204, 108, 70), lambda m: m.polygon([(.32 * k, .04 * k), (.68 * k, .04 * k), (.76 * k, .44 * k), (.24 * k, .44 * k)], fill=255), .65, 1.25, 5)
    shade(im, (.18 * k, .38 * k, .82 * k, .56 * k), (214, 120, 78), lambda m: m.rounded_rectangle((.19 * k, .39 * k, .81 * k, .54 * k), 10, fill=255), .7, 1.25, 5)


@thing(2.0, 1.5)
def homeboard(im, d, k, _="1"):  # WHO'S HOME: rows of hooks, with a wooden name on each
    for x in (.2, 1.68): shade(im, (x * k, .1 * k, (x + .12) * k, 1.48 * k), (112, 78, 50), lambda m, x=x: m.rectangle((x * k, .1 * k, (x + .12) * k, 1.47 * k), fill=255), .7, 1.2, 4)
    shade(im, (.04 * k, .12 * k, 1.96 * k, 1.16 * k), (150, 104, 66), lambda m: m.rounded_rectangle((.05 * k, .13 * k, 1.95 * k, 1.15 * k), 14, fill=255), .8, 1.15, 5); d.rounded_rectangle((.5 * k, .18 * k, 1.5 * k, .34 * k), 8, fill=(250, 240, 210), outline=INK, width=3); d.line((.62 * k, .26 * k, 1.38 * k, .26 * k), fill=(170, 48, 40), width=11)
    for r in range(3):
        for c in range(6): x, y = .16 + c * .29, .42 + r * .24; d.line(((x + .11) * k, y * k, (x + .11) * k, (y + .05) * k), fill=(230, 190, 90), width=6); d.rounded_rectangle((x * k, (y + .04) * k, (x + .23) * k, (y + .17) * k), 6, fill=((236, 206, 150), (206, 226, 200), (244, 196, 170))[(r + c) % 3], outline=INK, width=3); d.line(((x + .05) * k, (y + .105) * k, (x + .18) * k, (y + .105) * k), fill=(96, 70, 60), width=5)


@thing(1.0, .7)
def biscuittin(im, d, k, _="1"):  # Nan's biscuit tin, with its lid off
    shade(im, (.12 * k, .2 * k, .72 * k, .68 * k), (196, 66, 58), lambda m: m.rounded_rectangle((.13 * k, .24 * k, .71 * k, .67 * k), 12, fill=255), .7, 1.25, 5); d.ellipse((.13 * k, .14 * k, .71 * k, .34 * k), fill=(92, 60, 44), outline=INK, width=4)
    for x, y in ((.2, .15), (.36, .13), (.5, .16)): d.ellipse((x * k, y * k, (x + .15) * k, (y + .13) * k), fill=(226, 178, 106), outline=(150, 104, 54), width=3)
    d.rounded_rectangle((.24 * k, .42 * k, .6 * k, .56 * k), 6, fill=(250, 236, 200), outline=INK, width=3); d.line((.3 * k, .49 * k, .54 * k, .49 * k), fill=(120, 70, 60), width=7); shade(im, (.62 * k, .46 * k, .98 * k, .68 * k), (214, 84, 72), lambda m: m.ellipse((.63 * k, .47 * k, .97 * k, .67 * k), fill=255), .75, 1.25, 4)


@thing(1.7, .8)
def blanketbed(im, d, k, _="1"):  # one blanket, for two, and half a loaf
    shade(im, (.04 * k, .16 * k, 1.24 * k, .76 * k), (96, 130, 170), lambda m: m.polygon([(.08 * k, .3 * k), (.5 * k, .18 * k), (1.18 * k, .24 * k), (1.22 * k, .66 * k), (.62 * k, .74 * k), (.06 * k, .66 * k)], fill=255), .7, 1.2, 5)
    for a in (.3, .55, .8, 1.02): d.line((a * k, .24 * k, (a - .06) * k, .7 * k), fill=(214, 196, 150), width=10)
    shade(im, (1.26 * k, .38 * k, 1.68 * k, .7 * k), (206, 150, 86), lambda m: m.pieslice((1.1 * k, .38 * k, 1.66 * k, .7 * k), 270, 90, fill=255), .7, 1.25, 4); d.ellipse((1.31 * k, .4 * k, 1.44 * k, .68 * k), fill=(250, 232, 192), outline=INK, width=3)


@thing(7, 8)
def lamplight(im, d, k, size="3.3"):  # what a lantern lights up on the sand: size is how many tiles across and down
    from PIL import Image, ImageFilter
    w, h = (int(v) for v in size.split(".")); g = Image.new("RGBA", im.size, (255, 206, 40, 0)); q = ImageDraw.Draw(g); box = lambda o: ((3.5 - w / 2 - o) * k, (4 - h / 2 - o) * k, (3.5 + w / 2 + o) * k, (4 + h / 2 + o) * k)
    q.rounded_rectangle(box(.1), int(.9 * k), fill=(255, 210, 50, 150)); im.alpha_composite(g.filter(ImageFilter.GaussianBlur(.05 * k)))
    d.rounded_rectangle(box(.04), int(.85 * k), outline=(255, 246, 170, 230), width=int(.05 * k))


@thing(1.5, 1.6)
def pillowsign(im, d, k, _="1"):  # a pillowcase on a broom, with a spoon painted on it
    shade(im, (.7 * k, .1 * k, .8 * k, 1.58 * k), (170, 122, 74), lambda m: m.rectangle((.71 * k, .1 * k, .79 * k, 1.57 * k), fill=255), .7, 1.2, 4)
    shade(im, (.08 * k, .14 * k, 1.42 * k, 1.0 * k), (244, 244, 250), lambda m: m.polygon([(.1 * k, .18 * k), (.75 * k, .14 * k), (1.4 * k, .2 * k), (1.36 * k, .96 * k), (.8 * k, .9 * k), (.14 * k, .99 * k)], fill=255), .85, 1.05, 5)
    d.ellipse((.18 * k, .38 * k, .66 * k, .74 * k), fill=(120, 128, 140)); d.polygon([(.6 * k, .53 * k), (1.12 * k, .49 * k), (1.12 * k, .63 * k), (.6 * k, .59 * k)], fill=(120, 128, 140)); d.ellipse((1.02 * k, .48 * k, 1.3 * k, .64 * k), fill=(120, 128, 140)); d.ellipse((.25 * k, .44 * k, .57 * k, .66 * k), fill=(206, 212, 220))


@thing(1.4, 1.4)
def bangsign(im, d, k, _="1"):  # the Mayor's side: a gold star with a trumpet's worth of noise in it
    shade(im, (.64 * k, .7 * k, .76 * k, 1.38 * k), (128, 88, 54), lambda m: m.rectangle((.65 * k, .7 * k, .75 * k, 1.37 * k), fill=255), .7, 1.2, 4)
    star = lambda a, b: [((.7 + np.cos(i * np.pi / 12) * (a if i % 2 else b)) * k, (.56 + np.sin(i * np.pi / 12) * (a if i % 2 else b) * .82) * k) for i in range(24)]
    shade(im, (.02 * k, .0, 1.38 * k, 1.12 * k), (250, 196, 50), lambda m: m.polygon(star(.46, .66), fill=255), .8, 1.15, 5); d.polygon(star(.33, .47), fill=(206, 50, 44))
    for x in (.52, .82): d.rounded_rectangle(((x - .05) * k, .36 * k, (x + .05) * k, .62 * k), 8, fill=(255, 250, 236)); d.ellipse(((x - .055) * k, .67 * k, (x + .055) * k, .77 * k), fill=(255, 250, 236))
