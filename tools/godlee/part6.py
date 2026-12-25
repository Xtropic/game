"""God Lee, Part 6 "Sunmarch and Frostmoor": a solar still to earn a place on the caravan, Sunmarch's dry qanat and its
grey needle, the night crossing (the North Star, a mirage, a desert of rock and gravel), the snowed pass, Frostmoor's
lost sled-hounds (every ger door faces south), the ice gorge where Lee's light breaks loose and hurts Kade and Charlee,
Charlee's pale muzzle, and Nan's sealing bracelet. Called from part1.py with its globals. Facts must be true.
Nothing explains what comes later."""


def add(G):
    say, n, stage, run, fade, goto, sett, toast, mood, iff, opt, choose, sfx = (G[k] for k in (
        "say", "n", "stage", "run", "fade", "goto", "sett", "toast", "mood", "iff", "opt", "choose", "sfx"))
    actor, unit = G["actor"], G["unit"]
    S, actors, steps, zones, objectives, goals, cast = (G[k] for k in ("S", "actors", "steps", "zones", "objectives", "goals", "cast"))
    LEE = G["LEE"]
    SM, QN, FM, IG, LH = "gl-sunmarch", "gl-qanat", "gl-frostmoor", "gl-icegorge", "gl-lighthouse"
    SUN = ["g61", "g62"]

    cast.update({"azar": "Speedy Azar", "grit": "Corporal Grit", "oyun": "Grandmother Oyun", "aslak": "Aslak",
                 "sunny": "Sergeant Sunny", "sunfolk": "A Sunmarcher", "frostfolk": "A herder"})

    objectives.update({
        "g60?glStill": "Water still made. Off to Speedy Azar's caravan: go down to the jetty.",
        "g60": "Build a water still at Lee's workshop crate, then go down to the jetty for Speedy Azar's caravan.",
        "g61": "Sunmarch's well is dry. Go down the qanat (south of the square).",
        "g62": "Water's back. Tell Speedy Azar at the caravanserai (north).",
        "g64?glOyun": "Which way did the hounds go? Look closely at the gers: something about their doors is odd.",
        "g64": "The sled-hounds are lost. Ask Grandmother Oyun (the fire), then find which way they went.",
        "g65": "Follow Charlee's nose east, to the ice gorge.",
        "g67": "Back at camp. Talk to Kade.",
        "g69": "",
    })
    goals.update({
        "g60": {LH + "?!glStill": [9, 12], LH: [16, 17]},
        "g61": {SM: [15, 17], QN: [12, 3]},
        "g62": {SM: [15, 7]},
        "g64": {FM + "?glOyun": [19, 5], FM: [16, 8]},
        "g65": {FM: [30, 12], IG: [11, 6]},
        "g67": {FM: [9, 13]},
    })

    # ---------------- the lighthouse: Clatter's report and a water still ----------------
    S["toSunmarch"] = [
        mood("home"),
        fade("A week later."),
        sett(light="day"),
        goto(LH, 12, 10, "up"),
        stage("g60"),
        iff({"flag": "chair.clatter"}, [
            say("clatter", "Spymaster's report. Grey ships over Sunmarch, east of Emberglen. Its wells are failing. And north of that, in Frostmoor, the herders' sled-hounds have all gone missing in one night."),
        ], [
            say("marisol", "News from out east, mate. Grey ships over Sunmarch: its wells are drying up. And up in Frostmoor, every sled-hound went missing in one night."),
        ]),
        say("nan", "The old water. And the moor. That's the bottom of the page, Lee. That's all of it."),
        say("nan", "The eastern road. Sunmarch first, then over the pass to Frostmoor. The caravans cross the desert from Emberglen's far side."),
        say("kade", "I'd fly you there. But it's all grey ships, out east. They own the sky."),
        say("marisol", "Speedy Azar's caravan heads off tomorrow arvo. But he won't take anyone who can't make their own water. Desert rule."),
        mood("mystery"), n("Nan presses a small wooden box into Lee's hands. It's tied shut with string."),
        say("nan", "For the road. Don't open it unless you're frightened. Of yourself, I mean. You'll know."),
        say(LEE, "...Okay. That's not ominous at all."),
    ]
    S["still"] = [
        mood("mystery"),
        iff({"stage": "g60", "not": "glStill"}, [
            n("Lee empties his workshop crate: a bowl, a cup, a clear sheet of glass-thin oilcloth, a pebble."),
            choose("How does a water still make clean water?",
                   opt("The sun turns water to vapour; it drips off the cool sheet", [
                       say(LEE, "Sunshine goes through the clear sheet and warms the wet stuff underneath. Water evaporates and leaves the salt and dirt behind. The vapour hits the cooler sheet, turns back into drops, runs down to the pebble, and drips in the cup."),
                   ]),
                   opt("The sheet filters the dirt out", [
                       say(LEE, "Not a filter. Sunshine warms the water under the sheet so it evaporates. Salt and dirt get left behind. The vapour turns back into drops on the cooler sheet and drips into the cup. Clean water."),
                   ])),
            n("Lee fills the bowl with seawater and sets it in the sun. An hour later there's a puddle in the cup. He tastes it."),
            mood("funny"), say(LEE, "Not salty! It works!"),
            say("kade", "That's about four sips."),
            say(LEE, "Four sips more than nothing."),
            sett(glStill=True),
            toast("Water still made."),
        ], [n("Lee's solar still, ticking in the sun.")]),
    ]
    S["caravan"] = [
        iff({"flag": "glStill"}, [
            fade("Across the sea, through Emberglen, and out the far side, to where the green stops."),
            goto(SM, 2, 10, "right"),
            stage("g61"),
            mood("tension"),
            n("Sunmarch rises out of the desert: houses of sun-baked mud, domes, and tall square towers with slits at the top. Palm trees. A market of carpets in every colour."),
            n("And in the middle of the square, a deep stone well, with a crowd round it holding empty jugs."),
            sett(**{"azar.meets": True}), n("A thin old man in an indigo robe strolls over, very, very slowly."),
            say("azar", "Speedy Azar. Fastest caravan in Sunmarch. We leave when the camels say so. You brought a water still? Show me."),
            n("Lee shows him. He sniffs the cup, sips, and nods once."),
            say("azar", "Good. Because there's no water here to give you. The well's dry. It's fed by a qanat, an underground channel from the mountains, older than anyone remembers. A grey ship sat over the mountain end of it for a week. Then the water stopped."),
            say(LEE, "Then I'll go down and look."),
            say("azar", "The shaft's south of the square. Mind your head."),
            fade("Azar strolls back to the camels. It takes a while."), sett(**{"azar.meets": False}),
            mood(""),
        ], [n("Desert rule: no water still, no caravan.")]),
    ]

    # ---------------- the qanat ----------------
    S["qanatIn"] = [
        iff({"stage": SUN}, [goto(QN, 1, 3, "right")], [n("The qanat shaft. Cool air breathes out of it.")]),
    ]
    S["qanat"] = [
        iff({"stage": "g61"}, [
            mood("armada"),
            n("The qanat tunnel runs on and on, sloping very gently uphill towards the mountains. Every so often, a shaft of daylight drops from far above."),
            say(LEE, "It slopes downhill all the way to town, so the water runs on its own. No pumps. People were digging these thousands of years ago."),
            n("At the far end, where the water should come in, a grey needle has been driven into the rock. The channel below it is bone dry. Three troopers in grey are sitting round it, playing cards."),
            say("grit", "Corporal Grit. Water collection. Nobody's supposed to come down here. How did you even find it?"),
            say(LEE, "I followed the tunnel. That's what tunnels are for."),
            n("Lee unscrews a jar of acacia gum he bought in the market. Desert traders have used it as glue for thousands of years."),
            say(LEE, "Glue blob. Glue one of them, then knock it into the air. It'll come down stuck fast."),
            sett(**{"knows.gl.glue": True}), toast("New gadget: Glue blob. Glue a foe, then launch it with a Gadget uppercut! Menu > Moves takes it into a fight."),
            {"battle": "gl-qanat", "win": [run("qanatWon")]},
        ]),
    ]
    S["qanatWon"] = [
        mood("triumph"),
        n("Lee wrenches the needle out of the rock. For a moment, nothing. Then a gurgle. Then cold, clear water comes chuckling down the channel, past his boots, towards the town."),
        fade("Up in the square."),
        goto(SM, 15, 11, "up"),
        n("The well fills. People shout and laugh and splash each other. A little girl pours a whole jug over her own head."),
        say("sunfolk", "Water! Look! WATER!"),
        sett(glQanat=True), toast("All over Sunmarch, the fountains start to sing."),
        stage("g62"),
    ]
    S["azarGo"] = [
        mood("wonder"),
        iff({"stage": "g62"}, [
            iff({"flag": "sunmarch.done"}, [say("azar", "Every jar full, and old Behrooz down off his wall! I've been trying to get him down since the ships came. Now, then.")],
                [say("azar", "The water's back. But the jars are still empty, all over the city. Everyone's afraid the grey ships will take it again. And the old water-master won't believe a word of it."),
                 say("azar", "If you've got time, find Pouri, in the Grand Bazaar. Through the south-east arch. If you haven't, the city will still be here.")]),
            say("azar", "You fixed the qanat. So you can ride with me. Over the desert tonight, to the foot of the Frostmoor pass by noon."),
            choose("Ride with Azar?", opt("Ride tonight", [say("azar", "We travel at night. Cooler. And the stars show the way."), run("crossing")]),
                   opt("Not yet", [say("azar", "Good. The camels haven't finished arguing.")])),
        ], [iff({"stage": "g61"}, [say("azar", "The well first. Then we talk.")], [say("azar", "We leave when the camels say so.")])]),
    ]

    # ---------------- the night crossing ----------------
    S["crossing"] = [
        fade("Night. The crossing."),
        sett(light="night"),
        goto("gl-sm-dunes", 15, 6, "right"),
        mood("wonder"),
        n("The caravan winds out into the desert under a sky so full of stars it looks spilled. The camels sway. Charlee rides on top of the baggage like a king."),
        say("kade", "It's ALL sand! It goes on for ever! I bet the whole desert's sand, all the way to the edge."),
        say(LEE, "This bit is. Most deserts are mostly rock and gravel. In the Sahara, only about a quarter is sand dunes. The films just like dunes."),
        say("azar", "And camels' humps are full of fat, not water, before you ask. Everyone asks."),
        choose("Azar hands Lee the lead rope. \"Which way is north, star boy?\"",
               opt("Follow the star that doesn't move", [
                   say(LEE, "The North Star. It sits almost exactly above the North Pole, so while the whole sky turns round it, it stays put. Face it, and that's north."),
                   say("azar", "Hm. Not bad."),
                   {"add": {"glStars": 1}},
               ]),
               opt("Follow the brightest star", [
                   say("azar", "The brightest star rises and sets like the others. Follow that and we'll be walking in circles by dawn."),
                   say(LEE, "Oh! The North Star. It's not the brightest, but it's the one that doesn't move. The whole sky turns round it."),
               ])),
        fade("The middle of the morning. Hot already."),
        sett(light="day", **{"mirage.on": True}),
        n("The sun climbs, the sand bakes, and a shining lake appears ahead, wobbling in the distance. Kade whoops and starts running."),
        choose("Should they head for the lake?",
               opt("No. It's a mirage.", [
                   say(LEE, "Kade, stop! It's not water. The ground's baking hot, and hot air near the ground bends the light from the sky. You're seeing a piece of sky lying on the ground."),
                   say("kade", "...That's the most disappointing thing anyone has ever said to me."),
                   {"add": {"glStars": 1}},
               ]),
               opt("Yes! Water!", [
                   n("They run for twenty minutes. The lake runs away from them just as fast, and then melts into nothing."),
                   say(LEE, "A mirage. Hot air near the ground bends the light from the sky. We were chasing a piece of sky."),
               ])),
        sett(**{"mirage.on": False}),
        n("Then, from behind a ridge of black rock, come three grey sand-sledges, sails up, skimming over the sand. Troopers on every one."),
        say("azar", "Raiders! Protect the water!"),
        {"battle": "gl-raiders", "win": [run("passFoot")]},
    ]
    S["passFoot"] = [
        mood("triumph"),
        n("The sand-sledges tip over in a heap of sails. The troopers run off across the sand, waving their arms."),
        fade("Noon. The foot of the Frostmoor pass."),
        sett(light="day"),
        n("The desert ends at a wall of mountains. A path zigzags up into snow. The wind coming down it is freezing."),
        say(LEE, "Last night in the desert was cold too. Dry air and clear skies let the heat escape straight up into space."),
        say("azar", "Which is why nobody crosses my desert without these."),
        n("He hands out felt hats, thick as a sheep. Lee's is pointed, with flaps. Charlee gets one too, with holes cut out for his ears."),
        iff({"atLeast": {"glStars": 2}}, [
            say("azar", "You read the stars and saw through the mirage. You'd make a caravan master one day. A slow one, I hope. Slow is how you get there."),
        ]),
        sett(glCapDune=True, glCrossed=True),
        run("toFrostmoor"),
    ]

    # ---------------- Frostmoor ----------------
    S["toFrostmoor"] = [
        fade("Up the snowed pass to Frostmoor."),
        stage("g64"),
        goto(FM, 15, 20, "up"),
        mood("mystery"),
        n("Frostmoor is a wide white plain under an enormous sky. Round felt tents called gers sit in the snow, their doors painted red and blue. Smoke curls up from each one. A frozen lake shines in the middle."),
        n("It is very quiet. The kennels are empty. A row of little sleds stands with no one to pull them."),
        mood(""),
    ]
    S["oyun"] = [
        mood("tender"),
        iff({"stage": "g64", "not": "glOyun"}, [
            say("oyun", "Grandmother Oyun. Sit by the fire, child, you're blue. And your dog has a hat. Good."),
            say("oyun", "Three nights ago a grey blizzard came. Not white snow: grey. In the morning every sled-hound was gone. Aslak's hounds, my hounds, all of them. No tracks. The wind filled them in."),
            say(LEE, "Which way did the blizzard come from?"),
            say("oyun", "Who could tell? It was night. It was grey. There's no sun to steer by in a blizzard."),
            say("oyun", "And if you're cold, the Winter Market is up the north path. Hot dumplings. Somebody there may have heard something."),
            sett(glOyun=True),
        ], [say("oyun", "Warm your hands. Then find our hounds.")]),
    ]
    S["gerDoors"] = [
        mood("mystery"),
        iff({"stage": "g64", "flag": "glOyun", "not": "glNorth"}, [
            n("Lee looks round the camp. Something about the gers is odd. Every single door is facing the same way."),
            choose("Why do all the doors face the same way?",
                   opt("They face south, towards the sun", [
                       say(LEE, "Ger doors face south! Away from the cold north wind, and towards the sun. So in a blizzard, with no sun, the doors are a compass."),
                   ]),
                   opt("Coincidence", [
                       say(LEE, "Nobody lines up five doors by accident. They face south, away from the cold north wind and towards the sun. The doors are a compass!"),
                   ])),
            say("oyun", "My grandmother's grandmother put her door to the south. You're quick, lightbulb."),
            say(LEE, "And the wind here blows from the north. So that blizzard drove your hounds south and east, downwind. If they ran from it, they went that way."),
            n("Lee points south-east. Charlee puts his nose down in the snow on that side of the kennels, snuffles, sneezes, and sets off towards the east edge of camp, tail straight out."),
            say(LEE, "A dog's nose has hundreds of millions of smell receptors. Ours has a few million. If anyone can find them under snow, it's Charlee."),
            sett(glNorth=True),
            stage("g65"),
        ], [n("A felt ger, its painted door facing south.")]),
    ]

    # ---------------- the ice gorge ----------------
    S["gorge"] = [
        iff({"stage": "g65"}, [
            mood("armada"),
            n("East of camp the tundra splits open into a deep gorge. Across it runs a bridge of blue ice, thin as a plank."),
            n("On the far side: the sled-hounds, roped to grey sledges. A whole team of them, howling. Grey troopers are loading crates."),
            say("sunny", "Sergeant Sunny. Never smiled in my life. Those dogs pull our sledges to the Gloam now. Come and get them, if you can."),
            say(LEE, "Charlee, stay close. Kade, stay back."),
            {"battle": "gl-gorge", "win": [run("bridge")]},
        ]),
    ]
    S["bridge"] = [
        mood("tension"),
        n("The troopers scatter. Lee cuts the hounds loose, and they bound away over the snow, towards home."),
        n("But one pup is still tangled on the far side, yelping. Kade is already running out across the ice bridge."),
        say(LEE, "Kade, NO! Ice is strong when you squeeze it, but it snaps when it bends!"),
        n("Kade grabs the pup. The bridge creaks. Then it groans. A crack runs along it, white and zig-zag."),
        n("Sergeant Sunny, running, swings her baton back, and hits the ice."),
        n("The bridge drops a hand's width. Kade slips, falls onto a ledge below, and cries out. He clutches his leg. The pup is safe, wriggling inside his coat."),
        mood("dread"),
        n("Lee's whole body goes hot. The Light comes out of him on its own, the way it did that very first time, in the square at home. White. Wild. He can't stop it."),
        n("The burst hits the ice bridge, and the whole thing shatters into a thousand glittering pieces."),
        n("Charlee leaps. He catches Kade's hood in his teeth and hauls him up the side of the gorge. A slab of falling ice catches Charlee's back leg. He yelps, once."),
        n("Then it is quiet. Snow drifts down. Sunny and her troopers are gone."),
        say(LEE, "Charlee? Kade? Are you okay? Are you OKAY?"),
        say("kade", "My leg. I think it's just twisted. The pup's fine. Lee... what WAS that?"),
        n("Lee looks at his own hands. They are shaking."),
        sett(glBurstAccident=True),
        fade("Back to camp, slowly."),
        sett(light="dusk"),
        goto(FM, 9, 13, "up"),
        stage("g67"),
        mood("tender"),
        n("Grandmother Oyun binds Kade's leg. Charlee lies by the fire, licking his back paw. When he gets up, he limps."),
        iff({"flag": "chair.panic"}, [
            n("Dr Tansy Panic comes over the pass on a supply sledge at sunset, calm as ever, and checks them both. A twisted knee for Kade. A badly bruised leg for Charlee. Rest, she says. No running for either of them."),
        ]),
    ]
    S["kadeHurt"] = [
        mood("sad"),
        iff({"stage": "g67", "not": "glBox"}, [
            say("kade", "It's fine. Honest. I've had worse falling out of sky-boats."),
            n("He won't look at Lee. He keeps turning his compass over and over in his hands."),
            say("kade", "You didn't mean it. Everybody knows you didn't mean it."),
            n("Lee sits by the fire with Charlee's head on his knee. In the firelight, he notices something he's never noticed before."),
            n("The gold on Charlee's muzzle has gone pale. Almost white. Like an old dog's."),
            say(LEE, "Charlee? When did that happen?"),
            n("Charlee thumps his tail, and yawns, and goes to sleep."),
            n("Lee is frightened. Not of the Armada. Of himself."),
            n("He remembers Nan's box. He unties the string."),
            n("Inside is a bracelet of smooth grey stone, and a note in Nan's handwriting: IT SEALS THE LIGHT AWAY. TAKE IT OFF WHENEVER YOU LIKE. NOBODY CAN TAKE IT OFF YOU BUT YOU."),
            choose("Does Lee put on Nan's bracelet?",
                   opt("Wear it, and seal the Light away", [
                       say(LEE, "No more bursts. Not till I know I can control it. I'll fight with my gadgets."),
                       n("The bracelet is cold, then warm. Inside him, the Light goes quiet, like a fire banked down for the night."),
                       sett(glSealed=True, glBracelet=True),
                       toast("Light sealed: gadgets only."),
                   ]),
                   opt("Keep training, and keep the Light", [
                       say(LEE, "If I hide from it, I'll never learn to control it. I'll keep training. Harder."),
                       n("He puts the bracelet back in its box, and the box in his bag. Just in case."),
                       sett(glKeepTraining=True),
                   ])),
            sett(glBox=True),
            run("frostEnd"),
        ]),
    ]
    def friends_say():  # nobody Lee has marched on, and not made up with, is promised to him
        said = [say("oyun", "Word travels fast across the snow. Sunmarch says the same. And Emberglen. And Tidewhistle, and Clanghammer, and Cloudspire. All of them. If the grey comes for the lighthouse, they'll come for you.")]
        few = [say("oyun", "Word travels fast across the snow. If the grey comes for the lighthouse, Frostmoor will come for you.")]
        for land in ("cloudspire", "emberglen", "clanghammer"): said = [iff({"flag": f"kd.broken.{land}"}, few, said)]
        return said
    S["frostEnd"] = [
        mood("triumph"),
        fade("The next morning."),
        sett(light="day"),
        n("Every sled-hound is home. They pile on Charlee in a big furry heap, and he lets them, limp and all."),
        say("aslak", "You brought them home. Frostmoor owes you. Take this."),
        n("Aslak gives Lee a cap of thick yak wool, cream and brown, softer than anything."),
        *friends_say(),
        mood("sad"), n("Lee should feel like a hero. He doesn't. He looks at Charlee, limping, and at Kade, limping, and he doesn't feel like one at all."),
        sett(glCapYak=True, glHounds=True),
        fade("The long way home to the lighthouse."),
        goto(LH, 6, 8, "down"),
        stage("g69"),
        mood("tender"), say("nan", "You're home. Come here."),
        n("Nan hugs him, hard, and doesn't ask anything. She looks at his wrist, and then at his face, and pours the tea."),
        say("nan", "They've been to every place I wrote down. There's only one light left they haven't got."),
        n("Above them, the great lamp turns."),
        say("nan", "But the sky's been empty for days. So let's have your family here, while it's quiet."),
        run("toVisit"),
    ]

    # ---------------- wild creatures in the desert ----------------
    S["wildDunes"] = [
        mood("funny"),
        iff({"flag": "glKind", "not": "glWild6"}, [
            n("Beetles with bumpy backs are standing on their heads on the dunes' edge, very still. They don't like being stared at."),
            {"battle": "gl-dunebeetles", "win": [
                n("Two scuttle off into the gravel. The third climbs onto Lee's boot and stands on its head again."),
                mood("wonder"), say(LEE, "It does that to catch fog! The drops gather on the bumps on its back and roll down into its mouth."),
                {"kith": {"species": "glass-delver", "level": 8, "id": "gl-fogbeetle", "name": "Foggy", "temperament": "steady"}},
                n("Foggy joins Lee's team."),
                sett(glWild6=True),
            ]},
        ]),
    ]

    # ---------------- who stands where ----------------
    actors.extend([
        actor("still", LH, 9, 12, "glint", [run("still")], {"stage": "g60", "not": "glStill"}, "Lee's workshop crate"),
        actor("azar", SM, 15, 7, "azar", [run("azarGo")], {"stage": SUN}, "Speedy Azar"),
        actor("kade-sm", SM, 3, 11, "kade", [say("kade", "It's so hot my eyebrows are sweating.")], {"stage": SUN}),
        actor("sm1", SM, 13, 12, "sm-man3", [say("sunfolk", "The towers catch the wind at the top and send it down into the house. Cool as a cave inside.")], {"stage": SUN}, "A Sunmarcher"),
        actor("azar-meets", SM, 4, 10, "azar", [], {"flag": "azar.meets"}, "Speedy Azar"),
        actor("sm3", SM, 13, 9, "sm-woman1", [say("sunfolk", "I'm fourteenth in the queue. For an empty well. I like to be early.")], {"stage": "g61"}, "A Sunmarcher"),
        actor("sm4", SM, 17, 9, "sm-elder3", [say("sunfolk", "My jug's not empty. It's got a spider in it. She's called Bahar.")], {"stage": "g61"}, "A Sunmarcher"),
        actor("sm5", SM, 13, 9, "sm-woman1", [n("SPLASH."), say("sunfolk", "Sorry! No, I'm not. I'm not sorry at all!"), n("Charlee is completely soaked. It is the best day of his life.")], {"stage": "g62"}, "A very wet Sunmarcher"),
        actor("sm6", SM, 17, 9, "sm-elder3", [say("sunfolk", "Bahar's had to move out. She's got a lovely view from the bucket.")], {"stage": "g62"}, "A wet Sunmarcher"),
        actor("sm7", SM, 14, 12, "sm-kid3", [say("sunfolk", "I jumped in the puddle. Then I jumped in it again. There's nothing wrong with doing a thing twice.")], {"stage": "g62"}, "A small, dripping Sunmarcher"),
        actor("sm-jugs1", SM, 12, 9, "sm-jars", [iff({"flag": "glQanat"}, [n("Full to the top, and wobbling.")], [n("Empty jugs, standing in a queue all by themselves.")])], {"stage": SUN}, "Water jugs"),
        actor("sm-jugs2", SM, 18, 10, "sm-jars", [iff({"flag": "glQanat"}, [n("Somebody has filled every jug, and then the bucket, and then a hat.")], [n("Seven empty jugs. The last one has a note on it: BACK IN A MINUTE. It's very faded.")])], {"stage": SUN}, "Water jugs"),
        actor("sm-road1", SM, 5, 8, "sm-camel4", [n("The camel looks at Lee as if he's late.")], None, "A camel having a sit"),
        actor("sm-road2", SM, 8, 17, "sm-camel2", [n("This camel has eaten somebody's shopping list. It looks as if it's still reading it.")], None, "A thoughtful camel"),
        actor("sm-road3", SM, 6, 11, "sm-woman3", [iff({"flag": "glQanat"}, [say("sunfolk", "You've come on a good day. You've come on the BEST day.")], [say("sunfolk", "Mind the sand. It gets in your shoes. Then it gets in your bed. Then it IS your bed.")])], None, "A Sunmarcher"),
        actor("qn1", QN, 12, 2, "scout", [n("He's got three aces. There are only four in the pack, and his friend has got two of them.")], {"stage": "g61"}, "A grey trooper"),
        actor("qn3", QN, 14, 4, "scout", [n("He's got two aces as well. Something funny is going on in this game.")], {"stage": "g61"}, "A grey trooper"),
        actor("qn2", QN, 14, 2, "grit", [], {"stage": "g61"}, "Corporal Grit"),
        actor("dn1", "gl-sm-dunes", 17, 6, "azar", [], None, "Speedy Azar"), actor("dn2", "gl-sm-dunes", 13, 6, "kade", [], None, "Kade"),
        actor("sm2", SM, 18, 12, "sm-kid2", [say("sunfolk", "Want a carpet? It's magic. No it isn't. It's wool. Want one?")], {"stage": SUN}, "A Sunmarcher"),
        actor("oyun", FM, 16, 8, "oyun", [run("oyun")], {"stage": ["g64", "g65"]}),
        actor("aslak", FM, 7, 14, "fm-aslak", [say("aslak", "My hounds. All of them. Even old Birch, who's never run off in his life.")], {"stage": ["g64", "g65"]}),
        actor("kade-fm", FM, 9, 12, "kade", [run("kadeHurt")], {"stage": "g67"}),
        actor("kade-fm2", FM, 16, 13, "kade", [say("kade", "Brr. Is your dog wearing a hat? Can I have a hat?")], {"stage": ["g64", "g65"]}),
        actor("fm1", FM, 21, 12, "fisher", [say("frostfolk", "In winter the reindeer's eyes turn from gold to blue. It helps them see in the long dark.")], {"stage": ["g64", "g65"]}, "A herder"),
    ])
    steps.extend([
        {"map": LH, "at": [16, 17], "do": [iff({"stage": "g60"}, [run("caravan")])]},
        {"map": SM, "at": [15, 18], "do": [run("qanatIn")]},
        {"map": QN, "at": [1, 2], "do": [goto(SM, 15, 17, "down")]},
        {"map": SM, "at": [0, 10], "do": [n("The road back to Emberglen. Not now.")]},
        {"map": SM, "at": [31, 10], "do": [iff({"stage": "g62"}, [run("azarGo")], [n("The open desert. Nobody crosses it alone.")])]},
        {"map": SM, "at": [15, 5], "do": [n("The caravanserai: a courtyard full of camels, bales and sleeping drivers.")]},
        {"map": SM, "at": [16, 5], "do": [n("The caravanserai: a courtyard full of camels, bales and sleeping drivers.")]},
        {"map": SM, "at": [5, 6], "do": [n("A mudbrick house. Inside, it's surprisingly cool. The wind tower hums above.")]},
        {"map": SM, "at": [25, 6], "do": [n("A house with a blue door. Someone inside is playing a long-necked lute.")]},
        {"map": SM, "at": [5, 15], "do": [n("A brass-maker's house, full of lanterns with star-shaped holes.")]},
        {"map": SM, "at": [25, 15], "do": [iff({"flag": "glQanat"}, [n("Splashing. Singing. More splashing. Nobody inside can hear Lee knock.")], [n("Locked. A sign: GONE TO THE WELL.")])]},
        {"map": FM, "at": [31, 12], "do": [iff({"stage": "g65"}, [goto(IG, 1, 6, "right")], [n("East, the tundra runs on to the sea cliffs and the gorge. Not yet.")])]},
        {"map": IG, "at": [0, 6], "do": [goto(FM, 30, 12, "left")]},
        {"map": FM, "at": [15, 21], "do": [n("The pass, back down to the desert. Not yet.")]},
        {"map": FM, "at": [5, 5], "do": [run("gerDoors")]},
        {"map": FM, "at": [11, 4], "do": [run("gerDoors")]},
        {"map": FM, "at": [19, 5], "do": [run("gerDoors")]},
        {"map": FM, "at": [6, 12], "when": {"stage": "g64", "flag": "glOyun", "not": "glNorth"}, "do": [run("gerDoors")]},
        {"map": FM, "at": [23, 11], "do": [run("gerDoors")]},
    ])
    G["looks"].extend([
        {"map": SM, "tile": "well", "do": [iff({"flag": "glQanat"}, [n("The well brims with cold qanat water.")], [n("The well is dry, all the way down.")])]},
        {"map": SM, "tile": "stonewall", "do": [n("A wind tower. Slits at the top catch the breeze and send it down into the house.")]},
        {"map": SM, "tile": "stall", "do": [n("Carpets in red, indigo and gold, every one hand-knotted.")]},
        {"map": SM, "tile": "crate", "do": [iff({"not": "hat.sunmarch"}, [n("Among the bales: a camel driver's wool cap. Lochlann would want it. Into the bag it goes."), sett(**{"hat.sunmarch": True})], [n("Bales of wool and salt.")])]},
        {"map": FM, "tile": "tent", "do": [run("gerDoors")]},
        {"map": FM, "tile": "stonewall", "do": [iff({"not": "hat.frostmoor"}, [n("A log storehouse on legs, out of reach of hungry animals. A fur-lined hat hangs by the steps. Lochlann, again. Into the bag."), sett(**{"hat.frostmoor": True})], [n("A log storehouse on legs.")])]},
        {"map": FM, "tile": "water", "do": [n("The lake is frozen solid. Under the ice, something silver flicks past.")]},
        {"map": QN, "tile": "water", "do": [iff({"flag": "glQanat"}, [n("Cold water chuckles down the channel to town.")], [n("A dry stone channel.")])]},
    ])
    zones.extend([
        {"map": QN, "area": [10, 1, 14, 4], "when": {"stage": "g61"}, "do": [run("qanat")]},
        {"map": IG, "area": [9, 5, 11, 7], "when": {"stage": "g65"}, "do": [run("gorge")]},
        {"map": SM, "area": [2, 17, 8, 20], "when": {"flag": "glKind", "not": "glWild6"}, "do": [run("wildDunes")]},
    ])

    # ---------------- battles ----------------
    G["LEE_U2"] = dict(G["LEE_U2"], skills=G["LEE_U2"]["skills"][:-1] + ["gl.glue", G["LEE_U2"]["skills"][-1]])  # from Part 6: Glue blob
    LEE_U2, CHARLEE_U, battles = G["LEE_U2"], G["CHARLEE_U"], G["battles"]
    trooper = lambda id, row, at, hp, lvl, **kw: unit(id, "Armada trooper", "scout", "foe", row, at, ["baton"], cast="warden", hp=hp, level=lvl, **kw)
    battles.update({
        "gl-qanat": {
            "id": "gl-qanat", "name": "The qanat needle", "backdrop": "cistern",
            "intro": ["Corporal Grit guards the needle. He puts his cards down, face up. Oops."],
            "won": "The water flows", "lost": "Chased up the shaft",
            "units": [LEE_U2, CHARLEE_U,
                      unit("grit", "Corporal Grit", "grit", "foe", "front", [182, 104], ["baton", "gl.drain"], cast="warden", hp=80, level=9, shield=True),
                      trooper("qt1", "front", [160, 124], 38, 8), trooper("qt2", "back", [222, 100], 36, 8, shield=True)],
        },
        "gl-raiders": {
            "id": "gl-raiders", "name": "Sand-sledge raiders", "backdrop": "sand",
            "intro": ["Grey sand-sledges, sails up. Protect the water!"],
            "won": "The raiders scatter", "lost": "The caravan turns back",
            "units": [LEE_U2, CHARLEE_U,
                      trooper("rd1", "front", [168, 100], 42, 9, shield=True), trooper("rd2", "front", [192, 122], 40, 9),
                      trooper("rd3", "back", [222, 100], 40, 9), trooper("rd4", "back", [214, 128], 38, 9, shield=True)],
        },
        "gl-gorge": {
            "id": "gl-gorge", "name": "The ice gorge", "backdrop": "snow",
            "intro": ["Sergeant Sunny and her sledge crew. The hounds are behind them."],
            "won": "The hounds are free", "lost": "Driven back over the snow",
            "units": [LEE_U2, CHARLEE_U,
                      unit("sunny", "Sergeant Sunny", "scout", "foe", "front", [182, 104], ["baton", "gl.drain"], cast="warden", hp=84, level=9, shield=True),
                      trooper("gt1", "front", [160, 124], 40, 9), trooper("gt2", "back", [222, 100], 38, 9, shield=True)],
        },
        "gl-dunebeetles": {
            "id": "gl-dunebeetles", "name": "Fog beetles", "backdrop": "sand",
            "intro": ["Head-standing beetles. Grumpy ones."],
            "won": "The beetles settle", "lost": "Nipped off the dunes",
            "units": [LEE_U2, CHARLEE_U,
                      unit("db1", "Fog beetle", "glass-delver:#3a2e26", "foe", "front", [168, 100], ["nip"], hp=34, kith=True, level=8),
                      unit("db2", "Fog beetle", "glass-delver:#3a2e26", "foe", "front", [192, 120], ["nip"], hp=34, kith=True, level=8),
                      unit("db3", "Big fog beetle", "glass-delver:#2a201a", "foe", "back", [222, 104], ["nip"], hp=46, kith=True, level=8, shield=True)],
        },
    })
