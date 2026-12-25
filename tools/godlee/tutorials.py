"""God Lee: hands-on tutorials for every system that isn't about critters (Mathew 2026-12-21: "When come across a new part
of the game that has a tutorial, you should have to have a fun play session of that part of the tutorial so that they
find out how it works."). The critter session builds the critter ones.

Each one is the first meeting with a system: a friend talks Lee through doing it once, with a prompt on screen at
every step (BattleDef.coach, ArmyDef.coach), it can't go badly (practice rounds, free coin, a drill against
scarecrows), and it ends on the system's "How it works" card (the card step). While a tutorial is pending, its card is
marked met (guide.<id>) so it doesn't pop up halfway through; the card step shows it at the end.

  pillow fight   Orla, Part 1 (g1)          Daddy: timing, blocking                          card: battles
  market stall   Puddlebrook harbour        Mrs Haddock: buy with a free coin, throw a sock, run   items
  gear page      the sky-ferry (g20)        Daddy: fit a magnet head, then try it on Sid           gear
  ledger         the lighthouse, chair.nan  Nan: Buildings page, a free wall and a guard          thornwick, kingdom
  party page     the first friend Lee asks  that friend: the ledger's Team page                   company
  army drill     the Clanghammer pass       Snooze: council, what beats what, the trick, pause  army
Charlee's big move, finishers, things to throw and council calls are coached in whatever fight they first turn up in
(src/battle/battleScene.ts, flags coach.*).

Called from part1.py with its globals, like the other modules. ARMY is read by armies.py for tools/army/gen.py."""
import json, os

HERE = os.path.dirname(os.path.abspath(__file__))
SKILLS = os.path.join(HERE, "..", "..", "data", "battle", "skills.json")
ITEMS = os.path.join(HERE, "..", "..", "data", "gear", "items.json")

# the lands under Lee's banner, where a wall or a guard counts for Nan's lesson (src/edition/kingdom.ts REALMS)
LAND_REGIONS = ["lighthouse", "puddlebrook", "greyford", "cloudspire", "kite-meadow", "clanghammer", "lower-works", "tidewhistle", "mangroves",
                "emberglen", "fire-terraces", "sunmarch", "qanat-wells", "frostmoor", "ice-gorge"]


def _drill_field(g):
    """A practice field outside Clanghammer: the yard at the top, open ground, a few scarecrows down the bottom."""
    W, H = len(g[0]), len(g)
    for x in range(1, W - 1):
        for y in range(0, 2): g[y][x] = "y"
    for y in range(2, H):
        g[y][W // 2] = ":"
    for x, y in ((2, 7), (3, 7), (2, 8), (3, 8), (W - 3, 4), (W - 4, 4)): g[y][x] = "T"


ARMY = {
    "gl-drill": dict(
        name="Drill: the scarecrow army", simple=True, attack=True, look="rock", limit=240, hard=0.5, quit="Carry on",
        intro=["Snooze's drill. The enemy is a field of scarecrows in old Armada helmets."],
        terrain=None, field=(20, 12, _drill_field),
        commander=dict(name="A scarecrow", cast="warden", level=1),
        ours=[
            dict(id="hq", name="Lee and Charlee", kind="foot", at=[10.5, 1.5]),
            dict(id="riveters", officer="snooze", name="Snooze's riveters", kind="foot", at=[7, 2.5]),
            dict(id="pipes", name="The pipe gang", kind="pike", at=[14, 2.5]),
        ],
        theirs=[
            dict(id="s-straw1", name="Broomstick scarecrows", kind="pike", at=[7, 8], officer="warden", level=1),
            dict(id="s-straw2", name="Hobby-horse scarecrows", kind="horse", at=[14, 8], officer="warden", level=1),
        ],
        plan=[dict(at=999, note="The scarecrows just stand there. They're scarecrows.", orders=[])],
        stratagems=[dict(id="shout", name="Everyone shouts BOO", text="Every riveter shouts BOO at once. The scarecrows don't flinch, but it feels great.",
                         opinions={"hero": "\"Sound is just the air wobbling. Lots of wobbling!\""}, effect=dict(power=dict(kind="cheer", secs=3, does="Your side gets its courage back.")))],
        won="The scarecrows are routed", lost="The scarecrows hold. Somehow.",
        wonNote="For scarecrows, they put up quite a fight.", lostNote="Snooze laughs. You know how it works now.",
        coach=dict(by="Snooze", council="The war council. This is who's coming, and what beats what. Now press To battle!",
                   steps=[  # what finishes each step: src/army/army.ts, ArmyDef.coach
                       dict(say="Swords beat spears. Move the cursor onto the scarecrows with broomsticks, then {pick}!", until="foot>pike"),
                       dict(say="{next} till you've got the friend with spears. Spears beat riders: send them at the hobby horses!", until="pike>horse"),
                       dict(say="Now your trick: {trick}. You get it back after a while.", until="trick"),
                       dict(say="Last thing: {pause}. The clock stops while you think.", until="pause"),
                       dict(say="Stopped! Give all the orders you like, then {pause} again to carry on.", until="go")]),
    ),
}


def _skills_and_items():
    """The pillow (Scarecrow Sid's only move) and the smelly sock (thrown from the pack in Mrs Haddock's practice)."""
    with open(SKILLS) as f: book = json.load(f)
    book["gl.pillow"] = {"name": "Pillow bop", "note": "Melee", "kind": "melee", "dmg": [1, 2], "icon": "paw"}
    book["sock"] = {"name": "Smelly sock", "note": "From the pack: so smelly the foe loses its move", "kind": "craft", "area": "one", "dmg": [3, 5], "proj": "pot", "stun": True}
    with open(SKILLS, "w") as f: json.dump(book, f, indent=1, ensure_ascii=False); f.write("\n")
    with open(ITEMS) as f: data = json.load(f)
    data["items"]["sock"] = dict(name="Smelly sock", heal=0, who="one", battle=True, text="Mrs Haddock's. It's been in her boot all week. Thrown in a fight.")
    with open(ITEMS, "w") as f: json.dump(data, f, indent=2, ensure_ascii=False); f.write("\n")


def _walk(steps, fn):
    """Calls fn(list, index, step) for every step, nested ones too."""
    if not isinstance(steps, list): return
    for i, st in enumerate(list(steps)):
        if not isinstance(st, dict): continue
        fn(steps, steps.index(st), st)
        for k in ("then", "else", "win", "lose"): _walk(st.get(k), fn)
        for o in st.get("options", []): _walk(o.get("do"), fn)


def add(G):
    say, n, run, sett, toast, iff, actor, unit = (G[k] for k in ("say", "n", "run", "sett", "toast", "iff", "actor", "unit"))
    S, actors, zones, cast, battles = G["S"], G["actors"], G["zones"], G["cast"], G["battles"]
    LEE_U, CHARLEE_U, LEE = G["LEE_U"], G["CHARLEE_U"], G["LEE"]
    card = lambda *ids: {"card": list(ids)}
    learned = lambda *ids: {"set": {k: 1 for i in ids for k in (f"guide.{i}", f"guide.read.{i}")}}  # he has just done it: in the Guide, with no "new" badge
    hush = lambda *ids: {"set": {f"guide.{i}": 1 for i in ids}}  # met: no card halfway through; the card step shows it at the end
    cast.update({"stall": "Mrs Haddock"})
    _skills_and_items()

    def any_of(conds, then, els):
        out = els
        for c in reversed(conds): out = [iff(c, then, out)]
        return out

    # ---------------- the pillow fight: Daddy sets up Scarecrow Sid, before Lee leaves for the Mayor (party battles: timing and blocking).
    # Daddy, Orla and the grans never fight (Mathew, 21 December 2026): Daddy coaches from the side and works Sid's pillow ----------------
    battles["gl-tut-pillow"] = {
        "id": "gl-tut-pillow", "name": "Pillow fight with Scarecrow Sid", "backdrop": "yard", "practice": True,
        "intro": ["A pillow fight with Scarecrow Sid. Daddy works his arms. Nobody gets hurt. Except maybe the straw."],
        "won": "Sid falls over!", "lost": "Sid wins this one!",  # the banner crosses the fight: keep it under about 24 letters
        "coach": {"by": "Daddy", "menu": "Pick Wrench combo. Then pick Sid!", "target": "Now choose Sid. He's the one with the pillow!",
                  "hit": "Press {space} just as the ring closes!", "brace": "Sid's swinging! Press {space} on the blue ring to block!"},
        "units": [dict(LEE_U, skills=["gl.combo", "gl.launch"]), CHARLEE_U,
                  unit("sid", "Scarecrow Sid", "scarecrow", "foe", "front", [178, 104], ["gl.pillow"], hp=28, level=1)],
    }
    S["tutSpar"] = [
        {"mood": "funny"},  # score cue (docs/godlee-score.md)
        hush("battles"), learned("leaving"),
        say("dad", "Not so fast, inventor! Lantern Night means a pillow fight. It's the law."),
        n("Daddy props up the old scarecrow from the vegetable patch and ties a pillow to its arm."),
        say("dad", "Meet Scarecrow Sid. Undefeated champion of the garden."),
        say("mum", "It is not the law."),
        say("dad", "It's MY law. Sid, en garde!"),
        n("Daddy works Sid's pillow arm from behind like a puppet. Charlee wags so hard his whole back end wobbles."),
        {"battle": "gl-tut-pillow"},
        say("dad", "Sid is down! He gives up. The pillow gives up too."),
        say("mum", "Right. Mayor first, pillows later."),
        sett(**{"tut.spar": True}),
        card("battles"),
    ]
    g1 = next(st for st in S["mum"] if st.get("if") == {"stage": "g1"})["then"]  # Orla's first talk: the fight breaks it in two, so Lee plays before he has read for long
    at = next(i for i, st in enumerate(g1) if str(st.get("text", "")).startswith("Orla checks her watch"))
    g1.insert(at, iff({"not": "tut.spar"}, [run("tutSpar")]))

    # ---------------- the market stall: one free coin's worth, a smelly sock, and how to leave a fight ----------------
    battles["gl-tut-sock"] = {
        "id": "gl-tut-sock", "name": "Pinchy the crab", "backdrop": "yard", "practice": True,
        "intro": ["Pinchy, Mrs Haddock's crab. He steals fish. He hates smells."],
        "won": "Pinchy scuttles off", "lost": "Pinchy keeps the fish!",
        "pack": {"sock": 1},
        "coach": {"by": "Mrs Haddock", "pack": "Your pack is at the end of the list. Throw the smelly sock at Pinchy!",
                  "run": "Ha! Now pick Run. That's how you leave a fight.",
                  "brace": "Pinchy's coming! Press {space} on the blue ring to block!"},
        "units": [dict(LEE_U, skills=["gl.combo", "gl.launch"]), CHARLEE_U,
                  unit("pinchy", "Pinchy", "glcrab", "foe", "front", [178, 104], ["nip"], hp=30, kith=True, level=1)],
    }
    bought = [iff({"atLeast": {"have.salve": 1}}, [say("stall", "A honey salve. Lovely choice!")],
                  any_of([{"atLeast": {"have.bandage": 1}}, {"atLeast": {"have.willowbark": 1}}], [say("stall", "Ooh, good pick!")],
                         [say("stall", "Nothing? Here, have a salve anyway. I'll take the coin back."), {"add": {"have.salve": 1}}, {"pay": 15, "then": []}]))]
    S["tutShop"] = [
        {"mood": "funny"},  # score cue (docs/godlee-score.md)
        hush("items"), learned("thrown", "leaving"),
        say("stall", "A new customer! First one's on me, love. Here's 15 coin."),
        {"pay": -15, "then": []}, toast("+15 coin from Mrs Haddock"),
        say("stall", "Buy a honey salve. It heals. Choose it and buy it."),
        {"shop": "gl-market", "wait": True},
        *bought,
        say("stall", "Salves heal you between fights. Menu, then Items."),
        say("stall", "Now. See that crab? That's Pinchy. He nicks my fish."),
        say("stall", "Pinchy hates smells. Throw this old sock at him. It's been in my boot all week."),
        say(LEE, "Ew. Brilliant."),
        {"battle": "gl-tut-sock"},
        say("stall", "Ha! He's gone all wobbly. Thanks, love. Come back any time."),
        sett(**{"tut.shop": True}),
        card("items"),  # he has just thrown something and run: those two go straight into the Guide
    ]
    stall = next(a for a in actors if a["id"] == "hb-market")
    stall["talk"] = [iff({"not": "tut.shop"}, [iff({"stage": "g1", "not": "tut.spar"}, [say("stall", "Busy, busy, love! Come back in a tick.")], [run("tutShop")])], stall["talk"])]  # the pillow fight first

    # ---------------- the Gear page: Daddy, on the sky-ferry (everyone passes), before he tells Lee about the egg ----------------
    battles["gl-tut-gear"] = {
        "id": "gl-tut-gear", "name": "Sid and his steel nails", "backdrop": "yard", "practice": True,
        "intro": ["Sid is held together with steel nails. Lee has a magnet on his wrench."],
        "won": "CLONK! Got it!", "lost": "Sid keeps his nails!",
        "coach": {"by": "Daddy", "menu": "Wrench combo! Go for the nails!", "hit": "Press {space} just as the ring closes!",
                  "brace": "Sid's swinging! Press {space} on the blue ring to block!"},
        "units": [dict(LEE_U, skills=["gl.combo", "gl.launch"]), CHARLEE_U,
                  unit("sid", "Scarecrow Sid", "scarecrow", "foe", "front", [178, 104], ["gl.pillow"], hp=20, level=1)],
    }
    fitted = lambda then, els: iff({"flag": "fitted.gl-magnet"}, then, els)
    gear_page = {"menu": "party", "tab": "Gear", "wait": True}
    S["tutGear"] = [
        {"mood": "funny"},  # score cue (docs/godlee-score.md)
        hush("gear"),
        say("dad", "Lee! You left this in the shed. A magnet head for your wrench!"),
        {"add": {"have.gl-magnet": 1}}, toast("Got a magnet head"),
        say("dad", "Let's fit it. Pick Gadget part, then the magnet head."),
        gear_page,
        fitted([], [say("dad", "It's still in your pocket! Have another go."), gear_page]),
        fitted([
            say("dad", "Now try it on Sid. Yes, I packed Sid. He's never been on a holiday."),
            {"battle": "gl-tut-gear"},
            say("dad", "It stuck! Steel's mostly iron, and magnets love iron. I knew that. I did."),
        ], [say("dad", "No rush. It's in Menu, then Gear, any time.")]),
        sett(**{"tut.gear": True}),
        card("gear"),
    ]
    S["ferryDad"][:] = [iff({"stage": "g20", "not": "tut.gear"}, [run("tutGear")], list(S["ferryDad"]))]  # the egg is the next talk
    G["objectives"]["g20?tut.gear"] = "Daddy has something to tell Lee. Talk to him again at the ferry rail."  # after "g20?glEgg", which wins once it's set

    # ---------------- Nan's ledger and the Kingdom page: the lighthouse, once Nan has her chair ----------------
    def after_chair(lst, i, st):
        if "chair.nan" in st.get("set", {}):
            lst.insert(i + 1, hush("thornwick", "kingdom", "company"))  # their cards wait for the lessons (company: the first friend Lee asks)
    _walk(S["lamp"], after_chair)
    walls = [{"atLeast": {f"kd.wall.{r}": 1}} for r in LAND_REGIONS]
    guards = [{"flag": f"kd.garrison.{r}"} for r in LAND_REGIONS]
    S["tutLedger"] = [
        {"mood": "nan"},  # score cue (docs/godlee-score.md)
        hush("thornwick", "kingdom"),
        say("nan", "Lee! Come here. Time you learned my ledger."),
        say("nan", "It's how the lighthouse grows. Look at the Buildings page, then close it."),
        {"menu": "base", "tab": "Works", "wait": True},
        say("nan", "Buildings cost coin. And they need friends to run them."),
        say("nan", "Now the Kingdom page. Every land on your banner sends us coin."),
        say("nan", "Here's 60 coin. Build a wall somewhere. Then pick a friend to guard it."),
        {"pay": -60, "then": []}, toast("+60 coin from Nan"),
        {"menu": "base", "tab": "Kingdom", "wait": True},
        *any_of(walls, [say("nan", "Lovely wall! The Armada will bump its nose on that.")],
                [say("nan", "No wall? No matter. I'll keep the coin safe for now."), {"pay": 60, "then": []}]),
        *any_of(guards, [say("nan", "And a friend on guard. Perfect.")], [say("nan", "When a friend is free, set them on guard. Walls get lonely.")]),
        sett(**{"tut.ledger": True}),
        card("thornwick", "kingdom"),
    ]
    HQ_STAGES = [f"g{i}" for i in list(range(30, 70)) + list(range(100, 111))]
    zones.append({"map": "gl-lighthouse", "area": [0, 0, 200, 200], "when": {"stage": HQ_STAGES, "flag": "chair.nan", "not": "tut.ledger"}, "do": [run("tutLedger")]})

    # ---------------- the team: the first friend Lee asks to join goes on ahead, and the ledger's Team page is taught at home ----------------
    # (Mathew, 24 December: the team is chosen at the lighthouse or an inn, never in the middle of a mission)
    names = {c["name"]: c["id"] for c in G["company"].COMPANY}
    done = set()
    def after_join(lst, i, st):
        t = st.get("toast", "")
        if not t.endswith("joins the lighthouse! Choose your team there, or at an inn."): return
        rid = names.get(t.split(" joins the lighthouse!")[0])
        if not rid: return
        key = f"tutParty.{rid}"
        if key not in S:
            S[key] = [
                say(rid, "Can I come with you? Pick me on the Team page!"),
                {"menu": "base", "tab": "Party", "wait": True},
                iff({"flag": f"travels.{rid}"}, [say(rid, "Brilliant! Let's go!")], [say(rid, "No worries. Pick me any time, here or at an inn.")]),
                sett(**{"tut.party": True}),
                card("company"),
            ]
        lst.insert(i + 1, iff({"not": ["tut.party", "tut.teamsoon"]}, [sett(**{"tut.teamsoon": True, f"tut.team.{rid}": True}), say(rid, "I'll go on ahead to the lighthouse. See you there!")]))
        done.add(rid)
    for k in list(S): _walk(S[k], after_join)
    for a in actors: _walk(a.get("talk"), after_join)
    assert len(done) >= 10, done
    zones.append({"map": "gl-lighthouse", "area": [0, 0, 200, 200], "when": {"stage": HQ_STAGES, "flag": ["tut.ledger", "tut.teamsoon"], "not": "tut.party"},
                  "do": [iff({"flag": f"tut.team.{rid}", "not": "tut.party"}, [run(f"tutParty.{rid}")]) for rid in sorted(done)]})
    keepers = {"clanghammer-innkeep", "cloudspire-innkeep", "emberglen-bunker", "frostmoor-resting", "sunmarch-innkeep"}  # exploreScene.ts TEAM_INNS
    for a in actors:
        if a["id"] in keepers:
            keepers.discard(a["id"])
            a["talk"] = [*a["talk"], iff({"flag": "glKind"}, [G["choose"]("Change Lee's team while you're here?", G["opt"]("Yes, choose who comes along", [{"menu": "base", "tab": "Party"}]), G["opt"]("Not now", []))])]
    assert not keepers, keepers

    # ---------------- the army drill: Snooze, before the Armada comes up the Clanghammer pass ----------------
    S["tutDrill"] = [
        {"mood": "heroic"},  # score cue (docs/godlee-score.md)
        hush("army"),
        say("snooze", "Right. Before they get here: a drill."),
        say("snooze", "See those? Scarecrows in old Armada helmets. Pretend they're real."),
        say("snooze", "Don't laugh. I made them. Took me all night. I don't sleep."),
        {"army": "gl-drill", "win": [say("snooze", "Routed! Not one of them ran, mind. They can't.")],
         "lose": [say("snooze", "The scarecrows won? Ha! Never mind. You know how it works now.")]},
        say("snooze", "Now the real ones. Same again!"),
        sett(**{"tut.drill": True}),
        card("army"),
    ]
    prep = S["passPrep"]
    at = next(i for i, st in enumerate(prep) if st.get("army") == "gl-pass")
    prep.insert(at, iff({"not": "tut.drill"}, [run("tutDrill")]))
