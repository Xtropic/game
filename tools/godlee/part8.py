"""God Lee, Part 8 "The Lonely Road": two ways east, depending on Part 7. If Lee went with Kade, it's played as Charlee
(with Brakk), following Lee's scent: chicken nuggets, geosmin and old books. If Lee refused, it's Lee alone, following
Kade's compass, and every fight is harder. On both roads: the truth about Charlee's light, Kade's side of things on the
grey ship, the hidden world of Underroot, and the grey wall of the Gloam. Called from part1.py with its globals.
Facts must be true. Nothing explains what comes later."""


def add(G):
    say, n, stage, run, fade, goto, sett, toast, mood, iff, opt, choose, sfx = (G[k] for k in (
        "say", "n", "stage", "run", "fade", "goto", "sett", "toast", "mood", "iff", "opt", "choose", "sfx"))
    actor, unit = G["actor"], G["unit"]
    S, actors, steps, zones, objectives, goals, cast = (G[k] for k in ("S", "actors", "steps", "zones", "objectives", "goals", "cast"))
    LEE, CHARLEE = G["LEE"], G["CHARLEE"]
    LH, ER, UR, GW = "gl-lighthouse", "gl-eastroad", "gl-underroot", "gl-greywall"
    AS_DOG = {"flag": "glWentWithKade"}
    ROAD = ["g81", "g82", "g83"]

    cast.update({"rootwarden": "The Root Warden", "patrol": "Armada patrol leader"})
    objectives.update({
        "g80": "Set off east (the cliff path, east edge).",
        "g81": "Follow the trail east.",
        "g82": "Follow the trail east. Something is buried by the old mound.",
        "g83": "On to the grey wall (east).",
        "g85": "The grey wall. Find a way through.",
        "g89": "",
    })
    goals.update({"g80": {LH: [29, 10]}, "g81": {ER: [38, 6]}, "g82": {ER: [30, 5]}, "g83": {ER: [38, 6]}, "g85": {GW: [17, 6]}})

    # ---------------- the morning after ----------------
    S["toLonely"] = [
        fade("The next morning. The grey lighthouse."),
        sett(light="ash"),
        goto(LH, 12, 9, "down"),
        stage("g80"),
        iff(AS_DOG, [
            {"hero": CHARLEE},
            {"follow": ["brakk"]},
            mood("charlee"),
            n("Charlee hasn't slept. He's been at the top of the secret stair all night, nose to the crack, breathing in Lee's smell."),
            n("Brakk crouches down beside him with a backpack the size of a wardrobe."),
            say("brakk", "Right, Charlee. You and me. You've got the nose. I've got the arms. Let's go and get our lightbulb back."),
            say("nan", "Follow the bearing on that compass: due east. And Charlee? Follow your nose. It's better than any compass."),
            n("Charlee sneezes once, decisively, and sets off for the cliff path."),
        ], [
            {"alone": True},
            mood("tender"),
            n("Lee packs his bag. Gadgets. Water still. Jude's crayon map. Kade's compass. He keeps reaching down to pat a golden head that isn't there."),
            say("nan", "Sit with me a moment before you go. There's something I should have seen a long time ago."),
            n("Nan takes both his hands and looks into his eyes, the way she does when she's looking at the Light."),
            say("nan", "Your light has two colours in it, Lee. White, which is yours. And gold. Warm, dog-coloured gold."),
            say(LEE, "Gold?"),
            say("nan", "The night the star fell, who touched it the same moment you did?"),
            say(LEE, "...Charlee. His nose was on it the same second as my hand."),
            say("nan", "Then half the Light went into him. And every time you've burst since, every time you've been hurt, he's been giving you his share. A little at a time. Without anyone asking."),
            say("nan", "A person can only give their light away. And so can a dog."),
            n("Lee thinks of Charlee yawning after every fight. Of his golden muzzle, gone white."),
            say(LEE, "He's been giving me his light. All this time."),
            say("nan", "That's why you were so strong with him beside you. And that's why it's going to be so hard without him."),
            sett(glCharleeTruth=True),
            say(LEE, "Then I'll be strong enough on my own until I get him back."),
        ]),
    ]

    # ---------------- the eastern road ----------------
    S["roadStart"] = [
        mood("charlee"),
        iff({"stage": "g80"}, [
            fade("East, past Emberglen and Sunmarch and Frostmoor, into the cold country beyond."),
            goto(ER, 1, 6, "right"),
            stage("g81"),
            iff(AS_DOG, [
                n("The road runs into pine woods, and the air turns sharp. Charlee puts his nose down, and the world lights up."),
                n("To a dog, Lee's trail isn't a smell. It's three bright strands, twisted together like a rope, glowing all along the road."),
                choose("The first strand is warm and salty and golden. What is it?",
                       opt("Chicken nuggets", [n("Chicken nuggets. Obviously. Lee has had chicken nuggets in his pockets since Puddlebrook. Charlee's tail goes round like a propeller.")]),
                       opt("Seaweed", [n("Not seaweed. Sniff again. Warm, salty, golden... chicken nuggets! Lee's pockets are full of them. Charlee's tail goes round like a propeller.")])),
                choose("The second strand smells like rain on dry ground. What is it?",
                       opt("Geosmin, from soil bacteria", [
                           say("brakk", "What's that face? Rain? It's not raining."),
                           n("It's geosmin: the smell tiny soil bacteria make, the smell of rain on dry earth. People can smell a few parts in a trillion. A dog can smell it from a mountain away. Lee is always covered in soil."),
                       ]),
                       opt("Actual rain", [
                           n("No rain. It's geosmin, the smell tiny soil bacteria make: the smell of rain on dry earth. People can smell a few parts in a trillion. Lee's always covered in soil."),
                       ])),
                choose("The third strand is sweet and dusty, a bit like vanilla. What is it?",
                       opt("Old books", [n("Old books. Old paper slowly breaks down, and one of the things in it, lignin, gives off a smell that's a chemical cousin of vanilla. Lee reads everything he can find.")]),
                       opt("Ice cream", [n("Not ice cream. Old books: as old paper breaks down, its lignin gives off a smell that's a chemical cousin of vanilla. Lee reads everything.")])),
                n("Nuggets, geosmin, old books. That's Lee. Unmistakable. Charlee sets off at a trot."),
            ], [
                n("The road runs into pine woods, and the air turns sharp. Lee walks alone. There's nobody to talk to, so he talks to the compass."),
                say(LEE, "Due east. The sun comes up in the east, so in the morning I walk towards it. At noon it's south of me, so it should be on my right."),
                n("He checks the compass. Then the sun. They agree. It doesn't make him feel any less alone."),
                n("When he makes camp, he puts out two bowls without thinking. Then he puts one back."),
            ]),
        ]),
    ]
    S["patrol"] = [
        iff({"stage": "g81"}, [
            mood("scouts"),
            n("An Armada patrol is waiting at the river crossing, troopers in grey with humming batons."),
            say("patrol", "Halt! Nobody goes east. Commander's orders."),
            iff(AS_DOG, [
                say("brakk", "We're going east. Charlee's orders."),
                {"battle": "gl-road8c", "win": [run("patrolWon")]},
            ], [
                say(LEE, "I'm going east. My orders."),
                {"battle": "gl-road8", "win": [run("patrolWon")]},
            ]),
        ]),
    ]
    S["patrolWon"] = [
        mood(""),
        iff(AS_DOG, [
            n("The patrol scatters into the trees. Brakk dusts off his hands. Charlee is already sniffing round an old mound of earth just off the road, digging."),
        ], [
            n("The patrol scatters into the trees. Lee sits down on the bridge, shaking. It took everything he had. Without Charlee, every fight takes everything he has."),
            n("Something rustles in his bag. His creature box. The little creature inside is scratching at the lid, pointing, as well as it can, at an old mound of earth just off the road."),
        ]),
        run("kadeEyes"),
    ]

    # ---------------- Kade's side ----------------
    S["kadeEyes"] = [
        fade("Far away, on a grey ship."),
        mood("kadesad"),
        n("Kade sits in the dark hold with his knees pulled up. Nobody on the ship talks to him. He doesn't blame them."),
        n("When the cook isn't looking, he slips the bread from his own supper into his coat. Later, down in the hold, he pushes it through the bars of a small cage."),
        n("Pip takes it with grey fingers. She's lost all her colour now. But she still smiles at him. That's the worst part."),
        say("pip", "Are you eating too, Kade?"),
        say("kade", "Course I am. Loads."),
        iff(AS_DOG, [
            n("In the next cage, Lee is asleep with his flat cap over his face. Kade looks at him for a long time."),
        ], [
            n("In the next cage, a golden dog lies with his chin on his paws, watching the door. He hasn't eaten since they took him. Kade tries. Charlee won't take food from him."),
        ]),
        n("When the guard changes, Kade takes a key off its hook, and pushes it deep down inside his boot. He doesn't know when. But one day."),
        n("He whispers to nobody: \"I'm sorry.\""),
        fade("Back on the eastern road."),
        sett(light="day"),
        goto(ER, 21, 6, "right"),
        stage("g82"),
    ]

    # ---------------- Underroot, the world under the roots ----------------
    S["mound"] = [
        mood("mystery"),
        iff({"stage": "g82", "not": "realm.underroot"}, [
            iff(AS_DOG, [n("Charlee digs like a dog possessed. Earth flies everywhere, mostly onto Brakk.")],
                [n("Lee digs with his hands, and his little creature digs beside him.")]),
            n("Under the mound is a round wooden door, set into the root of a pine so huge it looks like a hill. Moss in the cracks. A carved sign: UNDERROOT. KNOCK. WIPE YOUR FEET."),
            sett(**{"realm.underroot": True}),
            toast("Hidden realm found: Underroot!"),
            goto(UR, 7, 8, "up"),
            run("underroot"),
        ], [iff({"flag": "realm.underroot"}, [goto(UR, 7, 8, "up")], [n("An old mound of earth, under a huge pine.")])]),
    ]
    S["underroot"] = [
        iff({"not": "glRootWarden"}, [
            mood("wonder"),
            n("Underroot is a whole village, carved inside the roots of the giant trees. Mushrooms glow blue-green along every wall, bright enough to read by."),
            say("rootwarden", "Visitors! We haven't had visitors since the old Lightkeeper. Wipe your feet. I'm the Root Warden. Welcome."),
            say("rootwarden", "The mushrooms glow by themselves, you know. Living light. Foxfire, the old folk called it."),
            say("rootwarden", "And see these threads in the walls, finer than hair? Fungus. It wraps round the tree roots and swaps water and minerals for the sugar the trees make in their leaves. The whole forest is joined up underground."),
            n("Shelves line the back wall: thousands of little jars, every one full of seeds."),
            say("rootwarden", "Our seed vault. A seed from every plant in Haloria, kept cold and dry. If the grey ever drains a forest, we can plant it again."),
            iff(AS_DOG, [
                say("brakk", "Charlee's sniffing the jars. He's found one that smells of Lee."),
                say("rootwarden", "Ah. Your boy came through here a few days ago. The grey ship can't land in the trees, so they'd put him on a cart, in a cage. He dropped this through the bars."),
                n("A chicken nugget. Slightly squashed. Charlee eats it, very solemnly."),
            ], [
                say("rootwarden", "A golden dog went by a few days ago. The grey ship can't land in the trees, so they'd put him on a cart, in a cage. He barked at our door the whole way past. Like he wanted someone to know he'd been."),
                n("Lee has to turn away for a moment."),
            ]),
            say("rootwarden", "The grey wall is a day east. When this is over, the lighthouse will always have a friend down here."),
            sett(glRootWarden=True, **{"chair.root": True}),
            toast("Underroot will stand with the lighthouse."),
            say("rootwarden", "And take one of these for the road. A foxfire woodlouse. It nibbles our glowing mushrooms, and a little of the glow stays in its shell. Handy in the dark."),
            {"kith": {"species": "glass-delver", "level": 14, "id": "gl-foxlouse", "name": "Lantern", "temperament": "steady"}},
            stage("g83"),
            mood(""),
        ], [say("rootwarden", "Wipe your feet. The mushrooms don't like mud.")]),
    ]

    # ---------------- the grey wall ----------------
    S["toWall"] = [
        iff({"stage": "g83"}, [
            fade("A day east. The edge of the Gloam."),
            sett(light="ash"),
            goto(GW, 1, 6, "right"),
            stage("g85"),
            mood("dread"),
            n("The snow stops at a wall. A smooth, grey wall, taller than the lighthouse, running from one end of the world to the other. No gate. No handholds. Beyond it, the sky is the colour of old dishwater."),
            n("Something big moves at the foot of the wall: a grey guardian, a heap of slabs shaped roughly like a bear."),
        ]),
    ]
    S["guardian"] = [
        iff({"stage": "g85", "not": "glWallGuard"}, [
            mood("tension"),
            iff(AS_DOG, [{"battle": "gl-wallc", "win": [run("crack")]}], [{"battle": "gl-wall", "win": [run("crack")]}]),
        ]),
    ]
    S["crack"] = [
        mood("triumph"),
        n("The slab guardian crumbles into a pile of grey gravel, and is still."),
        sett(glWallGuard=True),
        n("Kade's compass is twitching. The needle isn't pointing north at all now. It's pointing at one particular spot in the wall, and quivering."),
        iff(AS_DOG, [say("brakk", "He's tuned it to the wall's one weak spot. That's why he left it for us.")],
            [say(LEE, "Kade tuned it to the wall's one weak spot. That's why he left it for me.")]),
        n("There, low down, almost invisible: a hairline crack, just wide enough for one person. Or one dog."),
        iff(AS_DOG, [
            say("brakk", "I'm not fitting through that. Go on, Charlee. I'll go round and find another way. Bring him back."),
            n("Charlee looks back at Brakk once. Then he puts his nose to the crack, and squeezes through into the grey."),
            {"alone": True},  # Brakk has just said he can't fit
        ], [
            n("Lee takes a breath, and squeezes sideways through the crack, into the grey."),
        ]),
        sett(glThroughWall=True),
        stage("g89"),
        run("toGloam"),
    ]

    # ---------------- who stands where ----------------
    actors.extend([
        actor("rootwarden", UR, 7, 3, "rootwarden", [run("underroot")], {"stage": ["g82", "g83"]}, "The Root Warden"),
        actor("guardian", GW, 14, 6, "slabguardian", [run("guardian")], {"stage": "g85", "not": "glWallGuard"}, "A slab guardian"),
    ])
    steps.extend([
        {"map": ER, "at": [39, 6], "do": [iff({"stage": "g83"}, [run("toWall")], [n("The road goes on east, into the snow. Not yet.")])]},
        {"map": ER, "at": [0, 6], "do": [n("Back west is home. Not without Lee. Not without Charlee.")]},
        {"map": UR, "at": [7, 9], "do": [goto(ER, 30, 5, "down")]},
        {"map": GW, "at": [0, 6], "do": [n("Back is the long road home. Not now.")]},
        {"map": GW, "at": [18, 6], "do": [iff({"flag": "glWallGuard"}, [n("The crack in the wall.")], [n("A hairline crack in the wall. The guardian is watching.")])]},
    ])
    G["looks"].extend([
        {"map": ER, "tile": "crate", "do": [run("mound")]},
        {"map": UR, "tile": "shelf", "do": [n("Thousands of seed jars, every one labelled in tiny root-ink writing.")]},
        {"map": UR, "tile": "well", "do": [n("A pool lit from below by glowing mushrooms.")]},
        {"map": GW, "tile": "stonewall", "do": [n("Smooth, cold, grey. It hums very faintly, like a fridge.")]},
    ])
    zones.extend([
        {"map": ER, "area": [16, 5, 17, 7], "when": {"stage": "g81"}, "do": [run("patrol")]},
        {"map": ER, "area": [29, 5, 31, 5], "when": {"stage": "g82"}, "do": [run("mound")]},
        {"map": GW, "area": [12, 5, 13, 7], "when": {"stage": "g85", "not": "glWallGuard"}, "do": [run("guardian")]},
    ])

    # ---------------- battles ----------------
    LEE_U2, battles = G["LEE_U2"], G["battles"]
    trooper = lambda id, row, at, hp, lvl, **kw: unit(id, "Armada trooper", "scout", "foe", row, at, ["baton"], cast="warden", hp=hp, level=lvl, **kw)
    BRAKK_LEAD = unit("brakk", "Brakk", "brakk", "ally", "front", [86, 94], ["baton", "strike", "guard"], cast="brakk", hp=130, level=14)
    CHARLEE_B = unit(CHARLEE, "Charlee", "ash", "ally", "front", [62, 124], [], hp=40, kith=True, bonded="brakk", level=12)
    road = [trooper("pt1", "front", [168, 100], 46, 11, shield=True), trooper("pt2", "front", [192, 122], 44, 11), trooper("pt3", "back", [222, 104], 44, 11)]
    guard = lambda: [unit("slab", "Slab guardian", "slabguardian", "foe", "front", [186, 104], ["baton", "gl.drain"], cast="warden", hp=120, level=12, shield=True)]
    battles.update({
        "gl-road8": {"id": "gl-road8", "name": "The river crossing", "backdrop": "forest", "intro": ["An Armada patrol. Lee is on his own."],
                     "won": "The patrol scatters", "lost": "Driven back up the road", "units": [LEE_U2] + road},
        "gl-road8c": {"id": "gl-road8c", "name": "The river crossing", "backdrop": "forest", "intro": ["An Armada patrol. Brakk and Charlee."],
                      "won": "The patrol scatters", "lost": "Driven back up the road", "units": [BRAKK_LEAD, CHARLEE_B] + road},
        "gl-wall": {"id": "gl-wall", "name": "The slab guardian", "backdrop": "snow", "intro": ["A guardian of grey slabs."],
                    "won": "The guardian crumbles", "lost": "Thrown back into the snow", "units": [LEE_U2] + guard()},
        "gl-wallc": {"id": "gl-wallc", "name": "The slab guardian", "backdrop": "snow", "intro": ["A guardian of grey slabs."],
                     "won": "The guardian crumbles", "lost": "Thrown back into the snow", "units": [BRAKK_LEAD, CHARLEE_B] + guard()},
    })
