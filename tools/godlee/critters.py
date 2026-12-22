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
FIG = {"ironback": "gl-bellower", "mistwing": "mistwing", "delver": "glass-delver", "brineback": "glcrab", "reedcat": "gl-thornpup", "wadeskin": "gl-newt", "hearthling": "gl-hearthling",
       "strider": "gl-strider", "bellower": "gl-bellower", "gloamer": "gl-gloamer", "treeloper": "gl-treeloper", "loftbuck": "gl-loftbuck"}  # paintings in public-godlee/battle (art/critters/gen.sh)
# what each family does in a fight when wild
MOVES = {"mistwing": ["peck", "c.gust"], "delver": ["nip", "c.sting"], "brineback": ["nip", "c.pinch"], "reedcat": ["pounce", "c.bramble"], "wadeskin": ["nip", "c.splash"], "hearthling": ["nip", "c.sizzle"],
         "loftbuck": ["nip", "c.horns"], "strider": ["nip", "c.kick"], "bellower": ["nip", "c.boom"], "gloamer": ["nip", "c.glim"], "treeloper": ["pounce", "c.swing"], "ironback": ["nip", "c.plates"]}  # a family move each, like the critters Lee raises (src/edition/company.ts)

# species, family, plain name, coat colour, temperament
def K(species, family, name, coat, temper): return dict(species=species, family=family, name=name, coat=coat, temper=temper)
KINDS = {k["species"]: k for k in [
    K("reedcat", "reedcat", "Thornpup", "#9a7a5a", "bold"), K("glass-delver", "delver", "Click beetle", "", "curious"), K("market-reedcat", "reedcat", "Market thornpup", "#c8a050", "curious"),
    K("fen-wadeskin", "wadeskin", "Pond hopper", "#6f8f5a", "gentle"),
    K("mistwing", "mistwing", "Puffwing", "", "skittish"), K("spirecrest", "mistwing", "Spirecrest", "#d8c070", "proud"), K("terrace-doe", "loftbuck", "Terrace doe", "#c8b8a0", "gentle"),
    K("coal-delver", "delver", "Coal beetle", "#4a4a52", "stubborn"), K("clay-delver", "delver", "Clay beetle", "#b0704a", "curious"),
    K("reef-brineback", "brineback", "Reef crab", "#e08a6a", "bold"), K("tide-wadeskin", "wadeskin", "Tide newt", "#5a8aa0", "curious"),
    K("sootwing", "mistwing", "Sootwing", "#5a5258", "bold"), K("cinder-hearthling", "hearthling", "Cinder pup", "#c05a30", "stubborn"),
    K("dune-strider", "strider", "Dune strider", "#d8b070", "skittish"), K("sand-brineback", "brineback", "Sand crab", "#e0c890", "gentle"),
    K("snow-strider", "strider", "Snow strider", "#e8ecf0", "proud"), K("fog-reedcat", "reedcat", "Fog cat", "#b8c0c8", "skittish"), K("cliff-bellower", "bellower", "Cliff bellower", "#8a7a6a", "stubborn"), K("plateau-ironback", "ironback", "Ironback", "#7a7a82", "stubborn"),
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
    ("gl-frostmoor", "snow", 15, ["snow-strider", "fog-reedcat"], "gl-spar6"), ("gl-frozenlake", "snow", 15, ["plateau-ironback", "cliff-bellower"], "gl-spar6"),
    ("gl-underroot", "forest", 17, ["dusk-gloamer", "spire-loper"], "gl-spar6"),
]
PIN = {"gl-puddlebrook": (18, 7)}  # Lee's first catch is on open grass, not behind the cottage roof (critter audit 14). map: (x, y), where a town wants its rustling spot to be
PLACED = PIN  # the volcano's name for the same thing
FOE_AT = [[168, 96], [196, 120], [224, 102]]

# The Critter League: five rings, one rank each. A critter enters the ring of the rank just above its own.
RANKS = ["Unranked", "Grub", "Sprout", "Flyer", "Champion", "Legend"]
# Posy, the friendly rival: she brings the team in every final, and her critters show what breeding can do. Truffle the
# thornpup and Daisy the terrace doe are parents by the third ring: Tumble the ridgecat is their baby.
# Each of her turns is (what Lee sees, what she says).
def R(before, after): return dict(who="posy", before=before, after=after)
# What Posy has noticed lately: one line before any final, the last one the story has reached (stage number, line). Her
# critters feel the grey before people do (docs/story-thread.md). Never a hint about who anybody really is.
RIVAL_NEWS = [
    (31, "Mine wouldn't go down the Greyford road today. They just sat down and growled at nothing."),
    (34, "You're the one who got Greyford's colours back! Mine will walk down that road again now."),
    (41, "Grey ships went over last night. My lot hid under the bed. So did I."),
    (50, "Mine all sleep in one big pile now. They only do that when something's coming."),
    (64, "They don't growl at the grey ships any more. They stand in front of me instead."),
    (108, "Mine sleep all over the place again, upside down, feet everywhere. That's how I know it's really over."),
]
def F(species, level, name): return dict(species=species, level=level, name=name)
RINGS = [
    dict(id="puddle-show", name="The Puddlebrook Pet Show", where="Puddlebrook green", land="puddlebrook", map="gl-puddlebrook", needs=0, gives=1, fee=5, size=2,
         blurb="Mrs Crumb judges, and she is very strict about paws on the table. Three rounds on the green. Win them all and your critter is a Grub: the first rank of the Critter League.",
         prize=dict(coin=40, item="salve"), rounds=[("First round", [F("reedcat", 3, "Biscuit")]), ("Second round", [F("fen-wadeskin", 4, "Plop"), F("market-reedcat", 4, "Marmalade")]),
                                                     ("The final", [F("reedcat", 6, "Truffle"), F("market-reedcat", 5, "Sir Scruff")])],
         tough=1.1, rival=R(("A girl with leaves in her hair waves from the far corner.", "I'm Posy, and this is Truffle. He bites. Good luck!"), ("Posy shakes Lee's hand, very seriously.", "I'll bring somebody new next time."))),
    dict(id="kite-fair", name="The Kitemeadow Fair", where="Kitemeadow, Cloudspire", land="cloudspire", map="gl-kitemeadow", needs=1, gives=2, fee=15, size=2,
         blurb="Up where the air is thin (less oxygen in every breath, so everyone tires faster). Grub-ranked critters only. Win and yours is a Sprout.",
         prize=dict(coin=90, fitting="gl-feather"), rounds=[("First round", [F("mistwing", 7, "Whoosh"), F("terrace-doe", 7, "Clover")]), ("Second round", [F("spirecrest", 8, "Duchess"), F("mistwing", 8, "Flap")]),
                                                             ("The final", [F("terrace-doe", 10, "Daisy"), F("reedcat", 9, "Truffle")])],
         tough=1.3, rival=R(("Posy again, red-cheeked from the climb.", "This is Daisy. She and Truffle share a blanket. They're best friends."), ("", "Truffle's teaching Daisy to growl. You just wait."))),
    dict(id="hammer-bout", name="The Clanghammer Bout", where="The Lower Works, Clanghammer", land="clanghammer", map="gl-lowerworks", needs=2, gives=3, fee=30, size=3,
         blurb="Held between shifts, on an anvil the size of a table. Sprout-ranked critters only. Win and yours is a Flyer.",
         prize=dict(coin=160, fitting="gl-brass"), rounds=[("First round", [F("coal-delver", 10, "Clank"), F("clay-delver", 10, "Pot")]), ("Second round", [F("coal-delver", 11, "Rivet"), F("clay-delver", 11, "Brick"), F("coal-delver", 10, "Soot")]),
                                                            ("The final", [F("ridgecat", 13, "Tumble"), F("coal-delver", 12, "The Boiler")])],
         tough=1.7, rival=R(("Posy is bouncing on her toes.", "Truffle and Daisy had a baby! Meet Tumble. Whiskers from Dad, long legs from Mum."), ("Posy scratches Tumble's ears.", "He's only little. Truffle and Daisy live in the meadows now. They send leaves."))),
    dict(id="ember-cup", name="The Ember Cup", where="Emberglen hot springs", land="emberglen", map="gl-emberglen", needs=3, gives=4, fee=50, size=3,
         blurb="Fought on warm black rock beside the springs. Flyer-ranked critters only. Win and yours is a Champion.",
         prize=dict(coin=260, fitting="gl-ember"), rounds=[("First round", [F("sootwing", 13, "Cinders"), F("cinder-hearthling", 13, "Toast")]), ("Second round", [F("cinder-hearthling", 14, "Crumpet"), F("sootwing", 14, "Smudge"), F("sootwing", 13, "Smokey")]),
                                                            ("The final", [F("emberwing", 16, "Lampwick"), F("ridgecat", 15, "Tumble"), F("cinder-hearthling", 14, "Kettle")])],
         tough=1.7, rival=R(("", "I read about crossing a puffwing with a cinder pup. So I did. This is Lampwick. He's warm!"), ("", "You're really good at this. One ring left. I'll be there."))),
    dict(id="frost-crown", name="The Frostmoor Crown", where="The frozen lake, Frostmoor", land="frostmoor", map="gl-frostmoor", needs=4, gives=5, fee=80, size=3,
         blurb="The last ring, out on the ice where the cold wind never stops. Champions only. Win, and there is no higher rank in Haloria: Legend.",
         prize=dict(coin=500, fitting="gl-frostbead"), rounds=[("First round", [F("snow-strider", 16, "Blizzard"), F("fog-reedcat", 16, "Mist")]), ("Second round", [F("cliff-bellower", 17, "Boom"), F("snow-strider", 17, "Drift"), F("fog-reedcat", 16, "Hush")]),
                                                                ("The final", [F("roarcat", 19, "Thunderpaws"), F("emberwing", 18, "Lampwick"), F("ridgecat", 18, "Tumble")])],
         tough=1.75, rival=R(("Posy has icicles on her scarf and the biggest grin on the ice.", "Last one. All three of mine are ones I bred myself. No going easy!"), ("Posy laughs so hard she sits down on the ice.", "Best bout ever. None of them ran off, did you see? Not yours, and not mine."))),
]
# Training trips: a critter at the kennel goes off for a few days to learn a trick or bring something back.
# land must be reached (LANDS below); test is the attribute it needs; trait ids are the engine's (src/kith/kith.ts TRAITS).
TRIPS = [
    dict(id="quarry-ledges", cards=['{name} has found the wobbly step. It sat on it, on purpose.'], name="The quarry ledges", land="puddlebrook", days=2, test="finesse", hard=8, minLevel=3, text="Up and down the old quarry steps until its feet never slip.", goal=dict(trait="sure-footed", text="Learn to keep its feet on any ground.")),
    dict(id="sky-trail", cards=["{name} is halfway up, and has eaten the herder's lunch."], name="The sky trail", land="cloudspire", days=2, test="grit", hard=9, minLevel=4, text="A long climb in thin air, with a herder who doesn't stop for snacks.", goal=dict(trait="long-wind", text="Learn to keep going without getting puffed out.")),
    dict(id="hammer-yards", cards=['{name} pulled its first cart all by itself. Big Ada cheered so loudly a chimney shook.', '{name} has made friends with a wheelbarrow.'], name="The hammer yards", land="clanghammer", days=3, test="might", hard=11, minLevel=7, text="Hauling carts in the Lower Works with Big Ada's crew.", goal=dict(fitting="gl-copper", text="Bring back a copper coil (a gadget part).")),
    dict(id="tide-pools", cards=['{name} got a fright from its own reflection, then said sorry to it.', '{name} is staring down a very stubborn limpet. The limpet is winning.'], name="The tide pools", land="tidewhistle", days=3, test="wits", hard=11, minLevel=9, text="Low tide uncovers the pools for a few hours. Find the pearl before the sea comes back.", goal=dict(fitting="gl-pearl", text="Bring back a tide pearl (a charm).")),
    dict(id="hot-springs", cards=['{name} has fallen asleep in the mud with only its nose showing.', '{name} was asked to leave the soup kitchen. Twice.'], name="The hot springs", land="emberglen", days=3, test="heart", hard=12, minLevel=11, text="Three days of warm mud with the spring-keepers. Very calming.", goal=dict(trait="storm-calm", text="Learn to keep calm when things go wrong.")),
    dict(id="dune-run", cards=['{name} is learning the stars. It sings to the bright ones.', '{name} slid down a dune by accident, then nine more times on purpose.', 'The caravan let {name} walk at the very front today.'], name="The dune run", land="sunmarch", days=4, test="nerve", hard=13, minLevel=13, text="Across the dunes with the night caravan, navigating by the stars.", goal=dict(fitting="gl-quartz", text="Bring back a desert quartz (a gadget part).")),
    dict(id="ice-lake", cards=['{name} has worked out how to skate. It has not worked out how to stop.', "{name} built a snow critter and won't let anyone near it.", 'Grandmother Oyun says {name} snores in tune.'], name="The frozen lake", land="frostmoor", days=4, test="grit", hard=14, minLevel=15, text="A winter camp on the ice with Grandmother Oyun's herders.", goal=dict(fitting="gl-frostbead", text="Bring back a frost bead (a charm).")),
]
# the story stage at which Lee has reached each land
LANDS = {"puddlebrook": 1, "cloudspire": 21, "clanghammer": 34, "tidewhistle": 41, "emberglen": 50, "sunmarch": 61, "frostmoor": 64}


# kinds with a painting of their own (public-godlee/battle/gl-<name>.webp), not a recoloured family figure
OWN = {"market-reedcat": "gl-market-thornpup", "spirecrest": "gl-spirecrest", "terrace-doe": "gl-terrace-doe", "coal-delver": "gl-coal-beetle", "clay-delver": "gl-clay-beetle",
       "reef-brineback": "gl-reef-crab", "tide-wadeskin": "gl-tide-newt", "sootwing": "gl-sootwing", "sand-brineback": "gl-sand-crab", "snow-strider": "gl-snow-strider", "fog-reedcat": "gl-fog-cat",
       "reedcat": "gl-thornpup", "fen-wadeskin": "gl-newt", "cinder-hearthling": "gl-hearthling", "dune-strider": "gl-strider", "cliff-bellower": "gl-bellower", "dusk-gloamer": "gl-gloamer", "spire-loper": "gl-treeloper"}


def look_of(kind):
    if kind["species"] in OWN: return OWN[kind["species"]]
    fig = FIG.get(kind["family"], "reedcat")
    return f"{fig}:{kind['coat']}" if kind["coat"] else fig


def spot_on(map_id, taken, which, open_around=7, extra=()):
    """A grass tile beside a path that nothing stands on: the `which`-th of them, spread across the map."""
    with open(os.path.join(MAPS, f"{map_id}.json")) as f: m = json.load(f)
    rows, legend = m["rows"], m["legend"]
    kind = lambda x, y: (legend.get(rows[y][x]) if 0 <= y < len(rows) and 0 <= x < len(rows[y]) else None)
    kind_s = lambda x, y: (kind(x, y) if isinstance(kind(x, y), str) else (kind(x, y) or {}).get("kind"))
    GROUND, WAYS = {"grass", "flowers", "sand", "snow", "cobble", "cavefloor", *extra}, {"path", "trail", "cobble", "plank", "cavefloor", "steps"}
    walk = GROUND | WAYS | {"exit"}
    # only tiles Lee can walk to from one of the map's ways in
    seen, todo = set(), [(x, y) for y in range(len(rows)) for x in range(len(rows[y])) if kind_s(x, y) == "exit"]
    while todo:
        x, y = todo.pop()
        if (x, y) in seen or kind_s(x, y) not in walk: continue
        seen.add((x, y)); todo.extend(((x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)))
    found = [(x, y) for y in range(2, len(rows) - 2) for x in range(2, len(rows[y]) - 2)
             if (x, y) in seen and kind_s(x, y) in GROUND and any(kind_s(x + dx, y + dy) in WAYS for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)))
             and sum(kind_s(x + dx, y + dy) in walk for dx in (-1, 0, 1) for dy in (-1, 0, 1)) >= open_around
             and all(abs(x - tx) + abs(y - ty) > 2 for tx, ty in taken)]
    if not found: return None
    first = (len(found) * (2 * which + 1)) // 4 % len(found)
    def parts(full):  # how many separate pieces the open ground falls into round everybody standing on it
        free, k = seen - full, 0
        while free:
            todo, k = [free.pop()], k + 1
            while todo:
                x, y = todo.pop()
                for t in ((x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)):
                    if t in free: free.remove(t); todo.append(t)
        return k
    was = parts(set(taken)); blocks = lambda t: parts({*taken, t}) > was  # a critter there would shut something off (the mouth of an alley, say)
    return next((t for t in found[first:] + found[:first] if not blocks(t)), found[first])


def add(G):
    """Called from part1.py once every part has added its actors and battles."""
    n, opt, choose, actor = (G[k] for k in ("n", "opt", "choose", "actor"))
    quiet = lambda m: {"stage": [f"g{i}" for i in range(1, 121) if i != 67]} if m == "gl-frostmoor" else {}  # nothing sparkles in the sad scene
    S, actors, battles = G["S"], G["actors"], G["battles"]
    for i, (m, backdrop, level, kinds, kit) in enumerate(SPOTS):
        if not os.path.exists(os.path.join(MAPS, f"{m}.json")): continue
        taken = [(a["x"], a["y"]) for a in actors if a["map"] == m]
        at = PIN.get(m) or spot_on(m, taken, i % 2)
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
                            intro=["Wild critters! Lee's Soft whistle (on the Team tab) calms one. A calm critter may make friends after the fight."],
                            won="The critters settle down", lost="The critters scatter", units=[*allies, *foes])
        S[f"wild.{m[3:]}"] = [
            n(f"Something rustles. A {a['name'].lower()}? Something small is watching Lee."),
            choose("Look closer?", opt("Creep closer", [{"battle": bid, "win": [], "lose": [n("The critters scatter. They'll be back.")]}]), opt("Leave them be", [])),
        ]
        actors.append(actor(f"wild-{m[3:]}", m, at[0], at[1], "glint", [G["run"](f"wild.{m[3:]}")], {"flag": "glKind", **quiet(m)}, "Something rustling"))
    G["cast"]["posy"] = "Posy"
    # the Critter League's rings: a signpost in each host town opens that ring
    for r in RINGS:
        taken = [(a["x"], a["y"]) for a in actors if a["map"] == r["map"]]
        at = spot_on(r["map"], taken, 1)
        if not at: continue
        S[f"ring.{r['id']}"] = [n(f"A roped ring and a chalk board: {r['name']}. Only critters in the ring: Lee calls the moves from behind the rope."), {"menu": f"tourney:{r['id']}"}]
        actors.append(actor(f"ring-{r['id']}", r["map"], at[0], at[1], "glint", [G["run"](f"ring.{r['id']}")], {"flag": "glKind", **quiet(r["map"])}, r["name"]))
    here = os.path.join(HERE, "..", "..", "data", "godlee")
    with open(os.path.join(here, "tournaments.json"), "w") as f:
        json.dump(dict(ranks=RANKS, rivalNews=[dict(since=a, text=b) for a, b in RIVAL_NEWS], events=[{**{k: v for k, v in r.items() if k not in ("map", "rounds")}, "rounds": [dict(name=nm, foes=foes) for nm, foes in r["rounds"]]} for r in RINGS]), f, indent=1); f.write("\n")
    # the wild kinds of each land: a critter on a trip there sometimes comes home with one of them (src/kith/expedition.ts)
    land_of = {"gl-puddlebrook": "puddlebrook", "gl-brookside": "puddlebrook", "gl-orchard": "puddlebrook", "gl-cloudspire": "cloudspire", "gl-kitemeadow": "cloudspire", "gl-terraces": "cloudspire",
               "gl-clanghammer": "clanghammer", "gl-lowerworks": "clanghammer", "gl-tidewhistle": "tidewhistle", "gl-mangroves": "tidewhistle", "gl-emberglen": "emberglen", "gl-blacksand": "emberglen",
               "gl-sunmarch": "sunmarch", "gl-garden": "sunmarch", "gl-frostmoor": "frostmoor", "gl-frozenlake": "frostmoor"}
    trips = [dict(t, finds=sorted({k for m, _r, _l, kinds, _k in SPOTS if land_of.get(m) == t["land"] for k in kinds})) for t in TRIPS]
    with open(os.path.join(here, "expeditions.json"), "w") as f: json.dump(dict(expeditions=trips, lands=LANDS), f, indent=1); f.write("\n")
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, "w") as f: json.dump({k: dict(name=v["name"], look=look_of(v), family=v["family"]) for k, v in KINDS.items()}, f, indent=1); f.write("\n")
