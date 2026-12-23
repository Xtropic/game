"""God Lee: the extra districts that make each town big enough for an adventure (Mathew 2026-12-12: "it's hard to have an
adventure in a one screen town"). Each district is its own map joined to the town, open whenever Lee is in that town,
with people to meet, true things to learn and things to find. Called from part1.py with its globals, like the parts.
Facts must be true. Nothing here hints at what comes later in the story."""


def add(G):
    say, n, run, goto, sett, toast, iff, opt, choose, sfx = (G[k] for k in ("say", "n", "run", "goto", "sett", "toast", "iff", "opt", "choose", "sfx"))
    actor, mood = G["actor"], G["mood"]
    S, actors, steps, cast = (G[k] for k in ("S", "actors", "steps", "cast"))
    LEE, HAT = G["LEE"], G["HAT"]
    PB, HB, BS = "gl-puddlebrook", "gl-harbour", "gl-brookside"

    cast.update({"grandad": "Grandad", "granny": "Granny", "miller": "Miller Dunn", "monk": "Brother Lungten", "picker": "Sonam, a tea picker",
                 "herder": "Dorji the yak herder", "archer": "Champion Tashi", "kiteboy": "Pema"})
    CS, TE, KM = "gl-cloudspire", "gl-terraces", "gl-kitemeadow"
    GV, OR, CH, LW, TW, MG = "gl-greyvillage", "gl-orchard", "gl-clanghammer", "gl-lowerworks", "gl-tidewhistle", "gl-mangroves"
    EM, BB, SM, GD, FM, FL = "gl-emberglen", "gl-blacksand", "gl-sunmarch", "gl-garden", "gl-frostmoor", "gl-frozenlake"
    cast.update({"gardener": "Gardener Roya", "icekeeper": "The ice-keeper", "eagler": "Bolat the eagle hunter", "fisherwoman": "Old Saran", "beachkid": "Hekla"})
    cast.update({"beekeeper": "Old Mother Hesketh", "farmer": "Farmer Pike", "lockkeeper": "Lock-keeper Nell", "founder": "Big Ada the founder",
                 "reefkeeper": "Reef keeper Kai"})

    # ---------------- ways in and out ----------------
    G["looks"].append({"map": FL, "tile": "tent", "do": [n("A round felt tent, warm as toast inside. Everybody who lives here is out on the ice.")]})
    steps.extend([
        {"map": PB, "at": [14, 18], "do": [goto(HB, 16, 2, "down")]},
        {"map": PB, "at": [15, 18], "do": [goto(HB, 17, 2, "down")]},
        {"map": HB, "at": [16, 0], "do": [goto(PB, 14, 17, "up")]},
        {"map": HB, "at": [17, 0], "do": [goto(PB, 15, 17, "up")]},
        {"map": PB, "at": [0, 8], "do": [goto(BS, 32, 8, "left")]},
        {"map": BS, "at": [33, 8], "do": [goto(PB, 1, 8, "right")]},
        {"map": CS, "at": [30, 6], "do": [goto(TE, 1, 11, "right")]},
        {"map": TE, "at": [0, 11], "do": [goto(CS, 29, 6, "left")]},
        {"map": CS, "at": [6, 2], "do": [goto(KM, 15, 17, "up")]},
        {"map": KM, "at": [15, 19], "do": [goto(CS, 6, 3, "down")]},
        {"map": KM, "at": [16, 19], "do": [goto(CS, 6, 3, "down")]},
        {"map": GV, "at": [11, 0], "do": [goto(OR, 15, 20, "up")]},
        {"map": GV, "at": [12, 0], "do": [goto(OR, 16, 20, "up")]},
        {"map": OR, "at": [15, 21], "do": [goto(GV, 11, 1, "down")]},
        {"map": OR, "at": [16, 21], "do": [goto(GV, 12, 1, "down")]},
        {"map": CH, "at": [15, 21], "do": [goto(LW, 15, 2, "down")]},
        {"map": CH, "at": [16, 21], "do": [goto(LW, 16, 2, "down")]},
        {"map": LW, "at": [15, 0], "do": [goto(CH, 15, 20, "up")]},
        {"map": LW, "at": [16, 0], "do": [goto(CH, 16, 20, "up")]},
        {"map": TW, "at": [33, 12], "do": [goto(MG, 1, 10, "right")]},
        {"map": MG, "at": [0, 9], "do": [goto(TW, 32, 12, "left")]},
        {"map": MG, "at": [0, 10], "do": [goto(TW, 32, 12, "left")]},
        {"map": EM, "at": [33, 11], "do": [goto(BB, 1, 10, "right")]},
        {"map": BB, "at": [0, 10], "do": [goto(EM, 32, 11, "left")]},
        {"map": SM, "at": [29, 0], "do": [goto(GD, 14, 20, "up")]},
        {"map": GD, "at": [14, 21], "do": [goto(SM, 29, 1, "down")]},
        {"map": GD, "at": [15, 21], "do": [goto(SM, 29, 1, "down")]},
        {"map": FM, "at": [0, 12], "do": [goto(FL, 32, 5, "left")]},
        {"map": FL, "at": [33, 5], "do": [goto(FM, 1, 12, "right")]},
    ])

    # ---------------- the Harbour ----------------
    S["hbSalt"] = [
        mood("wonder"),
        iff({"flag": "glHbSalt"}, [say("fisher", "Back again? The tide's turning. Two high tides a day, near enough, and each one comes about fifty minutes later than yesterday's. The Moon's late every day too. Same reason.")], [
            say("fisher", "Lee! Come to see a proper harbour? Mind the nets."),
            say("fisher", "See the weed on the harbour wall, way up high? That's where the sea was this morning. Now look at it."),
            say(LEE, "The Moon pulls the sea into a bulge on the side facing it. And there's another bulge on the far side of the Earth. We turn through both every day."),
            say("fisher", "Two high tides. Clever lad. My grandad said the sea was breathing. I prefer your version. It's got the Moon in it."),
            sett(glHbSalt=True),
        ]),
    ]
    S["hbPools"] = [
        mood("wonder"),
        iff({"flag": "glPools"}, [n("The rock pool is busy as a market. The barnacles are still kicking.")], [
            n("Lee crouches by a rock pool. A whole tiny world: weed waving, a crab sidling, shells clamped tight to the rock."),
            say(LEE, "Barnacles! People think they're shellfish, but they're crustaceans, like crabs. A barnacle glues its head to a rock and kicks food into its mouth with its feet."),
            n("Under the water, feathery legs flick out of each shell, sweep, and pull back in."),
            say(LEE, "And that orange starfish has only got four arms. It'll grow the fifth back. Give it a year."),
            n("Charlee puts his nose to the water. A crab nips it. Charlee sits down very fast and pretends it didn't happen."),
            sett(glPools=True), toast("Rock pools: barnacles, starfish"),
        ]),
    ]
    S["hbArch"] = [
        mood("wonder"),
        n("The sea has bored right through the headland: a great stone arch, with waves booming underneath."),
        say(LEE, "Waves hammer cracks in a headland into caves. When two caves meet in the middle, you get an arch."),
        say(LEE, "One day the top falls in, and the end's left standing alone in the sea. That's called a stack."),
        n("Charlee looks at the arch, then at Lee, and slowly backs away from it."),
    ]
    S["hbMo"] = [
        mood("funny"),
        say("mo", "I'm catching a crab. I've caught this one four times. He's called Gerald."),
        say(LEE, "Gerald's going to grow out of his shell soon. Crabs crawl out of the old one and puff up while the new one's still soft."),
        say("mo", "So next time I catch him, he'll be BIGGER Gerald."),
        say(LEE, "If he lets you."),
    ]
    S["hbPottle"] = [
        mood("funny"),
        n("Mr Pottle is fishing off the end of the pier. His bucket is empty. He doesn't seem to mind."),
        say("pottle", "Hmm."),
        n("He reels in. On the hook: a single wellington boot. He pours the water out of it, nods at it with respect, and puts it on the pier beside the other one."),
        n("He now has a matching pair."),
        say("pottle", "Hmm!"),
        choose("Mr Pottle taps his cap, then points at Lee. A game?",
               opt("Play Mr Pottle Says", [{"minigame": "pottle"}]),
               opt("Not now", [say("pottle", "Hmm.")])),
    ]
    S["bsJude"] = [
        mood("jude"),
        say("jude", "Lee, old chap! I have questions. Frightfully important ones."),
        say(LEE, "About what?"),
        say("jude", "EVERYTHING, old bean. Simply everything."),
        choose("Jude has his why face on.",
               opt("Play Jude's Why Chain", [{"minigame": "why"}]),
               opt("Not now", [say("jude", "Very well. Toodle-pip, then.")])),
    ]
    S["findLifeboat"] = [
        n("Hung on a peg in the net loft: a thick yellow woolly hat with LIFEBOAT knitted round the brim."),
        say(LEE, "Spare hats are for emergencies. Loughlan having a cold head is an emergency."), n(HAT),
        sett(**{"hat.lifeboat": True}), toast("Hat for Loughlan: the lifeboat hat!"),
    ]
    S["hbMarket"] = [
        n("The fish market smells exactly how you'd think. Ice glitters on the slabs."),
        say(LEE, "They pack the fish in ice because cold slows down the bacteria that make it go off. Same reason we have fridges."),
    ]

    # ---------------- Brookside ----------------
    S["bsGrandad"] = [
        mood("grans"),
        iff({"flag": "glGrandad"}, [
            say("grandad", "Lee! There he is. Have I told you about the golf?"),
            say(LEE, "Yes, Grandad."),
            say("grandad", "Seventh hole. Ball went in a pond. A duck stood on it. A DUCK, Lee."),
            say("granny", "He's told the duck story nine times today. It gets a bit bigger every time. This morning it was a swan."),
        ], [
            say("grandad", "Lee! My favourite. Don't tell the others."),
            say("grandad", "Now. What was I doing? I came out here for something. Was it the golf?"),
            say("granny", "You came out for the post. You're holding it."),
            say("grandad", "So I am. Who's it from?"),
            say("granny", "You. You wrote yourself a note to remember the post."),
            say("grandad", "Clever chap."),
            n("He looks at Lee's cap and beams."),
            say("grandad", "Still wearing it, then. That cap's been up more mountains than you've had hot dinners. It looks better on you. Don't tell your Granny I said anything looked better on anyone than on me."),
            say("granny", "I heard that."),
            n("Granny laughs so hard she has to lean on the gate. It's a huge laugh. A bird flies out of the hedge."),
            sett(glGrandad=True),
        ]),
    ]
    S["bsGranny"] = [
        mood("grans"),
        iff({"flag": "glGrannyVeg"}, [say("granny", "The beans are climbing up the poles all by themselves. Twisting round anticlockwise, every one. Some plants only twist one way. Ask your grandad which way. Actually, don't, we'll be here till Tuesday.")], [
            say("granny", "Lee, love. Help me with these carrots, your grandad's gone to look for the post again."),
            n("Lee pulls up a carrot. It's purple."),
            say(LEE, "Carrots used to be all sorts of colours, purple and yellow and white. Orange ones only became the usual ones a few hundred years ago, bred by farmers in the Netherlands."),
            say("granny", "Well I never. Take a bunch home for Orla. And one for Charlee, he's been staring at them for five minutes."),
            n("Charlee takes his carrot very seriously, lies down with it between his paws, and doesn't eat it. He just guards it."),
            sett(glGrannyVeg=True), toast("Purple carrots for Orla"),
        ]),
    ]
    S["bsMill"] = [
        mood("wonder"),
        iff({"flag": "glMill"}, [say("miller", "Still turning! Mrs Crumb's flour for the week. Mind the dust, you'll sneeze for an hour.")], [
            say("miller", "Hello, young Lee! Come to see the wheel? Mind your fingers."),
            n("Inside, the great wheel turns slow and steady, and two huge round stones grind against each other with a sound like distant thunder."),
            say(LEE, "It's an overshot wheel. The water pours in over the top and fills the buckets, and the weight pulls the wheel round. It wastes far less of the water's power than a wheel that just dips its paddles in the stream."),
            say("miller", "Exactly so. And see the grooves cut in the millstones? They cut the grain like scissors, then the flour works its way out to the edge."),
            say("miller", "Every loaf in Puddlebrook starts here. Mrs Crumb comes down every Monday and argues with me about the price."),
            sett(glMill=True),
        ]),
    ]
    S["bsHeron"] = [
        mood("funny"),
        n("A grey heron stands in the shallows on one leg, so still it could be a statue."),
        say(LEE, "Herons can stand like that for ages, waiting. Then their neck shoots out like a spring. That S-bend in their neck is how they strike so fast."),
        n("The heron's head snaps down. When it comes up, there's a fish in its beak. It gulps, and goes back to being a statue."),
        n("Charlee tries standing on one leg. He falls in the brook."),
    ]
    S["bsLog"] = [
        mood("wonder"),
        iff({"flag": "glLog"}, [n("The old log. The woodlice are still busy, eating the rotten wood.")], [
            n("Lee rolls the old log over. Underneath: dozens of woodlice, which scatter in every direction like spilled beads."),
            say(LEE, "Isopods! Like the ones in my tanks at home. They're crustaceans too: cousins of crabs that moved onto land."),
            say(LEE, "They still breathe with something like gills, so they have to stay where it's damp. That's why they love it under logs."),
            n("He rolls the log back gently, so their roof is back where it was."),
            sett(glLog=True),
        ]),
    ]
    S["bsBend"] = [
        n("The brook swings in a wide bend here. On the outside of the bend the bank is steep and raw; on the inside, a little beach of gravel."),
        say(LEE, "The water runs fastest round the outside of the bend, so it eats into that bank. On the inside it's slow and drops its gravel. Bit by bit the bend gets bendier. It's called a meander."),
        say(LEE, "Some rivers meander so much the loops nearly touch. Then one day the river cuts straight through and leaves the old loop behind as a lake."),
    ]
    S["findGolf"] = [
        mood("funny"),
        n("In the clearing, hung on a branch like a flag on a pole: a woolly golf hat with an enormous bobble."),
        say(LEE, "Grandad's golf hat! He said a squirrel took it."),
        n("Lee looks up. A squirrel looks down at him from the branch above, holding a golf ball."),
        say(LEE, "...A squirrel did take it."), n(HAT),
        sett(**{"hat.golf": True}), toast("Hat for Loughlan: Grandad's golf hat!"),
    ]

    # ---------------- Cloudspire: the Terraces ----------------
    S["teMonk"] = [
        mood("wonder"),
        iff({"flag": "glMonk"}, [say("monk", "Walk round the wheel as often as you like. It turns on its own. That's rather the point.")], [
            say("monk", "Welcome, little lightkeeper's helper. You've come a long way up."),
            say(LEE, "Is that wheel turning by itself?"),
            say("monk", "The stream turns it. Water flows down the mountain, the paddles catch it, the wheel goes round, day and night, and the bell on top rings every turn."),
            say(LEE, "A water wheel. Like the mill at home, but instead of grinding flour it just... turns."),
            say("monk", "Some things are worth doing for their own sake. Walk round it with your right hand to the wheel, that's the custom: clockwise, with the Sun."),
            n("Lee walks round the wheel. Charlee walks round it the other way. The monk decides not to mention it."),
            sett(glMonk=True),
        ]),
    ]
    S["tePicker"] = [
        mood("wonder"),
        iff({"flag": "glTea"}, [say("picker", "Two leaves and a bud. Always two leaves and a bud.")], [
            say("picker", "Two leaves and a bud, that's what we pick. The youngest, softest tips."),
            say(LEE, "And all tea comes from this one plant? Green tea, black tea, all of it?"),
            say("picker", "All of it. Leave the leaves to wither and darken in the air and you get black tea. Heat them quickly to stop that, and you get green."),
            say(LEE, "And the terraces stop the soil washing down the mountain when it rains. Each step catches it."),
            say("picker", "My great-great-grandmother built that wall. It's still holding. Take some leaves to Nan Tilly, she'll know what to do with them."),
            sett(glTea=True), toast("Fresh tea leaves for Nan"),
        ]),
    ]
    S["teYak"] = [
        mood("funny"),
        iff({"flag": "glYak"}, [say("herder", "The big one likes you. Don't let it know I said so.")], [
            say("herder", "Mind Norbu, he sits on people he likes."),
            n("An enormous shaggy yak looks at Charlee. Charlee looks at the yak. Neither blinks."),
            say(LEE, "Yaks have bigger lungs and hearts than cattle, for the thin air. And their fur's so thick they're happier in snow than in summer."),
            say("herder", "That's why we live up here. Him, not me. I'd move to the beach tomorrow."),
            n("Norbu sits down next to Charlee. Charlee is now technically being sat near by a yak. He handles it with great dignity."),
            sett(glYak=True),
        ]),
    ]
    S["teWindow"] = [
        mood("wonder"),
        n("At the Cloud Window, the mountain drops away. The Sun is behind Lee, and a sea of white cloud stretches out below him."),
        n("On the cloud, far below, there's a shadow: Lee's own, huge, with a perfect ring of rainbow round its head."),
        say(LEE, "A glory! The sunlight bounces back off the tiny water drops in the cloud, and they split it into colours, all round your shadow's head."),
        say(LEE, "Everyone sees the ring round their OWN head. If Charlee looks, he'll see it round his."),
        n("Charlee looks. Charlee sees a giant dog in the clouds with a rainbow on its head. Charlee barks at it for some time."),
    ]
    S["findYakHat"] = [
        n("Hung on the pasture fence: a thick knitted hat of yak wool, soft as anything, with ear flaps."),
        say("herder", "Oh, take it. Yak wool's warmer than sheep's. My wife knits one a week, I've got forty."), n(HAT),
        sett(**{"hat.yak": True}), toast("Hat for Loughlan: a yak-wool hat!"),
    ]
    S["teBoil"] = [
        n("A monk is boiling water in a big copper kettle on a fire. It's bubbling hard, but when Lee holds his hand near, the steam isn't as scalding as he expected."),
        say(LEE, "Up here the air's thinner, so it presses down on the water less. Water boils at a lower temperature on a mountain. Not quite as hot."),
        say("monk", "Which is why Nan Tilly lets her tea brew longer up here than she did down below. She's very particular."),
    ]

    # ---------------- Cloudspire: the Kite Meadow ----------------
    S["kmArcher"] = [
        mood("heroic"),
        iff({"flag": "glArchery"}, [say("archer", "Still standing! You've a steady eye, Lee. Come back when the wind's down.")], [
            say("archer", "One hundred and forty-five metres, target to target. Think you can hit it?"),
            say(LEE, "That's further than a football pitch is long."),
            n("Lee draws the bow. His arms shake. He aims high, because the arrow will fall as it flies, and lets go."),
            n("The arrow sails, curves down, and thunks into the very edge of the target. The archers on the far end dance and sing, as they do for any hit."),
            say("archer", "A hit! On your first try! They're singing for you."),
            say(LEE, "Gravity pulls it down the whole way, so you aim above. And the wind pushes it sideways."),
            sett(glArchery=True), toast("A hit at 145 metres!"),
        ]),
    ]
    S["kmKite"] = [
        mood("funny"),
        say("kiteboy", "My kite's the highest! Look! It's a speck!"),
        say(LEE, "The wind's stronger higher up. Down here the ground and the grass slow the air down. Up there nothing's in the way."),
        say("kiteboy", "So if I had a longer string..."),
        say(LEE, "You'd need a lot of string."),
        say("kiteboy", "I'll ask my nan for all of hers."),
    ]
    S["kmChorten"] = [
        n("A small white shrine stands on the hillside, with strings of coloured prayer flags snapping in the wind."),
        n("Each flag is printed with words. The wind takes them, the old belief goes, and carries the good wishes out across the world."),
        n("Charlee sits in front of the shrine for a quiet moment, then sneezes."),
    ]
    S["kmHerder"] = [
        say("herder", "Thin air up here. Walk up from the town too fast and your head spins. Your body makes more red blood cells if you stay a few weeks, to carry more oxygen."),
        say(LEE, "So people who live high up can run further than us up here."),
        say("herder", "And we're terrible at swimming. Everybody's good at something."),
    ]

    # ---------------- Greyford: the Orchards ----------------
    GREY = {"stage": "g32", "not": "glNeedle"}
    S["orBees"] = [
        mood("wonder"),
        iff(GREY, [
            n("The beehives hum. The orchard is green here, though the village below has gone grey."),
            say("beekeeper", "The bees won't fly down to the village. They know something's wrong. Bees always know."),
        ], [
            iff({"flag": "glBees"}, [say("beekeeper", "Back again? Watch the one by the door. She's doing her dance.")], [
                say("beekeeper", "Come and see, but slowly. Bees don't like quick."),
                n("On the comb, one bee is running in a little figure of eight, waggling her body hard on the straight part. Others crowd round her."),
                say(LEE, "The waggle dance! She's telling the others where the flowers are. The direction of the straight run, compared to straight up, is the direction to fly compared to the Sun."),
                say("beekeeper", "And the longer she waggles, the further away the flowers. A map, in a dance, in the dark."),
                say(LEE, "Bees can see ultraviolet, too. Lots of flowers have stripes we can't see that point the bees to the middle, like landing lights."),
                sett(glBees=True),
            ]),
        ]),
    ]
    S["orFarmer"] = [
        mood("wonder"),
        iff(GREY, [n("Farmer Pike stands among his apple trees, grey and still, a basket in his hands.")], [
            iff({"flag": "glApple"}, [say("farmer", "Every tree in this orchard's a copy of an older one. Some of them go back hundreds of years.")], [
                say("farmer", "Have an apple, young man. Go on. Bramleys, best for pies."),
                say(LEE, "If I planted a pip from this, I wouldn't get the same apple, would I? Every pip's a new mix, like brothers and sisters."),
                say("farmer", "Sharp lad. Plant a pip and you'll get something new and usually sour. To get the same apple you take a cutting and graft it onto another tree's roots. Every tree of one kind of apple is a copy of the very first."),
                n("Charlee gets an apple too. He carries it around very carefully for a while, then buries it."),
                say("farmer", "And that's how you get a wild apple tree, in about ten years."),
                sett(glApple=True), toast("An apple for the road"),
            ]),
        ]),
    ]
    S["orPond"] = [
        n("Ducks paddle on the pond, and their feet go round under the water like little orange propellers."),
        say(LEE, "Duck feet never feel the cold. The warm blood going down to them passes the cold blood coming back up, and warms it on the way, so hardly any heat gets lost."),
        n("Charlee puts one paw in the pond, takes it out, and gives the ducks a look of deep respect."),
    ]
    S["findOrchardHat"] = [
        n("In the cider barn, on a peg beside the apple press: a big red bobble hat, knitted from scratchy farm wool."),
        say(LEE, "Farmer Pike's got another one on. He won't miss it."), n(HAT),
        sett(**{"hat.orchard": True}), toast("Hat for Loughlan: the farmer's bobble hat!"),
    ]

    # ---------------- Clanghammer: the Lower Works ----------------
    S["lwLock"] = [
        mood("wonder"),
        iff({"flag": "glLock"}, [say("lockkeeper", "Up she goes, down she goes. Water does all the lifting.")], [
            say("lockkeeper", "Watch this, lad. Barge coming up."),
            n("A barge floats into the lock between the two great gates. The bottom gate swings shut behind it. The lock-keeper opens a little sluice in the top gate."),
            n("Water pours in. Slowly, the barge rises, up and up, until it's level with the higher canal. The top gate swings open, and the barge floats out."),
            say(LEE, "A lock! Boats can't go up a hill, so you bring the hill to the boat. Fill the box with water and the boat floats up with it."),
            say("lockkeeper", "Never needs a single horse. Just patience, and two good gates."),
            sett(glLock=True),
        ]),
    ]
    S["lwScrew"] = [
        mood("wonder"),
        n("A giant screw, wider than a cart, turns slowly inside a long tube. At the bottom, it dips into the canal. At the top, water spills out into a channel."),
        say(LEE, "An Archimedes screw! Every turn scoops up a bit of water and carries it up the thread. It's named after Archimedes, who is said to have invented it over two thousand years ago."),
        say(LEE, "Farms still use them to lift water. And some rivers have them running backwards, turned by the water to make electricity. They turn so slowly that fish can swim down through them and come out fine."),
        n("Charlee watches the water climb the screw for a very long time, as if it's cheating."),
    ]
    S["lwFoundry"] = [
        mood("wonder"),
        iff({"flag": "glFoundry"}, [say("founder", "Mind the sparks! Bronze today, it's bell week.")], [
            say("founder", "Into the foundry, quick, before you let the heat out!"),
            n("Inside, it's hotter than summer. A crucible of molten metal glows orange-white, and Big Ada pours it into a mould shaped like a bell."),
            say(LEE, "Is that bronze? Copper and tin melted together?"),
            say("founder", "Four parts copper, one part tin, near enough. Copper on its own's too soft. Bell metal has more tin than ordinary bronze: that's what makes it ring."),
            say(LEE, "People found that out over five thousand years ago. There's a whole age named after it."),
            say("founder", "The Bronze Age. My great-great-great-great-great-grandad probably started it. He was always mixing things."),
            sett(glFoundry=True),
        ]),
    ]
    S["lwGears"] = [
        n("On the workbench: two gears, one big, one small, meshed together. Lee turns the big one once. The small one whizzes round four times."),
        say(LEE, "Big gear has four times the teeth, so the little one goes four times as fast. Swap them over and you go slower, but much stronger. That's how a bike's gears work."),
    ]
    S["findFoundryHat"] = [
        n("Hung on a hook by the canal: a thick grey knitted cap, a bit singed at the edges."),
        say(LEE, "A foundry cap. Wool doesn't catch fire easily, it just chars. That's why they wear it."), n(HAT),
        sett(**{"hat.foundry": True}), toast("Hat for Loughlan: a singed foundry cap!"),
    ]

    # ---------------- Tidewhistle: the Mangrove Walk ----------------
    S["mgKai"] = [
        mood("wonder"),
        iff({"flag": "glMangrove"}, [say("reefkeeper", "Mind the mudskippers. They've got right of way.")], [
            say("reefkeeper", "Welcome to the mangroves! Trees that live in the sea. Nothing else would dare."),
            say(LEE, "They stand on their roots like stilts, like the houses in Tidewhistle. And see those little spikes sticking up out of the mud? They're roots too. They breathe for the tree, because the mud has hardly any air in it."),
            say("reefkeeper", "And they drink sea water, and keep the salt out. The roots slow the waves down, too. The mangroves protect Tidewhistle from storms. Nobody thanks them."),
            say(LEE, "Thank you, mangroves."),
            n("Charlee barks at a mangrove, politely."),
            sett(glMangrove=True),
        ]),
    ]
    S["mgMud"] = [
        mood("funny"),
        n("On the mudflat, little fish are walking. Actually walking, on their front fins, and one has climbed onto a root to look about."),
        say(LEE, "Mudskippers! Fish that come out of the water. They breathe through their skin and the lining of their mouth, as long as they stay wet. They roll in puddles to keep damp."),
        n("A tiny crab is waving one enormous claw, much bigger than the other, at nobody in particular."),
        say(LEE, "And a fiddler crab! The males wave the big claw to show off. It's half its body weight."),
    ]
    S["mgSeagrass"] = [
        n("Through the clear water, in the waving seagrass, something tiny and curly is holding on with its tail."),
        say(LEE, "A seahorse! And it's the dad who has the babies. The mum gives him the eggs and he carries them in a pouch until they hatch."),
        say(LEE, "Daddy would love this. He'd want a pouch."),
    ]
    S["findBellCap"] = [
        n("Hanging from the reef keeper's door: a knitted cap with tiny bells sewn round the brim. It jingles."),
        say("reefkeeper", "Take it. In the fog, people wear them so they don't bump into each other."), n(HAT),
        sett(**{"hat.tidewhistle": True}), toast("Hat for Loughlan: a jingling bell cap!"),
    ]

    # ---------------- Emberglen: the Black Sand Beach ----------------
    S["bbColumns"] = [
        n("Dark stone columns stand packed together like a giant's pencils, most of them with six sides, stepping up the cliff."),
        say(LEE, "Basalt! Thick lava cooled slowly, and as it cooled it shrank and cracked. Cracks in shrinking things like to meet at about a third of a turn, so you get six-sided columns. Mud does the same when it dries in a puddle."),
        n("Charlee climbs the columns like stairs, and sits at the top looking pleased, like he built them."),
    ]
    S["bbSand"] = [
        mood("wonder"),
        say("beachkid", "Why's the sand black? Everyone asks. I've lived here forever and I still ask."),
        say(LEE, "It's lava. When hot lava hits the cold sea it shatters into tiny bits of black glass and rock. The waves grind them into sand."),
        say("beachkid", "So I'm standing on a volcano."),
        say(LEE, "A very small, very crumbly bit of one."),
    ]
    S["bbPuffins"] = [
        mood("funny"),
        iff({"flag": "glPuffins"}, [n("The puffins whirr in and out of their burrows, beaks full of fish.")], [
            n("Up on the cliff, little black-and-white birds with bright orange beaks pop in and out of burrows in the grass."),
            say(LEE, "Puffins! They dig burrows like rabbits. And look: that one's got about ten fish in its beak at once."),
            say(LEE, "Their tongue has little spines, and the inside of the beak too, so they can hold the fish they've caught while they open their mouth to catch the next one."),
            n("A puffin lands next to Charlee, looks at him, and drops a fish at his feet. Then it flies off, very busy."),
            n("Charlee does not know what to do with this honour."),
            sett(glPuffins=True), toast("A puffin gave Charlee a fish"),
        ]),
    ]
    S["bbIce"] = [
        n("In the lagoon, icebergs drift: some white, some a deep glassy blue. Chunks have washed up on the black beach, glittering like diamonds."),
        say(LEE, "They break off a glacier. Old glacier ice is squashed so hard the bubbles are squeezed out, so it soaks up the red in sunlight and looks blue."),
        say(LEE, "And most of an iceberg is under the water. Ice is only a bit lighter than water, so only about a tenth of it floats above the top."),
    ]
    S["findBeachHat"] = [
        n("Snagged on a rock among the ice: a thick patterned wool hat with mountains knitted round the brim."),
        say("beachkid", "That's my uncle's! He lost it in the wind last winter. Keep it, he's got a new one now with a bigger bobble."), n(HAT),
        sett(**{"hat.emberglen": True}), toast("Hat for Loughlan: a patterned mountain hat!"),
    ]

    # ---------------- Sunmarch: the Garden of Four Streams ----------------
    S["gdGardener"] = [
        mood("wonder"),
        iff({"flag": "glGarden"}, [say("gardener", "Sit in the shade. Listen to the water. That's what a garden is for.")], [
            say("gardener", "Welcome to the garden. Out there, the desert. In here, paradise. Our word for a walled garden is where your word paradise comes from."),
            say(LEE, "Four streams, crossing in the middle. Where does the water come from, in the middle of a desert?"),
            say("gardener", "From the mountains, through the qanats, the tunnels under the sand. It runs downhill all the way, slow and cool, and nobody has to pump it."),
            say(LEE, "And the walls keep out the hot wind. And the trees shade the water so less of it dries up."),
            say("gardener", "Clever boy. Take some dates. Eat them slowly, they're the best you'll ever have."),
            sett(glGarden=True), toast("Dates from the garden"),
        ]),
    ]
    S["gdPalms"] = [
        n("A gardener is climbing a date palm with a rope round his waist, carrying a little bundle of fluffy flowers."),
        say(LEE, "He's pollinating it by hand! Date palms are either boy trees or girl trees. Only the girl trees grow dates, so farmers keep just a few boy trees and carry the pollen up themselves."),
        say(LEE, "People have been doing that for thousands of years. There are pictures of it carved in stone from ancient Mesopotamia."),
    ]
    S["gdIce"] = [
        mood("wonder"),
        iff({"flag": "glIceHouse"}, [say("icekeeper", "Still frozen in there. I check every hour. I don't need to. I like the cold.")], [
            say("icekeeper", "Want to see some ice? In the desert? Come in, come in."),
            n("Inside the tall dome it's cold. Properly cold. Deep in a pit, wrapped in straw, are great blocks of ice."),
            say(LEE, "An ice house! How do you get ice here?"),
            say("icekeeper", "Desert nights are cold, clear and dry. In winter we let water into shallow pools in the shade of a wall, and the night sky freezes it. We cut the ice and store it here. The thick walls keep the heat out all summer."),
            say(LEE, "Heat escapes up into a clear sky at night, so the ground and the water get colder than the air. Sand doesn't hold warmth like the sea does, either."),
            say("icekeeper", "Exactly! Have a frozen sherbet. Made with ice from last January."),
            sett(glIceHouse=True), toast("A frozen sherbet, in the desert"),
        ]),
    ]
    S["gdPigeons"] = [
        n("A tall round tower, its walls riddled with thousands of little holes. Pigeons coo and flutter in and out."),
        say(LEE, "A pigeon tower. Farmers built them to collect the droppings. Pigeon droppings make brilliant fertiliser for melons."),
        n("A pigeon lands on Charlee's head. Charlee closes his eyes and waits for it to be over."),
    ]
    S["findGardenHat"] = [
        n("Folded on the garden wall: a soft woollen cap, embroidered with tiny stars."),
        say("gardener", "Oh, the night watchman's. He has a spare. Take it, the desert gets cold at night."), n(HAT),
        sett(**{"hat.garden": True}), toast("Hat for Loughlan: the night watchman's star cap!"),
    ]

    # ---------------- Frostmoor: the Frozen Lake ----------------
    S["flFish"] = [
        mood("wonder"),
        iff({"flag": "glIceFish"}, [say("fisherwoman", "The fish are still down there, swimming about in the dark, not cold at all. Lucky things.")], [
            say("fisherwoman", "Sit on the box, drop the line down the hole. Wait."),
            say(LEE, "Why doesn't the whole lake freeze solid? The fish would be stuck."),
            say("fisherwoman", "You tell me, clever one."),
            say(LEE, "Water's heaviest at four degrees. So the coldest water floats up to the top and freezes, and the ice floats too, like a lid. Underneath, it stays four degrees all winter."),
            n("The line twitches. Lee pulls up a small silver fish. Charlee gets it. Charlee is now very good friends with Old Saran."),
            sett(glIceFish=True), toast("A fish through the ice"),
        ]),
    ]
    S["flEagle"] = [
        mood("funny"),
        iff({"flag": "glEagle"}, [say("eagler", "She's watching you. That means she likes you. Or she's hungry.")], [
            n("Outside the ger, a man in a fox-fur hat holds a huge golden eagle on his thick leather glove. The eagle turns its head and looks straight at Lee."),
            say("eagler", "This is Altyn. She's six. We hunt foxes together in winter. In a few years I'll let her go free, to have chicks of her own."),
            say(LEE, "Golden eagles can see a hare from more than a kilometre away. They've got far more light-detecting cells in their eyes than we do."),
            say("eagler", "And she can see you thinking about touching her. Don't."),
            n("Charlee, who was thinking about it, stops thinking about it."),
            sett(glEagle=True),
        ]),
    ]
    S["flReindeer"] = [
        n("In the pen, reindeer shuffle and steam. As they walk, there's a strange clicking sound, click, click, click."),
        say(LEE, "Their feet click! It's a tendon sliding over a bone in their foot. In a blizzard, the herd can hear where everyone is."),
        say(LEE, "And both the boys and the girls grow antlers. They're the only deer where that happens."),
    ]
    S["flSing"] = [
        n("By the fire, an old herder is singing. Two notes come out of him at once: a low drone, and a high whistle above it, like a flute."),
        say(LEE, "Throat singing! He's shaping his throat and mouth so one of the hidden high notes inside his voice gets loud enough to hear on its own."),
        n("Charlee tilts his head, and tries. One note comes out. It's a howl."),
    ]
    S["findLakeHat"] = [
        n("Left on the ice-fishing box: a fur-lined hat with long ear flaps that tie under the chin."),
        say("fisherwoman", "That's for whoever sits on the box. You sat on the box. It's yours now."), n(HAT),
        sett(**{"hat.lake": True}), toast("Hat for Loughlan: an ice-fishing hat!"),
    ]

    actors.extend([
        # Emberglen's Black Sand Beach
        actor("bb-columns", BB, 10, 6, "glint", [run("bbColumns")], None, "The stone columns"),
        actor("bb-kid", BB, 16, 12, "kid", [run("bbSand")], None, "Hekla"),
        actor("bb-puffins", BB, 26, 5, "glint", [run("bbPuffins")], None, "The puffin cliffs"),
        actor("bb-ice", BB, 19, 10, "glint", [run("bbIce")], None, "The ice lagoon"),
        actor("bb-hat", BB, 31, 13, "glint", [run("findBeachHat")], {"not": "hat.emberglen"}, "Something on a rock"),
        # Sunmarch's Garden
        actor("gd-gardener", GD, 13, 12, "azar", [run("gdGardener")], None, "Gardener Roya"),
        actor("gd-palms", GD, 8, 7, "glint", [run("gdPalms")], None, "A date palm"),
        actor("gd-ice", GD, 2, 12, "fisher", [run("gdIce")], None, "The ice-keeper"),
        actor("gd-pigeons", GD, 30, 15, "glint", [run("gdPigeons")], None, "The pigeon tower"),
        actor("gd-hat", GD, 26, 17, "glint", [run("findGardenHat")], {"not": "hat.garden"}, "Something on the wall"),
        # Frostmoor's Frozen Lake
        actor("fl-fish", FL, 14, 10, "oyun", [run("flFish")], None, "Old Saran"),
        actor("fl-eagle", FL, 26, 6, "fisher", [run("flEagle")], None, "Bolat the eagle hunter"),
        actor("fl-reindeer", FL, 9, 6, "glint", [run("flReindeer")], None, "The reindeer pen"),
        actor("fl-sing", FL, 29, 7, "baker", [run("flSing")], None, "A herder by the fire"),
        actor("fl-hat", FL, 13, 11, "glint", [run("findLakeHat")], {"not": "hat.lake"}, "The fishing box"),
        # Greyford's Orchards
        actor("or-bees", OR, 6, 13, "granny", [run("orBees")], None, "Old Mother Hesketh"),
        actor("or-farmer", OR, 13, 7, "fisher", [run("orFarmer")], None, "Farmer Pike"),
        actor("or-pond", OR, 23, 13, "glint", [run("orPond")], None, "The duck pond"),
        actor("or-hat", OR, 23, 4, "glint", [run("findOrchardHat")], {"not": "hat.orchard"}, "A peg in the cider barn"),
        # Clanghammer's Lower Works
        actor("lw-lock", LW, 15, 10, "riveter", [run("lwLock")], None, "Lock-keeper Nell"),
        actor("lw-screw", LW, 27, 10, "glint", [run("lwScrew")], None, "The giant screw"),
        actor("lw-foundry", LW, 7, 9, "riveter", [run("lwFoundry")], None, "Big Ada the founder"),
        actor("lw-gears", LW, 24, 8, "glint", [run("lwGears")], None, "A workbench"),
        actor("lw-hat", LW, 29, 16, "glint", [run("findFoundryHat")], {"not": "hat.foundry"}, "A hook by the canal"),
        # Tidewhistle's Mangrove Walk
        actor("mg-kai", MG, 10, 10, "tidewhistler1", [run("mgKai")], None, "Reef keeper Kai"),
        actor("mg-mud", MG, 14, 13, "glint", [run("mgMud")], None, "The mudflat"),
        actor("mg-seagrass", MG, 21, 13, "glint", [run("mgSeagrass")], None, "Something in the seagrass"),
        actor("mg-hat", MG, 27, 10, "glint", [run("findBellCap")], {"not": "hat.tidewhistle"}, "The reef keeper's door"),
        # the Terraces
        actor("te-monk", TE, 22, 13, "fisher", [run("teMonk")], None, "Brother Lungten"),
        actor("te-picker", TE, 10, 16, "baker", [run("tePicker")], None, "Sonam, a tea picker"),
        actor("te-yak", TE, 26, 6, "fisher", [run("teYak")], None, "Dorji the yak herder"),
        actor("te-window", TE, 31, 16, "glint", [run("teWindow")], None, "The Cloud Window"),
        actor("te-hat", TE, 28, 9, "glint", [run("findYakHat")], {"not": "hat.yak"}, "Something on the fence"),
        actor("te-boil", TE, 15, 10, "fisher", [run("teBoil")], None, "A monk with a kettle"),
        # the Kite Meadow
        actor("km-archer", KM, 8, 6, "fisher", [run("kmArcher")], None, "Champion Tashi"),
        actor("km-kite", KM, 9, 8, "kid", [run("kmKite")], None, "Pema"),
        actor("km-chorten", KM, 22, 7, "glint", [run("kmChorten")], None, "The little white shrine"),
        actor("km-herder", KM, 26, 15, "baker", [run("kmHerder")], None, "A herder"),
        # the Harbour
        actor("hb-salt", HB, 4, 6, "fisher", [run("hbSalt")], None, "Old Salt"),
        actor("hb-pools", HB, 28, 10, "glint", [run("hbPools")], None, "A rock pool"),
        actor("hb-arch", HB, 32, 7, "glint", [run("hbArch")], None, "The sea arch"),
        actor("hb-mo", HB, 15, 16, "mo", [run("hbMo")], None, "Mo"),
        actor("hb-pottle", HB, 6, 15, "pottle", [run("hbPottle")], None, "Mr Pottle"),
        actor("hb-hat", HB, 10, 5, "glint", [run("findLifeboat")], {"not": "hat.lifeboat"}, "A peg in the net loft"),
        actor("hb-market", HB, 23, 5, "haddock", [run("hbMarket")], None, "The fish market"),
        # Brookside
        actor("bs-grandad", BS, 9, 7, "grandad", [run("bsGrandad")], None, "Grandad"),
        actor("bs-jude", BS, 11, 7, "jude", [run("bsJude")], {"stage": ["g4", "g5", "g6", "g7", "g10", "g11", "g12", "g13", "g20", "g21", "g22", "g23", "g24", "g25", "g26", "g28", "g29", "g30", "g32", "g33", "g34", "g35", "g36", "g37", "g38", "g39", "g40", "g41", "g42", "g43", "g44", "g45", "g46", "g47", "g48", "g49", "g50", "g51", "g52", "g53", "g54", "g55", "g56", "g57", "g58", "g59", "g60", "g61", "g62", "g63", "g64", "g65", "g66", "g67", "g68", "g69", "g80", "g81", "g82", "g83", "g84", "g85", "g86", "g87", "g88", "g89", "g90", "g91", "g92", "g93", "g94", "g95", "g96", "g97", "g98", "g99", "g100", "g101", "g102", "g103", "g104", "g105", "g106", "g107", "g109"]}, "Jude"),
        actor("bs-granny", BS, 5, 13, "granny", [run("bsGranny")], None, "Granny"),
        actor("bs-mill", BS, 19, 6, "fisher", [run("bsMill")], None, "Miller Dunn"),
        actor("bs-heron", BS, 16, 15, "glint", [run("bsHeron")], None, "A heron"),
        actor("bs-log", BS, 25, 7, "glint", [run("bsLog")], None, "The old log"),
        actor("bs-bend", BS, 12, 14, "glint", [run("bsBend")], None, "The bend in the brook"),
        actor("bs-hat", BS, 26, 15, "glint", [run("findGolf")], {"not": "hat.golf"}, "Something on a branch"),
    ])
