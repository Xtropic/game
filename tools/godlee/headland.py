"""The lighthouse headland, made homely (Mathew, 22 December 2026: the lighthouse is his home, and it grows as the story goes on).

    <venv>/python tools/godlee/headland.py

Takes the finished painting (kept untouched in ~/code/god-lee-private/art/city-backup), paints out the bare squares, lays proper planks on the
jetty, and puts everything that stands up on one sheet: the tower and cottage, the lighthouse works, and things that come with each friend who
takes a chair on the council. Solid things stand only on solid tiles (maps.py: the bench, the washing line and the lamps were given theirs)."""
import glob, json, os, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import cityart as A, oldart  # noqa: E401,F401
D, KEEP, K = "public-godlee/painted/lighthouse/", os.path.expanduser("~/code/god-lee-private/art/city-backup/lighthouse/"), 128  # K: pixels to a tile
if not os.path.exists(KEEP): os.makedirs(KEEP); [os.replace(f, KEEP + os.path.basename(f)) for f in glob.glob(D + "*")]
im = Image.open(KEEP + "ground.webp").convert("RGB"); r = np.random.default_rng(3)

def paper(q, box):  # white paper left between the cottage wall and the beam beside it
    a = np.asarray(q.convert("RGB").crop(box)).astype(int); return Image.fromarray(((a.min(-1) > 175) & (np.ptp(a, -1) < 26)).astype(np.uint8) * 255).filter(ImageFilter.MaxFilter(3))
im.paste(im.crop((1890, 398, 1931, 480)), (1827, 398), paper(im, (1827, 398, 1868, 480)))

def slab(q, box):  # a corner of blue ground left on under the cottage
    a = np.asarray(q.convert("RGB").crop(box)).astype(int); return Image.fromarray((a[..., 2] > a[..., 0] + 8).astype(np.uint8) * 255).filter(ImageFilter.MaxFilter(9))
im.paste(im.crop((1300, 800, 1520, 880)), (1330, 690), slab(im, (1330, 690, 1550, 770)))

def sand(q, box):  # bits of path behind the houses that lead nowhere
    a = np.asarray(q.convert("RGB").crop(box)).astype(int); return Image.fromarray(((a[..., 0] - a[..., 2] > 42) & (a[..., 0] > 165) & (a[..., 0] > a[..., 1] + 12)).astype(np.uint8) * 255).filter(ImageFilter.MaxFilter(15)).filter(ImageFilter.GaussianBlur(4))
im.paste(im.crop((2130, 540, 2490, 1140)), (1040, 100), sand(im, (1040, 100, 1400, 700)))
im.paste(im.crop((1060, 590, 1180, 690)), (940, 590), sand(im, (940, 590, 1060, 690)))

# a loose plank off the end of Nan's roof, and a frame somebody once drew round the end of the jetty
PLANK = [(493, 117), (533, 90), (533, 275), (505, 275), (505, 262), (478, 262), (478, 200), (488, 186), (488, 169), (497, 168), (497, 142), (508, 138), (512, 130), (508, 121), (500, 119)]
def plank(size, ox, oy): m = Image.new("L", size, 0); ImageDraw.Draw(m).polygon([(x + ox, y + oy) for x, y in PLANK], fill=255); return m.filter(ImageFilter.GaussianBlur(.8))
m = plank(im.size, 1349, 231).crop((1820, 300, 1900, 520)); im.paste(im.crop((1900, 300, 1980, 520)), (1820, 300), m)
im.paste(im.crop((2342, 2080, 2458, 2094)), (2342, 2107)); a = np.asarray(im.crop((2342, 2107, 2394, 2134))).astype(int); im.paste(im.crop((2342, 2078, 2394, 2105)), (2342, 2107), Image.fromarray((a.max(-1) < 100).astype(np.uint8) * 255).filter(ImageFilter.MaxFilter(5)))

# the bare squares: grass from beside them, with a soft ragged edge
for x, y, dx, dy in ((19, 6, 2, 0), (23, 6, -2, 0), (20, 13, 2, 0), (24, 13, -2, 0), (9, 13, 2, 0), (18.1, 16.2, 2.2, -1.6)):
    a = [int((v - .2) * K) for v in (x, y)]; s = int(1.42 * K); p = im.crop((a[0] + int(dx * K), a[1] + int(dy * K), a[0] + int(dx * K) + s, a[1] + int(dy * K) + s))
    if y == 16.2: s = int(1.1 * K); p = p.crop((0, 0, s, int(.5 * K)))
    m = Image.new("L", p.size, 0); ImageDraw.Draw(m).rounded_rectangle((12, 12, p.width - 12, p.height - 12), 30, fill=255); im.paste(p, tuple(a), m.filter(ImageFilter.GaussianBlur(7)))

for x, y, w, hh, sx, sy in ((3018, 590, 124, 104, 2930, 684), (1868, 296, 46, 226, 1906, 296)):  # a flower bush cut off square, and a dark line beside Nan's cottage
    p = im.crop((sx, sy, sx + w, sy + hh)); m = Image.new("L", p.size, 0); ImageDraw.Draw(m).rounded_rectangle((8, 8, w - 8, hh - 8), 12, fill=255); im.paste(p, (x, y), m.filter(ImageFilter.GaussianBlur(4)))

# the tower's door was a hatch no higher than Lee's knee: a proper one, stone round it, two worn steps, under the big window
def towerdoor():
    Z = 3; q = Image.new("RGBA", (150 * Z, 156 * Z), (0, 0, 0, 0)); d = ImageDraw.Draw(q); ink = (46, 40, 40); b = lambda *v: tuple(int(i * Z) for i in v); c = np.random.default_rng(4)
    d.rounded_rectangle(b(4, 0, 142, 142), 10 * Z, fill=(120, 118, 116)); d.rectangle(b(20, 14, 126, 142), fill=(58, 44, 38))
    for i, (x0, y0, x1, y1) in enumerate([(5, 14 + j * 22, 21, 34 + j * 22) for j in range(6)] + [(125, 14 + j * 22, 141, 34 + j * 22) for j in range(6)] + [(6 + j * 19.4, 0, 24 + j * 19.4, 13) for j in range(7)]):
        v = int(c.integers(-12, 13)); d.rounded_rectangle(b(x0, y0, x1, y1), 4 * Z, fill=(186 + v, 180 + v, 168 + v), outline=ink, width=Z + 1)
    for i in range(6): v = int(c.integers(-9, 10)); d.rectangle(b(24 + i * 16.5, 17, 40 + i * 16.5, 142), fill=(48 + v, 142 + v, 82 + v), outline=(26, 74, 48), width=Z)
    for y in (32, 112): d.rounded_rectangle(b(26, y, 98, y + 7), 2 * Z, fill=(54, 50, 52)); [d.ellipse(b(x, y + 2, x + 3, y + 5), fill=(150, 146, 140)) for x in (32, 60, 88)]
    d.ellipse(b(60, 50, 86, 76), fill=(250, 214, 122), outline=ink, width=3 * Z); d.line(b(73, 50, 73, 76), fill=ink, width=2 * Z); d.line(b(60, 63, 86, 63), fill=ink, width=2 * Z)
    d.ellipse(b(106, 80, 115, 89), fill=(226, 184, 84), outline=ink, width=Z)
    for x0, y0, x1, y1, v in ((14, 136, 132, 146, 206), (6, 145, 140, 155, 184)): d.rounded_rectangle(b(x0, y0, x1, y1), 3 * Z, fill=(v, v - 6, v - 16), outline=ink, width=Z + 1)
    return q.resize((150, 156), Image.LANCZOS)
door = towerdoor(); im.paste(door, (735, 766), door)

# the jetty: long boards, each its own colour, nailed to a beam, on posts in the water
def boards(x0, y0, x1, y1, across):
    lay = Image.new("RGB", (x1 - x0, y1 - y0)); d = ImageDraw.Draw(lay); n = (y1 - y0 if across else x1 - x0); step = 26
    for i in range(0, (x1 - x0 if across else y1 - y0), step):
        c = np.array([170, 122, 76]) * r.uniform(.86, 1.12); q = (i, 0, i + step - 2, n) if across else (0, i, n, i + step - 2); d.rectangle((0, 0, 0, 0)); d.rectangle(q, fill=tuple(int(v) for v in c)); e = (i, 0, i + 3, n) if across else (0, i, n, i + 3); d.rectangle(e, fill=tuple(int(min(255, v * 1.2)) for v in c))
        g = (i + step - 3, 0, i + step, n) if across else (0, i + step - 3, n, i + step); d.rectangle(g, fill=(78, 50, 32)); [d.line(((i + int(o), 0), (i + int(o) + 2, n)) if across else ((0, i + int(o)), (n, i + int(o) + 2)), fill=tuple(int(v * .86) for v in c), width=1) for o in r.uniform(6, step - 6, 2)]
        for v in ((14, n - 16) if n < 200 else (14, n // 2, n - 16)): d.ellipse((i + 10, v, i + 15, v + 5) if across else (v, i + 10, v + 5, i + 15), fill=(70, 48, 34))
    im.paste(lay, (x0, y0)); d = ImageDraw.Draw(im); d.rectangle((x0 - 3, y0 - 3, x1 + 3, y1 + 3), outline=(66, 42, 28), width=6)
sea = im.crop((300, 2436, 1400, 2816)); m = Image.new("L", sea.size, 0); ImageDraw.Draw(m).rectangle((16, 16, sea.width - 16, sea.height), fill=255); im.paste(sea, (1560, 2436), m.filter(ImageFilter.GaussianBlur(9)))  # the old jetty's edges go under the sea
sh = Image.new("RGBA", im.size, (0, 0, 0, 0)); ds = ImageDraw.Draw(sh); ds.rectangle((1662, 2440, 2580, 2742), fill=(10, 50, 70, 120)); ds.rectangle((2050, 2180, 2236, 2440), fill=(10, 50, 70, 110)); im = Image.alpha_composite(im.convert("RGBA"), sh.filter(ImageFilter.GaussianBlur(14))).convert("RGB")
boards(2048, 2090, 2222, 2432, False); boards(1650, 2428, 2572, 2700, True); d = ImageDraw.Draw(im)
for x in range(1664, 2572, 148): d.rectangle((x, 2694, x + 26, 2738), fill=(92, 62, 42), outline=(50, 32, 22), width=4); d.rectangle((x - 2, 2684, x + 28, 2704), fill=(150, 106, 66), outline=(50, 32, 22), width=4)

things = []  # (picture, x, foot row, width, extras): on the sheet, in front of whoever stands behind
def put(pic, x, y, w, base=None, **e): q = A.picture(pic if "/" in pic else "made/" + pic) if isinstance(pic, str) else pic; things.append((q.resize((round(w * K), round(q.height * w * K / q.width)), Image.LANCZOS), x, y + 1.08, dict(e, base=base if base is not None else y + .75)))
for f in json.load(open(KEEP + "fronts.json")): q = Image.open(KEEP + f["f"]).convert("RGBA"); f["f"] == "front0.webp" and q.alpha_composite(door.crop((0, 0, 150, 147)), (24, 719)); f["f"] == "front1.webp" and q.paste((0, 0, 0, 0), (0, 0), plank(q.size, 0, 0)); f["f"] == "front1.webp" and q.paste((0, 0, 0, 0), (478, 167), paper(q, (478, 167, 519, 249))); f["f"] == "front1.webp" and q.paste((0, 0, 0, 0), (0, 459), slab(q, (0, 459, 200, min(549, q.height)))); things.append((q, f["x"], f["y"] + q.height / K, dict(base=f["base"])))
def low(q):  # the hall without its middle storey, so that its door is as tall as a person
    a = np.array(q); H, W = a.shape[:2]; X, Y = np.arange(W) * 1000 / H, np.arange(H)[:, None] * 1000 / H; cut, D = np.where(X < 310, 500 - .39 * (310 - X), 500 - .31 * (X - 310)), 240; n = round(D * H / 1000)
    top = a.copy(); top[Y >= cut] = 0; top = np.concatenate([np.zeros((n, W, 4), a.dtype), top[:H - n]]); a[Y < cut + D] = 0; return Image.alpha_composite(Image.fromarray(top), Image.fromarray(a)).crop((0, n, W, H))
def bigdoor(q):  # the workshop's double doors, half as big again
    W, H = q.size; b = [int(v) for v in (.255 * W, .69 * H, .49 * W, .905 * H)]; d = q.crop(b); m = Image.new("L", q.size, 0); ImageDraw.Draw(m).polygon([(x / 700 * W, y / 728 * H) for x, y in ((187, 562), (187, 530), (214, 511), (258, 504), (302, 512), (333, 536), (333, 562), (329, 566), (330, 690), (192, 690), (195, 562))], fill=255)
    d.putalpha(m.crop(b).filter(ImageFilter.GaussianBlur(1))); w, h = int(d.width * 1.15), int(d.height * 1.15); q = q.copy(); q.alpha_composite(d.resize((w, h), Image.LANCZOS), (b[0] - (w - d.width) // 2, b[3] - h)); return q
for b, q, x, y, w in ("workshop", bigdoor(A.cut("puddlebrook/salthut").convert("RGBA")), 23.95, 9, 4.3), ("kennel", "kennelhouse", 3.5, 13, 4.0), ("garden", "glasshouse", 20.6, 4, 3.8), ("hall", low(Image.open(KEEP + "b-hall.webp").convert("RGBA")), 11.5, 14, 4.5): put(q, x, y - 1.08, w, base=y, when=f"hq.{b}1")
put("lookout", 26.15, 4.1, 2.7, when="hq.tower1"); put("sailboat", 20.7, 19.4, 4.0, when="hq.dock1"); put("rowboat:c0563e", 9.6, 19.5, 2.9)
# always there: his home
put("washing:3", 15.3, 1.0, 3.4, base=1.8); [put("post", x, 1, .3) for x in (15.2, 18.5)]; put("bench", 18.0, 14, 1.9); [put("lamppost", x - .02, y, 1.05) for x, y in ((8, 7), (15, 6), (17, 14), (22, 11))]
put("tree:2", 24.4, 3, 2.3); put("appletree:1", 26.3, 6, 2.3, until="hq.tower1"); put("bush:3-berry", 26.7, 6, 1.6, when="hq.tower1"); put("appletree:3", 2.4, 11, 2.2); put("rock:2", 21.8, 15, 1.4)
# each friend who takes a chair changes something: boxes to begin with, then theirs
for x, y, chair, pic, w in ((19, 6, "panic", "table1:jar", 1.05), (23, 6, "clatter", "table1:book", 1.05), (20, 13, "mayor", "board", 1.7), (24, 13, "brakk", "dummy", 1.25), (9, 13, "snooze", "barrel:apples", 1.0)):
    put("crate:" + ("straw", "books", "veg")[x % 3], x, y, 1.0, until="chair." + chair); put(pic, x + .5 - w / 2, y, w, when="chair." + chair)
put("rock:4", 9.8, 15, 1.4, until="chair.root"); put("tree:4", 9.4, 15, 2.2, when="chair.root")
put("bunting", 7.3, 2.7, 3.6, base=30, when="chair.mayor"); put("pennant:e0b040", 11.35, .7, .8, base=5.9, when="chair.nan"); put("houseplant:1", 14.05, 5, .75, when="chair.panic")

S, X, Y, row, at = [], 0, 0, 0, {}
for i in sorted(range(len(things)), key=lambda i: -things[i][0].height):
    q = things[i][0]
    if X + q.width > 2048: X, Y, row = 0, Y + row + 2, 0
    at[i] = [X, Y, q.width, q.height]; X += q.width + 2; row = max(row, q.height)
sheet = Image.new("RGBA", (2048, Y + row), (0, 0, 0, 0)); [sheet.paste(things[i][0], tuple(at[i][:2])) for i in at]
sheet.save(D + "sheet.webp", quality=86, method=6); im.save(D + "ground.webp", quality=84, method=6)
idx = json.load(open("public-godlee/painted/index.json")); e = idx["gl-lighthouse"]; e.pop("builds", None)
e.update(sheet="sheet.webp", fronts=[dict(r=at[i], x=round(x, 3), y=round(foot - q.height / K, 3), k=1 / K, **t) for i, (q, x, foot, t) in enumerate(things)])
json.dump(idx, open("public-godlee/painted/index.json", "w"), indent=1)
qc = im.convert("RGBA")
for flags in ((), ("all",)):
    c = qc.copy()
    for i, (q, x, foot, t) in sorted(enumerate(things), key=lambda v: v[1][3]["base"]):
        if (not t.get("when") or flags) and not (t.get("until") and flags): c.alpha_composite(q, (max(0, int(x * K)), max(0, int(foot * K) - q.height)))
    c.convert("RGB").resize((1920, 1408)).save(os.path.join(os.environ.get("QC", "/tmp"), "headland%d.jpg" % len(flags)), quality=88)
print(sheet.size, [os.path.getsize(D + f) // 1024 for f in ("sheet.webp", "ground.webp")])
