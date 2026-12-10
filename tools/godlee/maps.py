"""God Lee maps, Part 1: Puddlebrook (Lee's cliff town), Lee's shed, the cliff path and the old quarry.
Painted onto a grid so every row comes out the right width. Map ids start "gl-" so they never meet The Lull's."""
import json, os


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


def save(id, name, music, legend, g, spawn, rest=False):
    rows = g.rows()
    for r in rows:
        assert len(r) == g.w
        for ch in r:
            assert ch in legend, (id, ch)
    m = {"id": id, "name": name, "music": music}
    if rest:
        m["rest"] = True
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
house(t, 3, 2, 6, 4, 5); house(t, 10, 3, 3, 3, 11)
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
house(t, 3, 11, 5, 3, 5); house(t, 24, 11, 5, 3, 26); house(t, 4, 15, 4, 3, 6)
t.rect(24, 15, 29, 16, "o")
# paths
t.rect(5, 8, 5, 10, "."); t.rect(5, 8, 11, 8, "."); t.rect(11, 6, 11, 8, ".")
t.rect(16, 6, 16, 8, "."); t.rect(16, 6, 26, 6, "."); t.put(20, 6, "."); t.put(26, 6, ".")
t.rect(14, 15, 15, 17, "."); t.put(16, 17, "x")  # the flour cart at the top of the harbour steps
t.rect(23, 12, 30, 12, "."); t.rect(5, 14, 10, 14, "."); t.put(6, 14, "."); t.rect(10, 14, 10, 14, ".")
t.rect(30, 11, 31, 13, "."); t.put(31, 12, "e")
save("gl-puddlebrook", "Puddlebrook", "town", LEGEND_TOWN, t, (11, 7))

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
print("God Lee maps written")
