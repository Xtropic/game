"""God Lee, Part 2 "The tea shop on Cloudspire": the sky-ferry, Nan Tilly, chores, choosing a creature kind, Kade and Pip,
Charlee's glide, the letter home, the Grand Clash, Nan's sacrifice and Lee's first chosen change (Spark).
Called from part1.py with its globals (helpers, S, actors, steps, zones, looks, objectives, goals, cast, battles).
Facts must be true. No line may hint at what comes later (Kade's lie is shown, never explained)."""


def add(G):
    say, n, stage, run, fade, goto, sett, toast, mood, iff, opt, choose, sfx = (G[k] for k in (
        "say", "n", "stage", "run", "fade", "goto", "sett", "toast", "mood", "iff", "opt", "choose", "sfx"))
    actor, unit = G["actor"], G["unit"]
    S, actors, steps, zones, objectives, goals, cast = (G[k] for k in ("S", "actors", "steps", "zones", "objectives", "goals", "cast"))
    LEE, CHARLEE = G["LEE"], G["CHARLEE"]
    FY, CS, TS, TR, AR = "gl-ferry", "gl-cloudspire", "gl-teashop", "gl-skytrail", "gl-arena"

    cast.update({"nan": "Nan Tilly", "kade": "Kade", "pip": "Pip", "brakk": "Brakk", "wren": "Keeper Wren", "fen": "Fen Spindle",
                 "liftman": "The lift keeper", "herald": "The Clash herald", "trooper": "Armada trooper"})

    objectives.update({
        "g20": "Talk to Daddy at the ferry rail.",
        "g20?glEgg": "Walk down the gangplank (the right-hand end of the deck).",
        "g21": "Find the tea shop, on the west side of Cloudspire's old square. \"Ask for the tea.\"",
        "g22?glNextLeaves": "Nan's last chore: catch leaves on the sky trail (south-west of the tea shop).",
        "g22?glNextPour": "Nan's next chore: pour the tea (the big teapot in the tea shop).",
        "g22?glNextSweep": "Nan's next chore: sweep the tea shop floor. Then catch leaves on the sky trail.",
        "g22": "Nan's first chore: sweep the tea shop floor. Then pour the tea, then catch leaves on the sky trail.",
        "g23": "See Keeper Wren in the creature garden, far west of the old square.",
        "g24": "Someone's racing sky-boats at the old pier, east of the old square.",
        "g25": "Nan wants you at the far end of the sky trail.",
        "g26": "Go back to the tea shop for the night.",
        "g27": "The Grand Clash! Go to the arena, north of the old square.",
        "g29": "Rest at the tea shop.",
    })
    goals.update({
        "g20": {FY: [12, 4], FY + "?glEgg": [15, 4]},
        "g21": {CS: [8, 11], TS: [5, 3]},
        "g22": {TS + "?!glChoreSweep": [2, 6], TS + "?!glChorePour": [8, 3], TS: [5, 7], CS + "?glChoreLeaves": [8, 11], CS: [3, 21], TR + "?glChoreLeaves": [0, 6], TR: [15, 6]},
        "g23": {TS: [5, 7], CS: [3, 14]},
        "g24": {TS: [5, 7], CS: [30, 12]},
        "g25": {TS: [5, 7], CS: [3, 21], TR: [29, 6]},
        "g26": {TR: [0, 6], CS: [8, 11], TS: [2, 5]},
        "g27": {TS: [5, 7], CS: [16, 7], AR: [10, 8]},
        "g29": {CS: [8, 11], TS: [2, 5]},
    })

    # ---------------- the sky-ferry ----------------
    S["toFerry"] = [
        fade("A week later. The sky-ferry to Cloudspire."),
        sett(light="day"),
        stage("g20"),
        goto(FY, 6, 5, "right"),
        mood("road"),
        n("The sky-ferry hums under a fat grey balloon. Below it, the clouds go on for ever, like a sea of mashed potato."),
        mood("tender"), n("In Lee's bag there are two things he didn't pack."),
        n("A crayon drawing from Jude: Lee and Charlee, with an enormous gold sun all around them. The sun has a face. The face is Jude's."),
        n("And a note, folded very small, in Orla's tidy handwriting."),
        say("mum", "Small print. One: eat vegetables. Two: we are proud of you. Three: you are allowed to be scared. Four: come home."),
        n("Lee reads it three times. Then he puts it in his top pocket, the one with the button."),
    ]
    S["ferryDad"] = [
        iff({"stage": "g20", "not": "glEgg"}, [
            mood("family"),
            n("Daddy is leaning on the rail, watching the clouds."),
            say("dad", "Lee. Can I tell you something I've never told anyone? Not even Orla."),
            say(LEE, "Is it about the burping?"),
            say("dad", "It is not about the burping. It's my dreams. My two big dreams. Ever since I was your age."),
            say("dad", "I want to eat the biggest egg in the world."),
            n("Charlee's ears go up. Eggs are one of his favourite things."),
            say("dad", "I tried an ostrich egg once. Took me all afternoon. Still wasn't enough."),
            say(LEE, "An ostrich egg weighs about as much as two dozen hen's eggs. It's the biggest egg of any bird alive."),
            say(LEE, "But the biggest egg ever laid belonged to the elephant bird, on Madagascar. It's extinct now. One of its eggs held as much as about a hundred and fifty hen's eggs."),
            n("Daddy stares out at the clouds. His eyes have gone shiny."),
            say("dad", "A hundred and fifty. One day, Lee. One day."),
            n("Then Daddy goes slowly green, leans over the rail, and is sick into a cloud. Which rather spoils the moment."),
            say("dad", "...Don't tell Orla."),
            say(LEE, "You said two dreams. What's the other one?"),
            say("dad", "The other one is... delicate. I want to slap a bald man on the head. Very hard. Just once. With his permission, obviously."),
            say("dad", "There's something about a shiny head, Lee. It calls to you."),
            sett(glEgg=True),
        ], [say("dad", "I'm fine. I'm absolutely fine. Is the ferry still swaying? It's swaying.")]),
    ]
    S["ferryLand"] = [
        iff({"flag": "glEgg"}, [run("lift")], [n("The gangplank's still up. Daddy's at the rail.")]),
    ]
    S["lift"] = [
        fade("Cloudspire."),
        goto(CS, 16, 21, "up"),
        mood("tension"),
        n("Cloudspire is a mountain so tall its top pokes out above the clouds. A wooden lift on a cable hauls you up the last bit, rattling, with nothing underneath but sky."),
        n("Halfway up, the lift stops with a jerk and swings. Lee grips the rail. He can't make his hands let go."),
        say("liftman", "Just the counterweight catching up, son. Happens every trip."),
        choose("Lee's frozen. What does he do?",
               opt("Look at the machinery, not the drop", [
                   n("Lee stares at the cable wheel. A big stone counterweight is coming down on the other side as the lift goes up."),
                   say(LEE, "The counterweight balances the lift, so the motor only has to lift the difference. It's a giant pulley. It's just science. Science doesn't fall."),
                   sett(glLiftScience=True),
               ]),
               opt("Close his eyes and hold Charlee", [
                   n("Lee shuts his eyes and buries his face in Charlee's fur. Charlee smells of biscuits and sunshine. The lift starts again."),
                   sett(glLiftHug=True),
               ])),
        mood("tender"), n("The lift clunks to a stop at the top. Daddy hugs Lee so hard his cap falls off, gives Charlee a sausage, and heads back down for the next ferry home."),
        say("dad", "Write every week. Eat something green. Don't fly anything you built."),
        mood(""),
        stage("g21"),
    ]

    # ---------------- Nan Tilly ----------------
    S["nanMeet"] = [
        mood("nan"),
        n("The tea shop is tiny and crowded with teapots. Behind the counter is a very small, very old lady with eyes as sharp as pins."),
        say("nan", "We're closed."),
        say(LEE, "The sign says open."),
        say("nan", "The sign's an optimist. What do you want?"),
        n("Lee takes a deep breath."),
        say(LEE, "I'd like to ask for the tea."),
        n("She goes very still. Then she looks at Charlee, for a long time. Charlee sneezes, and a tiny gold spark pops out of his nose."),
        say("nan", "Well. Well, well. It's been sixty years since anyone asked for the tea."),
        say("nan", "I'm Tilly. Nan Tilly, to anyone who stays longer than a cup. I'm a Lightkeeper. The last one, as it happens."),
        say(LEE, "What's a Lightkeeper?"),
        say("nan", "Someone who looks after the Old Light. The light that's in every living thing. You've got rather a lot of it, all of a sudden, haven't you?"),
        say(LEE, "It came out when Skarra tried to take Charlee. I couldn't stop it. I broke the town well."),
        say("nan", "Then lesson one. An old saying: holding on to anger is like grabbing a hot coal to throw at someone. You're the one who gets burned."),
        say(LEE, "People say the Buddha said that. But it's really from a book by a monk called Buddhaghosa, written nearly a thousand years after the Buddha."),
        n("Nan Tilly blinks. Then she laughs, a short surprised bark."),
        say("nan", "Oh, you'll do. True either way. Now. Lesson two. The broom's in the corner."),
        stage("g22"),
    ]
    S["nan"] = [
        mood("home"),
        iff({"stage": "g22"}, [say("nan", "Chores first, questions later. Broom, teapot, leaves.")], [
            iff({"stage": "g23"}, [say("nan", "Go and see Wren in the garden. Every Lightkeeper needs friends who aren't people.")], [
                iff({"stage": ["g24", "g25"]}, [say("nan", "Off you go. And don't fall off anything. The mountain's very high and I'm very old.")], [
                    iff({"stage": "g27"}, [say("nan", "The Clash is at the arena. Win or lose, come back for tea.")],
                        [say("nan", "Kettle's on. It's always on.")]),
                ]),
            ]),
        ]),
    ]
    S["choreSweep"] = [
        mood("funny"),
        iff({"stage": "g22", "not": "glChoreSweep"}, [
            n("Nan watches from the counter."),
            say("nan", "Circles. Big ones. Left hand leading. Now the right. Don't hurry. Hurrying is how dust wins."),
            n("Lee sweeps in circles until his arms ache. Round, and round, and round."),
            sett(glChoreSweep=True), run("choreDone"),
        ], [n("The floor is very clean. Lee is very tired.")]),
    ]
    S["chorePour"] = [
        mood("mystery"),
        iff({"stage": "g22", "not": "glChorePour"}, [
            say("nan", "Fill every cup on that table. Spill a drop and you start again."),
            n("Lee tips the pot slowly. Tea dribbles down the outside of the spout and drips onto the table."),
            say("nan", "Again."),
            choose("How should Lee pour?",
                   opt("Slower and more carefully", [
                       n("Slower is worse. The tea creeps round the lip of the spout and runs down the outside of the pot."),
                       say(LEE, "It's the teapot effect! A slow stream clings to the spout. You have to pour faster, so it leaves the lip cleanly."),
                       n("He tips it firmly. A clean arc of tea, straight into the cup."),
                   ]),
                   opt("Firmly, in one smooth tip", [
                       n("A clean arc of tea, straight into the cup."),
                       say(LEE, "If you pour slowly, the tea clings to the spout and dribbles. A faster stream leaves the lip cleanly. Scientists actually study this. They call it the teapot effect."),
                   ])),
            say("nan", "Hmm. Every cup. Not a drop."),
            sett(glChorePour=True), run("choreDone"),
        ], [n("Six cups of tea, all full. Charlee is eyeing the biscuits.")]),
    ]
    S["choreLeaves"] = [
        mood("mystery"),
        iff({"stage": "g22", "not": "glChoreLeaves"}, [
            n("Wind-bent trees lean out over the clouds. Their leaves come spinning down in the breeze."),
            n("Nan's instructions: catch twenty leaves before they touch the ground. Lee grabs at one. It flips away. And another. And another."),
            choose("The leaves keep dodging him. What does Lee try?",
                   opt("Watch where they'll be, not where they are", [
                       n("A leaf doesn't fall straight. It flutters and tumbles, side to side, because it's so light and flat that the air keeps tipping it from side to side as it falls."),
                       n("Lee stops grabbing and starts watching. He puts his hand where the leaf will be. It drops in, like it was posted."),
                   ]),
                   opt("Grab faster", [
                       n("Faster just means missing faster. Lee stops, puffs, and watches one fall all the way down. Side to side. Side to side."),
                       n("Next time, he puts his hand where the leaf is going. It drops in, like it was posted."),
                   ])),
            n("Time to try it for real."),
            {"minigame": "leaves"},
            n("Charlee caught three more, and ate them."),
            sett(glChoreLeaves=True), run("choreDone"),
        ], [n("Leaves are spinning down off the trees. Lee could catch them in his sleep now.")]),
    ]
    S["choreDone"] = [
        {"add": {"glChores": 1}},
        iff({"flag": "glChorePour", "not": "glChoreSweep"}, [sett(glNextSweep=True)]),
        iff({"flag": "glChoreSweep", "not": "glChorePour"}, [sett(glNextPour=True)]),
        iff({"flag": ["glChoreSweep", "glChorePour"]}, [sett(glNextLeaves=True)]),
        iff({"atLeast": {"glChores": 2}, "not": "glChoreRealised"}, [run("choreRealise")]),
        iff({"atLeast": {"glChores": 3}}, [run("choresAll")]),
    ]
    S["choreRealise"] = [
        mood("wonder"),
        n("Halfway through, Lee stops. He looks at his hands."),
        say(LEE, "Wait. The circles. The steady pour. The watching. It's not chores, is it? It's training. Balance, control, timing."),
        n("Back at the shop, Nan Tilly puts down her cup with a clink."),
        say("nan", "Most of them don't work that out till the ninth chore."),
        n("She smiles into her tea, just a little."),
        sett(glChoreRealised=True),
    ]
    S["choresAll"] = [
        say("nan", "All done? Good. Then you've earned a friend. Go and see Wren in the creature garden. West, past my roses."),
        stage("g23"),
    ]

    # ---------------- choosing a creature kind ----------------
    def kind(label, key, species, name, line, science):
        return opt(label, [
            say(LEE, line), say("wren", science),
            sett(glKind=key, **{"found.kind": True}),
            {"kith": {"species": species, "level": 2, "id": "gl-starter", "name": name, "temperament": "curious"}},
            n(f"{name} joins Lee's team."),
        ])
    S["wren"] = [
        iff({"stage": "g23", "not": "glKind"}, [
            mood("wonder"),
            n("The creature garden is full of rustling and chirping. A tall woman in muddy boots is feeding something that is mostly legs."),
            say("wren", "You're Tilly's new one? I'm Wren. I keep the creatures. All of them, all kinds."),
            say("wren", "Every Lightkeeper has a kind of creature they understand best. Not because the others don't matter, but because nobody can be best at everything. So. Which kind are you?"),
            choose("Which kind of creature will Lee specialise in?",
                   kind("Bugs: insects, spiders, isopods", "bugs", "glass-delver", "Clicker",
                        "Bugs. Definitely bugs. Insects, beetles, woodlice, everything with too many legs.",
                        "Good choice. There are more kinds of beetle than any other animal. Here: a click beetle. Flip it on its back and it jumps right way up with a snap."),
                   kind("Whiskers: furry, warm-blooded critters", "whiskers", "reedcat", "Burdock",
                        "Whiskers. Fluffy, warm-blooded, a bit bitey.",
                        "Like mammals, they make milk for their young. And every mammal has hair, you know. Even whales have a few whiskers. This thornpup's an orphan. Not all thornpups are grumpy like the ones on the cliff path: raised kindly, they're as soft as kittens. She's yours."),
                   kind("Scalies: reptiles and amphibians", "scalies", "fen-wadeskin", "Newtly",
                        "Scalies. Like Mango, my turtle at home.",
                        "Like a newt, this one starts life in water and grows lungs later. And like a newt, it can regrow a lost leg, bones and all."),
                   kind("Sky: feathered fliers", "sky", "mistwing", "Updraft",
                        "Sky creatures. Anything with feathers.",
                        "Like birds, they have bones that are hollow, braced inside like a bridge. And birds are living dinosaurs, you know. This little one rides warm air without flapping.")),
            say("wren", "From now on, that kind will trust you more easily than anyone. You'll find them, catch them and raise them better than other people can."),
            say("wren", "Now off you go. I heard there's a boy at the docks racing sky-boats who could use some beating."),
            mood(""),
            stage("g24"),
        ], [say("wren", "Wild creatures live along the sky trail. Calm them, and they might join you.")]),
    ]

    # ---------------- Kade, Pip and the sky-boat race ----------------
    S["kade"] = [
        iff({"stage": "g24", "not": "glRace"}, [
            mood("kade"),
            n("A boy about Lee's age is upside down under a little sky-boat with a spanner in his teeth. He rolls out, grinning, oil on his nose."),
            say("kade", "You're the lightbulb kid! Everyone's talking about you. I'm Kade. Fastest pilot on the mountain. Second fastest. Depends who's asking."),
            n("A tiny girl peeps round his legs. She sees Charlee and her mouth falls open."),
            say("pip", "Kade. KADE. It's a golden cloud. With a face."),
            say("kade", "That's my sister, Pip. She's in charge of me. Pip, that's a dog."),
            say("pip", "It's a golden cloud."),
            n("Charlee lies down and rolls over so Pip can rub his tummy. Pip has never been so happy in her life."),
            say("kade", "Race me round the spire? Loser buys the buns."),
            run("race"),
        ], [
            iff({"flag": "glRace"}, [say("kade", "Rematch any time, lightbulb. When Pip's finished with your dog. So, never.")]),
        ]),
    ]
    S["race"] = [
        mood("heroic"),
        n("Two little sky-boats, two seats each. Lee and Charlee in one, Kade in the other. Pip waves a flag that's bigger than she is."),
        n("Off they shoot round the spire. Kade is quicker on the turns. Halfway round, he's two lengths ahead."),
        choose("The way back runs past sunny cliffs and a cold, shady valley. Where does Lee steer?",
               opt("Over the dark rocks baking in the sun", [
                   n("The dark rock has been soaking up sunshine all morning. It warms the air above it, the warm air rises, and Lee's boat rides up on it like a lift."),
                   say(LEE, "A thermal! Warm air rises. Birds use them to soar without flapping!"),
                   n("Lee floats over Kade's head and wins by a nose. Charlee howls the whole way."),
                   sett(glRaceWon=True, glCapCloud=True),
               ]),
               opt("Through the cool, shady valley", [
                   n("The shady air is cold and heavy, and it sinks. Lee's boat sinks with it. Kade sails past on a warm updraft off the sunny rocks, laughing."),
                   say(LEE, "Cold air sinks, warm air rises. I knew that! I KNEW that!"),
               ])),
        iff({"flag": "glRaceWon"}, [
            mood("triumph"), say("kade", "Nobody's beaten me in a year! I'm buying the buns. I'm buying ALL the buns."),
        ], [
            say("kade", "Ha! Buns are on you, lightbulb. But you were quick for a first go. Really quick."),
        ]),
        n("They sit on the dock with their legs over the clouds and eat buns till it gets dark. Kade's funny, and brave, and always slightly in trouble. By the last bun it feels like they've been friends for ever."),
        say("kade", "Tomorrow, then? Same time. Pip insists. Pip's going to marry your dog. Oh, and Nan Tilly wants you. Far end of the sky trail, she said."),
        sett(glRace=True),
        stage("g25"),
    ]
    S["pip"] = [say("pip", "Golden cloud! GOLDEN CLOUD!"), n("Pip hugs Charlee round the neck. Charlee closes his eyes, blissful.")]

    # ---------------- the glide and the rule of the Light ----------------
    S["glide"] = [
        mood("wonder"),
        n("At the end of the trail, the ledge just stops. Below it there's nothing but cloud, a long, long way down. Nan Tilly is sitting on a rock with a flask of tea."),
        say("nan", "There you are. Look down."),
        say(LEE, "I'd rather not."),
        n("Charlee trots to the very edge. He looks back at Lee. He wags. Then his great floppy ears lift up in the wind, wider and wider, like two golden sails."),
        say(LEE, "Charlee, no. No no no. Don't you dare."),
        n("Charlee gets behind Lee, puts his head between Lee's knees, and stands up. Lee is on his back. Charlee jumps."),
        n("Lee screams all the way down. Charlee's ears catch the air and they glide, round and round, over the cloud tops, like a sycamore seed."),
        n("At the bottom, on a lower ledge, Lee rolls off into the grass. He's laughing so hard he can't breathe."),
        say(LEE, "His ears work like a parachute! They catch the air, the drag slows him down! Charlee, you GENIUS!"),
        n("Something in Lee's chest unknots, just a little. Heights don't feel quite so high."),
        fade("Back up the mountain path."),
        say("nan", "Now listen. This is the most important thing I'll ever tell you, so don't you dare forget it."),
        say("nan", "The Light can be drained out of places and creatures. That's what the grey ships do. But a person can only give their light away. Nobody can take it from you. Remember that."),
        say(LEE, "I'll remember."),
        say("nan", "Good. Tea, then bed."),
        mood(""),
        stage("g26"),
        sett(glGlide=True),
    ]

    # ---------------- night: homesick, and the letter ----------------
    S["night2"] = [
        iff({"stage": "g26"}, [
            fade("Night on Cloudspire."),
            sett(light="night"),
            mood("tender"),
            n("Cloudspire at night is cold, and enormous, and very quiet. Lee lies on the little bed in the back of the tea shop and misses home so much it aches."),
            n("He writes a letter to Orla. Then another to Jude, with a drawing of a click beetle. He doesn't send either of them."),
            n("Charlee climbs up and lies across Lee's feet like a hot-water bottle with fur. Somehow, that helps."),
            fade("Morning."),
            sett(light="day"),
            n("A letter has come up on the first lift. Orla's handwriting."),
            say("mum", "Daddy says there's a big tournament up there, the Grand Clash, and you're in it. Jude has heard. Jude has not stopped shouting. Do you want us to come and watch? Say the word and we'll be on the ferry."),
            choose("Should the family come to watch the Grand Clash?",
                   opt("\"Yes! Bring everyone!\"", [
                       n("Lee writes back in big letters: YES. He draws Jude a picture of the arena with a seat marked JUDE."),
                       sett(glFamilyCome=True),
                   ]),
                   opt("\"Better stay home, where it's safe.\"", [
                       n("Lee writes back: Better not. It might get rough. I'll tell you everything. He stares at the paper for a long time before he folds it."),
                       sett(glFamilyHome=True),
                   ])),
            mood(""),
            stage("g27"),
        ]),
    ]
    S["teaBed"] = [
        iff({"stage": "g26"}, [run("night2")], [
            iff({"stage": "g29"}, [run("part2End")], [n("Lee's bed, in the back of the tea shop. He's not tired yet.")]),
        ]),
    ]

    # ---------------- the Grand Clash ----------------
    S["judeCam"] = [
        mood("jude"),
        iff({"flag": "glFamilyCome", "not": "glJudeCam"}, [
            n("Jude has a camera round his neck and is taking photos of absolutely everything. A pigeon. A bin. His own thumb."),
            say("jude", "Smile, you fellows! Say crumpets!"),
            n("Click. Jude looks at the picture and frowns."),
            say("jude", "I say. That pigeon has sat on Kade's head. Blithering old buffoon of a bird."),
            say("kade", "Oi! Shoo, pigeon! That's my best hair!"),
            sett(glJudeCam=True),
        ], [say("jude", "You'll win, old chap. I'd wager my best biscuit.")]),
    ]
    S["clash"] = [
        iff({"stage": "g27", "not": "glClash1"}, [
            mood("hope"),
            n("The arena is packed. Flags snap in the wind. Somewhere a band is playing the same tune slightly wrong, over and over."),
            iff({"flag": "glFamilyCome"}, [
                n("In the front row, Orla is holding Loughlan, who is wearing a hat that belongs to a man three rows back. Daddy is eating something on a stick. Jude is standing on his seat, shouting LEE at the top of his lungs."),
            ], [
                n("Lee looks up at the stands. Thousands of faces, and not one of them is from home."),
            ]),
            say("herald", "Welcome to the Grand Clash! Our champion three years running, BRAKK, waits in the final for whoever survives!"),
            n("Up in the stands, Pip is sitting on Kade's shoulders, waving a little flag at Charlee."),
            say("herald", "First round! From Cloudspire, Fen Spindle and his famous fighting beetle! And from Puddlebrook... the lightbulb kid!"),
            say("fen", "Bugs are science, you know. Proper science. My beetle's going to science you right off the sand."),
            {"battle": "gl-clash1", "win": [
                say("fen", "Beaten. By a dog. I'm writing this down in my bug journal. Under 'humiliations'."),
                sett(glClash1=True, glCapClash=True), run("backstage"),
            ]},
        ], [
            iff({"flag": "glClash1", "not": "glClashDone"}, [run("backstage")]),
        ]),
    ]
    S["backstage"] = [
        mood("tender"),
        n("Between rounds, Lee goes looking for water and takes a wrong turn behind the stands."),
        n("There's Brakk, the champion. He's enormous, with arms like tree trunks. He's sitting on an upturned bucket, very carefully plaiting a little girl's hair with his huge, clumsy fingers."),
        say("brakk", "Over, under. Over, under. Hold still, Midge."),
        n("Brakk looks up and sees Lee seeing. He goes red right up to his ears."),
        say("brakk", "You didn't see this."),
        say(LEE, "See what?"),
        say("brakk", "...Good. See you on the sand, lightbulb. I won't go easy."),
        n("Kade appears at Lee's elbow, grinning."),
        say("kade", "Nobody's beaten him in three years. But I know a trick. Get him to charge, then dodge so he trips over the rope. It's not really cheating. Well. It's a bit cheating."),
        choose("How will Lee beat Brakk?",
               opt("Fight fair", [
                   say(LEE, "No tricks. If I win, I want it to count."),
                   sett(glBrakkFair=True),
                   {"battle": "gl-brakk", "win": [
                       n("Brakk goes down on one knee in the sand. Then he laughs, a huge rumbly laugh, and holds out an enormous hand."),
                       say("brakk", "Fair and square. Nobody's done that in three years. Friends, lightbulb?"),
                       say(LEE, "Friends."),
                       say("herald", "Your new Grand Clash champion... the lightbulb kid from Puddlebrook!"),
                       run("raid"),
                   ]},
               ]),
               opt("Use Kade's trick", [
                   say(LEE, "Okay. Just this once."),
                   sett(glBrakkTrick=True),
                   n("Lee waves his arms. Brakk charges. Lee dodges, and Brakk's boot catches the rope. He goes down like a falling wardrobe."),
                   {"battle": "gl-brakk-trick", "win": [
                       n("The crowd cheers. Brakk gets up slowly, spitting sand, and looks at the rope, and then at Lee."),
                       say("brakk", "That was a trick. I won't forget it, lightbulb. I won't forget it at all."),
                       say("herald", "Your new Grand Clash champion... the lightbulb kid from Puddlebrook!"),
                       run("raid"),
                   ]},
               ])),
    ]
    S["raid"] = [
        mood("armada"),
        n("The cheering stops. A shadow slides over the arena. Then another, and another."),
        n("Grey ships. Five of them, humming, hanging over the stands. Where their shadows fall, the flags go grey, the crowd's coats go grey, the sand goes grey."),
        sett(light="ash"),
        say("skarra", "There you are, lightbulb boy. Puddlebrook's very proud of you. They told everyone who'd listen where you'd gone."),
        n("Troopers drop on ropes into the stands. People scream and run."),
        iff({"flag": "glFamilyCome"}, [
            n("And Jude, who has never been scared of anything in his life, climbs straight over the barrier and marches into the middle of the arena shouting 'UNHAND MY LEE, YOU GREAT GREY TEAPOT!'"),
            n("Skarra looks down at Jude. Then up at Orla, white-faced in the front row with the baby. Then back at Lee. Something clicks behind her eyes."),
            say("skarra", "Well. Now I know what matters to you."),
            n("Daddy vaults the barrier, scoops Jude up under one arm like a rugby ball, and runs."), sett(glJudeSafe=True),
        ]),
        choose("Troopers are in the stands, and Skarra is heading for her ship. What does Lee do?",
               opt("Save the crowd", [
                   say(LEE, "Charlee! The stands!"),
                   sett(glSaveCrowd=True),
                   {"battle": "gl-armada", "win": [
                       n("The troopers are tangled in their own ropes. Families are getting out by the far gate. Above, Skarra's ship turns away into the clouds."),
                       run("nanShield"),
                   ]},
               ]),
               opt("Chase Skarra", [
                   say(LEE, "She's getting away! Charlee, come on!"),
                   sett(glChaseSkarra=True),
                   {"battle": "gl-skarra-chase", "win": [
                       n("Skarra leaps for a rope ladder and is hauled up into her ship. But a scrap of map tears off in Lee's hand: a coastline, and a ring drawn round a town on a shell."),
                       sett(glClue=True),
                       say(LEE, "A clue! But the crowd..."),
                       run("nanShield"),
                   ]},
               ])),
    ]
    S["nanShield"] = [
        mood("tension"),
        n("The biggest grey ship is turning. A huge grey needle on its nose swings round and points at the stands, where people are still packed in, and starts to glow."),
        n("And a very small old lady with a flask of tea walks out into the middle of the arena, and puts it down carefully on the sand."), sett(glNanDome=True),
        say("nan", "Not today, thank you."),
        n("Nan Tilly lifts her hands. Light pours out of her, gold and white, and spreads over the stands like a great glass dome. The grey beam hits it, and breaks, and scatters into nothing."),
        n("The dome holds. And holds. Nan's knees shake. The light gets thinner. Thinner."),
        n("The grey ships give up and slide away into the clouds."),
        n("The dome flickers out. Nan sits down very suddenly on the sand, with tea down her front."),
        sett(light="dusk", glPipGone=True),
        say(LEE, "Nan! Nan, are you all right?"),
        say("nan", "I'm fine, dear. I'm perfectly fine. I'm just... ordinary now."),
        say("nan", "That was the last of it. My light. All of it. I gave it away."),
        n("In the chaos, nobody saw Skarra's troopers in the tea shop. Nan's old Lightkeeper journal, the one she kept under the counter, is gone."),
        n("And when Kade comes running back across the empty arena, he's alone."), sett(glKadeAlone=True),
        say("kade", "Pip. I can't find Pip. She was right behind me. She was RIGHT behind me."),
        sett(**{"glClashDone": True, "cloudspire.hush": True}),  # the city goes indoors (city_cloudspire.py)
        run("spark"),
    ]
    S["spark"] = [
        fade("That night. The ruins of the arena."),
        sett(light="night", glClashNight=True),
        mood("sad"),
        n("Lee sits in the broken arena by a little fire. Charlee is pressed against his side. He keeps seeing Nan sitting on the sand. He keeps seeing Kade's face."),
        say(LEE, "If I'd been stronger. If I'd been faster. If I'd been better at it."),
        n("Nan Tilly lowers herself down beside him with a groan. She hands him a cup of tea. It's lukewarm. She can't heat it with her hands any more."),
        mood("nan"), say("nan", "The Stoics had a saying. Some things are up to us, and some things are not. What we think, what we choose, what we do: up to us. Everything else: not."),
        say("nan", "You didn't choose the grey ships. You didn't choose my choice. You only get to choose what you do next."),
        n("Lee looks at the pieces of a broken mirror lying in the sand. The firelight catches one of them and throws a bright spot onto the wall."),
        mood("wonder"), n("He picks it up. Tilts it. The spot moves. He tilts it more. The spot swings twice as far as he tilts it."),
        say(LEE, "The angle the light comes in at is the angle it bounces off at. Always. So if I know the angle, I can aim it. Anywhere."),
        say(LEE, "It's not about making more light. It's about pointing it."),
        n("He holds out his hand. He doesn't wait to be scared, or angry. He just chooses."),
        n("Light comes. Not a flood this time. A small, steady, golden glow on his palm, like a candle that does what it's told. It flickers along his fingers and over his cap and into his hair, and every bit of it is his."),
        sett(glLight=2, glSpark=True),
        say("nan", "There. That's not a burst. That's a choice. That's Spark."),
        toast("Lee can become Spark: a chosen form, stronger and steady."),
        n("Across the fire, Kade sits with his knees up and his face hidden."),
        say(LEE, "Kade. We'll find Pip. I promise. We'll get her back."),
        say("kade", "She's... she's all right. She's with our aunt. She ran to our aunt's. She does that."),
        say(LEE, "Oh! Oh, thank goodness. That's brilliant."),
        say("kade", "Yeah. Brilliant."),
        mood(""),
        stage("g29"),
    ]
    S["part2End"] = [
        fade("Morning."),
        sett(light="day", glClashNight=False),
        mood("tender"),
        n("In the morning, the whole mountain smells of smoke and tea."),
        say("nan", "The grey's not going to stop, Lee. Not now they know about you. We need somewhere to stand. Somewhere with a light in it."),
        say(LEE, "Like what?"),
        say("nan", "There's an old lighthouse on the far edge of Cloudspire. Nobody's lit it in a hundred years. Pack your things."),
        run("toLighthouse"),
    ]

    # ---------------- wild creatures on the sky trail ----------------
    S["wildTrail"] = [
        mood("funny"),
        iff({"flag": "glKind", "not": "glWild1"}, [
            n("Something whirrs out of the leaves. Three somethings. Puffwings: fluffy, cross and very territorial."),
            {"battle": "gl-wild-cloud", "win": [
                n("The puffwings flap off in a huff. One of them stays on a branch, watching Lee with its head on one side."),
                say(LEE, "Hello. Hungry? I've got half a bun."),
                n("It thinks about it. Then it hops onto Lee's cap and stays there."),
                {"kith": {"species": "mistwing", "level": 2, "id": "gl-puffwing", "name": "Puff", "temperament": "skittish"}},
                n("Puff joins Lee's team."),
                sett(glWild1=True),
            ]},
        ]),
    ]

    # ---------------- who stands where ----------------
    actors.extend([
        actor("dad-ferry", FY, 12, 4, "dad", [run("ferryDad")], {"stage": "g20"}),
        actor("nan", TS, 5, 3, "nan", [run("nan")], {"stage": ["g22", "g23", "g24", "g25", "g26", "g27", "g29"]}),
        actor("nan-meet", TS, 5, 3, "nan", [run("nanMeet")], {"stage": "g21"}),
        actor("broom", TS, 2, 6, "glint", [run("choreSweep")], {"stage": "g22", "not": "glChoreSweep"}, "A broom"),
        actor("teapot", TS, 8, 3, "glint", [run("chorePour")], {"stage": "g22", "not": "glChorePour"}, "The big teapot"),
        actor("wren", CS, 3, 14, "wren", [run("wren")], {"stage": ["g23", "g24", "g25", "g26", "g27", "g29"]}),
        actor("kade", CS, 30, 12, "kade", [run("kade")], {"stage": ["g24", "g25", "g26"]}),
        actor("pip", CS, 28, 13, "pip", [run("pip")], {"stage": ["g24", "g25", "g26"]}),
        actor("kade-clash", AR, 15, 13, "glint", [say("kade", "Go on, lightbulb! Pip's cheering for you. Well. For the dog.")], {"stage": "g27", "not": "glPipGone"}, "Kade and Pip"),  # painted among the crowd, Pip on his shoulders
        actor("kade-alone", AR, 12, 13, "kade", [n("Kade keeps looking round the empty stands.")], {"stage": "g27", "flag": "glKadeAlone", "not": "glClashNight"}),
        actor("kade-fire", AR, 7, 9, "kade", [n("Kade keeps looking round the empty stands.")], {"stage": ["g27", "g29"], "flag": "glClashNight"}),
        actor("nan-dome", AR, 10, 9, "nan", [n("Nan is looking at her hands.")], {"stage": "g27", "flag": "glNanDome", "not": "glClashNight"}),
        actor("nan-fire", AR, 9, 12, "nan", [n("Nan is looking at her hands.")], {"stage": ["g27", "g29"], "flag": "glClashNight"}),
        actor("jude-clash", CS, 15, 9, "jude", [run("judeCam")], {"stage": "g27", "flag": "glFamilyCome"}),
        actor("liftman", CS, 17, 22, "fisher", [say("liftman", "Lift's for going down. You've only just come up.")], {"stage": ["g21", "g22", "g23", "g24", "g25", "g26", "g27"]}, "The lift keeper"),
        actor("brakk-town", CS, 19, 13, "brakk", [say("brakk", "Grand Clash, lightbulb. I'll see you on the sand.")], {"stage": ["g24", "g25", "g26"]}),
        actor("fen-town", CS, 4, 15, "fen", [say("fen", "Did you know beetles are a quarter of all known animal species? A QUARTER. Respect the beetle.")], {"stage": ["g23", "g24", "g25", "g26"]}),
        actor("trooper-ruin", AR, 6, 6, "glint", [n("A grey trooper's helmet, dented. Lee kicks it. It doesn't help, but it doesn't hurt either.")], {"stage": "g29"}, "A helmet"),
    ])
    steps.extend([
        {"map": FY, "at": [15, 4], "do": [run("ferryLand")]},
        {"map": FY, "at": [15, 5], "do": [run("ferryLand")]},
        {"map": CS, "at": [8, 11], "do": [goto(TS, 5, 6, "up")]},
        {"map": TS, "at": [5, 7], "do": [goto(CS, 8, 12, "down")]},
        {"map": CS, "at": [16, 8], "when": {"stage": "g27"}, "do": [goto(AR, 10, 14, "up")]},  # on the day of the Clash the gates stand open: he walks in, as through any other door
        {"map": CS, "at": [16, 23], "do": [n("The lift only goes down. Lee's not going down. Not yet.")]},
        {"map": CS, "at": [3, 21], "when": {"stage": ["g22", "g23", "g24", "g25", "g26", "g27", "g29", *(f"g{i}" for i in (*range(30, 70), *range(100, 108), 110))]}, "do": [goto(TR, 1, 6, "right")]},
        {"map": CS, "at": [3, 21], "when": {"stage": "g21"}, "do": [n("A trail drops away down the mountain. Tea shop first.")]},
        {"map": TR, "at": [0, 6], "do": [goto(CS, 3, 20, "up")]},
        {"map": AR, "at": [10, 15], "do": [goto(CS, 16, 8, "down")]},
        {"map": AR, "at": [11, 15], "do": [goto(CS, 16, 8, "down")]},
    ])
    G["looks"].append({"map": CS, "tile": "gate", "do": [iff({"stage": ["g27", "g29"]}, [goto(AR, 10, 14, "up")],
                                                           [iff({"flag": "glClashDone"}, [n("The arena gates are chained. A poster says: THE GRAND CLASH. SEE YOU NEXT YEAR.")],
                                                               [n("The arena gates are chained. A poster says: THE GRAND CLASH. SOON.")])])]})
    zones.extend([
        {"map": TR, "area": [13, 4, 17, 8], "when": {"stage": "g22", "not": "glChoreLeaves"}, "do": [run("choreLeaves")]},
        {"map": TR, "area": [20, 4, 23, 8], "when": {"flag": "glKind", "not": "glWild1"}, "do": [run("wildTrail")]},
        {"map": TR, "area": [28, 5, 31, 8], "when": {"stage": "g25"}, "do": [run("glide")]},
        {"map": TS, "area": [2, 5, 2, 5], "do": [run("teaBed")]},
        {"map": AR, "area": [6, 5, 15, 11], "when": {"stage": "g27", "not": "glClashDone"}, "do": [run("clash")]},
    ])

    # ---------------- battles ----------------
    LEE_U2, CHARLEE_U, battles = G["LEE_U2"], G["CHARLEE_U"], G["battles"]
    battles.update({
        "gl-wild-cloud": {
            "id": "gl-wild-cloud", "name": "Puffwings on the sky trail", "backdrop": "scree",
            "intro": ["Puffwings! Fluffy, cross and territorial.", "New gadgets: a Pop-bang (Fizzy) then a Lantern flick (Hot) makes a Pop! Sweep a leg, then Shove one foe into the next. Reactions break grey shields."],
            "won": "The puffwings back off", "lost": "Chased off the trail",
            "units": [LEE_U2, CHARLEE_U,
                      unit("pw1", "Puffwing", "mistwing", "foe", "front", [168, 96], ["peck"], hp=16, kith=True, level=2),
                      unit("pw2", "Puffwing", "mistwing", "foe", "front", [192, 118], ["peck"], hp=16, kith=True, level=2),
                      unit("pw3", "Big puffwing", "mistwing", "foe", "back", [222, 102], ["peck"], hp=22, kith=True, level=2, shield=True)],
        },
        "gl-clash1": {
            "id": "gl-clash1", "name": "Grand Clash: Fen Spindle", "backdrop": "steppe",
            "intro": ["Round one: Fen Spindle and his fighting beetle."],
            "won": "Through to the next round", "lost": "Knocked out of the Clash",
            "units": [LEE_U2, CHARLEE_U,
                      unit("fen", "Fen Spindle", "fen", "foe", "back", [214, 100], ["baton"], cast="fen", hp=30, level=3),
                      unit("beetle", "Fighting beetle", "glass-delver:#3a5a3a", "foe", "front", [176, 108], ["nip"], hp=34, kith=True, level=3, shield=True)],
        },
        "gl-brakk": {
            "id": "gl-brakk", "name": "Grand Clash: Brakk", "backdrop": "steppe",
            "intro": ["Brakk, the champion. Huge, strong, and fair.", "His guard is a shield: break it with a reaction."],
            "won": "Lee beats the champion", "lost": "Brakk wins",
            "units": [LEE_U2, CHARLEE_U,
                      unit("brakk", "Brakk", "brakk", "foe", "front", [180, 104], ["baton"], cast="brakk", hp=96, level=4, shield=True)],
        },
        "gl-brakk-trick": {
            "id": "gl-brakk-trick", "name": "Grand Clash: Brakk", "backdrop": "steppe",
            "intro": ["Brakk's tangled in the rope. Strike now."],
            "won": "Lee beats the champion", "lost": "Brakk wins anyway",
            "units": [LEE_U2, CHARLEE_U,
                      unit("brakk", "Brakk", "brakk", "foe", "front", [180, 104], ["baton"], cast="brakk", hp=44, level=4)],
        },
        "gl-armada": {
            "id": "gl-armada", "name": "Troopers in the stands", "backdrop": "steppe",
            "intro": ["Armada troopers! Keep them off the crowd."],
            "won": "The crowd gets out", "lost": "Driven back",
            "units": [LEE_U2, CHARLEE_U,
                      unit("tr1", "Armada trooper", "scout", "foe", "front", [168, 96], ["baton"], cast="warden", hp=24, level=3, shield=True),
                      unit("tr2", "Armada trooper", "scout", "foe", "front", [192, 118], ["baton"], cast="warden", hp=24, level=3),
                      unit("tr3", "Armada trooper", "scout", "foe", "back", [222, 102], ["baton"], cast="warden", hp=20, level=3, shield=True)],
        },
        "gl-skarra-chase": {
            "id": "gl-skarra-chase", "name": "Skarra on the run", "backdrop": "steppe",
            "intro": ["Skarra's escaping. Shake her nerve and grab what you can."],
            "won": "Skarra flees", "lost": "Skarra's too strong",
            "units": [LEE_U2, CHARLEE_U,
                      unit("skarra", "Commander Skarra", "skarra", "foe", "front", [180, 104], ["baton", "gl.drain"], cast="warden", hp=90, level=6)],
        },
    })
