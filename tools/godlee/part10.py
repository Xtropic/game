"""God Lee, Part 10 "The Last Light": every realm marches; Daddy's giant omelette; the battle before the Grey Spire;
the last fight with Lord Umbrax and how it ends for him; Nan's spark; the second Lantern Night in Puddlebrook; Orla's
small print; the star-stone hatches; Daddy's two dreams. Called from part1.py with its globals. Facts must be true."""


def add(G):
    say, n, stage, run, fade, goto, sett, toast, mood, iff, opt, choose, sfx = (G[k] for k in (
        "say", "n", "stage", "run", "fade", "goto", "sett", "toast", "mood", "iff", "opt", "choose", "sfx"))
    actor, unit = G["actor"], G["unit"]
    S, actors, steps, zones, objectives, goals, cast = (G[k] for k in ("S", "actors", "steps", "zones", "objectives", "goals", "cast"))
    LEE, CHARLEE = G["LEE"], G["CHARLEE"]
    CAMP, TOP, PB, QY = "gl-spirecamp", "gl-spiretop", "gl-puddlebrook", "gl-quarry"
    KADE_WITH = {"flag": "glKadeWith"}

    cast.update({"crumb": "Mrs Crumb"})
    objectives.update({
        "g100": "The night before the battle. When you're ready, talk to Nan by the fire.",
        "g103": "The top of the Grey Spire. Face Lord Umbrax.",
        "g108?glBertramLit": "Every lantern is lit! Find Orla on the harbour wall (south).",
        "g108": "The second Lantern Night! Light Big Bertram's lantern (the square), then find Orla (the harbour wall).",
        "g109": "Something is happening in the old quarry.",
        "g110@gl-puddlebrook": "Haloria is yours to explore. Visit friends, or find Captain Ami (bottom right of town): she'll sail you to the lighthouse.",
        "g110": "Haloria is yours to explore. Visit friends, finish your collections and play the minigames.",
    })
    goals.update({"g100": {CAMP: [13, 6]}, "g103": {TOP: [7, 5]}, "g108": {PB + "?glBertramLit": [13, 17], PB: [18, 13]}, "g109": {QY: [9, 8]}})

    # ---------------- the night before ----------------
    S["toSpire"] = [
        fade("The edge of the Gloam. The night before the battle."),
        sett(light="night"),
        stage("g100"), iff({"flag": "quest.csbell.1", "not": "quest.csbell.4"}, [], [sett(**{"cloudspire.hush": False})]),  # by now Cloudspire has come out by itself, if Lee never rang the bell
        goto(CAMP, 2, 7, "right"),
        {"regroup": True},
        iff({"flag": ["glForgaveKade"]}, [sett(glKadeWith=True)]),
        iff({"flag": ["glWentBack"]}, [sett(glKadeWith=True)]),
        mood("hope"),
        n("They came. All of them. Sky-boats from Cloudspire. Riveters from Clanghammer. Sailors from Tidewhistle, both clans from Emberglen, Azar's caravan, Frostmoor's hounds, and the Root Warden with a sack of seeds."),
        n("Tents in every colour stand on the grey ridge, and the Gloam can't make a single one of them grey."),
        iff({"flag": "glSaveCrowd", "not": "kd.broken.cloudspire"}, [n("The first sky-boat down is packed with people from the Grand Clash. \"You came back for us, that day,\" says the pilot. \"So.\"")]),
        iff({"flag": "glSkyeHome"}, [
            n("And at the edge of the camp, in borrowed colours, stand half of the old Armada, with Skye Pottle at their head. Her father has knitted her a hat."),
        ]),
    ]
    S["omelette"] = [
        mood("funny"),
        iff({"stage": "g100", "not": "glOmelette"}, [
            n("Behind the tents, Daddy and the cooks of The Crumb café have built a fire under a frying pan the size of a pond."),
            say("dad", "Eight thousand eggs, Lee. Eight THOUSAND. Biggest omelette in Haloria."),
            say(LEE, "That's amazing, Daddy."),
            say("dad", "It doesn't count, though."),
            say(LEE, "Doesn't count for what?"),
            say("dad", "It's lots of eggs. Not one big egg. A man has dreams, Lee."),
            n("He flips the omelette with a garden spade. The whole army cheers."),
            sett(glOmelette=True),
        ], [say("dad", "Seconds? There's seven thousand eggs' worth left.")]),
    ]
    S["council10"] = [
        iff({"stage": "g100"}, [
            mood("nan"),
            n("By the fire, Nan has lit seven lanterns in a row along the ridge. One for each chair at the round table."),
            n("At the end of the row, Lee plants his own banner. That one's for everybody who hasn't got a chair."),
            say("nan", "When the Light first came, it was a scary thing that happened to you. Now look at you. You decide what it does."),
            say("nan", "Whatever happens up there, I'm proud of you. Go on. They're waiting."),
            say(LEE, "Ready, Charlee?"),
            n("Charlee sneezes, decisively."),
            {"army": "gl-spire", "win": [run("armyWon")], "lose": [n("The realms fall back to the ridge and regroup. Nan relights the lanterns. Try again.")]},
        ]),
    ]
    S["armyWon"] = [
        mood("triumph"),
        n("The Gloam's army breaks and scatters across the grey plain. The gate of the Grey Spire swings open."),
        fade("Up the Grey Spire."),
        goto(TOP, 7, 10, "up"),
        stage("g103"),
    ]

    # ---------------- Lord Umbrax ----------------
    S["umbraxLast"] = [
        iff({"stage": "g103"}, [
            mood("umbrax"),
            n("At the very top of the Spire, beside a pool of grey light, Lord Umbrax is waiting."),
            say("umbrax", "Orla. Daddy. Jude. Lochlann. Granny. Grandad. Nan Tilly. I know all their names, boy. Every one of them, I can turn grey."),
            say(LEE, "You can't. Light can only be given. You taught me that, really. You and Nan."),
            n("Behind Lee, one by one, the council's seven lanterns come floating up the stairwell, carried on the warm air from Nan's fire below. And a golden dog stands at his side."),
            n("Lee tilts his hands, the way he tilts the mirrors in the lamp room. Seven beams of light swing round, and meet."),
            iff(KADE_WITH, [{"battle": "gl-umbrax-k", "win": [run("umbraxEnd")]}], [{"battle": "gl-umbrax", "win": [run("umbraxEnd")]}]),
        ]),
    ]
    S["umbraxEnd"] = [
        mood("tender"),
        n("Lord Umbrax kneels on the grey floor. There's no fight left in him. He looks very small, and very tired."),
        iff({"flag": "glUmbraxSpark"}, [n("The tiny speck of colour Nan gave back to him is still there, in his eyes.")]),
        choose("How does it end for Lord Umbrax?",
               opt("Give him a spark of light, to start again", [
                   n("God Lee kneels down and holds out one hand. In it, a spark, no bigger than a firefly."),
                   say(LEE, "It's given. So nobody can take it off you. Not even you."),
                   n("Umbrax takes it. His fingers turn pink. He stares at them as if he's never seen a hand before."),
                   sett(glEndSpark=True, glUmbraxGone=True),
               ]),
               opt("Seal him somewhere quiet, where he can't hurt anyone", [
                   n("God Lee draws a circle of light round him. It hardens into a little round room with one window, on a quiet island far out at sea, with a bed and a kettle and a shelf of books."),
                   say(LEE, "You'll be safe there. And so will everyone else."),
                   sett(glEndSeal=True, glUmbraxGone=True),
               ]),
               opt("Leave him alone in the grey", [
                   n("God Lee turns away. Behind him, Lord Umbrax sits alone in the grey, with nothing at all."),
                   sett(glEndGrey=True),
               ])),
        sfx("crack"), n("All across the Gloam, the needle spires crack and crumble. Colour comes flooding back into the land like a tide coming in: green, then gold, then blue."),
        iff({"flag": "glEndSpark"}, [
            n("Much later, people say, there was a quiet grey-haired man who helped out in a tea shop on Cloudspire. He washed the cups very carefully. Sometimes Nan Tilly sat with him, and they didn't say much, and that was enough."),
        ]),
        iff({"flag": "glEndSeal"}, [
            n("Far out at sea, a little round room glows on a rock. Every week, a boat leaves tea and books on its step. Every week, the empty cups are washed and waiting."),
        ]),
        iff({"flag": "glEndGrey"}, [
            n("Somewhere at the heart of the old Gloam, one patch of grey never quite goes away. Nobody goes there. Nan visits once, and comes back very quiet."),
        ]),
        say(LEE, "Nan. Hold out your hand."),
        n("God Lee puts a spark of light into Nan Tilly's palm. Her own light, the colour of tea and toast."),
        sfx("kettle"), n("Nan looks at it. Then she looks at the cold kettle by the door. The kettle starts to whistle."),
        say("nan", "Oh, that's MUCH better."),
        fade("Home."),
        run("lanternNight2"),
    ]

    # ---------------- the second Lantern Night ----------------
    S["lanternNight2"] = [
        sett(light="night", glWellBroken=False),
        goto(PB, 16, 13, "up"),
        stage("g108"),
        mood("triumph"),
        n("Puddlebrook holds a second Lantern Night. The bunting is up. The square is packed. The grey has gone from Mrs Crumb's blue door, and she's painted it again anyway, bluer than ever."),
        n("And the old well is back in the middle of the square, rebuilt stone by stone by half the town. One new stone near the top has a little lightning bolt carved into it."),
        iff({"flag": "glGaveHetty"}, [n("Hetty from Greyford is here, pink as a peach, laughing her head off at nothing.")],
            [n("Hetty from Greyford is here, pink-cheeked again now the colour has flooded back over every land, laughing her head off at nothing."), sett(**{"recruited.hetty": True})]),
        n("Granny is carrying everything and laughing her enormous laugh at everything. Grandad is telling Charlee about golf."),
        mood("tender"),
        iff(KADE_WITH, [n("Kade and Pip are at the long table. This time he isn't looking in through a window. Orla has put a second helping on both their plates.")],
            [n("Kade stands at the edge of the square, with Pip holding his hand. Orla looks at him for a moment. Then she pulls out two chairs.")]),
        iff({"flag": "glSkyeHome"}, [
            n("At his gate, Mr Pottle and his daughter do the routine together, perfectly in time. Tip. Hop, hop. Spin. \"Hmm.\""),
        ], [
            n("At his gate, Mr Pottle sits by his daughter's chair. Skye has slept for a week, ever since the bridge. Now her eyes flicker open. She looks at him. Then, slowly, she tips a hat that isn't there."),
            n("Then they do the routine together, perfectly in time. Tip. Hop, hop. Spin. \"Hmm.\""),
        ]),
        mood("triumph"),
    ]
    S["pipHug"] = [say("pip", "Golden cloud. You're still gold."), n("Pip puts both arms round Charlee's neck, and he shuts his eyes.")]
    S["bertram2"] = [
        mood("tender"),
        iff({"stage": "g108", "not": "glBertramLit"}, [
            say("bertram", "Lee. I mean... God Lee. Would you... would you light my lantern? Only if it's no trouble. I'll understand if it's trouble."),
            n("God Lee touches the lantern. It lights gold. Then every lantern in Puddlebrook lights at once, every colour there is."),
            say("bertram", "Oh. Oh, it's beautiful. I'm not crying. I'm a bit crying."),
            sfx("squeal"),
            sett(glBertramLit=True),
        ], [say("bertram", "Still a bit crying.")]),
    ]
    S["orlaWall"] = [
        iff({"stage": "g108", "flag": "glBertramLit"}, [
            mood("family"),
            n("Orla is sitting on the harbour wall. Lee sits down next to her."),
            n("She hands him a note, folded very small. In her neat solicitor's handwriting:"),
            n("\"SMALL PRINT. One: told you to come home. Two: you did.\""),
            say(LEE, "Clause three?"),
            say("mum", "Bring the dog. You did that too."),
            n("Charlee puts his head on both their laps at once."),
            n("Then, from the old quarry, comes a sound like a great big crack."),
            stage("g109"),
            mood(""),
            fade("The old quarry."),
            sett(light="dusk"),
            goto(QY, 7, 8, "right"),
            run("hatch"),
        ], [say("mum", "Go and light Bertram's lantern first. He's been waiting all year.")]),
    ]

    # ---------------- the egg ----------------
    S["hatch"] = [
        mood("wonder"),
        n("Charlee trots down into the old quarry ahead of everyone, nosing the star-stone along in front of him."),
        iff({"flag": "glRefusedKade"}, [n("He has hardly let it out of his sight since the day he got it back.")], [n("He has hardly let it out of his sight since the night it fell.")]),
        n("He rolls it into the little crater where it first landed, and lies down beside it. It isn't grey any more. It's glowing. It has grown, too: it's as big as a pumpkin now. And there's a crack running right round it."),
        n("It was never a stone at all. It was an egg. Kept warm all this time under a golden dog's paws. The biggest egg in the world."),
        n("Everyone comes running down the quarry path. Daddy gets there first. He is holding a frying pan."),
        mood("funny"), say("jude", "Unhand that egg, you wobbly custard cushion!"),
        mood("wonder"), sfx("clear"), n("The egg splits open. Out climbs something shining and new, with wings like stained glass. It shakes itself, blinks at everyone, and sings one clear note that makes every lantern in Puddlebrook glow brighter."),
        say(LEE, "A Starwing."),
        {"kith": {"species": "mistwing", "level": 20, "id": "gl-starwing", "name": "Starwing", "temperament": "bold"}},
        mood("funny"), n("Daddy lowers the frying pan very slowly. His lip wobbles. He had been so close. The biggest egg in the world, right there, and it had hatched into a Starwing."),
        n("He sits down on a rock and cries like his heart would break. Granny pats his back. Grandad tells him about golf."),
        n("Then Big Bertram comes puffing down the quarry path, looking for everyone. It's a warm night. He takes off his hat to mop his brow. Underneath, he is as bald as an egg."),
        n("Daddy stops crying. Instantly. He wipes his nose on his sleeve. He stands up, very slowly, and watches that shining head go by, the way Charlee watches a sausage."),
        n("Lee sees his face, and knows exactly what's about to happen. Daddy had two dreams. One has just hatched. The other is walking past."),
        say("dad", "Bertram. Could I ask you a small favour?"),
        sfx("gong"), n("The slap rings out across the quarry like a dinner gong. Every lantern in Puddlebrook flickers."),
        say("bertram", "...Thank you. I think I needed that."),
        n("Daddy looks up at the stars, perfectly happy."),
        say("jude", "Bravo, Daddy! Encore!"),
        say("dad", "No. Just once in my life. That was the dream."),
        sett(glFinale=True),
        fade("THE END"),
        say("loughlan", "Ba!"),
        n("Thank you for playing God Lee."),
        {"end": "gl-finale"},
    ]

    # ---------------- who stands where ----------------
    actors.extend([
        actor("dad-camp", CAMP, 9, 9, "dad", [run("omelette")], {"stage": "g100"}),
        actor("nan-camp", CAMP, 13, 6, "nan", [run("council10")], {"stage": "g100"}),
        actor("brakk-camp", CAMP, 18, 6, "brakk", [say("brakk", "Tomorrow, I'm going to hit SO many slabs.")], {"stage": "g100"}),
        actor("kade-camp", CAMP, 15, 8, "kade", [say("kade", "Pip's with Orla. She's teaching her about small print. Pip loves it. Pip's going to be a solicitor.")], {"stage": "g100", "flag": "glKadeWith"}),
        actor("skye-camp", CAMP, 20, 8, "skye", [say("skye", "Dad made me a cup of tea. He didn't say a word. Best tea I've ever had.")], {"stage": "g100", "flag": "glSkyeHome"}, "Skye"),
        actor("umbrax-top", TOP, 7, 4, "umbrax", [run("umbraxLast")], {"stage": "g103", "not": "glUmbraxGone"}, "Lord Umbrax"),
        actor("bertram-ln2", PB, 18, 13, "bertram-hat", [run("bertram2")], {"stage": "g108"}, "Big Bertram"),
        actor("mum-wall", PB, 13, 17, "mum", [run("orlaWall")], {"stage": "g108"}),
        actor("hetty-ln2", PB, 17, 14, "hetty", [iff({"flag": "glKeptLight"}, [say("hetty", "You said you'd find a way to get it back. And you DID! I'm not grey! Look! I'm PINK!")], [say("hetty", "You came! Push me? There isn't a swing. I've looked.")])], {"stage": "g108"}, "Hetty"),
        actor("kade-ln2", PB, 18, 15, "kade", [iff(KADE_WITH, [say("kade", "Pip keeps counting the lanterns. She was in the dark a long time. I'm letting her count.")],
            [say("kade", "I didn't think anybody would want me here. Then Orla put a plate down in front of me. Thank you, Lee. For Pip. For all of it.")])], {"stage": "g108"}),
        actor("pip-ln2", PB, 19, 14, "pip", [run("pipHug")], {"stage": "g108"}),
        actor("jude-ln2", PB, 19, 12, "jude", [say("jude", "I say, Lee! BAP BANAP! Tally-ho!"), run("bsJude")], {"stage": "g108"}),
        # after the end: everyone is home, in daylight, glad to see him
        actor("egg-q", QY, 10, 8, "starcrater", [n("The star-stone. Glowing, and cracked right round.")], {"stage": "g109", "not": "glHatched"}, "The star-stone"),
        actor("dad-q", QY, 9, 6, "dad", [say("dad", "Is it ready? Is it ready yet?")], {"stage": "g109"}),
        actor("mum-q", QY, 12, 6, "mum", [say("mum", "Stand back, everyone. Give it room.")], {"stage": "g109"}),
        actor("pram-q", QY, 13, 6, "loughlan", [n("Lochlann is wide awake, staring at the glow.")], {"stage": "g109"}, "Lochlann"),
        actor("jude-q", QY, 9, 10, "jude", [say("jude", "Good heavens! Why is it cracking, old chap?")], {"stage": "g109"}),
        actor("granny-q", QY, 11, 10, "granny", [say("granny", "Oh, look at it glow.")], {"stage": "g109"}),
        actor("grandad-q", QY, 12, 10, "grandad", [say("grandad", "Reminds me of a golf ball. A very big golf ball.")], {"stage": "g109"}),
        actor("nan-q", QY, 14, 8, "nan", [say("nan", "Old Light, and something new. Well I never.")], {"stage": "g109"}),
        actor("mum-after", PB, 6, 6, "mum", [say("mum", "There's my hero. Wipe your feet. Small print: heroes still wipe their feet.")], {"stage": "g110"}),
        actor("pram-after", PB, 7, 7, "loughlan", [n("Lochlann is asleep in his pram, wearing the Mayor's hat. Nobody has the heart to take it back.")], {"stage": "g110"}, "Lochlann"),
        actor("dad-after", PB, 9, 9, "dad", [say("dad", "Best. Year. EVER."), sfx("burp"), say("dad", "...That was the well. New wells make noises.")], {"stage": "g110"}),
        actor("jude-after", PB, 19, 12, "jude", [say("jude", "Lee, old chap! The sparkles! On CHARLEE, pronto!"), run("bsJude")], {"stage": "g110"}),
        actor("nan-after", PB, 13, 8, "nan", [say("nan", "The Light's in good hands. Go on, love. The world's a big place. Go and have a look at it.")], {"stage": "g110"}),
        actor("grandad-after", PB, 9, 14, "grandad", [say("grandad", "Lee! Did I ever tell you about my hole in one?"), say("granny", "Yes, love. Every Sunday.")], {"stage": "g110"}),
        actor("granny-after", PB, 10, 14, "granny", [say("granny", "Come round for dinner. Bring the dog. Bring the whole council, I've done enough potatoes for an army.")], {"stage": "g110"}),
        actor("brakk-after", PB, 17, 8, "brakk", [say("brakk", "Rematch? No? Next week, then. I'll bring a slab.")], {"stage": "g110"}),
        actor("ami-after", PB, 26, 17, "marisol", [say("marisol", "Ship's ready whenever you are, mate. Wherever you're headed, I'll find the way. Probably."),
            choose("Sail with Captain Ami?",
                opt("Sail to the lighthouse (Light Bender, Shadow Cave, Island Maker)", [fade("Over the sea to the lighthouse."), goto("gl-lamproom", 6, 8, "up"), n("Captain Ami drops Lee at the lighthouse. Up the stairs, the lamp room: the mirror bench, the shadow wall and the island basin are all here. Talk to Ami by the door to sail home.")]),
                opt("Stay in Puddlebrook", [say("marisol", "Righto. No worries. I'll be here. Probably.")]))], {"stage": "g110"}),
        actor("ami-lamp", "gl-lamproom", 8, 8, "marisol", [choose("Captain Ami is waiting by the door.",
                opt("Sail home to Puddlebrook", [fade("Home to Puddlebrook."), goto(PB, 16, 12, "down")]),
                opt("Stay a bit longer", [say("marisol", "Take your time, mate. The sea's not going anywhere.")]))], {"stage": "g110"}, "Captain Ami"),
        actor("kade-after", PB, 22, 10, "kade", [say("kade", "Orla says dinner is every Sunday. She says it isn't a question.")], {"stage": "g110"}),
        actor("pip-after", PB, 23, 10, "pip", [say("pip", "I drew Charlee again. I've used up all the yellow.")], {"stage": "g110"}),
        actor("skye-after", PB, 20, 8, "skye", [n("Skye and Mr Pottle are doing the gate routine. Tip. Hop, hop. Spin."), say("pottle", "Hmm.")], {"stage": "g110"}, "Skye"),
    ])
    steps.extend([
        {"map": CAMP, "at": [25, 7], "do": [n("Beyond the camp, the grey plain and the Spire. Talk to Nan when you're ready.")]},
    ])
    zones.extend([
        {"map": TOP, "area": [6, 5, 8, 6], "when": {"stage": "g103"}, "do": [run("umbraxLast")]},
    ])

    # ---------------- battles ----------------
    LEE_U2, CHARLEE_U, battles = G["LEE_U2"], G["CHARLEE_U"], G["battles"]
    KADE_U = unit("kade", "Kade", "kade", "ally", "back", [104, 120], ["baton", "strike"], cast="kade", hp=90, level=17)
    UMBRAX = lambda: [unit("umbrax", "Lord Umbrax", "umbrax", "foe", "front", [186, 100], ["baton", "gl.drain", "gl.greywave"], cast="warden", hp=210, level=19, shield=True),
                      unit("ug1", "Grey shade", "scout", "foe", "back", [222, 124], ["baton"], cast="warden", hp=60, level=17)]
    battles.update({
        "gl-umbrax": {"id": "gl-umbrax", "name": "Lord Umbrax", "backdrop": "yard", "intro": ["Lord Umbrax. The last of the grey."],
                      "won": "Umbrax kneels", "lost": "The grey closes in", "boss": True, "units": [LEE_U2, CHARLEE_U] + UMBRAX()},
        "gl-umbrax-k": {"id": "gl-umbrax-k", "name": "Lord Umbrax", "backdrop": "yard", "intro": ["Lord Umbrax. Lee and Kade, side by side."],
                        "won": "Umbrax kneels", "lost": "The grey closes in", "boss": True, "units": [LEE_U2, CHARLEE_U, KADE_U] + UMBRAX()},
    })
