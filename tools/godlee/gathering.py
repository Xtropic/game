"""The story thread (docs/story-thread.md), in the main story's half: who sends Lee to each place outside the main road, and
where that place is remembered. Called from part1.py last of all, once every other file has written its scenes and people.

  PLACES   one row for each adventure place and each grown town: the flag that says it's done, a line at the camp before the
           last battle, and a line at the second Lantern Night. The flags may belong to a place this build doesn't have yet:
           then they are never set, and nothing shows. tests/unit/thread.test.ts fails if a place is built and has no row.
  SENDERS  somebody Lee already knows, with a reason from this week. Only written for places that are in the build
           (tools/godlee/adv_<id>.py or city_<id>.py): nobody may send him to a place that isn't there. Said once, and never after it's done.
Nobody here may hint at what comes later, or say what it all means."""
import os

HERE = os.path.dirname(os.path.abspath(__file__))
FULL = 4  # never more than this many in one scene, so it doesn't become a register; the rest are round the square

# flag, land (if Lee broke with that land and never mended it, its people don't come), at the camp, on Lantern Night
PLACES = [
    ("gurgle.done", None, "Something comes clanking into the camp, dripping. Old Clonk has walked the whole way along the sea bed. He is in a very good mood, for him.",
     "Down on the harbour steps, Pearl is sharing a herring with Button. Button is having nearly all of it."),
    ("glitterway.done", None, "Behind the hounds, not hurrying, comes Old Grumble. He is still wearing his tag. Somebody has scratched out WAIT HERE.",
     "Old Grumble has sat down next to Granny, and he won't budge. He likes it when she laughs."),
    ("countess.done", None, "Left, right, left, right. It's the boot crabs from the Groaning Countess, marching in step. They have polished their boots.",
     "The boot crabs march once round the square, in step, and everybody claps."),
    ("hurtle.done", None, "At the top of the path the Weighmaster is counting everybody in. The needle swings, wobbles, and settles. \"ALL HERE,\" it says.",
     "The Weighmaster is counting the lanterns. It has got to three hundred and six, and it has never been so happy."),
    ("cloudspire.done", "cloudspire", "At the end of the ridge, Dema is ringing a bell. One by one, out of the dark, the last sky-boats come in to the sound of it.",
     "Dema rings the bell on the town hall, for anybody who's running late."),
    ("clanghammer.done", "clanghammer", "A yellow crane comes over the ridge, very slowly, on a steam cart. Behind it are eleven more steam carts. Hob is waving. He is also saying sorry to the grass.",
     "Hob lifts the last string of bunting into place, ever so gently, with a crane made out of a ladder."),
    ("emberglen.done", "emberglen", "Both clans from Emberglen are sharing one pan of buns. Granny Ylva and Runa have brought the board game with them. They are arguing already.",
     "Granny Ylva and Runa have set up their board by the bakery. Nobody is winning. They've stopped to eat a bun."),
    ("sunmarch.done", "sunmarch", "Old Behrooz goes from tent to tent with a copper bowl, pouring cold water for every company. One turn each. Behind him come Pouri, and the camels, and four hundred jars.",
     "Behrooz is pouring cold water by the new well. One turn each, he says. Grandad has had three."),
    ("frostmoor.done", None, "A little bell comes ringing up the ridge. It's Batu, with a sack of letters from everybody who couldn't come. There's even one for Charlee.",
     "Batu gallops into the square with one last letter. It's for Loughlan. He eats it."),
    ("tidewhistle.done", None, None,
     "The wind turns, and brings a tune in off the sea: every bell in Tidewhistle, playing the boats home. Captain Ami sails in to the sound of it, and doesn't get lost once."),
    ("humdrum.done", None, None, "Mmmm, goes something enormous behind the hill. Mmm! goes something very small, a bit late."),
    ("ch.warm", "clanghammer", None, "The Old Workings have sent two hundred and twelve lamps, all lit, and all polished."),
]
LATER = ("countess.done", "cloudspire.done", "clanghammer.done", "emberglen.done", "sunmarch.done", "frostmoor.done", "humdrum.done", "ch.warm")  # on Lantern Night the others go first: these mostly had their moment at the camp
ADVENTURES = ["gurgle", "glitterway", "countess", "hurtle", "humdrum", "morning", "kettle", "muddlewood"]


def stages(a, b): return [f"g{i}" for i in range(a, b + 1)]


# place: stages it can be asked in, [(who is asked to speak: an actor's id, their lines)], the same reason pinned to the lighthouse notice board
# (Old Salt sends him to the Gurgles, Snooze to old Clanghammer, Lhamo to Cloudspire, Doldrum to Tidewhistle: those are in the places' own files.)
GRIMMA = [("grimma", "The All's Well bell. It's rung every morning of my life. Nine days now, and nothing. My people can't sleep for listening for it."),
          ("grimma", "The watchers' path starts at the stair on the Black Sand Beach. Would you look? ...PLEASE. There. I said it.")]
BOLLI = [("bolli", "Have you heard the All's Well bell? No! Nobody has! Both clans wake up by it. It's the one thing we never argued about."),
         ("bolli", "Old Hrefna's up there, looking after it. Somebody should see if she's all right. There's a stair on the Black Sand Beach.")]
SENDERS = {
    "gurgle": (stages(30, 69), [], ("Old Salt", "The seals are still crying down by the old sea caves. Pearl could do with a hand. And a dog.")),
    "higglebridge": (stages(31, 69), [("in-baker", [("crumb", "My flour's late, love. It comes from Higglebridge, and the grey ships have frightened all the carters."), ("crumb", "Would you go and see? It's the market road, past your Granny's.")])],
                     ("Mrs Crumb", "No flour from Higglebridge. No flour, no buns. It's the market road, past Granny's.")),
    "humdrum": (stages(24, 69), [("wren", [("wren", "Listen. Hear that? No. That's what's wrong. This mountain hums, every evening. Three nights ago, it stopped."), ("wren", "The critters aren't frightened. They're listening. Somebody ought to go and look. There's a rope bridge on the west side of the Kite Meadow.")]),
                                 ("q-lhamo", [("lhamo", "Have you noticed how quiet it is in the evenings? The mountain has stopped humming. They're all saying it's the Grey, and shutting their windows."), ("lhamo", "I'm not so sure. Tilly always said: go and look first, and be frightened afterwards. There's a rope bridge on the west side of the Kite Meadow.")])],
                ("Master Lhamo", "The mountain has stopped humming. Everybody says it's the Grey. I'm not so sure. Try the rope bridge, west side of the Kite Meadow.")),
    "hurtle": (stages(35, 69), [(who, [("snooze", "The gate held, but it's half patches now. It needs copper, and the best copper's up at Hurtlestone."), ("snooze", "Trouble is, Winnie Wagstaff's uncle went up to fetch some on Tuesday, and he hasn't come home. The stair's beside the engine hall.")]) for who in ("snooze", "snooze-lh")],
               ("Forewoman Snooze", "No copper from the Hurtlestone Mine, and one uncle who hasn't come home. The stair's beside the engine hall.")),
    "countess": (stages(50, 69), [("marisol-lh", [("marisol", "There's a ship off Tidewhistle that never came in, mate. The Groaning Countess. Years back, that was."), ("marisol", "I went past her on the way home. Something on board is still knocking. I'd have stopped, only I was a bit lost.")])],
                 ("Captain Ami", "The Groaning Countess, off Tidewhistle. Something on board's still knocking. Somebody should go and see who it is.")),
    "kettle": (stages(51, 69), [("grimma", GRIMMA), ("bolli", BOLLI), ("grimma-home", GRIMMA), ("bolli-home", BOLLI)],
               ("Grimma and Bolli", "We are BOTH writing this. The All's Well bell has stopped. Please see if Hrefna is all right. The stair is at the Black Sand Beach.")),
    "morning": (stages(61, 69), [("azar", [("azar", "See that dark place, over the dunes? The House of a Thousand Mornings. When I was small it lit up the whole caravan road."), ("azar", "It's gone dark. I walk past it with my eyes shut now. I don't like doing that. I keep falling over.")])],
                 ("Speedy Azar", "The House of a Thousand Mornings has gone dark, and the caravans keep missing the road. I'm on my way there. I should arrive by spring.")),
    "glitterway": (stages(64, 69), [], ("Grandmother Oyun", "The hounds won't stop howling at the glacier. They only howl like that for somebody who's been left behind.")),
    "muddlewood": (stages(33, 69), [("nan-lh", [("nan", "Wren says the grey ships came in low over the Muddlewood, and all the whisperlings have hidden."), ("nan", "There's an old guardian in there. His eyes aren't what they were. I don't think he can tell who's a friend any more. The path's east of the Greyford orchards.")])],
                   ("Keeper Wren", "Every whisperling in the Muddlewood has gone into hiding, and the old guardian's upset. Be polite to him.")),
}
# Once it's done, whoever asked says so, once, the next time Lee talks to them: place, the actors who may say it, speaker, line
THANKS = [
    ("gurgle", ["hb-salt"], "fisher", "Slept right through last night, all nineteen of them. So did I. First time since that star came down."),
    ("humdrum", ["wren", "q-wren"], "wren", "Hear that? It's humming again! Every critter on this mountain's gone to sleep. One of them's on my foot."),
    ("humdrum", ["q-lhamo"], "lhamo", "The mountain's humming, and every window in the street is open. You went and looked first. Thank you, Lee."),
    ("hurtle", ["snooze", "snooze-lh"], "snooze", "Magnus Plum is off that cart! Winnie sent me a letter. It just says BING BONG. Good work, you two."),
    ("countess", ["marisol-lh", "ami-after"], "marisol", "Heard you went back for that poor old captain. Good on ya, mate. Next time I hear somebody knocking, I'm stopping. Lost or not."),
    ("kettle", ["grimma", "grimma-home"], "grimma", "The bell rang this morning. I cried into my porridge. Thank you. Tell NOBODY."),
    ("kettle", ["bolli", "bolli-home"], "bolli", "ALL'S WELL! Did you hear it? Both clans woke up at once, and had a row about who heard it first! Thank you, Lee!"),
    ("morning", ["azar"], "azar", "The House is lit again. I walked past it with my eyes open. It took all morning. Thank you."),
    ("muddlewood", ["nan-lh", "nan-after"], "nan", "Wren says the whisperlings are out again. And the old guardian can see who his friends are. Thank you, love."),
]
ASKS = {"kettle": "emberglen", "hurtle": "clanghammer", "morning": "sunmarch", "humdrum": "cloudspire"}  # nobody asks a favour of Lee once he has broken with their land


def add(G):
    n, say, sett, iff, mood, run, actor, toast = (G[k] for k in ("n", "say", "sett", "iff", "mood", "run", "actor", "toast"))
    S, actors, cast = G["S"], G["actors"], G["cast"]
    here = lambda p: any(os.path.exists(os.path.join(HERE, f"{kind}_{p}.py")) for kind in ("adv", "city"))
    by_id = {a["id"]: a for a in actors}; by_id["q-lhamo"] = next(a for a in actors if a["id"].startswith("q-lhamo-"))

    # ---------------- who sends him ----------------
    pinned = []
    for p in filter(here, SENDERS):
        open_, people, (writer, note) = SENDERS[p]
        for aid, lines in people:
            a = by_id[aid]; S[f"send.{p}.{aid}"] = [say(w, t) for w, t in lines] + [sett(**{f"sent.{p}": True})]  # a script, so that Ami's lines are recorded
            a["talk"] = [iff({"stage": open_, "not": [f"{p}.done", f"quest.{p}.1", f"sent.{p}"] + ([f"kd.broken.{ASKS[p]}"] if p in ASKS else [])}, [run(f"send.{p}.{aid}")] + (a["talk"] if aid == "azar" else []), a["talk"])]  # Azar goes straight on to what Lee came about: the story waits on him
            if p == "hurtle" and here("clanghammer"): a["talk"] = [iff({"flag": "ch.settled"}, a["talk"], a["talk"][0]["else"])]  # Snooze's own town first: the mine once that job is finished or turned down
        pinned.insert(0, iff({"stage": [s for s in open_ if int(s[1:]) >= 30], "not": [f"{p}.done", "glNotesFull"]}, [
            n(f"Pinned underneath, a note from {writer}: \"{note}\""), {"add": {"glNotes": 1}}, iff({"atLeast": {"glNotes": 3}}, [sett(glNotesFull=True)])]))
    for p, who, speaker, line in THANKS:
        if not here(p): continue
        S[f"thanks.{p}.{speaker}"] = [say(speaker, line), sett(**{f"thanked.{p}.{speaker}": True})]
        for a in actors:
            if a["id"] in who or a["id"].rsplit("-", 1)[0] in who and a["id"].startswith("q-"):
                a["talk"] = [iff({"stage": stages(7, 69) + ["g110"], "flag": f"{p}.done", "not": [f"thanked.{p}.{speaker}"] + ([f"kd.broken.{ASKS[p]}"] if p in ASKS else [])},
                                 [run(f"thanks.{p}.{speaker}")] + (a["talk"] if a["id"] == "azar" else []), a["talk"])]
    for p, speaker, when in (("humdrum", "wren", {"flag": "met.wren"}), ("humdrum", "lhamo", {"flag": "met.lhamo"}), ("muddlewood", "nan", {"stage": stages(37, 69)})):
        if here(p):  # by now they live at the lighthouse and stand nowhere else: they catch Lee at the board
            S["hqNews"].append(iff({**when, "flag": [f"{p}.done", *filter(None, [when.get("flag")])], "not": f"thanked.{p}.{speaker}"}, [run(f"thanks.{p}.{speaker}")]))
    if here("morning"):  # Azar is only in Sunmarch for a day or two: after that, a note on the lighthouse board
        S["hqNews"].append(iff({"flag": "morning.done", "not": ["thanked.morning.azar", "kd.broken.sunmarch"]}, [
            n("A postcard from Speedy Azar: \"The House is lit again. I walked past it with my eyes open. It took all morning. Thank you.\""), sett(**{"thanked.morning.azar": True})]))
    # a corner message when one goes up, so that it's read: one message, even when Wren and Lhamo pin theirs together
    for p, by, open_, flags in (("humdrum", "lhamo", stages(30, 69) + stages(100, 110), ["met.lhamo"]), ("humdrum", "wren", stages(30, 69) + stages(100, 110), ["met.wren"]),
                                ("muddlewood", "nan", stages(37, 69), []), ("morning", "azar", stages(30, 69) + stages(100, 110), [])):
        if here(p):
            also = [iff({"flag": "met.wren"}, [sett(**{"pinned.humdrum.wren": True})])] if by == "lhamo" else []
            G["zones"].append({"map": "gl-lighthouse", "area": [0, 0, 200, 200], "when": {"stage": open_, "flag": ["chair.mayor", f"{p}.done", *flags], "not": [f"thanked.{p}.{by}", f"pinned.{p}.{by}"] + (["kd.broken.sunmarch"] if by == "azar" else [])},
                               "do": [toast("Something new is pinned to the notice board."), sett(**{f"pinned.{p}.{by}": True}), *also]})
    if pinned: S["hqNews"].extend([sett(glNotes=0, glNotesFull=False), *pinned])  # the three newest: the board is a reminder, not a list of jobs

    if here("higglebridge"):
        by_id["in-baker"]["talk"] = [iff({"flag": "higglebridge.done", "not": "sent.flourCame"}, [say("crumb", "The flour came! By BOAT! Pulled by an ox!"), sett(**{"sent.flourCame": True})], by_id["in-baker"]["talk"])]
    if here("glitterway"):  # once the hounds are home
        S["frostEnd"].insert(next(i for i, st in enumerate(S["frostEnd"]) if st.get("say") == "oyun") + 1, iff({"not": "glitterway.done"}, [say("oyun", "But they won't stop howling at the glacier. Somebody's up there. When there's time, child, go and see who.")]))

    # Keeper Wren's letter: why there's a Critter League, and how to get to its rings (the bridge is down, so by Ami's boat)
    S["wrenLetter"] = [
        iff({"flag": "met.wren"}, [say("marisol", "Wren says you're taking a critter to the Critter League. Good on ya.")], [
            say("marisol", "Letter for you, mate. It's from Keeper Wren, and it's got bite marks."),
            n("\"Lee. We're holding the Critter League again. Any critter can fight. I want to know which ones will STAY. The first ring's on Puddlebrook green. Wren.\"")]),
        iff({"flag": "hq.dock1"}, [say("marisol", "Hop aboard any time. I'll run you to every ring there is.")],
            [say("marisol", "The bridge is still down, so you'll want a boat. Build me a dock, it's in Nan's ledger, and I'll run you to every ring there is.")]),
        sett(glLeague=True),
    ]
    a = by_id["marisol-lh"]; a["talk"] = [iff({"stage": stages(49, 69), "flag": "glKind", "not": "glLeague"}, [run("wrenLetter")], a["talk"])]

    # ---------------- the camp, the night before ----------------
    def few(rows, k, full, told):
        """Up to FULL of these lines, in order; `told` remembers which were said."""
        out = []
        for flag, land, *lines in rows:
            if lines[k]: out.append(iff({"flag": flag, "not": [full, f"{told}.{flag}"] + ([f"kd.broken.{land}"] if land else [])}, [
                *([{"sfx": "porchbells"}] if k and flag == "tidewhistle.done" and here("tidewhistle") else []), n(lines[k]), sett(**{f"{told}.{flag}": True}), {"add": {f"{full}N": 1}}, iff({"atLeast": {f"{full}N": FULL}}, [sett(**{full: True})])]))
        return out

    spire = S["toSpire"]
    spire += few(PLACES, 0, "glCampFull", "camp")
    spire += [iff({"flag": "won.tourney.hammer-bout"}, [n("Keeper Wren walks in, with half the League behind her: fur, feathers, claws and all. Not one of them is on a lead.")])]
    spire += [sett(glCameAnyway=False)] + [iff({"flag": f"{p}.done"}, [sett(glCameAnyway=True)]) for p in ADVENTURES]
    spire += [iff({"flag": "glCameAnyway"}, [n("Some of them, nobody had come for in years. They came anyway.")]),
              iff({"atLeast": {"glRecruits": 15}}, [n("There aren't enough tents.")])]

    def after(script, start, *new, before=False):
        """Puts steps after (or before) the line that starts with `start`, wherever it is in the scene."""
        def walk(steps):
            for i, st in enumerate(steps):
                if not isinstance(st, dict): continue
                if str(st.get("text", "")).startswith(start): steps[i + (not before):i + (not before)] = new; return True
                if any(walk(st[k]) for k in ("then", "else") if isinstance(st.get(k), list)): return True
            return False
        assert walk(S[script]), (script, start)

    after("omelette", "Behind the tents, Daddy and the cooks", iff({"flag": "higglebridge.done"}, [n("Mabel Plank and the bargees of Higglebridge brought the eggs. They tried to pay Daddy for taking them.")]))
    after("council10", "At the end of the row, Lee plants", iff({"flag": "morning.done", "not": "kd.broken.sunmarch"}, [n("Somebody has hung mirrors all down the ridge, from the House of a Thousand Mornings. Each one catches the light and hands it on to the next, as far as the very last tent.")]))
    after("council10", "Charlee sneezes, decisively.", iff({"flag": "humdrum.done"}, [n("The ground begins to hum. It's low, and it goes right down into your socks. One by one, along the whole ridge, people hum back.")]))
    after("armyWon", "The Gloam's army breaks", iff({"flag": "kettle.done"}, [n("Far away, over the hills, one deep bell begins to ring. It isn't a warning. It's Hrefna. All's well.")]))
    after("umbraxEnd", "All across the Gloam, the needle spires", iff({"flag": "muddlewood.done"}, [n("The very first green thing is a cushion of moss from the Muddlewood. The Root Warden is already kneeling beside it, with that sack of seeds.")]))

    # ---------------- the second Lantern Night ----------------
    night = S["lanternNight2"]
    night += few(sorted(PLACES, key=lambda r: r[0] in LATER), 1, "glNightFull", "night")
    night += [iff({"flag": "won.tourney.frost-crown"}, [n("Lee's critter sits beside him with the Frostmoor Crown over one ear: a Legend, and it knows it.")],
                  [iff({"flag": "won.tourney.hammer-bout"}, [n("Lee's League critter sits beside him, very straight, in case there's a prize for sitting.")])])]
    # whoever there wasn't room for in the scene: a look round the square
    rest = [iff({"flag": flag, "not": [f"night.{flag}"] + ([f"kd.broken.{land}"] if land else [])}, [n(lines[1])]) for flag, land, *lines in PLACES]
    actors.append(actor("faces-ln2", "gl-puddlebrook", 20, 13, "glint", [n("Every face in the lantern light is somebody Lee knows."), *rest], {"stage": "g108"}, "Faces in the crowd"))
    actors.append(actor("loughlan-ln2", "gl-puddlebrook", 14, 13, "loughlan", [n("Loughlan is up long past his bedtime. He's wearing {hat}. He looks magnificent.")], {"stage": "g108"}, "Loughlan"))
