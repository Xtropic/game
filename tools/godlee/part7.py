"""God Lee, Part 7 "The Friend Who Lied": the family visits the lighthouse (Jude's why chain, Daddy, Orla's small
print, Lochlann and the lamp), the Armada raids, Lee protects Lochlann and finds the Blaze (Aristotle's middle way,
a convex lens's focal point), Kade comes up the secret stair with Skarra, the biggest choice (go with Kade, or refuse
and lose Charlee), Pip at the ship's window, the lighthouse goes grey, and Kade's compass. Called from part1.py with
its globals. Facts must be true. Nothing explains what comes later."""


def add(G):
    say, n, stage, run, fade, goto, sett, toast, mood, iff, opt, choose, sfx = (G[k] for k in (
        "say", "n", "stage", "run", "fade", "goto", "sett", "toast", "mood", "iff", "opt", "choose", "sfx"))
    actor, unit = G["actor"], G["unit"]
    S, actors, steps, zones, objectives, goals, cast = (G[k] for k in ("S", "actors", "steps", "zones", "objectives", "goals", "cast"))
    LEE = G["LEE"]
    LH, LAMP = "gl-lighthouse", "gl-lamproom"

    cast.update({"hask": "Captain Hask"})
    objectives.update({
        "g70": "Visiting day! Show everyone round: Jude, Daddy and Orla.",
        "g72": "The Armada! Get to Lochlann's pram.", "g72?glRaidOver": "",
        "g79": "",
    })
    goals.update({"g70": {LH + "?!glWhyChain": [20, 11], LH + "?!glDadTour": [18, 12], LH: [9, 8]}, "g72": {LH: [10, 9]}})

    # ---------------- visiting day ----------------
    S["toVisit"] = [
        fade("Two weeks later. Visiting day."),
        sett(light="day"),
        goto(LH, 16, 15, "up"),
        stage("g70"),
        mood("funny"),
        n("A little boat bumps against the jetty. Out climbs Orla, with Lochlann in a sling. Then Daddy, carrying the pram, a picnic basket and a deckchair. And then Jude, who is already running."),
        say("jude", "Jumping jellyfish! A LIGHTHOUSE! Lee, old chap, I'll take the top floor."),
        n("Charlee bounds down the steps and knocks Jude flat, licking his face. Jude screams with joy."),
        n("Jude scrambles up, tips an imaginary hat, hops twice, spins round once and says, very seriously: \"Hmm.\""),
        say("jude", "Mr Pottle, at his gate. Every morning, without fail. Splendid fellow."),
        say("mum", "Hello, love. Look at you. You look taller. Do you look taller? Daddy, does he look taller?"),
        say("dad", "He looks like he needs a sandwich."),
        n("Lochlann is wearing a sailor's woolly hat with a bobble. It is Captain Ami's. Nobody can work out how."),
        mood(""),
        iff({"flag": "chair.snooze", "not": "kd.broken.sunmarch"}, [say("snooze", "That's ten more barrels of Sunmarch's well water gone north. Frostmoor's is frozen solid, and there's hardly a stick of firewood to melt it.")]),
    ]
    S["judeWhy"] = [
        mood("jude"),
        iff({"stage": "g70", "not": "glWhyChain"}, [
            say("jude", "I say, Lee. Why is the sea so frightfully salty?"),
            choose("Why is the sea salty?",
                   opt("Rivers wash salt out of rocks into the sea", [
                       say(LEE, "Rain wears away rocks, very slowly, and rivers carry the salts down to the sea."),
                   ]),
                   opt("Because fish are salty", [
                       say(LEE, "Ha. No. Rain wears away rocks, and rivers carry tiny bits of salt down to the sea."),
                   ])),
            say("jude", "Then why isn't the river salty, old bean?"),
            choose("Why isn't the river salty?",
                   opt("The river keeps flowing; the sea collects it all", [
                       say(LEE, "The river keeps moving, so the salt never builds up. But it all ends up in the sea. And there it stays."),
                   ]),
                   opt("Rivers are a different kind of water", [
                       say(LEE, "It's the same water. But the river keeps flowing, so the salt never builds up. It all ends up in the sea, and there it stays."),
                   ])),
            say("jude", "And why does the salt stay put?"),
            choose("Why does the salt stay in the sea?",
                   opt("The sun lifts the water out, but not the salt", [
                       say(LEE, "The sun warms the sea and the water evaporates into clouds. But salt can't evaporate. So the water leaves, and the salt stays behind. For millions of years. Like my water still!"),
                   ]),
                   opt("The salt is too heavy to swim", [
                       say(LEE, "Close-ish. The sun evaporates the water into clouds, but salt can't evaporate. So the water leaves, and the salt stays. Like my water still!"),
                   ])),
            say("jude", "Why, old chap?"),
            say(LEE, "...Because that's how evaporation works."),
            say("jude", "But WHY?"),
            say(LEE, "Jude, I swear..."),
            say("jude", "Bap banap, old chap."),
            say(LEE, "Bap banap."),
            n("They both fall over laughing."),
            sett(glWhyChain=True), {"add": {"glVisit": 1}}, run("visitCheck"),
        ], [say("jude", "Why is Charlee so splendidly FLUFFY? I demand to know!")]),
    ]
    S["dadVisit"] = [
        mood("funny"),
        iff({"stage": "g70", "not": "glDadTour"}, [
            say("dad", "Right, Lee. Give me the tour. What's the most impressive thing in this whole lighthouse?"),
            say(LEE, "The lens. It's made of rings of glass, like a bullseye. It bends all the light from one small lamp into a beam you can see from miles out at sea."),
            say("dad", "Very nice. Very nice. Does it echo up there?"),
            say(LEE, "...Why?"),
            n("Daddy climbs halfway up the tower stairs. There is a pause. Then:"),
            sfx("burp"),
            n("The burp booms up the stone tower, round and round, getting louder all the way to the top. Somewhere far out at sea, a ship answers with its foghorn."),
            say("dad", "Magnificent acoustics."),
            say("jude", "Great thundering teapots! Daddy, the whole SEA heard that!"),
            sett(glDadTour=True), {"add": {"glVisit": 1}}, run("visitCheck"),
        ], [say("dad", "Is there a café? There should be a café.")]),
    ]
    S["orlaVisit"] = [
        mood("family"),
        iff({"stage": "g70", "not": "glOrlaVisit"}, [
            say("mum", "Sit with me a minute. Just a minute. You've been everywhere, haven't you? Deserts. Volcanoes. I read every letter twice."),
            say(LEE, "I'm sorry I didn't write more."),
            say("mum", "Don't be sorry. Be careful."),
            n("She hands him a note, folded very small. On it, in her neat solicitor's handwriting:"),
            n("\"SMALL PRINT. Clause one: come home. Clause two: in one piece. Clause three: bring the dog.\""),
            n("Lochlann reaches out and grabs Lee's finger. He holds on tight, gurgling, staring at the great lamp at the top of the tower."),
            sett(glOrlaVisit=True), {"add": {"glVisit": 1}}, run("visitCheck"),
        ], [say("mum", "He likes the lamp. Look at him. He likes YOU.")]),
    ]
    S["visitCheck"] = [
        iff({"atLeast": {"glVisit": 3}}, [run("lhRaid")]),
    ]

    # ---------------- the raid: the Blaze ----------------
    S["lhRaid"] = [
        mood("home"),
        fade("Later. The picnic."),
        goto(LH, 12, 9, "down"),
        n("They have the picnic on the grass. Daddy falls asleep in the deckchair with a sandwich on his chest. The sun sparkles on the sea."),
        n("Then the sun goes behind something. Not a cloud. A grey ship, coming out of the haze. Then another. Then four more."),
        mood("armada"),
        sett(light="ash"),
        n("Grey troopers pour off the ships and up the cliff path. Nan runs out of the lighthouse door with a frying pan."),
        say("nan", "Council! Everyone who can fight, form up on the headland! Hold that cliff path while the family gets inside!"),
        n("An army battle: Lee's friends and the council each lead a company. Hold the cliff path, or break the troopers."),
        {"army": "gl-headland", "win": [n("The companies hold the cliff path. The troopers reel back down towards their ships. But one squad has slipped round by the rocks.")],
         "lose": [n("There are too many of them. The troopers push past the companies. And one squad runs straight for the lighthouse.")]},
        say("nan", "Everyone into the tower! NOW!"),
        n("Orla grabs Jude. Daddy grabs the picnic basket, then drops it and grabs the deckchair, then drops that and grabs Jude too. But the pram, with Lochlann in it, is still on the grass."),
        stage("g72"),
    ]
    S["pram"] = [
        mood("tension"),
        iff({"stage": "g72"}, [
            n("A trooper reaches the pram first. He points a humming grey needle straight at it. Lochlann looks up at him, and laughs."),
            n("Lee doesn't think. He throws himself between the needle and the pram."),
            iff({"flag": "glSealed"}, [
                n("Nan's bracelet is cold on his wrist. NOBODY CAN TAKE IT OFF YOU BUT YOU."),
                n("Lee pulls it off and throws it on the grass."),
                sett(glSealed=False, glBraceletOff=True),
            ]),
            mood("heroic"), n("And the Light comes. But not like before. Not white and wild and frightening."),
            n("It comes warm. Golden. It gathers in his chest and sharpens, the way sunlight gathers through a magnifying glass, down to one bright, fierce point."),
            say(LEE, "Not anger. I'm not angry. I'm protecting him."),
            n("He remembers an idea from a thinker called Aristotle. Courage sits in the middle. Too little, and you're a coward. Too much, and you're reckless. Courage is the bit in between."),
            say(LEE, "A convex lens bends light to one point. The focal point. That's where it burns."),
            n("Flame wraps round Lee like a cloak, gold at the heart and every colour at the edges. His flat cap rises and spins above his head, ringed with embers."),
            sett(glLight=3, glBlaze=True),
            toast("BLAZE! Lee's Light is focused."),
            say("hask", "Troopers! Take the baby's pram! Take EVERYTHING!"),
            {"battle": "gl-lhraid", "win": [run("afterRaid")]},
        ]),
    ]
    S["afterRaid"] = [
        sett(glRaidOver=True),
        mood("tender"),
        n("The troopers tumble back down the cliff, singed and shouting. Lee scoops up Lochlann, pram and all, and carries him into the tower."),
        n("Lochlann is still laughing. He hasn't stopped the whole time."),
        fade("The lamp room."),
        goto(LAMP, 6, 6, "up"),
        n("Everyone is packed into the lamp room: the family, Nan, the council. Daddy is holding the deckchair like a shield. Jude is under the round table."),
        run("stair"),
    ]

    # ---------------- the secret stair ----------------
    S["stair"] = [
        mood("skarra"),
        n("Behind the map shelves, a panel in the floor creaks. Then it lifts. A secret stair, winding down into the rock. Nobody knew it was there."),
        say("nan", "The old stair. Only my journal knew about that..."),
        sett(glStairKade=True, glStairSkarra=True),
        n("Up the stair, slowly, comes Kade. Behind him, tall and grey and silent, comes Commander Skarra."),
        n("Kade's face is wet."),
        say("kade", "They've got Pip. They've had her since the Grand Clash. She was never at our aunt's. I'm so sorry. I'm so sorry, Lee."),
        say("kade", "It's you they want. Come with me, and I swear nobody else gets hurt. Not your family. Not Charlee. Nobody."),
        n("Skarra says nothing. Her eyes are flat and grey, like windows with nobody behind them."),
        choose("Kade holds out his hand. What does Lee do?",
               opt("Go with Kade, to keep everyone safe", [
                   say(LEE, "Okay. I'll come."),
                   say("mum", "Lee, NO!"),
                   say(LEE, "Clause one: come home. I will. I promise."),
                   n("Lee kneels and puts his forehead against Charlee's. Charlee whines and pushes against him."),
                   say(LEE, "Stay, boy. Look after them. You're the best boy in the whole world."),
                   n("Then Lee follows Kade down the secret stair, and Skarra follows him. Charlee howls."),
                   sett(glWentWithKade=True, glStairKade=False, glStairSkarra=False),
                   {"alone": True}, {"hero": "ash"},  # Lee has gone: from here the player is Charlee
               ]),
               opt("Refuse", [
                   say(LEE, "No. I'm not going anywhere with you."),
                   n("Skarra moves faster than anyone has ever seen anyone move. She grabs Charlee by the scruff, star-stone still in his mouth, and is down the stair before Lee can blink."),
                   sett(glStairSkarra=False), {"alone": True},
                   say("kade", "Lee, I'm sorry! She'll give him back when you give up the Light yourself! That's what they said! I'm SORRY!"),
                   sett(glStairKade=False),
                   n("Kade runs down after her. Charlee's barking gets fainter, and fainter, and stops."),
                   sett(glRefusedKade=True),
               ])),
        run("greyLighthouse"),
    ]
    S["greyLighthouse"] = [
        mood("menace"),
        n("From the lamp room window, everyone watches the grey ship pull away from the cliff. And through one round window of the ship, for a moment, there is a face."),
        n("A small girl. Grey from head to toe, in a yellow coat. Waving."),
        iff({"flag": "glWentWithKade"}, [], [say(LEE, "Pip.")]),
        n("Then the ship's needle swings round and points at the lighthouse. The great lamp flickers, and dims, and goes out. Grey creeps up the walls, over the floor, over the round table."),
        iff({"flag": "glWentWithKade"}, [
            n("On the deck of the ship, Kade grabs Skarra's arm. \"You PROMISED!\" Skarra shakes him off without a word."),
        ]),
        mood("tender"),
        fade("Night. The grey lighthouse."),
        sett(light="night"),
        n("Nobody talks much. Daddy makes everybody tea. It is terrible tea. Everybody drinks it."),
        say("jude", "Never trusted that Kade fellow, Orla. Shifty eyebrows."),
        say("mum", "Jude."),
        say("jude", "A pretend smile. A gentleman can always tell."),
        iff({"flag": "glWentWithKade"}, [
            n("Charlee won't eat. He lies at the top of the secret stair, nose pressed to the crack, breathing in Lee's scent."),
            n("Then he sneezes, and noses something out of the grey dust. A small brass compass. Kade's. Kade never goes anywhere without it."),
            say("nan", "Inside the lid. There's writing. Scratched in."),
        ], [
            n("Lee sits at the top of the secret stair, alone. No warm dog leaning against him. He has never been this alone in his whole life."),
            n("In the grey dust on the step, something glints. A small brass compass. Kade's. Kade never goes anywhere without it."),
            n("Lee opens the lid. Scratched inside, in Kade's handwriting:"),
        ]),
        n("\"DUE EAST. 320 LEAGUES.\""),
        n("On the map room table, the line runs east from the lighthouse, over Emberglen, over Sunmarch, past Frostmoor, and on into the grey. It ends right in the middle of the Gloam."),
        say("nan", "He left it on purpose."),
        sett(glCompass=True, **{"realm.gloam": True}),
        stage("g79"),
        run("toLonely"),
    ]

    # ---------------- who stands where ----------------
    actors.extend([
        actor("jude-lh", LH, 20, 11, "jude", [run("judeWhy")], {"stage": "g70"}),
        actor("dad-lh", LH, 18, 12, "dad", [run("dadVisit")], {"stage": "g70"}),
        actor("mum-lh", LH, 9, 8, "mum", [run("orlaVisit")], {"stage": "g70"}),
        actor("pram-lh", LH, 10, 8, "loughlan", [say("loughlan", "Ba!")], {"stage": "g70"}, "Lochlann"),
        actor("raid1", LH, 11, 8, "scout", [run("pram")], {"stage": "g72", "not": "glRaidOver"}, "A grey trooper"), actor("raid2", LH, 12, 7, "scout", [run("pram")], {"stage": "g72", "not": "glRaidOver"}, "A grey trooper"),
        actor("pram-raid", LH, 10, 8, "loughlan", [run("pram")], {"stage": "g72", "not": "glRaidOver"}, "Lochlann"),
        *[actor(f"lamp-{who}", LAMP, x, y, look, [], {"stage": "g72", "flag": "glRaidOver"}, name) for who, x, y, look, name in (("nan", 3, 6, "nan", "Nan Tilly"), ("mum", 11, 4, "mum", "Orla"), ("dad", 9, 6, "dad", "Daddy"), ("jude", 9, 4, "jude", "Jude"), ("pram", 11, 5, "loughlan", "Lochlann"))],
        actor("lamp-kade", LAMP, 3, 3, "kade", [], {"stage": "g72", "flag": "glStairKade"}, "Kade"), actor("lamp-skarra", LAMP, 2, 2, "skarra", [], {"stage": "g72", "flag": "glStairSkarra"}, "Commander Skarra"),
    ])
    zones.extend([
        {"map": LH, "area": [9, 9, 11, 9], "when": {"stage": "g72"}, "do": [run("pram")]},
    ])

    # ---------------- battles ----------------
    LEE_U2, CHARLEE_U, battles = G["LEE_U2"], G["CHARLEE_U"], G["battles"]
    trooper = lambda id, row, at, hp, lvl, **kw: unit(id, "Armada trooper", "scout", "foe", row, at, ["baton"], cast="warden", hp=hp, level=lvl, **kw)
    battles.update({
        "gl-lhraid": {
            "id": "gl-lhraid", "name": "The lighthouse raid", "backdrop": "road",
            "intro": ["Captain Hask's raiders. Protect Lochlann!"],
            "won": "The raiders fall back", "lost": "Driven into the tower",
            "units": [LEE_U2, CHARLEE_U,
                      unit("hask", "Captain Hask", "scout", "foe", "front", [182, 104], ["baton", "gl.drain"], cast="warden", hp=110, level=11, shield=True),
                      trooper("lt1", "front", [160, 124], 44, 10), trooper("lt2", "back", [222, 100], 42, 10, shield=True), trooper("lt3", "back", [214, 128], 42, 10)],
        },
    })
