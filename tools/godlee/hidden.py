"""God Lee: two hidden realms, found only by exploring Frostmoor (Part 6, while Lee is there before the ice gorge):
Skyreef, a village on sea stacks that stand above the sea fog off Frostmoor's cliffs (reached by a man-lifting kite
on the ridge lift), and the Sunken Library under the Frozen Lake (reached in a home-made diving bell).
Called from part1.py with its globals, like the parts. Facts must be true. Nothing here hints at what comes later."""


def add(G):
    say, n, run, goto, sett, toast, iff, opt, choose, mood = (G[k] for k in ("say", "n", "run", "goto", "sett", "toast", "iff", "opt", "choose", "mood"))
    actor = G["actor"]
    S, actors, steps, cast = (G[k] for k in ("S", "actors", "steps", "cast"))
    LEE, HAT = G["LEE"], G["HAT"]
    FM, FL, SR, SL = "gl-frostmoor", "gl-frozenlake", "gl-skyreef", "gl-sunken"
    HERE = ["g64", "g65"] + [f"g{i}" for i in range(100, 111)]  # Lee is in Frostmoor before the ice gorge, or back by Ami's boat once the roads are safe

    def with_kade(then, els):
        """Kade is with Lee on the first visit (Part 6); from the last battle on, only if he came back (glKadeWith)."""
        return [iff({"stage": ["g64", "g65"]}, then, [iff({"flag": "glKadeWith"}, then, els)])]

    cast.update({"haldis": "Haldis the ropewalker", "moss": "Moss"})

    # ---------------- Skyreef ----------------
    S["cliffEdge"] = [
        iff({"flag": "realm.skyreef"}, [
            choose("The kite is still rigged. Fly up to Skyreef?",
                   opt("Fly up", [n("Oyun takes the rope. Up Lee goes, through the fog and into the sunshine."), goto(SR, 5, 16, "up")]),
                   opt("Not now", [n("The gulls hang in the wind, waiting.")])),
        ], [
            mood("wonder"),
            n("At the edge of the cliffs the wind is so strong that Lee has to lean into it. Below him, a white sea of fog hides the real sea."),
            n("Right in front of his face, gulls hang in the air with their wings spread. Not flapping. Not falling. Just hanging there."),
            say(LEE, "The wind hits the cliff and has nowhere to go but up. That's ridge lift. The gulls are just sitting on it, like a chair."),
            n("Out past the edge, three flat-topped towers of rock poke up through the fog, bright in the sunshine. There are little huts on the middle one. And a thin line of smoke."),
            *with_kade([say("kade", "Somebody lives up there? How do they even get home?")], [n("Charlee looks at the huts. He looks at the gap. Then he looks at Lee, as if to say: no.")]),
            say(LEE, "With wind like this, you could fly a kite big enough to carry a person. People really did, about a hundred and twenty years ago: a train of big box kites, lifting a man up to look out over the hills."),
            choose("Build a kite big enough to lift Lee?",
                   opt("Build it", [run("kiteBuild")]),
                   opt("Not now", [n("Lee watches the gulls a while longer, working out the knots in his head.")])),
            mood(""),
        ]),
    ]
    S["kiteBuild"] = [
        mood("heroic"),
        n("Oyun lends an old felt cover and a bundle of birch poles. Lee lashes together three box kites, one behind the other, on one long rope."),
        say("oyun", "I hold the rope. When I pull twice, you come down. Two pulls. Say it."),
        say(LEE, "Two pulls."),
        n("The wind grabs the kites. The rope sings. Lee's boots leave the snow."),
        n("Charlee doesn't wait to be asked. He runs to the edge, spreads his big floppy ears, and glides up after Lee, looking extremely pleased with himself."),
        mood("wonder"), n("Up through the fog, cold and grey and wet. Then, all at once, sunshine."),
        n("Hands catch the rope and haul Lee in onto the grass. The middle tower. Skyreef."),
        sett(**{"realm.skyreef": True}),
        toast("Hidden realm found: Skyreef!"),
        goto(SR, 5, 16, "up"),
        run("skyLanding"),
    ]
    S["skyLanding"] = [
        mood("wonder"),
        n("The top of the rock tower is a meadow of short winter grass and dry tufts of sea thrift, in bright sunshine. In every direction there's nothing but fog, flat and white, like a tablecloth laid over the sea."),
        n("A tall woman with a coil of rope over each shoulder walks across a rope bridge without holding on."),
        say("haldis", "A kite! Nobody's come up by kite since my great-grandmother's day. I'm Haldis. Welcome to Skyreef. Mind the edges. They're very edgy."),
        say(LEE, "Why is it sunny up here, and all foggy down there?"),
        say("haldis", "You tell me, kite boy."),
        say(LEE, "Cold sea air, stuck under a layer of warm air. An inversion. The fog can't rise through the warm bit. It's soup under a lid."),
        say("haldis", "We call it the Lid. The Lid's down most days in winter, and up here the sun keeps us snug. Come up to the huts when you're ready. I could use clever hands."),
        mood(""),
    ]
    S["haldis"] = [
        mood("mystery"),
        iff({"flag": "glSkyBridge"}, [say("haldis", "Go and see the birds. Don't let the fulmars get you. They will try.")], [
            say("haldis", "The bridge to the bird stack. One of its ropes snapped in the last gale. I need it tied round the anchor stone, and it has to hold, because I'm walking on it."),
            choose("Which knot should Lee tie round the anchor stone?",
                   opt("A bowline", [run("skyBowline")]),
                   opt("A reef knot", [say("haldis", "A reef knot? That's for tying a bandage. Pull hard on one end and it can slip, or flip into a slip-knot. Try again."), run("haldis")]),
                   opt("A granny knot", [n("Lee ties it. Haldis gives it one tug. The whole thing slithers apart and drops in a heap."), say("haldis", "Your granny can keep that one."), run("haldis")])),
        ]),
    ]
    S["skyBowline"] = [
        mood("heroic"),
        n("Lee makes a little loop, brings the end up through it, round the back of the rope, and down through the loop again. The rabbit comes out of the hole, round the tree, and back down the hole."),
        say(LEE, "A bowline. It makes a loop that doesn't slip or tighten, even when you pull hard on it. Sailors and climbers use it."),
        n("Haldis bounces on the bridge. It holds."),
        say("haldis", "Ha! You're not just a kite on legs. Here. Every ropewalker on Skyreef has one."),
        n("She hands Lee a flat cap knitted in fog-white and sky-blue."),
        sett(glSkyBridge=True, glCapSkyreef=True),
        toast("Cap unlocked: Skyreef fog"),
    ]
    S["moss"] = [
        mood("wonder"),
        iff({"flag": "glMoss"}, [say("moss", "Remember: nobody steps on the yellow. Not even dogs.")], [
            say("moss", "STOP! Don't step on the yellow crust!"),
            n("Lee freezes with one boot in the air. Under it, the rock is covered in crinkly yellow and grey patches."),
            say("moss", "That's lichen. I look after it. It's two living things in one: a fungus, and a tiny green alga living inside it. The fungus makes the house. The alga makes food from sunlight. They share."),
            say(LEE, "Some lichens only grow about a millimetre a year. So a patch this big..."),
            say("moss", "...is hundreds of years old. Older than anyone. That's why nobody steps on the yellow."),
            n("Charlee, who had been about to sit on it, very carefully sits somewhere else."),
            sett(glMoss=True),
        ]),
    ]
    S["fulmar"] = [
        mood("funny"),
        iff({"flag": "glFulmar"}, [n("The fulmar glares at Charlee. Charlee does not go near it again.")], [
            n("On a ledge sits a fat grey-and-white seabird, puffed up like a cushion against the cold. Charlee goes over for a friendly sniff."),
            n("The bird opens its beak and spits a jet of stinky orange oil, all over Charlee's nose."),
            say(LEE, "A fulmar! They spit fishy stomach oil at anything that comes too close. The name comes from Old Norse: foul gull."),
            n("Charlee sneezes. Then he sneezes again. He will be sneezing, on and off, for about an hour."),
            sett(glFulmar=True),
        ]),
    ]
    S["guillemots"] = [
        n("Rows and rows of empty burrows dot the turf at the edge of the stack, like little front doors."),
        say("moss", "Puffin burrows. The puffins have all gone out to sea for the winter. Months on the open ocean, bobbing on the waves, and never once coming ashore. They'll be back in spring."),
    ]
    S["skyHat"] = [
        n("Tied to a post by the bird stack, flapping in the wind like a flag: a woolly hat knitted with little puffins."),
        say("haldis", "The birds' scarecrow wore that. The birds were not scared. Take it."), n(HAT),
        sett(**{"hat.skyreef": True}), toast("Hat for Loughlan: a puffin hat from Skyreef!"),
    ]
    S["skyDown"] = [
        n("Lee clips onto the kite line, and zips down through the fog to the cliffs. Charlee glides after him, still sneezing a little."),
        goto(FM, 28, 6, "left"),
    ]

    # ---------------- the Sunken Library ----------------
    S["clearIce"] = [
        iff({"flag": "realm.sunken"}, [
            choose("The diving bell is still on its tripod. Go down to the library?",
                   opt("Go down", [n("Down goes the bell, into the blue-green dark."), goto(SL, 13, 11, "up")]),
                   opt("Not now", [n("The library's dome sits far below, under the clear ice.")])),
        ], [
            mood("mystery"),
            n("In the middle of the lake the ice is perfectly clear, like a window. Lee lies down on his tummy and looks through it."),
            say(LEE, "Clear ice. It froze slowly, so the air bubbles had time to escape. White ice is full of tiny bubbles."),
            n("Far below, in the blue-green gloom, there's a roof. A domed stone roof, with a stone owl on the very top."),
            say("fisherwoman", "The old library. Long ago, before my grandmother's grandmother, the river backed up and the valley filled, and the lake came up over the town. Nobody's ever been down. Too deep. Too cold."),
            say(LEE, "Unless we take our own air down with us."),
            choose("Build a diving bell?",
                   opt("Build it", [run("sunkBell")]),
                   opt("Not now", [n("Lee taps the ice twice, as if knocking on the library door. Later.")])),
            mood(""),
        ]),
    ]
    S["sunkBell"] = [
        mood("wonder"),
        n("The camp's biggest cooking pot, turned upside down, weighted with stones, with a little bench lashed inside. Lee and Old Saran cut a big square hole in the ice and rig a tripod over it."),
        say(LEE, "Push a cup upside down into water and the air stays trapped inside it. This is the same thing, only bigger. Edmond Halley, the comet man, built a diving bell more than three hundred years ago, and sent barrels of fresh air down to it."),
        *with_kade([say("kade", "And if it all goes wrong?")], [say("saran", "And if it all goes wrong?")]),
        say(LEE, "Then you pull me up. Fast. Three tugs."),
        n("Down goes the bell, with Lee on the bench and Charlee squashed in beside him, not at all happy about it. As they sink, the water creeps up inside, and their little pocket of air gets smaller."),
        say(LEE, "The water's squeezing our air smaller, the deeper we go. About ten metres down, it's squashed to half. That's Boyle's law."),
        n("Everything turns blue-green. The orange trim on Lee's hoodie looks brown."),
        say(LEE, "Water soaks up red light first. Deep down, everything looks blue."),
        n("The bell settles on the stones beside the library's great dome. There's a round doorway, open. Lee holds his breath, ducks under the bell's rim with Charlee, and comes up inside the dome."),
        n("The ground floor is flooded. But up on the gallery, where the shelves are, it's dry: a pocket of air was trapped under the dome when the valley flooded, squashed small, just like theirs. The whole library is one big diving bell."),
        choose("The air in here is very old. Before breathing it...",
               opt("Light a candle and see if it burns", [run("sunkCandle")]),
               opt("Just breathe. It's fine.", [n("Charlee sits down in the doorway and won't come in. Lee thinks again."), run("sunkCandle")])),
    ]
    S["sunkCandle"] = [
        n("Lee lights a stub of candle from his tool belt. The flame stands up tall and steady."),
        say(LEE, "If the air had no good left in it, the flame would shrink and go out. It's burning fine. A candle's not a perfect test, though. We won't stay long."),
        sett(**{"realm.sunken": True}),
        toast("Hidden realm found: the Sunken Library!"),
        goto(SL, 13, 11, "up"),
        n("Shelves and shelves, all the way round the dome. And on the shelves, not books but jars: thousands of fat clay jars, every lid sealed with wax."),
    ]
    S["jars"] = [
        say(LEE, "Every book sealed in a jar. And look at the shelves. The wood's perfect."),
        say(LEE, "Cold, dark, fresh water. Nothing much rots down here. The shipworms that eat old wrecks in the sea can't live in fresh water."),
    ]
    S["atlas"] = [
        mood("mystery"),
        iff({"flag": "glAtlas"}, [n("The old atlas lies open on the reading table, exactly where Lee left it.")], [
            n("On the reading table, one jar has been opened, long ago, and sealed again with a plug of wax. Inside, rolled tight: an atlas of Haloria, drawn by hand."),
            n("The rivers are in blue ink, the mountains in little brown hills, and in the corner there's a compass rose with an owl in the middle."),
            say(LEE, "Somebody drew every bend of every river. This must have taken years."),
            n("At the bottom of the jar, wrapped in oilcloth: a tiny brass owl, made to pin on a cap."),
            sett(glAtlas=True, glCapSunken=True),
            toast("Cap unlocked: Library owl"),
        ]),
    ]
    S["sunkHat"] = [
        n("One jar on the bottom shelf is labelled, in neat old writing: KNITTING, VARIOUS. Inside, bone dry after all this time: a soft grey woolly hat with a bobble."),
        say(LEE, "Loughlan is going to lose his mind."), n(HAT),
        sett(**{"hat.sunken": True}), toast("Hat for Loughlan: the librarian's hat!"),
    ]
    S["sunkUp"] = [
        n("Three tugs on the rope. Up goes the bell, out of the blue, into the white, and strong arms haul them out onto the ice."),
        *with_kade([say("kade", "You were down there ages! Was it worth it?"), say(LEE, "Kade. It was a library. Under a lake.")],
                   [say("saran", "You were down there ages! Was it worth it?"), say(LEE, "It was a library. Under a lake.")]),
        goto(FL, 18, 13, "up"),
    ]

    # ---------------- who stands where ----------------
    actors.extend([
        actor("hd-cliff", FM, 29, 6, "glint", [run("cliffEdge")], {"stage": HERE, "flag": "glOyun"}, "The cliff edge"),
        actor("haldis", SR, 15, 8, "fisher", [run("haldis")], None, "Haldis the ropewalker"),
        actor("hd-rope", SR, 22, 9, "glint", [run("haldis")], {"not": "glSkyBridge"}, "A snapped bridge rope"),
        actor("moss", SR, 25, 13, "kid", [run("moss")], None, "Moss"),
        actor("hd-fulmar", SR, 27, 15, "glint", [run("fulmar")], None, "A grumpy seabird on a ledge"),
        actor("hd-guille", SR, 24, 16, "glint", [run("guillemots")], None, "Little burrows"),
        actor("hd-skyhat", SR, 26, 16, "glint", [run("skyHat")], {"not": "hat.skyreef"}, "A post by the bird stack"),
        actor("hd-ice", FL, 18, 11, "glint", [run("clearIce")], {"stage": HERE}, "Clear ice"),
        actor("hd-atlas", SL, 10, 3, "glint", [run("atlas")], None, "The reading table"),
        actor("hd-sunkhat", SL, 3, 10, "glint", [run("sunkHat")], {"not": "hat.sunken"}, "A jar on the bottom shelf"),
    ])
    steps.extend([
        {"map": SR, "at": [5, 17], "do": [run("skyDown")]},
        {"map": SL, "at": [13, 12], "do": [run("sunkUp")]},
    ])
    G["looks"].extend([
        {"map": SL, "tile": "shelf", "do": [run("jars")]},
        {"map": SL, "tile": "water", "do": [n("The pool where the bell came up. The water is dark, and very, very still.")]},
        {"map": SR, "tile": "flowers", "do": [n("Dry tufts of sea thrift, and crusts of yellow lichen.")]},
    ])
