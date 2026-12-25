"""God Lee's cities and towns: the shared kit (Mathew 2026-12-21: "Every town appears to be a one screen town... Where are
all the cities??"). One place is one content file; this file draws its maps, wires its doors, people, finds and quests, and
stops the build if anything can't be reached.

HOW TO ADD A CITY OR TOWN
  1. Write tools/godlee/city_<id>.py with one function, build(C). It is found by its name: there is nothing else to wire.
     city_cloudspire.py is the worked example. A city is about four districts of 48 x 34 tiles, a medium town one or two.
  2. C.place("clanghammer", "Clanghammer", land="clanghammer", region="clang")   land: whose music plays (src/ui/mapFog.ts
     SECTIONS ids); region: which walls the rooms get (collage.py). Call it first.
  3. For each district:  m = C.district("gl-ch-yards", "The Hammer Yards", 48, 34, start=(24, 3))   then draw on it:
       m.land(...)  m.rect(...)  m.put(...)          ground, by letter (LETTERS below)
       m.house("cloudspire/cut_house1|wall=f0c878", x, y, w, door=.69, room="bakery")   y is the row its door is in
       m.house(..., knock=["Nobody in."])            a door with no room behind it says something instead
       m.prop("made/crates", x, y, 2)   m.hang("made/washing:3", x, y, 5)   things that block, and things hung overhead
       C.district(..., stone=True)    mountain walls, stairs and trees;  fight=(x, y): the middle of open ground, to show behind critter fights
       m.exit([(x, y), ...], "gl-other", tx, ty, "down")    a way out (add the way back on the other map too)
     Pictures are named in cityart.py. Joining an existing map: C.patch("gl-clanghammer", {(x, y): "exit"}) then C.way(...).
  4. C.room("bakery", "The bakery", [plan rows], things=[("made/stove", 5, 1, 3, 3), ("made/rug:3a6a90", 1, 4, 4)]) for each
     room (letters as in interiors.py), C.person(...), C.find(...),
     C.board(...), C.wild(...), C.shop(...), C.quest(...), C.recruit(...), C.hat(...). Each says how below. FOLK
     lists its townsfolk's looks: {"cs-monk": dict(of="rc-lungten", hue=28), ...} (cityart.people).
     In people's lines, "text" is spoken by them, "*text" is narration, "L:text" is Lee, "C:text" is Charlee; a dict is a story step.
  5. python3 tools/godlee/part1.py                      writes the maps and the story, and checks the place is sound
     <venv>/python tools/godlee/cities.py people <id>   dresses its townsfolk (once, or when FOLK changes)
     <venv>/python tools/godlee/collage.py <map ids>    paints it (QC=<folder> also gets small pictures to look at)
     <venv>/python tools/godlee/cities.py join <id>     paints new paths and stairs onto a finished painting (the file's JOIN list);
                                                        a map marked "interim" in painted/index.json is just repainted with collage.py
     <venv>/python tools/godlee/cities.py rooms <id>    last: packs its rooms' pictures onto a few shared ones (the game's page may hold only
                                                        512 files). Run it again after repainting any room
     npx vitest run tests/unit/cities.test.ts           the same checks on what the game really loads
     CITY=<id> node tests/e2e/city.mjs                  walks it in a real browser (write its walk in city-<id>.mjs, like Cloudspire's)

Rules: every fact true; nothing hints at what comes later; family never fight; no two houses alike side by side; what
lies round the edge is what is really outside the place (fill="cloud" only for sky places, else "water", "sand"...).
A town on rock: C.district(..., fill="rock", drop="cliff", rise=1.6)  drop: which ground is a deep drop with cliff faces under the
land's edge (else "cloud"); rise: how high rock walls stand up behind the land. A city file may also have art(A), which adds its own
drawings to cityart.MADE (city_clanghammer.py).
"""
import glob, importlib, json, math, os, random, sys

HERE = os.path.dirname(os.path.abspath(__file__)); DATA = os.path.join(HERE, "..", "..", "data"); MAPS = os.path.join(DATA, "maps")
LETTERS = {"~": "cloud", "-": "water", ",": "grass", ".": "path", ":": "cobble", "_": "plank", "b": "bridge", "s": "steps", "e": "exit", "d": "door", "H": "roof", "h": "wall", "S": "stonewall",
           "c": "cliff", "R": "rock", "m": "flowers", "f": "fence", "p": "flag", "x": "crate", "T": "tree", "P": "pines", "L": "stall", "y": "hay", "F": "campfire", "%": "sand", "*": "snow", "i": "ice", "o": "cavefloor", "G": "gate", "O": "boiler", "w": "wetfloor"}
# drawn here as one thing, but another in the game: it lets Lee walk through "pines"
GAME = {"pines": "tree"}
KIND = {v: k for k, v in LETTERS.items()}
WALK = {"grass", "path", "cobble", "plank", "bridge", "steps", "exit", "door", "flowers", "flag", "sand", "snow", "ice", "cavefloor", "wetfloor"}  # src/world/map.ts: not solid


class District:
    """One map being drawn. Rows run down, x runs across; every tile is a letter from LETTERS."""
    def __init__(s, C, id, name, w, h, start, fill="cloud", music="town", px=72, grade=None, cliff=2.2, **art):
        s.C, s.id, s.name, s.w, s.h, s.start, s.music = C, id, name, w, h, start, music
        s.g = [[KIND[fill]] * w for _ in range(h)]; s.items, s.covered, s.doors, s.sideways = [], [], [], []
        s.art = dict(region=C.region, px=px, grade=grade or {}, cliff=cliff, **art)

    def put(s, x, y, c): assert 0 <= x < s.w and 0 <= y < s.h, (s.id, x, y); s.g[y][x] = c
    def rect(s, x0, y0, x1, y1, c):
        for y in range(y0, y1 + 1):
            for x in range(x0, x1 + 1): s.put(x, y, c)
    def dots(s, c, *at):
        for x, y in at: s.put(x, y, c)
    def land(s, x0, y0, x1, y1, c, wob=1.2, seed=1):
        """A piece of ground with a wandering edge and rounded corners."""
        r = random.Random(seed); a = [r.uniform(0, 6.3) for _ in range(4)]; cx, cy, rx, ry = (x0 + x1) / 2, (y0 + y1) / 2, (x1 - x0) / 2 + .6, (y1 - y0) / 2 + .6
        for y in range(y0, y1 + 1):
            for x in range(x0, x1 + 1):
                if abs((x - cx) / rx) ** 7 + abs((y - cy) / ry) ** 7 < 1 and x >= x0 + wob * (1 + math.sin(y * .7 + a[0])) / 2 and x <= x1 - wob * (1 + math.sin(y * .6 + a[1])) / 2 and y >= y0 + wob * (1 + math.sin(x * .5 + a[2])) / 2 and y <= y1 - wob * (1 + math.sin(x * .55 + a[3])) / 2: s.put(x, y, c)
    def wall(s, x0, y0, x1, y1):
        """A retaining wall, wherever there's ground to hold up."""
        for y in range(y0, y1 + 1):
            for x in range(x0, x1 + 1):
                if LETTERS[s.g[y][x]] in WALK: s.put(x, y, "S")
    def stairs(s, x0, y0, x1, y1, across=False):
        s.rect(x0, y0, x1, y1, "s")
        if across: s.sideways.append([x0, y0, x1, y1])

    def _cover(s, x0, y0, x1, y1, c):
        for y in range(y0, y1 + 1):
            for x in range(x0, x1 + 1):
                assert LETTERS[s.g[y][x]] in WALK - {"door", "exit"}, (s.id, "something is already at", x, y, LETTERS[s.g[y][x]]); s.put(x, y, c); s.covered.append([x, y])

    def house(s, pic, x, y, w, door=.5, deep=3, room=None, knock=None, flip=False, wide=1.05, dy=.12):
        """A building w tiles wide whose front row is y. door: where its door is painted, as a share of the width.
        deep: rows it blocks (collage.py warns if its picture is too short to cover them, which would feel like an invisible wall)."""
        if flip: pic += ("," if "|" in pic else "|") + "flip=1"; door = 1 - door
        s._cover(x, y - deep + 1, x + w - 1, y, "H"); dx = min(x + w - 1, max(x, int(x + w * door)))
        for i in range(w): s.put(x + i, y, "h")
        near = [i for i in s.items if i.get("house") and abs(i["y"] - y) < 4 and abs((i["x"] + i["w"] / 2) - (x + w / 2)) < (i["w"] + w) / 2 + 4]
        assert all(i["pic"].split(",flip")[0] != pic.split(",flip")[0] for i in near), (s.id, "two houses alike side by side", x, y)
        s.items.append(dict(pic=pic, x=round(x + w / 2 - w * wide / 2, 3), y=y, w=round(w * wide, 3), dy=dy, deep=deep, house=True))
        assert room or knock, (s.id, "a house needs a room or a knock", x, y); s.put(dx, y, "d"); s.doors.append((dx, y))
        if room: s.C.doors[room] = (s.id, dx, y)
        else: s.C.G["steps"].append({"map": s.id, "at": [dx, y], "do": s.C.lines(None, knock)})
        assert y + 1 < s.h and LETTERS[s.g[y + 1][dx]] in WALK, (s.id, "nothing to stand on at the door", dx, y); return dx, y

    def prop(s, pic, x, y, w, deep=1, solid=None, dy=.12, **more):
        """A thing standing on tiles x.. along row y (its foot). solid: how many tiles it blocks across (0: walk through it).
        when={"flag": ..., "not": ...}: only there while that holds (story.ts Cond); flat=True: lies on the ground."""
        n = max(1, round(w)) if solid is None else solid
        if n: s._cover(int(x), y - deep + 1, int(x) + n - 1, y, "L")
        s.items.append(dict(pic=pic, x=x, y=y, w=w, dy=dy, **more))
    def hang(s, pic, x, y, w, up=1.6):
        """Hung overhead across the way: people pass under it. y is the row it hangs over; up, how high."""
        s.items.append(dict(pic=pic, x=x, y=y, w=w, dy=-up, hang=True))

    def flat(s, pic, x, y, w):
        """Painted on the ground itself: rails, a pool of lamplight, a ladder down a rock face. People walk over it; it blocks nothing."""
        s.items.append(dict(pic=pic, x=x, y=y, w=w, dy=0, flat=True))

    def block(s, x, y, w=1, deep=1): s._cover(x, y - deep + 1, x + w - 1, y, "L")
    def swap(s, flag, x, y, w, before=None, after=None, dy=.12):
        """Shows what Lee has changed: a picture that's there until `flag` is set (before), and/or one that's there once it is (after). It blocks nothing: m.block() does."""
        for pic, f in ((before, "!" + flag), (after, flag)):
            if pic: s.art.setdefault("swaps", []).append(dict(pic=pic, x=x, y=y, w=w, dy=dy, flag=f))
    def sign(s, x, y, lines, pic="made/signpost"):
        """A signpost to read, one tile wide."""
        s.prop(pic, x - .2, y, 1.4, solid=0); s._cover(x, y, x, y, "L"); s.C.thing(f"sign-{s.id}", s.id, x, y, "A signpost", lines)

    def exit(s, at, to, tx, ty, face="down"):
        for x, y in at: s.put(x, y, "e"); s.C.way(s.id, x, y, to, tx, ty, face)

    def write(s):
        for x, y in s.doors:  # a wall drawn later, or a crate put there by tidy(), would leave a painted door that does nothing
            assert LETTERS[s.g[y][x]] == "door" and LETTERS[s.g[y + 1][x]] in WALK, (s.id, "a door is blocked", x, y, "by", LETTERS[s.g[y][x]], "/", LETTERS[s.g[y + 1][x]])
        rows = ["".join(r) for r in s.g]; used = sorted(set("".join(rows)))
        m = {"id": s.id, "name": s.name, "music": s.music, "legend": {c: GAME.get(LETTERS[c], LETTERS[c]) for c in used}, "rows": rows, "entities": [{"id": "start", "kind": "spawn", "x": s.start[0], "y": s.start[1]}]}
        with open(os.path.join(MAPS, s.id + ".json"), "w") as f: json.dump(m, f, indent=1); f.write("\n")
        s.art["drawn"] = [[x, y, LETTERS[c]] for y, r in enumerate(rows) for x, c in enumerate(r) if LETTERS[c] in GAME]  # what to paint there
        s.art.update(covered=s.covered, sideways=s.sideways, items=[{k: v for k, v in i.items() if k != "house"} for i in s.items])


COLD = ["Oh. It's you. We heard what you did.", "I've nothing to say to you today.", "You were our friend. That's the hard part.", "We're busy."]


class City:
    def __init__(C, G, id):
        C.G, C.id = G, id; C.faraway = set(); C.S, C.actors, C.steps, C.cast = (G[k] for k in ("S", "actors", "steps", "cast"))
        C.maps, C.rooms, C.roomart, C.doors, C.hats, C.quests, C.finds, C.folkids, C.froms, C.cold, C.extra = {}, {}, {}, {}, [], [], [], [], [], 0, {}; C.coldof, C.errands, C.guides = {}, {}, {}

    def place(C, id, name, land, region, cold=None): C.pid, C.name, C.landid, C.region, C.coldlines = id, name, land, region, cold or COLD
    def district(C, id, name, w=48, h=34, start=(1, 1), **kw): C.maps[id] = District(C, id, name, w, h, start, **kw); return C.maps[id]

    def lines(C, who, talk):
        say, n = C.G["say"], C.G["n"]; out = []
        for t in talk if isinstance(talk, list) else [talk]:
            if isinstance(t, dict): out.append(t)
            elif isinstance(t, list): out += C.lines(who, t)
            elif t.count("*") > 1: out += [st for i, bit in enumerate(t.split("*")) if bit.strip() for st in C.lines(who, ("*" if i % 2 else "") + bit.strip())]  # "Hmm. *He tries it.* Worse!": said, told, said
            elif t[0] == "*": out.append(n(t[1:]))
            elif t[:2] == "L:": out.append(say(C.G["LEE"], t[2:]))
            elif t[:2] == "C:": out.append(say(C.G["CHARLEE"], t[2:]))
            else: out.append(say(who, t) if who else n(t))
        return out

    def news(C, id, first=(), later=(), eve=(), won=()):
        """What a townsperson says about the grey ships before anything else, as the story goes on. Put it first in C.person's talk:
        first: from Lee's visit home (g30s); later: g40 to g70; eve: before the last battle (g100s); won: after it (g110)."""
        out, G = [], C.G
        for stages, talk in (([f"g{i}" for i in range(30, 40)], first), ([f"g{i}" for i in range(40, 73)], later), ([f"g{i}" for i in range(100, 108)], eve), (["g110"], won)):
            if talk: out.append(G["iff"]({"stage": stages}, C.lines(f"{C.pid}-{id}" if id else None, list(talk)), []))
        return out

    # ---------------- ways ----------------
    def way(C, m, x, y, to, tx, ty, face="down"): C.steps.append({"map": m, "at": [x, y], "do": [C.G["goto"](to, tx, ty, face)]})
    def patch(C, m, tiles):
        """Changes tiles of a map drawn elsewhere (maps.py): {(x, y): kind}. Repaint that map afterwards."""
        p = os.path.join(MAPS, m + ".json"); d = json.load(open(p)); rows = [list(r) for r in d["rows"]]
        for (x, y), kind in tiles.items():
            kind = GAME.get(kind, kind)
            c = next((k for k, v in d["legend"].items() if v == kind), None)
            if not c: c = next(k for k in KIND[kind] + "0123456789" if k not in d["legend"]); d["legend"][c] = kind
            rows[y][x] = c
        d["rows"] = ["".join(r) for r in rows]
        with open(p, "w") as f: json.dump(d, f, indent=1); f.write("\n")
        if m not in C.froms: C.froms.append(m)

    def dress(C, m, things, cover=(), **art):
        """Dresses a map drawn elsewhere (maps.py) like one of the city's own: things as in m.prop, (picture, x, y, width[, across[, deep]]), with
        "flat" or "hang" for across; cover: boxes (x0, y0, x1, y1) of solid tiles whose plain drawing one of the things replaces. Repaint it afterwards."""
        try: was = json.load(open(os.path.join(HERE, "city_art", C.pid + ".json"))).get(m, {}).get("was", [])
        except FileNotFoundError: was = []
        if was: C.patch(m, {(x, y): k for x, y, k in was})  # as it was before the last time this ran
        d = json.load(open(os.path.join(MAPS, m + ".json"))); was = []; solid, covered, items = {}, [[x, y] for x0, y0, x1, y1 in cover for y in range(y0, y1 + 1) for x in range(x0, x1 + 1)], []
        for pic, x, y, w, *n in things:
            items.append(dict(pic=pic, x=x, y=y, w=w, dy=-1.6 if n[:1] == ["hang"] else 0 if n[:1] == ["flat"] else .12, **({n[0]: True} if n and isinstance(n[0], str) else {})))
            for yy in range(y - (n[1] if len(n) > 1 else 1) + 1, y + 1) if n and not isinstance(n[0], str) else ():
                for xx in range(int(x), int(x) + n[0]):
                    assert d["legend"][d["rows"][yy][xx]] in WALK - {"door", "exit"}, (m, "something is already at", xx, yy); solid[xx, yy] = "stall"; covered.append([xx, yy]); was.append([xx, yy, d["legend"][d["rows"][yy][xx]]])
        if solid: C.patch(m, solid)
        full = {(a["x"], a["y"]) for a in C.actors if a["map"] == m}; assert not full & set(solid), (m, "a thing on top of somebody", full & set(solid))
        C.roomart[m] = dict(dict(region=C.region, px=72, grade={}, cliff=2.2, covered=covered, sideways=[], items=items, was=was), **art)
    def repaint(C, m, items, covered, grade=None, cliff=None):
        """Paints a map drawn elsewhere (maps.py) the way districts are painted: items as in District.items (pic, x, y, w, deep, hang...),
        covered: the tiles whose old house, wall or stall they replace. It changes the picture only, never what blocks the way."""
        C.extra[m] = dict(region=C.region, px=72, grade=grade or {}, cliff=cliff, covered=[list(c) for c in covered], sideways=[], items=[dict(dict(dy=.12), **i) for i in items])

    # ---------------- rooms ----------------
    def room(C, id, name, plan, region=None, rest=False, things=(), tables=None, walls=None, floor=None, swaps=()):
        """A room behind the door of m.house(room=id). Its people: C.person(id, "in:<room id>", x, y, ...), counted inside the walls.
        things: (picture, x, y, width) lies flat (a rug); (picture, x, y, width, across[, deep]) stands on, and blocks, that many
        tiles with its foot on row y. Counted inside the walls too, so a room is more than a floor with shelves.
        tables: what lies on its tables and counters, in turn ("mug", "pie", "cog", "book", "jar", "lamp", "cloth"...: cityart.table); without it they are plain.
        A flat thing with y -1 hangs on the back wall: made/window, made/thangka:<colour>, made/masks, made/lintel.
        walls: ("plaster" | "wood" | "tile" | "stone" | "plate" | "glass" | "brick", "rrggbb"); floor: "plank", "cavefloor", "sand"...; swaps: (flag, picture, x, y, width), there once
        the flag is set ("!flag": until it is)."""
        plan = [list(r) for r in plan]; items, covered, n = [], [], 0
        for y, row in enumerate(plan) if tables else ():
            for x, c in enumerate(row):  # beds, bales and crates worth looking at
                if c in "byx": items.append(dict(pic={"b": "made/bed:" + ("a8423a", "3a6a9a", "4a8a5a")[(x + y) % 3], "y": "made/hay", "x": f"made/box:{(x + y) % 3}"}[c], x=x + 1, y=y + 1, w=1, dy=.06)); covered.append([x + 1, y + 1])
            for kind, pic in (("t", "table"), ("s", "counter")):
                x = 0
                while x < len(row):
                    w = 0
                    while x + w < len(row) and row[x + w] == kind: w += 1
                    if w: items.append(dict(pic=f"made/{pic}{min(w, 3)}:" + "-".join(tables[(n + i) % len(tables)] for i in range(min(w, 3))), x=x + 1, y=y + 1, w=w, dy=.06)); covered += [[x + i + 1, y + 1] for i in range(w)]; n += w
                    x += w or 1
        for pic, x, y, w, *solid in things:
            items.append(dict(pic=pic, x=x + 1, y=y + 1, w=w, dy=.1, **({} if solid else {"flat": True})))
            for yy in range(y - (solid[1] if len(solid) > 1 else 1) + 1, y + 1) if solid else ():
                for xx in range(int(x), int(x) + solid[0]): assert plan[yy][xx] == "_", (id, "something is already at", xx, yy); plan[yy][xx] = "s"; covered.append([xx + 1, yy + 1])
        plan = ["".join(r) for r in plan]
        import interiors
        mid, ex, h = interiors.room(f"{C.pid}-{id}", name, region or C.region, plan, rest=rest); C.rooms[id] = (mid, ex, h, region or C.region)
        if items or walls or floor: C.roomart[mid] = dict(region=region or C.region, px=96, grade={}, covered=covered, items=items, inside=True, **({"walls": walls} if walls else {}), **({"floor": floor} if floor else {}),
                                 swaps=[dict(flag=f, pic=pic, x=x + 1, y=y + 1, w=w, dy=.1) for f, pic, x, y, w in swaps])

    def at(C, m, x, y): return (C.rooms[m[3:]][0], x + 1, y + 1) if m.startswith("in:") else (m, x, y)

    def toward(C, top, landing, ways):
        """The goal needle in the districts: ways {map: the tile that leads back to the old town (top)}, at every stage of the story whose goal is in the old town or, from the first
        such stage on, somewhere else: then the old town's needle points to its landing."""
        goals = C.G["goals"]; stages = sorted(goals, key=lambda k: int(k[1:]) if k[1:].isdigit() else -1); first = next(i for i, k in enumerate(stages) if top in goals[k])
        for k in stages[first:]:
            goals[k].setdefault(top, landing)
            for m, at in ways.items(): goals[k].setdefault(m, at)

    # ---------------- people and things ----------------
    def person(C, id, m, x, y, look, name, talk, when=None, warm=False):
        """Someone who lives here. warm: they never turn cold when Lee marches on this land (animals, small children)."""
        aid = f"{C.pid}-{id}"; C.cast[aid] = name; m, x, y = C.at(m, x, y); t = C.lines(aid, talk)
        if not warm: C.coldof[aid] = C.coldlines[C.cold % len(C.coldlines)]; C.cold += 1  # put round everything they say, quests and shops too, in write()
        a = C.G["actor"](aid, m, x, y, look, t, when, name); C.actors.append(a); C.folkids.append(aid); return a

    def tale(C, who, before, raid, later, last, end, rung=None):
        """What someone says as the main story goes on: before the grey ships come to the Clash, just after, once the lighthouse has its
        council (g36), when everyone is getting ready (g100), and once it is over (g104 on). For C.person(...): talk=C.tale("id", ...).
        rung: what they say, once, when Lee has put things right here (<place>.done); until then they stay as they were just after the raid."""
        iff = C.G["iff"]; st = lambda a, b: [f"g{i}" for i in range(a, b + 1)]; t = lambda x: C.lines(f"{C.pid}-{who}", x)
        return [iff({"stage": st(104, 110)}, t(end), [iff({"stage": st(100, 103)}, t(last), [iff({"flag": f"{C.pid}.done", "not": f"told.{C.pid}-{who}"}, [C.G["sett"](**{f"told.{C.pid}-{who}": True}), *t(rung)], [iff({"flag": f"{C.pid}.done"}, t(later), [iff({"flag": "glClashDone"}, t(raid), t(before))])]) if rung else iff({"stage": st(36, 99)}, t(later), [iff({"flag": "glClashDone"}, t(raid), t(before))])])])]
    def hush(C, flag, stay):
        """While flag is set (after a raid, say) the streets empty: everyone out of doors goes in, but for those in stay, {person id: what they say instead of their usual chat}.
        Call it before the quests are written, so that a quest still goes on as it should."""
        for a in C.actors:
            who = a["id"][len(C.pid) + 1:]
            if a["id"] not in C.folkids or a["map"] not in C.maps: continue
            if who not in stay: n = (a.get("when") or {}).get("not", []); a["when"] = {**(a.get("when") or {}), "not": [*(n if isinstance(n, list) else [n]), flag]}
            elif stay[who]:
                a["talk"] = [C.G["iff"]({"flag": flag}, C.lines(a["id"], stay[who]), a["talk"])]
    def afterwards(C, who, talk, flag=None):
        """What someone says, once, when Lee has put things right here (<place>.done, or another flag)."""
        a = next(a for a in C.actors if a["id"] == f"{C.pid}-{who}"); told = f"told.{a['id']}"
        a["talk"] = [C.G["iff"]({"flag": flag or f"{C.pid}.done", "not": told}, [C.G["sett"](**{told: True}), *C.lines(a["id"], talk)], a["talk"])]
    def thing(C, id, m, x, y, name, talk, look="glint", when=None):
        """Something to look at. Its sparkle fades once Lee has looked, so what he hasn't found yet stands out (exploreScene.ts)."""
        m, x, y = C.at(m, x, y); seen = [] if id.startswith("find-") else [C.G["sett"](**{f"seen.{C.pid}-{id}": True})]; a = C.G["actor"](f"{C.pid}-{id}", m, x, y, look, seen + C.lines(None, talk), when, name); C.actors.append(a); return a
    def far(C, *a, **k):
        """A thing Lee can see and never walk up to, like a boat out at sea."""
        C.faraway.add(C.thing(*a, **k)["id"])
    def board(C, id, m, x, y, notices, pic="made/board"):
        """A notice board two tiles wide; its notices are read one after another."""
        C.maps[m].prop(pic, x, y, 2); return C.thing(id, m, x, y, "Notice board", notices)

    def gives(C, gives):
        """Steps for a reward: a number is coin; "salve", "momo", "gl-feather"... an item; "hat.<id>" a hat."""
        out, got = [], []  # one message for the lot: a second would wipe out the first before anyone read it
        for g in gives if isinstance(gives, (list, tuple)) else [gives]:
            if isinstance(g, dict): out.append(g)  # a story step of its own, such as a place's done flag
            elif isinstance(g, int): out.append({"pay": -g, "then": []}); got.append(f"{g} coin")
            elif g.startswith("hat."): out.append(C.G["sett"](**{g: True})); got.append("a hat, " + next(h["name"] for h in C.hats if "hat." + h["id"] == g))
            else: out.append({"add": {f"have.{g}": 1}}); got.append(C.itemname(g))
        return out + ([C.G["toast"]("Found: " + " and ".join(got))] if got else [])
    def itemname(C, g):
        items = json.load(open(os.path.join(DATA, "gear", "items.json")))["items"]; f = json.load(open(os.path.join(DATA, "gear", "weapons.json")))["fittings"]
        return (items.get(g) or f[g])["name"]
    def find(C, id, m, x, y, text, gives, look="glint", name="Something glinting"):
        """Something hidden, found once."""
        flag = gives if isinstance(gives, str) and gives.startswith("hat.") else f"found.{C.pid}.{id}"
        C.thing(f"find-{id}", m, x, y, name, [*C.lines(None, text), C.G["sett"](**{flag: True}), *C.gives(gives)], look, {"not": flag}); C.finds.append(flag)
    def hat(C, id, name, where): C.hats.append(dict(id=id, name=name, **{"from": where}))

    def item(C, id, **kw):
        p = os.path.join(DATA, "gear", "items.json"); d = json.load(open(p)); d["items"][id] = dict(who="one", **kw)
        with open(p, "w") as f: json.dump(d, f, indent=2, ensure_ascii=False); f.write("\n")
    def charm(C, id, **kw):
        p = os.path.join(DATA, "gear", "weapons.json"); d = json.load(open(p)); d["fittings"][id] = kw
        with open(p, "w") as f: json.dump(d, f, indent=1, ensure_ascii=False); f.write("\n")
    def shop(C, id, who, name, note, wares, line):
        """Makes person `who` a trader. wares: [[item, price], ...]."""
        p = os.path.join(DATA, "towns", "shops.json"); d = json.load(open(p)); d["shops"][id] = dict(name=name, note=note, wares=wares)
        with open(p, "w") as f: json.dump(d, f, indent=1, ensure_ascii=False); f.write("\n")
        a = next(a for a in C.actors if a["id"] == f"{C.pid}-{who}"); o = C.G["opt"]
        a["talk"] = [C.G["choose"](line + " Buy something?", o("Look at what's for sale", [{"shop": id}]), o("Just chat", a["talk"]), o("Not now", []))]; a["trader"] = True

    def guide(C, ways, to):
        """Where the needle points on each of these maps when the story wants Lee on the map `to` (or beyond it): {map: (x, y) of the way there}."""
        C.guides[to] = ways
    def wild(C, m, backdrop, level, kinds, kit="gl-spar3", at=None):
        """Wild critters to befriend, rustling somewhere on this map (critters.py picks the spot, unless `at` does)."""
        import critters; critters.SPOTS.append((m, backdrop, level, kinds, kit)); critters.PIN.update({m: at} if at else {})

    # ---------------- quests ----------------
    def errand(C, id, name, where, steps):
        """A job given by somebody outside the city (written by hand, with the same quest.<id>.N and .end flags): listed on the Favours page."""
        C.errands[id] = dict(name=name, where=where, steps=steps, city=True)
    def recruit(C, id, name, role, row, skills, job, look, arch, short=None):
        """Someone who can join the lighthouse as a quest's reward (company.py's words for row, skills, job, arch)."""
        import company
        company.COMPANY[:] = [c for c in company.COMPANY if c["id"] != id] + [dict(id=id, name=name, role=role, row=row, skills=skills, job=job, look=look, join={"auto": {"flag": f"met.{id}"}})]
        company.ARCH[id] = arch; C.cast[id] = name

    def quest(C, id, name, giver, ask, steps, done, reward, after, yes="I'll help", recruit=None, join=None, join_later=None, needs=None, when=None, wait=()):
        """An adventure. giver: a C.person id. ask: their lines, then Lee says yes or no. done: when Lee comes back. after: from then on.
        steps, in order; each has todo="Find...", and is one of
          dict(at=(map, x, y), look=, name=, talk=[...])          someone or something that turns up there while it's wanted
          dict(who="person id", talk=[...])                       someone who lives here: they say this instead
          dict(parts=[step, step, ...])                           several of those, in any order
        an at= step may have chase=[((x, y), "what Lee sees"), ...]: they wait at each spot on that map in turn and bound off to the next as he gets close.
        a part may have left="the monastery": then Lee is told only what is still to do.
        flee=(x0, y0, x1, y1) on a first kind: it runs away from Lee inside that box, and has to be caught. play="crane", lost=[...]: after the talk Lee plays
        that game (exploreScene.minigame), and only winning it moves on; lost: what's said if he leaves it.
        any of them may have ask=(question, right, [wrong, wrong], right reply, wrong reply): only the right answer moves on.
        recruit: they join the lighthouse at the end (line `join`); before Lee has one, they say `join_later` and wait.
        needs: a story flag; until it is set the giver just chats.
        when: a condition for asking at all; until then they say `wait`."""
        G, S = C.G, C.S; iff, sett, toast, opt, choose = (G[k] for k in ("iff", "sett", "toast", "opt", "choose")); q = lambda k: f"quest.{id}.{k}"
        a = next(a for a in C.actors if a["id"] == f"{C.pid}-{giver}"); plain = a["talk"]; cid = a["id"]; gname = C.cast[cid]; gone = [f"recruited.{recruit}"] if recruit else []
        def asked(who, st, then):
            if "play" in st: return [{"minigame": st["play"]}, iff({"flag": "won." + st["play"]}, then, C.lines(who, st["lost"]))]
            if "ask" not in st: return then
            question, right, wrong, yes_, no_ = st["ask"]; os_ = [opt(right, C.lines(who, yes_) + then)] + [opt(w, C.lines(who, no_)) for w in wrong]; r = (len(right) + len(id)) % len(os_)
            return [choose(question, *(os_[r:] + os_[:r]))]
        joins = [G["say"](recruit, join), sett(**{f"met.{recruit}": True}), toast(f"{gname} joins the lighthouse! Choose your team there, or at an inn.")] if recruit else []
        finish = C.lines(cid, done) + [sett(**{q("end"): True})] + C.gives(reward) + ([iff({"flag": "chair.nan"}, joins, C.lines(cid, join_later))] if recruit else [])
        for k, st in enumerate(steps, 1):
            parts = st.get("parts", [st]); last = k == len(steps); nxt = f"Go back to {gname}." if last else steps[k]["todo"]
            onward = [sett(**{q(k + 1): True}), toast(nxt)]
            if last and st.get("who") == giver: onward = [sett(**{q(k + 1): True})] + finish  # the giver is right here: no need to ask twice
            for j, p in enumerate(parts):
                def togo(rest, more=()):  # what's left, whichever were done first
                    if not rest: return [toast((["", "One more to go: ", "Two more to go: ", "Three more to go: "][len(more)] if len(more) < 4 else "Still to go: ") + " and ".join(more) + ".")] if more else onward
                    return [iff({"flag": f"{q(k)}.{rest[0]}"}, togo(rest[1:], more), togo(rest[1:], (*more, parts[rest[0]]["left"])))]
                if len(parts) == 1: mine = onward
                elif all("left" in p_ for p_ in parts): mine = [sett(**{f"{q(k)}.{j}": True}), *togo([i for i in range(len(parts)) if i != j])]
                else:
                    def todo_left(j, i=0, names=()):  # says who, or what, is still to be found
                        if i == len(parts): return [toast("Good! Still to go: " + " and ".join(names) + ".")]
                        if i == j: return todo_left(j, i + 1, names)
                        p2 = parts[i]; nm = p2.get("name") or next(b["name"] for b in C.actors if b["id"] == f"{C.pid}-{p2['who']}").split(",")[0]
                        return [iff({"flag": f"{q(k)}.{i}"}, todo_left(j, i + 1, names), todo_left(j, i + 1, (*names, nm)))]
                    mine = [sett(**{f"{q(k)}.{j}": True}), iff({"flag": [f"{q(k)}.{i}" for i in range(len(parts))]}, onward, todo_left(j))]
                stop = [q(k + 1)] + ([f"{q(k)}.{j}"] if len(parts) > 1 else [])
                if "who" in p:
                    b = next(b for b in C.actors if b["id"] == f"{C.pid}-{p['who']}")
                    b["talk"] = [iff({"flag": q(k), "not": stop}, C.lines(b["id"], p["talk"]) + asked(b["id"], p, mine), b["talk"])]
                else:
                    run, prev = p.get("chase", ()), None
                    for i, ((cx, cy), seen) in enumerate(run):
                        go = [sett(**{f"{q(k)}.run{i + 1}": True}), {"sfx": "hop"}, toast(seen)]; now = {"flag": [q(k), *([f"{q(k)}.run{i}"] if i else [])], "not": [f"{q(k)}.run{i + 1}", *stop, f"recruited.{id}"]}
                        r_ = G["actor"](f"q-{id}-{k}run{i}-find", p["at"][0], cx, cy, p["look"], go, now, p.get("name", "Look here")); C.cast[r_["id"]] = p.get("name", "Someone"); r_.update({"from": prev} if prev else {}); C.actors.append(r_); prev = [cx, cy]
                        G["zones"].append({"map": p["at"][0], "area": [cx - 1, cy - 1, cx + 1, cy + 1], "when": now, "do": go})
                    m, x, y = C.at(*p["at"]); aid = f"q-{id}-{k}{'abcdef'[j] if len(parts) > 1 else ''}-find"; C.cast[aid] = p.get("name", "Someone"); speaks = aid if p.get("look", "glint") != "glint" else None
                    C.actors.append(G["actor"](aid, m, x, y, p.get("look", "glint"), C.lines(speaks, p["talk"]) + asked(speaks, p, mine), {"flag": [q(k), *([f"{q(k)}.run{len(run)}"] if run else [])], "not": stop + [f"recruited.{id}"]}, p.get("name", "Look here")))
                    if prev: C.actors[-1]["from"] = prev
                    if "flee" in p: C.actors[-1]["flee"] = list(p["flee"])
        end = [iff({"flag": "chair.nan"}, joins, C.lines(cid, after))] if recruit else C.lines(cid, after)
        busy = [toast(steps[-1]["todo"])]  # the newest step outermost, or the reminder would always be the first one
        for k in range(1, len(steps) + 1): busy = [iff({"flag": q(k)}, a["talk"] if any(p.get("who") == giver for p in steps[k - 1].get("parts", [steps[k - 1]])) else [choose(steps[k - 1]["todo"], opt("I'm on it", []), opt("Just chat", a["talk"]))], busy)]
        start = C.lines(cid, ask) + [choose("Help?", opt(yes, [sett(**{q(1): True}), toast(steps[0]["todo"])]), opt("Not now", []))]
        if when: start = [iff(when, start, C.lines(cid, list(wait)))]
        a["talk"] = [iff({"flag": q("end")}, end, [iff({"flag": q(len(steps) + 1)}, finish, [iff({"flag": q(1)}, busy, start)])])]
        if needs: a["talk"] = [iff({"flag": needs}, a["talk"], plain)]
        if recruit: a["when"] = {**a.get("when", {}), "not": gone + [f"met.{recruit}"]}
        C.quests.append(dict(id=id, name=name, giver=a["id"], steps=[s["todo"] for s in steps], **({"needs": needs} if needs else {}))); C.where = getattr(C, "where", {}); C.where[id] = (gname, a["map"])

    # ---------------- the end ----------------
    def write(C):
        G = C.G; assert set(C.doors) == set(C.rooms), (C.pid, "doors without rooms, or rooms without doors", set(C.doors) ^ set(C.rooms))
        for a in C.actors:  # after Lee has marched on this land: nobody trades, jokes or asks favours (warm ones apart)
            if a["id"] in C.coldof: a["talk"] = [G["iff"]({"flag": f"kd.broken.{C.landid}"}, [G["say"](a["id"], C.coldof[a["id"]])], a["talk"])]
        for m in C.maps.values(): C.tidy(m); m.write()
        for rid, (mid, ex, h, _r) in C.rooms.items():
            dm, dx, dy = C.doors[rid]; C.way(dm, dx, dy, mid, ex, h - 2, "up"); C.way(mid, ex, h - 1, dm, dx, dy + 1, "down")
        p = os.path.join(HERE, "interiors.json"); d = json.load(open(p)); d.update({mid: r for mid, _e, _h, r in C.rooms.values()})
        with open(p, "w") as f: json.dump(d, f, indent=1)
        with open(os.path.join(HERE, "city_art", C.pid + ".json"), "w") as f: json.dump({**{m.id: m.art for m in C.maps.values()}, **C.roomart, **C.extra}, f); f.write("\n")
        C.check()
        meta = dict(id=C.pid, name=C.name, land=C.landid, maps=list(C.maps), rooms=[r[0] for r in C.rooms.values()], hats=C.hats, quests=C.quests, finds=C.finds, people=C.folkids, faraway=sorted(C.faraway), **{"from": C.froms})
        with open(os.path.join(DATA, "godlee", "cities", C.pid + ".json"), "w") as f: json.dump(meta, f, indent=1, ensure_ascii=False); f.write("\n")

    def tidy(C, m):
        """Odd corners nobody can reach (three tiles at most) get a crate; anything bigger is a mistake that check() reports."""
        full = {(a["x"], a["y"]) for a in C.actors if a["map"] == m.id}; ok = {(x, y) for y in range(m.h) for x in range(m.w) if LETTERS[m.g[y][x]] in WALK and (x, y) not in full}
        while ok:
            part, todo = set(), [min(ok)]
            while todo:
                x, y = todo.pop()
                if (x, y) in ok and (x, y) not in part: part.add((x, y)); todo += [(x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)]
            ok -= part
            if len(part) <= 3:
                for x, y in part: m.put(x, y, "x"); m.covered.append([x, y]); m.items.append(dict(pic=f"made/box:{(x + y) % 3}", x=x, y=y, w=1, dy=.08))

    def check(C):
        """Every tile someone could stand on, every door, person and find can be walked to, with everybody standing in their place."""
        maps = {m.id: [[LETTERS[c] for c in r] for r in m.g] for m in C.maps.values()}
        for mid, *_ in C.rooms.values(): d = json.load(open(os.path.join(MAPS, mid + ".json"))); maps[mid] = [[d["legend"][c] for c in r] for r in d["rows"]]
        for mid, g in maps.items():
            here = [a for a in C.actors if a["map"] == mid]; full = {(a["x"], a["y"]) for a in here}; live = [(a["x"], a["y"]) for a in here if not a["id"].startswith("q-") and "found" not in str(a.get("when"))]; assert len(live) == len(set(live)), (mid, "two at one spot", sorted(live))
            for st in C.steps:
                g_ = next((d["goto"] for d in st["do"] if "goto" in d), None)
                if g_ and g_["map"] == mid: assert (g_["x"], g_["y"]) not in full and g[g_["y"]][g_["x"]] in WALK, (mid, "somebody or something is where Lee arrives", g_)
            for a in here: assert a["id"] not in C.folkids or g[a["y"]][a["x"]] in WALK, (mid, a["id"], "is standing inside something", a["x"], a["y"], g[a["y"]][a["x"]])
            ok = lambda x, y: 0 <= y < len(g) and 0 <= x < len(g[0]) and g[y][x] in WALK
            todo = [(x, y) for y in range(len(g)) for x in range(len(g[0])) if g[y][x] == "exit"][:1]; seen = set(); assert todo, (mid, "no way in")
            while todo:
                x, y = todo.pop()
                if (x, y) in seen or not ok(x, y) or (x, y) in full: continue
                seen.add((x, y)); todo += [(x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)]
            cut = [(x, y) for y in range(len(g)) for x in range(len(g[0])) if ok(x, y) and (x, y) not in seen and (x, y) not in full]
            assert not cut or (mid not in C.maps and len(cut) < 3), f"{mid}: can't walk to {cut[:12]}\n" + C.show(mid, cut)
            for a in here: assert a["id"] in C.faraway or any((a["x"] + dx, a["y"] + dy) in seen for dx, dy in ((0, 1), (1, 0), (-1, 0), (0, -1))), f"{mid}: can't get to {a['id']} at {a['x']},{a['y']}\n" + C.show(mid, [])
    def show(C, mid, cut):
        if mid not in C.maps: return ""
        g = [r[:] for r in C.maps[mid].g]
        for a in C.actors:
            if a["map"] == mid: g[a["y"]][a["x"]] = "@"
        for x, y in cut: g[y][x] = "!"
        return "   " + "".join(str(x % 10) for x in range(len(g[0]))) + "\n" + "\n".join(f"{y:2d} " + "".join(r) for y, r in enumerate(g))


DONE = []
def add(G):
    """Called from part1.py after interiors: builds every city_*.py."""
    for p in sorted(glob.glob(os.path.join(HERE, "city_*.py"))):
        C = City(G, os.path.basename(p)[5:-3]); importlib.import_module(os.path.basename(p)[:-3]).build(C); C.write(); DONE.append(C)
        print(f"{C.name}: {len(C.maps)} districts, {sum(len(m.doors) for m in C.maps.values())} buildings, {len(C.rooms)} rooms, {len(C.folkids)} people, {len(C.finds)} finds, {len(C.quests)} quests, {len(C.hats)} hats")


def finish(G):
    """Called from part1.py after quests: lists the cities' quests on the notebook's Favours page."""
    p = os.path.join(DATA, "godlee", "favours.json"); d = json.load(open(p))
    for C in DONE:
        for to, ways in C.guides.items():
            for at in G["goals"].values():
                if to in at: [at.setdefault(m, list(xy)) for m, xy in [*ways.items(), *((r[0], (r[1], r[2] - 1)) for r in C.rooms.values())]]  # in a room, the door
        for q in C.quests: who, m = C.where[q["id"]]; m = next((C.doors[r][0] for r, v in C.rooms.items() if v[0] == m), m); d[q["id"]] = dict(name=who, where=json.load(open(os.path.join(MAPS, m + ".json")))["name"], steps=q["steps"], city=True)
        d.update(C.errands)
    with open(p, "w") as f: json.dump(d, f, indent=1); f.write("\n")


if __name__ == "__main__" and sys.argv[1:2] == ["join"]:
    import cityart, advart  # advart: the adventure places' own pictures
    for name in sys.argv[2:]: [cityart.join(**j) for j in importlib.import_module(next(p for p in ("city_", "adv_") if os.path.exists(os.path.join(HERE, p + name + ".py"))) + name).JOIN]
def pack_rooms(name, per=7):
    """Moves a place's rooms from a picture each onto shared ones, `per` rooms to a picture, without the dark round them."""
    import shutil, cityart
    from PIL import Image
    P = os.path.join(HERE, "..", "..", "public-godlee", "painted"); idx = json.load(open(f"{P}/index.json")); rooms = json.load(open(os.path.join(DATA, "godlee", "cities", name + ".json")))["rooms"]; D = f"in-{name}-rooms/"; ims, info = {}, {}
    for mid in rooms:
        e = idx[mid]; q = Image.open(f"{P}/{e['dir']}{e['ground']}").convert("RGB")
        if "piece" in e: (x, y, w, h), at, size = e["piece"]["r"], e["piece"]["at"], e["piece"]["size"]; q = q.crop((x, y, x + w, y + h))
        else: size = list(q.size); k = q.width // (e["space"][0] + 2 * e["apron"]); a = e["apron"] * k; at = [a, a - k]; q = q.crop((a, a - k, q.width - a, q.height - a))  # the map, and the back wall's top row
        ims[mid], info[mid] = q, (at, size)
    os.makedirs(P + "/" + D, exist_ok=True); [os.remove(f) for f in glob.glob(f"{P}/{D}*.webp")]
    for i in range(0, len(rooms), per):
        sheet, at = cityart.pack({m: ims[m].convert("RGBA") for m in rooms[i:i + per]}, 2700); f = f"rooms{i // per}.webp"; sheet.convert("RGB").save(f"{P}/{D}{f}", quality=82, method=4); print(f, sheet.size, os.path.getsize(f"{P}/{D}{f}") // 1024, "KB")
        for m, r in at.items():
            old = idx[m]["dir"]; idx[m] = {**{k: v for k, v in idx[m].items() if k not in ("dir", "ground", "piece")}, "dir": D, "ground": f, "piece": dict(r=r, at=info[m][0], size=info[m][1])}
            if old != D: shutil.rmtree(f"{P}/{old}")
    with open(f"{P}/index.json", "w") as f: json.dump(idx, f, indent=1)


if __name__ == "__main__" and sys.argv[1:2] == ["rooms"]: [pack_rooms(n) for n in sys.argv[2:]]
if __name__ == "__main__" and sys.argv[1:2] == ["hidden"]:
    # who and what can't be seen for the building in front of them, in the finished paintings (people under 60% in view, things under 40%)
    from PIL import Image; import numpy as np
    P = os.path.join(HERE, "..", "..", "public-godlee", "painted"); idx = json.load(open(P + "/index.json")); acts = json.load(open(os.path.join(DATA, "godlee", "story.json")))["actors"]
    for m in sys.argv[2:]:
        e = idx[m]; K = 32; W, H = (int(v * K) for v in e["space"]); sheet = Image.open(f"{P}/{e['dir']}{e['sheet']}").convert("RGBA"); fr = []
        for f in e["fronts"]: x, y, w, h = f["r"]; k = f["k"] * K; q = np.asarray(sheet.crop((x, y, x + w, y + h)).resize((max(1, int(w * k)), max(1, int(h * k)))))[..., 3] > 128; fr.append((f["base"], int(f["x"] * K), int(f["y"] * K), q))
        for a in acts:
            if a["map"] != m: continue
            fig = idx["_people"]["figs"].get(a["look"]); tall = fig["h"] if fig else .8; foot = a["y"] + 1; box = (int((a["x"] + .2) * K), int((foot - tall) * K), int((a["x"] + .8) * K), int(foot * K)); seen = np.ones((H + 400, W + 400), bool)
            for base, x, y, q in fr:
                if base > foot - .15: x0, y0 = max(0, x), max(0, y); q = q[y0 - y:, x0 - x:]; seen[y0:y0 + q.shape[0], x0:x0 + q.shape[1]] &= ~q[: seen.shape[0] - y0, : seen.shape[1] - x0]
            v = seen[max(0, box[1]):box[3], box[0]:box[2]].mean()
            if v < (.6 if fig else .4): print(f"{m}: {a['id']} at {a['x']},{a['y']} is {round(100 - v * 100)}% hidden")
if __name__ == "__main__" and sys.argv[1:2] == ["people"]:
    import cityart, advart  # noqa: F401  (advart draws the adventure places' creatures)
    for name in sys.argv[2:]: folk = importlib.import_module(next(p for p in ("city_", "adv_") if os.path.exists(os.path.join(HERE, p + name + ".py"))) + name).FOLK; cityart.people(folk, name, tall=330); print(name, len(folk), "figures")
