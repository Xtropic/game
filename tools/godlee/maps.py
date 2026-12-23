"""God Lee maps, Part 1: Puddlebrook (Lee's cliff town), Lee's shed, the cliff path and the old quarry.
Painted onto a grid so every row comes out the right width. Map ids start "gl-" so they never meet The Lull's."""
import json, math, os


class G:
    """A grid of tile letters (the same painter The Lull's map tools use)."""
    def __init__(self, w, h, fill):
        self.w, self.h = w, h
        self.g = [[fill] * w for _ in range(h)]

    def put(self, x, y, c):
        assert 0 <= x < self.w and 0 <= y < self.h, (x, y)
        self.g[y][x] = c

    def rect(self, x0, y0, x1, y1, c):
        for y in range(y0, y1 + 1):
            for x in range(x0, x1 + 1):
                self.put(x, y, c)

    def rows(self):
        return ["".join(r) for r in self.g]

OUT = os.path.join(os.path.dirname(__file__), "../../data/maps")


def soft(c, k=.2):
    """A lamp's colour turned down: it is added on top of the people too, and a strong one turns Lee's black clothes tan."""
    return sum(int((c >> s & 255) * k) << s for s in (16, 8, 0))


def save(id, name, music, legend, g, spawn, rest=False, **more):
    rows = g.rows()
    for r in rows:
        assert len(r) == g.w
        for ch in r:
            assert ch in legend, (id, ch)
    m = {"id": id, "name": name, "music": music}
    if rest:
        m["rest"] = True
    m.update(more)
    m["legend"] = legend
    m["rows"] = rows
    m["entities"] = [{"id": "start", "kind": "spawn", "x": spawn[0], "y": spawn[1]}]
    with open(os.path.join(OUT, id + ".json"), "w") as f:
        json.dump(m, f, indent=1)
        f.write("\n")
    return m


def house(g, x0, y0, w, h, door_x):
    """A cottage: roof rows over a wall row with a door in it."""
    g.rect(x0, y0, x0 + w - 1, y0 + h - 2, "H")
    g.rect(x0, y0 + h - 1, x0 + w - 1, y0 + h - 1, "h")
    g.put(door_x, y0 + h - 1, "d")


# ---------------- Puddlebrook: a bright cliff town over the sea ----------------
# 32 x 22. Lee's house and shed (north-west), the square with the lantern stage and well (middle),
# the bakery and the mayor's house (north-east), cottages, the harbour steps down to the sea (south),
# the cliff path out of town (east edge).
LEGEND_TOWN = {"T": "tree", ",": "grass", ".": "path", ":": "cobble", "H": "roof", "h": "wall", "d": "door",
               "m": "flowers", "w": "well", "L": "stall", "p": "flag", "f": "fence", "c": "cliff", "~": "water",
               "s": "steps", "x": "crate", "e": "exit", "o": "tree"}
t = G(32, 22, ",")
t.rect(0, 0, 31, 0, "T"); t.rect(0, 0, 0, 17, "T"); t.rect(31, 0, 31, 17, "T")
t.rect(0, 18, 31, 18, "c"); t.rect(0, 19, 31, 21, "~")
t.rect(14, 18, 15, 18, "s")                      # harbour steps down the cliff
# Lee's house and his shed
house(t, 3, 2, 6, 4, 7); house(t, 10, 3, 3, 3, 11)
t.rect(2, 7, 4, 7, "f"); t.rect(12, 7, 13, 7, "f")  # garden fence and the fence by the shed path, as painted
t.rect(3, 6, 8, 6, "m")
t.rect(10, 6, 12, 6, ","); t.put(13, 4, "x")
# the square: cobbles, the well, the lantern stage (flag poles), market stalls
t.rect(11, 9, 22, 14, ":")
t.put(16, 11, "w"); t.put(13, 10, "p"); t.put(20, 10, "p"); t.rect(14, 9, 19, 9, "s")  # the stage steps
t.put(12, 13, "L"); t.put(21, 13, "L")
# bakery and the mayor's house
house(t, 18, 2, 5, 4, 20); house(t, 24, 2, 5, 4, 26)
t.rect(18, 6, 28, 6, "m"); t.put(20, 6, ","); t.put(26, 6, ",")
# cottages south of the square
house(t, 3, 11, 5, 3, 5); house(t, 24, 11, 5, 3, 26); house(t, 4, 15, 4, 3, 5)
t.rect(24, 15, 29, 16, "o")
# paths
t.rect(5, 8, 5, 10, "."); t.rect(5, 8, 11, 8, "."); t.rect(11, 6, 11, 8, ".")
t.rect(16, 6, 16, 8, "."); t.rect(16, 6, 26, 6, "."); t.put(20, 6, "."); t.put(26, 6, ".")
t.rect(14, 15, 15, 17, "."); t.put(16, 17, "x")  # the flour cart at the top of the harbour steps
t.rect(23, 12, 30, 12, "."); t.rect(5, 14, 10, 14, "."); t.put(6, 14, "."); t.rect(10, 14, 10, 14, ".")
t.rect(30, 11, 31, 13, "."); t.put(31, 12, "e")
t.rect(0, 8, 4, 8, "."); t.put(0, 8, "e")          # the lane west to Brookside (the harbour is down the steps)
save("gl-puddlebrook", "Puddlebrook", "town", LEGEND_TOWN, t, (11, 7),
     lights=[dict(x=x, y=y, r=r, color=soft(c), when={"stage": ["g3", "g108"]}) for x, y, r, c in ((12, 10, 3, 0xffb45a), (15, 9, 2.6, 0xff9a70), (19, 10, 3, 0xffb45a), (10, 7, 2.4, 0xffd070), (17, 7, 2.4, 0xff9a70), (22, 8, 2.4, 0xffd070), (12, 13, 3, 0xffc870), (15, 13, 3.4, 0xffc870), (20, 13, 3, 0xffc870), (13, 17, 2.8, 0xffc870))]
     + [dict(x=16, y=11, r=6.5, color=soft(0x5a4426), when={"stage": "g108", "flag": "glBertramLit"}), dict(x=24, y=11, r=4, color=soft(0xffb45a), when={"stage": "g108", "flag": "glBertramLit"}), dict(x=8, y=10, r=4, color=soft(0xffb45a), when={"stage": "g108", "flag": "glBertramLit"})])  # the light of the paper lanterns, the stalls and Bertram's great lantern

# ---------------- Lee's shed: half-built gadgets everywhere ----------------
LEGEND_SHED = {"#": "iwall", "_": "plank", "t": "table", "x": "crate", "k": "shelf", "b": "bed", "e": "exit"}
s = G(10, 7, "_")
s.rect(0, 0, 9, 0, "#"); s.rect(0, 0, 0, 6, "#"); s.rect(9, 0, 9, 6, "#"); s.rect(0, 6, 9, 6, "#")
s.rect(1, 1, 8, 1, "k"); s.rect(2, 3, 4, 3, "t"); s.put(7, 2, "x"); s.put(8, 4, "x"); s.put(1, 5, "b")
s.put(4, 6, "e")
save("gl-shed", "Lee's shed", "home", LEGEND_SHED, s, (4, 5), rest=True)

# ---------------- The cliff path: east of town, along the cliff to the woods ----------------
LEGEND_PATH = {"T": "tree", ",": "grass", ".": "path", "R": "rock", "m": "flowers", "c": "cliff", "~": "water", "e": "exit", "P": "pines"}
c = G(34, 12, ",")
c.rect(0, 0, 33, 1, "T"); c.rect(0, 9, 33, 9, "c"); c.rect(0, 10, 33, 11, "~")
for x in range(0, 34):
    y = 5 + (1 if 8 <= x < 16 else 0) - (1 if 22 <= x < 28 else 0)
    c.put(x, y, "."); c.put(x, y + 1, ".")
for (x, y) in [(4, 3), (9, 8), (13, 3), (18, 8), (21, 2), (25, 7), (29, 3), (31, 8)]:
    c.put(x, y, "R")
for (x, y) in [(6, 8), (11, 2), (16, 3), (24, 3), (27, 8)]:
    c.put(x, y, "m")
c.rect(26, 2, 33, 3, "P"); c.put(0, 5, "e"); c.put(33, 4, "e")
save("gl-cliffpath", "The cliff path", "road", LEGEND_PATH, c, (1, 5))

# ---------------- The old quarry: a bowl of pale rock in the woods ----------------
LEGEND_Q = {"P": "pines", "R": "rock", ",": "grass", ".": "path", "-": "cavefloor", "m": "flowers", "e": "exit", "x": "crate"}
q = G(22, 16, "P")
q.rect(3, 3, 18, 13, "R")
for y in range(4, 13):
    for x in range(4, 18):
        if ((x - 10.5) / 7.2) ** 2 + ((y - 8.5) / 4.6) ** 2 < 1:
            q.put(x, y, "-")
q.rect(0, 7, 4, 8, "."); q.rect(0, 6, 2, 9, ","); q.put(0, 7, "e")
q.put(6, 6, "x"); q.put(15, 11, "x"); q.put(5, 10, "m")
save("gl-quarry", "The old quarry", "caves", LEGEND_Q, q, (1, 7))

# ================= Part 2: Cloudspire =================
# ---------------- the sky-ferry: a deck over the clouds ----------------
LEGEND_FERRY = {"~": "cloud", "_": "plank", "f": "fence", "x": "crate", "p": "flag", "e": "exit"}
fy = G(18, 10, "~")
fy.rect(2, 2, 15, 7, "_"); fy.rect(2, 2, 15, 2, "f"); fy.rect(2, 7, 15, 7, "f"); fy.rect(2, 2, 2, 7, "f"); fy.rect(15, 2, 15, 7, "f")
fy.put(8, 4, "p"); fy.put(4, 3, "x"); fy.put(4, 6, "x"); fy.put(13, 3, "x"); fy.put(15, 4, "e"); fy.put(15, 5, "e")
save("gl-ferry", "The sky-ferry", "road", LEGEND_FERRY, fy, (6, 5))

# ---------------- Cloudspire: a town on a mountain top above the clouds ----------------
# 34 x 24. The lift arrives at the bottom middle. Nan Tilly's tea shop (west), the creature garden (far west),
# the sky-boat docks (east, planks out over the cloud), the Grand Clash arena (north), the sky trail (south-west exit).
LEGEND_SPIRE = {"~": "cloud", ",": "grass", ".": "path", ":": "cobble", "H": "roof", "h": "wall", "d": "door", "R": "rock",
                "m": "flowers", "f": "fence", "_": "plank", "s": "steps", "S": "stonewall", "g": "gate", "x": "crate",
                "p": "flag", "L": "stall", "e": "exit", "T": "tree", "w": "well"}
cs = G(34, 24, "~")
for y in range(24):
    for x in range(34):
        if ((x - 16.5) / 15.5) ** 2 + ((y - 12) / 11.2) ** 2 < 1: cs.put(x, y, ",")
cs.rect(10, 1, 22, 7, "S"); cs.rect(11, 2, 21, 6, ":"); cs.put(16, 7, "g")          # the arena wall and its gate
cs.put(10, 7, ",")  # a gap at the arena wall's west end, so the Kite Meadow path is reachable from the square (audit 15)
cs.rect(12, 3, 12, 3, "p"); cs.rect(20, 3, 20, 3, "p")
cs.rect(16, 8, 16, 21, "."); cs.rect(8, 12, 26, 12, "."); cs.rect(8, 12, 8, 12, ".")                           # high street and cross street
cs.rect(13, 10, 19, 14, ":"); cs.put(16, 12, "w"); cs.put(14, 10, "L"); cs.put(18, 10, "L")
house(cs, 6, 8, 5, 4, 8)                                                           # Nan Tilly's tea shop
house(cs, 20, 14, 4, 3, 21); house(cs, 10, 15, 4, 3, 11)
cs.rect(2, 12, 4, 16, "m"); cs.rect(2, 11, 5, 11, "f"); cs.rect(2, 17, 5, 17, "f"); cs.rect(5, 12, 7, 12, ".")  # creature garden
cs.rect(27, 11, 33, 13, "_"); cs.rect(28, 9, 30, 10, "_"); cs.put(33, 12, "x"); cs.put(29, 9, "p")    # sky-boat docks
cs.rect(15, 22, 17, 22, "s"); cs.put(16, 23, "e")                                 # the lift
for (x, y) in [(4, 6), (25, 6), (27, 17), (6, 19), (24, 20), (9, 5)]: cs.put(x, y, "T")
for (x, y) in [(8, 20), (25, 9), (3, 8)]: cs.put(x, y, "R")
cs.rect(3, 18, 8, 18, "."); cs.rect(3, 18, 3, 20, "."); cs.put(5, 19, "~"); cs.put(3, 21, "e")       # the sky trail, down the south-west
cs.rect(8, 12, 8, 18, ".")
cs.rect(26, 6, 29, 6, "."); cs.put(30, 6, "e")                                    # the rope bridge east to the Terraces
cs.rect(6, 4, 9, 4, "."); cs.put(6, 3, "."); cs.put(6, 2, "e"); cs.rect(7, 3, 9, 3, "~")  # the cliff stair north-west to the Kite Meadow
for _y in (7, 8, 9, 10): cs.put(10, _y, ",")  # a clear way from the square to the Kite Meadow path, past the wall end and the house (audits 15, round 2)
save("gl-cloudspire", "Cloudspire", "town", LEGEND_SPIRE, cs, (16, 21))

# ---------------- Nan Tilly's tea shop ----------------
LEGEND_TEA = {"#": "iwall", "_": "plank", "t": "table", "k": "shelf", "x": "crate", "b": "bed", "e": "exit", "m": "flowers"}
ts = G(11, 8, "_")
ts.rect(0, 0, 10, 0, "#"); ts.rect(0, 0, 0, 7, "#"); ts.rect(10, 0, 10, 7, "#"); ts.rect(0, 7, 10, 7, "#")
ts.rect(1, 1, 9, 1, "k"); ts.rect(3, 3, 4, 3, "t"); ts.rect(6, 4, 7, 4, "t"); ts.put(1, 5, "b"); ts.put(9, 5, "x"); ts.put(8, 3, "x"); ts.put(9, 2, "m")  # 8,3: the big teapot
ts.put(5, 7, "e")
save("gl-teashop", "Nan Tilly's tea shop", "home", LEGEND_TEA, ts, (5, 6), rest=True)

# ---------------- The sky trail: ledges, wind-bent pines and falling leaves ----------------
LEGEND_TRAIL = {"~": "cloud", ",": "grass", ".": "path", "R": "rock", "P": "pines", "m": "flowers", "c": "cliff", "e": "exit", "T": "tree"}
tr = G(32, 14, "~")
for x in range(32):
    top = 2 + int(1.5 * math.sin(x / 4.0)); bot = 10 + int(1.2 * math.sin(x / 3.0 + 1))
    for y in range(top, bot + 1): tr.put(x, y, ",")
    tr.put(x, bot + 1, "c")
for x in range(32):
    y = 6 + int(1.6 * math.sin(x / 5.0)); tr.put(x, y, "."); tr.put(x, y + 1, ".")
for (x, y) in [(3, 3), (8, 4), (12, 3), (19, 4), (23, 3), (27, 4), (5, 9), (15, 9), (21, 9)]: tr.put(x, y, "T")
for (x, y) in [(10, 9), (17, 3), (25, 9)]: tr.put(x, y, "R")
for (x, y) in [(6, 8), (13, 8), (24, 5)]: tr.put(x, y, "m")
tr.rect(28, 3, 31, 4, "P")
tr.put(0, 6, "e")
save("gl-skytrail", "The sky trail", "road", LEGEND_TRAIL, tr, (1, 6))

# ---------------- The Grand Clash arena ----------------
LEGEND_ARENA = {"S": "stonewall", ":": "cobble", "-": "sand", "s": "steps", "p": "flag", "e": "exit", "x": "crate"}
ar = G(22, 16, ":")
ar.rect(0, 0, 21, 2, "s"); ar.rect(0, 0, 1, 15, "s"); ar.rect(20, 0, 21, 15, "s")  # the stands
ar.rect(0, 0, 21, 0, "S"); ar.rect(0, 0, 0, 15, "S"); ar.rect(21, 0, 21, 15, "S"); ar.rect(0, 15, 21, 15, "S")
for y in range(3, 14):
    for x in range(3, 19):
        if ((x - 10.5) / 7.4) ** 2 + ((y - 8) / 5.0) ** 2 < 1: ar.put(x, y, "-")
[ar.put(x, y, "S") for y in range(1, 15) for x in range(1, 21) if ((x - 10.5) / 7.9) ** 2 + ((y - 8) / 5.2) ** 2 >= 1 and not (6 < x < 15 and y > 11)]  # the crowd's steps: nobody walks on those
ar.put(3, 3, "p"); ar.put(18, 3, "p"); ar.put(15, 12, "S"); ar.put(10, 15, "e"); ar.put(11, 15, "e")
save("gl-arena", "The Grand Clash", "town", LEGEND_ARENA, ar, (10, 14), lights=[dict(x=8, y=10, r=4, when={"stage": ["g27", "g29"], "flag": "glClashNight"})])

# ================= Part 3: the lighthouse and Clanghammer =================
# ---------------- the lighthouse headland: Lee's HQ ----------------
# 30 x 22. The lighthouse tower on the point (north-west), Nan's cottage, the harbour (south) with a jetty,
# empty building plots (marked by crates) that fill as the Lantern Council grows, a path east to the mountain pass.
LEGEND_LH = {"~": "water", ",": "grass", ".": "path", "S": "stonewall", "d": "door", "H": "roof", "h": "wall", "c": "cliff",
             "_": "plank", "x": "crate", "R": "rock", "m": "flowers", "s": "steps", "e": "exit", "T": "tree", "f": "fence"}
lh = G(30, 22, "~")
for y in range(22):
    for x in range(30):
        if ((x - 16) / 15.5) ** 2 + ((y - 9.5) / 9.8) ** 2 < 1 and y < 17: lh.put(x, y, ",")
for x in range(30):
    for y in range(22):
        if lh.g[y][x] == "," and (y + 1 >= 22 or lh.g[y + 1][x] == "~"): lh.put(x, y, "c")
lh.rect(4, 2, 8, 6, "S"); lh.put(6, 6, "d")                                   # the tower
house(lh, 11, 3, 4, 3, 13)                                                     # Nan's cottage
lh.rect(6, 7, 6, 10, "."); lh.rect(6, 10, 26, 10, "."); lh.rect(12, 6, 12, 10, ".")
lh.rect(16, 11, 16, 15, "."); lh.rect(15, 16, 17, 16, "s"); lh.rect(16, 17, 16, 20, "_"); lh.rect(13, 19, 19, 20, "_")  # harbour jetty
for (x, y) in [(19, 6), (23, 6), (20, 13), (24, 13), (9, 13)]: lh.put(x, y, "x")  # building plots
for (x, y) in [(27, 6), (3, 11), (25, 3)]: lh.put(x, y, "T")
for (x, y) in [(10, 15), (22, 15)]: lh.put(x, y, "R")
for (x, y) in [(18, 14), (19, 14), (8, 7), (15, 6), (17, 14), (22, 11), (15, 1), (18, 1)]: lh.put(x, y, "f")  # the bench, four lamps and the washing line's posts (headland.py paints them)
lh.rect(17, 2, 20, 3, "m")
lh.put(29, 10, "e"); lh.put(28, 10, ".")
save("gl-lighthouse", "The old lighthouse", "home", LEGEND_LH, lh, (6, 8))

# ---------------- the lamp room: the Lantern Council's round table, the map room, the Island Maker ----------------
LEGEND_LAMP = {"#": "iwall", "_": "plank", "t": "table", "k": "shelf", "x": "crate", "w": "well", "b": "bed", "e": "exit", "m": "flowers"}
lp = G(13, 10, "_")
lp.rect(0, 0, 12, 0, "#"); lp.rect(0, 0, 0, 9, "#"); lp.rect(12, 0, 12, 9, "#"); lp.rect(0, 9, 12, 9, "#")
lp.rect(5, 3, 7, 5, "t")                                                       # the round table
for (x, y) in [(4, 3), (8, 3), (4, 5), (8, 5), (5, 6), (7, 6), (6, 2)]: lp.put(x, y, "x")  # seven chairs
lp.rect(1, 1, 3, 1, "k")                                                       # the map room shelves
lp.put(10, 2, "w")                                                             # the Island Maker
lp.put(1, 7, "b"); lp.put(11, 7, "m"); lp.put(6, 9, "e")
save("gl-lamproom", "The lamp room", "home", LEGEND_LAMP, lp, (6, 8), rest=True)

# ---------------- the grey village ----------------
LEGEND_GREY = {",": "grass", ".": "path", "H": "roof", "h": "wall", "d": "door", "T": "tree", "p": "flag", "f": "fence", "w": "well", "e": "exit", "R": "rock"}
gv = G(24, 16, ",")
gv.rect(0, 0, 23, 0, "T"); gv.rect(0, 15, 23, 15, "T"); gv.rect(0, 0, 0, 15, "T"); gv.rect(23, 0, 23, 15, "T")
house(gv, 3, 2, 5, 3, 6); house(gv, 15, 2, 5, 3, 18); house(gv, 4, 10, 4, 3, 6); house(gv, 16, 10, 4, 3, 18)
gv.rect(1, 7, 22, 8, "."); gv.rect(11, 5, 12, 13, "."); gv.put(11, 7, "w")
gv.put(14, 12, "f")                                                            # the swing
pass; gv.put(0, 7, "e"); gv.put(23, 8, "e")
gv.rect(11, 1, 12, 4, "."); gv.put(11, 0, "e"); gv.put(12, 0, "e")   # the lane north to the orchards
save("gl-greyvillage", "Greyford", "town", LEGEND_GREY, gv, (1, 7))

# ---------------- Clanghammer: a forge town in the mountains ----------------
LEGEND_CH = {"R": "rock", ",": "grass", ".": "path", ":": "cobble", "H": "roof", "h": "wall", "d": "door", "S": "stonewall",
             "o": "boiler", "x": "crate", "s": "steps", "e": "exit", "L": "stall", "~": "water", "_": "plank"}
ch = G(32, 22, "R")
for y in range(1, 21):
    for x in range(1, 31):
        if ((x - 15.5) / 15) ** 2 + ((y - 11) / 10.5) ** 2 < 1: ch.put(x, y, ":")
ch.rect(10, 2, 21, 7, "S"); ch.rect(11, 3, 20, 6, "o"); ch.put(15, 7, "d"); ch.put(16, 7, "d")  # the engine hall
house(ch, 3, 9, 5, 3, 5); house(ch, 24, 9, 5, 3, 26); house(ch, 4, 15, 4, 3, 5); house(ch, 23, 15, 5, 3, 25)
ch.put(12, 12, "L"); ch.put(19, 12, "L"); ch.rect(13, 14, 18, 14, "x")
ch.rect(14, 8, 17, 20, "."); ch.rect(1, 11, 30, 11, "."); ch.rect(26, 18, 29, 19, "~")
ch.put(0, 11, "e"); ch.put(31, 11, "e")
ch.rect(14, 20, 17, 20, ":"); ch.put(15, 21, "e"); ch.put(16, 21, "e")   # the stair down to the Lower Works
save("gl-clanghammer", "Clanghammer", "caves", LEGEND_CH, ch, (1, 11))
# ---------------- Part 4: Ami's ship, Tidewhistle on its shell, the bell hall ----------------
LEGEND_SEA = {"~": "water", "_": "plank", "x": "crate", "p": "flag", "e": "exit", "S": "stonewall", "b": "bed"}
sh = G(20, 10, "~")
for y in range(2, 8):
    for x in range(2, 18):
        if ((x - 9.5) / 8.2) ** 2 + ((y - 4.5) / 3.2) ** 2 < 1: sh.put(x, y, "_")
sh.put(9, 3, "p"); sh.put(9, 6, "p"); sh.put(5, 4, "x"); sh.put(14, 6, "x"); sh.put(15, 4, "b")
sh.put(17, 4, "e"); sh.put(17, 5, "e")
save("gl-ship", "The Wandering Gull", "road", LEGEND_SEA, sh, (6, 5))

LEGEND_TW = {"~": "water", ":": "cobble", ",": "grass", ".": "path", "_": "plank", "H": "roof", "h": "wall", "d": "door",
             "S": "stonewall", "L": "stall", "x": "crate", "p": "flag", "T": "tree", "R": "rock", "e": "exit", "w": "well"}
tw = G(34, 24, "~")
for y in range(1, 23):
    for x in range(2, 32):
        if ((x - 16.5) / 14) ** 2 + ((y - 12) / 10) ** 2 < 1: tw.put(x, y, ":")       # the shell's back
for (x, y) in [(5, 6), (27, 6), (4, 18), (28, 18), (16, 21)]: tw.put(x, y, "R")    # its ridges
house(tw, 5, 8, 4, 3, 6); house(tw, 24, 8, 4, 3, 25); house(tw, 6, 14, 4, 3, 7); house(tw, 23, 14, 4, 3, 24)
tw.rect(15, 2, 18, 6, "S"); tw.put(16, 6, "d")                                       # the bell tower
for x in (11, 13, 20, 22): tw.put(x, 11, "L")                                        # the bell market
tw.put(16, 10, "p")                                                                  # the tide clock
house(tw, 10, 17, 4, 3, 12)                                                          # the float house
tw.rect(13, 20, 15, 20, "x")                                                         # ballast stones
tw.rect(0, 12, 3, 12, "_"); tw.put(0, 12, "e")                                       # Ami's jetty, west
tw.rect(30, 12, 33, 12, "_"); tw.rect(31, 13, 33, 16, "~")                           # the grey ship is moored east (its picture: city_tidewhistle.py, until it sinks)
for (x, y) in [(9, 4), (24, 4), (3, 11), (30, 9)]: tw.put(x, y, "T")
tw.rect(4, 12, 29, 12, "."); tw.rect(16, 7, 16, 21, ".")
tw.put(16, 10, "p"); tw.put(16, 21, "R")
tw.put(33, 12, "e")                                                  # the boardwalk east to the mangroves
save("gl-tidewhistle", "Tidewhistle", "town", LEGEND_TW, tw, (1, 12),
     lights=[dict(x=33.4, y=13.8, r=4.8, color=0x303c58, when={"stage": "g44", "not": ["glSavedCrew", "glLeftCrew"]})])  # the full moon on the grey ship, until it goes under

LEGEND_BELL = {"#": "iwall", "_": "plank", "o": "boiler", "k": "shelf", "e": "exit", "x": "crate"}
bh = G(13, 10, "_")
bh.rect(0, 0, 12, 0, "#"); bh.rect(0, 0, 0, 9, "#"); bh.rect(12, 0, 12, 9, "#"); bh.rect(0, 9, 12, 9, "#")
bh.rect(5, 2, 7, 4, "o"); bh.rect(1, 1, 3, 1, "k"); bh.put(10, 7, "x"); bh.put(2, 7, "x"); bh.put(6, 9, "e")
save("gl-bellhall", "The Bell Tower", "home", LEGEND_BELL, bh, (6, 8))

# ---------------- Part 5: Emberglen, its two clans and the hot spring between them; the spring cave ----------------
# Iceland-like: black basalt, moss, turf-roofed houses, steaming pools, a cooling lava field north-east.
LEGEND_EM = {"R": "rock", ",": "grass", ".": "path", "H": "roof", "h": "wall", "d": "door", "~": "water", "S": "stonewall",
             "o": "boiler", "f": "fence", "p": "flag", "e": "exit", "x": "crate", "s": "steps", "c": "cave"}
em = G(34, 24, "R")
for y in range(1, 23):
    for x in range(1, 33):
        if ((x - 16.5) / 15.5) ** 2 + ((y - 12) / 11) ** 2 < 1: em.put(x, y, ",")       # the mossy valley
house(em, 3, 7, 4, 3, 4); house(em, 8, 6, 4, 3, 9); house(em, 4, 13, 4, 3, 5)         # clan Ashfell, west
house(em, 23, 6, 4, 3, 24); house(em, 27, 8, 4, 3, 28); house(em, 25, 13, 4, 3, 26)   # clan Steamrift, east
em.rect(14, 9, 19, 12, "~"); em.rect(16, 9, 17, 12, "f")                              # the great spring, fenced in two
em.rect(15, 2, 18, 3, "S"); em.put(16, 4, "p")                                        # the Speaking Rock
em.rect(26, 2, 30, 4, "o"); em.put(25, 3, "o")                                        # the cooling lava field
em.put(6, 3, "c")                                                                     # the spring cave
for (x, y) in [(9, 18), (12, 19), (15, 18)]: em.put(x, y, "~")                        # three little springs
em.rect(16, 5, 16, 8, "."); em.rect(16, 13, 16, 22, "."); em.rect(5, 11, 28, 11, ".")
em.rect(13, 11, 20, 11, "."); em.rect(14, 11, 19, 11, "~"); em.rect(6, 4, 6, 10, ".")
em.put(21, 17, "x"); em.put(22, 17, "x")
em.put(16, 23, "e"); em.put(16, 22, ".")
em.rect(29, 11, 32, 11, "."); em.put(33, 11, "e")                     # the path east to the black sand beach
save("gl-emberglen", "Emberglen", "town", LEGEND_EM, em, (16, 21))

LEGEND_SC = {"#": "rock", "_": "cavefloor", "~": "water", "o": "boiler", "e": "exit", "x": "crate"}
sc = G(14, 10, "_")
sc.rect(0, 0, 13, 0, "#"); sc.rect(0, 0, 0, 9, "#"); sc.rect(13, 0, 13, 9, "#"); sc.rect(0, 9, 13, 9, "#")
sc.rect(4, 3, 9, 5, "~"); sc.rect(5, 1, 8, 1, "o"); sc.put(2, 6, "x"); sc.put(11, 6, "x"); sc.put(7, 9, "e")
save("gl-springcave", "The spring cave", "caves", LEGEND_SC, sc, (7, 8))

# ---------------- Part 6: Sunmarch (desert town), its qanat, Frostmoor (steppe camp) and the ice gorge ----------------
# Sunmarch: mudbrick houses with wind towers, the dry qanat well in the square, a caravanserai, carpet stalls, palms.
LEGEND_SM = {"R": "rock", "s": "sand", ".": "trail", ":": "cobble", "H": "roof", "h": "wall", "d": "door", "S": "stonewall",
             "w": "well", "L": "stall", "T": "tree", "e": "exit", "x": "crate", "c": "cave"}
sm = G(32, 22, "s")
sm.rect(0, 0, 31, 0, "R"); sm.rect(0, 21, 31, 21, "R"); sm.rect(0, 0, 0, 21, "R"); sm.rect(31, 0, 31, 21, "R")
for (x, y) in [(3, 2), (8, 1), (27, 3), (29, 17), (2, 18), (22, 20), (12, 20)]: sm.put(x, y, "R")   # gravel and rock, not dunes
sm.rect(12, 8, 19, 13, ":"); sm.put(15, 10, "w")                                                   # the square and its qanat well
house(sm, 3, 4, 5, 3, 5); sm.put(3, 3, "S"); house(sm, 3, 13, 5, 3, 5); sm.put(7, 12, "S")         # houses with wind towers
house(sm, 23, 4, 5, 3, 25); sm.put(27, 3, "S"); house(sm, 23, 13, 5, 3, 25); sm.put(23, 12, "S")
sm.rect(10, 2, 21, 5, "S"); sm.rect(11, 3, 20, 4, "x"); sm.put(15, 5, "d"); sm.put(16, 5, "d")     # the caravanserai
for x in (11, 13, 18, 20): sm.put(x, 14, "L")                                                      # carpet stalls
for (x, y) in [(10, 9), (21, 9), (10, 12), (21, 12)]: sm.put(x, y, "T")                            # date palms
sm.rect(15, 14, 15, 17, "."); sm.rect(1, 10, 30, 10, "."); sm.put(15, 10, "w"); sm.put(16, 15, ".")
sm.put(15, 18, "c"); sm.put(0, 10, "e"); sm.put(31, 10, "e")
sm.rect(29, 1, 29, 7, "."); sm.put(29, 0, "e")                       # the gate north-east to the gardens
save("gl-sunmarch", "Sunmarch", "town", LEGEND_SM, sm, (1, 10))

LEGEND_QN = {"#": "rock", "_": "cavefloor", "~": "water", "e": "exit", "x": "crate", "S": "stonewall"}
qn = G(16, 8, "#")
qn.rect(1, 3, 14, 4, "_"); qn.rect(2, 5, 13, 5, "~"); qn.rect(12, 1, 14, 2, "_"); qn.put(13, 1, "S"); qn.put(1, 2, "e")
qn.put(1, 3, "_"); qn.put(5, 3, "x")
save("gl-qanat", "The qanat", "caves", LEGEND_QN, qn, (1, 3))

# Frostmoor: a herders' camp of felt gers (every door faces south), log storehouses on legs, kennels, a frozen lake.
LEGEND_FM = {"*": "snow", ".": "trail", "t": "tent", "d": "door", "T": "tree", "R": "rock", "~": "water", "f": "fence",
             "x": "crate", "o": "campfire", "e": "exit", "h": "hay", "S": "stonewall"}
fm = G(32, 22, "*")
fm.rect(0, 0, 31, 0, "T"); fm.rect(0, 0, 0, 21, "T"); fm.rect(31, 0, 31, 21, "R"); fm.rect(0, 21, 31, 21, "T")
def ger(g, x, y):
    g.rect(x, y, x + 2, y + 1, "t"); g.put(x + 1, y + 2, "d")
for (x, y) in [(4, 3), (10, 2), (18, 3), (5, 10), (22, 9)]: ger(fm, x, y)
fm.put(15, 8, "o")                                                                          # the camp fire
fm.rect(25, 3, 27, 4, "S"); fm.rect(25, 15, 27, 16, "S")                                   # storehouses on legs
fm.rect(4, 15, 10, 15, "f"); fm.rect(4, 16, 4, 18, "f"); fm.rect(10, 16, 10, 18, "f"); fm.put(7, 17, "h")  # the empty kennels
fm.rect(14, 14, 20, 18, "~")                                                                # the frozen lake
fm.rect(1, 12, 30, 12, "."); fm.rect(15, 9, 15, 11, ".")
fm.put(15, 21, "e"); fm.rect(15, 13, 15, 13, "."); fm.rect(13, 13, 13, 20, "."); fm.put(14, 20, "."); fm.put(15, 20, ".")
fm.put(31, 12, "e")
fm.put(0, 12, "e")                                                   # the trail west to the frozen lake
save("gl-frostmoor", "Frostmoor", "town", LEGEND_FM, fm, (15, 20))

# the ice gorge: a narrow ice bridge over a deep crack in the tundra
LEGEND_IG = {"*": "snow", "R": "rock", "b": "bridge", ".": "trail", "e": "exit", "T": "tree"}
ig = G(28, 14, "*")
ig.rect(0, 0, 27, 0, "R"); ig.rect(0, 13, 27, 13, "R")
ig.rect(12, 1, 15, 12, "R"); ig.rect(12, 6, 15, 7, "b")                                     # the gorge and its ice bridge
for (x, y) in [(3, 3), (6, 10), (22, 2), (24, 10), (19, 4)]: ig.put(x, y, "T")
ig.rect(1, 6, 11, 6, "."); ig.rect(16, 6, 26, 6, "."); ig.put(0, 6, "e")
save("gl-icegorge", "The ice gorge", "road", LEGEND_IG, ig, (1, 6))

# ---------------- Part 8: the eastern road, Underroot (hidden), the grey wall of the Gloam ----------------
LEGEND_ER = {"*": "snow", ",": "grass", ".": "trail", "T": "tree", "R": "rock", "x": "crate", "e": "exit", "~": "water", "b": "bridge"}
er = G(40, 14, ",")
er.rect(0, 0, 39, 0, "T"); er.rect(0, 13, 39, 13, "T")
for x in range(20, 40):
    for y in range(1, 13):
        if (x * 7 + y * 3) % 11 < (x - 18) // 2: er.put(x, y, "*")                      # snow creeping in from the east
for (x, y) in [(4, 3), (7, 10), (11, 2), (14, 11), (17, 4), (23, 10), (26, 2), (29, 11), (33, 3), (36, 10), (9, 6), (31, 8)]: er.put(x, y, "T")
for (x, y) in [(13, 4), (21, 3), (27, 9), (35, 5)]: er.put(x, y, "R")
er.rect(18, 1, 19, 12, "~"); er.rect(18, 6, 19, 7, "b")                                  # a cold river
er.put(30, 3, "T"); er.put(30, 4, "x")                                                                      # the old dig mound
er.rect(0, 6, 39, 6, "."); er.rect(18, 6, 19, 6, "b"); er.put(0, 6, "e"); er.put(39, 6, "e")
save("gl-eastroad", "The eastern road", "road", LEGEND_ER, er, (1, 6))

LEGEND_UR = {"#": "rock", "_": "cavefloor", "k": "shelf", "w": "well", "e": "exit", "T": "tree", "x": "crate"}
ur = G(16, 10, "_")
ur.rect(0, 0, 15, 0, "#"); ur.rect(0, 9, 15, 9, "#"); ur.rect(0, 0, 0, 9, "#"); ur.rect(15, 0, 15, 9, "#")
for (x, y) in [(3, 3), (12, 3), (3, 6), (12, 6)]: ur.put(x, y, "T")                      # living root pillars
ur.rect(5, 1, 10, 1, "k"); ur.put(7, 5, "w"); ur.put(2, 8, "x"); ur.put(13, 8, "x"); ur.put(7, 9, "e")
save("gl-underroot", "Underroot", "caves", LEGEND_UR, ur, (7, 8))

LEGEND_GW = {"*": "snow", ".": "trail", "S": "stonewall", "d": "door", "R": "rock", "e": "exit", "T": "tree"}
gw = G(24, 12, "*")
gw.rect(18, 0, 19, 11, "S"); gw.put(18, 6, "d")                                         # the grey wall and its crack
for (x, y) in [(3, 2), (6, 9), (10, 3), (14, 9)]: gw.put(x, y, "T")
for (x, y) in [(8, 6), (13, 2)]: gw.put(x, y, "R")
gw.rect(20, 0, 23, 11, "R")
gw.rect(0, 6, 17, 6, "."); gw.put(0, 6, "e")
save("gl-greywall", "The grey wall", "road", LEGEND_GW, gw, (1, 6))

# ---------------- Part 9: the Gloam, the Hall of Doors, Umbrax's keep ----------------
LEGEND_GL = {":": "cobble", "S": "stonewall", "d": "door", "R": "rock", "b": "bridge", ".": "path", "e": "exit", "p": "flag", "w": "well"}
gl = G(34, 18, ":")
gl.rect(0, 0, 33, 0, "S"); gl.rect(0, 17, 33, 17, "S")
for (x, y) in [(3, 3), (6, 13), (12, 2), (14, 14), (18, 3), (4, 8)]: gl.rect(x, y, x + 1, y + 1, "S")   # slab towers
gl.rect(8, 3, 13, 7, "S"); gl.put(10, 7, "d")                                                       # the Hall of Doors
for (x, y) in [(16, 7), (16, 11), (9, 12)]: gl.put(x, y, "p")                                       # needle spires
gl.rect(21, 1, 24, 16, "R"); gl.rect(21, 8, 24, 8, "b")                                             # the grey bridge over nothing
gl.rect(28, 5, 32, 10, "S"); gl.put(29, 10, "d")                                                    # Umbrax's keep
gl.put(26, 13, "w")
gl.rect(0, 8, 20, 8, "."); gl.rect(25, 8, 27, 8, "."); gl.rect(27, 8, 27, 11, "."); gl.rect(28, 11, 29, 11, ".")
gl.put(0, 8, "e")
save("gl-gloam", "The Gloam", "sombre", LEGEND_GL, gl, (1, 8))

LEGEND_HD = {"#": "iwall", "_": "plank", "d": "door", "S": "stonewall", "x": "crate", "e": "exit"}
hd = G(22, 9, "_")
hd.rect(0, 0, 21, 0, "#"); hd.rect(0, 8, 21, 8, "#"); hd.rect(0, 0, 0, 8, "#"); hd.rect(21, 0, 21, 8, "#")
hd.rect(0, 1, 21, 1, "#"); hd.rect(0, 7, 21, 7, "#")
for x in (2, 4, 6, 8, 10, 12): hd.put(x, 1, "d"); hd.put(x + 1, 7, "d")                           # door after door after door
hd.rect(14, 2, 14, 6, "S"); hd.put(14, 4, "d")                                                      # the last door
for (x, y) in [(17, 2), (19, 2), (18, 6)]: hd.put(x, y, "x")                                        # cages
hd.put(0, 4, "e")
save("gl-doors", "The Hall of Doors", "night", LEGEND_HD, hd, (1, 4))

LEGEND_KP = {"#": "iwall", "_": "plank", "t": "table", "w": "well", "e": "exit", "S": "stonewall"}
kp = G(15, 12, "_")
kp.rect(0, 0, 14, 0, "#"); kp.rect(0, 11, 14, 11, "#"); kp.rect(0, 0, 0, 11, "#"); kp.rect(14, 0, 14, 11, "#")
kp.rect(6, 2, 8, 2, "t"); kp.put(7, 6, "w"); kp.put(3, 3, "S"); kp.put(11, 3, "S"); kp.put(3, 8, "S"); kp.put(11, 8, "S"); kp.put(7, 11, "e")
save("gl-keep", "The grey keep", "sombre", LEGEND_KP, kp, (7, 10))

# ---------------- Part 10: the realms' camp before the Grey Spire, the top of the Spire ----------------
LEGEND_SC10 = {":": "cobble", ",": "grass", "t": "tent", "o": "campfire", "p": "flag", "S": "stonewall", "e": "exit", "x": "crate", "w": "well", ".": "path"}
cp10 = G(26, 14, ":")
cp10.rect(0, 0, 25, 0, "S"); cp10.rect(0, 13, 25, 13, "S"); cp10.rect(0, 0, 0, 13, "S"); cp10.rect(25, 0, 25, 13, "S")
for (x, y) in [(2, 2), (6, 2), (17, 2), (21, 2), (2, 9), (21, 9)]: cp10.rect(x, y, x + 1, y + 1, "t")   # every realm's tents
cp10.put(12, 6, "o"); cp10.rect(7, 10, 9, 11, "w")                                                   # the camp fire; the giant omelette pan
for x in (5, 8, 11, 14, 17, 20, 23): cp10.put(x, 5, "p")                                              # seven lanterns
cp10.rect(1, 7, 24, 7, "."); cp10.put(25, 7, "e")
save("gl-spirecamp", "The realms' camp", "camp", LEGEND_SC10, cp10, (2, 7), lights=[dict(x=x, y=y, r=2.4 if y == 11 else 3.2) for x, y in ((9, 8), (18, 6), (15, 8), (20, 8), (4, 6), (8, 6), (22, 8), (16, 11))])  # a lantern by everybody Lee can talk to: the camp is seen at night

LEGEND_ST = {"#": "iwall", "_": "plank", "w": "well", "e": "exit", "S": "stonewall", "p": "flag"}
st = G(15, 12, "_")
st.rect(0, 0, 14, 0, "#"); st.rect(0, 11, 14, 11, "#"); st.rect(0, 0, 0, 11, "#"); st.rect(14, 0, 14, 11, "#")
st.put(7, 3, "w"); st.put(4, 2, "p"); st.put(10, 2, "p"); st.put(2, 6, "S"); st.put(12, 6, "S"); st.put(7, 11, "e")
save("gl-spiretop", "The top of the Grey Spire", "sombre", LEGEND_ST, st, (7, 10), lights=[dict(x=7, y=3, r=4.6, color=soft(0xffe0a0)), dict(x=7, y=7, r=4, color=soft(0xffb45a)), *[dict(x=x, y=y, r=2.8, color=0xc8b0ff) for x, y in ((4, 2), (10, 2), (2, 5), (12, 5))]])

# ---------------- Puddlebrook's districts (Mathew 2026-12-12: towns must be big enough for an adventure) ----------------
# The Harbour: down the cliff steps. Sand, the quay and two piers, Old Salt's hut, the net loft, the fish market,
# rock pools and a sea arch to the east.
LEGEND_HB = {"c": "cliff", "s": "steps", "-": "sand", ",": "grass", ":": "cobble", "_": "plank", "~": "water", "H": "roof",
             "h": "wall", "d": "door", "R": "rock", "x": "crate", "f": "fence", "p": "flag", "e": "exit"}
hb = G(34, 20, "-")
hb.rect(0, 0, 33, 1, "c"); hb.rect(16, 0, 17, 1, "s")
hb.rect(0, 2, 5, 2, ","); hb.rect(28, 2, 33, 2, ",")
house(hb, 2, 2, 5, 3, 4)          # Old Salt's hut
house(hb, 9, 2, 4, 3, 10)         # the net loft
house(hb, 21, 2, 5, 3, 25)        # the fish market
hb.rect(0, 9, 22, 10, ":")        # the quay
hb.rect(0, 11, 33, 19, "~")
hb.rect(6, 11, 7, 16, "_"); hb.rect(14, 11, 15, 17, "_")   # two piers
hb.put(5, 13, "x"); hb.put(8, 15, "x"); hb.put(13, 14, "x"); hb.put(16, 12, "x")   # boats tied up
hb.put(7, 16, "p"); hb.put(15, 17, "p")
hb.rect(23, 9, 33, 10, "-")
for (x, y) in [(25, 8), (27, 9), (29, 8), (31, 9), (26, 11), (30, 11), (28, 12)]:
    hb.put(x, y, "R")
hb.put(27, 11, "~"); hb.put(29, 10, "~")  # rock pools among the rocks
hb.rect(31, 3, 33, 6, "R"); hb.rect(32, 4, 32, 6, "-")   # the sea arch: you can walk under it
hb.put(1, 6, "x"); hb.put(12, 6, "x"); hb.rect(17, 5, 19, 5, "f")
save("gl-harbour", "Puddlebrook Harbour", "town", LEGEND_HB, hb, (16, 2))

# Brookside: the lane west of the square. The brook runs north to south with a footbridge; the water mill;
# Grandad and Granny's cottage with its allotment; the old log by the woods; the heron's shallows.
LEGEND_BS = {"T": "tree", ",": "grass", ".": "path", "~": "water", "b": "bridge", "H": "roof", "h": "wall", "d": "door",
             "m": "flowers", "f": "fence", "x": "crate", "R": "rock", "e": "exit", "P": "pines"}
bs = G(34, 22, ",")
bs.rect(0, 0, 33, 0, "T"); bs.rect(0, 21, 33, 21, "T"); bs.rect(0, 0, 0, 21, "T"); bs.rect(0, 0, 3, 5, "P")
bs.rect(33, 0, 33, 21, "T"); bs.rect(33, 7, 33, 9, ","); bs.put(33, 8, "e")
bs.rect(14, 1, 15, 20, "~"); bs.rect(13, 13, 13, 16, "~")       # the brook, with a bend
house(bs, 16, 2, 6, 4, 20); bs.put(16, 6, "x")                  # the water mill; its wheel turns in the brook
house(bs, 5, 3, 6, 4, 8); bs.rect(5, 2, 10, 2, "m")             # Grandad and Granny's cottage
bs.rect(3, 11, 10, 11, "f"); bs.rect(3, 11, 3, 16, "f"); bs.rect(10, 11, 10, 16, "f"); bs.rect(4, 12, 9, 16, "m")  # the allotment
bs.put(7, 11, "."); bs.rect(7, 9, 7, 10, ".")                   # the allotment gate
bs.rect(1, 8, 32, 8, "."); bs.put(8, 7, "."); bs.rect(20, 6, 20, 7, ".")
bs.rect(14, 8, 15, 8, "b")
bs.rect(24, 3, 29, 5, "P"); bs.put(25, 6, "x")                  # the old log at the edge of the woods
bs.put(16, 16, "R"); bs.put(17, 18, "R"); bs.rect(22, 12, 30, 18, "T"); bs.rect(23, 13, 29, 17, ",")  # a little clearing in the trees
bs.rect(26, 9, 26, 12, ".")
save("gl-brookside", "Brookside", "town", LEGEND_BS, bs, (32, 8))

# ---------------- Cloudspire's districts ----------------
# The Terraces: across the rope bridge east. Tea terraces stepping down the mountain, the water-driven prayer wheel
# on the stream, the monastery (dzong) with its white walls, the yak pasture, and the Cloud Window viewpoint.
LEGEND_TER = {"~": "cloud", ",": "grass", ".": "path", ":": "cobble", "H": "roof", "h": "wall", "d": "door", "R": "rock",
              "m": "flowers", "f": "fence", "b": "bridge", "s": "steps", "S": "stonewall", "p": "flag", "x": "crate",
              "e": "exit", "T": "tree", "w": "well", "-": "water", "P": "pines"}
te = G(36, 24, "~")
te.rect(4, 2, 33, 21, ",")
te.rect(0, 11, 4, 11, "b"); te.put(0, 11, "e")                       # the rope bridge back to Cloudspire
te.rect(5, 11, 30, 11, ".")
for i, y in enumerate([13, 15, 17, 19]):                              # tea terraces: low stone walls, rows of bushes
    te.rect(6, y, 18, y, "S"); te.rect(6, y + 1, 18, y + 1, "m"); te.put(8 + i * 3, y, "s")
te.rect(20, 2, 20, 20, "-"); te.rect(20, 11, 20, 11, "b")             # the stream down the mountain
te.put(21, 14, "w")                                                   # the water-driven prayer wheel
te.rect(9, 3, 18, 3, "S"); te.rect(9, 3, 9, 8, "S"); te.rect(18, 3, 18, 8, "S")   # the monastery's white walls
te.rect(11, 4, 16, 7, "H"); te.rect(11, 8, 16, 8, "h"); te.put(13, 8, "d"); te.rect(10, 9, 17, 9, ":"); te.put(13, 9, "s")
te.rect(13, 10, 13, 10, "."); te.put(10, 4, "p"); te.put(17, 4, "p")
te.rect(23, 3, 31, 9, ","); te.rect(23, 3, 31, 3, "f"); te.rect(23, 9, 26, 9, "f"); te.rect(28, 9, 31, 9, "f")
te.rect(23, 3, 23, 9, "f"); te.rect(31, 3, 31, 9, "f"); te.put(27, 9, ".")     # the yak pasture
te.rect(22, 13, 31, 20, ","); te.rect(30, 15, 33, 17, ":"); te.put(33, 16, "p")  # the Cloud Window: a ledge over the clouds
for (x, y) in [(5, 3), (6, 6), (32, 4), (27, 12), (24, 19), (5, 20)]: te.put(x, y, "P")
for (x, y) in [(29, 13), (22, 18)]: te.put(x, y, "R")
save("gl-terraces", "The Terraces", "town", LEGEND_TER, te, (2, 11))

# The Kite Meadow: up the cliff stair north-west. A windy shoulder of the mountain: the kite field, the archery
# range with its two targets far apart, a chorten (a little white shrine) and a herder's stone hut.
LEGEND_KM = {"~": "cloud", ",": "grass", ".": "path", "H": "roof", "h": "wall", "d": "door", "R": "rock", "m": "flowers",
             "f": "fence", "s": "steps", "S": "stonewall", "p": "flag", "x": "crate", "e": "exit", "T": "tree", "w": "well"}
km = G(34, 20, "~")
km.rect(3, 2, 30, 17, ",")
km.rect(15, 18, 16, 19, "s"); km.put(15, 19, "e"); km.put(16, 19, "e")   # down the stair to Cloudspire
km.rect(15, 10, 16, 17, ".")
km.rect(4, 4, 13, 4, "."); km.put(5, 4, "x"); km.put(12, 4, "x")         # the archery range: two targets a long way apart
km.rect(4, 3, 13, 3, "f"); km.rect(4, 5, 13, 5, "f")
km.put(22, 6, "w")                                                       # the chorten
km.rect(20, 5, 24, 5, "p")                                               # prayer flags strung on poles
house(km, 25, 11, 4, 3, 26)                                              # the herder's stone hut
km.rect(5, 9, 13, 15, "m")                                               # the kite field: long grass and flowers
km.rect(16, 10, 26, 10, "."); km.rect(4, 6, 15, 6, "."); km.rect(15, 6, 15, 10, ".")
for (x, y) in [(29, 3), (3, 16), (30, 16), (19, 15)]: km.put(x, y, "R")
for (x, y) in [(28, 6), (4, 12)]: km.put(x, y, "T")
save("gl-kitemeadow", "The Kite Meadow", "town", LEGEND_KM, km, (15, 17))

# ---------------- Greyford's Orchards: up the lane north. Apple rows, the beehives, the cider barn, the duck pond ----------------
LEGEND_OR = {"T": "tree", ",": "grass", ".": "path", "H": "roof", "h": "wall", "d": "door", "f": "fence", "x": "crate",
             "m": "flowers", "~": "water", "e": "exit", "R": "rock", "o": "tree"}
orc = G(32, 22, ",")
orc.rect(0, 0, 31, 0, "T"); orc.rect(0, 0, 0, 21, "T"); orc.rect(31, 0, 31, 21, "T"); orc.rect(0, 21, 31, 21, "T")
orc.rect(15, 21, 16, 21, "e"); orc.rect(15, 3, 16, 20, ".")
for y in range(3, 19, 3):                       # apple trees in rows
    for x in range(3, 13, 3): orc.put(x, y, "o")
    for x in range(19, 29, 3): orc.put(x, y, "o")
house(orc, 20, 1, 6, 3, 22); orc.rect(20, 4, 25, 4, ",")       # the cider barn
orc.rect(4, 15, 8, 15, "x")                                   # the beehives in a row
orc.rect(3, 14, 9, 14, "f"); orc.rect(3, 16, 9, 16, "f")
orc.rect(21, 15, 26, 18, "~"); orc.put(23, 14, "R")           # the duck pond
orc.rect(17, 10, 29, 10, "."); orc.rect(2, 10, 14, 10, "."); orc.rect(22, 4, 22, 9, ".")
orc.rect(2, 19, 6, 20, "m")
save("gl-orchard", "Greyford Orchards", "town", LEGEND_OR, orc, (15, 19))

# ---------------- Clanghammer's Lower Works: down the stair. The canal and its lock, the Archimedes screw, the foundry ----------------
LEGEND_LW = {"R": "rock", ":": "cobble", ".": "path", "H": "roof", "h": "wall", "d": "door", "S": "stonewall", "o": "boiler",
             "x": "crate", "s": "steps", "e": "exit", "~": "water", "_": "plank", "L": "stall"}
lw = G(32, 20, ":")
lw.rect(0, 0, 31, 0, "R"); lw.rect(0, 19, 31, 19, "R"); lw.rect(0, 0, 0, 19, "R"); lw.rect(31, 0, 31, 19, "R")
lw.rect(14, 0, 17, 1, "s"); lw.put(15, 0, "e"); lw.put(16, 0, "e")
lw.rect(1, 12, 30, 15, "~")                                    # the canal
lw.rect(12, 12, 12, 15, "S"); lw.rect(19, 12, 19, 15, "S")      # the lock gates
lw.rect(13, 11, 18, 11, "_"); lw.put(15, 13, "x")               # the lock-keeper's walk; a barge in the lock
lw.rect(3, 3, 10, 7, "H"); lw.rect(3, 8, 10, 8, "h"); lw.put(6, 8, "d"); lw.rect(4, 4, 9, 6, "o")  # the foundry
lw.rect(3, 4, 3, 7, "S"); lw.rect(10, 4, 10, 7, "S")
lw.rect(26, 3, 26, 11, "o"); lw.put(26, 12, "~")                # the great Archimedes screw, lifting water from the canal
house(lw, 21, 3, 4, 3, 22); lw.put(24, 9, "L"); lw.put(8, 10, "x"); lw.put(9, 10, "x"); lw.put(28, 17, "x")
lw.rect(1, 16, 30, 18, ":"); lw.rect(13, 16, 18, 16, "_")
save("gl-lowerworks", "The Lower Works", "caves", LEGEND_LW, lw, (15, 2))

# ---------------- Tidewhistle's Mangrove Walk: the boardwalk east. Mangroves on their stilt roots, mudflats, seagrass ----------------
LEGEND_MG = {"~": "water", "_": "plank", "T": "tree", "-": "sand", "R": "rock", "H": "roof", "h": "wall", "d": "door",
             "x": "crate", "e": "exit", "p": "flag", ",": "grass"}
mg = G(34, 20, "~")
mg.rect(0, 9, 33, 10, "_"); mg.put(0, 9, "e"); mg.put(0, 10, "e")   # the boardwalk
for (x0, y0, x1, y1) in [(2, 2, 9, 7), (12, 1, 20, 6), (24, 2, 32, 7), (3, 13, 10, 17), (22, 13, 31, 18)]:
    mg.rect(x0, y0, x1, y1, "T")                                   # mangrove thickets
mg.rect(12, 12, 19, 17, "-"); mg.rect(14, 11, 14, 11, "_")          # the mudflat
mg.rect(20, 11, 21, 11, "_"); mg.rect(21, 12, 21, 13, "_")
house(mg, 26, 8, 4, 2, 28); mg.rect(26, 8, 29, 8, "H")               # the reef keeper's stilt hut, over the boardwalk end
mg.put(33, 10, "p"); mg.put(17, 15, "R")
save("gl-mangroves", "The Mangrove Walk", "town", LEGEND_MG, mg, (1, 10))

# ---------------- Emberglen's Black Sand Beach: east. Basalt columns, sea stacks, puffin cliffs, the glacier lagoon ----------------
LEGEND_BB = {"R": "rock", "-": "sand", "~": "water", ",": "grass", "S": "stonewall", "e": "exit", "x": "crate", "c": "cliff", ".": "path"}
bb = G(34, 20, "-")
bb.rect(0, 0, 33, 2, "c"); bb.rect(0, 3, 33, 4, ",")
bb.rect(0, 9, 0, 11, "-"); bb.put(0, 10, "e")
bb.rect(3, 5, 9, 8, "S")                                   # the basalt columns, like giant steps
bb.rect(0, 15, 33, 19, "~"); bb.put(10, 16, "R"); bb.put(12, 17, "R"); bb.put(11, 16, "R")   # sea stacks off the shore
bb.rect(22, 3, 32, 4, "R"); bb.put(26, 2, "c")             # the puffin cliffs
bb.rect(20, 8, 30, 13, "~"); bb.put(24, 10, "x"); bb.put(27, 11, "x"); bb.put(22, 9, "x")   # the lagoon and its icebergs
bb.rect(1, 10, 18, 10, "."); bb.rect(14, 5, 14, 10, ".")
save("gl-blacksand", "The Black Sand Beach", "road", LEGEND_BB, bb, (1, 10))

# ---------------- Sunmarch's Garden of Four Streams: north-east. A walled garden, the ice house, the pigeon tower, date palms ----------------
LEGEND_GD = {"R": "rock", "s": "sand", ".": "trail", ":": "cobble", "S": "stonewall", "~": "water", "T": "tree", "m": "flowers",
             "H": "roof", "h": "wall", "d": "door", "e": "exit", "x": "crate", "w": "well"}
gd = G(32, 22, "s")
gd.rect(0, 0, 31, 0, "R"); gd.rect(0, 21, 31, 21, "R"); gd.rect(0, 0, 0, 21, "R"); gd.rect(31, 0, 31, 21, "R")
gd.rect(14, 21, 15, 21, "e")
gd.rect(4, 3, 27, 3, "S"); gd.rect(4, 18, 27, 18, "S"); gd.rect(4, 3, 4, 18, "S"); gd.rect(27, 3, 27, 18, "S")   # the garden wall
gd.rect(14, 18, 15, 18, ":"); gd.rect(14, 19, 15, 20, ".")
gd.rect(5, 4, 26, 17, "m")
gd.rect(15, 4, 15, 17, "~"); gd.rect(5, 10, 26, 10, "~")       # four streams, meeting in the middle
gd.put(15, 10, "w")                                           # the fountain where they meet
gd.rect(14, 4, 14, 17, ":"); gd.rect(5, 11, 26, 11, ":"); gd.put(15, 11, ":"); gd.put(14, 10, ":")    # walks beside the streams
for (x, y) in [(7, 6), (11, 6), (19, 6), (23, 6), (7, 14), (11, 14), (19, 14), (23, 14)]: gd.put(x, y, "T")  # date palms
gd.rect(2, 6, 3, 10, "S"); gd.put(2, 11, "s")                 # the ice house: a tall domed store outside the wall
gd.rect(28, 12, 29, 15, "H"); gd.rect(28, 16, 29, 16, "h"); gd.put(28, 16, "d")   # the pigeon tower
gd.rect(1, 19, 13, 20, "s"); gd.rect(16, 19, 30, 20, "s")
save("gl-garden", "The Garden of Four Streams", "town", LEGEND_GD, gd, (14, 20))

# ---------------- Frostmoor's Frozen Lake: south. The ice-fishing holes, the reindeer herd, the eagle hunter's ger ----------------
LEGEND_FL = {"*": "snow", ".": "trail", "t": "tent", "d": "door", "T": "tree", "R": "rock", "-": "plank", "f": "fence",
             "o": "campfire", "e": "exit", "x": "crate", "~": "water"}
fl = G(34, 22, "*")
fl.rect(0, 0, 33, 0, "T"); fl.rect(0, 21, 33, 21, "T"); fl.rect(0, 0, 0, 21, "T"); fl.rect(33, 0, 33, 21, "T")
fl.rect(29, 5, 32, 5, "."); fl.put(33, 5, "e")
fl.rect(10, 8, 26, 17, "-")                                    # the frozen lake (ice you can walk on)
for (x, y) in [(13, 10), (18, 12), (22, 15), (15, 15)]: fl.put(x, y, "~")   # fishing holes
fl.rect(3, 4, 8, 4, "f"); fl.rect(3, 9, 8, 9, "f"); fl.rect(3, 4, 3, 9, "f"); fl.rect(8, 4, 8, 6, "f"); fl.rect(8, 8, 8, 9, "f"); fl.put(5, 6, "R"); fl.put(6, 8, "R")  # the reindeer pen, and two of them in it
fl.rect(27, 3, 29, 4, "t"); fl.put(28, 5, "d"); fl.put(28, 6, "o")       # the eagle hunter's ger
fl.rect(9, 7, 15, 7, "."); fl.rect(15, 5, 15, 7, "."); fl.rect(16, 5, 28, 5, ".")
for (x, y) in [(4, 15), (7, 18), (29, 17), (30, 11), (2, 12)]: fl.put(x, y, "T")
fl.put(25, 19, "R"); fl.put(6, 13, "R")
save("gl-frozenlake", "The Frozen Lake", "night", LEGEND_FL, fl, (32, 5))

# ---------------- hidden realms: Skyreef (sea stacks above the fog, off Frostmoor's cliffs) and the Sunken Library ----------------
LEGEND_SR = {"~": "cloud", ",": "grass", ".": "path", "_": "plank", "R": "rock", "H": "roof", "h": "wall", "d": "door",
             "m": "flowers", "x": "crate", "p": "flag", "e": "exit"}
sr = G(30, 20, "~")
sr.rect(2, 11, 9, 17, ","); sr.rect(12, 3, 21, 11, ","); sr.rect(23, 11, 28, 17, ",")      # three stack tops
for (x0, y0, x1, y1) in [(2, 11, 9, 17), (12, 3, 21, 11), (23, 11, 28, 17)]:
    sr.rect(x0, y0, x1, y0, "R"); sr.rect(x0, y1, x1, y1, "R"); sr.rect(x0, y0, x0, y1, "R"); sr.rect(x1, y0, x1, y1, "R")
sr.rect(10, 13, 11, 13, "_"); sr.put(9, 13, "_"); sr.put(12, 10, "."); sr.rect(12, 11, 12, 13, "_")   # bridge: landing -> village
sr.rect(21, 9, 22, 9, "_"); sr.rect(23, 9, 23, 12, "_")                                    # bridge: village -> bird stack
sr.rect(14, 4, 16, 5, "H"); sr.rect(14, 6, 16, 6, "h"); sr.put(15, 6, "d")                  # Haldis's hut
sr.rect(18, 4, 20, 5, "H"); sr.rect(18, 6, 20, 6, "h"); sr.put(19, 6, "d")
sr.rect(13, 7, 20, 7, "."); sr.rect(16, 8, 16, 10, ".")
for (x, y) in [(13, 9), (19, 9), (4, 12), (7, 16), (25, 15), (27, 12)]: sr.put(x, y, "m")   # thrift and lichen
sr.put(3, 16, "p"); sr.put(26, 13, "x")
sr.put(5, 17, "e")                                                                          # the kite line, back down
save("gl-skyreef", "Skyreef", "lull", LEGEND_SR, sr, (5, 16))

LEGEND_SL = {"#": "iwall", ":": "cobble", "k": "shelf", "~": "water", "t": "table", "x": "crate", "e": "exit"}
sl = G(22, 14, ":")
sl.rect(0, 0, 21, 0, "#"); sl.rect(0, 13, 21, 13, "#"); sl.rect(0, 0, 0, 13, "#"); sl.rect(21, 0, 21, 13, "#")
for y in (2, 5, 8): sl.rect(2, y, 8, y, "k"); sl.rect(13, y, 19, y, "k")                   # shelves of sealed jars
sl.rect(9, 10, 12, 12, "~")                                                                 # the pool where the bell came up
sl.put(10, 4, "t"); sl.put(11, 4, "t")                                                      # the reading table
sl.put(3, 11, "x"); sl.put(18, 11, "x")
sl.put(13, 12, "e")
save("gl-sunken", "The Sunken Library", "caves", LEGEND_SL, sl, (13, 11))

print("God Lee maps written")
