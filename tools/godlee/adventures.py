"""God Lee's adventure places: the shared kit (Mathew 2026-12-22: "for Lee to have fun adventures, there should be
interesting places to go, like adventures in caves or different types of places"). One place is one content file; this file
draws its maps, wires its puzzles, fights, helpers and treasure. It builds on the city kit (cities.py: people, finds, hats,
quests, shops, recruits all work here too), and the game side is src/world/adventure.ts.

HOW TO ADD AN ADVENTURE PLACE
  1. Write tools/godlee/adv_<id>.py with one function, build(A). It is found by its name. adv_gurgle.py (sea caves under
     Puddlebrook) is the worked example: six maps, one puzzle idea (the tide) that is taught, twisted and then combined.
  2. A.place("gurgle", "The Gurgles", land="puddlebrook", region="puddle", music="gl-mystery")
  3. For each area:  m = A.cave("gl-gg-lake", "The Sleeping Lake", 50, 34, start=(6, 31), dark=.7, lamp=5, face="8a7c94", top="4a4456")
     It starts as solid rock. Carve it:
       m.room(cx, cy, rx, ry)      m.tunnel([(x, y), (x, y)...], 2)      m.fill(x0, y0, x1, y1, "o")   letters: cities.LETTERS
       m.flood(1, room/box...)     floor the water covers once the level is 1 or more (2: only when it is 2)
       m.ledge(2, box...)          rock too high to climb unless the level is 2 or more (reach it by raft or boat)
       m.raft(x, y, 3)             a raft that is a bridge at level 2, and stuck on the bottom below that
       m.stones((x, y), ...)       stepping stones across a flood of 1: under water again at 2
       m.ice(room/box...)          ice: Lee slides across it till something solid (m.prop) or rough (any other floor) stops him
       m.pool("x.warm", box...)    ice that is open water while the flag is set       m.pillar("x.warm", (x, y)...)   a pillar of
                                   ice that melts away while it is set. A.vent("v1", m, x, y, "x.warm") turns the air warm or cold.
                                   A pushed block (A.shoved) shoots off across ice too. Every room is tried by the unit test.
     dark: 0..1; lamp: how many tiles round Lee are lit. m.light(x, y, r, colour="ffb45a", when=cond) lights a spot.
     OUTDOORS (most places: Mathew, 22 December, "try to think of different vibrant places"):
         m = A.outside("gl-xx-tops", "The Tops", 48, 34, start=(3, 30), style="high")
     styles: beach lagoon meadow forest high snowhigh snow desert red (OUTDOORS below). It is always bright day, and every colour can be
     changed: face="c8785a" (the cliffs), turf="grass" (what is on top of them), grade={"grass": ((r, g, b), .5, 1.05)} (tint, how much, how bright),
     m.look["turfgrade"] = [[r, g, b], .85, 1.0] (the same, for the clifftops),
     leaves="e88a3c d8502c f0b840" (the woods: autumn).
     meadow and forest start as solid trees and lagoon as solid sea: carve them just as a cave is carved, with c="," for grass or "%" for sand.
     high and snowhigh start as sky: put land on it and the cliffs fall away into cloud on every side, which is the view.
     Give each map a different style or colour, and one sight worth stopping for. Darkness is a short puzzle, never a whole map.
     outdoors: dark=None, open=True; cap="9cc4ff": the high ground is snow (colour top=, cap= the tint of its hollows).
     m.scatter(pics, n, seed) dresses that high ground: [(picture, width), ...], wherever nobody walks.
  4. The level itself is one number in a flag (A.level("gg.tide", ["low", "half", "high"])). Water by default; look="lava" or "sand"
     (src/world/adventure.ts LOOKS) makes the same puzzle out of something else.
       A.wheel("w1", m, x, y, [0, 2], watch=(x, y))   something Lee turns to change it: with two settings it flips, with three he
                                         chooses. watch: the camera goes there the first time, to show what it did
     More than one thing at once (streams of lava, mirrors): give each its own flag.
       m.lava(m.fill(...), when)  m.stream(m.fill(...), when)   lava or running water over those tiles while `when` holds
       A.dial("d1", m, x, y, "uk.w2", ["shut", "the west", "the east"], after={1: [...]}, locked=({"flag": "uk.s2"}, ["..."]))
  5. Other things to do:
       A.gate(m, x, y, 2, key="gg.key", need="...")    a gate; key: the flag that lets Lee unlock it, or shut=cond
       A.shoved("crate", m, x, y, look, onto=(x, y), then=[...], hint="...")   a block to push onto a plate; walk away and it goes back
       A.lamps("moons", m, [(x, y, "1"), ...], then=[...], wrong=[...])        lamps lit in the right order
       A.boat("boat", m, look, (x, y), (lee x, lee y), (x, y), (lee x, lee y), when=cond)   rides between two landings
       A.drop(m, [(x, y)...], (x, y), "...")       a ledge to hop down, one way       A.climb(...) the same with a question
       A.crumble(m, [(x, y)...])                    planks over water, each falling once Lee has moved on
       A.loose(m, x, y, 2, "...")                   loose stones across a hidden way, until Lee looks closer
       A.chase(m, sources, when, fail, secs, wait)  water that comes down the passages after him
       m.wind(x0, y0, x1, y1, "up", when, wall=True)   wind you can see, along a lane; wall: too strong to walk into
       A.lever("a", m, x, y, "x.flag", pics=(off, on), after=[...])   flips a flag, back and forth (a shutter, a vane)
       A.glide(m, [(x, y)...], (dx, dy), when)      with the wind behind him, Lee sails from these tiles over a gap
       A.bounce(m, x, y, (to x, to y), "b1")        a mushroom, or a geyser (pic="made/geyser", when=cond), that throws him up and over
       A.chute(m, [(x, y)...], (to x, to y))        a slope he slides down: leaves, snow, a wet root. One way
       m.slippery(m.fill(...))                      ice or wet leaves he slides over until something stops him; stand rocks on it
       *A.ride([(x, y), ...], "<actor id>")         steps: a cart runs along a track with him in it (solo=True: without him)
       A.ladder("l", m, (x, y), (to x, to y), "Climb down?")    the way back, always there
       sunbeams, mirrors, coloured glass, prisms and sun-locks: see advbeams.py
       A.look(x, y)                                 in a script: the camera goes there and stays while they talk. Show him everything the words describe
       A.tunes[map id] = "gl-puddlebrook"           a map with a tune of its own
       dial() waits for the camera by itself: after={1: [A.look(x, y, .9), ...]} and the change happens once it is there
       A.rest(m, x, y)   a camp fire: everyone well again, game saved       A.fight(...)   a battle, easier early, harder late
       A.aim(m, cond, "What to do next", (x, y))    the goal line and needle: the FIRST whose condition holds. The hint within reach.
     Any of the city kit: A.person, A.thing, A.find, A.hat, A.charm, A.recruit...   m.prop(..., when=cond) is there only then.
  6. A.goal(flag)  says when the place is finished. tests/unit/adventures.test.ts then plays every order of doing things and
     proves that from wherever Lee can get to, he can still finish and still walk out. Never rely on "he wouldn't do that".
     A.opens = "g35"  if it can't be reached before a stage of the story: the test starts there, and checks it is shut until then.
  7. python3 tools/godlee/part1.py; <venv>/python tools/godlee/cities.py people <id> adv; <venv>/python tools/godlee/collage.py <map ids>;
     npx vitest run tests/unit/adventures.test.ts; tests/e2e/adventure.mjs (a real browser, real key presses).

     The test takes a few seconds and prints the exact steps that trap him, room by room, with where he is standing and the level.
     It ends "2566 of the whole place": keep that under about 20,000 (it stops at 60,000). To see a map as letters:  print(m.show())

     NEW CREATURES (people are always existing figures in other clothes: Mathew, 22 December). Make a stand-in now: advart.py shows how to turn a painting already in the repo into somebody new
     (lampcrab, clonk, sealpup, plunge), and FOLK takes made="<name>". For a proper painting, push docs/pictures-wanted-<branch>.md
     on your branch: for each, its id, what it is, map figure, battle figure or both, height, and which way it faces. A painter on
     Mathew's Mac works through these until 10:00 on 22 December. Finished pictures arrive on origin/cloud/pictures, listed in
     docs/pictures-done.md: fetch and merge that branch every so often. Never wait for it.

  8. Traps for the next builder:
       - Lee can use things one tile away, so a prize on a ledge goes at least one tile in from its edge, or he takes it from below.
       - m.shroud(x0, y0, x1, y1, until={"flag": "..."}) is thick dark that lifts. It only hides: put a gate where he mustn't go.
       - things only ever seen from a distance (a pup behind bars) go in A.goal(..., apart=["pup"]).
       - pushed blocks and fallen planks (A.crumble) are put right each time Lee comes in. Give every push room at least three
         tiles of clear floor each way, and never make a pushed block the only thing between Lee and the way out.
       - the game's page may hold 512 files; each map adds two. Five or six maps to a place, not more.
       - flood first, then stones/ledge/raft on top of it. dry ground drawn later over a flooded tile dries it; a prop doesn't.
       - somebody or something standing on a raft, a stepping stone or a one-tile passage blocks it. Keep them off the route.
       - every wheel that can cut off a bank needs a second wheel on the far side, or Lee is shut out by his own tide.
       - a wheel must stand on dry floor. If water does rise under Lee, the game puts him on the nearest dry tile.
       - a gate across a passage going left to right is w=1, deep=2, pic="made/gateside"; up and down it is w=2, "made/gate".
       - A.aim: the first that holds wins, so write them in story order, each with "not": the thing it asks for.
       - maps/lists that vary only for fun (a friend, a joke) go in A.goal(..., quiet=[...]) or the test tries everything twice.
       - Painting a cave needs only this repo (advart.py draws everything; collage.py copies ground from public-godlee/painted).
         Only cityart.cut() pictures and FOLK src= paintings live outside it, in god-lee-private on the Mac.

THE STORY. Read docs/story-thread.md first. Every place answers its four questions, and writes the answers in docs/threads/<id>.md: who Lee
already knows sends him, and why this week; the one plain thing Lee says about somebody nobody came back for; their promise to come if a
lamp is ever lit for them; and its done flag, which the story writer (cloud/story) uses at the Spire. Three people or creatures notice what
the grey ships have changed, with lines that move on: A.as_it_goes(who, ("g12", [...]), ("g32", [...]), ("g72", [...]), ("g108", [...])).

Rules: every fact true; exciting, never frightening; no joke in a serious moment; each new thing says what to press the first
time; 4 to 6 fights with room to breathe; a rest spot; a quick way out at the end; family never fight.
"""
import glob, importlib, json, math, os, random

import cities
from cities import City, District, DATA, HERE, LETTERS, MAPS, WALK

WALK.add("ice")
cond = lambda *cs: {k: v for c in cs if c for k, v in c.items()}


# Places in the open air, for A.outside(style=...). fill: what the whole map starts as; turf: what grows on top of the cliffs.
OUTDOORS = dict(
    beach=dict(fill="rock", turf="grass", face="b09a80", bed="9ab0a0", tall=2.0), lagoon=dict(fill="water", turf="sand", face="d8c098", bed="8fd0c4", tall=1.4),
    meadow=dict(fill="tree", leaves="4e8c3c 5fa044 76ac48 8cb850", turf="grass", face="9a8a6a", bed="86a078", tall=1.4), forest=dict(fill="pines", leaves="3c7a48 4a8c50 5a9a56 34704c", turf="grass", face="8a7458", bed="7a9a74", tall=1.4),
    high=dict(fill="cloud", turf="grass", face="b0a08c", bed="9ab4a8", tall=1.8), snowhigh=dict(fill="cloud", turf="snow", face="9fb4cc", bed="a8ccd8", tall=1.8),
    snow=dict(fill="rock", turf="snow", face="9fb4cc", bed="a8ccd8", tall=2.0), desert=dict(fill="rock", turf="sand", face="d89a62", bed="8fc0b0", tall=2.4), red=dict(fill="rock", turf="grass", face="c8785a", bed="8fb0a8", tall=2.4))


class Cave(District):
    """One area: solid rock (or cliff) that rooms and tunnels are carved from."""
    def __init__(s, A, id, name, w, h, start, dark=.72, lamp=4.6, open=False, music="town", px=72, face="8a7a68", top="4c4238", bed="6a7468", tall=1.7, vein=None, grade=None, fill="rock", cap=None):
        super().__init__(A, id, name, w, h, start, fill=fill, music=music, px=px, grade=grade)
        s.dark, s.lamp, s.floods, s.ledges, s.states, s.lights, s.aims, s.wet, s.bad, s.resets, s.shrouds, s.wade = dark, lamp, {}, [], [], [], [], set(), [], [], [], []; s.winds = []; s.beams = []; s.pours = {}; s.slips = []; rgb = lambda c: [int(c[i:i + 2], 16) for i in (0, 2, 4)]
        s.look = dict(face=rgb(face), top=rgb(top), bed=rgb(bed), tall=tall, open=open, vein=rgb(vein) if vein else None, decals=[], crag=True); s.look.update(dict(cap=rgb(cap)) if cap else {}); s.art["quality"] = 78

    leans = False  # True: a ship. The picture tips with the level: 0 left, 1 level, 2 right
    floor = "o"  # what the stones and shoals count as underfoot
    def put(s, x, y, c):
        super().put(x, y, c)
        if c not in "wL": s.floods.pop((x, y), None); s.wet.discard((x, y))  # dry ground laid over a flooded tile stays dry; a thing standing in it doesn't dry it

    # ---- carving
    def room(s, cx, cy, rx, ry, c="o", seed=1):
        """A roundish room. Returns its tiles, for flood() or ledge()."""
        r = random.Random(seed + int(cx * 31 + cy * 7)); a, b = r.uniform(0, 6.3), r.uniform(0, 6.3); out = []
        for y in range(1, s.h - 1):
            for x in range(1, s.w - 1):
                t = math.atan2(y - cy, x - cx)
                if ((x - cx) / (rx + .3)) ** 2 + ((y - cy) / (ry + .3)) ** 2 < 1 + .12 * math.sin(3 * t + a) + .08 * math.sin(5 * t + b): s.put(x, y, c); out.append((x, y))
        return out
    def tunnel(s, pts, wide=2, c="o"):
        """A passage along straight runs (each point shares its x or its y with the next), `wide` tiles across."""
        out = []
        for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
            assert x0 == x1 or y0 == y1, (s.id, "tunnels run straight", x0, y0, x1, y1)
            for y in range(min(y0, y1), max(y0, y1) + wide):
                for x in range(min(x0, x1), max(x0, x1) + wide):
                    if x < s.w and y < s.h: s.put(x, y, c); out.append((x, y))
        return out
    def fill(s, x0, y0, x1, y1, c): s.rect(x0, y0, x1, y1, c); return [(x, y) for y in range(y0, y1 + 1) for x in range(x0, x1 + 1)]
    def _tiles(s, args):
        out = []
        for a in args:
            if isinstance(a, list): out += a
            elif len(a) == 4: out += [(x, y) for y in range(a[1], a[3] + 1) for x in range(a[0], a[2] + 1)]
            else: out.append(a)
        return out

    def _cover(s, x0, y0, x1, y1, c):
        """Things stand on floor. All the misplaced ones are listed together, with the map, when the place is written."""
        for y in range(y0, y1 + 1):
            for x in range(x0, x1 + 1):
                if s.g[y][x] != "w" and LETTERS[s.g[y][x]] not in WALK - {"door", "exit"}: s.bad.append((x, y, LETTERS[s.g[y][x]]))
                else: s.floods.pop((x, y), None) if c == "F" else None; s.put(x, y, c); s.covered.append([x, y])

    # ---- what the level does
    def flood(s, n, *where):
        for x, y in s._tiles(where): s.put(x, y, "w"); s.floods[(x, y)] = n; s.wet.add((x, y))
    def stones(s, *at):
        half = {**s.C.higher(1), **s.C.lower(2)}
        for x, y in at: s.floods[(x, y)] = 2; s.wade.append((x, y)); s.look["decals"].append(["made/stepstone", x - .02, y + .02, 1.04]); s.items.append(dict(pic="made/stepstone", x=x - .02, y=y, w=1.04, dy=.02, when=half, flat=True))
    def ledge(s, n, *where, c="o"):
        t = s._tiles(where)
        for x, y in t: s.put(x, y, c); s.floods.pop((x, y), None); s.wet.discard((x, y))
        s.ledges += [[x, y, x, y] for x, y in t]; s.states.append(dict(when=s.C.lower(n), kind="stonewall", at=boxes(t)))
    def raft(s, x, y, w=3, up=False, n=2):
        """A raft across flooded tiles: w tiles long, lying left to right (or up and down)."""
        t = [(x, y + i) if up else (x + i, y) for i in range(w)]; assert all(p in s.floods for p in t), (s.id, "a raft needs water under it", x, y)
        s.states.append(dict(when=s.C.higher(n), kind="plank", at=boxes(t), late=True))
        if up: s.items.append(dict(pic="made/raftup", x=x - .05, y=y + w - 1, w=1.1, dy=.05, flat=True))
        else: s.items.append(dict(pic="made/raft", x=x, y=y, w=w, dy=.05, flat=True))

    later = ()
    def scatter(s, *a, **k): s.later = [*s.later, (a, k)]  # done last, when the map is finished
    def _scatter(s, pics, n, seed=1, gap=2.2, low=2):
        """Things standing about on the high ground (rock), clear of the walls' faces and of each other. Drawn, never in the way."""
        r = random.Random(seed); rock = lambda x, y: x < 0 or y < 0 or x >= s.w or y >= s.h or s.g[y][x] == "R"; put = [(i["x"] + i["w"] / 2, i["y"]) for i in s.items]
        for _ in range(n * 60):
            if n <= 0: break
            pic, w = r.choice(pics); x, y = r.uniform(-1, s.w - w + 1), r.randrange(1, s.h); h = math.ceil(s.look["tall"]) + low  # its foot stands well above the wall's lit face
            if not all(rock(a, b) for a in range(int(x) - 1, int(x + w) + 2) for b in range(y - math.ceil(w), y + h)) or any(abs(x + w / 2 - a) < gap + w / 2 and abs(y - b) < gap for a, b in put): continue
            s.items.append(dict(pic=pic, x=round(x, 2), y=y, w=w, dy=0, **(dict(when={"not": "never"}, flat=True) if any(q in pic for q in ("crevasse", "peak")) else {}))); put.append((x + w / 2, y)); n -= 1
    def ice(s, *where):
        t = s._tiles(where)
        for x, y in t: s.put(x, y, "i")
        return t
    def pool(s, warm, *where):
        t = s.ice(*where); s.wet |= set(t); s.states.append(dict(when={"flag": warm}, kind="water", at=boxes(t), look="water")); return t
    def pillar(s, warm, *at, pic="made/icepillar"):
        s.states.append(dict(when={"not": warm}, kind="stonewall", at=[[x, y, x, y] for x, y in at]))
        for x, y in at: s.items += [dict(pic=pic, x=x - .1, y=y, w=1.2, dy=.1, when={"not": warm}), dict(pic="made/icestump", x=x - .05, y=y, w=1.1, dy=.02, when={"flag": warm}, flat=True)]

    def poured(s, look, tiles, when=None, glow=None, r=3.2):
        """Lava, running water or anything else in LOOKS (src/world/adventure.ts) over floor tiles, where and while `when` holds (a list:
        while any one of them does; None: always). Nobody can walk there until it stops: then the floor under it shows. glow: its light."""
        t = s._tiles([tiles]); whens = when if isinstance(when, list) else [when or {}]
        for x, y in t: s.put(x, y, "o"); s.wet.add((x, y)); s.pours[(x, y)] = {"lava": "^", "water": "="}.get(look, "?") if when is None or look != "lava" else "+"
        for w in whens: s.states.append(dict(when=w, kind="water", at=boxes(t), look=look))
        if look == "lava" and when is None: s.look.setdefault("lava", []).extend(boxes(t))
        if glow:
            left = sorted(t, key=lambda p: (p[1], p[0]))
            while left:
                x, y = left[0]; near = [p for p in left if abs(p[0] - x) <= 4 and abs(p[1] - y) <= 3]; left = [p for p in left if p not in near]
                cx, cy = round(sum(p[0] for p in near) / len(near), 1), round(sum(p[1] for p in near) / len(near), 1)
                for w in whens: s.light(cx, cy, r, glow, w or None)
        return t
    def lava(s, tiles, when=None): return s.poured("lava", tiles, when, "ff7a2c")
    def stream(s, tiles, when=None): return s.poured("water", tiles, when)

    def ground(s, pick):
        """What lies underfoot outdoors: pick(x, y) gives a letter (grass, sand, snow...) for each plain floor tile. Call it last. Tiles that
        lava or water pours over keep their dark rock, so a crossing always looks like one."""
        for y in range(s.h):
            for x in range(s.w):
                if s.g[y][x] == "o" and (x, y) not in s.pours: s.g[y][x] = pick(x, y)
    def show(s): return "   " + "".join(str(x % 10) for x in range(s.w)) + "\n" + "\n".join(f"{y:2d} " + "".join(" " if c == "R" else str(s.floods.get((x, y), s.pours.get((x, y), c) if c == "o" else c)) for x, c in enumerate(r)) for y, r in enumerate(s.g))
    wide = lift = None  # m.wide = 1.4: shows that much more at once, for a sight too big for the screen; m.lift = 2: the camera looks that many tiles further up
    def aurora(s, when): s.lights_ = when  # evening, and the northern lights, while this holds
    def light(s, x, y, r, colour="ffb45a", when=None): s.lights.append({k: v for k, v in dict(x=x, y=y, r=r, color=int(colour, 16), when=when).items() if v is not None})
    def shroud(s, x0, y0, x1, y1, until):
        """Thick dark over a stretch of floor, that lifts for good once `until` holds. It hides; it never blocks the way (use a gate for that)."""
        s.shrouds.append((x0, y0, x1, y1, until))
    def wind(s, x0, y0, x1, y1, way, when=None, wall=False):
        d = {"up": [0, -1], "down": [0, 1], "left": [-1, 0], "right": [1, 0]}[way]; s.winds.append({k: v for k, v in dict(at=[x0, y0, x1, y1], dir=d, when=when).items() if v is not None})
        if wall: s.states.append(dict(when=when, kind="stonewall", at=[[x0, y0, x1, y1]], late=True))
    def slippery(s, *where, colour="cdeefa"):
        """Ice, wet leaves, polished stone: Lee slides straight on over it until something stops him or it ends. The test checks he can
        always get back to wherever he slid from. Put rocks and logs on it to stop against: that is the puzzle.
        It is painted shiny in this colour (ice; "e0a050" for wet leaves), so he can see where it is."""
        t = s._tiles(where); s.slips += t; s.look.setdefault("slick", []).append([boxes(t), [int(colour[i:i + 2], 16) for i in (0, 2, 4)]])
    def decal(s, pic, x, y, w): s.look["decals"].append([pic, x, y, w])
    def prop(s, pic, x, y, w, deep=1, solid=None, dy=.12, when=None):
        """As in a city; when: it is only there (and only in the way) while this holds."""
        n = max(1, round(w)) if solid is None else solid; x0 = math.floor(x + .45)  # a picture nudged a little to the left still stands on its own tile
        if not when:
            if n: s._cover(x0, y - deep + 1, x0 + n - 1, y, "L")
            s.items.append(dict(pic=pic, x=x, y=y, w=w, dy=dy)); return
        if n: s.states.append(dict(when=when, kind="stall", at=[[x0, y - deep + 1, x0 + n - 1, y]], late=True))
        s.items.append(dict(pic=pic, x=x, y=y, w=w, dy=dy, when=when))

    def write(s):
        for x0, y0, x1, y1, until in s.shrouds:  # each stretch keeps its own ground: only floor is dark, never rock
            for kind in sorted({s.g[y][x] for y in range(y0, y1 + 1) for x in range(x0, x1 + 1)} - {"R", "L", "w", "-", "e", "d"}):
                s.states.insert(0, dict(when=s.C.unless(until), kind=LETTERS[kind], look="dark", late=True, at=boxes([(x, y) for y in range(y0, y1 + 1) for x in range(x0, x1 + 1) if s.g[y][x] == kind])))
        for a, k in s.later: s._scatter(*a, **k)
        by = {}
        for p, n in s.floods.items(): by.setdefault(n, []).append(p)
        water = [dict(when=s.C.higher(n), kind="water", at=boxes(sorted(t)), look=s.C.stuff) for n, t in sorted(by.items())]
        if s.wade: water.insert(0, dict(when=s.C.higher(1), kind=LETTERS[s.floor], at=boxes(s.wade), look=s.C.stuff))  # water round the stepping stones, that he can cross
        states = water + [{k: v for k, v in st.items() if k != "late"} for st in sorted(s.states, key=lambda q: q.get("late", False))]
        s.look.update(wet=boxes(sorted(s.wet)), ledges=s.ledges); s.art["cave"] = s.look; super().write()
        p = os.path.join(MAPS, s.id + ".json"); m = json.load(open(p)); m.update(states=states, lights=s.lights, aims=s.aims, **({"leans": s.C.lv} if s.leans else {}), **({"resets": s.resets} if s.resets else {}), **({"beams": s.beams} if s.beams else {}), **({"warm": True} if getattr(s, "warm", False) else {}), **({"vents": s.vents} if getattr(s, "vents", None) else {}), **({"winds": s.winds} if s.winds else {}), **({"slippery": boxes([p for p in s.slips if LETTERS[s.g[p[1]][p[0]]] in WALK])} if s.slips else {}))
        m.update({k: v for k, v in (("wide", s.wide), ("lift", s.lift)) if v})
        if getattr(s, "lights_", None): m["aurora"] = s.lights_
        if s.dark is not None: m["dark"] = dict(alpha=s.dark, lamp=s.lamp)
        with open(p, "w") as f: json.dump(m, f, indent=1, ensure_ascii=False); f.write("\n")


def boxes(tiles):
    """Tiles as a short list of boxes."""
    left, out = set(tiles), []
    for x, y in sorted(left, key=lambda p: (p[1], p[0])):
        if (x, y) not in left: continue
        w = 1
        while (x + w, y) in left: w += 1
        h = 1
        while all((x + i, y + h) in left for i in range(w)): h += 1
        left -= {(x + i, y + j) for i in range(w) for j in range(h)}; out.append([x, y, x + w - 1, y + h - 1])
    return out


class Adventure(City):
    stuff = "water"
    def place(A, id, name, land, region, music="gl-mystery"): super().place(id, name, land, region); A.music, A.lv, A.end, A.seen, A.quiet, A.apart, A.opens, A.tunes, A.first = music, None, None, [], [], [], None, {}, {"stage": "g8", "glStar": True}; A.say, A.n, A.iff, A.sett, A.toast, A.opt, A.choose, A.sfx = (A.G[k] for k in ("say", "n", "iff", "sett", "toast", "opt", "choose", "sfx"))
    def outside(A, id, name, w, h, start, style="meadow", **kw):
        """An area in the open air, in daylight. style: OUTDOORS below (what lies round it, and its colours); change any of them with kw.
        "high" and "snowhigh" stand above the clouds: fill() or land() ground on the sky, and there is a view down on every side."""
        o = {**OUTDOORS[style], **kw}; turf, leaves = o.pop("turf", None), o.pop("leaves", None); m = A.maps[id] = Cave(A, id, name, w, h, start, dark=None, open=True, **o)
        if turf: m.look["turf"] = turf
        if leaves: m.look["leaves"] = [[int(c[i:i + 2], 16) for i in (0, 2, 4)] for c in leaves.split()]
        return m
    def cave(A, id, name, w, h, start, **kw): A.maps[id] = Cave(A, id, name, w, h, start, **kw); return A.maps[id]
    def do(A, *talk): return A.lines(None, list(talk))  # a scene: "*narration", "L:Lee", "C:Charlee", or story steps
    def since(A, stage):
        """True from this stage of the story on ("g32")."""
        n = int(stage[1:]); return {"stage": [k for k in A.G["objectives"] if k[0] == "g" and k[1:].isdigit() and int(k[1:]) >= n]}
    def as_it_goes(A, who, *when):
        """What somebody says as the story moves on: ("g12", [lines]), ("g32", [lines])... in story order. The last one reached is said; before
        the first, nothing. The grey ship comes to Puddlebrook at g12, Greyford goes grey at g32, the Armada raids the lighthouse at g72,
        and it is over at g108. Nobody may guess at what is still to come."""
        out = []
        for stage, talk in when: out = [A.iff(A.since(stage), A.lines(who, talk), out)]
        return out
    def goal(A, flag, quiet=(), apart=(), first=None):
        """quiet: flags nothing else waits for (a friend made on the way), so the test needn't try everything twice over them.
        apart: ids of people and things that are only ever seen from a distance (a pup behind bars).
        first: the flags on the earliest day Lee can get in, for a place that opens later in the story."""
        A.end, A.quiet, A.apart = flag, [*quiet, *A.seen], [f"{A.pid}-{i}" for i in apart]; A.first = first or A.first

    # ---- the level
    def level(A, flag, names, look="water", up="The water is coming up!", down="The water is going down!"): A.lv, A.names, A.stuff, A.up, A.down = flag, names, look, up, down
    def higher(A, n): return {"atLeast": {A.lv: n}}
    def lower(A, n): return {"below": {A.lv: n}}
    def unless(A, c):
        """The opposite of a condition about flags: {"flag": "x"} gives {"not": "x"}."""
        assert set(c) <= {"flag", "not"} and len(c) == 1 and all(isinstance(v, str) for v in c.values()), (A.pid, "unless() can only turn round one flag", c); k, v = next(iter(c.items())); return {"not" if k == "flag" else "flag": v}
    def turn(A, n, was=None): return [A.sett(**{A.lv: n}), A.toast(A.up if was is None or n > was else A.down)]
    def wheel(A, id, m, x, y, to, name="A sluice wheel", first=(), look="made/wheel", also=None, when=None, need=None, watch=None):
        """to: the settings this wheel has. first: said the first time any wheel is turned. also: {setting: steps} run after it.
        when/need: what has to be true before it will turn, and what is said until then. watch: (x, y), where the camera goes the first
        time, to show him what it does."""
        seen = f"{A.pid}.saw.{id}"; A.seen.append(seen); show = [A.iff({"not": seen}, [A.sett(**{seen: True}), {"look": dict(x=watch[0], y=watch[1], secs=1.9)}])] if watch else []
        m.prop(look, x - .3, y, 1.6, solid=0, dy=.05); m._cover(x, y, x, y, "L"); also = also or {}; hi, lo = max(to), min(to); go = lambda n, w: A.turn(n, w) + show + A.lines(None, also.get(n, []))
        if len(to) == 2: turn = [A.iff(A.higher(hi), go(lo, hi), go(hi, lo))]
        else:  # the choices leave out the setting it is at now
            ask = lambda now: [A.choose(f"The water is at {A.names[now]}. Turn the wheel to...", *[A.opt(A.names[n][0].upper() + A.names[n][1:], go(n, now)) for n in to if n != now], A.opt("Leave it", []))]; turn = ask(0)
            for n in range(1, max(to) + 1): turn = [A.iff(A.higher(n), ask(n), turn)]
        if first: turn = [A.iff({"not": f"{A.pid}.turned"}, A.lines(None, list(first)) + [A.sett(**{f"{A.pid}.turned": True})]), *turn]
        if when: turn = [A.iff(when, turn, A.lines(None, need))]
        return A.thing(id, m.id, x, y, name, turn)

    def vent(A, id, m, x, y, warm, name="A draught wheel", first=(), up="Warm air whooshes in. Drip, drip, drip!", down="Freezing air whistles in. Crackle, crackle, CRACK!", also=()):
        """A wheel that lets warm air or freezing air into the room: flag `warm`. first: said the first time he turns one."""
        for on, c in (({"flag": warm}, "e2703a"), ({"not": warm}, "4aa8e0")): m.items.append(dict(pic="made/draught:" + c, x=x - .3, y=y, w=1.6, dy=.05, when=on))
        m._cover(x, y, x, y, "L"); turn = [A.iff({"flag": warm}, [A.sett(**{warm: False}), A.toast(down)], [A.sett(**{warm: True}), A.toast(up)]), A.sfx("clank"), *A.lines(None, list(also))]
        if first: turn = [A.iff({"not": f"{A.pid}.vented"}, A.lines(None, list(first)) + [A.sett(**{f"{A.pid}.vented": True})]), *turn]
        return A.thing(id, m.id, x, y, name, turn)
    def watched(A, change, steps):
        """If these steps send the camera somewhere (A.look), the change waits until it is there to see it; otherwise it comes first."""
        sees = lambda q: any("look" in st or "if" in st and (sees(st["then"]) or sees(st.get("else", []))) for st in q)
        for k, st in enumerate(steps):
            if "look" in st: return [*steps[:k + 1], change, *steps[k + 1:]]
            if "if" in st and (sees(st["then"]) or sees(st.get("else", []))): return [*steps[:k], {**st, "then": A.watched(change, st["then"]), "else": A.watched(change, st.get("else", []))}, *steps[k + 1:]]
        return [change, *steps]
    def dial(A, id, m, x, y, flag, names, after=None, name="A sluice wheel", ask="The wheel points to {}. Turn it to...", locked=None, first=(), look="made/wheel"):
        """Something with several positions, kept in a flag of its own (0, unset, is names[0]): water sent left or right, a mirror turned.
        after: {position: steps}. locked: (condition, what is said) once it needn't turn again, so a finished puzzle stays finished."""
        m.prop(look, x - .3, y, 1.6, solid=0, dy=.05); m._cover(x, y, x, y, "L"); after = after or {}
        at = lambda now: [A.choose(ask.format(names[now]), *[A.opt(q[0].upper() + q[1:], [A.sfx("clank"), *A.watched(A.sett(**{flag: i}), A.lines(None, after.get(i, [])))]) for i, q in enumerate(names) if i != now], A.opt("Leave it", []))]
        do = at(0)
        for i in range(1, len(names)): do = [A.iff({"eq": {flag: i}}, at(i), do)]
        if first: do = [A.iff({"not": f"{A.pid}.dial"}, A.lines(None, list(first)) + [A.sett(**{f"{A.pid}.dial": True})]), *do]
        if locked: do = [A.iff(locked[0], A.lines(None, locked[1]), do)]
        return A.thing(id, m.id, x, y, name, do)

    def find(A, id, m, x, y, *a, **k):
        """As in a city; one lying where the water comes up is only there when the water is out."""
        super().find(id, m, x, y, *a, **k); n = A.maps[m].floods.get((x, y)) if m in A.maps else None
        if n: A.actors[-1]["when"].update(A.lower(n))

    # ---- things to work out
    def gate(A, m, x, y, w, id, key=None, need="Locked.", open_="The key turns. The gate swings back.", shut=None, pic="made/gate", name="A locked gate", deep=1):
        """Across w tiles. key: the flag of the key; shut: or what keeps it shut (it opens by itself when that stops)."""
        flag = f"{A.pid}.open.{id}"; shut = {"not": flag} if key else shut; m.items.append(dict(pic=pic, x=x, y=y, w=w, dy=.1, when=shut)); m.states.append(dict(when=shut, kind="stonewall", at=[[x, y - deep + 1, x + w - 1, y]], late=True))
        if key: A.thing(f"gate-{id}", m.id, x + (w - 1) // 2, y, name, [A.iff({"flag": key}, A.lines(None, [open_]) + [A.sett(**{flag: True}), A.sfx("clank")], A.lines(None, need if isinstance(need, list) else [need]))], when={"not": flag})
        return flag
    def shoved(A, id, m, x, y, look, onto, then, name="A heavy crate", plate="made/plate", hint="Push it: walk into it and keep walking."):
        """A block Lee can push. On its plate it stays for good; anywhere else it goes back when he leaves the map."""
        aid = f"{A.pid}-{id}"; done = f"set.{aid}"; here = {"eq": {f"at.{aid}": f"{onto[0]},{onto[1]}"}}; m.decal(plate, onto[0] - .05, onto[1], 1.1)
        a = A.thing(id, m.id, x, y, name, [A.iff({"flag": done}, A.lines(None, ["It's just where it needs to be."]), A.lines(None, [hint, "If it gets stuck in a corner, leave and come back: it will be where it started."]))], look=look); a["push"] = [A.iff({**here, "not": done}, [A.sett(**{done: True}), A.sfx("clank"), *A.lines(None, then)])]; return done
    def lamps(A, id, m, at, then, wrong, lit="ffe28c", pic="made/moonlamp", name="A lamp shaped like the Moon", on_="The lamp is lit. It stays lit!", still="Its little flame burns steadily.", wide=1.1, sfx="ding", free=False):
        """Lamps to light in order: at = [(x, y, picture argument), ...] in the right order. A wrong one puts them all out.
        pic, name, on_, still: anything else that is done one after another (stones that ring). free: any order will do."""
        f = lambda i: f"{A.pid}.{id}.{i}"; done = f"{A.pid}.{id}"
        for i, (x, y, arg) in enumerate(at):
            m.prop(f"{pic}:{arg}l", x + (1 - wide) / 2, y, wide, solid=0, when={"flag": f(i)}); m.prop(f"{pic}:{arg}", x + (1 - wide) / 2, y, wide, solid=0, when={"not": f(i)}); m._cover(x, y, x, y, "L"); m.light(x, y, 3.4, lit, {"flag": f(i)})
            last = [A.sett(**{done: True}), *A.lines(None, then)]; on = [A.sett(**{f(i): True}), A.sfx(sfx)] + ([A.iff({"flag": [f(j) for j in range(len(at))]}, last, [A.toast(on_)])] if free else last if i == len(at) - 1 else [A.toast(on_)])
            A.thing(f"{id}-{i}", m.id, x, y, name, [A.iff({"flag": f(i)}, A.lines(None, [still]), [A.iff({"flag": [f(j) for j in range(i)]} if i and not free else {}, on, A.lines(None, wrong) + [A.sett(**{f(j): False for j in range(len(at))})])])])
        return done
    def boat(A, id, m, look, at1, lee1, at2, lee2, when, need, name="A little rowing boat", deck=0):
        """A boat between two landings: at = where it floats, lee = the tile beside it he steps off onto. need: said while it can't go."""
        aid = f"{A.pid}-{id}"; hop = lambda p, **k: {"hop": dict(x=p[0], y=p[1], **k)}; go = lambda a, b, c: [hop(a), hop(b, **{"with": aid}), hop(c)]
        ride = A.iff({"eq": {f"at.{aid}": f"{at2[0]},{at2[1]}"}}, go(at2, at1, lee1), go(at1, at2, lee2))
        a = A.thing(id, m.id, *at1, name, [A.iff(when, [A.choose("Row across?", A.opt("Row across", [ride]), A.opt("Not yet", []))], A.lines(None, need))], look=look); a.update({"deck": deck} if deck else {}); return a  # deck: he stands on top of it (a floe), this many pixels above its foot
    def drop(A, m, at, to, text=None, when=None):
        """A ledge he hops down. One way: make sure there is another way back up."""
        for x, y in at: A.steps.append({"map": m.id, "at": [x, y], "do": A.lines(None, [text] if text else []) + [{"hop": {"x": to[0], "y": to[1]}}], **({"when": when} if when else {})})
    def geyser(A, m, x, y, to, id, first=(), back=False, pic="made/geyser", then=(), up=0):
        """A vent that throws him up to a ledge (to), when he steps on it. back: it is on the ledge, for the way home. first: said once."""
        flag = f"{A.pid}.geyser"; m.decal(pic, x - .3, y - .3 - up, 1.6)
        A.steps.append({"map": m.id, "at": [x, y], "do": [A.iff({"not": flag}, A.lines(None, list(first)) + [A.sett(**{flag: True})]) if first else {"sfx": "splash"}, {"sfx": "splash"}, A.toast("WHOOOOSH!"), {"hop": {"x": to[0], "y": to[1], "how": "bounce"}}, *then]})
    def lever(A, id, m, x, y, flag, pics, name="A lever", after=(), w=1.6, dy=.05, dx=.3):
        for p, when in ((pics[0], {"not": flag}), (pics[1], {"flag": flag})): m.items.append(dict(pic=p, x=x - dx, y=y, w=w, dy=dy, when=when))
        m._cover(x, y, x, y, "L"); return A.thing(id, m.id, x, y, name, [A.sfx("clank"), A.iff({"flag": flag}, [A.sett(**{flag: False})], [A.sett(**{flag: True})]), *A.lines(None, list(after))])
    def glide(A, m, at, by, when, first=()):
        for x, y in at: A.steps.append({"map": m.id, "at": [x, y], "when": when, "do": [*A.lines(None, list(first)), {"hop": {"x": x + by[0], "y": y + by[1], "fly": True}}]})
    def bounce(A, m, x, y, to, id, name="A bouncy mushroom", pic="made/mushroom", w=1.7, when=None, need="It only wobbles.", ask=None):
        """Something springy Lee jumps on, to land on `to`: a mushroom, a geyser (pic="made/geyser", when=it is blowing), a tight awning.
        Always give him a way back: another one, a drop() or a ladder()."""
        m.prop(pic, x + .5 - w / 2, y, w, solid=0, dy=.08); m._cover(x, y, x, y, "L"); go = [{"hop": {"x": x, "y": y}}, {"hop": {"x": to[0], "y": to[1], "how": "bounce"}}]
        if ask: go = [A.choose(ask, A.opt("Boing!", go), A.opt("Not yet", []))]
        return A.thing(id, m.id, x, y, name, [A.iff(when, go, A.lines(None, [need]))] if when else go)
    def chute(A, m, at, to, text=None, when=None):
        """A slope he slides down: a leaf pile, a snowy bank, a polished root. One way: give him another way up."""
        for x, y in at: A.steps.append({"map": m.id, "at": [x, y], "do": A.lines(None, [text] if text else []) + [{"hop": {"x": to[0], "y": to[1], "how": "slide"}}], **({"when": when} if when else {})})
    def look(A, x, y, secs=None): return {"look": dict(x=x, y=y, stay=True, **({"secs": secs} if secs else {}))}  # in a script: the camera goes there and stays while they talk, until the next look or the end
    def ride(A, path, look, solo=False, then=(), float=False, jump=None, soft=False, turn=False):
        """Steps for a talk or a script: a cart (an actor's id) runs along a list of tiles with Lee and Charlee in it, or by itself (solo).
        float: drifting or swimming, slow and quiet (a raft, a duck, a seal). soft: somebody walking.
        jump: (i, j): it flies over a gap in the track, from path[i] to path[j]. turn: a ball, that turns over as it rolls."""
        return [{"ride": dict(who=look, path=[list(p) for p in path], **({"solo": True} if solo else {}), **({"float": True} if float else {}), **({"soft": True} if soft else {}), **({"jump": list(jump)} if jump else {}), **({"turn": True} if turn else {}))}, *A.lines(None, list(then))]
    def ladder(A, id, m, at, to, ask="Climb down the rope ladder?", name="A rope ladder", pic="made/ropeladder", w=1.0, when=None):
        m.items.append(dict(pic=pic, x=at[0] + .5 - w / 2, y=at[1], w=w, dy=.1, **({"when": when} if when else {}))); m._cover(*at, *at, "L"); return A.thing(id, m.id, *at, name, [A.choose(ask, A.opt("Yes", [{"hop": {"x": to[0], "y": to[1]}}]), A.opt("Not yet", []))], when=when)
    def crumble(A, m, at, text="The plank drops away behind him!"):
        """Rotten planks over water, in the order he'll cross them. Each falls once he is on the next. They are mended when he comes back to the map."""
        for i, (x, y) in enumerate(at):
            m.put(x, y, "-"); gone = f"{A.pid}.fell.{m.id[3:]}.{i}"; m.resets.append(gone); m.states.append(dict(when={"not": gone}, kind="plank", at=[[x, y, x, y]])); m.items.append(dict(pic="made/rotplank", x=x, y=y, w=1, dy=.02, when={"not": gone}, flat=True))
            fell = lambda j: f"{A.pid}.fell.{m.id[3:]}.{j}"  # only ever in order from the first, so however he wanders there is always floor ahead of him
            if i: A.steps.append({"map": m.id, "at": [x, y], "when": {"not": fell(i - 1), **({"flag": fell(i - 2)} if i > 1 else {})}, "do": [A.sett(**{f"{A.pid}.fell.{m.id[3:]}.{i - 1}": True}), A.sfx("splash"), *([A.toast(text)] if i == 1 else [])]})
        return f"{A.pid}.fell.{m.id[3:]}.{len(at) - 1}"
    def loose(A, m, x, y, w, id, talk, name="Loose stones"):
        """A hidden way: stones across it until he looks closer (Charlee can smell it: it counts as something hidden)."""
        flag = f"found.{A.pid}.{id}"; m.items.append(dict(pic="made/rubble", x=x - .1, y=y, w=w + .2, dy=.05, when={"not": flag})); m.states.append(dict(when={"not": flag}, kind="stonewall", at=[[x, y, x + w - 1, y]], late=True))
        A.thing(f"loose-{id}", m.id, x + (w - 1) // 2, y, name, A.lines(None, talk) + [A.sett(**{flag: True}), A.sfx("clank")], when={"not": flag}); return flag
    def chase(A, m, sources, when, fail, secs=.2, wait=3, heel=6.5): A.G.setdefault("hazards", []).append(dict(map=m.id, when=when, kind="flood", sources=[list(p) for p in sources], spreadEvery=secs, spreadBy=0, max=0, on="", burn=0, wait=wait, heel=heel, fail=A.lines(None, fail)))
    def rest(A, m, x, y, text="A little fire of dry driftwood. Lee and Charlee warm their toes and their paws."): m._cover(x, y, x, y, "F"); m.items.append(dict(pic="made/campfire", x=x - .1, y=y, w=1.2, dy=.05)); m.light(x, y, 4.2, "ffa040"); return A.thing("rest-" + m.id[6:], m.id, x, y, "Rest by the fire", A.lines(None, [text]) + [{"heal": True}, A.toast("Everyone feels better. Game saved.")])

    # ---- fights, hints, ways
    def fight(A, id, name, foes, intro, won, lost, boss=False, backdrop="scree", late=7, kits=("gl-thornpups", "gl-spar6"), grown=None, kit=None):
        """foes: [dict(name, look, skills, hp, level, back=, ...)]. Early on Lee fights with what he has then; once the lighthouse is
        his, a harder one (levels up by `late`) takes its place. Losing always starts the same fight again: nothing is lost.
        kits: the battles whose Lee he fights as, at first and later; grown: the condition for "later" (a place that opens late in the story)."""
        bt = A.G["battles"]; at = [[168, 98], [194, 120], [224, 102], [240, 124]] if len(foes) > 1 else [[188, 106]]
        if kit: kits = (kit, kits[1])
        for tag, kit, up in (("", kits[0], 0), ("-late", kits[1], late)):
            us = [dict(u) for u in bt[kit]["units"] if u["side"] == "ally" and u["id"] in ("rhea", "ash")]
            for i, f in enumerate(foes): f = dict(f); back = f.pop("back", False); lv = f.pop("level"); us.append(dict(id=f"f{i + 1}", side="foe", row="back" if back else "front", at=at[i], kith=True, **{**f, "level": lv + up, "hp": round(f["hp"] * (1 + up * .22))}))
            bid = f"gl-adv-{A.pid}-{id}{tag}"; bt[bid] = dict(id=bid, name=name, backdrop=backdrop, intro=intro, won=won, lost=lost, units=us, **({"boss": True} if boss else {}))
        b = f"gl-adv-{A.pid}-{id}"; return lambda win: A.iff(grown or {"flag": "chair.nan"}, [{"battle": b + "-late", "win": A.lines(None, win)}], [{"battle": b, "win": A.lines(None, win)}])
    def aim(A, m, when, text, at=None): m.aims.append({k: v for k, v in dict(when=when, text=text, at=list(at) if at else None).items() if v is not None})
    def zone(A, m, area, when, do): A.G["zones"].append({"map": m.id, "area": list(area), "when": when, "do": A.lines(None, do)})
    def door(A, m, at, to, face, when=None, do=(), shut=None):
        """A way from tiles `at` of m to `to` = (map id, x, y). when: open only then; shut: said otherwise."""
        go = A.lines(None, list(do)) + [A.G["goto"](to[0], to[1], to[2], face)]
        for x, y in at:
            if m.id in A.maps: m.put(x, y, "e")
            A.steps.append({"map": m.id, "at": [x, y], "do": [A.iff(when, go, A.lines(None, shut))] if when else go})

    def check(A): pass  # tests/unit/adventures.test.ts plays every order of doing things on what the game really loads
    def tidy(A, m): pass
    def write(A):
        """Saves the place (the city kit writes the maps and rooms), then its own list for the game."""
        A.folder = "adventures"; os.makedirs(os.path.join(DATA, "godlee", "adventures"), exist_ok=True); bad = [f"{m.id}: nothing can stand at {m.bad}\n{m.show()}" for m in A.maps.values() if m.bad]; assert not bad, "\n".join(bad)
        super().write(); p = os.path.join(DATA, "godlee", "cities", A.pid + ".json"); d = json.load(open(p)); os.remove(p)
        d.update(music=A.music, tunes=A.tunes, goal=A.end, level=A.lv, quiet=A.quiet, apart=A.apart, first=A.first, **({"opens": A.opens} if A.opens else {}))
        with open(os.path.join(DATA, "godlee", "adventures", A.pid + ".json"), "w") as f: json.dump(d, f, indent=1, ensure_ascii=False); f.write("\n")


def add(G):
    """Called from part1.py after the cities: builds every adv_*.py."""
    for p in sorted(glob.glob(os.path.join(HERE, "adv_*.py"))):
        A = Adventure(G, os.path.basename(p)[4:-3]); importlib.import_module(os.path.basename(p)[:-3]).build(A); A.write(); cities.DONE.append(A)
        size = sum(m.w * m.h for m in A.maps.values()); walk = sum(LETTERS[c] in WALK or c == "w" for m in A.maps.values() for r in m.g for c in r)
        print(f"{A.name}: {len(A.maps)} areas, {size / 144:.0f} screens ({walk / 144:.0f} of them floor), {len(A.finds)} finds, {len(A.quests)} quests")
