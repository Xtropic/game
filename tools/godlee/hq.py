"""God Lee's lighthouse works (Mathew 2026-12-20: growing the HQ is a big part of the game).

Nan's ledger by the cottage door opens the lighthouse ledger (the base panel, src/ui/basePanel.ts, run by the rules in
src/base/base.ts). Each building level costs coin, needs enough recruits (flag glRecruits, counted by the game), and
then takes days of building work by whoever is set to build. Recruits who stay at the lighthouse work a job each day
the story moves on. Levels are kept in base.lv.<id>; the game mirrors them to flags hq.<id>1..3 for the scripts here.
What each level does is applied by the game (src/edition/hq.ts, src/base/base.ts) or by the scripts here (garden, dock).
Writes data/godlee/buildings.json.
"""
import json, os

def stages(a, b): return [f"g{i}" for i in range(a, b + 1)]

# id, name, what it does per level, [(coin, recruits needed), ...], where its marker stands on the headland
BUILDINGS = [
    ("workshop", "Workshop", ["Lee's gadgets hit 15% harder.", "Gadgets hit 30% harder.", "Gadgets hit 45% harder."],
     [(80, 2), (180, 5), (320, 9)], (25, 9)),
    ("tower", "Watchtower", ["Lee sees every foe's plan in every fight, and scouts warn of a march a day earlier.", "Enemy armies come in weaker (their officers are scouted), and warnings come a day earlier again.", "Enemy armies come in weaker still, and warnings come earlier still."],
     [(100, 3), (200, 6), (350, 10)], (27, 5)),
    ("yard", "Training yard", ["Friends who travel with Lee fight two levels above him.", "Four levels above, and a third friend can travel with Lee.", "Six levels above."],
     [(70, 2), (160, 5), (300, 8)], None),
    ("kennel", "Critter kennel", ["A travelling critter fights four levels stronger.", "Eight levels stronger.", "Twelve levels stronger."],
     [(60, 1), (150, 4), (280, 8)], (5, 13)),
    ("hall", "Council hall", ["Two council calls a fight instead of one.", "Three council calls a fight."],
     [(150, 4), (300, 8)], (14, 14)),
    ("garden", "Herb garden", ["Pick 20 coin of herbs each time Lee's story moves on.", "40 coin and a salve.", "60 coin and two salves."],
     [(50, 1), (120, 4), (220, 7)], (22, 4)),
    ("dock", "Ami's dock", ["Captain Ami's boat sails Lee to any land he has been to, and back."],
     [(120, 3)], (18, 19)), # on the wide end of the jetty: at (16, 18) it shut the only way to Kade's boat
]

# jobs done at each building (src/cast/attributes.ts JOBS), a line about it, and days of building work per level
WORKS = {
    "workshop": (["craft"], "Lee's workbench, grown into a proper workshop. Crafters here make bandages while Lee is away.", [3, 7, 12]),
    "tower": (["scout"], "A lookout over the sea roads. Scouts here bring back coin they find, and news of what's coming.", [3, 7, 12]),
    "yard": (["teach"], "A ring of sand and practice posts. Teachers here drill everyone who stays at the lighthouse.", [3, 6, 11]),
    "kennel": (["kith"], "Warm straw, water bowls and room to run. A keeper here raises the critters who stay home.", [2, 6, 10]),
    "hall": (["cook"], "A long table under the lamp, and a kitchen that never goes cold. A good cook lifts everybody's work.", [5, 10]),
    "garden": (["heal"], "Mint, thyme and feverfew in rows. Healers here make honey salve.", [2, 5, 9]),
    "dock": (["trade"], "A jetty for Captain Ami's boat. Traders here sell what the lighthouse makes for coin.", [4]),
}
RECIPES = {"bandage": {"level": 1, "work": 4, "supplies": 0, "in": "workshop"}, "salve": {"level": 1, "work": 5, "supplies": 0, "in": "garden"}}


def write_buildings():
    out = {}
    for bid, name, gives, levels, _ in BUILDINGS:
        jobs, note, work = WORKS[bid]
        lv = [dict(name="Not built yet", coin=0, supplies=0, work=0, gives="Nothing yet.")]
        for k, (coin, need) in enumerate(levels):
            lv.append(dict(name=name if len(levels) == 1 else f"{name}, level {k + 1}", coin=coin, supplies=0, work=work[k], recruits=need, gives=gives[k]))
        out[bid] = dict(name=name, note=note, jobs=jobs, levels=lv)
    path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "data", "godlee", "buildings.json")
    with open(path, "w") as f: json.dump({"buildings": out, "recipes": RECIPES}, f, indent=1); f.write("\n")


HQ_STAGES = stages(30, 69) + stages(100, 110)
# Ami's boat: where it lands in each land, and which stages mean Lee has been there
DOCK = [("gl-puddlebrook", "Puddlebrook", 16, 12, 30), ("gl-greyvillage", "Greyford", 2, 8, 34), ("gl-cloudspire", "Cloudspire", 16, 21, 30),
        ("gl-clanghammer", "Clanghammer", 2, 11, 35), ("gl-tidewhistle", "Tidewhistle", 2, 12, 41),
        ("gl-emberglen", "Emberglen", 16, 21, 50), ("gl-sunmarch", "Sunmarch", 2, 10, 61), ("gl-frostmoor", "Frostmoor", 15, 20, 64)]


def add(G):
    say, n, run, goto, sett, toast, iff, opt, choose, fade = (G[k] for k in ("say", "n", "run", "goto", "sett", "toast", "iff", "opt", "choose", "fade"))
    mood = G["mood"]
    S, actors, actor = G["S"], G["actors"], G["actor"]
    LH = "gl-lighthouse"

    write_buildings()
    S["hqWorks"] = [
        iff({"flag": "glLedgerTold"}, [], [
            n("Nan's ledger: everything the lighthouse could be. A building costs coin, needs enough people, and takes days to build."),
            n("Friends who stay at the lighthouse work each day: building, trading, crafting, teaching. Jobs are on the ledger's second page."),
            n("And the Kingdom page: every realm Lee has helped now stands with the lighthouse and sends coin. The Grey Armada holds forts beside them. Build walls, choose who guards each realm, and march on the forts."),
            n("From the top of the tower at night, every land at peace is one more light."),
            n("Critters who make friends with Lee live at the kennel: the ledger has pages to raise, train, pair up and send them on trips."),
            sett(glLedgerTold=True)]),
        # the first time Lee opens the ledger after marching on a friend (rifts.py)
        *[iff({"flag": f"kd.broken.{k}", "not": "glNanSaid"}, [mood("sad"), n("Nan is reading the page over his shoulder."), say("nan", "You can take a place, Lee. You can't take a friend."), sett(glNanSaid=True), mood("")]) for k in ("cloudspire", "clanghammer", "emberglen", "sunmarch")],
        {"menu": "base"},
    ]
    actors.append(actor("hq-works", LH, 10, 6, "glint", [run("hqWorks")], {"stage": HQ_STAGES, "flag": "chair.nan"}, "Nan's ledger"))

    # markers for what's been built (a glint with the building's name; the garden and dock do things when used)
    for bid, name, gives, levels, at in BUILDINGS:
        if not at: continue
        talk = {"garden": [run("hqGarden")], "dock": [run("hqDock")]}.get(bid, [n(f"The {name.lower()}. {gives[0]}")])
        if bid in ("workshop", "tower", "kennel"):
            talk = [n(f"The {name.lower()}."), *[iff({"flag": f"hq.{bid}{k}", "not": f"hq.{bid}{k + 1}"}, [n(f"Level {k}. {gives[k - 1]}")]) for k in range(1, len(levels) + 1)]]
        actors.append(actor(f"hq-b-{bid}", LH, at[0], at[1], "glint", talk, {"stage": HQ_STAGES, "flag": f"hq.{bid}1"}, name))

    # the herb garden: once a chapter (each story stage)
    pick = []
    for k, (coin, salves) in enumerate([(20, 0), (40, 1), (60, 2)], 1):
        gift = [{"pay": -coin, "then": []}] + ([{"add": {"have.salve": salves}}, toast(f"{salves} salve{'s' if salves > 1 else ''} into the pack.")] if salves else [])
        pick.append(iff({"flag": f"hq.garden{k}", "not": f"hq.garden{k + 1}"}, gift))
    S["hqGarden"] = [
        iff({"sameStage": "hq.picked"}, [n("Nothing ready yet. The herbs grow back by the next time Lee's story moves on.")],
            [n("The herb garden is full of mint, thyme and feverfew. Lee picks what's ready and sells it to the stores."), *pick, {"mark": "hq.picked"}]),
    ]

    # Ami's dock: sail to any land Lee has been to
    dests = []
    for m, name, x, y, after in DOCK:
        dests.append(opt(f"Sail to {name}", [fade(f"Captain Ami's boat sails for {name}."), goto(m, x, y, "down")]))
        dests[-1]["when"] = {"stage": [s for s in HQ_STAGES if int(s[1:]) >= after]}
    dests.append(opt("Not now", []))
    S["hqDock"] = [say("marisol", "Where to, mate? She's quick as, and she never gets seasick. I do, but she doesn't."), choose("Where should Ami's boat go?", *dests)]
    S["hqDockBack"] = [say("marisol", "Back to the lighthouse, mate?"), choose("Sail home?", opt("Yes, back to the lighthouse", [fade("Back across the water to the lighthouse."), goto(LH, 16, 17, "up")]), opt("Not yet", []))]
    for m, name, x, y, after in DOCK:
        side = -1 if m == "gl-tidewhistle" else 1  # Tidewhistle's jetty is one tile wide: the boat waits on its sea side, or Lee can never get ashore
        actors.append(actor(f"hq-boat-{m}", m, x + side, y, "glint", [run("hqDockBack")], {"stage": HQ_STAGES, "flag": "hq.dock1"}, "Ami's boat"))
