"""God Lee, Part 4 "Tidewhistle": the voyage on Ami's ship (tides), a town on a giant floating shell that is
sinking (Archimedes), the spring tide (Sun and Moon in a line), Clatter the spy (finding a sound with two ears),
the drained tide bell, the rising shell and Skarra's trapped crew, and a journal page.
Called from part1.py with its globals. Facts must be true. Nothing explains what comes later."""


def add(G):
    say, n, stage, run, fade, goto, sett, toast, mood, iff, opt, choose, sfx = (G[k] for k in (
        "say", "n", "stage", "run", "fade", "goto", "sett", "toast", "mood", "iff", "opt", "choose", "sfx"))
    actor, unit = G["actor"], G["unit"]
    S, actors, steps, zones, objectives, goals, cast = (G[k] for k in ("S", "actors", "steps", "zones", "objectives", "goals", "cast"))
    LEE = G["LEE"]
    SH, TW, BH, LH = "gl-ship", "gl-tidewhistle", "gl-bellhall", "gl-lighthouse"
    chair = lambda who: sett(**{"chair." + who: True})

    cast.update({"doldrum": "Harbourmistress Doldrum", "clatter": "Clatter", "grisle": "Lieutenant Grisle", "sailor": "A grey sailor",
                 "shellfolk": "A Tidewhistler", "shellfolk2": "A Tidewhistler"})

    objectives.update({
        "g40?glVoyage": "Tidewhistle! Walk off the ship (the right-hand end of the deck).",
        "g40": "Talk to Captain Ami on deck.",
        "g41": "Tidewhistle is sinking. Lighten the shell (the float house, south), read the tide clock (the square) and find whoever knows the bell tower's secrets (the bell market).",
        "g43": "Clatter's back way: into the bell tower (north).",
        "g49": "",
    })
    goals.update({
        "g40": {SH + "?glVoyage": [17, 4], SH: [9, 5]},
        "g41": {TW + "?!glBallast": [12, 19], TW + "?!glTideClock": [16, 11], TW: [12, 12]},
        "g43": {TW: [16, 7], BH: [6, 5]},
    })

    # ---------------- the voyage ----------------
    S["toTidewhistle"] = [
        fade("Three days at sea, on the Wandering Gull."),
        sett(light="day"),
        stage("g40"),
        goto(SH, 6, 5, "right"),
        mood("ami"),
        n("The Wandering Gull rolls south over a bright green sea. Lee has been sick twice. Charlee has been sick once, on Kade."),
    ]
    S["voyage"] = [
        mood("ami"),
        iff({"stage": "g40", "not": "glVoyage"}, [
            say("marisol", "Tidewhistle! Somewhere over there. Or there. The stars reckon there, and I trust the stars. It's the land I can never find."),
            n("Ami points at a rock sticking out of the sea. An hour later it's underwater. An hour after that, it's sticking out again."),
            say("kade", "That rock keeps sinking."),
            say(LEE, "It's not sinking. The sea's going up and down. That's the tide."),
            choose("What makes the tide go up and down?",
                   opt("The Moon's gravity pulling on the sea", [
                       say(LEE, "The Moon's gravity tugs on the oceans and pulls them into a bulge. There's another bulge on the far side of the world, too. As the Earth turns through them, most coasts get two high tides a day, about twelve and a half hours apart."),
                   ]),
                   opt("The wind pushing the water about", [
                       say(LEE, "Wind makes waves, but not tides. Tides are the Moon. Its gravity pulls the oceans into a bulge, and there's another on the far side of the world. Most coasts get two high tides a day, about twelve and a half hours apart."),
                   ])),
            say(LEE, "And when the Sun and the Moon pull in a line, at full moon and new moon, the tides are biggest of all. Spring tides. Nothing to do with the season."),
            say("marisol", "You're wasted on land, mate. Tidewhistle's tide bell used to ring by itself every high tide. They reckon you could hear it ten miles out."),
            mood("mystery"), n("Everyone listens. There's nothing. Just the wind, and gulls."),
            say("marisol", "...It used to."),
            sett(glVoyage=True),
            n("Ahead, out of the haze, rises a town built on the back of an enormous seashell, as big as a hill. Ami stares at it, amazed."),
            say("marisol", "Found it! First go! Nobody tell my mum."),
        ], [say("marisol", "Land ho. I reckon. Is that land? Yep, it's land.")]),
    ]
    S["landTW"] = [
        iff({"flag": "glVoyage"}, [run("arriveTW")], [n("Nothing out there but sea. Talk to Ami first.")]),
    ]

    # ---------------- Tidewhistle ----------------
    S["arriveTW"] = [
        fade("Tidewhistle."),
        goto(TW, 2, 12, "right"),
        mood("tension"),
        n("Tidewhistle is all stilts and rope bridges and coral-pink shutters, perched on the ridged back of a shell bigger than Puddlebrook. Bells hang from every porch: hundreds of them."),
        n("Not one is ringing. And the sea is lapping at doorsteps that are plainly meant to be high and dry."),
        n("A woman with a clipboard comes hurrying down the jetty. She does not stop moving the whole time she talks."),
        say("doldrum", "Harbourmistress Doldrum. Don't laugh, I've never sat still in my life. You're the lighthouse lot? Thank goodness. We're sinking."),
        say("doldrum", "A grey ship came. Its drill cracked the float chambers under the shell, and they're filling with water. The ship's still tied to the east side of the shell, bold as brass. Its troopers locked themselves in the bell tower, and the bell's gone silent. We go down a finger's width every day."),
        say(LEE, "Then we lighten the shell, and we find a high tide big enough to float it off whatever it's sitting on. And we get that bell back."),
        say("doldrum", "The float house is south. The tide clock's in the square. And as for the bell tower... ask in the bell market. Somebody there knows everything. Nobody knows who."),
        stage("g41"),
        mood(""),
    ]
    S["floatHouse"] = [
        mood("mystery"),
        iff({"stage": "g41", "not": "glBallast"}, [
            n("Inside the float house, steps lead down into the shell. Below, seawater slops round huge hollow chambers. A crack in the wall is trickling."),
            n("Lee and Kade stuff the crack with tarry rope, and it slows to a drip. But the shell still sits low in the water."),
            choose("How can they make the shell float higher?",
                   opt("Throw out the heavy ballast stones", [
                       say(LEE, "Archimedes worked it out. A floating thing pushes aside water that weighs exactly as much as it does. Make the shell lighter, and it needs to push aside less water, so it rides higher."),
                   ]),
                   opt("Pump air into the chambers", [
                       say(LEE, "Air would help if we could pump the water out. But a lighter shell is quicker. Archimedes: a floating thing pushes aside water that weighs exactly as much as it does. Lighter shell, less water, rides higher."),
                   ])),
            n("Everyone in Tidewhistle forms a chain, passing ballast stones hand to hand and over the side. Splash. Splash. Splash. Charlee barks at every one."),
            mood("triumph"), n("Slowly, the doorsteps come up out of the sea."),
            sett(glBallast=True), {"add": {"glTide": 1}}, run("tideCheck"),
        ], [n("The float chambers drip, but they're holding.")]),
    ]
    S["tideClock"] = [
        mood("mystery"),
        iff({"stage": "g41", "not": "glTideClock"}, [
            n("The tide clock is a great brass dial on a post. One hand shows the hour; a second dial shows the Moon, from new to full and back."),
            say(LEE, "The Moon hand's on full. Full moon tonight. That means a spring tide, the biggest of the fortnight."),
            say(LEE, "And high water's marked at midnight. The shell's sitting on a reef. If it's light enough at midnight, the spring tide should lift it right off."),
            say("doldrum", "Midnight. Tonight. Oh good. Lovely. No pressure."),
            sett(glTideClock=True), {"add": {"glTide": 1}}, run("tideCheck"),
        ], [n("The tide clock: full moon, high water at midnight.")]),
    ]
    S["clatterHunt"] = [
        mood("mystery"),
        iff({"stage": "g41", "not": "chair.clatter"}, [
            n("The bell market is crammed with stalls of bells, big ones and tiny ones, and a soft wind keeps them all tinkling at once."),
            n("Somewhere in all that tinkling is one jingle that's moving. Following them."),
            choose("How does Lee find one moving jingle in a market full of bells?",
                   opt("Close his eyes and turn his head", [
                       say(LEE, "A sound reaches the nearer ear a tiny fraction of a second sooner, and a bit louder. Your brain uses the difference to work out where it is. So I turn my head until it's the same in both ears, and then it's straight in front of me."),
                   ]),
                   opt("Look really, really hard", [
                       n("There's nothing to see. Lee shuts his eyes instead."),
                       say(LEE, "Sound reaches the nearer ear a fraction sooner, and louder. Turn until it's the same in both ears, and it's straight ahead."),
                   ])),
            n("He turns, slowly, and points. Under a stall, behind a curtain of seashell chimes, sits a girl covered from head to toe in tiny silver bells."),
            mood("funny"), say("clatter", "Nobody's EVER done that. I'm Clatter. Best spy in Tidewhistle. In a town full of bells, who notices one more jingle?"),
            say("clatter", "I know everything that happens here. For instance: the bell tower has a back way. Up the old rope shaft, from the cellar. The troopers don't know about it."),
            mood("mystery"), say("clatter", "And I read the grey ship's papers last night. I read everything I'm not supposed to."),
            n("She pulls out a crumpled sheet. Most of it is lists of barrels. But one line says: ONE PASSENGER, SMALL, YELLOW COAT. TO THE GLOAM."),
            say("clatter", "The Gloam. The grey land far to the east, past the edge of every map. Nobody who goes there comes back."),
            say(LEE, "Kade. Yellow coat. Pip's got a yellow coat."),
            say("kade", "Lots of kids have yellow coats. Pip's at our aunt's. I told you."),
            mood("funny"), say("clatter", "Your lighthouse. It has a council, I hear. With a chair for a spymaster."),
            say(LEE, "How do you know that?"),
            say("clatter", "I'm a spy. Keep up."),
            chair("clatter"),
            toast("Clatter takes the spymaster's chair."),
            {"add": {"glTide": 1}}, run("tideCheck"),
        ], [say("clatter", "Jingle jingle. You never saw me.")]),
    ]
    S["tideCheck"] = [
        iff({"atLeast": {"glTide": 3}}, [
            say("doldrum", "Shell's lighter, tide's tonight, and you've found our spy? Then it's the bell. Before midnight."),
            stage("g43"),
        ]),
    ]
    S["towerDoor"] = [
        iff({"stage": "g43"}, [
            n("Clatter leads them down into a cellar, behind a barrel, and up an old rope shaft worn smooth by a hundred years of bell ropes."),
            goto(BH, 6, 8, "up"),
        ], [
            iff({"flag": "glBellRung"}, [goto(BH, 6, 8, "up")],  # he rang it: the tower is open for good
                [n("Two grey troopers guard the bell tower door, very still. They don't look like they're going anywhere.")]),
        ]),
    ]
    S["bell"] = [
        iff({"stage": "g43"}, [
            mood("armada"),
            n("The great tide bell hangs in the tower, green with age and as big as a garden shed. A grey needle has been driven into its side, humming, and the bell has gone the colour of ash."),
            say("grisle", "The lighthouse brat. Skarra said you'd come. She said you'd fight like a lightbulb. I said, a lightbulb? How hard can that be?"),
            n("Lee pulls out the gadget he built on the voyage: his squirt bottle, rigged to a tin of cold-pack crystals."),
            say(LEE, "Frost spray. The crystals soak up heat when they dissolve, so the spray comes out icy cold. Hit something wet and it ices up. Hit something hot and it cracks."),
            sett(**{"knows.gl.frost": True}), toast("New gadget: Frost spray. Soak a foe, then freeze it! Menu > Moves takes it into a fight."),
            {"battle": "gl-bell", "win": [run("bellFreed")]},
        ]),
    ]
    S["bellFreed"] = [
        sett(glGrisleOut=True),
        mood("triumph"),
        n("Lee grips the needle with both hands, points a steady Spark down into it, and pulls."),
        n("It comes out with a shriek. Light floods back into the bronze, green and gold, and the great bell swings, all by itself, and rings."),
        sfx("bong"), n("BONNNNG. The sound rolls out over the town, the sea, the islands. Every little bell in Tidewhistle answers it at once."),
        n("Down in the town, people come out of their houses with their hands over their mouths."),
        sett(glBellRung=True),
        stage("g44"),
        run("springTide"),
    ]

    # ---------------- midnight: the spring tide ----------------
    S["springTide"] = [
        fade("Midnight. The spring tide."),
        sett(light="night"),
        goto(TW, 29, 14, "right"),  # at the water's edge, with the whole grey ship in view
        mood("tension"),
        n("The full moon is huge over the sea. The water climbs the stilts, and climbs, and climbs."),
        n("Then, with a groan like a whale waking up, the whole shell shifts. It lifts off the reef. Tidewhistle is floating."),
        n("But the grey ship is still tied to the shell's east side, and as the shell tilts and rolls, it drags the ship over. Water pours in through its hatches."),
        n("From inside comes banging. Fists on a hatch. Voices. Skarra's own sailors, trapped below deck."),
        say("kade", "Lee, leave them! They drained the bell! The shell's rolling, we have to get everyone to the high side, NOW!"),
        choose("Skarra's crew are trapped in the flooding ship. What does Lee do?",
               opt("Go back for them", [
                   mood("heroic"), say(LEE, "They're still people. Charlee, with me!"),
                   {"battle": "gl-flood", "win": [run("crewSaved")]},
               ]),
               opt("Get the town to safety", [
                   say(LEE, "Everyone up the ridge! Hold on to something!"),
                   n("Lee and Kade and Ami herd the whole town up to the high side of the shell. The grey ship rolls, and groans, and slides under."),
                   sett(glLeftCrew=True),
                   n("A moment later, grey heads bob up beside the shell, spluttering and coughing. Doldrum's lifeboat hauls them in, one soggy sailor at a time. They're safe, but the ship and everything on it is gone."),
                   run("tideAfter"),
               ])),
    ]
    S["crewSaved"] = [
        mood("tender"),
        n("Lee wrenches the hatch open. Water and grey sailors spill out together, coughing, gasping. Charlee drags the last one out by his collar."),
        n("Behind them, the grey ship rolls and slides under, and takes half of Tidewhistle's market stalls with it, and the old treasure chest from the harbour office."),
        sett(glTreasureLost=True, glSavedCrew=True),  # the ship is gone from the water once it has slid under
        say("sailor", "You came back. Why did you come back? We're the enemy."),
        say(LEE, "You were drowning."),
        n("The sailor looks at him for a long time."),
        mood("sad"), say("sailor", "There's a little girl on the flagship. Yellow coat. She sings to the troopers at night, so she doesn't get scared. Some of them have started humming along."),
        say("sailor", "I thought you should know. Seeing as you came back."),
        run("tideAfter"),
    ]
    S["tideAfter"] = [
        mood("tender"),
        n("On the cliff of a nearby island, a tall figure in grey stands alone against the moon, holding a telescope."),
        n("Skarra. Watching. She has seen everything."),
        iff({"flag": "glSavedCrew"}, [
            n("Very slowly, she lowers the telescope. One of the rescued sailors waves to her. She doesn't wave back. But she doesn't turn away, either, for a long time."),
        ], [
            n("She lowers the telescope, turns on her heel, and is gone."),
        ]),
        fade("Dawn."),
        sett(light="day"),
        n("Tidewhistle floats free on a calm sea, ringing with bells. Harbourmistress Doldrum sits down for the first time in living memory, and falls asleep."),
        n("A page comes tumbling along the wind and flattens itself against Lee's chest. Nan's handwriting again, from her stolen journal."),
        say(LEE, "\"He has my eyes. He has his father's laugh.\""),
        say(LEE, "It's Nan's writing again. About a baby. Who has? Whose eyes?"),
        n("Nobody answers. The bells ring on."),
        sett(glPageEyes=True, glCapSailor=True),
        say("marisol", "Home, then? No worries. I'll find the lighthouse. Probably. It's got a big light on it. That helps heaps."),
        fade("Home to the lighthouse."),
        goto(LH, 16, 15, "up"),
        stage("g49"),
        say("nan", "You're back! Tea. Sit. Tell me everything."),
        run("toEmberglen"),
    ]

    # ---------------- wild creatures on the shell's edge ----------------
    S["wildShell"] = [
        iff({"flag": "glKind", "not": "glWild4"}, [
            n("Something clicks among the rocks: shell crabs, as big as dinner plates, very cross about the ballast stones."),
            {"battle": "gl-crabs", "win": [
                n("Two scuttle off sideways. The third stays, waving one big claw at Lee in what might be a greeting."),
                {"kith": {"species": "reef-brineback", "level": 5, "id": "gl-crab", "name": "Pinch", "temperament": "bold"}},
                n("Pinch joins Lee's team."),
                sett(glWild4=True),
            ]},
        ]),
    ]

    # ---------------- who stands where ----------------
    actors.extend([
        actor("marisol-ship", SH, 9, 4, "marisol", [run("voyage")], {"stage": "g40"}),
        actor("kade-ship", SH, 13, 5, "kade", [say("kade", "I'm fine. I'm absolutely fine. Is it meant to go up AND down?")], {"stage": "g40"}),
        actor("doldrum", TW, 4, 11, "doldrum", [say("doldrum", "Float house south, tide clock in the square, bell market for the spy. Go, go, go!")], {"stage": ["g41", "g43"]}, "Harbourmistress Doldrum"),
        actor("clatter-stall", TW, 12, 12, "glint", [run("clatterHunt")], {"stage": "g41", "not": "chair.clatter"}, "The bell market"),
        actor("clatter", TW, 13, 12, "clatter", [say("clatter", "Jingle jingle. The back way's up the rope shaft. You never saw me.")], {"flag": "chair.clatter", "stage": ["g41", "g43"]}),
        actor("kade-tw", TW, 3, 13, "kade", [say("kade", "I'll keep the boat ready.")], {"stage": ["g41", "g43"]}),
        actor("tw1", TW, 9, 7, "tidewhistler1", [say("shellfolk", "The bell used to ring every high tide. You could set your tea by it.")], {"stage": ["g41", "g43"]}, "A Tidewhistler"),
        actor("tw2", TW, 21, 13, "tidewhistler2", [say("shellfolk2", "My front step's underwater. My FRONT step.")], {"stage": ["g41", "g43"]}, "A Tidewhistler"),
        actor("grisle", BH, 8, 4, "grisle", [run("bell")], {"stage": "g43", "not": "glGrisleOut"}, "Lieutenant Grisle"),
        actor("clatter-lh", LH, 12, 9, "clatter", [say("clatter", "Spymaster's report: Snooze sleeps standing up. Nobody believes her.")], {"flag": "chair.clatter", "stage": "g49"}),
    ])
    steps.extend([
        {"map": SH, "at": [17, 4], "do": [run("landTW")]},
        {"map": SH, "at": [17, 5], "do": [run("landTW")]},
        {"map": TW, "at": [0, 12], "do": [iff({"stage": ["g41", "g43"]}, [n("Not yet. Tidewhistle needs you.")], [n("Ami's ship rocks at the jetty.")])]},
        {"map": TW, "at": [16, 6], "do": [run("towerDoor")]},
        {"map": BH, "at": [6, 9], "do": [goto(TW, 16, 7, "down")]},
        {"map": TW, "at": [12, 19], "do": [run("floatHouse")]},
        {"map": TW, "at": [6, 10], "do": [n("A stilt house. Wet socks are drying on every bell.")]},
        {"map": TW, "at": [25, 10], "do": [n("A stilt house. Someone inside is bailing out water with a teapot.")]},
        {"map": TW, "at": [7, 16], "do": [n("Locked. A sign says: GONE UP THE RIDGE. TAKE A BELL.")]},
        {"map": TW, "at": [24, 16], "do": [n("A net-maker's house, nets hanging everywhere like cobwebs.")]},
    ])
    G["looks"].extend([
        {"map": TW, "tile": "flag", "do": [run("tideClock")]},
        {"map": TW, "tile": "stall", "do": [iff({"stage": "g41", "not": "chair.clatter"}, [run("clatterHunt")], [n("Bells of every size, all tinkling in the breeze.")])]},
        {"map": TW, "tile": "crate", "do": [n("Ballast stones, heavy as anything.")]},
    ])
    zones.extend([
        {"map": BH, "area": [4, 5, 8, 6], "when": {"stage": "g43"}, "do": [run("bell")]},
        {"map": TW, "area": [24, 17, 27, 19], "when": {"flag": "glKind", "not": "glWild4"}, "do": [run("wildShell")]},
    ])

    # ---------------- battles ----------------
    G["LEE_U2"] = dict(G["LEE_U2"], skills=G["LEE_U2"]["skills"][:-1] + ["gl.frost", G["LEE_U2"]["skills"][-1]])  # from Part 4: Frost spray
    LEE_U2, CHARLEE_U, battles = G["LEE_U2"], G["CHARLEE_U"], G["battles"]
    battles.update({
        "gl-bell": {
            "id": "gl-bell", "name": "The silent bell", "backdrop": "yard",
            "intro": ["Lieutenant Grisle and his troopers guard the drained bell."],
            "won": "The bell is free", "lost": "Thrown out of the tower",
            "units": [LEE_U2, CHARLEE_U,
                      unit("grisle", "Lieutenant Grisle", "grisle", "foe", "front", [182, 104], ["baton", "gl.drain"], cast="warden", hp=70, level=7, shield=True),
                      unit("bt1", "Armada trooper", "scout", "foe", "front", [160, 124], ["baton"], cast="warden", hp=32, level=6),
                      unit("bt2", "Armada trooper", "scout", "foe", "back", [222, 100], ["baton"], cast="warden", hp=30, level=6, shield=True)],
        },
        "gl-flood": {
            "id": "gl-flood", "name": "The flooding ship", "backdrop": "marsh",
            "intro": ["Panicking shell crabs block the hatch. Quick, the water's rising!"],
            "won": "The crew is out", "lost": "Swept back",
            "units": [LEE_U2, CHARLEE_U,
                      unit("fc1", "Panicking shell crab", "glcrab", "foe", "front", [168, 100], ["nip"], hp=36, kith=True, level=7, shield=True),
                      unit("fc2", "Panicking shell crab", "glcrab", "foe", "front", [192, 120], ["nip"], hp=36, kith=True, level=7),
                      unit("fc3", "Huge shell crab", "glcrab", "foe", "back", [222, 104], ["nip"], hp=52, kith=True, level=7, shield=True)],
        },
        "gl-crabs": {
            "id": "gl-crabs", "name": "Shell crabs", "backdrop": "marsh",
            "intro": ["Shell crabs! Cross about the ballast stones."],
            "won": "The crabs back off", "lost": "Pinched off the rocks",
            "units": [LEE_U2, CHARLEE_U,
                      unit("cr1", "Shell crab", "glcrab", "foe", "front", [168, 100], ["nip"], hp=26, kith=True, level=5),
                      unit("cr2", "Shell crab", "glcrab", "foe", "front", [192, 120], ["nip"], hp=26, kith=True, level=5),
                      unit("cr3", "Big shell crab", "glcrab", "foe", "back", [222, 104], ["nip"], hp=34, kith=True, level=5, shield=True)],
        },
    })
