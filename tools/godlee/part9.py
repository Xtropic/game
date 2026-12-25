"""God Lee, Part 9 "Into the Gloam": the grey land, the Hall of Doors (Mr Pottle's silly routine opens it), Lee and
Charlee together again, Kade's key and Pip, forgive Kade or turn him away, Skarra on the grey bridge and Mr Pottle's
first word, and Lord Umbrax: Lee gives his light away (to Charlee, or to the grey people, as in Plato's cave) and
becomes God Lee for good. Called from part1.py with its globals. Facts must be true. Nothing explains what comes later."""


def add(G):
    say, n, stage, run, fade, goto, sett, toast, mood, iff, opt, choose, sfx = (G[k] for k in (
        "say", "n", "stage", "run", "fade", "goto", "sett", "toast", "mood", "iff", "opt", "choose", "sfx"))
    actor, unit = G["actor"], G["unit"]
    S, actors, steps, zones, objectives, goals, cast = (G[k] for k in ("S", "actors", "steps", "zones", "objectives", "goals", "cast"))
    LEE, CHARLEE = G["LEE"], G["CHARLEE"]
    GL, HD, KP = "gl-gloam", "gl-doors", "gl-keep"
    AS_DOG = {"flag": "glWentWithKade"}
    when = lambda o, c: dict(o, when=c)

    cast.update({"umbrax": "Lord Umbrax", "skye": "Skye", "greyone": "A grey person"})
    objectives.update({
        "g90": "Find the Hall of Doors (the grey building, north of the path).",
        "g91": "Get through the Hall of Doors.",
        "g93": "Cross the grey bridge (east).",
        "g95": "Into the grey keep (east).",
        "g99": "",
    })
    goals.update({"g90": {GL: [10, 8]}, "g91": {GL: [10, 7], HD: [14, 4]}, "g93": {GL: [20, 8]}, "g95": {GL: [29, 11]}})

    # ---------------- the grey land ----------------
    S["toGloam"] = [
        fade("The Gloam."),
        sett(light="ash"),
        stage("g90"),
        goto(GL, 1, 8, "right"),
        mood("dread"),
        n("There is no colour in the Gloam. None. The ground is grey, the sky is grey, the towers are smooth grey slabs with needles on top that hum. Even the air tastes grey. The only colour left is the Armada's red pennants, snapping on the towers like a warning."),
        n("Grey people stand here and there, very still, looking at nothing. They don't move when you pass. One of them is holding a grey teddy bear."),
        iff(AS_DOG, [
            n("Charlee keeps his nose down. Under all the nothing, faint but certain: nuggets, geosmin, old books. Lee is here. Somewhere close."),
        ], [
            n("Lee holds Kade's compass. The needle points straight ahead, towards a grey building with a hundred doors."),
        ]),
    ]
    S["greyPerson"] = [
        n("A grey man stands staring at nothing. When you come close, his mouth moves, very slowly."),
        say("greyone", "...Was there... a colour called... blue?"),
    ]
    S["hallIn"] = [
        iff({"stage": ["g90", "g91"]}, [stage("g91"), goto(HD, 1, 4, "right")], [goto(HD, 1, 4, "right")]),
    ]

    # ---------------- the Hall of Doors ----------------
    S["trickDoor"] = [
        iff({"stage": "g91"}, [
            n("The door creaks open onto... a cupboard. Inside the cupboard is a smaller door. Behind that is a smaller one. Behind that, a tiny door with a tiny sign: NOPE."),
        ], [n("Another door. Probably another cupboard.")]),
    ]
    S["lastDoor"] = [
        mood("mystery"),
        iff({"stage": "g91"}, [
            n("At the end of the hall stands one last door, with no handle and no lock. Carved into it, in grey letters:"),
            n("\"ONLY THOSE WHO KNOW THE MORNING WAY.\""),
            choose("The morning way. What could it mean?",
                   opt("Tip your hat, hop twice, spin, and say \"Hmm.\"", [
                       iff(AS_DOG, [
                           n("Charlee tips one floppy ear. He hops twice. He spins round once, chasing his tail. And he says, as clearly as a dog can: \"Hmf.\""),
                       ], [
                           n("Lee tips his flat cap. He hops twice. He spins round once. And he says: \"Hmm.\""),
                       ]),
                       n("The door swings open without a sound."),
                       iff(AS_DOG, [], [say(LEE, "That's Mr Pottle's routine. The one he does at his gate every morning. Why would the Gloam know that?")]),
                       run("cages"),
                   ]),
                   opt("Knock three times", [
                       n("Knock. Knock. Knock. The door knocks back, four times, rudely. Nothing opens."),
                       goto(HD, 12, 4, "left"),
                   ]),
                   opt("Say please", [
                       n("\"Please?\" The door says nothing. It is a door."),
                       goto(HD, 12, 4, "left"),
                   ])),
        ]),
    ]
    S["cages"] = [
        goto(HD, 16, 4, "right"),
        mood("tender"),
        iff(AS_DOG, [
            sett(glCageBoy=True),
            n("Behind the door are cages. In the biggest one, curled up asleep with his flat cap over his face, is Lee."),
            n("Charlee barks once. Lee sits bolt upright. They look at each other through the bars."),
            say(LEE, "Charlee? CHARLEE?"),
            sett(glCageBoy=False, glCageDog=True),  # from here the player is Lee: the two of them change sides of the bars, and nobody vanishes
            {"hero": LEE},
        ], [
            sett(glCageDog=True),
            n("Behind the door are cages. In the biggest one, a golden dog lifts his head. He sees Lee. He stands up so fast he bangs his head on the bars, and doesn't care."),
            say(LEE, "Charlee!"),
        ]),
        sett(glCageKade=True),
        n("Footsteps. Someone is coming down the hall behind them. Kade, limping, out of breath. He pulls off his boot, and tips out a key."),
        say("kade", "I've had it for days. I was waiting for the right moment. This is the right moment."),
        n("He unlocks the big cage. Lee and Charlee crash into each other in a heap on the floor. Lee holds on to him for a very long time. Charlee licks every bit of his face he can reach."),
        sett(glCageDog=False, glCagePip=True),
        {"follow": [CHARLEE]},
        n("Then Kade unlocks the smallest cage. A little grey girl in a yellow coat runs out, straight into his arms."),
        say("pip", "Kade! You came! I knew you'd come!"),
        n("Something small flutters out of an empty cage: a moth, grey as ash. It lands on Lee's cap, and slowly, from the wings inward, it turns gold."),
        {"kith": {"species": "mistwing", "level": 16, "id": "gl-goldmoth", "name": "Glim", "temperament": "bold"}},
        n("Kade holds her and looks at Lee over the top of her head. He opens his mouth. Nothing comes out at all."),
        choose("Kade lied to you. Kade came back. What does Lee do?",
               opt("Forgive him", [
                   say(LEE, "You did it for Pip. I'd have done anything for Jude. Or Lochlann."),
                   say(LEE, "You're still my friend, Kade. You're an idiot. But you're my friend."),
                   n("Kade laughs, and it comes out as a sob. Pip hugs both of them."),
                   say("kade", "Then I'm with you. All the way to the end."),
                   sett(glForgaveKade=True, glCageKade=False),
                   {"follow": [CHARLEE, "kade"]},
               ]),
               opt("Turn him away", [
                   say(LEE, "You let them take everything. I can't. Not now."),
                   n("Kade nods slowly, like he expected it. He gives Pip to Charlee to look after."),
                   say("kade", "Then I'll go after Umbrax myself. It's the least I owe you."),
                   n("He limps away down the hall, alone."),
                   sett(glTurnedKade=True, glCageKade=False),
               ])),
        mood("scouts"),
        n("A grey alarm starts to hum. Boots in the corridor."),
        iff({"flag": "glForgaveKade"}, [{"battle": "gl-cages-k", "win": [run("afterCages")]}],
            [{"battle": "gl-cages", "win": [run("afterCages")]}]),
    ]
    S["afterCages"] = [
        mood(""),
        n("The guards scatter. Pip hides behind Charlee, who looks enormously proud to be hidden behind."),
        sett(glReunited=True),
        {"regroup": True},  # the friends Lee chose come back to his side (audit 15)
        stage("g93"),
        goto(GL, 10, 8, "right"),
    ]

    # ---------------- the grey bridge ----------------
    S["bridge9"] = [
        iff({"stage": "g93"}, [
            mood("skarra"),
            n("Across the grey bridge, over a drop with no bottom, stands Commander Skarra. Alone. Waiting."),
            say(LEE, "Every time we've met, you've fought me. Not this time."),
            n("Lee doesn't raise his fists. He tips his hat. He hops twice. He spins round once."),
            say(LEE, "Hmm."),
            n("Skarra stops. Her baton lowers, just a little. Something flickers in her flat grey eyes, like a light in a window far away."),
            n("Then, from behind Lee, footsteps. Lots of them. The Lantern Council, come all the way to the Gloam through the gap in the grey wall: every friend who ever sat at Nan's round table, with Nan at their head. And at the front, in his good coat, Mr Pottle."),
            mood("tender"), n("Mr Pottle walks past Lee, onto the bridge. He takes off his hat. And for the first time in twenty years, he says a real word."),
            say("pottle", "Skye."),
            n("Commander Skarra goes completely still."),
            say("pottle", "Skye. It's Dad. You used to copy me at the gate. Every morning. Do you remember? Tip, hop, hop, spin."),
            n("Lee suddenly understands the door in the Gloam. Skarra made its password her old garden-gate routine. Some part of her wanted to be found."),
            choose("Skarra is shaking. What does Lee do?",
                   when(opt("Talk to her", [
                       say(LEE, "Skye. In Tidewhistle, your sailors were drowning. I went back for them. You saw. You were watching."),
                       say(LEE, "You don't have to be grey. You were a girl at a garden gate. You still are."),
                       n("Skarra's hands are shaking. Then, very slowly, she tips a hat that isn't there. She hops twice. She spins."),
                       say("skye", "...Hmm."),
                       n("Colour floods into her face: pink cheeks, freckles, red hair. She walks across the bridge into her father's arms, and they hold on like they will never let go."),
                       iff({"flag": "glRefusedKade"}, [n("Then Skye turns back, and takes something out of her coat pocket: the star-stone, grey and cold. She holds it out to Charlee. He takes it very gently in his mouth, and his tail goes like a windmill.")]),
                       n("Behind her, troopers lower their batons one by one. Half the Armada steps across the bridge after her."),
                       sett(glSkyeHome=True),
                       run("toKeep"),
                   ]), {"flag": "glSavedCrew"}),
                   opt("She'll never listen. Fight.", [
                       n("Skarra's eyes go flat again. She raises her baton."),
                       {"battle": "gl-skarra9", "win": [
                           n("Skarra sinks to her knees on the bridge, and her eyes close. She's not hurt: she's asleep, like someone who hasn't slept for twenty years."),
                           iff({"flag": "glRefusedKade"}, [n("Something rolls out of her coat pocket and clatters on the bridge: the star-stone, grey and cold. Charlee pounces on it before it can roll over the edge, tail going like a windmill.")]),
                           n("Mr Pottle picks her up as if she weighs nothing at all, and carries her back across the bridge."),
                           sett(glSkyeAsleep=True),
                           run("toKeep"),
                       ]},
                   ])),
        ]),
    ]
    S["toKeep"] = [
        stage("g95"),
        mood("tension"),
        goto(GL, 26, 8, "right"),
        say("nan", "The keep. He's in there. I can feel him."),
        iff({"not": "glGreyBridge"}, [
            n("Doors bang open all along the keep. Its own guards pour out, grey from helmet to boot, all in step, and turn towards the bridges."),
            iff({"flag": "glSkyeHome"}, [say("skye", "Those ones answer to him, not to me. But mine are with you. All of them.")], []),
            say("snooze", "Then we hold them here. I've not slept for forty years, Lee. I can manage one more night."),
            mood("heroic"),
            n("An army battle: the council and all their friends hold the bridges, so that Lee can get to the keep."),
            {"army": "gl-greybridge", "win": [n("The guards break, and scatter away into the grey. The way to the keep is clear.")],
             "lose": [n("The council gives ground, one step at a time, and draws every last guard after it, right back over the bridge. Nobody at all is left by the keep door.")]},
            sett(glGreyBridge=True), mood("tension"),
        ]),
        iff({"flag": "glTurnedKade"}, [
            n("By the keep door, someone is slumped against the wall. Kade. He tried to go in alone. He's hurt, and grey is creeping up his arms."),
            choose("Kade tried to face Umbrax alone. Does Lee go back for him?",
                   opt("Go back for him", [
                       mood("heroic"), n("Lee kneels and pulls Kade's arm over his shoulder. The grey stops creeping."),
                       say("kade", "You came back. Why'd you come back?"),
                       say(LEE, "Because you'd have come back for me. You did, actually."),
                       sett(glWentBack=True),
                       {"follow": [CHARLEE, "kade"]},
                   ]),
                   opt("Leave him with the council", [
                       say(LEE, "Nan, look after him. I have to finish this."),
                       n("Nan wraps her coat round Kade. He doesn't look up as Lee goes in."),
                   ])),
        ]),
    ]

    # ---------------- Lord Umbrax ----------------
    S["umbrax"] = [
        iff({"stage": "g95"}, [
            goto(KP, 7, 9, "up"),
            mood("umbrax"),
            n("At the end of a long grey hall, by a grey pool, sits Lord Umbrax."),
            n("He is not a monster. He is a grey, tired man in a grey coat, thin as a winter tree. And he has Nan Tilly's eyes."),
            say("umbrax", "The lightbulb boy. You've come a long way to give me what I need."),
            say(LEE, "You can't take it. Light can only be given."),
            say("umbrax", "I know. Nobody knows that better than I do."),
            n("Umbrax reaches down and lays his cold hand on Charlee's paw. Charlee whimpers. His gold begins to drain away, grey creeping up his legs, his ears, his muzzle."),
            say("umbrax", "So give it to me. Give me your light, and the dog lives bright."),
            say(LEE, "Charlee! CHARLEE!"),
            n("Lee remembers everything. Nan's words: a person can only give their light away. Charlee yawning after every fight, his muzzle going white. A story Nan told him by the lamp in the lighthouse, by a thinker called Plato, about prisoners in a cave who only ever see shadows, and the one who is set free and goes back down into the dark for the others."),
            choose("The last great choice. What does Lee do with his light?",
                   opt("Give it all to Charlee", [
                       mood("tender"), n("Lee kneels and puts both hands on Charlee's head, and gives him all of it. Every last bit. The Light pours out of him, and he goes grey, and still."),
                       n("And then Charlee, who has been giving his light to Lee since the night the star fell, gives it all straight back. And more. Because that is what love does."),
                       sett(glGaveCharlee=True),
                   ]),
                   opt("Give it to all the grey people", [
                       n("Lee turns away from Umbrax, to the window. Out there are the grey people of the Gloam, thousands of them, standing still, looking at nothing. Like prisoners in a cave, who have never seen the sun."),
                       say(LEE, "Plato said that when you get out of the cave, you have to go back for the others."),
                       n("He opens his arms and gives his light to all of them at once. Every last bit. He goes grey, and still."),
                       n("And then, all across the Gloam and far beyond it, every grey person gives a little back. Hetty on her swing. Skye on her bridge. The man who asked about blue. Charlee, most of all."),
                       sett(glGaveAll=True),
                   ])),
            mood("triumph"), n("The light that comes back is every colour at once. Deep red, orange, yellow, green, blue, indigo, violet, and beyond them the light no human eye can see: infrared, warm as a hug, and ultraviolet, sharp as a spark."),
            n("It pours out of Lee like a sunrise. His flat cap rises over his head, huge and golden, ringed with rays. His feet leave the floor."),
            n("Lee has become God Lee. Not for a moment. For good."),
            sett(glLight=4, glGodLee=True),
            toast("GOD LEE!"),
            n("Charlee is gold again, every hair of him. Even his muzzle."),
            n("Even Lee's big wrench is glowing. The old steel has turned to gold, warm in his hand. It's golden now, as strong as a wrench can ever be."),
            iff({"flag": "glToldNan"}, [
                mood("tender"),
                n("Nan Tilly walks past Lee, past Charlee, right up to the grey man by the pool. He flinches."),
                n("She puts her old hand on his grey face."),
                say("nan", "I know what you gave me. I know."),
                n("For a long moment, nothing. Then, deep in Lord Umbrax's eyes, there's a tiny spark. A speck of colour. The first in fifty years."),
                sett(glUmbraxSpark=True),
                say("umbrax", "...Mum?"),
                n("Then he pulls away, and the grey closes round him like a cloak, and he is gone, up through the roof, towards the Grey Spire in the far east of the Gloam."),
            ], [
                n("Nan Tilly stands in the doorway. Umbrax looks at her. She looks at him, puzzled, the way you look at a stranger who seems to know you."),
                say("umbrax", "You still don't know. Do you, Mother?"),
                n("Nan's hand goes to her mouth. Lee closes his eyes. This is the worst possible moment, and he could have spared her it."),
                n("Then the grey closes round Umbrax like a cloak, and he is gone, up through the roof, towards the Grey Spire in the far east of the Gloam."),
                sett(glNanLearned=True),
            ]),
            mood(""),
            mood("heroic"), say("nan", "The Spire. That's where he'll make his last stand. And he'll bring everything he has."),
            say(LEE, "Then so will we."),
            stage("g99"),
            run("toSpire"),
        ]),
    ]

    # ---------------- who stands where ----------------
    actors.extend([
        actor("cage-boy", HD, 19, 4, "rhea", [], {"stage": "g91", "flag": "glCageBoy"}, "Lee"), actor("cage-dog", HD, 19, 4, "ash", [], {"stage": "g91", "flag": "glCageDog"}, "Charlee"),
        actor("cage-kade", HD, 16, 6, "kade", [], {"stage": "g91", "flag": "glCageKade"}, "Kade"), actor("cage-pip", HD, 17, 6, "pip", [], {"stage": "g91", "flag": "glCagePip"}, "Pip"),
        actor("gloam-grey1", GL, 6, 10, "fisher", [run("greyPerson")], {"stage": ["g90", "g91", "g93", "g95"]}, "A grey person"),
        actor("gloam-grey2", GL, 13, 12, "kid", [n("A grey girl, holding a grey teddy bear. She doesn't blink.")], {"stage": ["g90", "g91", "g93", "g95"]}, "A grey person"),
    ])
    steps.extend([
        {"map": GL, "at": [10, 7], "do": [run("hallIn")]},
        {"map": HD, "at": [0, 4], "do": [goto(GL, 10, 8, "down")]},
        {"map": HD, "at": [14, 4], "do": [run("lastDoor")]},
        {"map": GL, "at": [0, 8], "do": [n("The crack in the wall is behind you. There's no going back now.")]},
        {"map": GL, "at": [29, 10], "do": [iff({"stage": "g95"}, [run("umbrax")], [n("The grey keep. Its door is shut tight.")])]},
    ] + [{"map": HD, "at": [x, 1], "do": [run("trickDoor")]} for x in (2, 4, 6, 8, 10, 12)]
      + [{"map": HD, "at": [x + 1, 7], "do": [run("trickDoor")]} for x in (2, 4, 6, 8, 10, 12)])
    G["looks"].extend([
        {"map": GL, "tile": "flag", "do": [n("A needle spire, humming. The grey seems to pour out of it.")]},
        {"map": GL, "tile": "stonewall", "do": [n("A smooth grey slab. No windows. No doors. No point.")]},
        {"map": HD, "tile": "crate", "do": [n("An empty cage.")]},
    ])
    zones.extend([
        {"map": GL, "area": [19, 7, 20, 9], "when": {"stage": "g93"}, "do": [run("bridge9")]},
    ])

    # ---------------- battles ----------------
    LEE_U2, CHARLEE_U, battles = G["LEE_U2"], G["CHARLEE_U"], G["battles"]
    KADE_U = unit("kade", "Kade", "kade", "ally", "back", [104, 120], ["baton", "strike"], cast="kade", hp=80, level=14)
    trooper = lambda id, row, at, hp, lvl, **kw: unit(id, "Gloam guard", "gloamguard", "foe", row, at, ["baton"], cast="warden", hp=hp, level=lvl, **kw)
    guards = lambda: [trooper("cg1", "front", [168, 100], 52, 14, shield=True), trooper("cg2", "front", [192, 122], 50, 14), trooper("cg3", "back", [222, 104], 50, 14, shield=True)]
    battles.update({
        "gl-cages": {"id": "gl-cages", "name": "The cage guards", "backdrop": "yard", "intro": ["Gloam guards! Charlee is right behind them."],
                     "won": "The guards scatter", "lost": "Back in the cages", "units": [LEE_U2, CHARLEE_U] + guards()},
        "gl-cages-k": {"id": "gl-cages-k", "name": "The cage guards", "backdrop": "yard", "intro": ["Gloam guards! Lee and Kade, back to back."],
                       "won": "The guards scatter", "lost": "Back in the cages", "units": [LEE_U2, CHARLEE_U, KADE_U] + guards()},
        "gl-skarra9": {"id": "gl-skarra9", "name": "Skarra on the grey bridge", "backdrop": "yard", "intro": ["Commander Skarra. One last time."],
                       "won": "Skarra falls asleep", "lost": "Thrown back across the bridge",
                       "units": [LEE_U2, CHARLEE_U, unit("skarra", "Commander Skarra", "skarra", "foe", "front", [184, 104], ["baton", "gl.drain"], cast="warden", hp=170, level=15, shield=True)]},
    })
