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

    cast.update({"grandad": "Grandad", "granny": "Granny", "miller": "Miller Dunn"})

    # ---------------- ways in and out ----------------
    steps.extend([
        {"map": PB, "at": [14, 18], "do": [goto(HB, 16, 2, "down")]},
        {"map": PB, "at": [15, 18], "do": [goto(HB, 17, 2, "down")]},
        {"map": HB, "at": [16, 0], "do": [goto(PB, 14, 17, "up")]},
        {"map": HB, "at": [17, 0], "do": [goto(PB, 15, 17, "up")]},
        {"map": PB, "at": [0, 8], "do": [goto(BS, 32, 8, "left")]},
        {"map": BS, "at": [33, 8], "do": [goto(PB, 1, 8, "right")]},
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

    actors.extend([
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
