"""God Lee's wild critters (Mathew 2026-12-21: a whole world of separate critters to find, befriend, breed and train).

Every realm has its own kinds of critter, living in rustling grass in its towns and districts. Lee looks closer, a
short fight starts, and his Soft whistle calms a critter; after the fight he offers it a treat, and its temperament and
the treat decide whether it joins (the game does this: src/world/exploreScene.ts befriendSteps, src/kith/befriend.ts).
Critters that join live at the lighthouse kennel (ledger: Critter pens, Training), and one travels with Lee.

Writes data/godlee/critters.json (each wild kind's look and plain name) and adds the spots, scripts and battles.
A spot is put on grass beside a path, so Lee can always reach it; `python3 tools/godlee/part1.py` rebuilds it all.
"""
import json, os

HERE = os.path.dirname(os.path.abspath(__file__))
MAPS = os.path.join(HERE, "..", "..", "data", "maps")
OUT = os.path.join(HERE, "..", "..", "data", "godlee", "critters.json")

# the figure each family is drawn with (public-godlee/battle paintings, recoloured to a coat; or the engine's drawn beasts)
FIG = {"mistwing": "mistwing", "delver": "glass-delver", "brineback": "glcrab", "loftbuck": "loftbuck", "strider": "loftbuck", "bellower": "loftbuck"}
# what each family does in a fight when wild
MOVES = {"mistwing": ["peck"], "delver": ["nip"], "brineback": ["nip"], "reedcat": ["pounce", "nip"], "wadeskin": ["nip"], "hearthling": ["nip"],
         "loftbuck": ["nip"], "strider": ["nip"], "bellower": ["nip"], "gloamer": ["nip"], "treeloper": ["pounce"]}

# species, family, plain name, coat colour, temperament
def K(species, family, name, coat, temper): return dict(species=species, family=family, name=name, coat=coat, temper=temper)
KINDS = {k["species"]: k for k in [
    K("reedcat", "reedcat", "Thornpup", "#9a7a5a", "bold"), K("market-reedcat", "reedcat", "Market thornpup", "#c8a050", "curious"),
    K("fen-wadeskin", "wadeskin", "Pond newt", "#6f8f5a", "gentle"),
    K("mistwing", "mistwing", "Puffwing", "", "skittish"), K("spirecrest", "mistwing", "Spirecrest", "#d8c070", "proud"), K("terrace-doe", "loftbuck", "Terrace doe", "#c8b8a0", "gentle"),
    K("coal-delver", "delver", "Coal beetle", "#4a4a52", "stubborn"), K("clay-delver", "delver", "Clay beetle", "#b0704a", "curious"),
    K("reef-brineback", "brineback", "Reef crab", "#e08a6a", "bold"), K("tide-wadeskin", "wadeskin", "Tide newt", "#5a8aa0", "curious"),
    K("sootwing", "mistwing", "Sootwing", "#5a5258", "bold"), K("cinder-hearthling", "hearthling", "Cinder pup", "#c05a30", "stubborn"),
    K("dune-strider", "strider", "Dune strider", "#d8b070", "skittish"), K("sand-brineback", "brineback", "Sand crab", "#e0c890", "gentle"),
    K("snow-strider", "strider", "Snow strider", "#e8ecf0", "proud"), K("fog-reedcat", "reedcat", "Fog cat", "#b8c0c8", "skittish"), K("cliff-bellower", "bellower", "Cliff bellower", "#8a7a6a", "stubborn"),
    K("dusk-gloamer", "gloamer", "Dusk glimmer", "#7a6aa0", "curious"), K("spire-loper", "treeloper", "Root loper", "#6a8a5a", "curious"),
]}

# map, realm word for the lines, level, the kinds that live there, which of Lee's kits he fights with there
SPOTS = [
    ("gl-puddlebrook", "meadow", 2, ["reedcat", "fen-wadeskin"], "gl-spar3"), ("gl-brookside", "meadow", 3, ["fen-wadeskin", "market-reedcat"], "gl-spar3"),
    ("gl-orchard", "forest", 3, ["market-reedcat", "reedcat"], "gl-spar3"),
    ("gl-cloudspire", "scree", 4, ["mistwing", "terrace-doe"], "gl-spar3"), ("gl-kitemeadow", "meadow", 5, ["spirecrest", "mistwing"], "gl-spar3"), ("gl-terraces", "meadow", 5, ["terrace-doe", "spirecrest"], "gl-spar3"),
    ("gl-clanghammer", "scree", 7, ["coal-delver", "clay-delver"], "gl-spar3"), ("gl-lowerworks", "scree", 8, ["clay-delver", "coal-delver"], "gl-spar3"),
    ("gl-tidewhistle", "marsh", 9, ["reef-brineback", "tide-wadeskin"], "gl-spar"), ("gl-mangroves", "marsh", 10, ["tide-wadeskin", "reef-brineback"], "gl-spar"),
    ("gl-emberglen", "fire", 11, ["sootwing", "cinder-hearthling"], "gl-spar"), ("gl-blacksand", "fire", 12, ["cinder-hearthling", "sootwing"], "gl-spar"),
    ("gl-sunmarch", "sand", 13, ["dune-strider", "sand-brineback"], "gl-spar6"), ("gl-garden", "sand", 13, ["sand-brineback", "dune-strider"], "gl-spar6"),
    ("gl-frostmoor", "snow", 15, ["snow-strider", "fog-reedcat"], "gl-spar6"), ("gl-frozenlake", "snow", 15, ["cliff-bellower", "fog-reedcat"], "gl-spar6"),
    ("gl-underroot", "forest", 17, ["dusk-gloamer", "spire-loper"], "gl-spar6"),
]
FOE_AT = [[168, 96], [196, 120], [224, 102]]


def look_of(kind):
    fig = FIG.get(kind["family"], "reedcat")
    return f"{fig}:{kind['coat']}" if kind["coat"] else fig


def spot_on(map_id, taken, which):
    """A grass tile beside a path that nothing stands on: the `which`-th of them, spread across the map."""
    with open(os.path.join(MAPS, f"{map_id}.json")) as f: m = json.load(f)
    rows, legend = m["rows"], m["legend"]
    kind = lambda x, y: (legend.get(rows[y][x]) if 0 <= y < len(rows) and 0 <= x < len(rows[y]) else None)
    kind_s = lambda x, y: (kind(x, y) if isinstance(kind(x, y), str) else (kind(x, y) or {}).get("kind"))
    GROUND, WAYS = {"grass", "flowers", "sand", "snow", "cobble", "cavefloor"}, {"path", "trail", "cobble", "plank", "cavefloor", "steps"}
    walk = GROUND | WAYS | {"exit"}
    # only tiles Lee can walk to from one of the map's ways in
    seen, todo = set(), [(x, y) for y in range(len(rows)) for x in range(len(rows[y])) if kind_s(x, y) == "exit"]
    while todo:
        x, y = todo.pop()
        if (x, y) in seen or kind_s(x, y) not in walk: continue
        seen.add((x, y)); todo.extend(((x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)))
    found = [(x, y) for y in range(2, len(rows) - 2) for x in range(2, len(rows[y]) - 2)
             if (x, y) in seen and kind_s(x, y) in GROUND and any(kind_s(x + dx, y + dy) in WAYS for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)))
             and sum(kind_s(x + dx, y + dy) in walk for dx in (-1, 0, 1) for dy in (-1, 0, 1)) >= 7
             and all(abs(x - tx) + abs(y - ty) > 2 for tx, ty in taken)]
    if not found: return None
    return found[(len(found) * (2 * which + 1)) // 4 % len(found)]


def add(G):
    """Called from part1.py once every part has added its actors and battles."""
    n, opt, choose, actor = (G[k] for k in ("n", "opt", "choose", "actor"))
    S, actors, battles = G["S"], G["actors"], G["battles"]
    for i, (m, backdrop, level, kinds, kit) in enumerate(SPOTS):
        if not os.path.exists(os.path.join(MAPS, f"{m}.json")): continue
        taken = [(a["x"], a["y"]) for a in actors if a["map"] == m]
        at = spot_on(m, taken, i % 2)
        if not at: continue
        allies = [dict(u) for u in battles[kit]["units"] if u["side"] == "ally" and u["id"] in ("rhea", "ash")]
        for u in allies:
            if u["id"] == "rhea": u["skills"] = [*u["skills"], "gl.whistle"]
        a, b = KINDS[kinds[0]], KINDS[kinds[1]]
        foes = []
        for j, k in enumerate([a, b, a]):
            foes.append(dict(id=f"w{j + 1}", name=k["name"], look=look_of(k), side="foe", row="front" if j < 2 else "back", skills=MOVES.get(k["family"], ["nip"]),
                             at=FOE_AT[j], hp=14 + 4 * level, kith=True, level=level, species=k["species"], temperament=k["temper"]))
        bid = f"gl-wild-{m[3:]}"
        battles[bid] = dict(id=bid, name=f"Wild critters: {a['name'].lower()}s and a {b['name'].lower()}", backdrop=backdrop,
                            intro=["Wild critters! Lee's Soft whistle (under Charlee) calms one. A calm critter may make friends after the fight."],
                            won="The critters settle down", lost="The critters scatter", units=[*allies, *foes])
        S[f"wild.{m[3:]}"] = [
            n(f"Something rustles. A {a['name'].lower()}? Something small is watching Lee."),
            choose("Look closer?", opt("Creep closer", [{"battle": bid, "win": [], "lose": [n("The critters scatter. They'll be back.")]}]), opt("Leave them be", [])),
        ]
        actors.append(actor(f"wild-{m[3:]}", m, at[0], at[1], "glint", [G["run"](f"wild.{m[3:]}")], {"flag": "glKind"}, "Something rustling"))
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, "w") as f: json.dump({k: dict(name=v["name"], look=look_of(v), family=v["family"]) for k, v in KINDS.items()}, f, indent=1); f.write("\n")
