"""God Lee's treasures (Mathew 2026-12-21: the open world is about finding things you can use in your base and army).

Each one is hidden in a quiet place, can't be bought, has a true fact on it, and does something for the kingdom or the
critters (src/edition/kingdom.ts, src/edition/company.ts read the have.<id> flags). Writes the items into
data/gear/items.json as treasures (shown in Menu > Items) and adds a glint for each.
"""
import json, os
from critters import spot_on

HERE = os.path.dirname(os.path.abspath(__file__))
ITEMS = os.path.join(HERE, "..", "..", "data", "gear", "items.json")

# id, name, map, what Lee finds (a true fact), what it does
TREASURES = [
    ("tr-compass", "Tuned compass", "gl-skytrail",
     "An old brass compass. Its needle is a tiny magnet that lines up with the Earth's own magnetic field, so it always points to magnetic north.",
     "Kingdom: scouts see an Armada march one day sooner."),
    ("tr-basalt", "Basalt column", "gl-springcave",
     "A six-sided stone pillar. Lava that cools slowly shrinks and cracks into columns like this, the way mud cracks as it dries.",
     "Kingdom: every realm's walls stand stronger (+2 defence)."),
    ("tr-atlas", "Sunken atlas page", "gl-sunken",
     "A page from a very old atlas. Old map makers drew the coasts they had sailed and left the rest blank, or drew sea serpents in it.",
     "Kingdom: marches on Armada forts go better (+1 attack)."),
    ("tr-lamp", "Qanat clay lamp", "gl-qanat",
     "A little clay oil lamp. The people who dug qanats worked by lamplight; if the flame shrank, there was too little air and it was time to climb out.",
     "Kingdom: the realms send a quarter more coin."),
    ("tr-meteorite", "Meteorite chip", "gl-frozenlake",
     "A heavy black stone with a crust like burnt toffee. Most meteorites are rock; some are mostly iron and nickel from deep inside a broken asteroid.",
     "Critters: the critter travelling with Lee fights two levels stronger."),
    ("tr-honeycomb", "Wild honeycomb", "gl-orchard",
     "Wax cells, every one a hexagon. Bees build hexagons because they fit together with no gaps and use the least wax.",
     "Critters: a critter offered a treat is more likely to make friends."),
]


def add(G):
    n, sett, toast, actor, iff = (G[k] for k in ("n", "sett", "toast", "actor", "iff"))
    S, actors = G["S"], G["actors"]
    with open(ITEMS) as f: data = json.load(f)
    for tid, name, m, fact, does in TREASURES:
        data["items"][tid] = dict(name=name, heal=0, who="one", text=f"{fact} {does}", treasure=True)
        taken = [(a["x"], a["y"]) for a in actors if a["map"] == m]
        at = (5, 17) if tid == "tr-honeycomb" else spot_on(m, taken, 0, open_around=4, extra=("plank", "bridge"))  # the honeycomb: under the orchard's hives
        assert at, f"no spot for {tid} in {m}"
        S[f"find.{tid}"] = [n(f"Something is tucked out of sight here. Lee digs it out: a {name.lower()}!"), n(fact),
                            sett(**{f"have.{tid}": 1}), toast(f"Treasure: {name}. {does} (Menu > Items)")]
        actors.append(actor(f"treasure-{tid}", m, at[0], at[1], "glint", [G["run"](f"find.{tid}")], {"not": f"have.{tid}"}, "Something glinting"))
    with open(ITEMS, "w") as f: json.dump(data, f, indent=2, ensure_ascii=False); f.write("\n")
