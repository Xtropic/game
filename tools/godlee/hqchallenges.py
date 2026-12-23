"""One real test in each lighthouse incident (Mathew, 23 December 2026: "yes, add the four challenges tonight"), so Lee has to think as well as choose.

hqincidents.py tells the stories, and works without this file: take a name out of ALL and that incident is the gentle one again. Each is called from
its incident as I.test("perrin", ...) and hands back the steps to play instead. No timers: nothing moves until Lee does something.
"""
COVE = "gl-hq-cove"


def patrol(I, base, end, keep, send):
    """Three grey troopers are searching the cove for Perrin. Their lanterns show where they're looking. Lee and Perrin go from the rocks to the log to the
    tunnel, and what the troopers say to each other gives away which sound will draw off which of them. They only ever see a boy and a dog, and shoo him back.
    inc.patrol: 1 at the rocks, 2 at the log; inc.patrol.sea, .jetty: who has been drawn off; inc.patrol.plan: what Lee chose; inc.patrol.away: he left them hiding."""
    G, C = I.G, I.C; n, say, iff, opt, choose, sett, toast, sfx, mood, fade, goto, S = (G[k] for k in ("n", "say", "iff", "opt", "choose", "sett", "toast", "sfx", "mood", "fade", "goto", "S"))
    G["cast"].update(gruff="A tall trooper", tired="A tired trooper", corporal="A corporal"); q, a, b, c = (lambda t: say("perrin", t)), (lambda t: say("gruff", t)), (lambda t: say("tired", t)), (lambda t: say("corporal", t))
    F = "inc.patrol"; ROCKS, LOG = (6, 8, "right"), (10, 9, "up"); here = lambda *f, no=(): {**base, "flag": [base["flag"][0], *f], "not": [end, *no]}; on = lambda *f, no=(): here(F, *f, no=no); run = lambda k: {"run": f"{F}.{k}"}
    walk = lambda who, *path: {"ride": {"who": f"inc-{who}", "path": [list(p) for p in path], "solo": True, "soft": True}}
    # who stands where, before and after; and the light of each one's lantern, which is where he's looking
    m = C.maps[COVE]
    def trooper(id, name, talk, spots):
        for (x, y), flags, no in spots: I.person(id, COVE, x, y, name, [run("seen")], on(*flags, no=no), "inc-trooper"); I.C.actors[-1]["id"] = f"inc-{id}" + ("" if no else "-off")
    trooper("tired", "A tired trooper", None, [((8, 7), (), ["inc.patrol.sea"]), ((13, 11), ("inc.patrol.sea",), [])])
    trooper("corporal", "A corporal", None, [((13, 6), (), ["inc.patrol.jetty"]), ((19, 10), ("inc.patrol.jetty",), [])])
    trooper("gruff", "A tall trooper", None, [((15, 9), (), ["inc.patrol.jetty"]), ((20, 11), ("inc.patrol.jetty",), [])])
    # their lanterns show up best in the dusk; back to daylight whenever Lee isn't there
    dusk, dawn = iff({"eq": {"light": "day"}}, [sett(**{"light": "dusk", f"{F}.day": True})]), iff({"flag": f"{F}.day"}, [sett(**{"light": "day", f"{F}.day": False})])
    for f in C.actors:  # Lee's friends have the evening off
        if f["map"] == COVE and f["id"].startswith("hq-in-"): f["when"] = {**f.get("when", {}), "not": F}
    lit = lambda x0, y0, x1, y1, flags=(), no=(): (m.items.append(dict(pic=f"made/lamplight:{x1 - x0 + 1}.{y1 - y0 + 1}", x=(x0 + x1 + 1) / 2 - 3.5, y=y1 + (6.5 - (y1 - y0 + 1)) / 2, w=7, dy=0, flat=True, when={"flag": [F, *flags], **({"not": list(no)} if no else {})})),
        G["zones"].append({"map": COVE, "area": [x0, y0, x1, y1], "when": on(*flags, no=[f"{F}.away", *no]), "do": [run("seen")]}))
    lit(7, 5, 9, 11, no=["inc.patrol.sea"]); lit(11, 5, 14, 7, no=["inc.patrol.jetty"]); lit(13, 8, 16, 10, no=["inc.patrol.jetty"])
    back = [iff({"atLeast": {F: 2}}, [goto(COVE, *LOG)], [goto(COVE, *ROCKS)])]
    S[f"{F}.seen"] = [iff({"flag": f"{F}.told"}, [c("You again? Back over there, sonny, where I can't trip over you.")], [c("Halt! ...Oh. It's a boy and a dog. Have you seen another boy? Grey jersey, looks sorry for himself?"), n("Lee shakes his head. Charlee shakes everything."), c("Well, keep out of the light. We're searching. It's very official."), sett(**{f"{F}.told": True})]), *back]
    # behind the rocks
    leave = opt("Leave Perrin well hidden, and come back later", [sett(**{f"{F}.away": True}), dawn, q("I won't move. I'm good at not moving."), goto(C.rooms["cellar"][0], 5, 5, "up")])
    S[f"{F}.rocks"] = [iff({"flag": f"{F}.sea"}, [q("He's gone down to the water! Now, quick, to the log, before he runs out of seals.")], [
        b("I hate this beach. The only good thing about it is the seals. Did you hear a splash? I'd love it to be a seal."), c("Never mind seals. Eyes on the sand."),
        run("rocks2")])]
    S[f"{F}.rocks2"] = [choose("What does Lee do?", opt("Throw a stone at the cliff", [sfx("knock"), b("Something knocked."), c("It's a cliff. They do that. Eyes on the sand."), q("He never even turned round. What does he WANT to hear?"), run("rocks2")]),
               opt("Throw a stone in the sea", [sfx("splash"), b("A SEAL!"), walk("tired", (8, 7), (9, 8), (9, 10), (13, 11)), sett(**{f"{F}.sea": True}), q("It worked! He's not looking at the sand any more. We can get to the log.")]),
               opt("Get Charlee to howl", [sfx("groan"), c("What was THAT?"), b("Wolf. I'm staying right here, Corporal, in the light, with you."), q("Now he's holding the lantern even tighter."), run("rocks2")]), leave, opt("Wait, and think", []))]
    # behind the log
    S[f"{F}.log"] = [iff({"flag": f"{F}.jetty"}, [q("There's nobody by the tunnel. Now!")], [
        a("That fishing net keeps rattling, Corporal. That's four times I've been to look at it."), c("Then stop looking at it. Think! The boy's got no food and no boat. What's he going to want?"), a("A sandwich?"), c("A BOAT. If you hear one creak of that jetty, we all run."),
        run("log2")])]
    S[f"{F}.log2"] = [choose("What does Lee do?", opt("Rattle the fishing net", [sfx("clank"), a("There goes that net again."), c("Leave it."), q("They've stopped listening to the net. What are they waiting for?"), run("log2")]),
               opt("Throw a stone in the sea", [sfx("splash"), c("Was that a boat?"), a("That was a plop, Corporal. Boats creak."), q("Nearly! They both looked up."), run("log2")]),
               opt("Throw a stone on to the jetty", [sfx("knock"), c("The jetty! He's after a boat! RUN!"), walk("corporal", (13, 6), (14, 8), (19, 10)), sett(**{f"{F}.jetty": True}), q("They've all gone. The tunnel's dark. Come on!")]), leave, opt("Wait, and think", []))]
    I.person("perrin-log", COVE, 11, 9, "Perrin", [run("log")], here(f"{F}.2"), "inc-perrin-grey")
    z = lambda area, when, do: G["zones"].append({"map": COVE, "area": area, "when": when, "do": do})
    z([9, 9, 12, 10], on(f"{F}.sea", no=[f"{F}.2", f"{F}.away"]), [sett(**{f"{F}.2": True, F: 2}), q("Made it. Get down! There are two more of them, by the tunnel."), run("log")])
    z([12, 5, 13, 6], on(f"{F}.2", f"{F}.jetty", no=[f"{F}.away"]), [sett(**{F: False, f"{F}.over": True}), dawn, b("It was a crab, Corporal."), c("Back to the ship. Nobody mentions the crab."), q("We're through. I've never liked a crab so much."), iff({"eq": {f"{F}.plan": "stay"}}, keep, send)])
    z([4, 4, 22, 14], on(f"{F}.away"), [sett(**{f"{F}.away": False}), dusk, n("Lee creeps back round the edge of the cove, in the dark."), *back])
    I.favours["inc-perrin"]["steps"].append("Get Perrin from the rocks to the log, and from the log to the tunnel. Keep out of the lantern light, and listen to what the troopers say.")
    def start(plan): return [sett(**{"quest.inc-perrin.2": True, F: 1, f"{F}.plan": plan}), dusk, sfx("knock"), mood("tension"), n("A boat bumps on the sand. Three lanterns come ashore. Grey coats."), q("They've come back for me."), {"look": {"x": 13, "y": 7}},
        toast("Keep out of the lantern light. Get Perrin to the tunnel."), run("rocks")]
    return start


FOLK = {"inc-trooper": dict(of="scout")}
ALL = {"perrin": patrol}
