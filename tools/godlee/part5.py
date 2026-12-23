"""God Lee, Part 5 "Emberglen": the tide road, two volcano clans at war over one hot spring, a tracer dye that proves
both springs share one reservoir over one magma chamber, the Gloom sniffles and Dr Tansy Panic's fair test, a debate
at the Speaking Rock in the way of Socrates, Brakk (an angry champion or a crying friend), the grey heat drill, and the
last journal page: Lord Umbrax is Nan Tilly's son. Called from part1.py with its globals. Facts must be true.
Nothing explains what comes later."""


def add(G):
    say, n, stage, run, fade, goto, sett, toast, mood, iff, opt, choose, sfx = (G[k] for k in (
        "say", "n", "stage", "run", "fade", "goto", "sett", "toast", "mood", "iff", "opt", "choose", "sfx"))
    actor, unit = G["actor"], G["unit"]
    S, actors, steps, zones, objectives, goals, cast = (G[k] for k in ("S", "actors", "steps", "zones", "objectives", "goals", "cast"))
    LEE = G["LEE"]
    EM, SC, LH = "gl-emberglen", "gl-springcave", "gl-lighthouse"
    chair = lambda who: sett(**{"chair." + who: True})
    TASKS = ["g51", "g52"]

    cast.update({"tansy": "Dr Tansy Panic", "grimma": "Chief Grimma of Ashfell", "bolli": "Chief Bolli of Steamrift",
                 "slag": "Sergeant Slag", "emberfolk": "An Emberglen kid"})

    objectives.update({
        "g50": "Hear both chiefs: Grimma (west) and Bolli (east).",
        **{k: v for st in ("g51", "g52") for k, v in {
            st + "?emHorn": "Now get everyone talking. Blow the old horn at the Speaking Rock, at the top of the old valley.",
            st + "?emTansy": "Help Dr Tansy Panic with the grey sniffles. She's at the bottom of the old valley.",
            st: "Prove where the heat comes from: look in the spring cave (north-west)."}.items()},  # emberCheck sets the flags
        "g53": "The debate: the Speaking Rock (north).",
        "g54": "The great spring has gone cold. Find out why: the lava field (north-east).",
        "g55": "Something is glinting in the cooling lava.",
        "g59": "",
    })
    # what is left to do between hearing the chiefs and the debate: the cave, the sniffles, the horn
    goals.update({
        "g50": {EM + "?!glHeardAsh": [7, 11], EM: [25, 11]},
        **{st: {EM + "?emHorn": [16, 5], EM + "?emTansy": [12, 16], EM: [6, 3], SC + "?!glDye": [7, 7], SC: [7, 9]} for st in ("g51", "g52")},
        "g53": {EM: [16, 5]},
        "g54": {EM: [24, 4]},
        "g55": {EM: [24, 5]},
    })

    # ---------------- the tide road ----------------
    S["toEmberglen"] = [
        mood("home"),
        n("A letter is waiting on the table, sealed with black wax that smells faintly of rotten eggs."),
        say("nan", "From Emberglen. Two clans, one hot spring, and they've been shouting across it for a month. And now the whole town's sneezing grey. They want the council's help."),
        say("nan", "A hot spring... Oh. That was on my list, Lee. On the bit that got torn off."),
        say(LEE, "Then the Armada's got it on theirs."),
        say("nan", "There's a tide road. A stone causeway over the sand. Twice a day the sea covers it."),
        say(LEE, "Then we cross at low water. The tide clock said low water's at noon."),
        iff({"flag": "chair.brakk"}, [
            say("brakk", "Emberglen? My gran's from Emberglen. I'm coming. Somebody has to tell you which food is too spicy."),
        ]),
        fade("Noon. Low water. The tide road to Emberglen."),
        sett(light="day"),
        stage("g50"),
        goto(EM, 16, 21, "up"),
        mood("wonder"),
        n("Emberglen sits in a valley of black rock and bright green moss. Steam drifts up from a dozen pools. Turf grows on every roof, like each house is wearing a grass hat."),
        n("It smells like a hundred boiled eggs. Charlee sneezes, and looks offended."),
        say(LEE, "That smell is hydrogen sulphide. It comes up with the hot water. Rotten eggs."),
        n("In the middle of the valley is a great steaming spring, with a fence straight down the middle of it. On each side, a crowd is shouting at the other one."),
        say("kade", "Lovely. Very welcoming."),
        n("Everyone in both crowds is sneezing. Little grey puffs come out with every sneeze."),
        mood(""),
    ]

    # ---------------- the two chiefs ----------------
    S["grimma"] = [
        iff({"stage": "g50", "not": "glHeardAsh"}, [
            say("grimma", "Chief Grimma, clan Ashfell. You're the lighthouse lot? Good. Tell those Steamrift thieves to stop stealing our heat."),
            say("grimma", "Our spring's warmed by our mountain, Old Smoulder, in the west. Then Steamrift dug a new well in the east, and the spring went lukewarm. Coincidence? I think NOT."),
            sett(glHeardAsh=True), run("chiefsHeard"),
        ], [say("grimma", "Old Smoulder warms that spring. Everybody knows it.")]),
    ]
    S["bolli"] = [
        iff({"stage": "g50", "not": "glHeardSteam"}, [
            say("bolli", "Bolli. Chief of Steamrift. Want a bun? Baked in the hot ground. Takes all day. Worth it."),
            say("bolli", "That spring's warmed by OUR mountain, the Kettle, in the east. Ashfell dug a new channel last spring, and since then the water's been going cold. They're stealing it."),
            sett(glHeardSteam=True), run("chiefsHeard"),
        ], [say("bolli", "The Kettle warms that spring. Everybody knows it. Bun?")]),
    ]
    S["chiefsHeard"] = [
        iff({"flag": ["glHeardAsh", "glHeardSteam"]}, [
            say(LEE, "They can't both be right. Unless... they're both a bit right."),
            say(LEE, "We need proof, not shouting. Where does the hot water actually come from?"),
            say("kade", "There's a cave up in the north-west. The kids say you can hear water rushing in it."),
            stage("g51"),
        ]),
    ]

    # ---------------- the spring cave: one reservoir ----------------
    S["caveIn"] = [
        iff({"stage": TASKS}, [goto(SC, 7, 8, "up")], [
            iff({"stage": "g50"}, [n("A dark cave mouth, breathing warm air. Hear the chiefs first.")], [goto(SC, 7, 8, "up")]),
        ]),
    ]
    S["reservoir"] = [
        iff({"stage": TASKS, "not": "glDye"}, [
            mood("mystery"),
            n("Deep in the cave, a pool of hot water lies very still and very dark. Far below, a red glow pulses through the cracks."),
            choose("Why is this water hot?",
                   opt("Rain soaks down and hot rock heats it", [
                       say(LEE, "Rain and snow soak down through cracks in the rock. Deep down, the rock is hot, because there's magma underneath. The water heats up and rises back to the surface. That's a hot spring."),
                   ]),
                   opt("Someone's boiling it in a big pot", [
                       n("Charlee looks for the big pot. There is no big pot."),
                       say(LEE, "No pot. Rain soaks down through cracks to hot rock, heated by magma underneath. The water warms up and rises again. That's a hot spring."),
                   ])),
            say(LEE, "And look. Channels running off both ways. West, and east."),
            n("Lee takes a little bottle from his bag. Inside is a powder the colour of orange squash."),
            say(LEE, "Tracer dye. Fluorescein. A pinch of this turns a whole river glowing green. Whatever comes out green is the same water."),
            mood("wonder"), n("He tips it in. The pool flares bright, glowing green, and the green slides away down both channels into the dark."),
            fade("An hour later."),
            goto(EM, 16, 13, "up"),
            n("In the great spring, the water on BOTH sides of the fence turns glowing green at once."),
            n("Both crowds stop shouting. Somebody's mouth drops open. A sneeze comes out of it."),
            say(LEE, "It's one reservoir. One pool of hot water underground, over one magma chamber. It feeds the Ashfell side and the Steamrift side. It's all the same water."),
            say("grimma", "...That proves nothing."),
            say("bolli", "It proves a bit."),
            sett(glDye=True), {"add": {"glEmber": 1}}, run("emberCheck"),
            mood(""),
        ], [n("The hot pool in the cave lies dark and still. A faint green glow is still in it.")]),
    ]

    # ---------------- the grey sniffles: a fair test ----------------
    S["tansy"] = [
        mood("funny"),
        iff({"stage": TASKS, "not": "chair.panic"}, [
            n("A woman in a white coat is sitting on a rock with a notebook, perfectly still, while three sneezing people run round her in circles."),
            say("tansy", "Dr Tansy Panic. Yes, really. No, I don't. I never have. Somebody has to stay calm."),
            say("tansy", "The grey sniffles. Everyone's got them. Grey sneezes, then grey moods, then you just want to lie down and stare at the ceiling. People swear by the springs, but which spring? Everyone says a different one."),
            n("She points at three little steaming springs: one smells of eggs, one tastes of salt, and one glows faintly, even in daylight."),
            mood("mystery"), choose("How should they find out which spring helps?",
                   opt("Give each spring to its own group of patients, the same way", [
                       say(LEE, "A fair test. Same size cups, same time of day, same sort of patients. Only ONE thing changes: which spring. Then whatever works, we know it was the spring."),
                       say(LEE, "And one more group gets plain boiled water, so we can tell if anyone just gets better by themselves."),
                       say("tansy", "A control group! Somebody finally said it. I could kiss you. I won't. But I could."),
                   ]),
                   opt("Drink from all three and see if you feel better", [
                       say("tansy", "And if you feel better, which spring did it?"),
                       say(LEE, "...I wouldn't know. Okay. A fair test. Change only one thing: which spring. Keep everything else the same. Plus a control group on plain boiled water."),
                       say("tansy", "A control group! Now we're talking."),
                   ])),
            fade("The next morning."),
            n("Tansy reads her notebook out loud, calm as a pond."),
            say("tansy", "Egg spring: still sneezing. Salt spring: still sneezing. Plain water: still sneezing. Glowing spring: every one of them better. Pink cheeks. Asking for breakfast."),
            say(LEE, "The glowing one has the Old Light in it. Just a trace. The grey can't stand it."),
            say("tansy", "Then we'll carry it round in buckets. Calmly."),
            n("By the evening, the sneezing has stopped on both sides of the fence. Nobody on either side admits the other clan helped carry the buckets. Both did."),
            say("tansy", "Your lighthouse council. I hear it has no healer."),
            say(LEE, "It doesn't. Would you...?"),
            say("tansy", "I would. Calmly."),
            chair("panic"),
            toast("Dr Tansy Panic takes the healer's chair."),
            sett(glFairTest=True), {"add": {"glEmber": 1}}, run("emberCheck"),
        ], [say("tansy", "Glowing spring, one cup a day. Don't panic. I never do.")]),
    ]

    # ---------------- calling the debate ----------------
    S["callDebate"] = [
        mood("funny"),
        iff({"stage": TASKS, "not": "glDebateCalled"}, [
            n("At the Speaking Rock, an old horn hangs on a post. A carved sign says: WHO BLOWS THE HORN MAY SPEAK, AND ALL MUST LISTEN."),
            say(LEE, "Then everybody listens to everybody. That's how it should be."),
            n("Lee blows the horn. It makes a noise like a cow with a cold. Across the valley, every head turns."),
            sett(glDebateCalled=True), {"add": {"glEmber": 1}}, run("emberCheck"),
        ], [iff({"stage": "g53"}, [run("debate")], [n("The old horn of the Speaking Rock.")])]),  # he is already standing where the debate starts (story audit 6)
    ]
    S["emberCheck"] = [
        iff({"atLeast": {"glEmber": 3}}, [
            say(LEE, "Proof, a cure, and a debate. Tonight, at the Speaking Rock."),
            stage("g53"),
        ], [iff({"stage": "g51"}, [stage("g52")]), sett(emHorn=False, emTansy=False),
            iff({"flag": "glDye"}, [iff({"flag": "glFairTest"}, [sett(emHorn=True)], [sett(emTansy=True)])])]),
    ]

    # ---------------- the Speaking Rock ----------------
    S["debate"] = [
        iff({"stage": "g53", "not": "glDebateDone"}, [
            fade("Evening. The Speaking Rock."),
            sett(light="dusk", glDebateOn=True),  # the horn's sparkle goes out
            goto(EM, 16, 5, "up"),
            n("Both clans crowd round the Speaking Rock, Ashfell on the left, Steamrift on the right. Torches crackle."),
            iff({"flag": "glBrakkTrick"}, [run("brakkRival")], [run("brakkFriend")]),
        ]),
    ]
    S["brakkRival"] = [
        mood("tension"),
        n("A huge figure shoulders through the Steamrift crowd. Brakk."),
        say("brakk", "You. The lightbulb. The one who tricked me with a rope in front of the whole Grand Clash."),
        say("brakk", "My gran is Steamrift. I'm their champion now. In Emberglen the old way is: champions fight, and the winner's clan gets the spring."),
        say(LEE, "Brakk, I'm sorry about the rope. Really. I'd rather talk."),
        say("brakk", "Talk after. Fight now."),
        {"battle": "gl-brakk2", "win": [
            n("Brakk goes down on one knee, breathing hard. Nobody tricked him this time. He knows it."),
            say("brakk", "Fair. That one was fair."),
            say(LEE, "So's this. The spring isn't won by a fight. Will you listen?"),
            n("Brakk glares at him for a long time. Then he sits down on the grass, arms folded."),
            say("brakk", "Fine. Talk. I'm listening. I'm not happy about it."),
            sett(glBrakkSoft=True),
            run("socratic"),
        ]},
    ]
    S["brakkFriend"] = [
        mood("tender"),
        iff({"flag": "chair.brakk"}, [
            n("Brakk stands behind Lee, arms folded, looking enormous. Nobody heckles."),
            say("brakk", "My gran's Steamrift. Bolli used to give me buns. If anyone shouts at you, they shout at me."),
        ], [
            n("At the back of the Steamrift crowd stands someone huge. Brakk. He sees Lee and grins, and gives him a big thumbs up."),
            say("brakk", "My gran's Steamrift. Didn't know you'd be here, lightbulb. Go on. I've got your back."),
        ]),
        run("socratic"),
    ]
    S["socratic"] = [
        mood("hope"),
        say(LEE, "I'm not going to tell anyone they're wrong. I'm just going to ask some questions. There was a thinker called Socrates who did that. He said the wisest person is the one who knows they don't know everything."),
        say("grimma", "Ask, then. Ashfell has nothing to hide."),
        choose("First question, to Chief Grimma.",
               opt("\"Where does the spring's heat come from?\"", [
                   say("grimma", "From Old Smoulder, our mountain."),
                   say(LEE, "And today, when we put the green dye in the cave, which side went green?"),
                   say("grimma", "...Both."),
                   say(LEE, "So is it only your water?"),
                   n("Grimma opens her mouth. Then shuts it again. Then opens it again."),
                   say("grimma", "It might be... a shared sort of water."),
                   {"add": {"glAsk": 1}},
               ]),
               opt("\"You're wrong, it's shared.\"", [
                   say("grimma", "I am NOT wrong!"),
                   n("The Ashfell crowd boos. Grimma folds her arms. Telling someone they're wrong only makes them dig in."),
                   say(LEE, "Sorry. Let me ask instead. When we put the dye in, which side went green?"),
                   say("grimma", "...Both. Fine. Both."),
               ])),
        choose("Next, to Chief Bolli.",
               opt("\"When did your side go cold?\"", [
                   say("bolli", "A month ago. Right after Ashfell dug their channel."),
                   say(LEE, "And when did Ashfell's side go cold?"),
                   say("grimma", "A month ago. Right after Steamrift dug their well."),
                   say(LEE, "So both sides went cold on the same day. Did either of you dig on that day?"),
                   n("Silence. Grimma and Bolli look at each other properly, for the first time."),
                   say("bolli", "No. We dug in spring. It went cold a month ago. Same day for both of us."),
                   {"add": {"glAsk": 1}},
               ]),
               opt("\"You're stealing the heat, admit it.\"", [
                   say("bolli", "I am NOT!"),
                   n("Now Steamrift boos. Lee winces. Questions work better than blame."),
                   say(LEE, "Sorry. Let me ask it differently. When did each side go cold?"),
                   say("bolli", "A month ago. Same day for both of us. ...Huh."),
               ])),
        choose("Last question, to everybody.",
               opt("\"If neither clan took the heat, who did?\"", [
                   n("The whole valley goes quiet. Then a kid at the front points north-east, towards the lava field."),
                   say("emberfolk", "The grey ship came a month ago. It landed up there, by the old lava."),
                   {"add": {"glAsk": 1}},
               ]),
               opt("\"Can everybody please just be friends?\"", [
                   n("Both crowds look at their shoes. It's a nice idea. It doesn't explain anything."),
                   say(LEE, "Sorry. Real question: if neither clan took the heat, who did?"),
                   say("emberfolk", "The grey ship came a month ago. It landed by the old lava."),
               ])),
        iff({"atLeast": {"glAsk": 3}}, [
            n("Grimma and Bolli step down off the Speaking Rock, and shake hands across the fence. Then Bolli gives Grimma a bun. Then Grimma eats it."),
            say("grimma", "Three questions. Not one insult. Where did they find you?"),
            toast("Three good questions! Socrates would be proud."),
        ], [
            n("Grimma and Bolli step down and, a bit stiffly, shake hands across the fence."),
        ]),
        sett(glDebateDone=True),
        n("And right then, the great spring stops steaming. Within a minute the water has gone cold and grey, on both sides of the fence."),
        say(LEE, "Something's draining it. Right now. The lava field!"),
        stage("g54"),
        mood(""),
    ]

    # ---------------- the grey heat drill ----------------
    S["vent"] = [
        iff({"stage": "g54"}, [
            mood("armada"),
            n("On the lava field, crusted black rock still glows red in the cracks. In the middle, a grey drill as tall as a house has been bored deep into the ground. Grey pipes snake down into it, humming. Every few seconds, a gulp of red heat goes up the pipe and turns grey."),
            say("slag", "Sergeant Slag. Heat collection. Don't mind us, we'll be done by morning. Then your little valley can freeze."),
            say(LEE, "You turned two clans against each other so they'd blame each other instead of you."),
            say("slag", "Clever, isn't it? Wasn't my idea. Skarra's. She's clever."),
            iff({"not": "glLavaField"}, [
                n("Slag whistles. All along the far side of the field, grey diggers put down their shovels and pick up their batons. There are a great many of them."),
                mood("heroic"),
                n("Then Lee hears boots. Two crowds are coming up the slope behind him, one from the left and one from the right. Ashfell and Steamrift. They have never marched anywhere together before. They keep bumping into each other."),
                say("grimma", "We've had a whole month of practice at shouting."),
                say("bolli", "So we thought we'd come and shout at them. I brought buns. The hard ones."),
                say(LEE, "There are two ways over the lava. One for each clan!"),
                n("An army battle, and this time Lee is the one attacking. Get over the crossings and break the diggers."),
                {"army": "gl-lavafield", "win": [n("The diggers drop everything and run. Only Slag and three troopers are left, backed up against the drill.")],
                 "lose": [n("The diggers hold both crossings. But they are all so busy at the ends that nobody is watching the middle. Lee picks his way over the cooled black crust, all the way to the drill.")]},
                sett(glLavaField=True),
            ]),
            mood("heroic"),
            # once Brakk has a chair at the lighthouse, Brakk came with Lee and may just have led a company over the lava
            iff({"not": "chair.brakk"}, [n("Heavy footsteps crunch up the slope behind Lee. Brakk has followed him all the way from the valley.")]),
            iff({"flag": "glBrakkSoft"}, [
                say("brakk", "I fight for Emberglen. Not for you, lightbulb. Just so we're clear."),
            ], [
                say("brakk", "Together, lightbulb? Like the old days. Well, like last month."),
            ]),
            {"battle": "gl-vent", "win": [run("ventWon")]},
        ]),
    ]
    S["ventWon"] = [
        mood("triumph"),
        n("Lee jams a Spark into the drill's grey heart. It shudders, coughs out one great grey cloud, and stops. Heat rushes back down into the ground."),
        sfx("whoosh"), n("Down in the valley, the great spring starts to steam again. Then it bubbles. Then, with a WHOOMPH, a column of hot water shoots twenty metres into the air, and rains down on both clans at once."),
        say(LEE, "A geyser! The pressure built up underground and burst out!"),
        n("Both clans are soaked, and screaming with laughter. Somebody pulls the fence down. Nobody puts it back."),
        sett(glVent=True, glCapLava=True),
        stage("g55"),
        run("feast"),
    ]
    S["feast"] = [
        fade("That night: the feast."),
        sett(light="night"),
        goto(EM, 16, 13, "up"),
        mood("tender"),
        n("They cook a feast in the hot ground: Bolli's all-day buns, Grimma's smoked fish, potatoes that come out of the earth already steaming. Both clans sit at one long table."),
        iff({"flag": "glBrakkSoft"}, [
            n("Brakk sits at the very end of the table. After a while, he slides a bun along to Lee without looking at him."),
            say("brakk", "Doesn't mean we're friends."),
            say(LEE, "Course not."),
            say("brakk", "...Maybe a bit."),
        ], [
            n("When Grimma and Bolli stand up and say the spring belongs to everyone, Brakk bursts into tears. Huge, noisy tears, like a burst water main."),
            mood("funny"), say(LEE, "Brakk, are you crying?"),
            say("brakk", "No. It's the sulphur. It stings. Everybody's eyes sting. Shut up."),
            n("Bolli hands him a bun. He cries a bit more."),
        ]),
        mood("tender"), n("Kade spins his little brass compass on the table and guesses where it will stop. He is always wrong."),
        mood(""),
    ]

    # ---------------- the last journal page ----------------
    S["page"] = [
        iff({"stage": "g55"}, [
            mood("mystery"),
            n("Under a lump of cooling lava, its crust gone black but still warm, something papery flutters. A page. Its corner is scorched, but the rest is whole."),
            n("Nan's handwriting, on the front. Shaky, as if she wrote it in bed."),
            say(LEE, "\"The grey sickness has me. The doctors say nothing can be done. My boy sat with me all night and held my hand. His hands were so warm. In the morning, I could breathe again.\""),
            n("Lee turns it over. On the back, in a different hand, grey and cramped and pressed hard into the paper:"),
            say(LEE, "\"You never asked why you got better. I gave it to you, Mother. All of my light. Every last bit. And you thought I had simply turned bad.\""),
            n("Below it, a signature. Lee knows the name. Skarra said it in the square at home, the day everything started."),
            say(LEE, "Umbrax."),
            mood("sad"), n("Lee reads it again. Then he sits down, right there on the black rock, because his legs have stopped working."),
            say(LEE, "Lord Umbrax is Nan's son."),
            say(LEE, "He gave her all his light, to save her. You can't drain back something that was given. So he went grey, and empty, and he's been stealing everyone else's ever since. Trying to fill the hole."),
            say(LEE, "And at the Grand Clash, Nan gave her light away to save the crowd. It was HIS light."),
            n("Charlee comes and leans against him, warm and heavy, and stays there."),
            sett(glPageSon=True),
            choose("Does Lee tell Nan Tilly?",
                   opt("Tell her", [
                       say(LEE, "She has to know. It's hers to know. Even if it hurts."),
                       sett(glToldNan=True),
                   ]),
                   opt("Keep it secret, to spare her", [
                       say(LEE, "It would break her heart. I'll keep it. Just me."),
                       n("He folds the page very small and puts it in his inside pocket, next to his heart. It feels heavy."),
                       sett(glKeptSecret=True),
                   ])),
            run("homeAgain"),
        ]),
    ]
    S["homeAgain"] = [
        fade("Low water. The tide road home."),
        goto(LH, 6, 8, "down"),
        sett(light="dusk"),
        stage("g57"),
        iff({"flag": "glToldNan"}, [
            mood("sad"),
            n("Nan Tilly is sitting on the lighthouse steps, watching the sun go down. Lee sits down next to her. He doesn't say anything. He just gives her the page."),
            n("She reads the front, and smiles a little. She turns it over. She stops smiling."),
            n("For a long time she doesn't move. The sun goes all the way down."),
            say("nan", "All these years. I thought he'd just... turned. I thought I'd failed him."),
            say("nan", "He saved me. My boy saved me. And I never even asked him why I lived."),
            n("Lee holds her hand. It's cold. He holds it tighter."),
            say("nan", "Thank you for telling me. That can't have been easy."),
            say("nan", "When the time comes, I'll face him. Not as a Lightkeeper. As his mum."),
            sett(glNanCourage=True),
        ], [
            say("nan", "You're back! Tea? You look like you've seen a ghost."),
            say(LEE, "Just tired, Nan."),
            n("Nan looks at him a moment longer than usual. Then she pours the tea."),
            n("The page in Lee's pocket feels heavier than anything he's ever carried."),
        ]),
        iff({"flag": "chair.panic"}, [
            say("tansy", "Healer reporting. Emberglen's sniffle-free. I've brought a bucket of glowing water, in case. Calmly."),
        ]),
        mood(""),
        stage("g59"),
        run("toSunmarch"),
    ]

    # ---------------- wild creatures over the hot pools ----------------
    S["wildSteam"] = [
        iff({"flag": "glKind", "not": "glWild5"}, [
            n("Little puffwings are riding the warm air over the pools, round and round, without flapping. They do NOT like visitors."),
            {"battle": "gl-steamwings", "win": [
                n("Two flap off in a huff. The smallest lands on Lee's cap and steams gently."),
                {"kith": {"species": "mistwing", "level": 7, "id": "gl-steamwing", "name": "Sizzle", "temperament": "bold"}},
                n("Sizzle joins Lee's team."),
                sett(glWild5=True),
            ]},
        ]),
    ]

    # ---------------- who stands where ----------------
    actors.extend([
        actor("grimma", EM, 7, 11, "grimma", [run("grimma")], {"stage": ["g50", "g51", "g52", "g53"]}),
        actor("bolli", EM, 25, 11, "bolli", [run("bolli")], {"stage": ["g50", "g51", "g52", "g53"]}),
        actor("tansy", EM, 12, 17, "tansy", [run("tansy")], {"stage": ["g51", "g52", "g53", "g54", "g55"]}),
        actor("kade-em", EM, 18, 20, "kade", [say("kade", "Shouting, sneezing and eggs. Best trip yet.")], {"stage": ["g50", "g51", "g52", "g53"]}),
        actor("brakk-em", EM, 14, 20, "brakk", [say("brakk", "Gran says Bolli's buns can stop an argument. Never seen one try.")], {"flag": "chair.brakk", "stage": ["g50", "g51", "g52"]}),
        actor("horn", EM, 17, 4, "glint", [run("callDebate")], {"stage": TASKS, "not": "glDebateCalled"}, "The old horn"),
        actor("horn-debate", EM, 17, 4, "glint", [run("debate")], {"stage": "g53", "not": "glDebateOn"}, "The old horn"),  # A at the horn starts the debate too: Lee is already standing there (story audit 6)
        actor("emkid", EM, 20, 15, "kid", [say("emberfolk", "My dad's Ashfell and my mum's Steamrift. Dinner's been really quiet.")], {"stage": ["g50", "g51", "g52"]}, "An Emberglen kid"),
        actor("lump", EM, 24, 5, "glint", [run("page")], {"stage": "g55"}, "A cooling lump of lava"),
        actor("tansy-lh", LH, 13, 9, "tansy", [say("tansy", "One cup of glowing water a day. Don't panic.")], {"flag": "chair.panic", "stage": "g59"}),
    ])
    steps.extend([
        {"map": EM, "at": [16, 23], "do": [iff({"stage": "g59"}, [], [iff({"stage": [f"g{i}" for i in range(50, 59)]}, [n("The tide road home. Not yet: Emberglen still needs you.")], [n("The tide road, and the sea is over it. Ami's boat is quicker.")])])]},
        {"map": EM, "at": [6, 3], "do": [run("caveIn")]},
        {"map": SC, "at": [7, 9], "do": [goto(EM, 6, 4, "down")]},
        {"map": EM, "at": [4, 9], "do": [n("A turf house. Inside, a grandmother is knitting a jumper with a pattern of mountains round the neck.")]},
        {"map": EM, "at": [9, 8], "do": [n("Chief Grimma's house. A sign on the door: NO STEAMRIFTS. Someone has added: OR BUNS.")]},
        {"map": EM, "at": [5, 15], "do": [n("A turf house, warm as toast. The floor is heated by pipes of hot spring water.")]},
        {"map": EM, "at": [24, 8], "do": [n("A bakery dug into the hot ground. It smells wonderful, then eggy, then wonderful again.")]},
        {"map": EM, "at": [28, 10], "do": [n("Chief Bolli's house. A sign on the door: NO ASHFELLS. Unless they want a bun.")]},
        {"map": EM, "at": [26, 15], "do": [n("A turf house. Somebody inside is sneezing grey, very politely.")]},
    ])
    G["looks"].extend([
        {"map": EM, "tile": "boiler", "do": [n("Lava, crusted black on top and glowing underneath. It cools into basalt, the dark rock the whole valley is made of.")]},
        {"map": EM, "tile": "flag", "do": [run("callDebate")]},
        {"map": SC, "tile": "water", "do": [run("reservoir")]},
        {"map": SC, "tile": "boiler", "do": [n("A red glow far below, through the cracks. Magma, heating the rock from underneath.")]},
    ])
    zones.extend([
        {"map": EM, "area": [14, 4, 18, 6], "when": {"stage": "g53"}, "do": [run("debate")]},
        {"map": EM, "area": [22, 3, 25, 6], "when": {"stage": "g54"}, "do": [run("vent")]},
        {"map": SC, "area": [3, 6, 10, 7], "when": {"stage": TASKS, "not": "glDye"}, "do": [run("reservoir")]},
        {"map": EM, "area": [8, 19, 15, 21], "when": {"flag": "glKind", "not": "glWild5"}, "do": [run("wildSteam")]},
    ])

    # ---------------- battles ----------------
    LEE_U2, CHARLEE_U, battles = G["LEE_U2"], G["CHARLEE_U"], G["battles"]
    BRAKK_ALLY = unit("brakk", "Brakk", "brakk", "ally", "front", [104, 120], ["baton"], cast="brakk", hp=90, level=8)
    battles.update({
        "gl-brakk2": {
            "id": "gl-brakk2", "name": "Steamrift's champion", "backdrop": "fire",
            "intro": ["Brakk fights for Steamrift. No ropes this time."],
            "won": "Brakk listens", "lost": "Brakk wins",
            "units": [LEE_U2, CHARLEE_U,
                      unit("brakk", "Brakk", "brakk", "foe", "front", [180, 104], ["baton"], cast="brakk", hp=110, level=8, shield=True)],
        },
        "gl-vent": {
            "id": "gl-vent", "name": "The heat drill", "backdrop": "fire",
            "intro": ["Sergeant Slag guards the grey heat drill."],
            "won": "The drill stops", "lost": "Driven off the lava",
            "units": [LEE_U2, CHARLEE_U, BRAKK_ALLY,
                      unit("slag", "Sergeant Slag", "scout", "foe", "front", [182, 104], ["baton", "gl.drain"], cast="warden", hp=84, level=8, shield=True),
                      unit("vt1", "Armada trooper", "scout", "foe", "front", [160, 124], ["baton"], cast="warden", hp=36, level=7),
                      unit("vt2", "Armada trooper", "scout", "foe", "back", [222, 100], ["baton"], cast="warden", hp=34, level=7, shield=True),
                      unit("vt3", "Armada trooper", "scout", "foe", "back", [214, 128], ["baton"], cast="warden", hp=34, level=7)],
        },
        "gl-steamwings": {
            "id": "gl-steamwings", "name": "Steam puffwings", "backdrop": "fire",
            "intro": ["Puffwings riding the warm air. Grumpy ones."],
            "won": "The puffwings settle", "lost": "Blown off the pools",
            "units": [LEE_U2, CHARLEE_U,
                      unit("sw1", "Steam puffwing", "mistwing:#e8a06a", "foe", "front", [168, 96], ["nip"], hp=30, kith=True, level=7),
                      unit("sw2", "Steam puffwing", "mistwing:#e8a06a", "foe", "front", [192, 118], ["nip"], hp=30, kith=True, level=7),
                      unit("sw3", "Big steam puffwing", "mistwing:#d0784a", "foe", "back", [222, 102], ["nip"], hp=40, kith=True, level=7, shield=True)],
        },
    })
