"""Things that happen at the lighthouse between the big scenes (Mathew, 23 December 2026: "yes, add the incidents tonight").

Four short incidents, each once, each with a choice that has no answer marked right, something Lee can see afterwards, and a line much later.
They start by themselves as Lee crosses the headland (start(), below), and only when nothing else is going on: never two at once, at most one a
stage, never on a stage with a big scene, and never while somebody from another realm is waiting to see him. All of it can be walked past.
Each is one function here, and can be left out by taking its name out of ALL. Flags: quest.<id>.1, .2 (the notebook's Favours page), .end;
inc.<id> is what Lee chose; inc.<id>.later comes on at the first stage after that;
inc.<id>.before if it was all over before the lamp went out (only those people can talk about that night); inc.on while one is under way.
Called from hqrooms.py. Then draw the people: python3 -c "import cityart, hqrooms, hqincidents; cityart.people({**hqrooms.FOLK, **hqincidents.FOLK}, 'hq')"
"""
import json, os
import cities, hq, hqchallenges

LH, LAMP, COVE = "gl-lighthouse", "gl-lamproom", "gl-hq-cove"
OPEN, LATE = {"stage": hq.HQ_STAGES}, {"stage": hq.stages(100, 110)}
WINDOW = hq.stages(36, 69)          # when they may start
AFTER = ["g110"]                    # and, once everything is over, the ones nobody has met yet
# Away from home, a gull brings a note from Nan that something is up (nudge(), below): only in the quiet stretches of the story, and in the
# middle of a town, away from where its scenes happen.
QUIET = ["g51", "g52", "g62", "g64"]
NOTES = dict(perrin="FUNNY SORT OF WEATHER. I'VE GONE TO HELP WITH THE BOATS, AND THE KETTLE'S ON. POP HOME WHEN YOU CAN. NAN.", escape="THE CRITTERS ARE UP TO SOMETHING. NOTHING IS ON FIRE. POP HOME WHEN YOU CAN. NAN.",
             larder="SOMETHING ODD IN THE STORES. IT ISN'T MICE. MICE DON'T SAY SORRY. POP HOME WHEN YOU CAN. NAN.", spoon="TWO OF YOUR COUNCIL AREN'T SPEAKING TO EACH OTHER. IT'S VERY LOUD. POP HOME WHEN YOU CAN. NAN.")
TOWNS = {"gl-emberglen": [[5, 5, 9, 10], [14, 13, 18, 17]], "gl-sunmarch": [[9, 6, 20, 8], [11, 14, 18, 17]], "gl-frostmoor": [[13, 8, 16, 14]]}
BATTLE = "public-godlee/battle/gl-"
FOLK = {**hqchallenges.FOLK}


class Incidents:
    def __init__(I, G, C): I.G, I.C, I.all, I.favours = G, C, [], {}
    def when(I, *flags, no=(), stages=None): return {"stage": stages or hq.HQ_STAGES, **({"flag": list(flags)} if flags else {}), **({"not": list(no)} if no else {})}
    def test(I, id, *how): f = hqchallenges.ALL.get(id); return f and f(I, *how)  # its challenge, or nothing: then it's the gentle version
    def person(I, id, m, x, y, name, talk, when, look=None):
        m, x, y = I.C.at(m, x, y); a = I.G["actor"](f"inc-{id}", m, x, y, look or f"inc-{id}", talk, when, name); I.C.actors.append(a); return a
    def begin(I, id, name, steps, scene, needs=(), late=True, where="The old lighthouse", block=()):
        """scene: what happens as it starts. steps: what the notebook says to do. needs: flags that must be on."""
        sett = I.G["sett"]; I.favours[f"inc-{id}"] = dict(name=name, where=where, steps=steps, city=True)
        I.G["S"][f"inc.{id}.start"] = scene  # a script of its own: those are what the narrator reads aloud (voices.py)
        I.all.append((id, needs, late, block, [sett(**{f"quest.inc-{id}.1": True, "inc.on": True, "inc.note": False, f"quest.inc-{id}-note.1": False}), I.G["iff"]({"not": "hq.dock1"}, [sett(**{"inc.lift": True})]), I.G["iff"]({"sameStage": "inc.last"}, [{"mark": "inc.last2"}]), {"mark": "inc.last"}, {"run": f"inc.{id}.start"}]))
    def end(I, id, chose): return [I.G["sett"](**{f"inc.{id}": chose, f"inc.{id}.{chose}": True, f"quest.inc-{id}.end": True, "inc.on": False}), {"mark": f"inc.{id}.at"}, I.G["iff"]({"not": "inc.lift.from"}, [I.G["sett"](**{"inc.lift": False, "quest.inc-lift2.1": False})]), I.G["iff"]({"stage": WINDOW}, [I.G["sett"](**{f"inc.{id}.before": True})])]
    def finish(I):
        for a in I.C.actors: assert not a["id"].startswith("inc-") or a["look"] == "glint" or a["look"] in FOLK, (a["id"], a["look"])
        iff, sett = I.G["iff"], I.G["sett"]; ids = lambda late: [x for x in I.all if x[2] or not late]
        def first(late, but=None):
            out = []
            for told in (False, True):  # what Nan has written to him about comes first
                for id, needs, _l, block, do in reversed([x for x in ids(late) if x[0] != but]): needs = (*needs, *([f"quest.inc-{id}-note.1"] if told else [])); out = [iff({**({"flag": list(needs)} if needs else {}), "not": [f"quest.inc-{id}.1", *block]}, do, out)]
            return out
        free = lambda do: [iff({"eq": {"kd.own.yak-pass": "lee"}, "not": "riftScene.cloudspire"}, [], do)]
        for r in ("clanghammer", "emberglen", "sunmarch", "cloudspire"): free = (lambda f, r: lambda do: [iff({"flag": f"kd.broken.{r}", "not": f"amends.{r}.1"}, [], f(do))])(free, r)
        zone = lambda stages, do, *flags: I.G["zones"].append({"map": LH, "area": [15, 10, 17, 15], "when": {"stage": stages, "flag": ["chair.nan", "tut.ledger", *flags], "not": "inc.on"}, "do": do})
        spaced = lambda but=None: free([iff({"sameStage": "inc.last"}, [], first(False, but))])
        zone(["g36"], spaced("perrin"), "riftScene.clanghammer")  # (no storm on the eve of sailing)
        zone(["g60"], free([iff({"sameStage": "inc.last2"}, [], first(False))]), "riftScene.emberglen")  # the story brings him home only this once: two may happen, one after the other
        sad = hq.stages(67, 69)  # Kade and Charlee have just been hurt: nothing starts by itself, but a note from Nan is still kept (not at g67)
        zone([s for s in WINDOW if s not in ("g36", "g60", *sad)], spaced()); zone([s for s in sad if s != "g67"], spaced(), "inc.note"); zone(AFTER, free(first(True)))
        I.nudge(free)
        for id, *_ in I.all:  # "later" is the first stage after it ended (or, once everything is over, the next time Lee is home)
            on = [sett(**{f"inc.{id}.later": True})]
            I.G["zones"].append({"map": LH, "area": [0, 0, 200, 200], "when": {"stage": hq.HQ_STAGES, "flag": f"quest.inc-{id}.end", "not": f"inc.{id}.later"}, "do": [iff({"sameStage": f"inc.{id}.at"}, [iff({"stage": AFTER}, on)], on)]})
        p = os.path.join(cities.DATA, "godlee", "favours.json"); d = json.load(open(p)); d.update({k: {**v, "stages": hq.HQ_STAGES} for k, v in I.favours.items()})
        with open(p, "w") as f: json.dump(d, f, indent=1); f.write("\n")
    def nudge(I, free):
        """A gull with a note from Nan, once for each incident, one at a time. He can always go: by the boat from Ami's dock or, until that is built, she comes to
        fetch him for this one errand (inc.lift), waits at the jetty (inc.lift.from: the town he came from) for as long as it takes, and brings him back."""
        iff, sett, n, toast, say, choose, opt, fade, goto, actor = (I.G[k] for k in ("iff", "sett", "n", "toast", "say", "choose", "opt", "fade", "goto", "actor")); out = []; zones = I.G["zones"]; home = I.favours[f"inc-{I.all[0][0]}"]["where"]
        for id, needs, _l, block, _do in reversed(I.all):
            out = [iff({**({"flag": list(needs)} if needs else {}), "not": [f"quest.inc-{id}.1", f"inc.{id}.told", *block]}, [sett(**{f"inc.{id}.told": True, "inc.note": True, f"quest.inc-{id}-note.1": True}), iff({"not": "hq.dock1"}, [sett(**{"inc.lift": True})]),
                n("A gull lands on Lee's hat, coughs politely, and holds out a note."), n(NOTES[id]), toast("Captain Ami can take you home and back. See the Quests page.")], out)]
            I.favours[f"inc-{id}-note"] = dict(name="A note from Nan", where=home, city=True, steps=["Something's up at the lighthouse. Captain Ami will take you home, and bring you back again. Look for her, or for her boat, where you first came into town. There's no hurry."])
        I.favours["inc-lift2"] = dict(name="Unfinished business", where=home, city=True, steps=["You left something unfinished at the lighthouse. Captain Ami will take you home, and bring you back again. Look for her where you first came into town. There's no hurry."])
        I.favours["inc-lift"] = dict(name="The way back", where=home, city=True, steps=["When you're ready to go back, Captain Ami's boat is waiting on the jetty. She'll wait for as long as you like."])
        ami = {a: next(s for s in I.G["S"][a] if s.get("say") == "marisol") for a in ("hqDock", "hqDockBack")}; back = []  # only what she already says
        for m, name, x, y, after in hq.DOCK:
            if m not in TOWNS: continue
            for area in TOWNS[m]: zones.append({"map": m, "area": area, "when": {"stage": QUIET, "flag": ["chair.nan", "chair.marisol", "tut.ledger"], "not": ["inc.on", "inc.note", "inc.lift"]}, "do": free([iff({"sameStage": "inc.last"}, [], out)])})
            zones.append({"map": m, "area": [0, 0, 200, 200], "when": {"flag": ["inc.lift", "inc.on"], "not": ["hq.dock1", "quest.inc-lift2.1"]}, "do": [sett(**{"quest.inc-lift2.1": True})]})
            boat = next(a for a in I.G["actors"] if a["id"] == f"hq-boat-{m}")
            I.G["actors"].append(actor(f"inc-lift-{m}", m, boat["x"], boat["y"], "marisol", [ami["hqDockBack"], choose("Sail home?", opt("Yes, back to the lighthouse", [sett(**{"inc.lift.from": m, "quest.inc-lift.1": True, "quest.inc-lift2.1": False}), fade("Back across the water to the lighthouse."), goto(LH, 16, 17, "up"), toast("Captain Ami will wait on the jetty, to take you back.")]), opt("Not yet", []))],
                {"stage": [s for s in hq.HQ_STAGES if s != "g67"], "flag": "inc.lift", "not": "hq.dock1"}, "Captain Ami"))  # (not in the middle of Frostmoor's sad scene)
            # herself, not a sparkle: a boat is hard to spot in a desert
            # one errand, one lift: it's over once he is back and what the note was about is settled
            back.append({**opt(f"Sail to {name}", [fade(f"Captain Ami's boat sails for {name}."), sett(**{"inc.lift.from": False, "quest.inc-lift.1": False}), iff({"not": ["inc.note", "inc.on"]}, [sett(**{"inc.lift": False})]), goto(m, x, y, "down")]), "when": {"stage": [s for s in hq.HQ_STAGES if int(s[1:]) >= after], "eq": {"inc.lift.from": m}}})
        I.G["S"]["inc.lift.home"] = [ami["hqDock"], choose("Where should Ami's boat go?", *back, opt("Not now", []))]
        x, y = next(b[4] for b in hq.BUILDINGS if b[0] == "dock"); I.G["actors"].append(actor("inc-lift-home", LH, x, y, "glint", [{"run": "inc.lift.home"}], {"stage": hq.HQ_STAGES, "flag": "inc.lift.from", "not": "hq.dock1"}, "Ami's boat"))
        # once there's a dock she's always there; and from visiting day on, an old note is put away
        zones.append({"map": LH, "area": [0, 0, 200, 200], "when": {"flag": ["hq.dock1", "quest.inc-lift.1"]}, "do": [sett(**{"inc.lift": False, "quest.inc-lift2.1": False, "inc.lift.from": False, "quest.inc-lift.1": False})]})
        zones.append({"map": LH, "area": [0, 0, 200, 200], "when": {"stage": hq.stages(70, 79), "flag": "inc.lift", "not": "inc.note"}, "do": [sett(**{"inc.lift": False, "quest.inc-lift2.1": False})]})
        zones.append({"map": LH, "area": [0, 0, 200, 200], "when": {"stage": hq.stages(70, 110), "flag": "inc.note"}, "do": [sett(**{"inc.note": False, "inc.lift": False, "quest.inc-lift2.1": False, **{f"quest.inc-{id}-note.1": False for id, *_ in I.all}})]})


FOLK.update({"inc-perrin-grey": dict(of="ch-boy", faded=.92), "inc-perrin": dict(of="ch-boy", hue=-130, light=1.08), "inc-hobday": dict(of="riveter", new=True, hair="c8c4bc", wear=[("beard", "dcd8d0")]), "inc-reddaway": dict(of="mw-nutter", new=True, bare=True, hue=-60, hair="6a4030", wear=[("straw", "c8a050")]), "inc-yellowdoor": dict(made="yellowdoor", h=.8), "inc-bottle": dict(made="bottle", h=.55)})
def washed(I):
    """A frightened boy off a grey ship, washed up in the cove. Take him in, or see him safely home."""
    G, C = I.G, I.C; n, say, iff, opt, choose, sett, toast, sfx, mood, fade, goto, S = (G[k] for k in ("n", "say", "iff", "opt", "choose", "sett", "toast", "sfx", "mood", "fade", "goto", "S")); ID = "perrin"
    G["cast"].update(perrin="Perrin", jersey="A boy in a grey jersey", hobday="Hobday", reddaway="Mrs Reddaway"); p, q, h, r = (lambda t: say("perrin", t)), (lambda t: say("jersey", t)), (lambda t: say("hobday", t)), (lambda t: say("reddaway", t))
    Q = f"quest.inc-{ID}"
    I.begin(ID, "Somebody in the cove", ["After the storm, Charlee heard something down below. Take the trapdoor in the lamp room, and go through the cellar to the cove."], [
        mood("tension"), sfx("wind"), n("The wind gets up out of nowhere. For ten minutes the sea tries to climb the headland. Then it stops, as if somebody has shut a door."), {"look": {"x": 6, "y": 7}},
        n("Charlee runs to the tower and whines at the lamp room floor. There's something down there, in the cove."), toast("Go down the trapdoor in the lamp room, to the cove.")], needs=("chair.marisol",), late=False)
    here = I.when(f"{Q}.1", no=[f"{Q}.end"], stages=WINDOW)
    hand = [mood("tender"), n("Lee holds out a hand. It takes a long time. Then a cold grey one takes hold of it."), q("They'll be angry that I'm gone. I don't think they'll know my name, though. Nobody ever asked it."), p("It's Perrin.")]
    keep = [fade("Up through the tunnel, slowly, to Nan's fire."), *I.end(ID, "stay"), goto("gl-in-hq-cottage", 2, 4, "right"), p("It's warm. I'd forgotten that it could be."), toast("Perrin is staying at the cottage.")]
    coat = [mood("tender"), n("Lee fetches bread, cheese and his own spare coat. It's too small. Perrin puts it on anyway, and does up every button."), q("Home? You'd let me go home? Nobody ever asked me what I wanted, before."), p("My name's Perrin. In case anybody comes looking.")]
    send = [fade("Captain Ami's boat slips out on the evening tide, close to the shore, with no lamp lit."), *I.end(ID, "sent"), goto(COVE, 6, 8, "left"), n("The beach is empty again. There's one grey glove on the sand."), toast("Perrin is on his way home.")]
    calm = [sett(**{f"inc.patrol{k}": False for k in ("", ".2", ".sea", ".jetty", ".ran1", ".ran2", ".ran3", ".away")}), iff({"flag": "inc.patrol.day"}, [sett(**{"light": "day", "inc.patrol.day": False})]), {"regroup": True}]  # the beach as it was
    past = I.test(ID, I.when(f"{Q}.1", stages=WINDOW), f"{Q}.end", keep, send); way = lambda plan, steps: past(plan) if past else steps
    pick = [choose("What does Lee do?", opt("Bring him up to the lighthouse", [*hand, *way("stay", keep)]), opt("Send him home on Ami's boat, with food and a coat", [*coat, *way("sent", send)]), opt("Ask what people up on the headland think first", [q("I'll wait. I'm good at waiting."), toast("Two people are talking about it, up on the headland.")]))]
    S["inc.perrin.meet"] = [iff({"flag": "inc.perrin.met"}, [q("I'm still here. I didn't know where else to be.")], [mood("tension"), sett(**{"inc.perrin.met": True}),
        n("There's a boy by the rocks, wet through, in an Armada jersey, holding on to his bag with both arms. The colour has gone out of him, right to the ends of his fingers."),
        q("Please don't shout. I'm not with them. I was, until the storm."), q("They were taking the fishing boats from a village. All of them, and it was all they had. I was meant to hold the rope. I let go of it."),
        q("Then the storm came. I don't know if I fell in or jumped."), q("I've been trying to think what colour our front door is, at home. I can't. I've tried and tried.")]), *pick]
    I.person("perrin", COVE, 5, 8, "A boy in a grey jersey", [iff({"flag": "inc.patrol"}, [{"run": "inc.patrol.rocks"}], [{"run": "inc.perrin.meet"}])] if past else [{"run": "inc.perrin.meet"}], {**here, "not": [f"{Q}.end", *(["inc.patrol.2"] if past else [])]}, "inc-perrin-grey")
    # two people who don't agree, and who don't agree with Lee either
    stay, sent, later = "inc.perrin.stay", "inc.perrin.sent", "inc.perrin.later"
    I.person("hobday", LH, 18, 13, "Hobday", [iff({**LATE, "flag": f"inc.{ID}.before"}, [iff({"flag": stay}, [h("That lad was up all night when the lamp went out, carrying blankets. Nobody asked him to.")], [iff({"flag": sent}, [h("You did right by him, I think. I still look down at that beach whenever it's stormy.")], [iff({"flag": "inc.perrin.met"}, [h("That lad went home on a fishing boat. I'd have liked to say goodbye.")], [h("Somebody was down in that cove, after the storm. I saw the writing. I wish I'd gone and looked.")]), h("I go down there after every storm now, with a lamp. Just in case.")])])],
        [iff({"flag": later}, [iff({"flag": stay}, [h("He's teaching me to peel a potato in one go. I've peeled potatoes all my life. I thought I knew how.")], [h("Captain Ami brought your spare coat back, washed and mended. That's a good home he's got.")])],
        [iff({"flag": stay}, [h("I'd have done the same. Mind you, I don't have to sleep under the same roof as him, and Mrs Reddaway does.")], [iff({"flag": sent}, [h("You were fair to him, and he's got a coat. But he was shaking, Lee. I'd have kept him.")],
        [iff({"flag": "inc.perrin.met"}, [h("One of theirs? He's a boy, and he's cold. When I was a boy I did what I was told as well. It took me years to stop."), h("Mind you, I'm not the one they took a street from. Ask Mrs Reddaway.")], [h("Did you see that storm? I've lost my umbrella. If you see an umbrella going past, it's mine.")])])])])])], I.when(f"{Q}.1"))
    I.person("reddaway", LH, 19, 11, "Mrs Reddaway", [iff({**LATE, "flag": f"inc.{ID}.before"}, [iff({"flag": stay}, [r("I knitted that boy a second jumper. Don't look at me like that. The first one had shrunk.")], [iff({"flag": sent}, [r("I've been thinking about that boy. If he ever comes back, tell him that I've got wool.")], [iff({"flag": "inc.perrin.met"}, [r("He went before I'd made up my mind about him. I wish I'd been quicker.")], [r("I thought I heard somebody crying, the night of that storm. I told myself it was the wind.")]), r("I've knitted some blankets for that cove. Somebody might need them, one night. Anybody might.")])]), iff({"stage": AFTER}, [r("I went home to look, last week. The gate's red, Lee. It's as red as anything.")])],
        [iff({"flag": later}, [iff({"flag": stay}, [r("I still can't look at that grey jersey. So I've knitted him a new one. That's all it is. It's not a present.")], [r("He had a bundle of letters to his sister inside that jersey. Captain Ami saw them. They never let him post one. I didn't know that.")])],
        [iff({"flag": stay}, [iff({"flag": "inc.perrin.asked"}, [r("You did ask me. I'll give you that.")], [r("You didn't ask us, did you?")]), r("I'm sleeping up in the lamp room tonight. I'm not cross with you, Lee. I'm just not ready.")], [iff({"flag": sent}, [r("Thank you. I'll sleep tonight. I wouldn't have wished him any harm. I just couldn't have passed him the salt.")],
        [iff({"flag": "inc.perrin.met"}, [r("I had a red gate, and a street full of flowers. Then a grey ship came. They say that the colour's come back now. I can't see it yet. I only see it grey."), sett(**{"inc.perrin.asked": True}), r("Maybe he's sorry. I hope he is. But I came here to feel safe, and I'd hear him through the wall.")], [r("That wind took all my washing. Every sock. The gulls look very smart.")])])])])])], I.when(f"{Q}.1"))
    # afterwards: he stays, and the colour comes back; or a bottle comes in on the tide
    I.person("perrin-in", "in:cottage", 2, 4, "Perrin", [iff({**LATE, "flag": f"inc.{ID}.before"}, [p("The war's over, so I'm going home to visit. I'm going to knock on our front door, and stand back, and look at it."), iff({"flag": "inc.patrol.over"}, [p("One of those three troopers liked seals. I hope he got to see one.")])],
        [p("It's YELLOW! Our front door. I was drying a plate and there it was. I painted it quickly, before it could go away. Look, over there on the wall.")])], I.when(stay, later), "inc-perrin")
    I.person("perrin-new", "in:cottage", 2, 3, "Perrin", [iff({"flag": "inc.patrol.over"}, [p("My knees are still wobbling. But we did it, didn't we? Right under their noses.")]), p("I've dried all the plates. Is there anything else? I'd like there to be something else.")], I.when(stay, no=[later]), "inc-perrin-grey")
    I.person("bottle", COVE, 14, 10, "A bottle on the sand", [n("A letter in a bottle. HOME SAFE. THE DOOR IS YELLOW. I STOOD AND LOOKED AT IT FOR SO LONG THAT MY SISTER THOUGHT I WAS SELLING SOMETHING. THANK YOU FOR THE COAT. PERRIN."),
        n("He's put a little painting in with it. Lee knows just where to hang that."), sett(**{"inc.perrin.bottle": True})], I.when(sent, later, no=["inc.perrin.bottle"]))
    I.person("bottle2", COVE, 12, 10, "Another bottle", [n("I'M COMING TO VISIT, NOW THAT IT'S ALL OVER. MY SISTER IS COMING TOO. SHE SAYS THAT SHE WANTS TO SEE THE LAMP. PERRIN.")], {**LATE, "flag": ["inc.perrin.bottle", "inc.perrin.before"]}, "inc-bottle")
    art = C.roomart[C.rooms["cottage"][0]]["items"]
    for w in ({"flag": [stay, later]}, {"flag": "inc.perrin.bottle"}): art.append(dict(pic="made/yellowdoor", x=1 + 1.95, y=0, w=.55, dy=0, flat=True, when=w))
    # nobody came in time: he has gone by himself, and he's all right
    G["zones"].append({"map": LH, "area": [0, 0, 200, 200], "when": {"stage": hq.stages(70, 110), "flag": f"{Q}.1", "not": f"{Q}.end"}, "do": [*I.end(ID, "gone"), sett(**{"inc.perrin.before": True}), *calm]})
    if not past: G["zones"].append({"map": COVE, "area": [0, 0, 200, 200], "when": {"flag": "inc.patrol"}, "do": calm})  # saved with the patrol on the beach, by a game that had one
    I.person("chalk", COVE, 5, 7, "Writing on the rock", [n("Chalked on the rock, above the tide line: A FISHING BOAT IS TAKING ME HOME. THANK YOU FOR LEAVING THE LAMP ON.")], I.when("inc.perrin.gone"), "glint")


FOLK.update({"inc-marnie": dict(of="ch-wick", new=True, hair="c06a30", wear=[("straw", "d8b060")]), "inc-minnow": dict(of="mw-girl", hue=110), "inc-out1": dict(made="pottednewt", h=1.0), "inc-out2": dict(src=BATTLE + "sootwing.webp", h=1.0, still=True), "inc-out3": dict(src=BATTLE + "coal-beetle.webp", h=.95, still=True),
                 "inc-out4": dict(src=BATTLE + "tide-newt.webp", h=1.0, still=True), "inc-out5": dict(src=BATTLE + "loftbuck.webp", h=1.25, still=True), "inc-sign": dict(made="doorsign", h=1.0)})
def escape(I):
    """The kennel door has been left open."""
    G, C = I.G, I.C; n, say, iff, opt, choose, sett, toast, sfx, mood, fade, S = (G[k] for k in ("n", "say", "iff", "opt", "choose", "sett", "toast", "sfx", "mood", "fade", "S")); ID = "escape"; Q = f"quest.inc-{ID}"
    G["cast"].update(marnie="Marnie Fudge", minnow="Minnow"); m, k = (lambda t: say("marnie", t)), (lambda t: say("minnow", t))
    N = 5; here = lambda *f, no=(): I.when(f"{Q}.1", *f, no=[f"{Q}.end", *no])
    I.begin(ID, "The great kennel escape", ["Five of the kennel's lodgers are out: two on the headland, one in Nan's cottage, one in the cellar and one in the cove.", "All five are home. Go and see Marnie, outside the kennel."], [
        sfx("hop"), {"look": {"x": 6, "y": 13}}, n("The kennel door is wide open. The kennel door is never open."), n("There's something small and round out on the grass, wearing a flower pot. It thinks that nobody can see it."), toast("The critters are out! Marnie is outside the kennel.")], needs=("hq.kennel1",))
    count = [sett(**{f"{Q}.2": True}), toast(f"All {N} are home. Go and see Marnie, by the kennel.")]
    for i in range(N - 1, 0, -1): count = [iff({"atLeast": {"inc.escape.n": i + 1}}, count, [toast(f"Critters home: {i} of {N}")])]
    for i, (mp, x, y, name, text) in enumerate(((LH, 11, 14, "The running flower pot", "Got it! Under the flower pot there's a mossy newt. It looks at Lee, looks at the pot, and pulls the pot back down."),
            ("in:cottage", 5, 4, "Somebody on Nan's rug", "A sootwing has moved in on Nan's rug, as near to the fire as it can get. It's a chimney bird. It must think that this is a hotel."),
            ("in:cellar", 3, 1, "Something in the dark", "Two round eyes in the dark. It's a coal beetle, covered in cobwebs, and extremely proud of every one."),
            (COVE, 9, 10, "Somebody by the boat", "A tide newt is sitting by the rowing boat, waiting for somebody to row it. By the look of it, it has been waiting for some time."),
            (LH, 17, 5, "Something in the flowers", "The loftbuck has eaten half the flower bed. It looks Lee in the eye, and eats one more.")), 1):
        home = [sfx("hop"), sett(**{f"inc.escape.out{i}": True}), {"add": {"inc.escape.n": 1}}, *count]
        a = I.person(f"out{i}", mp, x, y, name, [n(text), *(I.test(ID, i, home) or home)], here(no=[f"inc.escape.out{i}"]))
        if i == 1:
            a["flee"] = [8, 13, 16, 15]
            if I.test(ID, 0): a["when"]["not"].append("inc.escape.sat"); I.person("sat1", LH, 7, 14, "The flower pot, sitting still", [n("The newt is sitting very still. Every so often it tries to turn round inside its pot, and can't."), *I.test(ID, i, None)], here("inc.escape.sat", no=["inc.escape.out1"]), "inc-out1")  # caught already: it doesn't run off again
    own = [mood("tender"), n("Nobody says anything. The sandwich gets smaller. Then it stops."), k("It was me. I went to make a sandwich. I forgot the door, and then I was too frightened to say."),
           m("Thank you. That's a harder thing to catch than a newt. You're still mucking out."), k("I know."), *I.end(ID, "owned"), m("And you, Lee. That was well herded. These are for you."), *C.gives(["pasty", "salve"])]
    cover = [m("YOU? With your own hands? Well, well. Then you'll muck out the kennel today, and every Saturday, like anybody else would."), fade("An hour later, Lee knows a great deal more about straw."),
             k("You didn't have to do that. Nobody's ever done that."), *I.end(ID, "covered"), n("She gives Lee the other half of the sandwich. It's cheese. It's a very good sandwich."), *C.gives(["pasty"])]
    ask = [choose("What does Lee say?", opt('"It was me. Sorry, Marnie."', cover), opt("Say nothing, and look at Minnow", own), opt("Blame the newt in the flower pot", [m("That newt can't reach the latch. I've seen it try. Have another go."), {"run": "inc.escape.ask"}]))]
    S["inc.escape.ask"] = ask
    S["inc.escape.marnie"] = [mood("funny"), iff({"flag": f"{Q}.2"}, [*(I.test(ID, 9) or []), m("All five, and the flower pot! Right. Now then. Which of you left my door open?"), n("Minnow goes very pink. She's holding half a sandwich. She looks at Lee."), {"run": "inc.escape.ask"}],
        [m("They're OUT! Five of my lodgers! They're not lost, they're only being silly. There's nowhere for them to go but here."), iff({"flag": "inc.escape.sat", "not": "inc.escape.bag"}, [m("You've caught one already? Good lad! It won't go indoors, though. See if you can work out why.")]) if I.test(ID, 0) else iff({"flag": "inc.escape.out1"}, [m("You've caught one already? Good lad. Then that's only four to go.")]), m("Two on the headland. The rest like it warm, or dark, or wet, so try Nan's fire, the cellar and the cove."), *(I.test(ID, 0) or []), toast("Find the five critters. They're in no danger at all.")])]
    I.person("marnie", LH, 6, 14, "Marnie Fudge", [{"run": "inc.escape.marnie"}], here())
    I.person("minnow", LH, 9, 14, "Minnow", [iff({"flag": f"{Q}.2"}, [k("Um. I think Marnie wants to ask us something.")], [k("I don't know who left it open. It could have been anybody. Anybody who likes sandwiches.")])], here())
    owned, covered, later = "inc.escape.owned", "inc.escape.covered", "inc.escape.later"
    I.person("sign", LH, 7, 13, "A sign by the kennel", [iff({"flag": owned}, [n("SHUT THIS DOOR. I MEAN ME. SIGNED, MINNOW, ASSISTANT KEEPER.")], [iff({"flag": "inc.escape.told"}, [n("SHUT THIS DOOR. THIS MEANS LEE. The last word has been crossed out, and MINNOW is written in, very neatly.")], [n("SHUT THIS DOOR. THIS MEANS LEE.")])])], I.when(f"{Q}.end"))
    I.person("marnie-in", "in:kennel", 7, 2, "Marnie Fudge", [iff({"flag": covered, "not": "inc.escape.told"}, [m("I've known who it was since the sandwich. I'm just waiting to be told.")], [iff({"flag": later}, [m("I've got a helper who checks the door nine times. I timed her. We'd have been quicker to brick it up.")], [m("That door's been shut four times since you left. I'm counting.")])])], I.when(f"{Q}.end"), "inc-marnie")
    own_up = [k("I told her. It was me, not you. I couldn't eat my sandwiches. So I've got your Saturdays now, and this is to say thank you."), sett(**{"inc.escape.told": True}), *C.gives(["gingerbrew"])]
    I.person("minnow-in", "in:kennel", 6, 5, "Minnow", [iff({**LATE, "flag": f"inc.{ID}.before"}, [iff({"flag": covered, "not": "inc.escape.told"}, own_up, [k("When the lamp went out, not one of them ran. I'd shut the door. I sat with my back against it all night, just in case.")])],
        [iff({"flag": covered}, [iff({"flag": later}, [iff({"flag": "inc.escape.told"}, [k("I've still got five Saturdays to go. It's fine. I like Saturdays.")], own_up)],
            [k("I keep thinking about it. I'm all right. I'm just thinking about it.")])], [iff({"flag": later}, [k("I'm Assistant Keeper now! There's a badge. I made the badge.")], [k("My legs were like jelly. But then it was over. It's much worse before than after, isn't it?")])])])], I.when(f"{Q}.end"), "inc-minnow")


FOLK.update({"inc-joss": dict(of="th-cook", hue=140), "inc-elsie": dict(of="eg-steamkid", hue=-75, head=.37), "inc-pettifer": dict(of="hg-clerk", hue=110), "inc-list": dict(made="doorsign", h=1.0), "inc-tin": dict(made="biscuittin", h=.55), "inc-blanket": dict(made="blanketbed", h=.65)})
def larder(I):
    """Food is going missing from the stores. Whoever it is, they're hungry, not wicked."""
    G, C = I.G, I.C; n, say, iff, opt, choose, sett, toast, sfx, mood, fade, S = (G[k] for k in ("n", "say", "iff", "opt", "choose", "sett", "toast", "sfx", "mood", "fade", "S")); ID = "larder"; Q = f"quest.inc-{ID}"
    G["cast"].update(joss="Joss Tarrow", elsie="Elsie", pettifer="Miss Pettifer"); j, e, p = (lambda t: say("joss", t)), (lambda t: say("elsie", t)), (lambda t: say("pettifer", t)); here = lambda *f, no=(): I.when(f"{Q}.1", *f, no=[f"{Q}.end", *no])
    I.begin(ID, "The larder thief", ["Food keeps going from the stores. Look for clues by the stores, in Nan's cottage, and in the cellar under the lamp room.", "Two people are living down in the cove. Go and see."], [
        n("Somebody is arguing with a cheese. No. Somebody is arguing ABOUT a cheese."), {"look": {"x": 10, "y": 13}}, toast("Miss Pettifer, by the stores, would like a word.")], needs=("chair.snooze",))
    I.person("pettifer", LH, 10, 13, "Miss Pettifer", [{"run": "inc.larder.pettifer"}], here())
    hard = I.test(ID); found = hard or f"{Q}.2"  # what tells Lee where they are
    S["inc.larder.pettifer"] = [iff({"flag": f"{Q}.2", "not": found}, [{"run": "inc.larder.guess"}], [iff({"flag": found}, [p("Two of them? In the cove? Then be careful, Lee. Or be kind. I can never tell which one comes first.")],
        [p("Eleven cheeses on Monday. Nine today. I'm only the assistant, but I can count to eleven."), p("It isn't the critters, they'd have left the rind. Look for clues, Lee. Out here, in Nan's kitchen, and down in that cellar.")])])]
    N = 3; count = [sett(**{f"{Q}.2": True}), toast("That's all three clues. Tell Miss Pettifer what you think." if hard else "The trail goes down to the cove.")]
    for i in range(N - 1, 0, -1): count = [iff({"atLeast": {"inc.larder.n": i + 1}}, count, [toast(f"Clues: {i} of {N}")])]
    for i, (m, x, y, name, text) in enumerate(((LH, 9, 15, "Crumbs", "A trail of crumbs, and two sets of footprints. One is big. The other is very small, and has jumped in every puddle."),
            ("in:cottage", 6, 4, "Nan's biscuit tin", "Nan's biscuit tin. Four biscuits have gone. In their place there's a button, and a scrap of paper that says SORRY."),
            ("in:cellar", 4, 2, "A blanket", "Somebody has slept down here. One blanket, for two, and full of wet sand. One loaf, cut in half, and only the small half has been eaten.")), 1):
        I.person(f"clue{i}", m, x, y, name, [n(text), iff({"not": f"inc.larder.clue{i}"}, [sett(**{f"inc.larder.clue{i}": True}), {"add": {"inc.larder.n": 1}}, *count])], here(no=[found]), ("glint", "inc-tin", "inc-blanket")[i - 1])
    job = [mood("tender"), j("A job? A real one? With a hat?"), e("Is the holiday over?"), j("No, love. It's just got a lot better."), *I.end(ID, "job"), toast("Joss works in the stores now. He and Elsie have a room on the headland.")]
    firm = [j("That's fair. It's more than fair. You could have shouted."), n("Joss writes it all down, even the crusts. Lee makes sure that they both get a hot supper, and Mrs Crumb's bakery in Puddlebrook could use a carter."), e("Bye, cave! Bye, cheese!"), *I.end(ID, "firm"), toast("Joss and Elsie have gone to find work in Puddlebrook.")]
    S["inc.larder.meet"] = [*([iff({"not": [found, "inc.larder.who"]}, [sett(**{"inc.larder.clever": True})])] if hard else []), sett(**{f"{Q}.2": True, found: True}), iff({"flag": "inc.larder.met"}, [j("We're still here. I said that we would be.")], [sett(**{"inc.larder.met": True}),
        n("A man gets up fast, and stands in front of a little girl. She has jam all round her mouth."), j("It was me. All of it. She doesn't know. She thinks that we're on holiday."), e("We ARE on holiday. We live in a cave, and there's cheese."),
        j("I'm Joss. I had a cart, and a milk round, all the way to Greyford. Then the grey ships shut the road. By the time that it opened again, I'd had to sell the cart."), j("I was going to pay it all back. I know that's what everybody says.")]),
        choose("What does Lee say?", opt("Offer him a job in the stores, and a fair share", job), opt("It has to stop. Pay it all back, and find work in town", firm), opt("Go away and think about it", [j("Take as long as you like. We're not going anywhere. That's rather the trouble.")]))]
    I.person("joss", COVE, 9, 6, "A man by the cliff", [{"run": "inc.larder.meet"}], here("inc.larder.clue3"), "inc-joss")
    I.person("elsie", COVE, 8, 6, "A little girl", [e("I've got a bucket. It's my cheese bucket.")], here("inc.larder.clue3"), "inc-elsie")
    job, firm, later = "inc.larder.job", "inc.larder.firm", "inc.larder.later"
    I.person("pettifer-after", LH, 10, 13, "Miss Pettifer", [iff({"flag": "inc.larder.clever"}, [p("You worked it out without me? I'd made a list, and everything."), sett(**{"inc.larder.clever": False})]), iff({**LATE, "flag": f"inc.{ID}.before"}, [iff({"flag": job}, [p("He's asked me to be godmother to a horse. I said yes. I don't know what it involves.")], [p("A milk cart came this morning. There was no bill. The driver said to tell the boy with the dog that it's for the cave.")])],
        [iff({"flag": later}, [iff({"flag": job}, [p("He's put the cheeses in order of smell. It's the cleverest thing I've ever seen. I'm still cross.")], [p("I've been leaving a cheese out at night, just in case. Nobody comes for it. I don't like that as much as I thought I would.")])],
        [iff({"flag": job}, [p("So THAT'S how you get a job here? I filled in a form, Lee. I filled it in three times. It wanted to know my shoe size.")], [p("Rules are rules. I did give the little one my lunch. That isn't a rule. That's a sandwich.")])])])], I.when(f"{Q}.end"), "inc-pettifer")
    I.person("joss-after", LH, 7, 12, "Joss Tarrow", [iff({**LATE, "flag": f"inc.{ID}.before"}, [j("I've got my milk round back, every village on the road. The first churn always comes here.")], [iff({"flag": later}, [j("I've paid for the biscuits as well. Nan gave me my button back. She'd sewn it on to a new coat.")], [j("I've counted the cheeses twice. There are nine. There'll be nine tomorrow, too.")])])], I.when(job), "inc-joss")
    I.person("elsie-after", LH, 8, 11, "Elsie", [iff({**LATE, "flag": f"inc.{ID}.before"}, [e("I'm not scared of the dark. I lived in a cave. I told everybody that, when the lamp went out, and then I held their hands.")], [iff({"flag": later}, [e("I've got my own bed! It hasn't even got any crabs in it.")], [e("Dad says we live here now. Is there still cheese?")])])], I.when(job), "inc-elsie")
    I.person("list", LH, 7, 12, "A list, pinned up", [n("TWO CHEESES, PAID. ONE LOAF, PAID. FOUR BISCUITS, PAID. ONE JAR OF JAM. NO, TWO, I'VE ASKED HER. PAID. THANK YOU FOR THE SUPPER. J. TARROW.")], I.when(firm, later))


FOLK.update({"inc-homeboard": dict(made="homeboard", h=1.5), "inc-notice": dict(made="doorsign", h=1.0)})
def spoon(I):
    """The quartermaster and the Mayor have fallen out over a spoon. It isn't about the spoon."""
    G, C = I.G, I.C; n, say, iff, opt, choose, sett, toast, sfx, mood, fade, S = (G[k] for k in ("n", "say", "iff", "opt", "choose", "sett", "toast", "sfx", "mood", "fade", "S")); ID = "spoon"; Q = f"quest.inc-{ID}"
    s, m = (lambda t: say("snooze", t)), (lambda t: say("mayor", t)); run = lambda k: {"run": f"inc.spoon.{k}"}
    I.begin(ID, "A spoon", ["Forewoman Snooze and Mayor Pennyworth have fallen out over a spoon. Hear what each of them has to say.", "Snooze and the Mayor want Lee to settle it. Talk to either of them again. You can ask them more first."], [
        sfx("clank"), {"look": {"x": 16, "y": 8}}, n("There's a row going on up on the headland. It seems to be about a spoon."), toast("Snooze and the Mayor have fallen out. Hear them both.")], needs=("chair.snooze", "chair.mayor"), block=("kd.broken.clanghammer", "kd.broken.puddlebrook"))
    both = lambda me, other: [sett(**{f"inc.spoon.{me}": True}), iff({"flag": f"inc.spoon.{other}", "not": f"{Q}.2"}, [sett(**{f"{Q}.2": True}), toast("Both of them want Lee to settle it.")])]
    settle = {**opt("I'm ready to settle this", [run("settle")]), "when": {"flag": f"{Q}.2"}}
    S["inc.spoon.snooze"] = [iff({"flag": "inc.spoon.s"}, [s("Thirty-nine, Lee. I've counted again.")], [s("Forty spoons. I count them every night. Last night there were thirty-nine, and I know exactly who's got the other one.")]), *both("s", "m"),
        choose("What does Lee say?", opt("It's only a spoon", [s("That's what HE said.")]), opt("I'll get you another spoon", [s("I don't want another spoon. Then I'd have forty, and it would be a lie.")]),
               opt("What happens when you've counted them?", [mood("tender"), s("One spoon each, Lee. If they're all back in the drawer at night, then everybody came home and had their supper."), s("The night that the ships came to Clanghammer, I had eleven left over. I sat there with the drawer open till they'd all walked in. I've counted ever since."), sett(**{"inc.spoon.why1": True})]), settle)]
    S["inc.spoon.mayor"] = [iff({"flag": "inc.spoon.m"}, [m("I stand by my spoon!")], [m("It was a perfectly good spoon, and I needed something to bang on the table! I was calling a MEETING!")]), *both("m", "s"),
        choose("What does Lee say?", opt("Couldn't you just shout?", [m("I DID shout. I ALWAYS shout.")]), opt("Give it back, please", [m("I shall give it back when she stops calling me a cutlery burglar!")]),
               opt("Who came to the meeting?", [mood("tender"), m("Ah. Well. Nobody, as it happens."), m("In Puddlebrook I'd bang a spoon and the whole square would come. Everybody here is so busy, and so brave. I only wanted to be some use to somebody."), sett(**{"inc.spoon.why2": True})]), settle)]
    one = [s("Forty. Thank you. That's all I wanted."), m("Quite right. A rule is a rule. I'll hold my meetings... quietly."), *I.end(ID, "drawer"), toast("The spoon is back in its drawer.")]
    two = [m("SPLENDID! Meeting at six! Bring a chair!"), s("Thirty-nine, then. I'll just lie there and wonder. I do that anyway."), *I.end(ID, "meeting"), toast("The Mayor keeps the spoon.")]
    three = [mood("tender"), m("You want to know who's home. And I... could READ IT OUT! Every night! LOUDLY!"), s("Every name?"), m("EVERY name!"), n("By teatime there's a board outside, with a hook for everybody. At sundown the Mayor reads it out, and each time somebody shouts \"Here!\", Snooze hangs up a name."),
             s("All home."), m("ALL HOME!"), *I.end(ID, "board"), toast("Nobody can remember what happened to the spoon.")]
    S["inc.spoon.settle"] = [choose("How does Lee settle it?", opt("Snooze is right. The spoon goes back", one), opt("The Mayor is right. He can keep the spoon", two), {**opt("One of you counts. One of you calls. Do it together", three), "when": {"flag": ["inc.spoon.why1", "inc.spoon.why2"]}}, opt("Not yet", []))]
    drawer, meeting, board, later = (f"inc.spoon.{k}" for k in ("drawer", "meeting", "board", "later"))
    three = lambda who, b, mt, d: [iff({"flag": board}, [who(b)], [iff({"flag": meeting}, [who(mt)], [who(d)])])]
    S["inc.spoon.snooze1"] = three(s, "Everybody's home. I heard them all say so. I'm still short of a spoon, and do you know, I don't mind.", "Thirty-nine. I counted twice. Don't look at me like that, I'm only saying.", "Forty, Lee. Forty! I counted them again, just because it was nice.")
    S["inc.spoon.mayor1"] = three(m, "I've been practising the names. CHARLEE is my favourite. It has such a good echo!", "Two people came to my meeting! One of them was me!", "I tried banging on the table with a carrot. It isn't the same. It's also now soup.")
    # if Lee marches on her home while this is going on, a spoon is the last thing anybody is thinking about
    G["zones"].append({"map": LH, "area": [0, 0, 200, 200], "when": {"flag": [f"{Q}.1", "kd.broken.clanghammer"], "not": f"{Q}.end"}, "do": [sett(**{f"{Q}.end": True, "inc.spoon": "dropped", "inc.spoon.dropped": True, "inc.on": False}), iff({"not": "inc.lift.from"}, [sett(**{"inc.lift": False, "quest.inc-lift2.1": False})])]})
    S["inc.spoon.snooze2"] = [iff({"flag": board}, [s("The night the lamp went out, he read that list in the pitch dark. One of ours didn't answer. He left the hook empty, and read it out every night till it was full.")], [iff({"flag": meeting}, [s("I carved a new fortieth spoon out of a chair leg. It isn't the same. But it's been a comfort.")], [s("He never touched the spoons again. I left one out for him once. He didn't notice. I was a bit sorry.")])])]
    S["inc.spoon.mayor2"] = [iff({"flag": board}, [m("I've written a great many speeches. That list is the best one, you know. It's only names.")], [iff({"flag": meeting}, [m("Somebody came to my last meeting! Mr Pottle! He was lost, but he stayed!")], [m("When the lamp went out I banged two saucepan lids together. They ALL came to that one.")])])]
    I.test(ID)
    I.person("homeboard", LH, 17, 8, "Who's home", [iff({"flag": later}, [n("WHO'S HOME: every hook is full. Somebody has added CHARLEE, twice, in case he goes out and comes back.")], [n("WHO'S HOME. There's a hook for everybody at the lighthouse. Lee's is at the top.")])], I.when(board))
    I.person("notice", LH, 17, 8, "A notice", [iff({"flag": meeting}, [n("MEETING TONIGHT. SUBJECT: MORE MEETINGS. PLEASE BRING YOUR OWN SPOON.")], [n("THE MAYOR'S MEETING WILL NOW BE HELD IN A WHISPER. PLEASE LEAN IN.")])], I.when(f"{Q}.end", no=[board, "inc.spoon.dropped"]))


ALL = [washed, escape, larder, spoon]


def add(G, C):
    I = Incidents(G, C)
    for f in ALL: f(I)
    I.finish()


def last(G):
    """At the very end of part1.py: Snooze and the Mayor say it where they always stand, before anything else they've got to say."""
    iff, sett = G["iff"], G["sett"]
    for a in G["actors"]:
        if a["id"] == "marisol-lh": a["talk"] = [iff({"stage": hq.HQ_STAGES, "flag": "inc.lift.from", "not": "hq.dock1"}, [{"run": "inc.lift.home"}], a["talk"])]  # she said she'd wait
    hqchallenges.last(G)
    if spoon not in ALL: return
    run = lambda k: {"run": f"inc.spoon.{k}"}
    for a in G["actors"]:
        if a["id"] in ("snooze-lh", "mayor-lh"):
            k = a["id"][:-3]; was = a["talk"]; a["talk"] = [iff({"stage": hq.HQ_STAGES, "flag": f"quest.inc-spoon.1", "not": f"quest.inc-spoon.end"}, [run(k)], [iff({**LATE, "flag": "inc.spoon.before", "not": f"inc.spoon.told-{k}"}, [run(k + "2"), sett(**{f"inc.spoon.told-{k}": True})], [iff({"stage": [*WINDOW, *AFTER], "flag": f"quest.inc-spoon.end", "not": [f"inc.spoon.said-{k}", "inc.spoon.dropped", "kd.broken." + ("clanghammer" if "snooze" in k else "puddlebrook")]}, [run(k + "1"), sett(**{f"inc.spoon.said-{k}": True})], was)])])]
