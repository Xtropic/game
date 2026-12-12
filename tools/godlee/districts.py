"""God Lee: the extra districts that make each town big enough for an adventure (Mathew 2026-12-12: "it's hard to have an
adventure in a one screen town"). Each district is its own map joined to the town, open whenever Lee is in that town,
with people to meet, true things to learn and things to find. Called from part1.py with its globals, like the parts.
Facts must be true. Nothing here hints at what comes later in the story."""


def add(G):
    say, n, run, goto, sett, toast, iff, opt, choose, sfx = (G[k] for k in ("say", "n", "run", "goto", "sett", "toast", "iff", "opt", "choose", "sfx"))
    actor = G["actor"]
    S, actors, steps, cast = (G[k] for k in ("S", "actors", "steps", "cast"))
    LEE, HAT = G["LEE"], G["HAT"]
    PB, HB, BS = "gl-puddlebrook", "gl-harbour", "gl-brookside"

    cast.update({"grandad": "Grandad", "granny": "Granny", "miller": "Miller Dunn", "monk": "Brother Lungten", "picker": "Sonam, a tea picker",
                 "herder": "Dorji the yak herder", "archer": "Champion Tashi", "kiteboy": "Pema"})
    CS, TE, KM = "gl-cloudspire", "gl-terraces", "gl-kitemeadow"

    # ---------------- ways in and out ----------------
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
    ])

    # ---------------- the Harbour ----------------
    S["hbSalt"] = [
        iff({"flag": "glHbSalt"}, [say("fisher", "Back again? The tide's turning. Two high tides a day, near enough, and each one comes about fifty minutes later than yesterday's. The Moon's late every day too. Same reason.")], [
            say("fisher", "Lee! Come to see a proper harbour? Mind the nets."),
            say("fisher", "See the weed on the harbour wall, way up high? That's where the sea was this morning. Now look at it."),
            say(LEE, "The Moon pulls the sea into a bulge on the side facing it. And there's another bulge on the far side of the Earth. We turn through both every day."),
            say("fisher", "Two high tides. Clever lad. My grandad said the sea was breathing. I prefer your version. It's got the Moon in it."),
            sett(glHbSalt=True),
        ]),
    ]
    S["hbPools"] = [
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
        n("The sea has bored right through the headland: a great stone arch, with waves booming underneath."),
        say(LEE, "Waves hammer cracks in a headland into caves. When two caves meet in the middle, you get an arch."),
        say(LEE, "One day the top falls in, and the end's left standing alone in the sea. That's called a stack."),
        n("Charlee looks at the arch, then at Lee, and slowly backs away from it."),
    ]
    S["hbMo"] = [
        say("mo", "I'm catching a crab. I've caught this one four times. He's called Gerald."),
        say(LEE, "Gerald's going to grow out of his shell soon. Crabs crawl out of the old one and puff up while the new one's still soft."),
        say("mo", "So next time I catch him, he'll be BIGGER Gerald."),
        say(LEE, "If he lets you."),
    ]
    S["hbPottle"] = [
        n("Mr Pottle is fishing off the end of the pier. His bucket is empty. He doesn't seem to mind."),
        say("pottle", "Hmm."),
        n("He reels in. On the hook: a single wellington boot. He pours the water out of it, nods at it with respect, and puts it on the pier beside the other one."),
        n("He now has a matching pair."),
        say("pottle", "Hmm!"),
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
        n("A grey heron stands in the shallows on one leg, so still it could be a statue."),
        say(LEE, "Herons can stand like that for ages, waiting. Then their neck shoots out like a spring. That S-bend in their neck is how they strike so fast."),
        n("The heron's head snaps down. When it comes up, there's a fish in its beak. It gulps, and goes back to being a statue."),
        n("Charlee tries standing on one leg. He falls in the brook."),
    ]
    S["bsLog"] = [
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
        n("In the clearing, hung on a branch like a Christmas decoration: a woolly golf hat with an enormous bobble."),
        say(LEE, "Grandad's golf hat! He said a squirrel took it."),
        n("Lee looks up. A squirrel looks down at him from the branch above, holding a golf ball."),
        say(LEE, "...A squirrel did take it."), n(HAT),
        sett(**{"hat.golf": True}), toast("Hat for Loughlan: Grandad's golf hat!"),
    ]

    # ---------------- Cloudspire: the Terraces ----------------
    S["teMonk"] = [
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

    actors.extend([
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
        actor("hb-pottle", HB, 7, 15, "pottle", [run("hbPottle")], None, "Mr Pottle"),
        actor("hb-hat", HB, 10, 5, "glint", [run("findLifeboat")], {"not": "hat.lifeboat"}, "A peg in the net loft"),
        actor("hb-market", HB, 23, 5, "baker", [run("hbMarket")], None, "The fish market"),
        # Brookside
        actor("bs-grandad", BS, 9, 7, "grandad", [run("bsGrandad")], None, "Grandad"),
        actor("bs-granny", BS, 5, 13, "granny", [run("bsGranny")], None, "Granny"),
        actor("bs-mill", BS, 19, 6, "fisher", [run("bsMill")], None, "Miller Dunn"),
        actor("bs-heron", BS, 16, 15, "glint", [run("bsHeron")], None, "A heron"),
        actor("bs-log", BS, 25, 7, "glint", [run("bsLog")], None, "The old log"),
        actor("bs-bend", BS, 12, 14, "glint", [run("bsBend")], None, "The bend in the brook"),
        actor("bs-hat", BS, 26, 15, "glint", [run("findGolf")], {"not": "hat.golf"}, "Something on a branch"),
    ])
