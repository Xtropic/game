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
        for i, ((x, y), flags, no) in enumerate(spots): I.person(id + ("", "-off", "-jetty")[i], COVE, x, y, name, talk if talk and i == 1 else [run("seen")], on(*flags, no=no), "inc-trooper")
    trooper("tired", "A tired trooper", None, [((8, 7), (), ["inc.patrol.sea"]), ((16, 10), ("inc.patrol.sea",), ["inc.patrol.ran3"]), ((21, 10), ("inc.patrol.ran3",), [])])
    trooper("corporal", "A corporal", None, [((13, 6), (), ["inc.patrol.ran1"]), ((19, 10), ("inc.patrol.ran1",), [])])
    trooper("gruff", "A tall trooper", None, [((15, 9), (), ["inc.patrol.ran2"]), ((20, 11), ("inc.patrol.ran2",), [])])
    # their lanterns show up best in the dusk; back to daylight whenever Lee isn't there
    dusk, dawn = iff({"eq": {"light": "day"}}, [sett(**{"light": "dusk", f"{F}.day": True})]), iff({"flag": f"{F}.day"}, [sett(**{"light": "day", f"{F}.day": False})])
    for f in C.actors:  # Lee's friends have the evening off
        if f["map"] == COVE and f["id"].startswith("hq-in-"): f["when"] = {**f.get("when", {}), "not": F}
    lit = lambda x0, y0, x1, y1, flags=(), no=(): (m.items.append(dict(pic=f"made/lamplight:{x1 - x0 + 1}.{y1 - y0 + 1}", x=(x0 + x1 + 1) / 2 - 3.5, y=y1 + (8 - (y1 - y0 + 1)) / 2, w=7, dy=0, flat=True, when={"flag": [F, *flags], **({"not": list(no)} if no else {})})),
        G["zones"].append({"map": COVE, "area": [x0, y0, x1, y1], "when": on(*flags, no=[f"{F}.away", *no]), "do": [run("seen")]}))
    lit(7, 5, 9, 11, no=["inc.patrol.sea"]); lit(11, 5, 14, 7, no=["inc.patrol.jetty"]); lit(13, 8, 16, 10, no=["inc.patrol.jetty"])
    back = [iff({"atLeast": {F: 2}}, [goto(COVE, *LOG)], [goto(COVE, *ROCKS)])]
    S[f"{F}.seen"] = [mood("tension"), iff({"flag": f"{F}.told"}, [c("You again? Back over there, sonny, where I can't trip over you.")], [c("Halt! ...Oh. It's a boy and a dog. Have you seen another boy? Grey jersey, looks sorry for himself?"), n("Lee shakes his head. Charlee shakes everything."), c("Well, keep out of the light. We're searching. It's very official."), sett(**{f"{F}.told": True})]), *back]
    # behind the rocks
    leave = opt("Leave Perrin well hidden, and come back later", [sett(**{f"{F}.away": True}), dawn, {"regroup": True}, q("I won't move. I'm good at not moving."), goto(C.rooms["cellar"][0], 5, 5, "up")])
    S[f"{F}.rocks"] = [mood("tension"), iff({"flag": f"{F}.sea"}, [q("He's gone down to the water! Now, quick, to the log. Please.")], [
        b("I hate this beach. The only good thing about it is the seals. Did you hear a splash? I'd love it to be a seal."), c("Never mind seals. Eyes on the sand."),
        run("rocks2")])]
    S[f"{F}.rocks2"] = [mood("tension"), choose("What does Lee do?", opt("Throw a stone at the cliff", [sfx("knock"), b("Something knocked."), c("It's a cliff. They do that. Eyes on the sand."), q("He never even turned round. What does he WANT to hear?"), run("rocks2")]),
               opt("Throw a stone in the sea", [sfx("splash"), b("A SEAL!"), walk("tired", (8, 7), (9, 8), (9, 10), (16, 10)), sett(**{f"{F}.sea": True}), q("It worked! He's not looking at the sand any more. We can get to the log.")]),
               opt("Get Charlee to howl", [sfx("groan"), c("What was THAT?"), b("Wolf. I'm staying right here, Corporal, in the light, with you."), q("Now he's holding the lantern even tighter."), run("rocks2")]), leave, opt("Wait, and think", []))]
    # behind the log
    S[f"{F}.log"] = [mood("tension"), iff({"flag": f"{F}.jetty"}, [q("There's nobody by the tunnel. Now!")], [
        a("That fishing net keeps rattling, Corporal. That's four times I've been to look at it."), c("Then stop looking at it. Think! The boy's got no food and no boat. What's he going to want?"), a("A sandwich?"), c("A BOAT. If you hear one creak of that jetty, we all run."),
        run("log2")])]
    S[f"{F}.log2"] = [mood("tension"), choose("What does Lee do?", opt("Rattle the fishing net", [sfx("clank"), a("There goes that net again."), c("Leave it."), q("They've stopped listening to the net. What are they waiting for?"), run("log2")]),
               opt("Throw a stone in the sea", [sfx("splash"), c("Was that a boat?"), a("That was a plop, Corporal. Boats creak."), q("Nearly! They both looked up."), run("log2")]),
               opt("Throw a stone on to the jetty", [sfx("knock"), c("The jetty! He's after a boat! RUN!"), walk("corporal", (13, 6), (14, 8), (19, 10)), sett(**{f"{F}.ran1": True}), walk("gruff", (15, 9), (18, 9), (20, 11)), sett(**{f"{F}.ran2": True}), walk("tired-off", (16, 10), (18, 9), (21, 10)), sett(**{f"{F}.ran3": True, f"{F}.jetty": True}), q("They've all gone. The tunnel's dark. Come on!")]), leave, opt("Wait, and think", []))]
    I.person("perrin-log", COVE, 11, 9, "Perrin", [run("log")], here(f"{F}.2", no=[f"{F}.over"]), "inc-perrin-grey"); [I.person(f"perrin-door{k}", COVE, x, y, "Perrin", [q("We're through. I've never liked a crab so much.")], here(f"{F}.over", *on_, no=no_), "inc-perrin-grey") for k, x, y, on_, no_ in (("", 13, 5, [], [f"{F}.left"]), ("2", 11, 6, [f"{F}.left"], []))]  # by the tunnel, until they go up
    z = lambda area, when, do: G["zones"].append({"map": COVE, "area": area, "when": when, "do": do})
    z([9, 9, 12, 10], on(f"{F}.sea", no=[f"{F}.2", f"{F}.away"]), [walk("perrin", (5, 8), (6, 9), (8, 9), (9, 11), (11, 11), (11, 9)), sett(**{f"{F}.2": True, F: 2}), q("Made it. Get down! There are two more of them, by the tunnel."), run("log")])
    for x, path in ((12, ((12, 7), (13, 6), (13, 5))), (13, ((10, 7), (11, 6)))):  # he comes up on the side where Lee isn't
        z([x, 5, x, 6], on(f"{F}.2", f"{F}.jetty", no=[f"{F}.away"]), [walk("perrin-log", (11, 9), (9, 9), (9, 7), *path), sett(**{f"{F}.over": True, f"{F}.left": x == 13}), {"look": {"x": 19, "y": 9, "stay": True}}, b("It was a crab, Corporal."), c("Back to the ship. Nobody mentions the crab."), {"look": {"x": 12, "y": 6, "secs": .7}}, q("We're through. I've never liked a crab so much."), sett(**{F: False}), dawn, {"regroup": True}, iff({"eq": {f"{F}.plan": "stay"}}, keep, send)])
    z([4, 4, 22, 14], on(f"{F}.away"), [sett(**{f"{F}.away": False}), dusk, *back])
    I.favours["inc-perrin"]["steps"].append("Get Perrin from the rocks to the log, and from the log to the tunnel. Keep out of the lantern light, and listen to what the troopers say.")
    creep = [fade("Lee creeps back round the edge of the cove, keeping low."), sett(**{f"{F}.away": False}), dusk, {"follow": ["ash"]}, *back]
    for w in C.steps:  # back down the tunnel: he is behind the rocks before anybody sees him
        if w["map"] == C.rooms["cellar"][0] and COVE in str(w["do"]): w["do"] = [iff({"flag": f"{F}.away"}, creep, w["do"])]
    def start(plan): return [sett(**{"quest.inc-perrin.2": True, F: 1, f"{F}.plan": plan}), dusk, {"follow": ["ash"]}, sfx("knock"), mood("tension"), n("A boat bumps on the sand. Three lanterns come ashore. Grey coats."), q("They've come back for me."), iff({"eq": {f"{F}.plan": "sent"}}, [q("They're between us and the tunnel. And your friend's boat is right round on the far side of the headland.")]), {"look": {"x": 13, "y": 7}},
        toast("Keep out of the lantern light. Get Perrin to the tunnel."), run("rocks")]
    return start


def larder(I):
    """After three clues Lee says who he thinks it was, and where they are now. Every clue points the same way; a wrong guess says which to look at again. Blame
    Forewoman Snooze and she shuts the stores (inc.larder.blamed) until he has said sorry. Returns the flag that means he has worked it out."""
    G = I.G; say, iff, opt, choose, sett, toast, S = (G[k] for k in ("say", "iff", "opt", "choose", "sett", "toast", "S")); Q = "quest.inc-larder"; found = f"{Q}.3"
    p, s = (lambda t: say("pettifer", t)), (lambda t: say("snooze", t)); again = {"run": "inc.larder.who"}; where = {"run": "inc.larder.where"}; look = opt("Go and look at the clues again", [])
    st = I.favours["inc-larder"]["steps"]; st.insert(1, "Miss Pettifer wants to know what you think happened. You can look at all three clues again first: by the stores, in Nan's cottage, and in the cellar.")
    S["inc.larder.guess"] = [iff({"flag": "inc.larder.blamed", "not": "kd.broken.clanghammer"}, [p("You might go and say sorry to Forewoman Snooze first. I would. She's sharpening a pencil.")],
        [iff({"flag": "inc.larder.who"}, [p("One grown-up, and one little one. So where have they got to?"), where], [p("Well? You've seen the crumbs, the biscuit tin and the blanket. So who's been at my cheese?"), again])])]
    S["inc.larder.who"] = [G["mood"]("mystery"), choose("Who does Lee think it was?",
        opt("Two of the kennel critters, a big one and a small one", [p("And which of them can write SORRY? Have another look in that biscuit tin."), toast("Look again: Nan's biscuit tin.")]),
        opt("Forewoman Snooze: she's up all night", [p("Forewoman Snooze, jumping in puddles? ...Oh dear. She's got ears like a bat."), s("I heard that."), sett(**{"inc.larder.blamed": True}), toast("Forewoman Snooze has shut the stores. Go and say sorry.")]),
        opt("Somebody grown up, with a small child", [p("One big, one small, and one blanket between them. And whoever cut that loaf left the big half for somebody else."), p("That isn't a robber, is it? That's somebody's mum. Or somebody's dad."), sett(**{"inc.larder.who": True}), p("So where are they now? They're not in the cellar. I've been down there with a broom."), where]),
        opt("One very hungry sailor", [p("He'd have to have four feet, and two of them don't match. Look at those footprints again."), toast("Look again: the footprints by the stores.")]), look)]
    S["inc.larder.where"] = [G["mood"]("mystery"), choose("Where does Lee think they are?",
        opt("Up at the top of the tower", [p("Not one drip on my stairs, and I mopped them twice. What was in that blanket, Lee?"), toast("Look again: the blanket in the cellar.")]),
        opt("Down in the cove", [p("Wet sand! Of course. That tunnel comes out right on the beach. Go gently, Lee. You don't know how long they've been frightened."), sett(**{found: True}), toast("They're in the cove. Go and see.")]),
        opt("On a ship, far away by now", [p("And who's had this morning's cheese, then? It was still warm. The space where it was, I mean. What was in that blanket?"), toast("Look again: the blanket in the cellar.")]), look)]
    S["inc.larder.sorry"] = [s("I hear that I eat cheese in the middle of the night."), choose("What does Lee say?",
        opt("I'm sorry. I should have looked harder", [s("Forty years I've counted other people's dinners, and I've never touched a crumb. All right. That was a proper sorry."), s("Don't ask who's awake, Lee. Ask who's hungry."), sett(**{"inc.larder.blamed": False}), toast("The stores are open again.")]),
        opt("Well, DO you?", [s("I'm allergic to cheese. It gives me hiccups. You'd have heard me in Clanghammer.")]))]
    return found


def last(G):
    """At the end of part1.py: while Snooze is cross, she says so before anything else, and the stores are shut."""
    if "larder" not in ALL: return
    import hq; iff, n = G["iff"], G["n"]; cross = lambda do, was: [iff({"stage": hq.HQ_STAGES, "flag": "inc.larder.blamed", "not": "kd.broken.clanghammer"}, do, was)]
    for a in G["actors"]:
        if a["id"] == "snooze-lh": a["talk"] = cross([{"run": "inc.larder.sorry"}], a["talk"])
        if a["id"] == "hq-stores": a["talk"] = cross([n("SHUT, says a notice on the stores. THE QUARTERMASTER IS BUSY EATING CHEESE, APPARENTLY. ASK HER YOURSELF, IF YOU DARE.")], a["talk"])


BAG = dict(brick="The warm brick, wrapped in a sock", box="The dark box, with a lid", sea="The bucket of sea water", flowers="The bunch of flowers", pot="The spare flower pot, a size bigger")
WANTS = {  # each of the five: its name, what it wants, and what it thinks of everything (nobody's voice: they are read, not heard)
    1: ("The newt in the pot", "pot", dict(brick="It pats the brick. It offers the brick its pot. The brick doesn't want it.", box="It lifts the pot, looks into the box, says something short in newt, and puts the pot down again.", sea="It gets a drip on its nose, and shuts the pot like a door.", flowers="It plants one, in the hole on top. Now it's a flower pot with a flower in it.",
        pot="Out of the old one, into the new one. There's room to turn round! It sits down inside it, and waits to be carried home.")),
    2: ("The sootwing", "brick", dict(brick="It hugs the brick. It hugs the sock. It walks home behind them with its eyes shut, bumping into things.", box="It gets into the box, finds that there's no fire in there, and gets out again, very slowly, so that Lee knows it's cross.", sea="It looks at the bucket. It looks at Lee. It moves the bucket away from the fire with one foot.", flowers="It sneezes. Now they're black flowers.", pot="It wears the pot as a hat, and goes back to looking at the fire.")),
    3: ("The coal beetle", "box", dict(brick="It rolls the brick into a corner and sits as far away from it as it can. Too bright, too hot, too socky.", box="In it goes, cobwebs and all. The lid shuts by itself. From inside comes a small, happy hum.", sea="Its cobwebs get wet. It looks at Lee for a long time. Lee says sorry to a beetle.", flowers="It holds them upside down, by the petals, to be polite.", pot="It knocks on the pot. It doesn't get in. There's a hole in the top, and light might come through it.")),
    4: ("The tide newt", "sea", dict(brick="Tsssss. It leaves one wet footprint on the brick, and watches it dry up. It looks worried.", box="It looks inside for the tide. No tide.", sea="SPLOSH. It gets in, holds on to the rim with both hands, and nods at Lee. Row!", flowers="It puts them in the rowing boat, very neatly, and goes on waiting.", pot="It fills the pot with sand, turns it over, and takes it off. A castle! But it isn't going anywhere.")),
    5: ("The loftbuck", "flowers", dict(brick="It eats the sock. It leaves the brick.", box="It eats the lid.", sea="It tastes one drop, pulls a terrible face, and has six daisies to take the taste away.", flowers="It follows the bunch all the way home, one bite at a time. By the kennel door there are only stalks. It eats the stalks.", pot="It looks in the pot. There's nothing growing in there. What sort of person brings an empty pot?")),
}
def coax(I, i, home=None):
    """Marnie's bag has five things in it, one for each of the five, and what each of them is doing gives away what it wants. A wrong one is only funny; get all
    five right first time (nothing in inc.escape.slip) and she has something extra to say, and to give."""
    G = I.G; say, iff, opt, choose, sett, S = (G[k] for k in ("say", "iff", "opt", "choose", "sett", "S")); m = lambda t: say("marnie", t)
    if i == 0: return [sett(**{"inc.escape.bag": True}), m("Take my bag: a warm brick, a dark box, a bucket of sea water, a bunch of flowers and a spare pot. There's one thing in there for each of them."), m("Watch what they're doing before you choose. A critter always tells you what it wants. It just doesn't do it out loud.")]
    if i == 9: return [iff({"not": ["inc.escape.slip", "inc.escape.praised"]}, [sett(**{"inc.escape.praised": True}), m("Five out of five, and first time, every one! You LOOKED. Most people only chase."), *I.C.gives(["salve"])])]
    if home is None: return [iff({"flag": "inc.escape.bag"}, [{"run": f"inc.escape.coax{i}"}], [G["toast"]("Marnie has a bag that might help.")])]
    name, want, thinks = WANTS[i]; who = f"kennel{i}"; G["cast"][who] = name; again = {"run": f"inc.escape.coax{i}"}; line = lambda t: {"say": who, "text": t}
    S[f"inc.escape.coax{i}"] = [G["mood"]("funny"), choose("What does Lee get out of the bag?", *[opt(BAG[k], [line(thinks[k]), *(home if k == want else [sett(**{"inc.escape.slip": True}), again])]) for k in BAG], opt("Nothing yet. Watch it a bit longer", []))]
    still = [sett(**{"inc.escape.sat": True}), G["toast"]("It sits down next to Marnie. She has a bag that might help.")] if i == 1 else [G["toast"]("It won't budge. Marnie has a bag that might help, by the kennel.")]
    return [iff({"flag": "inc.escape.bag"}, [again], still)]


def sides(I):
    """The row spreads. Taking sides or making light of it winds everybody up a notch (inc.spoon.t, 0 to 3), and a sign goes up each time; at 2 neither of them will
    talk about it until the signs are down, and Mr Peck won't take his down before Gilda does, because hers went up first. The two of them have each seen
    something, too: hear Snooze, then Gilda, and Lee knows what to ask Snooze; the same with the Mayor and Mr Peck. Only that earns the third way."""
    G = I.G; say, iff, opt, choose, sett, toast, sfx, S = (G[k] for k in ("say", "iff", "opt", "choose", "sett", "toast", "sfx", "S")); LH = "gl-lighthouse"; Q = "quest.inc-spoon"; T = "inc.spoon.t"
    G["cast"].update(gilda="Gilda, who does the drying-up", peck="Mr Peck, who does the chairs"); s, m, g, p = (lambda who: lambda t: say(who, t))("snooze"), (lambda t: say("mayor", t)), (lambda t: say("gilda", t)), (lambda t: say("peck", t))
    st = I.favours["inc-spoon"]["steps"]; st[0] += " Other people have started taking sides. They might have seen something, too. If signs go up, get them taken down: who put theirs up first?"; st[1] = "Settle the row about the spoon, with Snooze or with the Mayor. If there are signs up, get them taken down first: who put theirs up first?"
    up = [iff({"below": {T: 3}}, [{"add": {T: 1}}, sfx("bong"), iff({"atLeast": {T: 3}}, [toast("Now there's a chalk line down the middle. The gulls are choosing ends.")], [iff({"atLeast": {T: 2}}, [toast("Now the Mayor's side has put a sign up, too.")], [toast("Oh dear. Snooze's side has put a sign up.")])])])]
    heated = lambda who, line, do: [iff({"atLeast": {T: 2}}, [who(line)], do)]
    for who, key, calm, line in ((s, "snooze", ("What happens when you've counted them?", "inc.spoon.g"), "I'm not saying one word about it. Not while there are SIGNS."), (m, "mayor", ("Who came to the meeting?", "inc.spoon.p"), "I am not discussing it while there are SIGNS! ...I do like mine, though.")):
        script = list(S[f"inc.spoon.{key}"]); ask = next(x for x in script if "choose" in x)
        for o in ask["options"]:
            if o["label"] == calm[0]: o["when"] = {"flag": calm[1]}  # he has to have heard why it matters
            elif "when" not in o: o["do"] = [*o["do"], *up]
        ask["options"].append(opt("I'll listen a bit more first", [])); S[f"inc.spoon.{key}"][:] = heated(who, line, script)
    here = lambda **c: {**I.when(f"{Q}.1", no=[f"{Q}.end"]), **c}
    S["inc.spoon.gilda"] = [G["mood"]("funny"), iff({"atLeast": {T: 1}, "not": "inc.spoon.down"}, [g("FORTY SPOONS! Oh, hello, Lee. Which side are you on?"), choose("What does Lee say?",
            opt("Yours!", [g("HA! Hear that, Peck?"), *up]), opt("Nobody's. Could the sign come down, please?", [iff({"atLeast": {T: 2}}, [g("Hm. Well. I did put mine up first.")]), g("All right. It was only a pillowcase."), sett(**{"inc.spoon.down": True}), iff({"below": {T: 2}}, [sett(**{T: 0, "inc.spoon.down": False})]), toast("Gilda's sign is down.")]), opt("Nothing", []))],
        [iff({"flag": "inc.spoon.s"}, [g("I went back for my apron last night. She was just standing there, with the drawer open. But she wasn't looking at the spoons, Lee. She was looking at the DOOR."), g("She does that every night, once she's counted. I've never liked to ask her why."), sett(**{"inc.spoon.g": True})], [g("There's a row on, about a spoon. You'd better hear it from her first. She tells it louder.")])])]
    S["inc.spoon.peck"] = [G["mood"]("funny"), iff({"atLeast": {T: 2}, "not": "inc.spoon.down"}, [p("I'll take my sign down when Gilda takes hers down. Hers went up first. Fair's fair.")], [iff({"atLeast": {T: 2}}, [p("Hers is down? Then so is mine. It was giving me a headache, anyway."), sett(**{T: 0, "inc.spoon.down": False}), sfx("ding"), toast("The signs are down. Everybody has gone a bit quiet.")],
        [iff({"flag": "inc.spoon.m"}, [p("I put forty chairs out for that meeting. At seven o'clock I put forty chairs away again. He held the door open for me."), p("He never said a word, Lee. And he ALWAYS says a word. I'd ask him about that, if I were you, and not about the spoon."), sett(**{"inc.spoon.p": True})], [p("I'm for the Mayor! I'm not sure what about. You'd better ask him.")])])])]
    I.person("gilda", LH, 21, 7, "Gilda", [{"run": "inc.spoon.gilda"}], here()); I.person("peck", LH, 13, 7, "Mr Peck", [{"run": "inc.spoon.peck"}], here())
    I.person("side1", LH, 20, 8, "A sign", [G["n"]("FORTY SPOONS OR NO SUPPER. It's written on a pillowcase.")], here(atLeast={T: 1}, **{"not": [f"{Q}.end", "inc.spoon.down"]}), "inc-pillow")
    I.person("side2", LH, 14, 6, "Another sign", [G["n"]("BANG TWICE FOR THE MAYOR. Underneath, somebody has been banging.")], here(atLeast={T: 2}), "inc-bang"); I.person("side3", LH, 17, 8, "A chalk line", [G["n"]("A chalk line. One end says SPOONS and the other says SPEECHES. Something has been pecking at the middle.")], here(atLeast={T: 3}), "inc-chalk")


FOLK = {"inc-trooper": dict(of="scout"), "inc-gilda": dict(of="tidewhistler2", hue=-18), "inc-peck": dict(of="tidewhistler1", hue=12, tint="5a7a9a"), "inc-chalk": dict(made="chalkline", h=1.8), "inc-pillow": dict(made="pillowsign", h=1.5), "inc-bang": dict(made="bangsign", h=1.4)}
ALL = {"perrin": patrol, "larder": larder, "escape": coax, "spoon": sides}
