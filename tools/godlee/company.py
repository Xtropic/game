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
    dict(id="hetty", name="Hetty", role="Tinkerer", row="back", skills=["r.zap", "r.patch"], job="craft", join={"auto": {"flag": ["glGaveHetty", "glHettyDone"]}}),
    dict(id="doldrum", name="Harbourmistress Doldrum", role="Harbourmistress", row="back", skills=["r.cannon", "r.orders"], job="trade", join={"auto": {"flag": "glBellRung"}}),
    dict(id="grimma", name="Chief Grimma", role="Fire-keeper", row="front", skills=["r.ember", "r.hammer"], job="build", join={"auto": {"flag": "glDebateDone"}}),
    dict(id="bolli", name="Chief Bolli", role="Steam-keeper", row="back", skills=["r.steam", "r.tonic"], job="heal", join={"auto": {"flag": "glDebateDone"}}),
    dict(id="azar", name="Speedy Azar", role="Runner", row="front", skills=["r.dash", "r.sling"], job="scout", join={"auto": {"flag": "glQanat"}}),
    dict(id="oyun", name="Grandmother Oyun", role="Storyteller", row="back", skills=["r.frost", "r.tonic"], job="teach", join={"auto": {"flag": "glOyun"}}),
    dict(id="kade", name="Kade", role="Sky-boat pilot", row="front", skills=["r.dash", "r.shield"], job="scout", join={"auto": {"flag": "glForgaveKade", "stage": stages(100, 110)}}),
    dict(id="skye", name="Skye", role="Lookout", row="back", skills=["r.kite", "r.sling"], job="scout", join={"auto": {"flag": "glSkyeHome", "stage": stages(100, 110)}}),
    # people met on the road: ask them once the Lantern Council exists
    dict(id="tashi", name="Champion Tashi", role="Archery teacher", row="back", skills=["r.arrow", "r.volley"], job="teach", join={"actor": "km-archer", "line": "There were grey ships over the Clash, and all I had to shoot at was a straw target. I'm not missing the next one. I'll bring my own arrows. And my own snacks."}),
    dict(id="kiteboy", name="Pema", role="Kite-flyer", row="back", skills=["r.kite", "r.sling"], job="scout", join={"actor": "km-kite", "line": "From the top of a lighthouse I'd see a grey ship before ANYBODY. And I could fly kites off it. Yes? I'M IN!"}),
    dict(id="founder", name="Big Ada", role="Founder", row="front", skills=["r.hammer", "r.ember"], job="build", join={"actor": "lw-foundry", "line": "A lamp that's been dark a hundred years, and you've got it going? You'll need somebody who can keep it standing. I build big things. Stand back."}),
    dict(id="reefkeeper", name="Reef keeper Kai", role="Reef keeper", row="back", skills=["r.cannon", "r.tonic"], job="heal", join={"actor": "mg-kai", "line": "Wherever a grey ship drops its anchor, the reef goes pale. I can't stop ships from here. You might. I'll come. Someone has to keep you lot hydrated."}),
    dict(id="eagler", name="Bolat", role="Eagle hunter", row="back", skills=["r.arrow", "r.kite"], job="scout", join={"actor": "fl-eagle", "line": "My eagle won't fly east any more. She doesn't like what's in the sky. She can see a mouse from a mile up. Let her keep watch for you."}),
    dict(id="herder", name="Dorji", role="Yak herder", row="front", skills=["r.yakcharge", "r.shield"], job="cook", join={"actor": "te-yak", "line": "The yaks smelled those grey ships before I saw them. Somebody ought to be ready, next time. I'll come. The yaks can manage. They mostly manage me."}),
    dict(id="beachkid", name="Hekla", role="Beachcomber", row="back", skills=["r.sling", "r.steam"], job="trade", join={"actor": "bb-kid", "line": "I find things. It used to be shells. Now it's bits of grey ship. You should have somebody who looks. Can I bring the crab?"}),
    dict(id="roya", name="Gardener Roya", role="Gardener", row="back", skills=["r.tonic", "r.roots"], job="heal", join={"actor": "gd-gardener", "line": "A place that's fighting the grey ought to have a garden in it. But salt wind is hard on mint. I'd better come and see to it."}),
    dict(id="saran", name="Old Saran", role="Ice fisher", row="front", skills=["r.hammer", "r.frost"], job="trade", join={"actor": "fl-fish", "line": "Forty winters I've sat out here with one little lamp. I'd like to sit by a big one, while there's folk lost in the dark. Bring the kettle."}),
    dict(id="hesketh", name="Old Mother Hesketh", role="Beekeeper", row="back", skills=["r.tonic", "r.jingle"], job="cook", join={"actor": "or-bees", "line": "My bees went quiet the day the grey ships came over. They know. I'd sooner be where somebody's doing something about it. You lot look like you need honey cake."}),
    dict(id="pike", name="Farmer Pike", role="Farmer", row="front", skills=["r.pitchfork", "r.shield"], job="build", join={"actor": "or-farmer", "line": "Those grey ships went right over my barn. I'm not sitting here waiting for them to come back. I can dig, fence and lift a cow. Two out of three are useful for a lighthouse."}),
    dict(id="nell", name="Lock-keeper Nell", role="Lock-keeper", row="front", skills=["r.shield", "r.steam"], job="build", join={"actor": "lw-lock", "line": "All my life I've kept this gate, and those grey ships just flew over the top of it. I'd like to be some use. If it opens and shuts, I'm your woman."}),
    dict(id="lungten", name="Brother Lungten", role="Teacher", row="back", skills=["r.speech", "r.tonic"], job="teach", join={"actor": "te-monk", "line": "Frightened people stop asking questions. I should like to be somewhere they haven't stopped. I hear your questions involve a great deal of exploding."}),
    dict(id="sonam", name="Sonam", role="Tea picker", row="back", skills=["r.sling", "r.kite"], job="trade", join={"actor": "te-picker", "line": "Nobody likes picking on the high rows now, in case the ships come back. I'd be braver with a big light on. And I'm very good at being careful. Can I come?"}),
    dict(id="dunn", name="Miller Dunn", role="Miller", row="front", skills=["r.hammer", "r.patch"], job="craft", join={"actor": "bs-mill", "line": "I can see your lamp from my top window. First night in my life I could. A lamp that turns is just gears and patience, and I've plenty of both. Count me in."}),
    dict(id="moss", name="Moss", role="Cliff climber", row="back", skills=["r.dash", "r.sling"], job="scout", join={"actor": "moss", "line": "That's YOUR light? The one we can see from up here? A lighthouse is just a cliff with windows. YES. I'm coming."}),
    dict(id="haldis", name="Haldis", role="Ropewalker", row="front", skills=["r.roots", "r.dash"], job="build", join={"actor": "haldis", "line": "When the fog's in, your lamp's the only thing we can see from up here. I'd like it to stay lit. A lighthouse is just a tall thing that needs a rope. Count me in."}),
    # people from the story (quests.py STORY: they wait where it happened, and join after a few words)
    dict(id="crumb", name="Mrs Crumb", role="Cook", row="back", skills=["r.tonic", "r.sling"], job="cook", look="baker", join={"auto": {"flag": "met.crumb"}}),
    dict(id="clem", name="Well-digger Clem", role="Well-digger", row="front", skills=["r.bucket", "r.hammer"], job="build", look="sunny", join={"auto": {"flag": "met.clem"}}),
    dict(id="tock", name="Stoker Tock", role="Engine stoker", row="front", skills=["r.steam", "r.hammer"], job="craft", look="riveter", join={"auto": {"flag": "met.tock"}}),
    dict(id="wren", name="Keeper Wren", role="Critter keeper", row="back", skills=["r.tonic", "r.roots"], job="kith", look="wren", join={"auto": {"flag": "met.wren"}}),
    dict(id="flick", name="Flick", role="Sky-boat racer", row="back", skills=["r.kite", "r.dash"], job="scout", look="kid", join={"auto": {"flag": "met.flick"}}),
    dict(id="lhamo", name="Master Lhamo", role="Tea master", row="back", skills=["r.speech", "r.tonic"], job="teach", look="hettymum", join={"auto": {"flag": "met.lhamo"}}),
    dict(id="gale", name="Gale", role="Rigger", row="front", skills=["r.shield", "r.cannon"], job="build", look="greysailor", join={"auto": {"flag": "met.gale"}}),
    dict(id="bjarki", name="Bjarki", role="Messenger", row="back", skills=["r.dash", "r.sling"], job="scout", look="kid", join={"auto": {"flag": "met.bjarki"}}),
    dict(id="sigga", name="Spring-keeper Sigga", role="Spring-keeper", row="back", skills=["r.steam", "r.tonic"], job="heal", look="tidewhistler2", join={"auto": {"flag": "met.sigga"}}),
    dict(id="shirin", name="Camel-master Shirin", role="Camel-master", row="front", skills=["r.dash", "r.orders"], job="trade", look="sunny", join={"auto": {"flag": "met.shirin"}}),
    dict(id="kaveh", name="Old Kaveh", role="Qanat digger", row="front", skills=["r.hammer", "r.roots"], job="build", look="fisher", join={"auto": {"flag": "met.kaveh"}}),
    dict(id="temur", name="Temur", role="Hound-keeper", row="back", skills=["r.frost", "r.sling"], job="kith", look="tidewhistler1", join={"auto": {"flag": "met.temur"}}),
    dict(id="fenwick", name="Sergeant Fenwick", role="Drill sergeant", row="front", skills=["r.orders", "r.shield"], job="teach", look="scout", join={"auto": {"flag": "met.fenwick"}}),
    dict(id="tam", name="Tam", role="Gate guard", row="front", skills=["r.salute", "r.sling"], job="build", look="gloamguard", join={"auto": {"flag": "met.tam"}}),
    dict(id="bertram", name="Big Bertram", role="Strongman", row="front", skills=["r.flex", "r.lift"], job="build", look="bertram", join={"auto": {"flag": "met.bertram"}}),
    # more people in the districts, each with a favour to ask (quests.py)
    dict(id="mo", name="Mo", role="Isopod trainer", row="back", skills=["r.sling", "r.jingle"], job="kith", join={"actor": "hb-mo", "line": "Zoom rolls up in a ball whenever a grey ship goes over. I bet he wouldn't, next to a lamp that big. Where I go, he goes. In a jar. With a leaf."}),
    dict(id="peg", name="Postwoman Peg", role="Postwoman", row="back", skills=["r.dash", "r.speech"], job="trade", look="hettymum", join={"actor": "q-peg", "line": "My letters keep coming back. \"Nobody answers.\" I'd like to work with folk who'll go and find out why. And your post will be on time. Even the ones that smell funny."}),
    dict(id="fizz", name="Fizz", role="Apprentice engineer", row="back", skills=["r.zap", "r.patch"], job="craft", look="kid", join={"actor": "q-fizz", "line": "The foreman says I'm too small to help with the grey ships. You're not much bigger than me! I'll build you something bigger than the foreman."}),
    dict(id="oona", name="Net-mender Oona", role="Net-mender", row="back", skills=["r.patch", "r.cannon"], job="craft", look="tidewhistler2", join={"actor": "q-oona", "line": "The boats won't stay out after dark now. They might, with your lamp lit. A net's only holes tied together, and so's a team. I'm in."}),
    dict(id="katla", name="Katla", role="Glacier guide", row="front", skills=["r.frost", "r.shield"], job="scout", look="hettymum", join={"actor": "q-katla", "line": "Folk used to ask me the way up the mountain. Now they ask me the way out. I'd sooner lead them somewhere with a light on. Lead on."}),
    dict(id="nasrin", name="Star-reader Nasrin", role="Navigator", row="back", skills=["r.orders", "r.arrow"], job="scout", look="sunny", join={"actor": "q-nasrin", "line": "There's a patch of sky, over in the east, where the stars have gone dim. I want to be with somebody who's asking why. And your ships will never get lost again. Not on a clear night, anyway."}),
    dict(id="bahram", name="Ice-keeper Bahram", role="Storekeeper", row="front", skills=["r.frost", "r.hammer"], job="cook", join={"actor": "gd-ice", "line": "When the well stopped, people came to me for ice, and I nearly ran out. The next town might not have an ice house. Cold stores, fresh food, ice for sore heads. I'm coming."}),
    dict(id="solongo", name="Solongo", role="Throat singer", row="back", skills=["r.jingle", "r.speech"], job="teach", join={"actor": "fl-sing", "line": "Everyone's gone quiet since the grey ships came. I don't do quiet. Two notes at once, from one throat. Wait till your lot hear it. I'll come."}),
    dict(id="tenzin", name="Brother Tenzin", role="Tea brewer", row="back", skills=["r.tonic", "r.steam"], job="cook", join={"actor": "te-boil", "line": "A light that big brings in anyone who's lost. They'll be cold, and they'll want tea. Your lighthouse should have good tea and good answers. I'll bring the kettle."}),
    dict(id="yangchen", name="Yangchen", role="Herder", row="front", skills=["r.shield", "r.kite"], job="cook", join={"actor": "km-herder", "line": "My calf is safe, thanks to you. Somebody else's isn't, tonight. I'd like to help you with the next one. Butter tea for the whole lighthouse, then!"}),
    dict(id="bramble", name="Bramble", role="Cider-maker", row="front", skills=["r.hammer", "r.tonic"], job="craft", look="sunny", join={"actor": "q-bramble", "line": "The press works! So I'm not needed here, and you've got people turning up hungry. I'll come and make juice for your lot. Apple, mostly. Sometimes pear."}),
]

# Each recruit's own attributes (archetype, leans): they fight, lead and work differently, and level up on their own.
# Brakk and Kade already have theirs in data/cast/attributes.json.
ARCH = {"marisol": ("commander", ["wits"], []), "clatter": ("skirmisher", ["wits"], ["might"]), "snooze": ("artisan", ["grit"], []), "tansy": ("healer", ["wits"], ["nerve"]), "mayor": ("talker", ["presence"], ["might"]), "rootwarden": ("guardian", ["grit"], ["finesse"]), "hetty": ("artisan", ["wits"], ["might"]), "doldrum": ("commander", ["presence"], []), "grimma": ("vanguard", ["might"], ["wits"]), "bolli": ("healer", ["grit"], []), "azar": ("skirmisher", ["finesse"], ["grit"]), "oyun": ("scholar", ["heart", "presence"], ["might"]), "skye": ("archer", ["nerve"], []), "tashi": ("archer", ["presence"], []), "kiteboy": ("skirmisher", ["finesse"], ["might"]), "founder": ("vanguard", ["might", "grit"], ["finesse"]), "reefkeeper": ("healer", ["heart"], []), "eagler": ("archer", ["wits"], []), "herder": ("guardian", ["heart"], ["wits"]), "beachkid": ("talker", ["finesse"], ["might"]), "haldis": ("skirmisher", ["grit"], [])}
ARCH.update({"roya": ("healer", ["heart"], []), "saran": ("guardian", ["grit"], []), "hesketh": ("healer", ["presence"], ["might"]), "pike": ("vanguard", ["might"], ["wits"]),
             "nell": ("artisan", ["grit"], []), "lungten": ("scholar", ["heart"], ["might"]), "sonam": ("skirmisher", ["finesse"], []), "dunn": ("artisan", ["might"], []), "moss": ("skirmisher", ["finesse", "nerve"], ["grit"])})
ARCH.update({"crumb": ("keeper", ["heart"], ["finesse"]), "clem": ("guardian", ["grit"], []), "tock": ("artisan", ["might"], ["presence"]), "wren": ("keeper", ["heart"], ["might"]),
             "flick": ("rider", ["finesse"], ["grit"]), "lhamo": ("scholar", ["wits"], ["might"]), "gale": ("guardian", ["grit"], ["presence"]), "bjarki": ("skirmisher", ["finesse"], ["grit"]),
             "sigga": ("healer", ["heart"], []), "shirin": ("rider", ["nerve"], []), "kaveh": ("artisan", ["grit"], ["finesse"]), "temur": ("keeper", ["heart"], []),
             "fenwick": ("commander", ["presence"], ["finesse"]), "tam": ("guardian", ["grit"], ["wits"]), "bertram": ("vanguard", ["might", "grit"], ["finesse"]),
             "mo": ("keeper", ["heart"], ["might"]), "peg": ("talker", ["presence"], []), "fizz": ("artisan", ["wits"], ["might"]), "oona": ("artisan", ["finesse"], []),
             "katla": ("guardian", ["nerve"], []), "nasrin": ("scholar", ["wits"], []), "bahram": ("keeper", ["grit"], []), "solongo": ("singer", ["presence"], ["might"]),
             "tenzin": ("healer", ["heart"], ["might"]), "yangchen": ("guardian", ["heart"], []), "bramble": ("vanguard", ["might"], ["wits"])})
# recruits with a painting of their own (art/recruits/cutrecruits.py writes this): the same picture on the map, in
# the portrait and in battle
_LOOKS = os.path.join(HERE, "recruit_looks.json")
RC_LOOK = json.load(open(_LOOKS)) if os.path.exists(_LOOKS) else {}
for _c in COMPANY:
    if _c["id"] in RC_LOOK: _c["look"] = RC_LOOK[_c["id"]]

def add(G):
    """Called from part1.py once every part has added its actors."""
    say, opt, choose, iff, sett, toast = (G[k] for k in ("say", "opt", "choose", "iff", "sett", "toast"))
    actors = G["actors"]
    from quests import QUESTS
    out = []
    for c in COMPANY:
        j = c["join"]
        e = {k: c[k] for k in ("id", "name", "role", "row", "skills", "job")}
        e["look"] = c.get("look", c["id"])
        SHORT = {"Forewoman Snooze": "Snooze", "Dr Tansy Panic": "Dr Panic", "Mayor Pennyworth": "The Mayor", "The Root Warden": "Root Warden",
                 "Harbourmistress Doldrum": "Doldrum", "Chief Grimma": "Grimma", "Chief Bolli": "Bolli", "Speedy Azar": "Azar",
                 "Grandmother Oyun": "Oyun", "Champion Tashi": "Tashi", "Reef keeper Kai": "Kai", "Captain Ami": "Ami",
                 "Well-digger Clem": "Clem", "Stoker Tock": "Tock", "Keeper Wren": "Wren", "Master Lhamo": "Lhamo", "Spring-keeper Sigga": "Sigga",
                 "Camel-master Shirin": "Shirin", "Old Kaveh": "Kaveh", "Sergeant Fenwick": "Fenwick", "Big Bertram": "Bertram", "Postwoman Peg": "Peg",
                 "Net-mender Oona": "Oona", "Star-reader Nasrin": "Nasrin", "Ice-keeper Bahram": "Bahram", "Brother Tenzin": "Tenzin"}
        e["short"] = SHORT.get(c["name"], c["name"])  # fits beside a health bar in battle
        if "chair" in j: e["when"] = {"flag": f"chair.{j['chair']}"}
        elif "auto" in j: e["when"] = j["auto"]
        else:
            e["ask"] = j["actor"]
            a = next((a for a in actors if a["id"] == j["actor"]), None)
            assert a, f"no actor {j['actor']} for recruit {c['id']}"
            if c["id"] in RC_LOOK: a["look"] = RC_LOOK[c["id"]]
            e["look"] = a["look"]
            talk = a["talk"]
            if c["id"] not in QUESTS: a["talk"] = [iff({"flag": "chair.nan", "not": f"recruited.{c['id']}"}, [
                choose(f"{c['name']} might join the lighthouse. Ask?",
                       opt(f"Ask {c['name']} to join the lighthouse", [say(c["id"], j["line"]), sett(**{f"recruited.{c['id']}": True}),
                           toast(f"{c['name']} joins the lighthouse! Menu > Party: choose who travels with Lee.")]),
                       opt("Just chat", talk))], talk)]
        if c["id"] in ARCH: e["arch"], e["up"], e["down"] = ARCH[c["id"]]
        out.append(e)
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, "w") as f: json.dump(out, f, indent=1); f.write("\n")
    for c in COMPANY:  # every recruit can speak (district speakers are already in the cast)
        G["cast"].setdefault(c["id"], c["name"])
