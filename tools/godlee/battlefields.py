"""Where the kingdom's army battles are fought (Mathew 2026-12-21: "each regions battlefield should look different or at
least come from a selection of different battle field types"). Writes data/godlee/battlefields.json: for every region a
field to attack and one to defend, how the ground looks (LOOKS in src/army/looks.ts), who holds it, and a trick that
suits the ground. Run by tools/army/gen.py through armies.py.

A field is 32 x 20: Lee's side is at the top, theirs at the bottom. TYPES draw what lies between (rows 5 to 14) and give
the crossings; then the ends are dressed: a town wall or a camp above, a fort wall or a bandit camp below."""
import json, math, os, random

W, H = 32, 20
LEGEND = {".": "open", "T": "woods", "^": "hill", "~": "water", "=": "ford", ":": "road", "#": "wall", "g": "gate", "y": "yard"}
SOLID = "~#"


def fill(g, x0, y0, x1, y1, ch):
    for y in range(max(0, y0), min(H - 1, y1) + 1):
        for x in range(max(0, x0), min(W - 1, x1) + 1): g[y][x] = ch

def blob(g, cx, cy, rx, ry, ch, r, over=".^T:~="):
    cx += r.uniform(-2.4, 2.4); cy += r.uniform(-1, 1); rx *= r.uniform(.8, 1.3); ry *= r.uniform(.8, 1.25)  # no two regions quite alike
    p = r.uniform(0, 6)
    for y in range(H):
        for x in range(W):
            a = math.atan2(y + .5 - cy, x + .5 - cx); k = 1 + .18 * math.sin(3 * a + p)
            if ((x + .5 - cx) / (rx * k)) ** 2 + ((y + .5 - cy) / (ry * k)) ** 2 < 1 and g[y][x] in over: g[y][x] = ch

def road(g, pts, wide=2):
    """A track through the points; where it meets water it is a ford."""
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        for y in range(y0, y1 + 1):
            x = round(x0 + (x1 - x0) * (y - y0) / max(1, y1 - y0))
            for i in range(wide):
                if 0 <= x + i < W and g[y][x + i] not in "#gy": g[y][x + i] = "=" if g[y][x + i] in "~=" else ":"

def river(g, y, amp, r, wide=1):
    p = r.uniform(0, 6)
    for x in range(W):
        c = round(y + amp * math.sin(x * .33 + p))
        fill(g, x, c, x, c + wide - 1, "~")

# ---- the kinds of ground. Each returns the crossings theirs make for: [(x, y), ...]
def coast(g, r):  # sea down one side, a beach, gorse, one broken field wall
    for y in range(H): fill(g, 0, y, 3 + round(1.4 * math.sin(y * .6 + 1)), y, "~")
    blob(g, 25, 8, 4, 2.4, "T", r); blob(g, 9, 11, 2.6, 1.8, "^", r); fill(g, 6, 9, 13, 9, "#"); fill(g, 19, 9, 27, 9, "#"); fill(g, 14, 9, 14, 9, "g")
    road(g, [(16, 4), (15, 9), (17, 16)]); return [(16, 9), (29, 9)]

def downs(g, r):  # green hills and thick hedges with gates in them
    fill(g, 0, 7, 31, 7, "T"); fill(g, 4, 11, 31, 11, "T"); fill(g, 10, 7, 10, 11, "T"); fill(g, 22, 4, 22, 11, "T")
    for x, y in ((15, 7), (16, 7), (5, 7), (27, 7), (12, 11), (13, 11), (25, 11), (22, 9)): g[y][x] = "."
    blob(g, 5, 13, 3.6, 1.8, "^", r); blob(g, 27, 5.5, 3, 1.4, "^", r); road(g, [(15, 4), (15, 7), (12, 11), (15, 16)]); return [(12, 11), (25, 11)]

def terraces(g, r):  # stepped fields held up by stone walls, steps between them, cloud on both sides
    for y in range(3, 17): fill(g, 0, y, 1 + (y * 7 % 3 > 1), y, "~"); fill(g, 30 - (y * 5 % 3 > 1), y, 31, y, "~")
    for y, gaps in ((7, (8, 20)), (10, (14, 26)), (13, (6, 18))):
        fill(g, 3, y, 28, y, "#")
        for x in gaps: fill(g, x, y, x + 1, y, "g")
    blob(g, 24, 5, 2.5, 1.2, "T", r); blob(g, 5, 9, 1.8, 1, "T", r); return [(18, 13), (14, 10)]

def snowpass(g, r):  # a narrow way between mountains, a rockfall in the middle, pines
    for y in range(4, 17):
        a = round(6 + 2.4 * math.sin(y * .5)); fill(g, 0, y, a, y, "^"); fill(g, W - 1 - round(6 + 2.2 * math.cos(y * .55)), y, W - 1, y, "^"); fill(g, 0, y, a - 5, y, "#"); fill(g, 30, y, 31, y, "#")
    blob(g, 16, 9.5, 2.8, 1.7, "#", r, ".:"); blob(g, 11, 13, 1.8, 1.3, "T", r); blob(g, 22, 6.5, 1.8, 1.2, "T", r); return [(11, 9), (21, 9)]

def works(g, r):  # yards between workshops, a canal with two bridges
    for x0, y0, x1, y1 in ((3, 6, 7, 8), (11, 6, 13, 7), (19, 6, 21, 7), (25, 6, 28, 8), (4, 13, 8, 14), (13, 14, 15, 14), (23, 13, 27, 14)): fill(g, x0, y0, x1, y1, "#")
    fill(g, 0, 10, 31, 11, "~"); road(g, [(9, 4), (9, 16)]); road(g, [(22, 4), (22, 16)]); return [(9, 11), (22, 11)]

def slag(g, r):  # heaps of old slag with lanes winding between, a rusty pond
    for cx, cy, rx, ry in ((6, 7, 3.4, 1.9), (14, 8.4, 2.8, 1.5), (23, 6.6, 3.2, 1.6), (10, 12.4, 3.2, 1.6), (20, 12, 3.4, 1.7), (28, 11, 2.6, 2)): blob(g, cx, cy, rx, ry, "^", r)
    blob(g, 3, 12.5, 2, 1.5, "~", r); fill(g, 16, 5, 16, 6, "#"); fill(g, 25, 14, 27, 14, "#"); return [(15, 12), (25, 9)]

def tidal(g, r):  # creeks at low tide: water to wade, mangroves for cover
    river(g, 7, 1.1, r); river(g, 12, 1.2, r)
    for cx, cy in ((5, 9.6), (13, 9.8), (25, 9.4), (20, 5), (9, 14.4)): blob(g, cx, cy, 2.4, 1.2, "T", r)
    road(g, [(16, 4), (18, 9), (15, 16)]); road(g, [(6, 5), (7, 9), (5, 15)]); road(g, [(28, 5), (27, 9), (28, 15)]); return [(15, 12), (27, 12), (6, 12)]

def reef(g, r):  # sandbanks joined by shallows, with the hulls of old wrecks for walls
    fill(g, 0, 6, 31, 14, "~")
    for cx, cy, rx, ry in ((7, 8, 4.5, 1.7), (17, 9.6, 4.6, 2), (27, 8, 3.6, 1.8), (8, 13, 4.4, 1.5), (25, 13, 4.6, 1.6)): blob(g, cx, cy, rx, ry, ".", r, "~")
    road(g, [(7, 5), (7, 15)]); road(g, [(17, 5), (17, 15)]); road(g, [(26, 5), (26, 15)])
    for x0, y, x1 in ((10, 9, 13), (20, 11, 23)): fill(g, x0, y, x1, y, "="); fill(g, x0, y + 1, x1, y + 1, "=")
    fill(g, 14, 8, 15, 8, "#"); fill(g, 19, 10, 20, 10, "#"); return [(17, 13), (26, 11), (7, 11)]

def lava(g, r):  # black rock split by a river of lava, two cooled crossings
    river(g, 10, 1.6, r, 2); blob(g, 27, 6, 2.4, 1.3, "~", r); blob(g, 6, 14, 2.2, 1.1, "~", r)
    blob(g, 13, 6.5, 3, 1.3, "^", r); blob(g, 23, 14, 3.2, 1.3, "^", r); fill(g, 3, 7, 5, 7, "#"); road(g, [(10, 5), (9, 15)]); road(g, [(21, 5), (20, 15)]); return [(9, 10), (20, 10)]

def dunes(g, r):  # long dunes to fight over, a palm pool in the hollow
    for y, x0, x1 in ((6, 2, 13), (7, 15, 27), (10, 6, 18), (12, 20, 30), (14, 3, 12)):
        for x in range(x0, x1 + 1): c = round(y + .9 * math.sin(x * .45)); fill(g, x, c, x, c + 1, "^")
    blob(g, 23.5, 10, 1.7, .9, "~", r); blob(g, 20.6, 9.6, 1.2, 1, "T", r); blob(g, 26.6, 10.2, 1.2, .9, "T", r); return [(13, 13), (18, 9)]

def gardens(g, r):  # walled gardens and water channels, with little bridges
    fill(g, 0, 9, 31, 9, "~"); fill(g, 10, 5, 10, 14, "~"); fill(g, 21, 5, 21, 14, "~")
    for cx, cy in ((5, 6.5), (16, 12), (26.5, 12.4), (26, 6)): blob(g, cx, cy, 2.6, 1.2, "T", r)
    fill(g, 13, 6, 14, 6, "#"); fill(g, 17, 6, 18, 6, "#"); fill(g, 4, 12, 7, 12, "#")
    road(g, [(15, 4), (15, 16)]); road(g, [(4, 5), (4, 11)]); road(g, [(28, 5), (28, 15)])
    for y in (7, 12): fill(g, 10, y, 10, y, "="); fill(g, 21, y, 21, y, "=")
    return [(15, 9), (28, 9)]

def steppe(g, r):  # wide open, a ring of standing stones, hardly anywhere to hide: riders' country
    for x, y in ((13, 8), (16, 7), (19, 8), (20, 10), (18, 12), (14, 12), (12, 10)): g[y][x] = "#"
    blob(g, 4, 7, 2.4, 1.3, "T", r); blob(g, 28, 12.5, 2.2, 1.2, "T", r); blob(g, 26, 6, 4, 1.3, "^", r); blob(g, 6, 13.5, 4, 1.3, "^", r); return [(8, 10), (24, 10)]

def icefield(g, r):  # a frozen lake with cracks of black water between the floes
    river(g, 8, 1.3, r); river(g, 12, 1.0, r); fill(g, 15, 8, 15, 12, "~"); blob(g, 26, 10, 1.8, 1, "~", r)
    blob(g, 5, 6, 2.6, 1.1, "^", r); blob(g, 23, 14, 2.8, 1.1, "^", r); road(g, [(8, 5), (9, 15)]); road(g, [(21, 5), (20, 15)]); fill(g, 15, 10, 15, 10, "="); return [(9, 12), (20, 12)]

# what a trick does when its button is pressed in the battle (src/army/army.ts Power): how long, and in a few words
POWERS = {
    "blind": (12, "They can't see: no arrows, and they fight badly for a bit."), "scare": (5, "Every one of them jumps back in fright."),
    "slow": (14, "They slow right down and fight badly for a bit."), "charge": (10, "Your side runs faster and hits harder for a bit."),
    "cheer": (3, "Your side gets its courage back."),
}
power = lambda kind: dict(power=dict(kind=kind, secs=POWERS[kind][0], does=POWERS[kind][1]))

# id -> (draws it, trick: id, name, what happens, what Lee says, which power; what this ground does). True facts only.
TYPES = {
    "coast": (coast, ("tide", "Come in with the tide", "A sea mist rolls in with the tide, and Lee's side walks out of it. They only see him at the last moment.", "The Moon pulls the sea up the beach twice a day. We just need to be on time.", "blind"), "The wall has one gap. Whoever holds the gap is hard to shift."),
    "downs": (downs, ("hedges", "Creep along the hedges", "Everyone crawls behind the hedges and pops up shouting. It's very hard to be brave when a hedge shouts at you.", "Some hedges are older than castles. Good hedges. Prickly, though.", "charge"), "Hedges stop most arrows. Stay behind one until you're close."),
    "terraces": (terraces, ("echo", "Shout off the mountain", "Everyone shouts at the cliff together. The echo comes back sounding like a thousand people.", "Sound bounces off rock like a ball. We'll sound like loads.", "scare"), "Walls everywhere, with a few steps. Wait at the steps and catch them there."),
    "snowpass": (snowpass, ("snow", "White sheets", "Everyone wears a white sheet and walks out of the snow. Several people on the other side scream.", "Snow hares go white in winter so nobody spots them. Same trick.", "scare"), "Fallen rocks split the pass in two. Watch both sides."),
    "works": (works, ("steam", "Let off the steam", "Snooze opens a valve and hot fog rolls down the yards.", "Water makes about seventeen hundred times as much steam. That's loads of fog.", "slow"), "Two bridges over the canal. Hit them while they're crossing."),
    "slag": (slag, ("clatter", "Bang every bit of scrap", "Pots, pipes and an old bath are bashed all at once. The noise is horrible.", "Metal rings because it's stiff and springy. Hit it all.", "scare"), "Stand on the heaps. It's much harder to be knocked off high ground."),
    "tidal": (tidal, ("mud", "Boards for the mud", "Everyone straps on a board and slides over the mud. The others are up to their knees in it.", "A board spreads your weight out, so you don't sink.", "charge"), "Wading is slow and wobbly. Hit them while they're in the water."),
    "reef": (reef, ("lamp", "Ghost ship", "Lanterns are hung in the oldest wreck at night. The other side has a very bad evening.", "It's only lamps. But they don't know that.", "scare"), "Hit them in the shallows, and don't get caught there yourself."),
    "lava": (lava, ("shimmer", "Walk out of the shimmer", "Hot air makes everything wobble. Lee's side walks out of the wobble looking twice as many.", "Hot air bends light. That's why the ground looks wet when it isn't.", "blind"), "Only two ways over the lava. Choose which one to guard."),
    "dunes": (dunes, ("sun", "Put the sun behind us", "Lee waits until the sun is low behind his side. The others can't see a thing.", "The low sun's right in their eyes. Hats won't help.", "blind"), "Get to the top of the dunes first. High ground keeps you safe."),
    "gardens": (gardens, ("sluice", "Open the sluice gate", "Water floods the bottom path and everyone on it gets wet socks. Nobody fights well in wet socks.", "Water always finds the lowest place. That's them.", "slow"), "Water in between, and little bridges. Hit them on the bridges."),
    "steppe": (steppe, ("fires", "Light a hundred campfires", "Lee's side lights ten fires each. From far away it looks like an enormous army.", "They'll count the fires and times it by ten. Wrong, but scary.", "scare"), "Wide open: riders go where they like. Keep spears near your bows."),
    "icefield": (icefield, ("sing", "Let the ice boom", "At dusk the frozen lake booms and howls as it cools. Lee knows why. They don't.", "Ice shrinks when it gets colder, and it cracks. It sounds like a whale.", "slow"), "Black water between the ice. Whoever is crossing gets hurt more."),
}
# the same ground when Lee is the one attacking
GO = {
    "coast": "One gap in the wall. Send swords through it, or go right round the end.",
    "downs": "Hedges stop most arrows. Creep up behind one until you're close.",
    "terraces": "Walls everywhere, with a few steps. Go up more than one at once.",
    "snowpass": "Fallen rocks split the pass in two. Go round both sides.",
    "works": "Two bridges over the canal. Use both, and don't stop on them.",
    "slag": "Take the heaps first. It's much harder to be knocked off high ground.",
    "tidal": "Wading is slow and wobbly. Cross by the tracks, not in the middle of a fight.",
    "reef": "Get across the shallows quickly. Whoever stands in them gets hurt more.",
    "lava": "Only two ways over the lava. Line everyone up first, then cross together.",
    "dunes": "Get to the top of the dunes first. High ground keeps you safe.",
    "gardens": "Water in between, and little bridges. Get over them before they reach you.",
    "steppe": "Wide open: riders go where they like. Keep spears near your bows.",
    "icefield": "Black water between the ice. Get across before the fighting starts.",
}
# region -> (type, look, mirrored?, a wall or fort at its edge?). No two regions share a type, a look and a direction.
REGIONS = {
    "lighthouse": ("coast", "coast", 0, 1), "gull-point": ("coast", "cliff", 1, 0), "grey-harbour": ("coast", "harbour", 1, 1),
    "puddlebrook": ("downs", "meadow", 0, 1), "greyford": ("downs", "orchard", 1, 1), "bramble-downs": ("downs", "bramble", 1, 0),
    "cloudspire": ("terraces", "sky", 0, 1), "kite-meadow": ("terraces", "kite", 1, 0), "yak-pass": ("snowpass", "snow", 0, 0), "grey-watch": ("snowpass", "rock", 1, 1),
    "clanghammer": ("works", "cobble", 0, 1), "lower-works": ("works", "soot", 1, 1), "slag-hills": ("slag", "rust", 0, 0),
    "tidewhistle": ("tidal", "lagoon", 0, 1), "mangroves": ("tidal", "mangrove", 1, 0), "wreck-reef": ("reef", "reef", 0, 0),
    "emberglen": ("lava", "ember", 0, 1), "fire-terraces": ("terraces", "ember", 0, 0), "ash-fields": ("lava", "ash", 1, 0), "cinder-fort": ("lava", "cinder", 1, 1),
    "sunmarch": ("dunes", "sand", 0, 1), "red-dunes": ("dunes", "red", 1, 0), "dune-fort": ("dunes", "gold", 1, 1), "qanat-wells": ("gardens", "oasis", 0, 1),
    "frostmoor": ("steppe", "steppe", 0, 1), "wolf-steppe": ("steppe", "wolf", 1, 0), "ice-gorge": ("icefield", "ice", 0, 0), "ice-fort": ("icefield", "deepice", 1, 1),
}
# who holds bandit country: (name, kind)
BANDITS = {
    "gull-point": [("Wreckers", "foot"), ("The hook gang", "pike"), ("Lantern swingers", "bow"), ("More wreckers", "foot")],
    "bramble-downs": [("The Bramble Gang", "foot"), ("Barrel rollers", "foot"), ("Pony smugglers", "horse"), ("Turnip throwers", "bow")],
    "yak-pass": [("Snow bandits", "foot"), ("Snowball throwers", "bow"), ("Riders on stolen yaks", "horse"), ("The cold-nose gang", "foot")],
    "slag-hills": [("Scrap raiders", "foot"), ("Drainpipe pikes", "pike"), ("Bolt flingers", "bow"), ("The bath-tub crew", "foot")],
    "wreck-reef": [("Pirates", "foot"), ("Boat-hook pikes", "pike"), ("Coconut throwers", "bow"), ("The other pirates", "foot")],
    "ash-fields": [("Rude men in masks", "foot"), ("Pepper throwers", "bow"), ("Ruder men in masks", "foot"), ("Toasting forks", "pike")],
    "red-dunes": [("Sand raiders", "horse"), ("Dune archers", "bow"), ("The camel gang", "horse"), ("Tent-pole pikes", "pike")],
    "wolf-steppe": [("Wolf riders", "horse"), ("Howlers", "foot"), ("More wolf riders", "horse"), ("Steppe archers", "bow")],
}


def rows(rid, attack):
    typ, look, mir, edge = REGIONS[rid]; r = random.Random(rid); g = [["."] * W for _ in range(H)]
    cross = TYPES[typ][0](g, r)
    fill(g, 1, 0, W - 2, 1 if attack else 2, "y"); fill(g, 1, 2 if attack else 3, W - 2, 4, ".")
    if not attack and edge: fill(g, 0, 3, W - 1, 3, "#"); fill(g, 15, 3, 16, 3, "g"); fill(g, 6, 3, 6, 3, "g"); fill(g, 25, 3, 25, 3, "g")
    fill(g, 0, 15, W - 1, H - 1, ".")
    if attack and edge: fill(g, 0, 17, W - 1, 17, "#"); fill(g, 15, 17, 17, 17, "g"); fill(g, 5, 17, 5, 17, "g"); fill(g, 26, 17, 26, 17, "g"); fill(g, 0, 18, W - 1, H - 1, "y")
    elif attack: blob(g, 16, 18, 8, 2, "y", r)  # a bandit camp has no wall
    if typ in ("coast", "terraces"):  # sea or cloud runs the whole length
        side = lambda x, y: g[y].__setitem__(x, "~")
        for y in range(H):
            if typ == "coast":
                for x in range(3): side(x, y)
            else:
                side(0, y); side(W - 1, y)
    if mir: g = [q[::-1] for q in g]; cross = [(W - 1 - x, y) for x, y in cross]
    return g, cross


def reach(g, a):
    todo, seen = [a], {a}
    while todo:
        x, y = todo.pop()
        for p in ((x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)):
            if 0 <= p[0] < W and 0 <= p[1] < H and p not in seen and g[p[1]][p[0]] not in SOLID: seen.add(p); todo.append(p)
    return seen


FOE_AT = {"attack": [[10, 15.5], [16, 15.5], [22, 15.5], [12, 18.5], [20, 18.5]], "defend": [[13, 16], [18, 16], [15.5, 17.5], [10, 17.5], [23, 17.5]]}


def build(rid, ours):
    typ, look, mir, edge = REGIONS[rid]; out = {}
    for mode in ("attack", "defend"):
        g, cross = rows(rid, mode == "attack")
        for x, y in [c["at"] for c in ours] + FOE_AT[mode]:  # nobody starts in a wall or in the water
            if g[int(y)][int(x)] in SOLID: g[int(y)][int(x)] = "."
        ok = reach(g, (15, 1)); assert all((int(x), int(y)) in ok for x, y in [c["at"] for c in ours] + FOE_AT[mode]), (rid, mode, "someone is cut off", "\n" + "\n".join("".join(q) for q in g))
        cross = [min(ok, key=lambda p: (abs(p[0] - x) + abs(p[1] - y) - (.5 if g[p[1]][p[0]] in "=g" else 0), p)) for x, y in cross]  # the open tile (best a ford or a gap) nearest to it
        out[mode] = dict(terrain=["".join(q) for q in g], cross=[[x + .5, y + .5] for x, y in cross], at=FOE_AT[mode])
    i, name, text, says, kind = TYPES[typ][1]
    return dict(type=typ, look=look, tip=TYPES[typ][2], go=GO[typ], trick=dict(id=i, name=name, text=text, opinions={"hero": f'"{says}"'}, effect=power(kind)), bandits=[dict(name=n, kind=k) for n, k in BANDITS.get(rid, [])], **out)


def write(ours):
    d = {rid: build(rid, ours) for rid in REGIONS}
    same = {}
    for rid, f in d.items():
        k = f["look"] + "".join(f["attack"]["terrain"]); assert k not in same, (rid, "looks just like", same[k]); same[k] = rid
    p = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "data", "godlee", "battlefields.json")
    with open(p, "w") as f: json.dump(d, f, indent=1); f.write("\n")
    return d


if __name__ == "__main__":
    import armies  # writes the file; then show every field
    for rid, f in json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "data", "godlee", "battlefields.json"))).items(): print(rid, f["type"], f["look"]); print("\n".join(f["attack"]["terrain"]), "\n")
