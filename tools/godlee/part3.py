"""God Lee, Part 3 "The lighthouse": lighting the old lamp, a visit home (Grandad and Granny), Greyford gone grey and
Hetty on the swing, the map room, Clanghammer's great engine and the battle for the pass, Brakk's three trials,
Captain Ami in the fog, and the first meeting of the Lantern Council.
Called from part1.py with its globals. Facts must be true. Nothing here explains what comes later (Kade's lies are
shown, never explained; Charlee's warm stone is only a warm stone)."""


def add(G):
    say, n, stage, run, fade, goto, sett, toast, mood, iff, opt, choose, sfx = (G[k] for k in (
        "say", "n", "stage", "run", "fade", "goto", "sett", "toast", "mood", "iff", "opt", "choose", "sfx"))
    actor, unit = G["actor"], G["unit"]
    S, actors, steps, zones, objectives, goals, cast = (G[k] for k in ("S", "actors", "steps", "zones", "objectives", "goals", "cast"))
    LEE = G["LEE"]
    LH, LAMP, PB, GV, CH = "gl-lighthouse", "gl-lamproom", "gl-puddlebrook", "gl-greyvillage", "gl-clanghammer"
    chair = lambda who: sett(**{"chair." + who: True})
    def when(o, cond): o = dict(o); o["when"] = cond; return o

    cast.update({"grandad": "Grandad", "granny": "Granny", "snooze": "Forewoman Snooze", "marisol": "Captain Ami",
                 "hetty": "Hetty", "hettymum": "Hetty's mum", "riveter": "A riveter", "greyfolk": "A villager"})

    objectives.update({
        "g30": "Light the old lighthouse lamp (the tower, top left).",
        "g31": "Kade's sky-boat is at the jetty. Time for a visit home.",
        "g31@gl-puddlebrook": "Home! When you're ready to go, Kade's boat is on the east road (the right-hand edge of town).",
        "g32?glNeedle": "The needle is broken. There's a little girl by the swing, south of the well.",
        "g32": "Greyford has gone grey. Find out why.",
        "g33": "Look through the map room shelves, top of the tower.",
        "g33@gl-greyvillage": "Back to the lighthouse (either end of the road), then look in the map room.",
        "g34": "Fly to Clanghammer and get the great engine going.",
        "g34?glEngine": "The engine's running! Talk to Forewoman Snooze when you're ready to hold the gate.",
        "g34?glWater": "The boiler is full. Back to the engine hall (north).",
        "g34?glGears": "The boiler needs water. Fill buckets at the pool by the south houses.",
        "g35": "Fog round the headland. Someone's ringing a ship's bell (the jetty).",
        "g35@gl-clanghammer": "Clanghammer is safe. Fly home in Kade's boat (the left-hand edge of town).",
        "g36": "The council is gathering at the round table, top of the tower.",
    })
    goals.update({
        "g30": {LH: [6, 6], LAMP: [8, 2]},
        "g31": {LH: [17, 19], LAMP: [6, 9], PB: [31, 12]},
        "g32": {GV + "?glNeedle": [14, 12], GV: [11, 8]},
        "g33": {GV: [23, 8], LH: [6, 6], LAMP: [2, 2]},
        "g34": {LH: [17, 19], LAMP: [6, 9], CH + "?glEngine": [14, 9], CH + "?glWater": [15, 7], CH + "?glGears": [26, 18], CH: [15, 7]},
        "g35": {CH: [0, 11], LH: [16, 17], LAMP: [6, 9]},
        "g36": {LH: [6, 6], LAMP: [6, 6]},
    })

    # ---------------- the lighthouse ----------------
    S["toLighthouse"] = [
        fade("The far edge of Cloudspire."),
        sett(light="day"),
        stage("g30"),
        goto(LH, 6, 8, "up"),
        mood("wonder"),
        n("The lighthouse stands on a grassy headland at the very end of the mountain road, where the sea washes against the cliffs. Its paint has peeled. Its windows are thick with salt."),
        say("nan", "Built by Lightkeepers, three hundred years ago. A light for ships, and for anyone else who's lost. Dark for a hundred years now."),
        n("Kade ties his sky-boat to the old jetty."),
        say("kade", "I'll stay. If that's all right. I can fly you anywhere you need."),
        say("nan", "Of course it's all right. The more the merrier. Lee, the lamp's at the top of the tower. Go and see what you make of it."),
    ]
    S["lamp"] = [
        iff({"stage": "g30"}, [
            mood("wonder"),
            n("At the top of the tower sits the great lamp. Round it is a huge glass cage, taller than Lee, made of rings and rings of glass like a giant beehive."),
            say(LEE, "It's a Fresnel lens! A Frenchman called Augustin Fresnel worked it out two hundred years ago."),
            say(LEE, "A normal lens that strong would be as thick as a wall. He cut it into thin rings, each one bending the light a little, so it all comes out in one beam."),
            say("nan", "Clever man. But a lens can't make light. It needs a flame in the middle."),
            n("Lee looks at his hand. Then at the empty lamp."),
            choose("How does Lee light the lamp?",
                   opt("Hold a small, steady Spark in the middle", [
                       n("He stands inside the lens and holds out his palm. A little golden Spark, steady as a candle."),
                       n("The lens catches it, bends it, gathers it. A beam of gold shoots out across the sea, so bright that birds turn to look."),
                   ]),
                   opt("Pour everything in, as bright as he can", [
                       n("Lee screws up his face and pushes. The light flares, wild and white. The lens flings it everywhere and nowhere, a great useless glare."),
                       n("He stops. Breathes. Remembers the mirror. It's not about making more light; it's about pointing it. A small, steady Spark."),
                       mood("triumph"), n("The lens gathers it into one beam of gold that shoots out across the sea, so bright that birds turn to look."),
                   ])),
            n("All along the edge of Cloudspire, people come out of their houses to look. The lighthouse is lit."),
            say("nan", "Well. Look at that."),
            n("She turns to the round table in the middle of the room. Seven old chairs stand round it, thick with dust. She wipes one with her sleeve and sits."),
            say("nan", "The Lantern Council. Once, seven people sat here and looked after all of Haloria, every land in our world, from here to the far grey east. A keeper, a guard captain, a strategist, a quartermaster, a spymaster, a herald and a healer."),
            say("nan", "This one's the keeper's chair. I'll take it. The other six are empty. Fill them, Lee. Find people worth having."),
            chair("nan"),
            say("nan", "And everyone who sits here can help you in a fight. Signal the lighthouse and one of us will answer. Just one, mind, each fight. We're busy people."),
            toast("Council call: in fights, the Council group lets one council member help, once a fight."),
            toast("The Lantern Council: fill its seven chairs."),
            say("nan", "And the lighthouse itself can grow. My ledger's by the cottage door: workshops, a watchtower, a dock. It all costs coin, and it all needs people. Ask the good ones you meet to join us."),
            toast("Nan's ledger (by the cottage door): build up the lighthouse with coin and recruits."),
            fade("That night."),
            sett(light="night"),
            n("The lamp throws big shadows of the clutter onto the curved white wall. Nan watches them turn."),
            say("nan", "A thinker called Plato told a story about this. Prisoners chained in a cave, all their lives, facing the wall. All they ever saw were shadows. They thought the shadows were the real world."),
            say("nan", "Then one of them was set free. He climbed out into the sunlight, and it hurt his eyes, and it was wonderful. And then, Lee, he went back down into the dark. For the others."),
            say(LEE, "Even though they might not believe him?"),
            say("nan", "Even then. That's the part people forget."),
            n("Lee falls asleep at the top of the tower, under the slow turning of the light."),
            n("Charlee has carried something all the way from Puddlebrook in his mouth: the star-stone, grey and cold now. He curls round it on the rug, the way he does with his favourite things."),
            fade("Morning."),
            sett(light="day"),
            say("kade", "Lee! Nan says you've earned a day off. Want me to fly you home? Just for a visit?"),
            mood(""),
            stage("g31"),
        ], [n("The great lamp turns slowly, throwing its beam far out over the sea.")]),
    ]
    S["islandMaker"] = [
        mood("mystery"),
        iff({"flag": "glIsland"}, [{"minigame": "island"}], [
            iff({"stage": "g30"}, [
                n("A stone basin of clear water stands by the window. In the middle is a tiny island, no bigger than a dinner plate, with one tiny tree."),
                n("Carved round the rim, in old letters: MAKE."),
                n("Lee pokes the island. Nothing happens. Charlee sniffs the water and sneezes."),
            ], [
                n("The stone basin by the window. The tiny island. The one tiny tree. MAKE, says the rim."),
                n("Nan says it's where every Lightkeeper has practised, since the lighthouse was built."),
                n("This time Lee doesn't poke it. He lets a little of the Old Light run down his fingers into the water."),
                mood("wonder"), n("The water shivers. The island rises a hair's breadth, and a tiny cloud forms over its tree."),
                n("Under MAKE, in smaller letters Lee hadn't noticed before: WHAT YOU MAKE HERE KEEPS THE RULES OF THE WORLD. BE KIND TO IT."),
                sett(glIsland=True),
                {"minigame": "island"},
            ]),
        ]),
    ]
    S["mapRoom"] = [
        iff({"stage": "g33"}, [
            mood("mystery"),
            n("The shelves are crammed with rolled-up maps: hundreds of them, brown and crackly, tied with faded ribbon."),
            n("Lee unrolls the torn page from Nan's journal next to them. In Nan's handwriting, it lists three places, each with a little star."),
            n("Under the third one, the page stops. Somebody has ripped the bottom off."),
            say(LEE, "\"Lightwells. Greyford, the small one, in the well. Clanghammer, the great one, under the engine. Tidewhistle, the tide bell.\""),
            say("nan", "Lightwells. Places where the Old Light pools, like rainwater in a dip. I wrote that list fifty years ago."),
            say("nan", "There were more, further down. I was young, and I walked a long way."),
            say(LEE, "And they've got your journal. They're going down the list. Greyford was first."),
            n("Lee finds an old map of the mountains below Cloudspire. A road zig-zags down to a town built into a cliff, all chimneys: Clanghammer."),
            say(LEE, "Then Clanghammer's next. Kade, can your boat get there?"),
            say("kade", "My boat can get anywhere. Probably."),
            sett(glPassChart=True, **{"found.clanghammer": True}),
            stage("g34"),
            mood(""),
        ], [n("Old maps of Haloria, hundreds of them. Lee could look at them for hours.")]),
    ]
    S["nanLH"] = [
        mood("home"),
        iff({"stage": "g31"}, [say("nan", "Go home, dear. Hug everybody. Twice.")], [
            iff({"stage": "g34"}, [say("nan", "Clanghammer's full of engineers. Stubborn as bolts. You'll fit right in.")], [
                iff({"stage": "g35"}, [say("nan", "Can you hear that bell? Somebody's lost in the fog.")],
                    [say("nan", "Kettle's on. Even here.")]),
            ]),
        ]),
    ]
    S["boat"] = [
        iff({"stage": "g30"}, [say("kade", "Light the lamp first. Nan's orders. I'm not getting told off by Nan.")], [
            choose("Kade's sky-boat. Where to?",
                   when(opt("Home to Puddlebrook", [run("homeVisit")]), {"stage": "g31"}),
                   when(opt("Clanghammer", [run("toClang")]), {"stage": "g34"}),
                   opt("Nowhere just now", [say("kade", "I'll be here. I'm always here.")])),
        ]),
    ]

    # ---------------- a visit home ----------------
    S["homeVisit"] = [
        fade("Puddlebrook."),
        sett(light="day"),
        goto(PB, 29, 12, "left"),
        mood("family"),
        n("Puddlebrook looks exactly the same, and somehow smaller. The square smells of Mrs Crumb's buns."),
        n("Orla sees him first. She drops a whole basket of washing and runs."),
        say("mum", "LEE!"),
        n("She hugs him so hard his cap falls off. Daddy hugs both of them. Loughlan, squashed in the middle in his sling, makes a noise like a cross kitten."),
        iff({"flag": "glFamilyCome"}, [
            n("Jude hides behind Orla's legs. He was at the Clash. He saw the grey ships. He looks at Lee's hands, in case they start glowing."),
        ], [
            n("Jude hides behind Orla's legs. He's heard the stories. He looks at Lee's hands, in case they start glowing."),
        ]),
        say(LEE, "Jude. It's still me. Look."),
        n("Lee holds out his palm and makes the tiniest Spark, the size of a sweet. It hops from finger to finger."),
        say("jude", "...Wizard! AGAIN! Do it on Charlee, old chap!"),
        n("And then Jude is climbing him like a tree, and everything is all right."),
        n("Grandad and Granny are there too. They come for Sunday dinner every week."),
        say("granny", "Look at you! You've grown! Has he grown? He's grown."),
        say("grandad", "Lee! There he is. I'd know Lee anywhere. That's my cap."),
        n("Grandad forgets nearly everything these days: his keys, his glasses, what day it is. He never forgets Lee. And the cap on Lee's head really was his, once, a long time ago."),
        say("grandad", "Did I tell you about my hole in one? Fourteenth hole. Wind behind me."),
        say("granny", "Every Sunday for years and years, love."),
        n("Granny laughs, a huge laugh that makes the pigeons take off, and goes back to peeling about a thousand potatoes."),
        n("Kade hangs back by the boat. Orla spots him."),
        say("mum", "And who's this? You'll stay for dinner. That's not a question. Small print."),
        say("kade", "I... yes. Thank you."),
        fade("Sunday dinner."),
        n("Dinner is loud and long and wonderful. Jude puts a pea up his nose. Loughlan is passed round the table like a parcel and falls asleep in the gravy boat's general direction."),
        n("Daddy lets out an enormous burp. Everyone pretends it didn't happen."),
        say("jude", "And a trump, Daddy. Simply barbaric."),
        say("dad", "Jude, we talked about this."),
        n("Kade doesn't say much. He watches the table: the noise, the arguing, Orla wiping Jude's face, Grandad telling the hole-in-one story again. He looks like someone looking through a window at a fire."),
        n("Charlee lays his head on Kade's knee and leaves it there."),
        fade("After dinner."),
        n("Jude pushes a crumpled piece of paper into Lee's hand. It's covered in brown and green crayon squiggles."),
        say("jude", "My map of the whole world, old chap. Guard it well."),
        say("mum", "I helped with the writing. He told me what to put."),
        n("Across the middle, in Orla's neat letters, is an arrow pointing at nothing in particular. It says: SECRET WAY IN."),
        say("jude", "Top secret, old bean. Tell no one."),
        say(LEE, "I'll keep it safe. Promise."),
        sett(glCrayonMap=True, glHomeDone=True),
        n("The square's still full. Lee could say goodbye properly before Kade's boat leaves from the east road."),
        mood(""),
    ]
    S["homeLeave"] = [
        iff({"flag": "glHomeDone"}, [
            mood("family"),
            n("Orla walks him to the boat. She tucks a fresh folded note into his top pocket, the one with the button."),
            say("mum", "Same rules. Small print."),
            n("Jude waves until the boat is a dot. Grandad waves too, at a cloud, slightly the wrong way."),
            fade("Kade's sky-boat, heading back up the mountain."),
            run("greyArrive"),
        ]),
    ]
    S["mayorHerald"] = [
        mood("funny"),
        iff({"not": "chair.mayor"}, [
            say("mayor", "Lee! Our hero! I've written a speech about you. Forty pages. Nobody can hear a word of it. It's the wind, you see. It blows the words away."),
            n("The mayor booms out a line. The breeze snatches it off across the square, and two ducks look round."),
            choose("How can Lee help the mayor be heard?",
                   opt("Roll a poster into a cone", [
                       n("Lee rolls up a poster into a big cone and hands it over, narrow end first."),
                       say(LEE, "Sound spreads out in all directions, like ripples. A cone sends more of it one way, straight ahead. It's a speaking trumpet."),
                   ]),
                   opt("Tell him to just shout louder", [
                       say("mayor", "LOUDER? I AM SHOUTING!"),
                       n("Lee thinks again, rolls up a poster into a cone and hands it over, narrow end first."),
                       say(LEE, "Sound spreads out in all directions, like ripples. A cone sends more of it straight ahead."),
                   ])),
            say("mayor", "PEOPLE OF PUDDLEBROOK!"),
            n("Every window in the square rattles. Mr Pottle drops his hammer."),
            say("mayor", "Splendid! SPLENDID! Lee, my boy, does your council need someone to announce things? Loudly? I could be your herald. Puddlebrook can spare me. Puddlebrook would quite like a rest, actually."),
            say(LEE, "Mr Mayor, you're hired."),
            chair("mayor"),
            toast("The Mayor takes the herald's chair."),
        ], [say("mayor", "I'll be at the lighthouse by Tuesday! I'm packing my trumpet!")]),
    ]
    S["pottleV"] = [
        n("Mr Pottle is mending his fence. He looks up at Lee, and then away to the east, where a faint grey smudge hangs on the horizon."),
        say("pottle", "Hmm."),
        n("He goes indoors and comes back with a flask of soup, and puts it in Lee's hands, and goes back to his fence."),
    ]

    # ---------------- Greyford ----------------
    S["greyArrive"] = [
        mood("tension"),
        n("Halfway home, Kade leans over the side of the boat and points."),
        say("kade", "That's Greyford. It wasn't grey last week."),
        n("Down in a little valley, a whole village has gone the colour of ash: grey roofs, grey trees, grey washing on a grey line."),
        say(LEE, "Take us down."),
        goto(GV, 1, 7, "right"),
        sett(light="ash"),
        mood("dread"),
        stage("g32"),
        n("Nothing moves. The villagers sit on their doorsteps, grey as statues, staring at nothing."),
        say(LEE, "Colour isn't really in things. It's in the light they bounce back. If the light's been drained away, there's nothing left to bounce."),
        n("In the middle of the village, something stands in the well: a long grey needle, humming."),
    ]
    S["greyNeedle"] = [
        mood("menace"),
        iff({"stage": "g32", "not": "glNeedle"}, [
            n("Lee walks towards the needle. Things uncurl out of the shadows round the well: thornpups, grey all over, eyes dull. And an Armada trooper left on guard."),
            {"battle": "gl-greyford", "win": [
                mood("wonder"),
                n("Lee puts both hands on the cold grey needle. He doesn't push. He just points a steady Spark into it, the way he pointed the lamp."),
                sfx("crack"), sett(glNeedle=True), n("The needle cracks right down the middle."),
                sett(light="day"),  # the place gets its colour back on screen (exploreScene.ts), under the next line
                n("Colour comes seeping back into Greyford, slowly, like dawn: green into the grass, red into the roofs, blue into the washing."),
                n("People blink, and stretch, and look at each other. Somebody starts crying with relief. A dog barks."),
                n("By the well, the trooper dropped a satchel. Inside: a torn page in Nan's handwriting. And a crayon drawing of a golden cloud with a face."),
                mood("tension"), say(LEE, "Kade. This is Pip's. She drew Charlee like this at the docks."),
                say("kade", "She draws loads of those. It... must have blown here."),
                say(LEE, "All the way from Cloudspire?"),
                say("kade", "It's very windy up there."),
                sett(glJournalPage=True),
                n("But not everything has its colour back. By the swing, a little girl is still sitting, grey from head to toe."),
                mood(""),
            ]},
        ], [n("The broken needle lies in two pieces in the well. Someone has already planted a flower in the bucket.")]),
    ]
    S["hettyMum"] = [
        iff({"flag": "glNeedle"}, [
            mood("sad"),
            say("hettymum", "That's my Hetty. When the needle came, I started going grey. I could feel it, cold, from my toes up."),
            say("hettymum", "Hetty held both my hands and wouldn't let go. And the grey stopped. In me. But she..."),
            say(LEE, "She gave you her light."),
            say("hettymum", "Everyone else got theirs back when you broke the needle. Not her. She gave hers away. You can't drain back something that was given."),
            mood(""),
        ], [n("A woman stands frozen by her door, grey as a statue.")]),
    ]
    S["hetty"] = [
        iff({"flag": "glNeedle", "not": "glHettyDone"}, [
            mood("tender"),
            n("Hetty sits on the swing, not swinging. She doesn't look up."),
            say(LEE, "Hi. I'm Lee. That was brave, what you did for your mum."),
            n("Nothing. The swing creaks."),
            n("Lee remembers what Nan told him. A person can only give their light away. Nobody can take it."),
            choose("Lee could give Hetty some of his own light. What does he do?",
                   opt("Give her some of his light", [
                       n("Lee takes Hetty's cold grey hands, the way she held her mum's. He lets some of his light go. Not a burst. A gift."),
                       mood("wonder"), sett(glGaveHetty=True), n("The colour comes into Hetty like water into a sponge: rosy cheeks, a yellow dress, mud on her knees. She blinks."),
                       say("hetty", "Push me?"),
                       n("Lee pushes her, high, higher. Hetty shrieks with laughter. Her mum runs out of the house with her apron over her face."),
                       n("Lee feels cold for a moment, and a bit thin, like the end of a candle."),
                       n("Then Charlee leans against him, warm all down one side, and the cold goes away. On the way home, Charlee sleeps the whole trip."),
                   ]),
                   opt("Keep his light for the fight ahead", [
                       say(LEE, "Hetty, I need my light. There's a whole list of places they're going to drain next. But I'll find a way to get yours back. I promise."),
                       n("Hetty doesn't answer. The swing creaks. Her mum puts a blanket round her shoulders."),
                       n("Lee looks back at the swing all the way to the edge of the village."),
                       sett(glKeptLight=True),
                   ])),
            sett(glHettyDone=True),
            say("kade", "That page has little stars on it, like places on a map. And there's a whole room full of maps at the top of your tower."),
            stage("g33"),
            mood(""),
        ], [
            iff({"flag": "glGaveHetty"}, [say("hetty", "Higher! HIGHER!")],
                [iff({"flag": "glNeedle"}, [n("Hetty sits on the swing, grey and still.")], [n("A little girl sits on a swing, grey and still.")])]),
        ]),
    ]
    S["greyLeave"] = [
        iff({"stage": "g33"}, [
            fade("Back to the lighthouse."),
            goto(LH, 16, 15, "up"),
            say("nan", "A page from my journal? Show me. Then go and look in the map room. If they're following my old notes, I want to know where they're going."),
        ], [iff({"stage": [f"g{i}" for i in (*range(34, 70), *range(100, 111))], "flag": ["glNeedle", "hq.dock1"]}, [run("hqDockBack")],  # long since put right: he came by boat, so sail home
                [n("Not yet. Something's wrong with this village.")])]),
    ]

    # ---------------- Clanghammer ----------------
    S["toClang"] = [
        fade("Kade's sky-boat, down the mountain to Clanghammer."),
        sett(light="day"),
        goto(CH, 2, 11, "right"),
        mood("tension"),
        n("Clanghammer is a town built into a cliff: chimneys, pipes, ladders, and an enormous engine hall in the middle. It should be roaring. It's silent."),
        n("It's cold, too. Frost on the pipes. Children are wrapped in three coats each."),
        n("A broad woman in a leather apron strides up, carrying a spanner as long as Lee's leg."),
        say("snooze", "Forewoman Snooze. Don't laugh. I haven't slept a wink in forty years. Who are you, and can you fix an engine?"),
        say(LEE, "I'm Lee. And yes. Probably. What happened?"),
        say("snooze", "Grey ships came over yesterday. Tried to drill down to the hot spring under the engine. We drove them off, but they jammed the engine first. No engine, no heat, no gate. And the Armada's marching up the pass to finish the job."),
        say("snooze", "Engine hall's the big one. Mind the steps."),
    ]
    S["engine"] = [
        mood("mystery"),
        iff({"stage": "g34", "not": "glGears"}, [
            n("Inside, the great engine fills the hall: wheels taller than houses, pistons like tree trunks, all still."),
            n("A big gear wheel has been knocked off its axle. Beside it lie two spares: a small one with ten teeth, and a big one with forty."),
            say("snooze", "The small one goes on the motor. The big one turns the gate winch. Question is, which way round?"),
            choose("The small gear drives the big one. What happens?",
                   opt("The big gear turns 4 times slower, but 4 times stronger", [
                       say(LEE, "Ten teeth push forty teeth, so the big gear turns once for every four turns of the small one. Slower, but with four times the turning force. Perfect for a heavy gate."),
                   ]),
                   opt("The big gear turns 4 times faster", [
                       say(LEE, "Wait, no. The small gear has to go round four times to push all forty teeth past. So the big one turns four times slower. But four times stronger! Perfect for a heavy gate."),
                   ])),
            n("Lee and Snooze heave the gears onto their axles. They mesh with a satisfying clunk."),
            say("snooze", "Good. Now the boiler. They emptied it. Smashed the pump. There's meltwater in the pool by the south houses, if you've got a bucket and a strong back."),
            sett(glGears=True),
        ], [
            iff({"flag": "glWater", "not": "glEngine"}, [run("engineGo")], [
                iff({"not": "glEngine"}, [say("snooze", "Water first. The pool by the south houses. Buckets by the door.")],
                    [n("The great engine thunders away. Clanghammer is warm again.")]),
            ]),
        ]),
    ]
    S["fetchWater"] = [
        mood("heroic"),
        iff({"flag": "glGears", "not": "glWater"}, [
            n("Lee fills bucket after bucket from the icy pool and hauls them back up to the boiler. Charlee carries one in his mouth and only spills half."),
            say(LEE, "When water boils, it turns into about seventeen hundred times as much steam. That's what pushes the pistons. A bucket of water makes a whole room of steam."),
            sett(glWater=True),
            n("The boiler's full. Back to the engine hall."),
        ], [n("Cold, clear meltwater, straight off the mountain.")]),
    ]
    S["engineGo"] = [
        mood("mystery"),
        n("One thing left: the main valve is rusted shut. Snooze heaves on the little handle until her face goes purple. It doesn't budge."),
        choose("How does Lee shift the stuck valve?",
               opt("Slide a long pipe over the handle", [
                   say(LEE, "A lever! The longer the handle, the less force you need. Archimedes said: give me a place to stand, and I will move the Earth."),
               ]),
               opt("Pull harder, together", [
                   n("They pull together until their arms shake. Nothing. Lee looks at a long pipe on the floor."),
                   say(LEE, "Of course. A longer handle means less force. Archimedes said: give me a place to stand, and I will move the Earth."),
               ])),
        n("Lee slides the pipe over the handle and leans on the far end. The valve shrieks, and turns."),
        n("Lee holds a Spark under the boiler to get it started. Steam hisses. The pistons shudder, and push, and the great wheels begin to turn. BOOM-hiss, BOOM-hiss. Clanghammer roars back to life."),
        mood("triumph"), n("Warm air rushes through every pipe in town. Cheering echoes off the cliff."),
        sett(glEngine=True, glCapBrass=True),
        say("snooze", "Hah! Now we can shut the gate. Just in time, too. Look."),
        mood("menace"), n("Down the pass, a long grey column is marching up the road."),
        run("passPrep"),
    ]
    S["passPrep"] = [
        mood("armada"),
        say("snooze", "Four companies, maybe five. I've got my riveters, the pipe gang and every kid who can throw a rivet. And you."),
        n("Lee pats his pocket. Jude's crayon map crackles inside. SECRET WAY IN."),
        choose("An Armada scout is creeping round the rocks below the wall. Lee has an idea.",
               opt("Let the scout 'steal' Jude's map", [
                   n("Lee leaves Jude's map on the wall, weighed down with a stone, and walks away whistling. The scout snatches it and scurries off."),
                   say(LEE, "SECRET WAY IN. It doesn't point anywhere. Let's see where they go."),
                   sett(glCrayonTrick=True),
               ]),
               opt("Keep Jude's map safe", [
                   say(LEE, "No. I promised Jude I'd keep it safe."),
                   n("He buttons it into his top pocket, next to Orla's note."),
               ])),
        {"army": "gl-pass", "win": [run("passWon")], "lose": [
            n("The riveters drag the gate shut just in time. Everyone's bruised and puffing, but nobody's badly hurt."),
            say("snooze", "They'll come again. Catch your breath, then talk to me when you're ready."),
        ]},
    ]
    S["passWon"] = [
        mood("triumph"),
        iff({"flag": "glCrayonTrick"}, [
            n("Afterwards, a riveter comes up from the gully, grinning."),
            say("riveter", "Their whole flanking column went the wrong way! Followed a crayon map into the slag pits. They're still trying to climb out."),
            n("Lee laughs so hard he has to sit down. Jude is never, ever going to believe this."),
        ]),
        n("The Armada limps back down the pass. Clanghammer's gate holds, and its engine roars."),
        say("snooze", "Lee. You fixed my engine and saved my town. Nan Tilly's lighthouse needs a quartermaster? Someone to keep the stores, feed everyone and make sure nobody runs out of bolts?"),
        say(LEE, "It does."),
        say("snooze", "Then I'm your woman. I'll bring the riveters. And a lot of bolts."),
        chair("snooze"),
        toast("Forewoman Snooze takes the quartermaster's chair."),
        stage("g35"),
        mood(""),
    ]
    # yes or no; ch.settled (finished, or turned down for now) is what her next job waits for, so she never hands out two at once
    coldAsk = [choose("Go and see why the Old Workings are cold?", opt("I'll go", [say("snooze", "Good. Take a scarf."), sett(**{"quest.chcold.1": True}), toast("New in Favours: find out why the Old Workings are still cold.")]),
                      opt("Not just now", [say("snooze", "Fair enough. They've got blankets. Ask me again when you've got a minute."), sett(**{"ch.settled": True})]))]
    S["snoozeTalk"] = [
        iff({"stage": "g34", "flag": "glEngine"}, [say("snooze", "Ready to try them again?"), run("passPrep")], [
            iff({"stage": "g34"}, [say("snooze", "Engine hall. Gears, water, valve. Go!")],
                [iff({"flag": "ch.warm", "not": "ch.thanked"}, [  # Clanghammer's part of the thread (docs/threads/clanghammer.md): she sends him below, if he hasn't been already
                    say("snooze", "I've had a letter from the Old Workings. The heat's come back on! They say it was one shut valve, and a boy with a dog."),
                    say("snooze", "We were so busy on the gate that nobody went down to tell them. I walked past the top of that stair twice, Lee, and I didn't go down. You did."),
                    say("snooze", "It just says WARM, and it's got forty names on it. I'm keeping it with the good bolts."), sett(**{"ch.thanked": True, "ch.sent": True, "ch.settled": True, "quest.chcold.end": True})],
                  [iff({"not": "ch.warm"}, [iff({"not": "ch.sent"}, [
                      say("snooze", "Lee. It's been bothering me all night. Well, everything does. The engine's running, but I've had a letter from the folk down in the Old Workings. They're STILL cold."),
                      say("snooze", "They don't know why it stopped. They don't know it's mended. We were so busy on the gate that nobody went down to tell them."),
                      say("snooze", "Would you go? In Clanghammer, go through the gap in the rocks on the right, into the Hammer Yards, then the stair at the bottom. And see why the heat's not getting there."), sett(**{"ch.sent": True}), *coldAsk],
                    [iff({"flag": "quest.chcold.1"}, [say("snooze", "The Old Workings are still cold, Lee. In Clanghammer, go through the gap in the rocks on the right, into the Hammer Yards, then the stair at the bottom. Somebody down there will know why.")],
                      [say("snooze", "The Old Workings are still cold, Lee. Have you got time for them now?"), *coldAsk])])],
                  [say("snooze", "Stores are full, bolts are counted, kettle's hot. I'll never sleep, so I might as well be useful.")])])]),
        ]),
    ]
    S["clangLeave"] = [
        iff({"stage": ["g35", "g36"]}, [fade("Back to the lighthouse."), goto(LH, 16, 15, "up")],
            [n("Kade's boat is tied up here. Not until Clanghammer's safe.")]),
    ]

    # ---------------- Captain Ami ----------------
    S["fog"] = [
        sett(light="fog"),
        mood("ami"),
        n("Fog rolls in round the headland, thick and white. Somewhere out in it, a ship's bell is clanging. Clang. Clang. Then a voice, very cross."),
        say("marisol", "Oi! G'day? Is that a lighthouse? Why's it so fuzzy?"),
        say(LEE, "Hello! You're near the cliffs! Steer north!"),
        say("marisol", "Too right I'd LOVE to steer north! My compass went over the side in a squall! Which way IS north?"),
        mood("mystery"), n("Lee looks around. A sewing needle in Nan's mending basket. A fridge magnet shaped like a teapot. A cork. A bowl of water."),
        say(LEE, "If you stroke a needle with a magnet, the same way, lots of times, the needle becomes a tiny magnet. Float it on a cork, and it turns until it lines up with the Earth's magnetism. North and south."),
        n("The needle spins on its cork, wobbles, and settles."),
        n("Pinned to the wall is one of Nan's old sea charts. In the corner it says: VARIATION 11 DEGREES EAST."),
        choose("The chart's drawn to true north. The needle points to magnetic north. How should Lee steer her?",
               opt("Allow for the variation", [
                   say(LEE, "Magnetic north isn't at the top of the world. Here, the needle points eleven degrees east of true north. Variation east, magnetic least: take eleven off the chart's heading, and that's what we steer by the needle."),
               ]),
               opt("Straight by the needle", [
                   n("Lee calls out the needle's heading. The bell gets closer, and then there's a horrible scraping noise."),
                   say("marisol", "Crikey! CLIFFS! Those are CLIFFS!"),
                   say(LEE, "The variation! Magnetic north isn't true north. Here it's eleven degrees east. Variation east, magnetic least: take eleven off!"),
               ])),
        say(LEE, "Left a bit! Bit more! Now straight!"),
        n("Out of the fog glides a ship, tall and blue, with great patched sails. It slides up to the jetty as neatly as a cat onto a cushion."),
        sett(light="day"),
        n("A woman in a long blue coat jumps down. She has a telescope on her belt and three maps sticking out of every pocket."),
        say("marisol", "G'day. Captain Ami. Finest navigator in Haloria, fair dinkum."),
        say("kade", "Finest navigator? You were lost in the fog!"),
        say("marisol", "Lost my compass, my map and my ship twice. Never my nerve."),
        say("marisol", "And you, young inventor, just steered me through fog with a sewing needle and a teapot magnet. Too easy! I've been after a crew worth sailing for. What is this place?"),
        say(LEE, "The Lantern Council. We need a strategist. Someone who can read maps and plan ahead."),
        say("marisol", "Plan ahead? I never know where I am, mate. But I always know where I'm going. That's what a strategist is. I'm in."),
        chair("marisol"),
        toast("Captain Ami takes the strategist's chair."),
        say("nan", "Council's gathering, Lee. Top of the tower. Bring everyone."),
        stage("g36"),
        mood(""),
    ]

    # ---------------- Brakk's three trials ----------------
    S["brakkTrials"] = [
            say("brakk", "Three trials. Beat me in two and I'm yours."),
            n("Trial one: arm-wrestling. Lee puts his elbow on the barrel. Brakk puts his elbow on the barrel. There is a short, sad thump."),
            say("brakk", "One to me. Trial two: move that boulder off the path. I can do it. Can you?"),
            choose("The boulder's twice Lee's size. What does he do?",
                   opt("A long plank over a small rock", [
                       n("Lee wedges a long plank under the boulder, over a small rock, and hangs off the far end."),
                   ]),
                   opt("Push it with his shoulder", [
                       n("Lee pushes until his trainers skid. Nothing. He looks at a long plank lying in the grass."),
                   ])),
            say(LEE, "A lever. The little rock's the pivot. The further from it I push, the less force I need. It worked on Snooze's valve, and it'll work on this."),
            n("The boulder rolls over with a thud. Brakk scratches his head."),
            say("brakk", "One each. Trial three: tug of war. Just you and me. Here's the rope."),
            choose("Brakk is three times Lee's weight. How does Lee win a tug of war?",
                   opt("Rig the rope through pulleys", [
                       n("Lee runs the rope round two old pulley blocks from the jetty, back and forth, so four lengths of rope run between them."),
                   ]),
                   opt("Dig his heels in and hope", [
                       n("Brakk tugs once, gently. Lee flies across the grass on his tummy. Spitting out grass, he spots two old pulley blocks by the jetty."),
                       n("He runs the rope round them, back and forth, so four lengths of rope run between them."),
                   ])),
            say(LEE, "A block and tackle. Four ropes share the load, so I only need to pull with about a quarter of the force. I just have to pull four times as far."),
            n("Brakk heaves. Lee pulls, and pulls, and pulls, a very long way. And Brakk, very slowly and very surprised, slides across the line."),
            n("He sits down in the grass and laughs his huge rumbly laugh."),
            say("brakk", "Two to one. Science beats muscles. Don't tell Midge."),
            say("brakk", "Guard captain, then. Anyone who wants to hurt the people in this lighthouse goes through me first."),
            chair("brakk"),
            toast("Brakk takes the guard captain's chair."),
            mood(""),
    ]
    # fair at the Clash, or a trick there and a fair fight in Emberglen (glBrakkSoft): either way he'll come
    S["brakkLH"] = [
        iff({"flag": "chair.brakk"}, [say("brakk", "Nobody gets past me. Nobody. Unless they've got pulleys.")], [
            iff({"flag": "glBrakkFair"}, [
                mood("hope"),
                say("brakk", "Lightbulb! I hear you need a guard captain. You beat me fair at the Clash. But the champion of Cloudspire doesn't follow just anybody."),
                run("brakkTrials"),
            ], [iff({"flag": "glBrakkSoft"}, [
                mood("hope"),
                say("brakk", "Lightbulb. I hear you need a guard captain. You tricked me at the Clash. But you beat me fair at the spring. And I gave you a bun, so that's that."),
                say("brakk", "I'm still the champion of Cloudspire, though. I don't follow just anybody."),
                run("brakkTrials"),
            ], [
                say("brakk", "You tricked me at the Clash, lightbulb. With a rope. In front of everyone."),
                n("He folds his arms and looks out at the sea."),
                say("brakk", "I'm not working for someone who wins like that. Not yet, anyway."),
            ])]),
        ]),
    ]

    # ---------------- the first council ----------------
    S["council"] = [
        iff({"stage": "g36"}, [
            mood("hope"),
            n("For the first time in a hundred years, people sit round the Lantern Council's table."),
            say("nan", "Keeper's chair: me."),
            iff({"flag": "chair.snooze"}, [say("snooze", "Quartermaster. Forewoman Snooze. I've already counted the spoons.")]),
            iff({"flag": "chair.marisol"}, [say("marisol", "Strategist. Captain Ami. I've already lost the spoons. She'll be right.")]),
            iff({"flag": "chair.brakk"}, [say("brakk", "Guard captain. Brakk. Nobody touches the spoons.")]),
            iff({"flag": "chair.mayor"}, [say("mayor", "HERALD!"), n("Everyone jumps. The mayor puts his trumpet away, pleased.")]),
            n("The empty chairs wait. Spymaster. Healer. Someday."),
            say("nan", "Lee. Show them the page."),
            n("Lee spreads Nan's torn journal page on the table."),
            say(LEE, "The Armada's going down Nan's old list of Lightwells. Greyford. Clanghammer. And next..."),
            say("marisol", "Tidewhistle. The town on the shell. Down south, out among the islands. Three days' sail, give or take."),
            iff({"flag": "glClue"}, [
                n("Lee takes out the scrap of map he tore from Skarra at the Clash. A coastline, and a ring drawn round a town on a shell."),
                say(LEE, "Skarra had it circled. That's where she's going."),
            ]),
            say("nan", "Then that's where we're going too. Can your ship take us, Captain?"),
            say("marisol", "My ship can take you anywhere, mate. Finding her again after is the tricky bit."),
            n("Everyone laughs."),
            say(LEE, "We sail in the morning."),
            stage("g39"),
            run("toTidewhistle"),
        ]),
    ]

    S["bench"] = [
        n("A workbench full of spare mirrors and beam splitters from the lamp."),
        n("There's a card propped against them, in Nan's handwriting: \"LIGHTKEEPER'S PRACTICE. IT'S HARDER THAN IT LOOKS.\""),
        say(LEE, "Light bounces off a mirror at the same angle it hits it. I can steer it anywhere with enough of these."),
        choose("Play with the mirrors?",
               opt("Play Light Bender", [{"minigame": "light"}]),
               opt("Not now", [])),
    ]
    S["curvedwall"] = [
        n("The lamp throws big shadows of the clutter onto the curved white wall. Somebody has pencilled scores in the corner. Nan's is the highest."),
        say(LEE, "Like Nan's story about Plato's cave. People who only ever saw shadows, and thought the shadows were the real things."),
        say(LEE, "Bet I can tell what something is just from its shadow."),
        choose("Guess shapes from their shadows?",
               opt("Play Shadow Cave", [{"minigame": "cave"}]),
               opt("Not now", [])),
    ]

    # ---------------- who stands where ----------------
    LATE = ["g31", "g32", "g33", "g34", "g35", "g36"]
    CALM = [f"g{i}" for i in [*range(30, 71), *range(100, 111)]]  # not in the raid or on the grey morning after it (Parts 7 and 8): no jokes or errands there, and the lamp is out
    actors.extend([
        actor("lamp", LAMP, 8, 1, "glint", [run("lamp")], {"stage": CALM}, "The great lamp"),
        actor("lamp-bench", LAMP, 2, 4, "glint", [run("bench")], None, "Mirrors on the bench"),
        actor("lamp-wall", LAMP, 10, 5, "glint", [run("curvedwall")], None, "The curved wall"),
        actor("nan-lh", LH, 10, 7, "nan", [run("nanLH")], {"stage": ["g30"] + LATE}),
        actor("kade-boat", LH, 17, 19, "kade", [run("boat")], {"stage": ["g30", "g31", "g33", "g34", "g35", "g36"]}),
        actor("mayor-lh", LH, 14, 8, "mayor", [say("mayor", "ANNOUNCING... the weather! It's nice!")], {"stage": CALM, "flag": "chair.mayor"}),
        actor("snooze-lh", LH, 19, 7, "snooze", [run("snoozeTalk")], {"stage": CALM, "flag": "chair.snooze"}),
        actor("marisol-lh", LH, 14, 19, "marisol", [say("marisol", "The sea's that way, mate. Probably.")], {"stage": CALM, "flag": "chair.marisol"}),
        actor("brakk-lh", LH, 21, 9, "brakk", [run("brakkLH")], {"stage": ["g35", "g36", "g60"]}),
        # home
        actor("mum-v", PB, 13, 12, "mum", [say("mum", "Eat something green. I'll know if you don't.")], {"stage": "g31"}),
        actor("dad-v", PB, 19, 12, "dad", [say("dad", "Any giant eggs up there? Asking for a friend. The friend is me.")], {"stage": "g31"}),
        actor("jude-v", PB, 15, 13, "jude", [say("jude", "I say, Lee! The sparkly light! On my head, pronto!"), n("Lee makes a tiny Spark hop onto Jude's hair. Jude whoops like a lord at a fireworks display."), run("bsJude")], {"stage": "g31"}),
        actor("loughlan-v", PB, 14, 13, "loughlan", [n("Loughlan is wearing Granny's woolly hat. Nobody knows how he got it. Granny hasn't noticed.")], {"stage": "g31"}),
        actor("grandad-v", PB, 12, 14, "grandad", [say("grandad", "Lee! That's my cap you've got. Suits you better than it ever suited me."), say("grandad", "Did I tell you about the fourteenth hole?")], {"stage": "g31"}),
        actor("granny-v", PB, 13, 14, "granny", [say("granny", "Has he told you about the hole in one? Course he has."), n("Granny laughs so loud a pigeon falls off the roof.")], {"stage": "g31"}),
        actor("mayor-v", PB, 17, 10, "mayor", [run("mayorHerald")], {"stage": "g31"}),
        actor("pottle-v", PB, 25, 9, "pottle", [run("pottleV")], {"stage": "g31"}),
        # Greyford
        actor("hetty", GV, 14, 12, "hetty", [run("hetty")], {"stage": ["g32", "g33"]}),
        actor("hettymum", GV, 12, 11, "hettymum", [run("hettyMum")], {"stage": ["g32", "g33"]}),
        actor("grey1", GV, 7, 8, "baker", [iff({"flag": "glNeedle"}, [say("greyfolk", "Was I asleep? I feel like I've been asleep for a week.")], [n("A villager sits grey and still, staring at nothing.")])], {"stage": ["g32", "g33"]}, "A villager"),
        actor("grey2", GV, 18, 6, "fisher", [iff({"flag": "glNeedle"}, [say("greyfolk", "My washing's blue again! I'd forgotten it was blue!")], [n("A villager stands grey and still by her washing line.")])], {"stage": ["g32", "g33"]}, "A villager"),
        actor("kade-gv", GV, 2, 9, "kade", [say("kade", "I'll mind the boat.")], {"stage": ["g32", "g33"]}),
        # Clanghammer
        actor("snooze", CH, 14, 9, "snooze", [run("snoozeTalk")], {"stage": ["g34", "g35", "g36"], "not": "chair.snooze"}),
        actor("riveter1", CH, 6, 12, "riveter", [say("riveter", "Engine's the heart of the town. No engine, no nothing.")], {"stage": ["g34", "g35", "g36"]}),
        actor("riveter2", CH, 22, 14, "riveter", [say("riveter", "Forewoman Snooze? Forty years and never a nap. We think she sleeps standing up, like a horse.")], {"stage": ["g34", "g35", "g36"]}),
    ])
    steps.extend([
        {"map": LH, "at": [6, 6], "do": [goto(LAMP, 6, 8, "up")]},
        {"map": LAMP, "at": [6, 9], "do": [goto(LH, 6, 7, "down")]},
        {"map": LH, "at": [13, 5], "do": [n("Nan's cottage. It smells of toast and old books. Her kettle is already on.")]},
        {"map": LH, "at": [29, 10], "do": [iff({"stage": "g80"}, [run("roadStart")], [n("The bridge back to Cloudspire town is down for mending after the raid.")])]},
        {"map": PB, "at": [31, 12], "when": {"stage": "g31"}, "do": [run("homeLeave")]},
        {"map": GV, "at": [0, 7], "do": [run("greyLeave")]},
        {"map": GV, "at": [23, 8], "do": [run("greyLeave")]},
        {"map": CH, "at": [15, 7], "do": [run("engine")]},
        {"map": CH, "at": [16, 7], "do": [run("engine")]},
        {"map": CH, "at": [0, 11], "do": [run("clangLeave")]},
        {"map": CH, "at": [31, 11], "do": [iff({"stage": ["g108", "g109", "g110"]}, [n("The road down the pass. Somebody has swept it, and put out two flower pots.")], [n("The road down the pass. Armada country. Not that way.")])]},
        {"map": CH, "at": [5, 17], "do": [iff({"flag": "glEngine"}, [n("A riveter's cottage. The windows are wide open, and a family is dancing round a stove that nobody needs to light.")], [n("A riveter's cottage. Through the window, a family is huddled round a stove.")])]},
        {"map": CH, "at": [25, 17], "do": [n("Locked. A sign says: GONE TO FIX THINGS.")]},
    ])
    G["looks"].extend([
        {"map": LAMP, "tile": "shelf", "do": [run("mapRoom")]},
        {"map": LAMP, "tile": "well", "do": [run("islandMaker")]},
        {"map": LH, "tile": "crate", "do": [n("A square of ground marked out with string. Nan's sign says: FOR THE COUNCIL. Each new council member sets up something here: stores, a sick bay, a spy board, a notice board and a training ring. Walk up to the glints to use them.")]},
        {"map": GV, "tile": "well", "do": [run("greyNeedle")]},
        {"map": CH, "tile": "water", "do": [run("fetchWater")]},
        {"map": CH, "tile": "stall", "do": [n("Racks of bolts, nuts and springs, sorted by size. Somebody here really loves sorting.")]},
    ])
    zones.extend([
        {"map": LH, "area": [15, 16, 17, 18], "when": {"stage": "g35"}, "do": [run("fog")]},
        {"map": LAMP, "area": [4, 2, 8, 6], "when": {"stage": "g36"}, "do": [run("council")]},
    ])

    # ---------------- the council's plots on the headland (audit 13: the HQ never grew) ----------------
    # Each plot opens when its council member takes a chair: stores, sick bay, spy board, notice board, training ring.
    HQ = [f"g{i}" for i in list(range(30, 70)) + list(range(100, 111))]  # not during the raid (Part 7) or while Lee is away east (Parts 8-9)
    PART_NEWS = [
        (3, "News from the herald: Clanghammer's great engine has stopped, and the council still has empty chairs. Find people worth having."),
        (4, "News from the herald: Tidewhistle's tide bell has gone silent. Captain Ami's ship can take Lee there."),
        (5, "News from the herald: Emberglen's hot springs have gone cold. Something is wrong under the volcano."),
        (6, "News from the herald: Sunmarch's water has stopped, and the pass to Frostmoor is snowed in. Warm hats needed!"),
        (8, "News from the herald: the road east leads to the Grey Wall. Nobody has ever come back through it."),
        (9, "News from the herald: the Gloam. Grey everywhere. Umbrax's keep is in the middle of it."),
        (10, "News from the herald: Umbrax has fled to the Grey Spire. The whole council is ready."),
    ]
    news = [say("mayor", "Hear ye, hear ye! I've put up a notice board. It's mostly notices about the notice board.")]
    for part, line in PART_NEWS:
        news.append(iff({"stage": ["g34"] if part == 3 else [f"g{part}{i}" for i in range(8 if part == 10 else 10)]}, [n(line)]))
    news.append(iff({"stage": ["g30", "g31", "g32", "g33", "g35", "g36"]}, [n("News from the herald: the lighthouse is lit, and the council still has empty chairs. Find people worth having.")]))  # not a word about Clanghammer before Lee has read the list (g33), nor once its engine runs
    news.append(iff({"stage": ["g108", "g109", "g110"]}, [n("News from the herald: Haloria is safe. Loughlan has been seen wearing a hat that belongs to the Mayor. The Mayor would like it back.")]))
    S["hqNews"] = news
    S["hqSpy"] = [
        say("clatter", "Spymaster's board. Everything I've learned about how foes react. Jingle jingle."),
        n("Wet, then Charged: Shock Chain, through every wet foe. Fizzy, then Hot: Pop! The whole row."),
        n("Wet, then Cold (Frost spray): Flash Freeze, it loses its move. Hot then Cold, or Cold then Hot: Thermal Crack, it takes half as much again."),
        n("Glue a foe (Sticky), then launch it, or launch it then glue it: Sticky Slam, it lands stuck fast and loses its move. Wobbly, then a shove: Domino, into the foe behind."),
        n("Dazzled, then more light: Rainbow Glare. Charged, then a blast of the Light: Overcharge."),
    ]
    S["hqStores"] = [say("snooze", "Quartermaster's stores. Salves, spare parts and wrench work. Everything counted twice."), {"shop": "gl-hq"}]
    S["hqSick"] = [say("tansy", "Sick bay! Lie down. Don't argue. Doctor's orders."), {"heal": True}, n("Dr Panic patches everyone up. Lee and Charlee are back to full health.")]
    S["hqRing"] = [
        say("brakk", "Training ring. Want a practice round? No hard feelings either way."),
        choose("Spar with Brakk?",
               opt("Yes, spar!", [iff({"stage": [f"g{i}" for i in list(range(60, 70)) + list(range(100, 111))]}, [{"battle": "gl-spar6"}], [iff({"stage": [f"g{i}" for i in range(40, 60)]}, [{"battle": "gl-spar"}], [{"battle": "gl-spar3"}])]),
                                   say("brakk", "Good round. Come back any time.")]),
               opt("Not now", [say("brakk", "Ring's here when you want it.")])),
    ]
    PLOTS = [("stores", 9, 13, 8, 13, "snooze", "hqStores", "The stores"),
             ("sick", 19, 6, 18, 6, "panic", "hqSick", "The sick bay"),
             ("spy", 23, 6, 23, 7, "clatter", "hqSpy", "The spy board"),
             ("news", 20, 13, 20, 12, "mayor", "hqNews", "The notice board"),
             ("ring", 24, 13, 24, 12, "brakk", "hqRing", "The training ring")]
    for pid, px, py, ax, ay, who, script, label in PLOTS:
        a = actor(f"hq-{pid}", LH, ax, ay, "glint", [run(script)], {"stage": HQ, "flag": f"chair.{who}"}, label)  # a glinting marker, so the council members aren't in two places at once
        if pid == "stores": a["trader"] = True
        actors.append(a)

    # ---------------- battles ----------------
    LEE_U2, CHARLEE_U, battles = G["LEE_U2"], G["CHARLEE_U"], G["battles"]
    lee4 = dict(LEE_U2, skills=LEE_U2["skills"][:-1] + ["gl.frost", LEE_U2["skills"][-1]])
    lee6 = dict(lee4, skills=lee4["skills"][:-1] + ["gl.glue", lee4["skills"][-1]])
    for bid, kit in (("gl-spar3", LEE_U2), ("gl-spar", lee4), ("gl-spar6", lee6)):
        battles[bid] = {"id": bid, "name": "Training ring: Brakk", "backdrop": "meadow",
                        "intro": ["A practice round with Brakk. His guard is a shield: break it with a reaction.", "Choose Run any time to stop."], "practice": True,
                        "won": "Brakk taps out", "lost": "Brakk wins this round",
                        "units": [kit, CHARLEE_U, unit("brakk", "Brakk", "brakk", "foe", "front", [180, 104], ["baton"], cast="brakk", hp=110, level=12, shield=True)]}
    battles["gl-greyford"] = {
        "id": "gl-greyford", "name": "The grey needle", "backdrop": "meadow",
        "intro": ["Drained thornpups and a trooper guard the needle."],
        "won": "The needle is yours", "lost": "Driven out of Greyford",
        "units": [LEE_U2, CHARLEE_U,
                  unit("gp1", "Grey thornpup", "gl-thornpup:#8a8a8a", "foe", "front", [168, 100], ["nip"], hp=26, kith=True, level=4),
                  unit("gp2", "Grey thornpup", "gl-thornpup:#9a9a9a", "foe", "front", [192, 120], ["nip"], hp=26, kith=True, level=4),
                  unit("gt", "Needle guard", "scout", "foe", "back", [222, 102], ["baton", "gl.drain"], cast="warden", hp=40, level=5, shield=True)],
    }
