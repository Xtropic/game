"""God Lee's lighthouse works (Mathew 2026-12-20: growing the HQ is a big part of the game).

Nan's ledger by the cottage door lists what the lighthouse can build. Each building needs coin AND enough recruits
(people who have joined: flag glRecruits, counted by the game), and has up to three levels (flags hq.<id>1..3).
What each level does is applied by the game (src/edition/hq.ts) or by the scripts here (garden, dock).
"""

def stages(a, b): return [f"g{i}" for i in range(a, b + 1)]

# id, name, what it does per level, [(coin, recruits needed), ...], where its marker stands on the headland
BUILDINGS = [
    ("workshop", "Workshop", ["Lee's gadgets hit 15% harder.", "Gadgets hit 30% harder.", "Gadgets hit 45% harder."],
     [(80, 2), (180, 5), (320, 9)], (25, 8)),
    ("tower", "Watchtower", ["Lee sees every foe's plan in every fight.", "Enemy armies come in weaker (their officers are scouted).", "Enemy armies come in weaker still."],
     [(100, 3), (200, 6), (350, 10)], (27, 5)),
    ("yard", "Training yard", ["Friends who travel with Lee fight two levels above him.", "Four levels above.", "Six levels above."],
     [(70, 2), (160, 5), (300, 8)], None),
    ("kennel", "Critter kennel", ["A travelling critter fights four levels stronger.", "Eight levels stronger.", "Twelve levels stronger."],
     [(60, 1), (150, 4), (280, 8)], (5, 9)),
    ("hall", "Council hall", ["Two council calls a fight instead of one.", "Three council calls a fight."],
     [(150, 4), (300, 8)], None),
    ("garden", "Herb garden", ["Pick 20 coin of herbs once each chapter.", "40 coin and a salve.", "60 coin and two salves."],
     [(50, 1), (120, 4), (220, 7)], (22, 4)),
    ("dock", "Ami's dock", ["Captain Ami's boat sails Lee to any land he has been to, and back."],
     [(120, 3)], (16, 18)),
]

HQ_STAGES = stages(30, 69) + stages(100, 110)
# Ami's boat: where it lands in each land, and which stages mean Lee has been there
DOCK = [("gl-puddlebrook", "Puddlebrook", 16, 12, 30), ("gl-cloudspire", "Cloudspire", 16, 21, 30),
        ("gl-clanghammer", "Clanghammer", 2, 11, 37), ("gl-tidewhistle", "Tidewhistle", 2, 12, 44),
        ("gl-emberglen", "Emberglen", 16, 21, 54), ("gl-sunmarch", "Sunmarch", 2, 10, 63), ("gl-frostmoor", "Frostmoor", 15, 20, 66)]


def add(G):
    say, n, run, goto, sett, toast, iff, opt, choose, fade = (G[k] for k in ("say", "n", "run", "goto", "sett", "toast", "iff", "opt", "choose", "fade"))
    S, actors, actor = G["S"], G["actors"], G["actor"]
    LH = "gl-lighthouse"

    opts = []
    for bid, name, gives, levels, _ in BUILDINGS:
        for k, (coin, need) in enumerate(levels, 1):
            when = {"not": f"hq.{bid}{k}"}
            if k > 1: when["flag"] = f"hq.{bid}{k - 1}"
            label = f"{name}{'' if len(levels) == 1 else f' (level {k})'}: {coin} coin, needs {need} recruit{'s' if need != 1 else ''}"
            opts.append(dict(label=label, hint=gives[k - 1], when=when, do=[
                iff({"atLeast": {"glRecruits": need}}, [
                    {"pay": coin, "then": [sett(**{f"hq.{bid}{k}": True}), {"add": {"glBuilt": 1}},
                                           toast(f"Built: {name}{'' if len(levels) == 1 else f' level {k}'}! {gives[k - 1]}")],
                     "else": [n("Not enough coin yet. Traders, Brain Sparks and fights all earn coin.")]},
                ], [n(f"The {name.lower()} needs {need} recruit{'s' if need != 1 else ''} to build and run it. Ask people you meet to join the lighthouse.")]),
            ]))
    opts.append(dict(label="Not now", do=[]))
    S["hqWorks"] = [
        n("Nan's ledger: everything the lighthouse could be. Every building costs coin, and needs enough people to run it."),
        n("Recruits so far: they join when they take a council chair, when Lee helps their town, or when he asks them."),
        choose("What should the lighthouse build?", *opts),
    ]
    actors.append(actor("hq-works", LH, 10, 6, "glint", [run("hqWorks")], {"stage": HQ_STAGES, "flag": "chair.nan"}, "Nan's ledger: build"))

    # markers for what's been built (a glint with the building's name; the garden and dock do things when used)
    for bid, name, gives, levels, at in BUILDINGS:
        if not at: continue
        talk = {"garden": [run("hqGarden")], "dock": [run("hqDock")]}.get(bid, [n(f"The {name.lower()}. {gives[0]}")])
        if bid in ("workshop", "tower", "kennel"):
            talk = [n(f"The {name.lower()}."), *[iff({"flag": f"hq.{bid}{k}", "not": f"hq.{bid}{k + 1}"}, [n(f"Level {k}. {' '.join(gives[:k])}")]) for k in range(1, len(levels) + 1)]]
        actors.append(actor(f"hq-b-{bid}", LH, at[0], at[1], "glint", talk, {"stage": HQ_STAGES, "flag": f"hq.{bid}1"}, name))

    # the herb garden: once a chapter (each story stage)
    pick = []
    for k, (coin, salves) in enumerate([(20, 0), (40, 1), (60, 2)], 1):
        gift = [{"pay": -coin, "then": []}] + ([{"add": {"have.salve": salves}}, toast(f"{salves} salve{'s' if salves > 1 else ''} into the pack.")] if salves else [])
        pick.append(iff({"flag": f"hq.garden{k}", "not": f"hq.garden{k + 1}"}, gift))
    S["hqGarden"] = [
        iff({"sameStage": "hq.picked"}, [n("Nothing ready yet. The herbs grow back by the next chapter.")],
            [n("The herb garden is full of mint, thyme and feverfew. Lee picks what's ready and sells it to the stores."), *pick, {"mark": "hq.picked"}]),
    ]

    # Ami's dock: sail to any land Lee has been to
    dests = []
    for m, name, x, y, after in DOCK:
        dests.append(opt(f"Sail to {name}", [fade(f"Captain Ami's boat sails for {name}."), goto(m, x, y, "down")]))
        dests[-1]["when"] = {"stage": [s for s in HQ_STAGES if int(s[1:]) >= after]}
    dests.append(opt("Not now", []))
    S["hqDock"] = [say("marisol", "Where to, Lee? She's quick, and she doesn't get seasick. I do, but she doesn't."), choose("Where should Ami's boat go?", *dests)]
    S["hqDockBack"] = [say("marisol", "Back to the lighthouse?"), choose("Sail home?", opt("Yes, back to the lighthouse", [fade("Back across the water to the lighthouse."), goto(LH, 16, 17, "up")]), opt("Not yet", []))]
    for m, name, x, y, after in DOCK:
        actors.append(actor(f"hq-boat-{m}", m, x + 1, y, "glint", [run("hqDockBack")], {"stage": HQ_STAGES, "flag": "hq.dock1"}, "Ami's boat"))
