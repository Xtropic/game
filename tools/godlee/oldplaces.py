"""Repaints the older places with the city kit, so they look like the new cities (Mathew, 22 December 2026: "Every town appears to be a
one screen town"; the look of the older places).  Nothing here changes where Lee can walk: only the pictures.

    <venv>/python tools/godlee/oldplaces.py [name ...]     eastroad, frozenlake, in-home, ...; none: all of them
    <venv>/python tools/godlee/oldplaces.py --check        only checks that nothing solid-looking stands on a tile Lee walks on

Each outdoor place has a function below. It gets the map as a grid of ground kinds, may redraw the ground (a rounder lake, a ragged snow line)
and puts pictures on the solid tiles. Rooms are furnished by rule (furnish), with their own touches in ROOMS. Pictures: cityart.py and oldart.py."""
import json, os, sys, time
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
SOLID = {"tree", "pines", "rock", "crate", "water", "roof", "wall", "fence", "tent", "campfire", "stonewall", "cliff", "flag", "well", "table", "shelf", "bed", "iwall", "boiler", "stall", "hay", "cloud"}
CLEAR = {"tree", "pines", "crate", "roof", "wall", "tent", "campfire", "flag", "well", "table", "shelf", "bed", "boiler", "stall", "hay"}  # drawn here as pictures


class Place:
    def __init__(p, name):
        d = json.load(open(f"data/maps/gl-{name}.json")); L = d["legend"]; p.name = name; p.was = [[L.get(c, "grass") for c in r] for r in d["rows"]]
        p.g = [r[:] for r in p.was]; p.h, p.w = len(p.g), len(p.g[0]); p.items = []; p.keep = set(); p.r = np.random.default_rng(sum(map(ord, name))); p.art = {}; p.odd = []

    def at(p, *kinds): return [(x, y) for y in range(p.h) for x in range(p.w) if p.was[y][x] in kinds]
    def solid(p, x, y): return not (0 <= x < p.w and 0 <= y < p.h) or p.was[y][x] in SOLID
    def ground(p, kinds, new, box=None):
        for x, y in p.at(*kinds):
            if box is None or box[0] <= x <= box[2] and box[1] <= y <= box[3]: p.g[y][x] = new
    def fill(p, x0, y0, x1, y1, new):
        for y in range(y0, y1 + 1):
            for x in range(x0, x1 + 1): p.g[y][x] = new

    def put(p, pic, x, y, w, dy=.1, flat=False, hang=False, foot=None):
        """A picture w tiles wide, its left edge at x and its foot on row y. foot: how many tiles it blocks, for the check."""
        if x < -2.9 or x + w > p.w + 2.9: return
        if not flat and w > .9: k = round(w * 5) / 5; x += (w - k) / 2; w = k  # a few sizes only: each size of a picture is on the sheet once
        p.items.append(dict(pic=pic if "/" in pic else "made/" + pic, x=round(float(x), 2), y=round(float(y), 2), w=round(float(w), 2), dy=dy, **({"flat": True} if flat else {}), **({"hang": True} if hang else {})))
        if not flat and not hang:
            mid = x + w / 2; half = (foot or min(w * .5, 1)) / 2 - .05
            for xx in {int(np.floor(mid - half)), int(np.floor(mid + half))}:
                if not p.solid(xx, int(np.floor(y + .3))): p.odd.append((pic, xx, y))

    def on(p, pic, tiles, w, jit=.0, n=4):  # one picture on each of these tiles; {} in pic: which of n
        for x, y in tiles:
            k = w * p.r.uniform(.88, 1.1) if jit else w; p.put(pic.replace("{}", str(int(p.r.integers(n)) + 1)), x + .5 - k / 2 + p.r.uniform(-jit, jit), y, k, dy=.08 + p.r.uniform(-jit, jit) * .4, foot=.5)

    def scatter(p, kinds, on, every, w=1.0):  # small flat things on open ground
        busy = {(x + dx, y + dy) for x, y in p.at("trail", "path", "exit", "door", "bridge", "steps") for dx in (-1, 0, 1) for dy in (-1, 0, 1)}
        for x in range(p.w):
            for y in range(p.h):
                if p.g[y][x] == on and p.was[y][x] not in SOLID and (x, y) not in busy and p.r.random() < 1 / every: p.put(str(p.r.choice(kinds)), x + p.r.uniform(-.2, .1), y + p.r.uniform(-.3, .1), w * p.r.uniform(.8, 1.15), flat=True)

    def wood(p, *a, **k):
        """The edge of the woods is part of the ground's picture: nobody walks behind it, and it would fill the sheet."""
        old = p.items; p.items = []; g = k.pop("gap", (99, 99)); p._wood(*a, **k); p.items = [i for i in p.items if i["x"] + i["w"] < g[0] + .4 or i["x"] > g[1] - .4]; p.items = old + [dict(i, flat=True) for i in sorted(p.items, key=lambda i: i["y"])]
    def _wood(p, pic, sides="tblr", w=2.3, bush=None, pick=None):
        """Woods round the edge, thick and uneven, instead of a row of the same tree. pick(x): another picture for this column."""
        P = lambda x: (pick(x) if pick else pic).replace("{}", str(int(p.r.integers(4)) + 1))
        if "t" in sides:
            for y, off, k in ((-1, 0, .8), (-.45, .55, .9), (0, .2, 1)):
                for x in np.arange(-2.4, p.w + .6, 1.25): p.put(P(x), x + off + p.r.uniform(-.3, .3), min(0, y + p.r.uniform(-.1, .15)), w * k * p.r.uniform(.85, 1.1), foot=.3)
        for side, x0 in (("l", (-2.6, -1.4, -.55)), ("r", (p.w + .5, p.w - .75, p.w - 1.5))):
            if side in sides:
                for y in np.arange(1.2, p.h - 1, 1.15):
                    if any(not p.solid(0 if side == "l" else p.w - 1, int(y) - q) for q in (-1, 0, 1, 2)): continue  # the way out
                    for i, x in enumerate(x0):
                        if i < 2 or p.solid(int(x + w / 2), int(y)): p.put(P(x), x + p.r.uniform(-.18, .18), y + p.r.uniform(-.2, .2), w * p.r.uniform(.72, .9), foot=.3)
        if "b" in sides:  # low along the front, so nothing hides Lee
            if bush: [p.put((bush if p.g[p.h - 2][min(p.w - 1, max(0, int(x)))] != "snow" else "rock:{}-snow").replace("{}", str(int(p.r.integers(4)) + 1)), x + p.r.uniform(-.2, .2), p.h - 1, p.r.uniform(1.1, 1.6), foot=.3) for x in np.arange(-2.6, p.w + 1, 1.05) if p.solid(int(x + .7), p.h - 1) and p.solid(int(x + .2), p.h - 1) and p.solid(int(x + 1.2), p.h - 1)]
            for y, off in ((p.h + .9, 0), (p.h + 1.7, .6)):
                for x in np.arange(-2.4, p.w + .6, 1.3):
                    if not {int(x + off + .6), int(x + off + 1.6)} & {q for q in range(p.w) if not p.solid(q, p.h - 1)}: p.put(P(x), x + off + p.r.uniform(-.3, .3), y, w * p.r.uniform(.75, .92), foot=.3)

    def entry(p):
        for x, y in p.at("exit"):  # the way on is the same path, not a mat of its own
            n = [p.g[b][a] for a, b in ((x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)) if 0 <= a < p.w and 0 <= b < p.h and p.g[b][a] in ("path", "trail")]
            if n: p.g[y][x] = n[0]
        out = not any("iwall" in r for r in p.was); base = lambda k: k in CLEAR or k == "door" and out; near = {}  # outdoors a door is on its house, never on the ground
        for y in range(p.h):
            for x in range(p.w):
                if base(p.g[y][x]) and (x, y) not in p.keep:  # what lies under a thing is the ground beside it
                    n = [p.g[b][a] for q in (1, 2, 3) for b in range(max(0, y - q), min(p.h, y + q + 1)) for a in range(max(0, x - q), min(p.w, x + q + 1)) if p.g[b][a] not in SOLID | {"door", "exit"}]; near[x, y] = max(sorted(set(n)), key=n.count) if n else p.art.get("floor", "grass")
        for (x, y), k in near.items(): p.g[y][x] = k
        a = dict(region="puddle", px=84, grade={}, cliff=2.2, sideways=[], quality=80); a.update(p.art); a.pop("floor", None)
        return dict(a, draw=p.g, covered=[], items=p.items)


# ---------------------------------------------------------------- outdoors
def eastroad(p):  # spring at the lighthouse end, winter at the other, and the snow line wandering in between
    p.art = dict(region="puddle"); n = p.r.normal(0, 1, p.h)
    for y in range(p.h):
        for x in range(p.w):
            if p.was[y][x] in ("snow", "grass", "tree", "rock", "crate"): p.g[y][x] = "snow" if x > 27 + 3 * np.sin(y * .9) + n[y] * .8 else "grass"
    p.wood("tree:{}", "tb", bush="bush:{}", gap=(17.2, 20.8), pick=lambda x: "tree:{}" if x < 23 + p.r.uniform(-5, 5) else "snowpine:{}")
    p.fill(18, 0, 19, 0, "water"); p.fill(18, 13, 19, 13, "water")  # the river comes out of the woods and goes back in
    for x, y in p.at("tree"):
        if 0 < y < p.h - 1: (x, y) == (30, 3) or p.on("tree:{}" if x < 22 else "snowpine:{}", [(x, y)], 2.2)
    p.on("rock:{}", [t for t in p.at("rock") if t[0] < 24], 1.3); p.on("rock:{}-snow", [t for t in p.at("rock") if t[0] >= 24], 1.35)
    p.put("snowpine:2", 28.5, 3, 4.0); p.put("mound", 29.2, 4, 2.6)  # the old mound, under the biggest pine on the road
    p.scatter(["tuft:grass", "tuft:daisies", "tuft:fern", "tuft:daisies"], "grass", 7, 1.2); p.scatter(["tuft:snow", "tuft:pebbles"], "snow", 13, 1.0)


def brookside(p):  # the brook with its mill, Granny and Grandad's cottage and allotment, a clearing in the woods
    p.art = dict(region="puddle"); ring = [(x, y) for x, y in p.at("tree") if 21 < x < 31 and 11 < y < 19]; low = lambda t: t[1] in (12, 18) or (t[0] + t[1]) % 2
    p.wood("tree:{}", bush="bush:{}-berry"); p.put("puddlebrook/salthut|flip=1", 4.8, 6, 5.8); p.put("puddlebrook/watermill", 16.2, 5, 6.2); p.fill(14, 0, 15, 0, "water"); p.fill(14, 21, 15, 21, "water")
    p.on("tree:{}", [t for t in p.at("pines") if t[0] > 3 and (t[0] + t[1]) % 2], 2.3, jit=.1); p.on("tree:{}", [t for t in ring if low(t) and t[1] < 18], 2.1, jit=.1); p.on("bush:{}", [t for t in ring if not low(t) or t[1] == 18], 1.5, jit=.1)
    p.on("rock:{}", p.at("rock"), 1.3); p.put("crate:straw", 16, 6, 1.0); p.g[6][25] = "grass"; p.put("log", 24.1, 6, 2.7)
    side = [(x, y) for x, y in p.at("fence") if y > 11]; p.ground(("fence",), "grass", (0, 12, 33, 21)); p.on("bush:{}-berry", side, 1.35)  # the allotment: a fence along the front of it, berry hedges down its sides
    p.fill(4, 12, 9, 16, "path"); [p.put("turnips" if y % 2 else "tuft:fern", x + .05, y - .1, 1.35, flat=True) for y in range(12, 17) for x in ((4, 5.5, 8) if y % 2 else (4, 5, 6, 8, 9)) if not (x in (6, 7) and y == 13)]
    p.scatter(["tuft:grass", "tuft:daisies", "tuft:fern", "tuft:daisies"], "grass", 7, 1.2)


def frozenlake(p):  # a round lake in a ring of firs
    p.art = dict(region="frost")
    p.ground(("plank", "water", "rock"), "snow"); p.put("icelake", 8.3, 17.8, 19, dy=0, flat=True)
    p.wood("snowpine:{}", w=2.1, bush="rock:{}-snow"); p.on("snowpine:{}", [(x, y) for x, y in p.at("tree") if 0 < x < p.w - 1 and 0 < y < p.h - 1], 2.0); p.on("rock:{}-snow", [t for t in p.at("rock") if t[0] != 5 and t[0] != 6 or t[1] > 9], 1.4); p.put("reindeer", 3.9, 6, 2.2); p.put("reindeer:7e6450", 5.1, 8, 2.2)  # the herd in its pen
    for x, y in p.at("water"): p.put("icehole", x - .35, y, 1.7, dy=.32, flat=True)
    p.put("frostmoor/ger_a", 26.7, 4, 3.7); p.on("firepit", p.at("campfire"), 1.5); p.scatter(["tuft:snow", "tuft:dry", "tuft:pebbles"], "snow", 15, 1.0); p.items = [i for i in p.items if "tuft" not in i["pic"] or ((i["x"] - 17.4) / 10) ** 2 + ((i["y"] - 12) / 6.4) ** 2 > 1]


def orchard(p):
    p.art = dict(region="puddle"); inner = [(x, y) for x, y in p.at("tree") if 0 < x < p.w - 1 and 0 < y < p.h - 1]
    p.wood("tree:{}", bush="bush:{}-berry"); p.on("appletree:{}", inner, 2.15, jit=.08, n=6); p.put("greyford/farmhouse|flip=1", 20.53, 3, 5.8)
    for i, (x, y) in enumerate(p.at("crate")): p.put("beehive:" + ("f2dc9a", "a8cfd8", "e6a890", "b8d69a", "f2dc9a")[i % 5], x - .02, y, 1.1)
    p.on("rock:{}", p.at("rock"), 1.3)
    for x, y in ((21, 15), (26, 15), (21, 18), (26, 18)): p.g[y][x] = "grass"; p.put("bush:%d" % (x % 5), x - .2, y, 1.4)
    p.put("ducklings", 23.2, 17, 1.5, flat=True); p.put("duck", 24.9, 16.3, .9, flat=True); p.put("duck:b08a5a", 22.2, 16.1, .85, flat=True)
    for x, y in p.at("flowers"): p.put("tuft:daisies", x - .1, y, 1.25, flat=True); p.put("tuft:daisies", x + .2, y - .45, 1.1, flat=True)
    p.scatter(["tuft:grass", "tuft:daisies", "tuft:fern"], "grass", 8, 1.2)


def mangroves(p):  # trees on stilts, standing in green water
    p.art = dict(region="tide", grade={"water": [[104, 172, 158], .62, .95]}); t = set(p.at("tree"))
    for x, y in t: p.g[y][x] = "water"
    done = set()
    for x, y in sorted(t, key=lambda q: (q[1], q[0])):
        if (x + y * 2) % 3 == 0 or (x, y + 1) not in t and (x + y) % 2 == 0: p.on("mangrove:{}", [(x, y)], 2.5, jit=.3, n=6); done.add((x, y))
    for x, y in ((1, 12), (10, 12), (9, 18), (22, 1), (32, 12), (0, 5), (20, 18), (11, 7), (22, 7)): p.on("mangrove:{}", [(x, y)], 2.0, n=6)
    p.put("tidewhistle/house_b", 25.7, 9, 4.7); p.put("farship", 33.0, 12.75, 2.3, dy=0, flat=True); p.on("rock:{}", p.at("rock"), 1.4); p.on("lamppost", p.at("flag"), 1.0); p.scatter(["tuft:shells", "tuft:reed", "tuft:pebbles"], "sand", 5, 1.1)


def greywall(p):  # the last of the snow, and the Armada's wall across the road
    p.art = dict(region="gloam", stone=dict(colour=(122, 122, 134), band=(74, 58, 104)), rise=1.7, crag=.05, wallcolour=[96, 96, 106])
    p.on("deadtree:{}", p.at("tree"), 2.2, n=6); p.on("rock:{}-8c8c98-snow", [t for t in p.at("rock") if t[0] < 18], 1.4); p.ground(("rock",), "snow", (0, 0, 17, 11))
    p.g[6][18] = p.g[5][18]; p.put("wallcrack", 17.65, 6, 1.7, flat=True); p.scatter(["tuft:dry", "tuft:pebbles", "tuft:snow"], "snow", 10, 1.0)


def icegorge(p):  # one bridge over a gorge so deep there are trees at the bottom like moss
    p.art = dict(region="frost", drop="cliff", rise=1.8, crag=.05, wallcolour=[150, 164, 184], river=[[13.6, -3], [14.6, 4], [13.3, 9], [14.4, 17]])
    for x, y in p.at("rock"): p.g[y][x] = "cliff" if 12 <= x <= 15 else "rock" if y == 0 else "snow"
    p.ground(("bridge",), "cliff"); p.put("icebridge", 11.6, 7, 4.8, dy=.2, flat=True)
    p.on("snowpine:{}", p.at("tree"), 2.1)
    for x in np.arange(-2.5, p.w + 1, 1.5):
        if not 9.7 < x < 15.8: p.put("rock:%d-c4d8ea-snow" % (int(x * 2) % 5 + 1), x + p.r.uniform(-.4, .4), p.h - 1 + p.r.uniform(-.3, .2), p.r.uniform(1.1, 2.1), foot=.3); [p.put("snowpine:%d" % p.r.integers(1, 5), x + p.r.uniform(-.5, .9), p.h + d + p.r.uniform(-.3, .3), p.r.uniform(1.3, 2.2), foot=.3) for d in (.5, 1.6)]
    p.scatter(["tuft:snow", "tuft:pebbles"], "snow", 13, 1.0)


def blacksand(p):  # basalt columns like an organ, icebergs in the lagoon, puffins on the ledge
    p.art = dict(region="ember", rise=2.0, crag=.05, wallcolour=[70, 68, 74]); p.ground(("cliff",), "rock"); p.fill(3, 5, 9, 8, "sand")
    for i, (x, w) in enumerate(((2.7, 2.9), (5.0, 3.1), (7.4, 2.8))): p.put(f"basalt:{i + 1}", x, 7 + (i % 2) * .9, w, foot=2)
    p.put("basalt:2", 3.8, 8, 2.2, foot=1); p.put("basalt:3", 6.6, 8, 2.1, foot=1)
    p.fill(22, 3, 32, 4, "grass"); p.on("rock:{}-5c5a62", [(x, y) for x, y in p.at("rock") if y in (3, 4) and (x + y) % 2 and x not in (29, 30)], 1.7, jit=.1); p.put("puffincliff", 23.3, 2.6, 3.2, flat=True); p.fill(29, 2, 30, 4, "steps"); [p.put("lamppost", x, 4, 1.0) for x in (26.6, 31)]  # the steps up to the Rainbow Kettle
    for x, y in p.at("rock"):
        if y > 14: p.g[y][x] = "water"; p.put("basalt:%d" % (x % 3 + 1), x - .3, y, 1.7)
    for x, y in p.at("crate"): p.g[y][x] = "water"; p.put("rock:%d-dceefa" % (x % 5 + 1), x - .7, y, 2.4)
    for x, y in ((20, 8), (30, 8), (20, 13), (30, 13), (20, 11), (25, 13)): p.put("rock:%d-5c5a62" % (x % 5 + 1), x - .2, y, 1.4)
    p.put("rowboat:b8503c", 27.5, 16.4, 3.0, foot=1); p.scatter(["tuft:pebbles", "tuft:shells"], "sand", 13, 1.0); p.scatter(["tuft:dry", "tuft:grass"], "grass", 6, 1.2)


def harbour(p):  # below Puddlebrook: net lofts, piers, rock pools and the sea arch
    p.art = dict(region="puddle", rise=2.1, crag=.05, wallcolour=[136, 122, 106]); p.ground(("cliff",), "rock"); 
    p.put("puddlebrook/netloft", 1.7, 4, 5.6); p.put("puddlebrook/salthut", 8.7, 4, 4.6); p.put("puddlebrook/fishmarket", 20.7, 4, 5.7)
    p.put("seaarch", 30.6, 6, 3.8, foot=3); p.ground(("rock",), "sand", (31, 3, 33, 6)); low = [(x, y) for x, y in p.at("rock") if y > 7 and (x, y) != (29, 8)]; p.g[8][29] = "sand"; p.put("signpost", 28.8, 8, 1.4)
    for x, y in low: p.g[y][x] = "water" if y > 10 else "sand"
    p.on("rock:{}-8a7c6c", low, 1.35); p.g[10][29] = "sand"; p.fill(23, 7, 33, 7, "path"); p.g[8][33] = "path"; p.put("spring", 28.7, 10.1, 1.7, flat=True)  # the rock pool Lee looks into
    for i, (x, y) in enumerate(p.at("crate")): wet = y > 10 and p.solid(x - 1, y) and p.solid(x + 1, y); p.put(("crate", "barrel:fish", "heap:net", "heap:rope")[i % 4], x, y, 1.0)
    p.on("lamppost", p.at("flag"), 1.0); p.put("rowboat", 2.2, 12.6, 3.0, foot=1); p.put("rowboat:c0563e", 9.6, 13.2, 3.1, foot=1); p.put("rowboat:d8a640", 17.4, 12.2, 2.9, foot=1)
    p.scatter(["tuft:shells", "tuft:pebbles", "tuft:reed", "tuft:shells"], "sand", 12, 1.0); p.scatter(["tuft:grass", "tuft:daisies"], "grass", 4, 1.2)
    for n, x, y, w in (("drynet", 13.6, 7, 3.4), ("drynet:b8683a", 4.4, 8, 2.7), ("drynet:5a6a9a", 21.2, 8, 3.0)): p.put(n, x, y, w, flat=True)


def gloam(p):  # the city the colour went out of
    p.art = dict(region="gloam", stone=dict(colour=(120, 120, 128), band=(78, 66, 98)), drop="cliff", river=[[22.4, -3], [23.1, 5], [22.2, 11], [23.0, 20]]); p.ground(("rock",), "cliff")
    for x0, y0, x1, y1 in ((8, 2, 13, 7), (28, 5, 32, 10), (3, 3, 4, 4), (18, 3, 19, 4), (4, 9, 5, 9), (6, 13, 7, 14), (14, 14, 15, 15)): p.fill(x0, y0, x1, y1, "cobble")
    p.put("gloam/tower_a", 11.3, 5, 3.0, foot=1.5); p.put("gloam/house", 7.7, 7, 6.0); p.put("gloam/tower_b", 28.0, 10, 5.0)
    for i, (x, y) in enumerate(((3, 4), (18, 4), (6, 14), (14, 15))): p.put(f"slab:{i + 1}", x - .3, y, 2.6)
    p.put("rubble", 3.9, 9, 2.1); p.on("needle", p.at("flag"), 1.0); p.on("greypool", p.at("well"), 1.5)
    p.scatter(["tuft:dry", "tuft:pebbles"], "cobble", 24, .9)


def spirecamp(p):  # everybody he went back for, in one camp under the Grey Spire
    p.art = dict(region="gloam", stone=dict(colour=(120, 120, 128), band=(78, 66, 98)))
    for i, (x, y) in enumerate(((2, 3), (6, 3), (17, 3), (21, 3), (2, 10), (21, 10))): p.put(("spirecamp/tent_a", "spirecamp/tent_b")[i % 2] + ("|flip=1" if i % 3 == 0 else ""), x - .35, y, 2.7)
    p.on("firepit", p.at("campfire"), 1.7); p.put("omelette", 6.9, 11, 3.2)
    for i, (x, y) in enumerate(p.at("flag")): p.put("pennant:" + ("e0b040", "4a8ac0", "c85040", "5a9a60", "e88a3a", "9a6ac0", "e0b040")[i % 7], x - .15, y, 1.2)
    for x, y in ((4.2, 3.4), (19.3, 3.4), (4.4, 10.2)): p.put("glow", x, y, 2.6, flat=True)
    p.scatter(["tuft:dry", "tuft:pebbles"], "cobble", 20, .9)


def skyreef(p):  # islands on a string of planks, with rocks round the edges to keep the children on
    p.art = dict(region="reef", rise=0); r = p.at("rock"); p.ground(("rock",), "grass")
    p.put("frostmoor/storehouse", 14.1, 6, 3.4); p.put("tidewhistle/reefhut", 17.5, 6, 3.8)
    for x, y in r: p.put("rock:%d-a09a8c" % (int(p.r.integers(5)) + 1) if (x * 3 + y * 5) % 4 else "bush:%d" % (x % 5), x - .2 + p.r.uniform(-.1, .1), y + p.r.uniform(-.1, .1), p.r.uniform(1.15, 1.5))
    p.put("crate:straw", 26, 13, 1.0); p.on("lamppost", p.at("flag"), 1.0)
    for x, y in p.at("flowers"): p.put("tuft:daisies", x - .1, y, 1.3, flat=True)
    p.scatter(["tuft:grass", "tuft:daisies", "tuft:fern"], "grass", 5, 1.2)


def ship(p):
    p.art = dict(region="tide"); p.g = [["water"] * p.w for _ in range(p.h)]
    p.put("deck", 0, 9, 20, dy=0, flat=True); p.put("mast", 8.1, 3, 2.8); p.put("capstan", 8.85, 6, 1.3); p.put("crate:veg", 5, 4, 1.05); p.put("barrel:fish", 14, 6, 1.0); p.put("wheel", 14.75, 4, 1.5)


CAVE = dict(px=96, rise=1.7, crag=.05, sky=False)
def springcave(p):
    p.art = dict(CAVE, region="ember", wallcolour=[104, 92, 88], grade={"water": [[96, 206, 210], .8, 1.05], "cavefloor": [[150, 134, 122], .4, 1.35]}); p.ground(("boiler",), "cavefloor"); p.put("vents", 4.9, 1, 4.2, flat=True); p.put("glow:ff6038", 4.4, 1.9, 5.2, flat=True); p.put("glow:ff6038", 5.4, 1.6, 3.2, flat=True); p.put("barrel:water", 2, 6, 1.0); p.put("table1:towel", 11, 6, 1.1)
    for x, y in ((4, 3), (9, 3), (4, 5), (9, 5)): p.put("rock:%d-6c6460" % (x % 5 + 1), x - .15, y, 1.25)
    for x, y, c in ((2, .6, "ffa8c0"), (11.4, .5, "8fe0d0"), (.1, 4, "8fe0d0"), (12.7, 7, "ffa8c0")): p.put("mushrooms:" + c, x, y, 1.0, flat=True)
    p.put("glow:90e8e0", 4.0, 5.6, 6, flat=True)


def underroot(p):  # the Root Warden's hall, under the biggest pine there is
    p.art = dict(CAVE, region="root", wallcolour=[92, 70, 50], grade={"rock": [[118, 88, 62], .8, .8], "cavefloor": [[156, 122, 86], .7, 1.15]}); p.put("roothall", .4, 1.9, 4.6, flat=True); p.put("roothall", 11.2, 1.9, 4.4, flat=True); p.put("bookcase3:jars", 5, 1, 3); p.put("bookcase3:books", 8, 1, 3)
    p.put("spring", 6.7, 5, 1.6); p.put("glow:8ff0c8", 4.6, 6.2, 5.8, flat=True); p.put("rug:4a7a50-2", 5.4, 8.4, 4.2, flat=True)
    for i, (x, y) in enumerate(p.at("tree")): p.put("mushrooms:" + ("7fe0c0", "ffb070", "c8a0f0", "7fe0c0")[i], x - .2, y, 1.45)
    p.put("crate:veg", 2, 8, 1.0); p.put("barrel:apples", 13, 8, 1.0)


OUT = {f.__name__: f for f in (eastroad, brookside, frozenlake, orchard, mangroves, greywall, icegorge, blacksand, harbour, gloam, spirecamp, skyreef, ship, springcave, underroot)}


# ---------------------------------------------------------------- rooms
VIEW = dict(puddle="sea", tide="sea", ember="snow", cloud="snow", sun="sand", clang="works", frost="snow", reef="reef", gloam="grey")
RUG = dict(puddle="b4574a", tide="3f7f8c", ember="7a5a8a", cloud="a83a34", sun="2f6aa0", clang="8a5a3a", frost="a83a34", reef="4f7a9a", gloam="5a5668")
QUILT = dict(puddle="4a78a8", tide="3a8a8a", ember="a8504a", cloud="b4683a", sun="c88a34", frost="8a3a4a", reef="5a7aa0", gloam="70707c")
CASE = dict(puddle="mixed", tide="shells", ember="jars", cloud="cloth", sun="pots", clang="pots", reef="shells")
HUNG = dict(puddle="pans", tide="net", ember="herbs", cloud="herbs", sun="herbs", clang="tools", reef="net")
# what makes each room somebody's own: shelf, hung and table say what is on them; crate and hay what those are; more: (picture, x, y, width) lying flat
ROOMS = {
    "shed": dict(shelf=["pots", "mixed", "books"], table=["table3:cog-lamp-iron"], crate=["crate:books", "barrel"], bed="b8443a", window=[], hung=None, rug=(3.4, 5.6, 3.6), glow=(5.0, 4.6)),
    "teashop": dict(shelf=["teapots"], table=["counter2:jar-towel", "table2:mugs-mugs"], crate=["bigteapot:3f7f8a", "barrel:water"], bed="a83a34", plant="0", window=[], hung=None, rug=(3.4, 6.7, 4.2), glow=(5.4, 5.2)),
    "in-home": dict(shelf=["books"], table={(4, 1): "table1:mug", (8, 4): "armchair"}, crate="cot", window=[1.8, 7.8], frames=[(3.9, 2)], hung=(4.9, "pans"), rug=(3.6, 6, 4.2), bed="2f4f8a", plant="1", glow=(6.6, 5.6)),
    "in-grans": dict(shelf=["mixed"], table=["table1:pie"], window=[5.6], frames=[(4.4, 5)], bed="c86a8a", glow=(3.5, 4.4), hung=None),
    "in-bakery": dict(shelf=["pots"], counter="pie", crate="crate:straw", window=[4.8], hung=(6.6, "pans"), rug=(3.7, 5.4, 3.6)),
    "in-mayor": dict(shelf=["books"], table=["table2:book-clock"], window=[], rug=(2.4, 5.3, 4.2)),
    "in-gully": dict(shelf=["mixed"], table=["table1:mug"], window=[5.4], hung=None, frames=[(2.6, 4)], bed="6a9a5a"),
    "in-pottle": dict(crate=["heap:rope", "barrel", "crate:books", "heap:net", "crate", "barrel:fish"], table=["table1:mug"], bed="4a6a7a", window=[], hung=None, frames=[(7.1, 1)]),
    "in-salt": dict(shelf=["mixed"], table=["table1:lamp"], window=[2.4], hung=(4.6, "net"), bed="3a5a80"),
    "in-netloft": dict(hay="heap:net", table=["table1:towel"], crate=["heap:rope", "barrel:fish"], hung=(3.2, "net"), window=[5.0]),
    "in-fishmarket": dict(counter="fish", crate=["barrel:fish", "crate:shut"], well="barrel:water", window=[], hung=(3.4, "shells")),
    "in-mill": dict(hay="crate:straw", crate=["barrel", "crate:straw"], table=["table2:cog-mug"], window=[2.8], hung=(4.7, "tools")),
    "in-ciderbarn": dict(crate=["barrel:apples", "barrel", "barrel:apples"], hay="heap:hay", table=["table2:mug-jar"], window=[4.8]),
    "in-weaver": dict(shelf=["cloth"], crate="heap:fleece", table=["table2:towel-towel"], window=[2.2]), "in-monk": dict(window=[3.3], hung=(1.2, "herbs")),
    "in-teafactory": dict(hay="heap:tea", table=["table3:mug-jar-mug"], window=[3.8], hung=None), "in-herder": dict(hay="heap:fleece", crate="crate:straw", bed="b4683a"),
    "in-foundry": dict(fire="forge", shelf=["pots"], crate=["crate:coal", "crate:coal"], table=["anvil"], window=[], hung=None, rug=None), "in-workshop": dict(shelf=["pots"], crate=["crate", "barrel"], table=["table2:cog-iron"], hung=(3.2, "tools"), window=[], rug=None),
    "in-reefhut": dict(shelf=["shells"], well="barrel:water", table=["table1:jar"]), "in-stilt1": dict(shelf=["mixed"], table=["table1:mug"]), "in-stilt2": dict(well=["barrel:water", "barrel:fish"], table=["table1:pie"], bed="c87a4a"),
    "in-netmaker": dict(hay="heap:net", table=["table2:towel-jar"], hung=None, window=[4.0]), "in-ropehut": dict(hay="heap:rope", crate="barrel", table=["table1:mug"]), "in-birdhut": dict(hay="heap:hay", fire="firepit", hung=None),
    "in-turf1": dict(shelf=["cloth"], bed="8a5a9a", rug=("c86a5a",)), "in-turf2": dict(shelf=["jars"], bed="4a8a7a", rug=("4a7a8a",)), "in-turf3": dict(shelf=["books"], bed="b8863a", rug=("7a8a4a",)), "in-hotbread": dict(shelf=["pots"], table=["table1:pie"], hung=(2.3, "pans"), window=[]),
    "in-windtower": dict(well="spring", table=["table2:mug-lamp"], bed="3a7ab0"), "in-bluedoor": dict(shelf=["pots"], table=["table1:mug"], window=[3.0]), "in-brass": dict(shelf=["pots"], table=["table2:lamp-cog"], fire="forge", window=[], hung=None), "in-seedhouse": dict(shelf=["jars"], table=["table2:jar-book"]),
    "in-grey1": dict(shelf=["books"], bed="8a7a9a"), "in-grey2": dict(shelf=["mixed"], bed="7a8a72"), "in-grey3": dict(shelf=["jars"], bed="a07a6a"), "in-grey4": dict(shelf=["books"], bed="6a84a4", table=["table1:clock"]),
}


def furnish(p, region):
    """Every room by the same rules: what is on a tile decides the picture, the land decides its colours, ROOMS makes it somebody's."""
    o = dict(dict(table=["table1:mug", "table1:pie"], counter="pie", crate="crate", hay="heap:hay", well="barrel:water", fire="hearth", shelf=[CASE.get(region, "mixed")], bed=QUILT.get(region, "4a78a8"), plant="1"), **ROOMS.get(p.name, {}))
    p.art = dict(region=region, px=96, floor="plank" if any("plank" in r for r in p.g) else "cobble"); one = lambda v, i: v if isinstance(v, str) else v[i % len(v)]; used = set(); n = dict.fromkeys(("table", "shelf", "crate", "hay", "well", "stall", "bed", "campfire"), 0)
    for y in range(p.h):
        for x in range(p.w):
            k = p.was[y][x]
            if (x, y) in used or k not in n: continue
            w = 1
            while k in ("shelf", "table", "stall") and w < 3 and x + w < p.w and p.was[y][x + w] == k: w += 1
            used |= {(x + i, y) for i in range(w)}; i = n[k]; n[k] += 1
            if k == "shelf": p.put(f"bookcase{w}:{one(o['shelf'], i)}", x, y, w, dy=.04)
            elif k == "stall": p.put(("counter%d:" % w) + "-".join([("pie", "pie", "jar"), ("jar", "towel", "jar")][o["counter"] == "fish"][:w]), x, y, w, dy=.06)
            elif k == "table":
                pic = o["table"][x, y] if isinstance(o["table"], dict) else one(o["table"], i)
                if pic.startswith("table") and pic[5] != str(w): pic = f"table{w}:" + "-".join((pic.split(":")[1].split("-") * 3)[:w])
                big = 1.35 if pic in ("armchair", "anvil") else 1; p.put(pic, x - (big - 1) / 2, y, w * big, dy=.06)
            elif k == "bed": p.put("bed:" + o["bed"], x - .08, y, 1.16, dy=.16)
            elif k == "campfire": f = o["fire"]; p.put(f, x - (.3 if f == "firepit" else .16), y, 1.6 if f == "firepit" else 1.3, dy=.05, foot=.9); p.put("glow:ffb060", x - .9, y + 1.4, 2.8, flat=True)
            elif k == "crate": p.put(one(o["crate"], i), x - .03, y, 1.06, dy=.06)
            elif k == "hay": p.put(o["hay"], x - .06, y, 1.12, dy=.06)
            elif k == "well": p.put(one(o["well"], i), x - .05, y, 1.1, dy=.06)
    for i, (x, y) in enumerate(p.at("flowers")): p.g[y][x] = p.art["floor"]; p.put(f"houseplant:{(i + int(o['plant'])) % 5}", x + .04, y, .92, dy=.04)
    top = [x for x in range(1, p.w - 1)]; free = [x for x in top if p.was[1][x] not in ("shelf", "campfire", "boiler")]
    wins = o.get("window", [free[len(free) // 2] - .2] if free else []); [p.put("cottagewindow:" + ("grey" if "grey" in p.name else "green" if p.name in ("in-grans", "in-ciderbarn", "in-mill") else VIEW.get(region, "sea")), x, 0, 1.4, dy=-.02, flat=True) for x in wins]
    [p.put("frame:%d" % f, x, 0, .9, dy=-.25, flat=True) for x, f in o.get("frames", [])]
    if "hung" in o:
        if o["hung"]: p.put("hung:" + o["hung"][1], o["hung"][0], 0, 1.6, dy=-.05, flat=True)
    else:
        spot = [x for x in free if x + 1 in free and all(abs(x + .8 - (w + .7)) > 1.45 for w in wins)]
        if spot: p.put("hung:" + HUNG.get(region, "herbs"), spot[0], 0, 1.6, dy=-.05, flat=True)
    rug = o.get("rug", ())
    if rug is not None:
        col = rug[0] if len(rug) == 1 else RUG.get(region, "b4574a"); x, y, w = rug if len(rug) == 3 else ((p.w - 3.2) / 2, p.h - 1.75, 3.2); p.items.insert(0, dict(pic="made/rug:" + col + ("" if p.name in ("in-home", "shed") else ("", "-1", "-2", "-3")[sum(map(ord, p.name)) % 4]), x=x, y=y, w=w, dy=0, flat=True))
    for x in wins: p.put("glow:fff0c8", x - .6, 2.0, 2.6, flat=True)
    if "glow" in o: p.put("glow:ffc878", o["glow"][0] - 1.6, o["glow"][1], 3.4, flat=True)


def lamproom(p):  # the top of the lighthouse: the lamp itself, and the mirrors that bend it
    p.art = dict(region="puddle", px=96, floor="plank"); p.put("greatlens", 4.75, 5, 3.5, dy=.05); p.put("bookcase3:books", 1, 1, 3, dy=.04); p.put("bed:e0a030", .95, 7, 1.12, dy=.16); p.put("spring", 9.75, 2, 1.5); p.put("houseplant:1", 10.2, 1.35, .55); p.put("houseplant:1", 11, 7, .95)
    p.on("mirror", [(4, 3), (8, 3), (4, 5), (8, 5)], .85); p.put("table1:lamp", 6, 2, 1); p.put("crate:books", 5, 6, 1); p.put("table1:cog", 7, 6, 1)
    for x in (4.3, 6.9, 9.4): p.put("cottagewindow:sea", x, 0, 1.4, dy=-.02, flat=True); p.put("glow:fff0c8", x - .5, 2.2, 2.4, flat=True)
    p.items.insert(0, dict(pic="made/rug:2f5f8a", x=3.0, y=8.3, w=7, dy=0, flat=True)); p.put("glow:ffd078", 3.2, 6.6, 6.6, flat=True)


def bellhall(p):
    p.art = dict(region="tide", px=96, floor="plank"); p.put("greatbell", 4.4, 4, 4.2, dy=.25); p.put("bookcase3:shells", 1, 1, 3, dy=.04); p.put("heap:rope", 2, 7, 1.1); p.put("barrel:water", 10, 7, 1.0)
    for x in (4.6, 9.3): p.put("cottagewindow:sea", x, 0, 1.4, dy=-.02, flat=True); p.put("glow:c8f0f0", x - .5, 2.2, 2.6, flat=True)
    p.put("hung:net", 6.6, 0, 1.6, dy=-.05, flat=True); p.items.insert(0, dict(pic="made/rug:2f7f86-2", x=3.6, y=8.2, w=5.8, dy=0, flat=True))


def sunken(p):  # the library under the sea, shelves still standing
    p.art = dict(region="sunk", px=96, floor="cobble")
    for x, y in ((2, 2), (13, 2), (2, 5), (13, 5), (2, 8), (13, 8)): [p.put(f"bookcase3:drowned", x + i * 7 / 3, y, 7 / 3, dy=.04) for i in range(3)]
    p.put("table2:lamp-book", 10, 4, 2, dy=.06); p.put("glow:a0f0e0", 8, 5.4, 6, flat=True); p.put("rubble:7a9a9a", 3, 11, 1.1); p.put("barrel:water", 18, 11, 1.0); p.items.insert(0, dict(pic="made/rug:2a6a78-1", x=9.05, y=7.4, w=3.9, dy=0, flat=True)); p.put("ropeladder", 13, 12, 1.0, flat=True)  # the way back up
    for x, y in ((1, 3), (19.6, 3.4), (1.2, 9.6), (15, 10.8), (6, 10.8), (12, 1.2)): p.put("tuft:reed", x, y, 1.3, flat=True); p.put("tuft:shells", x + .3, y + .5, 1.0, flat=True)


def grim(p, things):  # Umbrax's own rooms: stone, purple, cold light
    p.art = dict(region="gloam", px=96, floor="cobble", grade={"cobble": [[112, 110, 126], .5, .82]}); p.ground(("plank",), "cobble"); p.ground(("stonewall", "door", "well", "table", "flag"), "cobble"); [p.put(*t[:4], **t[4] if len(t) > 4 else {}) for t in things]


def keep(p): grim(p, [("runner:4a3a78", 6.5, p.h - 2, 2, dict(flat=True, dy=0)), ("throne", 5.4, 2, 4.2), ("greypool", 6.45, 6, 2.1, dict(flat=True))] + [("pillar:8c8a98-lit", x - .15, y, 1.3) for x, y in p.at("stonewall")] + [("banner", x, 0, .85, dict(flat=True, dy=0)) for x in (1.4, 3.9, 10.2, 12.6)] + [("glow:b8a8ff", x - 1.3, y + 1.2, 3.4, dict(flat=True)) for x, y in p.at("stonewall")])
def spiretop(p): grim(p, [("runner:4a3a78", 6.5, p.h - 2, 2, dict(flat=True, dy=0)), ("greatlens:1", 6.45, 3, 2.1), ("brazier:b090ff", 3.9, 2, 1.1), ("brazier:b090ff", 9.9, 2, 1.1)] + [("pillar:8c8a98-lit", x - .15, y, 1.3) for x, y in p.at("stonewall")] + [("glow:ffe0a0", 3.6, 5.6, 7.6, dict(flat=True))] + [("cottagewindow:grey", x, 0, 1.4, dict(flat=True, dy=-.02)) for x in (1.3, 12.2)] + [("banner", x, 0, .85, dict(flat=True, dy=0)) for x in (4.0, 10.1)])
def doors(p):
    cols = ("8a5a34", "3f6f9a", "8a3a3a", "4a7a4a", "7a5a8a", "b08030"); up = [t for t in p.at("door") if t[1] == 1]; down = [t for t in p.at("door") if t[1] == 7]
    p.keep = set(); wall = p.at("door"); [p.g[y].__setitem__(x, "iwall") for x, y in up + down]; p.art = dict(region="gloam", px=96, floor="cobble", grade={"cobble": [[112, 110, 126], .5, .82]}); p.ground(("plank",), "cobble")
    for i, (x, y) in enumerate(up): p.put("bigdoor:" + cols[i % 6], x, y, 1.0, dy=.02)
    for i, (x, y) in enumerate(down): p.put("bigdoor:" + cols[(i + 3) % 6], x, y, 1.0, dy=.02)
    p.g[4][14] = "cobble"; p.put("bigdoor:5a4a7a", 13.95, 4, 1.1, dy=.02); p.items.insert(0, dict(pic="made/rug:4a3a78-3", x=1.4, y=5.9, w=5.4, dy=0, flat=True)); p.items.insert(0, dict(pic="made/rug:4a3a78-3", x=7.6, y=5.9, w=5.4, dy=0, flat=True))
    for x, y in p.at("crate"): p.put("cage", x - .1, y, 1.2)
    for x in (2.5, 6.5, 10.5): p.put("glow:c8b8ff", x, 4.4, 3, flat=True)


OUT.update({f.__name__: f for f in (lamproom, bellhall, sunken, keep, spiretop, doors)}); REGIONS = {"gl-teashop": "cloud", **json.load(open(os.path.join(HERE, "interiors.json")))}
def plan(name):
    p = Place(name)
    if name in OUT: OUT[name](p)
    else: furnish(p, REGIONS.get("gl-" + name, "puddle"))
    return p


def ash(n):  # out in the Gloam: drifts of ash round the place, not brick
    import shutil, tempfile, surround; surround.SRC = tempfile.mkdtemp(); shutil.copy(f"public-godlee/painted/{n}/ground.webp", f"{surround.SRC}/{n}.webp"); surround.paint(n)


def hall(n):  # rooms too big for one screen: more of the same dark masonry round them, not black
    from PIL import Image; P = f"public-godlee/painted/{n}/ground.webp"; im = Image.open(P).convert("RGB"); a = np.asarray(im).astype(np.float32); void = a.max(-1) < 27; ys, xs = np.nonzero(~void); x0, x1, y0, y1 = xs.min(), xs.max(), ys.min(), ys.max(); T = 96
    void[y0:y1 + 1, x0:x1 + 1] = False; c = (15, 19) if n == "doors" else (2.65, 3.8); s = a[y0 + 8:y0 + 2 * T - 12, x0 + int(c[0] * T):x0 + int(c[1] * T)]; s = np.concatenate([s, s[:, ::-1]], 1); h, w = a.shape[:2]; t = np.tile(s, (h // s.shape[0] + 1, w // s.shape[1] + 1, 1))[:h, :w]
    yy, xx = np.mgrid[0:h, 0:w]; d = np.maximum(np.maximum(x0 - xx, xx - x1), np.maximum(y0 - yy, yy - y1)).clip(0) / T; a = np.where(void[..., None], t * (.42 * np.exp(-d * .35) + .06)[..., None], a); Image.fromarray(a.clip(0, 255).astype(np.uint8)).save(P, quality=84, method=6)


def arena():  # a good painting with two torn flags: floor laid over them, then real flags, banners and lamps
    import math, oldart, cityart as A; from PIL import Image, ImageDraw, ImageFilter, ImageOps  # noqa: E401,F401
    P, keep = "public-godlee/painted/arena/ground.webp", os.path.expanduser("~/code/god-lee-private/art/city-backup/gl-arena.webp")
    if not os.path.exists(keep):
        im = Image.open(P).convert("RGB")
        for x, src, w in ((3.02, 4.02, 100), (17.55, 15.9, 165)): im.paste(im.crop((int(src * 100), 302, int(src * 100) + w, 425)), (int(x * 100), 302))
        im.save(keep, lossless=True)
    red, gold = "made/pennant:c4483c", "made/pennant:e0b040"
    A.join("gl-arena", [], things=[("made/bunting", x, 2.05, 4.6) for x in (2.0, 6.5, 11.0, 15.5)] + [(red, 3.3, 4.0, 1.3), (gold, 17.5, 4.0, 1.3), ("made/lamppost", 2.4, 4.0, 1.1), ("made/lamppost", 18.6, 4.0, 1.1)])
    # the stands: three steps round the sand behind a painted wall, and on the day of the Clash a crowd on them (Cloudspire's people; the front row is Lee's family, if they came)
    im = Image.open(P).convert("RGBA"); k = im.width / 22; r = np.random.default_rng(6); idx = json.load(open("public-godlee/painted/index.json")); figs = idx["_people"]["figs"]; at = lambda t, a, b: ((11 + a * math.cos(t)) * k, (8.5 + b * math.sin(t)) * k)
    way = lambda t: 1.02 < t % (2 * math.pi) < 2.12  # the way in, at the bottom
    def ring(d, a, b, c, w):
        for t in np.arange(0, 2 * math.pi, .02):
            if not way(t): d.line((*at(t, a, b), *at(t + .024, a, b)), fill=c, width=int(w * k))
    def wall(d, ts):
        for n, t in enumerate(ts):
            if way(t) or way(t + .06): continue
            (x0, y0), (x1, y1) = at(t, 7.95, 5.0), at(t + .0625, 7.95, 5.0); c = ((178, 66, 52), (222, 170, 72), (62, 112, 150), (232, 224, 206))[n // 2 % 4]; d.polygon((x0, y0 - .42 * k, x1, y1 - .42 * k, x1, y1 + .1 * k, x0, y0 + .1 * k), fill=c); d.line((x0, y0 - .42 * k, x1, y1 - .42 * k), fill=(74, 50, 36), width=int(.1 * k)); d.line((x0, y0 + .1 * k, x1, y1 + .1 * k), fill=(74, 50, 36), width=int(.05 * k))
    steps = Image.new("RGBA", im.size, (0, 0, 0, 0)); d = ImageDraw.Draw(steps)
    for a, b in ((10.5, 7.0), (9.6, 6.2), (8.7, 5.5)): ring(d, a, b, (96, 88, 82, 255), 1.0); ring(d, a, b - .06, (176, 166, 152, 255), .8)
    im.alpha_composite(steps.filter(ImageFilter.GaussianBlur(1.5))); ts = np.arange(0, 2 * math.pi, 2 * math.pi / 100); wall(ImageDraw.Draw(im), ts); im.convert("RGB").save(P, quality=84, method=6)
    def fig(n, h=None): f = figs[n]; q = Image.open("public-godlee/painted/people/" + f["file"]).convert("RGBA"); q = q.crop((f["r"][0], f["r"][1], f["r"][0] + f["r"][2], f["r"][1] + f["r"][3])) if f.get("r") else q; q = q.crop(q.getbbox()); h = (h or f["h"]) * .86 * k; return q.resize((max(1, round(q.width * h / q.height)), round(h)), Image.LANCZOS)
    folk = [fig(n) for n in "cs-tash cs-dema cs-chimi cs-namgay cs-ugyen cs-wangdi cs-karma cs-lhaden cs-zam cs-tsomo cs-hatboy cs-yeshi cs-pelden cs-pem cs-jigme cs-gembo cs-rabten cs-kezang cs-phuntsho cs-pelmo cs-samten cs-norzom cs-penjor cs-choezom cs-zangpo fisher baker kid riveter".split()]
    crowd = Image.new("RGBA", im.size, (0, 0, 0, 0)); spots = [(at(t + r.uniform(-.02, .02), a, b), 0) for a, b, n in ((8.55, 5.45, 46), (9.5, 6.2, 50), (10.4, 7.0, 54)) for t in np.arange(0, 2 * math.pi, 2 * math.pi / n) if not way(t - .05) and not way(t + .05)]
    done = []  # nobody beside or behind their own double
    for p, _ in spots:
        if 3.2 * k < p[0] < 6.6 * k and p[1] > 12.4 * k: continue  # room for Lee's family
        near = {m for q, m in done if math.dist(p, q) < 3.2 * k}; done.append((p, int(r.choice([m for m in range(len(folk)) if m not in near]))))
    spots = done
    def stand(c, q, x, y): y = min(y + .12 * k, c.height - 2); c.alpha_composite(q, (int(max(0, min(c.width - q.width, x - q.width / 2))), int(max(0, y - q.height))))
    for (x, y), n in sorted(spots, key=lambda s: s[0][1]): stand(crowd, folk[n] if r.random() < .5 else ImageOps.mirror(folk[n]), x, y)
    wall(ImageDraw.Draw(crowd), [t for t in ts if t > math.pi * .98]); stand(crowd, fig("pip"), 15.47 * k, 12.98 * k); stand(crowd, fig("kade"), 15.5 * k, 13.95 * k)  # she is on his shoulders
    kin = Image.new("RGBA", (int(4 * k), int(2.4 * k)), (0, 0, 0, 0)); [stand(kin, fig(n), x * k, 2.2 * k) for n, x in (("mum", .6), ("loughlan", 1.45), ("dad", 2.3), ("jude", 3.2))]
    A.MADE.update(oldart.OURS); fire = A.made("firepit"); fire = fire.resize((round(1.5 * k), round(1.5 * k * fire.height / fire.width)), Image.LANCZOS)  # that night: a little fire, and the broken mirror in the sand
    night = Image.new("RGBA", (int(6 * k), int(2.4 * k)), (0, 0, 0, 0)); night.alpha_composite(fire, (0, int(2.3 * k) - fire.height)); d = ImageDraw.Draw(night)
    for x, y, a in ((1.95, .95, .2), (2.35, 1.25, 1.4), (2.75, .85, 2.5), (2.45, .6, 3.6), (3.1, 1.2, .9)): d.polygon([((x + .2 * math.cos(a + b)) * k, (y + .15 * math.sin(a + b)) * k) for b in (0, 1.2, 2.3, 4.1)], fill=(190, 216, 232)); d.line([((x + .12 * math.cos(a + b)) * k, (y + .09 * math.sin(a + b)) * k) for b in (.3, 2.6)], fill=(250, 252, 255), width=7)
    sheet = Image.new("RGBA", (im.width, im.height + kin.height + 2), (0, 0, 0, 0)); sheet.paste(crowd, (0, 0)); sheet.paste(kin, (0, im.height + 2)); sheet.paste(night, (kin.width + 2, im.height + 2)); sheet.save("public-godlee/painted/arena/sheet.webp", quality=80, method=6)
    idx["gl-arena"].update(sheet="sheet.webp", fronts=[dict(r=[0, 0, *im.size], x=0, y=0, k=round(1 / k, 6), base=0, flat=True, when={"stage": "g27", "not": "glPipGone"}), dict(r=[0, im.height + 2, *kin.size], x=3.3, y=11.75, k=round(1 / k, 6), base=0, flat=True, when={"stage": "g27", "flag": "glFamilyCome", "not": "glJudeSafe"}), dict(r=[kin.width + 2, im.height + 2, *night.size], x=7.9, y=8.6, k=round(1 / k, 6), base=0, flat=True, when={"stage": ["g27", "g29"], "flag": "glClashNight"})])
    json.dump(idx, open("public-godlee/painted/index.json", "w"), indent=1); print("arena", im.size, [os.path.getsize("public-godlee/painted/arena/" + f) // 1024 for f in ("ground.webp", "sheet.webp")])

if __name__ == "__main__":
    if "arena" in sys.argv: sys.exit(arena())
    names = [a for a in sys.argv[1:] if a[0] != "-"] or list(OUT) + list(ROOMS); plans = {n: plan(n) for n in names}
    for n, p in plans.items():
        for o in p.odd: print("  WALKABLE", n, *o)
    if "--check" in sys.argv: sys.exit()
    import collage as K, cityart, oldart  # noqa: E401
    cityart.own("bench"); cityart.own("duck"); cityart.MADE["rug"] = (4, 3, cityart.rug); cityart.MADE.update(oldart.OURS)  # cities and adventures have their own benches and pines under the same names
    pats = K.harvest(); K.CITY.update({"gl-" + n: p.entry() for n, p in plans.items()}); K.REGION.update({"gl-" + n: (K.CITY["gl-" + n]["region"], []) for n in plans})
    for k in pats:
        if len(pats[k]) > 40: pats[k] = [pats[k][i] for i in K.RNG.choice(len(pats[k]), 40, replace=False)]
    t0 = time.time()
    for n in plans:
        if time.time() - t0 > 24 * 60: break  # the Mac is shared: 24 minutes a turn
        K.build("gl-" + n, pats); n in ("keep", "spiretop", "doors", "sunken") and hall(n); n in ("spirecamp", "gloam") and ash(n); print("painted", n, int(time.time() - t0), flush=True)
