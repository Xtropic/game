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
import cities, hq

LH, LAMP, COVE = "gl-lighthouse", "gl-lamproom", "gl-hq-cove"
OPEN, LATE = {"stage": hq.HQ_STAGES}, {"stage": hq.stages(100, 110)}
WINDOW = hq.stages(36, 69)          # when they may start
AFTER = ["g110"]                    # and, once everything is over, the ones nobody has met yet
BATTLE = "public-godlee/battle/gl-"
FOLK = {}


class Incidents:
    def __init__(I, G, C): I.G, I.C, I.all, I.favours = G, C, [], {}
    def when(I, *flags, no=(), stages=None): return {"stage": stages or hq.HQ_STAGES, **({"flag": list(flags)} if flags else {}), **({"not": list(no)} if no else {})}
    def person(I, id, m, x, y, name, talk, when, look=None):
        m, x, y = I.C.at(m, x, y); a = I.G["actor"](f"inc-{id}", m, x, y, look or f"inc-{id}", talk, when, name); I.C.actors.append(a); return a
    def begin(I, id, name, steps, scene, needs=(), late=True, where="The old lighthouse", block=()):
        """scene: what happens as it starts. steps: what the notebook says to do. needs: flags that must be on."""
        sett = I.G["sett"]; I.favours[f"inc-{id}"] = dict(name=name, where=where, steps=steps, city=True)
        I.all.append((id, needs, late, block, [sett(**{f"quest.inc-{id}.1": True, "inc.on": True}), {"mark": "inc.last"}, *scene]))
    def end(I, id, chose): return [I.G["sett"](**{f"inc.{id}": chose, f"inc.{id}.{chose}": True, f"quest.inc-{id}.end": True, "inc.on": False}), {"mark": f"inc.{id}.at"}, I.G["iff"]({"stage": WINDOW}, [I.G["sett"](**{f"inc.{id}.before": True})])]
    def finish(I):
        for a in I.C.actors: assert not a["id"].startswith("inc-") or a["look"] == "glint" or a["look"] in FOLK, (a["id"], a["look"])
        iff, sett = I.G["iff"], I.G["sett"]; ids = lambda late: [x for x in I.all if x[2] or not late]
        def first(late):
            out = []
            for id, needs, _l, block, do in reversed(ids(late)): out = [iff({**({"flag": list(needs)} if needs else {}), "not": [f"quest.inc-{id}.1", *block]}, do, out)]
            return out
        free = lambda do: [iff({"eq": {"kd.own.yak-pass": "lee"}, "not": "riftScene.cloudspire"}, [], do)]
        for r in ("clanghammer", "emberglen", "sunmarch", "cloudspire"): free = (lambda f, r: lambda do: [iff({"flag": f"kd.broken.{r}", "not": f"amends.{r}.1"}, [], f(do))])(free, r)
        zone = lambda stages, do, *flags: I.G["zones"].append({"map": LH, "area": [13, 10, 17, 15], "when": {"stage": stages, "flag": ["chair.nan", "tut.ledger", *flags], "not": "inc.on"}, "do": do})
        spaced = lambda: free([iff({"sameStage": "inc.last"}, [], first(False))])
        zone(["g36"], spaced(), "riftScene.clanghammer"); zone(["g60"], spaced(), "riftScene.emberglen"); zone([s for s in WINDOW if s not in ("g36", "g60")], spaced()); zone(AFTER, free(first(True)))
        for id, *_ in I.all:  # "later" is the first stage after it ended (or, once everything is over, the next time Lee is home)
            on = [sett(**{f"inc.{id}.later": True})]
            I.G["zones"].append({"map": LH, "area": [0, 0, 200, 200], "when": {"stage": hq.HQ_STAGES, "flag": f"quest.inc-{id}.end", "not": f"inc.{id}.later"}, "do": [iff({"sameStage": f"inc.{id}.at"}, [iff({"stage": AFTER}, on)], on)]})
        p = os.path.join(cities.DATA, "godlee", "favours.json"); d = json.load(open(p)); d.update(I.favours)
        with open(p, "w") as f: json.dump(d, f, indent=1); f.write("\n")


FOLK.update({"inc-perrin-grey": dict(of="ch-boy", faded=.92), "inc-perrin": dict(of="ch-boy", hue=-130, light=1.08), "inc-hobday": dict(of="mw-twig", hue=175), "inc-reddaway": dict(of="mw-nutter", hue=-60), "inc-yellowdoor": dict(made="yellowdoor", h=.8), "inc-bottle": dict(made="bottle", h=.55)})
def washed(I):
    """A frightened boy off a grey ship, washed up in the cove. Take him in, or see him safely home."""
    G, C = I.G, I.C; n, say, iff, opt, choose, sett, toast, sfx, mood, fade, goto, S = (G[k] for k in ("n", "say", "iff", "opt", "choose", "sett", "toast", "sfx", "mood", "fade", "goto", "S")); ID = "perrin"
    G["cast"].update(perrin="Perrin", hobday="Hobday", reddaway="Mrs Reddaway"); p, h, r = (lambda t: say("perrin", t)), (lambda t: say("hobday", t)), (lambda t: say("reddaway", t))
    Q = f"quest.inc-{ID}"
    I.begin(ID, "Somebody in the cove", ["After the storm, Charlee heard something down below. Take the trapdoor in the lamp room, and go through the cellar to the cove."], [
        mood("tension"), sfx("wind"), n("The wind gets up out of nowhere. For ten minutes the sea tries to climb the headland. Then it stops, as if somebody has shut a door."), {"look": {"x": 6, "y": 7}},
        n("Charlee runs to the tower and whines at the lamp room floor. There's something down there, in the cove."), toast("Go down the trapdoor in the lamp room, to the cove.")], needs=("chair.marisol",), late=False)
    here = I.when(f"{Q}.1", no=[f"{Q}.end"], stages=WINDOW)
    keep = [mood("tender"), n("Lee holds out a hand. It takes a long time. Then a cold grey one takes hold of it."), p("They'll be angry that I'm gone. I don't think they'll know my name, though. Nobody ever asked it. It's Perrin."),
            fade("Up through the tunnel, slowly, to Nan's fire."), *I.end(ID, "stay"), goto("gl-in-hq-cottage", 3, 5, "up"), p("It's warm. I'd forgotten that it could be."), toast("Perrin is staying at the cottage.")]
    send = [mood("tender"), n("Lee fetches bread, cheese and his own spare coat. It's too small. Perrin puts it on anyway, and does up every button."), p("Nobody asked me what I wanted before. I want to go home. My name's Perrin. In case anybody comes looking."),
            fade("Captain Ami's boat slips out on the evening tide, close to the shore, with no lamp lit."), *I.end(ID, "sent"), goto(COVE, 6, 8, "left"), n("The beach is empty again. There's one grey glove on the sand."), toast("Perrin is on his way home.")]
    pick = [choose("What does Lee do?", opt("Bring him up to the lighthouse", keep), opt("Send him home on Ami's boat, with food and a coat", send), opt("Ask what people up on the headland think first", [p("I'll wait. I'm good at waiting."), toast("Two people are talking about it, up on the headland.")]))]
    S["inc.perrin.meet"] = [iff({"flag": "inc.perrin.met"}, [p("I'm still here. I didn't know where else to be.")], [mood("tension"), sett(**{"inc.perrin.met": True}),
        n("A boy is sitting behind the rocks, wet through, in an Armada jersey. The colour has gone out of him, right to the ends of his fingers."),
        p("Please don't shout. I'm not with them. I was, this morning."), p("They were taking the fishing boats from a village. All of them, and it was all they had. I was meant to hold the rope. I let go of it."),
        p("Then the storm came. I don't know if I fell in or jumped."), p("I've been trying to think what colour our front door is, at home. I can't. I've been trying all day.")]), *pick]
    I.person("perrin", COVE, 5, 8, "A boy in a grey jersey", [{"run": "inc.perrin.meet"}], here, "inc-perrin-grey")
    # two people who don't agree, and who don't agree with Lee either
    stay, sent, later = "inc.perrin.stay", "inc.perrin.sent", "inc.perrin.later"
    I.person("hobday", LH, 18, 13, "Hobday", [iff({**LATE, "flag": f"inc.{ID}.before"}, [iff({"flag": stay}, [h("That lad was up all night when the lamp went out, filling buckets. Nobody asked him to.")], [h("You did right by him, I think. I still look down at that beach whenever it's stormy.")])],
        [iff({"flag": later}, [iff({"flag": stay}, [h("He's teaching me to peel a potato in one go. I'm sixty-eight. I thought I knew how to peel a potato.")], [h("Your spare coat came back in the post, washed and mended. That's a good home he's got.")])],
        [iff({"flag": stay}, [h("I'd have done the same. Mind you, I don't sleep next door to him, and Mrs Reddaway does.")], [iff({"flag": sent}, [h("You were fair to him, and he's got a coat. But he was shaking, Lee. I'd have kept him.")],
        [iff({"flag": "inc.perrin.met"}, [h("One of theirs? He's a boy, and he's cold. When I was a boy I did what I was told as well. It took me years to stop."), h("Mind you, I'm not the one they took a street from. Ask Mrs Reddaway.")], [h("Did you see that storm? I've lost my hat. If you see a hat going past, it's mine.")])])])])])], I.when(f"{Q}.1"))
    I.person("reddaway", LH, 19, 11, "Mrs Reddaway", [iff({**LATE, "flag": f"inc.{ID}.before"}, [iff({"flag": stay}, [r("I knitted that boy a second jumper. Don't look at me like that. The first one had shrunk.")], [r("I've been thinking about that boy. If he ever comes back, tell him that I've got wool.")])],
        [iff({"flag": later}, [iff({"flag": stay}, [r("I still can't look at that grey jersey. So I've knitted him a new one. That's all it is. It's not a present.")], [r("He had a bundle of letters to his sister inside that jersey, Hobday says. They never let him post one. I didn't know that.")])],
        [iff({"flag": stay}, [r("You didn't ask us, did you? I'm sleeping at the other end of the row tonight. I'm not cross with you, Lee. I'm just not ready.")], [iff({"flag": sent}, [r("Thank you. I'll sleep tonight. I wouldn't have wished him any harm. I just couldn't have passed him the salt.")],
        [iff({"flag": "inc.perrin.met"}, [r("I had a red gate, and a street full of flowers. Then a grey ship came. I still can't see what colour anything is on that street."), r("Maybe he's sorry. I hope he is. But I came here to feel safe, and I'd hear him through the wall.")], [r("That wind took all my washing. Every sock. The gulls look very smart.")])])])])])], I.when(f"{Q}.1"))
    # afterwards: he stays, and the colour comes back; or a bottle comes in on the tide
    I.person("perrin-in", "in:cottage", 2, 4, "Perrin", [iff({**LATE, "flag": f"inc.{ID}.before"}, [p("When the war's over I'm going home to visit. I'm going to knock on our front door, and stand back, and look at it.")],
        [p("It's YELLOW! Our front door. I was drying a plate and there it was. I painted it quickly, before it could go away. Look, over there on the wall.")])], I.when(stay, later), "inc-perrin")
    I.person("perrin-new", "in:cottage", 2, 3, "Perrin", [p("I've dried all the plates. Is there anything else? I'd like there to be something else.")], I.when(stay, no=[later]), "inc-perrin-grey")
    I.person("bottle", COVE, 14, 10, "A bottle on the sand", [n("A letter in a bottle. HOME SAFE. THE DOOR IS YELLOW. I STOOD AND LOOKED AT IT FOR SO LONG THAT MY SISTER THOUGHT I WAS SELLING SOMETHING. THANK YOU FOR THE COAT. PERRIN."),
        n("He's put a little painting in with it. Lee knows just where to hang that."), sett(**{"inc.perrin.bottle": True})], I.when(sent, later, no=["inc.perrin.bottle"]))
    art = C.roomart[C.rooms["cottage"][0]]["items"]
    for w in ({"flag": [stay, later]}, {"flag": "inc.perrin.bottle"}): art.append(dict(pic="made/yellowdoor", x=1 + 1.95, y=0, w=.55, dy=0, flat=True, when=w))
    # nobody came in time: he has gone by himself, and he's all right
    G["zones"].append({"map": LH, "area": [0, 0, 200, 200], "when": {"stage": hq.stages(70, 110), "flag": f"{Q}.1", "not": f"{Q}.end"}, "do": I.end(ID, "gone")})
    I.person("chalk", COVE, 5, 7, "Writing on the rock", [n("Chalked on the rock, above the tide line: A FISHING BOAT IS TAKING ME HOME. THANK YOU FOR LEAVING THE LAMP ON.")], I.when("inc.perrin.gone"), "glint")


ALL = [washed]


def add(G, C):
    I = Incidents(G, C)
    for f in ALL: f(I)
    I.finish()
