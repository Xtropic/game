"""God Lee's company (Mathew 2026-12-20: recruits must fight in the party and the army, and run the HQ).

Everyone here can join the lighthouse: the council (when they take a chair), story friends (when their part of the
story is done), and people met in the districts (ask them, once the council exists). A recruit:
  - joins with a fanfare card (flag recruited.<id>; the game adds them to the company),
  - can travel with Lee and fight beside him (Menu > Party: up to two recruits and one critter),
  - leads a company in army battles, and works a job at the lighthouse.
Writes data/godlee/company.json and wraps the district actors' talk with a "join the lighthouse" choice.
"""
import json, os

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..", "..", "data", "godlee", "company.json")

def stages(a, b): return [f"g{i}" for i in range(a, b + 1)]

# id, name, role at the lighthouse, row, skills, base job, how they join, look (map/battle figure)
# join: {"chair": id} | {"auto": condition} | {"actor": actor id, "line": what they say}
COMPANY = [
    # the council
    dict(id="brakk", name="Brakk", role="Guard captain", row="front", skills=["r.hammer", "r.shield"], job="teach", join={"chair": "brakk"}),
    dict(id="marisol", name="Captain Ami", role="Strategist", row="back", skills=["r.cannon", "r.orders"], job="scout", join={"chair": "marisol"}),
    dict(id="clatter", name="Clatter", role="Spymaster", row="back", skills=["r.jingle", "r.sling"], job="scout", join={"chair": "clatter"}),
    dict(id="snooze", name="Forewoman Snooze", role="Quartermaster", row="front", skills=["r.hammer", "r.patch"], job="craft", join={"chair": "snooze"}),
    dict(id="tansy", name="Dr Tansy Panic", role="Healer", row="back", skills=["r.tonic", "r.sling"], job="heal", join={"chair": "panic"}),
    dict(id="mayor", name="Mayor Pennyworth", role="Herald", row="back", skills=["r.speech", "r.sling"], job="trade", join={"chair": "mayor"}),
    dict(id="rootwarden", name="The Root Warden", role="Keeper of roots", row="front", skills=["r.roots", "r.shield"], job="build", join={"chair": "root"}),
    # story friends: they join when their part of the story is done
    dict(id="hetty", name="Hetty", role="Tinkerer", row="back", skills=["r.zap", "r.patch"], job="craft", join={"auto": {"flag": "glNeedle"}}),
    dict(id="doldrum", name="Harbourmistress Doldrum", role="Harbourmistress", row="back", skills=["r.cannon", "r.orders"], job="trade", join={"auto": {"flag": "glBellRung"}}),
    dict(id="grimma", name="Chief Grimma", role="Fire-keeper", row="front", skills=["r.ember", "r.hammer"], job="build", join={"auto": {"flag": "glDebateDone"}}),
    dict(id="bolli", name="Chief Bolli", role="Steam-keeper", row="back", skills=["r.steam", "r.tonic"], job="heal", join={"auto": {"flag": "glDebateDone"}}),
    dict(id="azar", name="Speedy Azar", role="Runner", row="front", skills=["r.dash", "r.sling"], job="scout", join={"auto": {"flag": "glQanat"}}),
    dict(id="oyun", name="Grandmother Oyun", role="Storyteller", row="back", skills=["r.frost", "r.tonic"], job="teach", join={"auto": {"flag": "glOyun"}}),
    dict(id="kade", name="Kade", role="Sky-boat pilot", row="front", skills=["r.dash", "r.shield"], job="scout", join={"auto": {"flag": "glForgaveKade", "stage": stages(100, 110)}}),
    dict(id="skye", name="Skye", role="Lookout", row="back", skills=["r.kite", "r.sling"], job="scout", join={"auto": {"flag": "glSkyeHome", "stage": stages(100, 110)}}),
    # people met on the road: ask them once the Lantern Council exists
    dict(id="tashi", name="Champion Tashi", role="Archery teacher", row="back", skills=["r.arrow", "r.volley"], job="teach", join={"actor": "km-archer", "line": "A lighthouse that needs an archer? I'll bring my own arrows. And my own snacks."}),
    dict(id="kiteboy", name="Pema", role="Kite-flyer", row="back", skills=["r.kite", "r.sling"], job="scout", join={"actor": "km-kite", "line": "Can I fly kites off the top of the lighthouse? Yes? I'M IN!"}),
    dict(id="founder", name="Big Ada", role="Founder", row="front", skills=["r.hammer", "r.ember"], job="build", join={"actor": "lw-foundry", "line": "You need things built? I build things. Big things. Stand back."}),
    dict(id="reefkeeper", name="Reef keeper Kai", role="Reef keeper", row="back", skills=["r.cannon", "r.tonic"], job="heal", join={"actor": "mg-kai", "line": "The reef will look after itself for a bit. I'll come. Someone has to keep you lot hydrated."}),
    dict(id="eagler", name="Bolat", role="Eagle hunter", row="back", skills=["r.arrow", "r.kite"], job="scout", join={"actor": "fl-eagle", "line": "My eagle can see a mouse from a mile up. She'll spot trouble before it spots you."}),
    dict(id="herder", name="Dorji", role="Yak herder", row="front", skills=["r.hammer", "r.shield"], job="cook", join={"actor": "te-yak", "line": "I'll come. The yaks can manage. They mostly manage me."}),
    dict(id="beachkid", name="Hekla", role="Beachcomber", row="back", skills=["r.sling", "r.steam"], job="trade", join={"actor": "bb-kid", "line": "I find things. Shiny things, useful things, sometimes a crab. Can I bring the crab?"}),
    dict(id="roya", name="Gardener Roya", role="Gardener", row="back", skills=["r.tonic", "r.roots"], job="heal", join={"actor": "gd-gardener", "line": "A herb garden by the sea? Salt wind is hard on mint. I'd better come and see to it."}),
    dict(id="saran", name="Old Saran", role="Ice fisher", row="front", skills=["r.hammer", "r.frost"], job="trade", join={"actor": "fl-fish", "line": "Forty winters on this ice. I can sit by a lighthouse for one. Bring the kettle."}),
    dict(id="hesketh", name="Old Mother Hesketh", role="Beekeeper", row="back", skills=["r.tonic", "r.jingle"], job="cook", join={"actor": "or-bees", "line": "My bees can look after the orchard. You lot look like you need honey cake."}),
    dict(id="pike", name="Farmer Pike", role="Farmer", row="front", skills=["r.hammer", "r.shield"], job="build", join={"actor": "or-farmer", "line": "I can dig, fence and lift a cow. Two out of three are useful for a lighthouse."}),
    dict(id="nell", name="Lock-keeper Nell", role="Lock-keeper", row="front", skills=["r.shield", "r.steam"], job="build", join={"actor": "lw-lock", "line": "Gates, sluices and stubborn machines. If it opens and shuts, I'm your woman."}),
    dict(id="lungten", name="Brother Lungten", role="Teacher", row="back", skills=["r.speech", "r.tonic"], job="teach", join={"actor": "te-monk", "line": "A good teacher goes where the learning is. I hear yours involves a great deal of exploding."}),
    dict(id="sonam", name="Sonam", role="Tea picker", row="back", skills=["r.sling", "r.kite"], job="trade", join={"actor": "te-picker", "line": "Only the top two leaves and a bud, every time. I'm very good at being careful. Can I come?"}),
    dict(id="dunn", name="Miller Dunn", role="Miller", row="front", skills=["r.hammer", "r.patch"], job="craft", join={"actor": "bs-mill", "line": "A mill is just gears and patience. I've plenty of both. Count me in."}),
    dict(id="moss", name="Moss", role="Cliff climber", row="back", skills=["r.dash", "r.sling"], job="scout", join={"actor": "moss", "line": "Up a lighthouse? That's just a cliff with windows. YES."}),
    dict(id="haldis", name="Haldis", role="Ropewalker", row="front", skills=["r.roots", "r.dash"], job="build", join={"actor": "haldis", "line": "A lighthouse is just a tall thing that needs a rope. Count me in."}),
]

# Each recruit's own attributes (archetype, leans): they fight, lead and work differently, and level up on their own.
# Brakk and Kade already have theirs in data/cast/attributes.json.
ARCH = {"marisol": ("commander", ["wits"], []), "clatter": ("skirmisher", ["wits"], ["might"]), "snooze": ("artisan", ["grit"], []), "tansy": ("healer", ["wits"], ["nerve"]), "mayor": ("talker", ["presence"], ["might"]), "rootwarden": ("guardian", ["grit"], ["finesse"]), "hetty": ("artisan", ["wits"], ["might"]), "doldrum": ("commander", ["presence"], []), "grimma": ("vanguard", ["might"], ["wits"]), "bolli": ("healer", ["grit"], []), "azar": ("skirmisher", ["finesse"], ["grit"]), "oyun": ("scholar", ["heart", "presence"], ["might"]), "skye": ("archer", ["nerve"], []), "tashi": ("archer", ["presence"], []), "kiteboy": ("skirmisher", ["finesse"], ["might"]), "founder": ("vanguard", ["might", "grit"], ["finesse"]), "reefkeeper": ("healer", ["heart"], []), "eagler": ("archer", ["wits"], []), "herder": ("guardian", ["heart"], ["wits"]), "beachkid": ("talker", ["finesse"], ["might"]), "haldis": ("skirmisher", ["grit"], [])}
ARCH.update({"roya": ("healer", ["heart"], []), "saran": ("guardian", ["grit"], []), "hesketh": ("healer", ["presence"], ["might"]), "pike": ("vanguard", ["might"], ["wits"]),
             "nell": ("artisan", ["grit"], []), "lungten": ("scholar", ["heart"], ["might"]), "sonam": ("skirmisher", ["finesse"], []), "dunn": ("artisan", ["might"], []), "moss": ("skirmisher", ["finesse", "nerve"], ["grit"])})

def add(G):
    """Called from part1.py once every part has added its actors."""
    say, opt, choose, iff, sett, toast = (G[k] for k in ("say", "opt", "choose", "iff", "sett", "toast"))
    actors = G["actors"]
    out = []
    for c in COMPANY:
        j = c["join"]
        e = {k: c[k] for k in ("id", "name", "role", "row", "skills", "job")}
        e["look"] = c["id"]
        SHORT = {"Forewoman Snooze": "Snooze", "Dr Tansy Panic": "Dr Panic", "Mayor Pennyworth": "The Mayor", "The Root Warden": "Root Warden",
                 "Harbourmistress Doldrum": "Doldrum", "Chief Grimma": "Grimma", "Chief Bolli": "Bolli", "Speedy Azar": "Azar",
                 "Grandmother Oyun": "Oyun", "Champion Tashi": "Tashi", "Reef keeper Kai": "Kai", "Captain Ami": "Ami"}
        e["short"] = SHORT.get(c["name"], c["name"])  # fits beside a health bar in battle
        if "chair" in j: e["when"] = {"flag": f"chair.{j['chair']}"}
        elif "auto" in j: e["when"] = j["auto"]
        else:
            e["ask"] = j["actor"]
            a = next((a for a in actors if a["id"] == j["actor"]), None)
            assert a, f"no actor {j['actor']} for recruit {c['id']}"
            e["look"] = a["look"]
            talk = a["talk"]
            a["talk"] = [iff({"flag": "chair.nan", "not": f"recruited.{c['id']}"}, [
                choose(f"{c['name']} might join the lighthouse. Ask?",
                       opt(f"Ask {c['name']} to join the lighthouse", [say(c["id"], j["line"]), sett(**{f"recruited.{c['id']}": True}),
                           toast(f"{c['name']} joins! Choose who travels with Lee in Menu > Party.")]),
                       opt("Just chat", talk))], talk)]
        if c["id"] in ARCH: e["arch"], e["up"], e["down"] = ARCH[c["id"]]
        out.append(e)
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, "w") as f: json.dump(out, f, indent=1); f.write("\n")
    for c in COMPANY:  # every recruit can speak (district speakers are already in the cast)
        G["cast"].setdefault(c["id"], c["name"])
