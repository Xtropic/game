"""God Lee, Part 1 "The falling star": Puddlebrook, Lantern Night, the star in the quarry.
Writes data/godlee/story.json (the whole God Lee story; later parts add to it) and the Part 1 battles.

Engine ids: the hero is "rhea" and the bonded partner "ash" (src/edition/edition.ts names them Lee and Charlee).
Stages start "g". Spoken lines are in quotes; narration is not. No word here should hint at what comes later."""
import json, os

ROOT = os.path.join(os.path.dirname(__file__), "../..")
OUT = os.path.join(ROOT, "data/godlee/story.json")
BATTLES = os.path.join(ROOT, "data/battle")


def say(who, text): return {"say": who, "text": text if text[:1] == text[-1:] == '"' and text.count('"') == 2 else '"' + text + '"'}  # somebody reading a page aloud is in speech marks already
def n(text): return {"say": "", "text": text}
def stage(s): return {"stage": s}
def run(s): return {"run": s}
def fade(c): return {"fade": c}
def goto(m, x, y, facing="down"): return {"goto": {"map": m, "x": x, "y": y, "facing": facing}}
def sett(**kw): return {"set": kw}
def toast(t): return {"toast": t}
def sfx(name): return {"sfx": name}
def mood(m): return {"mood": m}
def iff(cond, then, els=None):
    s = {"if": cond, "then": then}
    if els is not None: s["else"] = els
    return s
def opt(label, do): return {"label": label, "do": do}
def choose(prompt, *options): return {"choose": prompt, "options": list(options)}

LEE, CHARLEE = "rhea", "ash"

cast = {
    LEE: "Lee", CHARLEE: "Charlee", "mum": "Orla", "dad": "Daddy", "jude": "Jude", "loughlan": "Loughlan",
    "mayor": "Mayor Pennyworth", "bertram": "Big Bertram",
    "scout": "Grey scout", "skarra": "Commander Skarra", "baker": "Mrs Crumb", "fisher": "Old Salt", "mo": "Mo", "kid": "A small girl", "pottle": "Mr Pottle",
}

objectives = {
    "g1": "The Lantern Launcher is finished. Leave the shed (the door is at the bottom) and find Orla.",
    "g1@gl-puddlebrook": "Find Orla. She's by the cottages on the left of the square.",
    "g2": "Take the Lantern Launcher to Mayor Pennyworth by the well in the square.",
    "g3": "Plenty of time before the contest at sundown. See Mrs Haddock's stall, down the steps to the harbour.",
    "g3?tut.shop": "The contest is at sundown. Look around town, then tell the Mayor you're ready.",
    "g4": "The Launcher shot off east. Chase it out of town along the cliff path (east edge of the square). Charlee has the scent!",
    "g4@gl-cliffpath": "Chase the Launcher east along the cliff path. Charlee has the scent!",
    "g5": "Charlee has the scent. Keep going east to the old quarry.",
    "g6": "Charlee is staring at the sky. Walk out into the middle of the quarry.",
    "g7": "Go home to the shed and get into bed (bottom left).",
    "g8": "Help Mrs Crumb at the bakery (north of the square).",
    "g8?glFlour": "Tell Mrs Crumb her flour cart is free (the bakery).",
    "g8?glFlourAsked": "Free Mrs Crumb's flour cart at the harbour steps.",
    "g9": "Job done. Go back to the old well in the middle of the square.",
    "g12": "Rest.",
    "g13": "Pack for Cloudspire.",
}

# Where the compass needle points, per stage and map ("map?flag" wins while the flag is set).
SH, PB, CP, QY = "gl-shed", "gl-puddlebrook", "gl-cliffpath", "gl-quarry"
goals = {
    "g1": {SH: [4, 6], PB: [6, 6]},
    "g2": {SH: [4, 6], PB: [17, 10]},
    "g3": {SH: [4, 6], PB + "?tut.shop": [17, 10], PB: [15, 17], "gl-harbour?tut.shop": [16, 1], "gl-harbour": [21, 6]},
    "g4": {PB: [31, 12], CP: [33, 5]},
    "g5": {PB: [31, 12], CP: [33, 5], QY: [10, 8]},
    "g6": {QY: [10, 8]},
    "g7": {QY: [0, 7], CP: [0, 5], PB: [11, 5], SH: [2, 5]},
    "g8": {SH: [4, 6], PB + "?glFlour": [20, 7], PB + "?glFlourAsked": [16, 16], PB: [20, 7]},
    "g9": {SH: [4, 6], PB: [16, 12]},
    "g12": {SH: [2, 5]},
}

class Scripts(dict):
    """Scripts by name. Two parts defining the same name would silently replace one another (Part 7's "raid" once
    replaced Part 2's), so a repeated name is an error."""
    def __setitem__(self, k, v):
        assert k not in self, f"script {k!r} defined twice"
        super().__setitem__(k, v)
S = Scripts()

# ---------------- the shed: a new game starts here ----------------
S["opening"] = [
    mood("tender"), {"join": CHARLEE},
    n("Lee's shed smells of oil, toast and dog."),
    say(LEE, "Last bolt... and... done. Charlee, look. The Lantern Launcher. It's finished."),
    say(LEE, "It throws a lantern higher than the bakery chimney. Probably. Unless it blows up. It won't blow up."),
    n("Charlee looks at the Launcher. Charlee looks at Lee. Charlee slowly backs away, one paw at a time, until he is behind Lee."),
    say(LEE, "Fine. You'll see. Tonight's Lantern Night, and this year somebody wins with their brains instead of their biceps."),
    say("mum", "Le-ee! Breakfast! And bring that dog, he's eaten the washing line again!"),
    toast("Walk with the arrow keys or WASD, Shift to run, Enter to talk. Follow the gold needle."),
]

S["shedLook"] = [
    n("Half-built gadgets: a self-buttering toaster, a sock sorter, a pair of springy boots that only jump left."),
    n("Lee's sketchbook lies open: made-up creatures for a made-up future. A lizard with ears like Charlee's. A fish with legs, captioned: \"If the pond dried up, the fish that could gulp air would win. That's evolution!\""),
    n("On the shelf, Lee's globe, with a gold star stuck on Mongolia. Favourite country. No sea at all, and more horses than people."),
]
S["tanks"] = [
    mood("funny"),
    n("Two of the big jars along the back wall are Lee's bug tanks. In the first, a colony of rubber ducky isopods trundles over a mossy log. Each one has a tiny face like a bath duck."),
    say(LEE, "Morning, ducks. Don't tell anyone, but you're my favourite crustaceans."),
    n("In the second tank, Mango the baby turtle is asleep on her rock, wearing a bit of lettuce like a hat."),
    iff({"not": "glMango"}, [
        say(LEE, "People think turtles can climb out of their shells. They can't. The shell is part of her skeleton, ribs and all."),
        n("Charlee presses his nose to the glass. Mango opens one eye, decides he isn't food, and closes it again."),
        sett(glMango=True),
    ]),
    choose("The ducks are restless.",
        opt("Race them (Isopod Derby)", [
            iff({"not": "found.derby"}, [say(LEE, "Bap, you're up. Plank track, three rivals. Mo's lent us Zoom, the small girl's got Crumpet, and Mr Pottle has entered... Gerald."), n("From over the fence, very quietly: \"Hmm.\"")]),
            {"minigame": "derby"}]),
        opt("Leave them be", [])),
]
S["shedDoor"] = [
    iff({"stage": "g1"}, [goto("gl-puddlebrook", 11, 6)], [goto("gl-puddlebrook", 11, 6)]),
]

# ---------------- Puddlebrook in the morning ----------------
S["mum"] = [
    iff({"stage": "g1"}, [
        n("Orla is pushing baby Loughlan up and down in his pram. He's brand new and mostly made of yawns."),
        say("mum", "There he is. The inventor. Did you sleep in that shed again?"),
        say(LEE, "A bit. It's finished, Orla. The Launcher."),
        say("mum", "Is it the one that set fire to Daddy's eyebrows?"),
        say(LEE, "That was the old one. This one has a safety fuse."),
        say("mum", "Then go on, take it to the Mayor before the square fills up. And Lee? Whatever happens tonight, I'm proud of you."),
        say(LEE, "Orla. Nothing's happened yet."),
        say("mum", "I'm getting it in early."),
        n("Orla checks her watch. She has a big case at the town hall after the holiday, and a pile of papers on the table that says DO NOT LET JUDE DRAW ON THESE. Jude has drawn on them."),
        say("mum", "A solicitor reads the small print, Lee. So: safety fuse. Charlee nowhere near it. Promise?"),
        say(LEE, "Promise."),
        n("Loughlan grabs Lee's finger and won't let go. It takes a whole minute to get it back."),
        n("Charlee steals a slice of toast from the windowsill on the way past."),
        stage("g2"),
    ], [
        iff({"stagePrefix": "g"}, [say("mum", "Go on, you'll be late. And keep that dog off the bunting.")]),
    ]),
]

S["dad"] = [
    mood("funny"),
    say("dad", "Lantern Night! Jude's been up since five. He says he's 'helping'. Which worries me."),
    say(LEE, "Helping with what?"),
    say("dad", "He won't say. That also worries me."),
    say("dad", "And Loughlan's been up since three, but he's a baby, so that's just his job."),
    sfx("burp"),
    n("Daddy lets out a burp so long and so loud that a pigeon falls off the roof."),
    say("dad", "Pardon me. That was the bacon. Don't tell Orla."),
    say("mum", "I HEARD THAT."),
    n("Charlee looks at Daddy with deep respect."),
]

S["jude"] = [
    mood("jude"),
    iff({"stage": "g2"}, [
        say("jude", "I say, Lee, old chap! A rocket! Bound for the MOON, what?"),
        say(LEE, "It's a launcher, Jude. It throws lanterns. Don't touch it."),
        say("jude", "Touching it? Heavens, no, old bean. I'm merely holding it."),
        say(LEE, "Holding is touching."),
        say("jude", "...Holding it a frightfully tiny bit."),
        n("Charlee sniffs at Jude's pocket. Something in there smells of sparklers. Jude puts both hands over it."),
        say("jude", "A surprise, old chap. Top secret."),
    ], [
        iff({"stage": "g3"}, [
            say("jude", "Nothing to see here, old bean. Merely helping."),
            say("jude", "Bap banap! Bap bap banap! Tally-ho!"),
            say(LEE, "Jude, what does that even mean?"),
            say("jude", "It means bap banap, old bean. Do keep up."),
            sett(glBap=True),
        ], [say("jude", "Bap banap! How simply scrumptious!")]),
    ]),
]

S["mayor"] = [
    mood("funny"),
    iff({"stage": "g2"}, [
        say("mayor", "Ah! Young Lee! And what is... that?"),
        say(LEE, "The Lantern Launcher, Mayor. It throws a lantern higher than anyone's ever thrown one. By about four houses."),
        say("mayor", "Splendid, splendid. Leave it by the well with the other entries. Big Bertram Hobb has entered his arms again, of course."),
        n("Big Bertram Hobb is the huge man by the well, with arms like hams and a woolly hat he never, ever takes off. Not even in summer."),
        say(LEE, "His arms?"),
        say("mayor", "He throws the lantern. With his arms. He's won six years running. Sundown, Lee. Don't be late."),
        n("A shriek from the bakery stall. A gang of gulls has landed on Mrs Crumb's lantern buns, and the biggest one has a whole bun in its beak."),
        say("baker", "GULLS! My Lantern Night buns! Lee, do something!"),
        say(LEE, "Charlee! Buns in danger!"),
        n("Charlee has never heard more important words."),
        {"battle": "gl-gulls", "win": [
            n("The gulls flap off over the harbour, shrieking rude things. The big one drops its bun. Charlee catches it before it lands."),
            say("baker", "My hero! Both of you! Well. One of you. The other one's eating my stock."),
            sett(glGulls=True),
        ]},
        stage("g3"),
        toast("Chat around town, then see the Mayor."),
    ], [
        iff({"stage": "g3"}, [
            say("mayor", "Ready to start, Lee? Once it begins there's no stopping it."),
            choose("Start the contest?",
                   opt("Start the contest", [run("contest")]),
                   opt("Not yet", [say("mayor", "Don't dawdle. The sun won't wait, and neither will Bertram.")])),
        ], [say("mayor", "What a night. What a night!")]),
    ]),
]

S["baker"] = [
    say("baker", "Lantern buns, Lee! Two for you and one for that hound before he takes it anyway."),
    n("Charlee has already taken it."),
]
S["fisher"] = [
  mood("mystery"),
  iff({"stage": ["g8", "g9"]}, [
    say("fisher", "You see it last night, lad? A light, coming down over the old quarry. Bright as noon for a second."),
    say("fisher", "Half the harbour saw it. Mrs Crumb says it's a sign. The Mayor says it's a firework. I say I've seen nothing like it in sixty years."),
    n("Charlee, the grey stone still in his mouth, looks at the sky and then very hard at nothing."),
  ], [
    say("fisher", "Clear sky tonight. Good for lanterns. Good for falling stars too, my old mum used to say."),
    say(LEE, "They're not really stars. They're bits of space rock burning up in the air. Have you ever seen one land?"),
    say("fisher", "Seen one? Lad, I've seen nothing but fish for sixty years. And the tide. Tide's out this morning. The Moon pulls the sea into a bulge, and the bulge has gone round the other way."),
    iff({"not": "glLaozi"}, [
        say("fisher", "See them sea cliffs? Hard rock. And the sea's only water. But it's winning. The cliffs are always falling, a bit every winter."),
        say("fisher", "There was a wise old fellow, Laozi, a long way off and a long time ago. Said nothing's softer than water, and nothing beats it at wearing down the hard things."),
        say(LEE, "So soft can beat hard. If it keeps going."),
        say("fisher", "Now you're thinking like the sea."),
        sett(glLaozi=True),
    ]),
  ]),
]
S["mo"] = [
    say("mo", "Lee! Is that the Launcher? Can I press the button? Can I? I won't break it."),
    say(LEE, "You broke my last three gadgets, Mo."),
    say("mo", "They were already broken. I just found out first."),
]
S["pottle"] = [
    mood("funny"),
    iff({"stage": ["g1", "g2", "g3"], "flag": "glPottleLadder"}, [
        n("Mr Pottle is admiring his bunting. He gives Lee a slow thumbs up."),
        say("pottle", "Hmm."),
    ], [iff({"stage": ["g1", "g2", "g3"]}, [
        sett(glPottleLadder=True),
        n("Mr Pottle never says a word. He is at the foot of a wobbly ladder, trying to hang one string of bunting. Both ends are tied to his own ankles."),
        say("pottle", "Hmm."),
        choose("The ladder wobbles.",
               opt("Hold the ladder", [
                   n("Lee holds the ladder. Mr Pottle unties his ankles, hangs the bunting perfectly, climbs down, and solemnly hands Lee one jelly bean from his top pocket."),
                   n("He raises one eyebrow. For Mr Pottle, that's a whole speech."),
                   say(LEE, "Er. Thanks, Mr Pottle."),
                   sett(glPottleHelp=True),
               ]),
               opt("Watch what happens", [
                   n("Mr Pottle leans. The ladder leans. Mr Pottle leans the other way. The ladder thinks about it, then walks itself slowly across the square with him on top, like a very tall, very polite giraffe."),
                   n("It stops exactly by the flower stall. He climbs down into a barrow of geraniums, stands up, brushes himself off, and bows."),
                   say("pottle", "Hmm!"),
               ])),
    ], [
        n("Mr Pottle is fighting a deckchair. The deckchair is winning. It has folded him up like a sandwich."),
        say(LEE, "Hold on. It's a scissor hinge. Push that bar down... there."),
        n("The chair pops open. Mr Pottle sits in it, sighs happily, and the chair folds him up again."),
        say("pottle", "...Hmm."),
    ])]),
]

S["kid"] = [
    say("kid", "Is your dog a dog? His ears are bigger than my whole head."),
    say(LEE, "He's mostly a dog. The ears are a mystery."),
]

# ---------------- the contest at sundown ----------------
S["contest"] = [
    fade("Sundown."),
    sett(light="dusk"),
    goto("gl-puddlebrook", 16, 12, "up"),
    mood("hope"),
    n("The whole of Puddlebrook is crammed into the square. Paper lanterns hang from every window."),
    say("mayor", "Welcome, welcome, to Lantern Night! The highest lantern wins the Golden Wick!"),
    n("Big Bertram Hobb steps up, rolls his huge shoulders, and hurls his lantern straight up. The crowd gasps. It's very high."),
    n("Next, Mr Pottle. He doesn't throw his lantern. He ties his lantern and himself to one big balloon, then unties the wrong knot. The lantern sails off into the sky on its own, and Mr Pottle floats gently up on tiptoe, still holding the balloon."),
    n("He hangs there for a moment, a little above the crowd, looking very pleased with himself. Then the balloon pops. He lands neatly on the Mayor's hat."),
    say("pottle", "Hmm."),
    say("mayor", "Higher than the bakery chimney for Bertram! Er, and Mr Pottle has... landed. Can anyone beat that? Young Lee?"),
    {"cut": "gl-lantern"},
    say(LEE, "Okay. Okay. Fuse lit. Three... two..."),
    n("The fuse fizzes green. Fuses aren't supposed to fizz green."),
    say(LEE, "That's not my fuse."),
    sfx("whoosh"),
    n("The Launcher leaps off the stage sideways, bounces off the well, ricochets off a stall full of buns and rockets away east over the rooftops, trailing sparks and one very surprised paper lantern."),
    n("It's Big Bertram's lantern. The winning one. Six years running."),
    n("Big Bertram, the strongest man in Puddlebrook, watches it go. His chin starts to wobble. Then his shoulders. Then all of him."),
    say("mayor", "Well! Bertram's lantern has, er, left the contest. So the highest lantern still over the square is... the one Mr Pottle let go of! Look, it's still going up! Mr Pottle wins the Golden Wick!"),
    say("pottle", "Hmm!"),
    say("bertram", "Six years. SIX Golden Wicks. My lantern's gone to the moon, and the Wick's gone to Mr Pottle."),
    n("He sinks slowly to his knees in the middle of the square, like a very sad tent."),
    say("bertram", "Not a wick. Not a lantern. I've got... I've got... nothing left!"),
    sfx("nothingleft"),
    n("And then a noise comes out of him that nobody in Puddlebrook will ever forget. High. Long. Wobbly. Like a kettle that has just been told some very bad news."),
    n("Mr Pottle pats him on the head."),
    say("pottle", "Hmm."),
    n("Charlee throws his head back and howls along. When they both run out of breath, the whole square goes quiet, apart from a seagull."),
    mood("jude"),
    n("At the back of the crowd, Jude stands up on Daddy's shoulders like a lord on a balcony."),
    say("jude", "I made it GREEN, Lee! Frightfully splendid, what?"),
    say(LEE, "You swapped my fuse? For one of the sparklers?"),
    say("dad", "He found them in the lantern box. He wanted it to be pretty for you."),
    say("jude", "Green is the colour of champions, old chap. You're welcome."),
    choose("Lee is furious.",
           opt("\"You've ruined everything!\"", [
               mood("sad"), say(LEE, "A whole year I built that! You've ruined everything!"),
               n("Jude's grand face crumples, just for a moment. He hides it in Daddy's hair."),
               {"set": {"glAngry": True}},
           ]),
           opt("\"Just help me find it.\"", [
               say(LEE, "It was very green, Jude. Now I need to go and find it."),
               say("jude", "Frightfully green. Terribly sorry, old chap."),
               {"set": {"glCalm": True}},
           ])),
    mood("heroic"),
    n("Charlee doesn't wait. His nose goes down, his ears go up, and he's off across the square towards the east road."),
    say(LEE, "It went east. The sun sets in the west, so east is... away from the sunset. Charlee! Wait for me!"),
    stage("g4"),
]

# ---------------- the cliff path and the quarry ----------------
S["leaveTown"] = [
    goto("gl-cliffpath", 1, 5, "right"),
]
S["backToTown"] = [goto("gl-puddlebrook", 30, 12, "left")]

S["pathFight"] = [
    n("Something rustles in the gorse. Three pairs of yellow eyes. Thornpups, all prickles and bad temper, and they can smell the lantern buns from the bakery stall on Lee's clothes."),
    {"battle": "gl-thornpups", "win": [
        n("The last thornpup squeaks and scrambles back into the gorse with half a bun."),
        say(LEE, "Good boy, Charlee. Which way did it go?"),
        n("Charlee sneezes, points his nose east, and trots on."),
        sett(glPups=True), stage("g5"),
    ]},
]

S["toQuarry"] = [goto("gl-quarry", 1, 7, "right")]
S["fromQuarry"] = [goto("gl-cliffpath", 32, 4, "left")]

S["quarryEnter"] = [
    mood("mystery"),
    n("The old quarry. Nobody has cut stone here for a hundred years. The Launcher lies on its side by the rim, still smoking, still in one piece."),
    say(LEE, "There you are! Not even a dent. I am a genius."),
    n("Charlee isn't looking at the Launcher. He's looking up."),
    stage("g6"),
]

S["star"] = [
    mood("wonder"),
    {"cut": "gl-starfall"},
    sett(glStarLanded=True),
    n("A light is falling out of the sky. Not a lantern. Too bright, too white, too fast."),
    n("It comes down in the middle of the quarry with a sound like a giant bell being rung underwater. The ground shivers. Then everything goes very still."),
    say(LEE, "Charlee... stay behind me."),
    n("Charlee does not stay behind Lee. Charlee never stays behind Lee."),
    n("In a little crater lies a stone the size of an apple, glowing gold, humming softly, warm as bread."),
    say(LEE, "It's a meteorite. A real one! Look, that black skin is fusion crust. It melts like that coming down through the air, it's going so fast."),
    say(LEE, "Charlee, a piece of space fell out of the sky and nobody saw it but us."),
    say(LEE, "Hang on. Real ones land cold. Only the outside melts on the way down; the inside is still freezing from space. So why is this one warm?"),
    choose("The star is humming.",
           opt("Pick it up", [n("Lee picks it up.")]),
           opt("Poke it with a stick first", [n("Lee pokes it with a stick. Nothing happens. He picks it up.")])),
    n("At the same moment, Charlee shoves his nose in and licks the stone. For one heartbeat the light runs up Lee's arms like warm water, and up Charlee's whiskers too. Lee's hair stands on end. Charlee's ears stand on end."),
    n("Then it's gone. The stone in his hand is grey and cold and ordinary."),
    sett(glStar=True),
    say(LEE, "Oh. It went out."),
    say(CHARLEE, "...Wuff?"),
    say(LEE, "Must have been a dud. Typical. First star I ever find and it's broken."),
    mood("tender"),
    say("dad", "LEE! Are you down there?"),
    n("A lantern bobs down the quarry slope. It's Daddy, out of breath, with Jude on his shoulders in his pyjamas and wellies."),
    say(LEE, "You came all this way?"),
    sfx("trump"),
    n("Daddy bends over to get his breath back, and a loud, rumbling trump echoes round the whole quarry. Something small flaps away into the dark."),
    say("dad", "...That was the quarry. Old quarries make noises."),
    say("jude", "It was DADDY. How frightfully uncouth."),
    say("dad", "He wouldn't go to bed until we'd found you. I tried. Orla tried. Loughlan cried at him."),
    say("jude", "Most awfully sorry about your rocket, Lee, old chap."),
    iff({"flag": "glAngry"}, [
        say(LEE, "I'm sorry I shouted, Jude. It wasn't your fault. Not really."),
        n("Jude holds out a squashed lantern bun from his pyjama pocket. It's been in there a long time. Lee eats it anyway."),
    ], [
        say(LEE, "It's okay. It found its own way here. Look, not even a dent."),
        say("jude", "Because it was GREEN, what? Told you so."),
        n("Lee tries very hard not to laugh, and fails."),
    ]),
    n("Daddy carries the Launcher, Lee carries the lantern, and Jude rides on Daddy's shoulders, naming all the stars, mostly wrongly, all the way home. Charlee carries the grey stone in his mouth, and won't give it back."),
    fade("Home."),
    sett(light="night"),
    goto("gl-puddlebrook", 11, 6, "up"),
    stage("g7"),
]

S["bed"] = [
    iff({"stage": "g7"}, [
        n("Lee lies awake for a long time. His fingertips tingle, the way they do after a static shock off the trampoline."),
        say(LEE, "Night, Charlee."),
        n("Charlee is asleep already, curled round the grey stone, snoring."),
        fade("Morning."),
        sett(light="day"),
        stage("g8"),
        goto("gl-shed", 3, 5, "left"),
        run("morning"),
    ], [
        iff({"stage": "g12"}, [run("wakeAfter")], [n("It's the middle of the day. There's far too much to do.")]),
    ]),
]

# ---------------- the next day: town life ----------------
S["morning"] = [
    mood("home"),
    n("Charlee is sitting on Lee's chest, the grey stone in his mouth, tail going like a windmill."),
    say(LEE, "Morning. You're heavy. Have you been eating stones?"),
    n("Lee wriggles out from under him and rolls out of bed."),
    toast("Q (X on a controller): silly dance. Try it near people."),
    n("Lee tries to take the stone. Charlee growls, very politely, and won't let go. It's cold now. Just a stone. Charlee doesn't care."),
    say("mum", "Lee! Mrs Crumb needs a hand at the bakery! And Mo's been knocking since dawn, if you've got time."),
]
S["crumbJob"] = [
    mood("funny"),
    iff({"stage": "g8", "not": "glFlour"}, [
        say("baker", "Lee, love, my flour cart's stuck at the harbour steps and my back's not what it was. Would you fetch me a sack?"),
        say(LEE, "On it."),
        sett(glFlourAsked=True),
    ], [
        iff({"flag": "glFlour", "not": "glFlourDone"}, [
            say("baker", "You star! Here, a lantern bun, still warm. One for the hound too, before he takes it. Go and eat them by the old well, love. Best seat in town."),
            n("Charlee is already licking crumbs off his nose. Nobody saw him move."),
            sett(glFlourDone=True), run("dayCheck"),
        ], [say("baker", "Off you go, I've buns in the oven.")]),
    ]),
]
S["flourCart"] = [
    mood("funny"),
    iff({"flag": "glFlourAsked", "not": "glFlour"}, [
        n("The cart's wheel is jammed against a step. Lee jams a plank under it and leans on the end, gently."),
        n("The cart doesn't pop free. It LEAPS. It bounces up the steps, rolls right across the square, and stops, very politely, outside the bakery door."),
        say(LEE, "A lever. Push the long end, and the short end does the heavy work. That's how levers work."),
        say(LEE, "But they don't work like THAT."),
        mood("mystery"), n("Lee looks at his hands. His fingertips are tingling again."),
        sett(glFlour=True),
    ], [n("Crates of this and that.")]),
]
S["moJob"] = [
    mood("funny"),
    iff({"not": "glMo"}, [
        say("mo", "Lee! The springy boots! You said I could test them!"),
        say(LEE, "I said maybe. They only jump left."),
        say("mo", "So I'll jump left. Please please please."),
        choose("Let Mo try the springy boots?",
               opt("\"Go on then.\"", [
                   n("Mo straps them on, bends her knees, and boings sideways straight into a stall awning. She bounces off it, lands on her feet, and beams."),
                   say("mo", "Best. Day. EVER."),
                   sett(glMoBoots=True),
               ]),
               opt("\"Not till they can turn right.\"", [
                   say("mo", "Fine. But when they can, I'm first."),
               ])),
        sett(glMo=True), run("dayCheck"),
    ], [say("mo", "When you build rocket boots, I'm first. I've decided.")]),
]
S["dayCheck"] = [
    iff({"flag": "glFlourDone"}, [stage("g9")]),
]

# ---------------- the grey ship ----------------
S["greyShip"] = [
    goto(PB, 16, 12, "right"),  # clear of where the scouts and Skarra land
    mood("armada"),
    n("A shadow slides over the square. Everyone looks up."),
    n("A ship is hanging in the sky over Puddlebrook. Not a sailing ship. A long grey hull with no sails at all, humming, held up by nothing."),
    say("fisher", "Now that's not a lantern."),
    n("On the ship's nose a huge grey needle swings round and round, like a compass looking for north. Then it stops, and points straight down at the square."),
    say(LEE, "That's a compass needle. But it isn't pointing north. It's pointing at us."),
    sett(glScoutsDown=True),
    n("Three figures drop from it on ropes and land in the square. Grey armour, grey cloaks. Where their boots touch the cobbles, the colour runs out of the stones like water out of a sponge."),
    sett(light="ash"),
    say("scout", "By order of the Grey Armada! A star fell on this town last night. Hand it over, and nobody needs to go grey."),
    n("The bunting on the stalls fades from red to grey. Mrs Crumb's geraniums go grey. A little girl's yellow coat goes grey, and she starts to cry."),
    say(LEE, "Charlee. Don't. Move."),
    n("Charlee, the grey stone still in his mouth, slowly backs behind Lee's legs."),
    say("scout", "You. Boy. What's the dog got?"),
    choose("The scout is walking towards Charlee.",
           opt("\"Just a stone. He likes stones.\"", [say("scout", "Then he won't mind giving it to me.")]),
           opt("\"Leave my dog alone!\"", [say("scout", "Brave. Stupid, but brave.")])),
    say(LEE, "Mo! My gadgets! Top shelf, red box. Throw me the box!"),
    n("Mo runs. She's back before the scouts have finished laughing, and lobs a red box over their heads. Lee catches it with both arms."),
    n("Pop-bangs: a little bottle, baking soda, vinegar and a cork. Shake it, and the gas has nowhere to go but out, all at once."),
    n("The scouts draw grey batons that hum like angry bees."),
    {"battle": "gl-scouts", "win": [
        n("The last scout sits down hard on the edge of the well, spluttering."),
        say(LEE, "Ha! Brains beat batons!"),
        run("skarra"),
    ]},
]
S["skarra"] = [
    mood("skarra"),
    sett(glSkarraDown=True),
    n("A fourth figure drops from the ship and lands without a sound. Taller. A long grey coat, a silver mask pushed up on her forehead, and eyes that look bored by everything."),
    say("skarra", "Three scouts. Beaten by a boy and a mop with ears."),
    say(LEE, "He's not a mop!"),
    say("skarra", "I'm Commander Skarra. I've crossed half the world for that star, inventor, and I'm very, very tired. Lord Umbrax wants it. Lord Umbrax gets what he wants. Give it to me."),
    n("Charlee growls round the stone. It's the first time Lee has ever heard him growl like that."),
    say("skarra", "Very well. Then I'll take the dog."),
    n("Mo skids back across the square and stuffs a lantern bun into Lee's hand. He eats it in two bites. Charlee eats the other one in one."),
    {"set": {"glLight": 1, "health.rhea": 1, "health.ash": 1}},
    {"battle": "gl-skarra", "win": [run("afterBurst")]},
]
S["afterBurst"] = [
    mood("dread"),
    n("Lee doesn't remember the next part. Not properly."),
    n("He remembers Charlee yelping. He remembers something huge and hot and gold coming up out of his chest like a sunrise. He remembers Skarra's face, for one second, looking scared."),
    n("For a few seconds, Lee was something else: blazing gold, lifted right off his feet, his tweed cap shining like a halo."),
    sett(glScoutsDown=False, glSkarraDown=False),
    n("Then light. Everywhere. The grey ship lurching away into the clouds, smoking. The scouts running."),
    n("And the old stone well in the middle of the square, a hundred years old, cracking straight down the middle, its little roof sliding slowly into the street."),
    sett(glWellBroken=True),
    sett(light="dusk"),
    n("The colour comes creeping back into the cobbles. Somewhere a dog is licking Lee's face. Then nothing."),
    fade("Later."),
    sett(light="night"),
    goto("gl-shed", 1, 4, "down"),
    stage("g12"),
    run("wakeAfter"),
]
S["wakeAfter"] = [
    mood("tender"),
    n("Lee wakes up in his own bed in the shed. Charlee is pressed against him so hard it's difficult to breathe. Orla is right beside him, with Loughlan asleep in his pram. Daddy is leaning by the door."),
    say("mum", "There he is."),
    say(LEE, "Is Charlee okay?"),
    say("dad", "Charlee is fine. Charlee has eaten a whole pie to calm his nerves. Lee... what happened out there?"),
    say(LEE, "I don't know. I was so scared she'd hurt him, and then it was like... like being a lightbulb. I couldn't stop it."),
    say("mum", "The old well's gone, love. Nobody was hurt. But people are frightened."),
    say("dad", "The Mayor's asking questions. About the star."),
    say("mum", "And nobody is answering any questions without their solicitor present. Which is me. So the Mayor can wait."),
    n("Orla lifts Loughlan out of his pram. He is wearing a fat red woolly bobble hat that is definitely not his. It comes down over his eyes."),
    say(LEE, "Whose hat is that?"),
    say("mum", "Mrs Crumb's. And the green one in the pram is Old Salt's, and the stripy one is the Mayor's winter hat. He's been collecting all morning."),
    say("dad", "Everyone came round to see if you were all right. Nobody left with their hat."),
    say("mum", "He just doesn't like a cold head. Do you, my love?"),
    n("Loughlan grips the bobble with both fists, very pleased with himself, and refuses to discuss it."),
    choose("Loughlan has a pram full of other people's hats.",
           opt("\"Let him keep them. He's cold.\"", [
               say(LEE, "Let him keep them. He's a baby. He needs them more than the Mayor does."),
               n("Loughlan makes a small, satisfied noise. The hats are his now. Everyone in Puddlebrook knows this."),
               sett(glHatsKept=True),
           ]),
           opt("\"I'll take them back later.\"", [
               say(LEE, "I'll take them back later. Probably. If he lets go."),
               n("Loughlan does not let go."),
               sett(glHatsBack=True),
           ])),
    say("dad", "And there's this. Charlee dug it out of the rubble of the well. It was sealed inside the old foundation stone."),
    n("It's a drawing, very old, of a person standing on a cliff with light pouring out of them, just like... just like that. Under it, in faded ink: Cloudspire. Ask for the tea."),
    say("mum", "The foundation stone says the well was built by 'the Keepers of the Light'. Nobody in Puddlebrook has known what that meant for a hundred years."),
    say(LEE, "Ask for the tea? What's that supposed to mean?"),
    n("Charlee sneezes. A tiny gold spark pops out of his nose and fizzles away."),
    choose("What does Lee tell the town about the star?",
           opt("The truth: the star, the light, everything", [
               say(LEE, "I'll tell them. All of it. I don't want to lie."),
               say("mum", "That's our Lee. Some of them won't like it. We'll stand with you. And I'll do the talking if anyone gets silly."),
               sett(glTruth=True),
           ]),
           opt("That he doesn't know what happened", [
               say(LEE, "I'll tell them I don't know what happened. Because I don't."),
               say("dad", "That's true enough. And it's more than the Mayor knows."),
               sett(glSecret=True),
           ])),
    say("mum", "Lee. That woman will come back. Not for the star this time. For you. And next time half the town might be standing in the way."),
    say("dad", "Then he can't be here when she does. And whoever drew this might know what's happening to him. Nobody here does."),
    n("Orla looks at Daddy for a long time. Then she looks at Lee, the way she looks at papers she's about to sign."),
    say("mum", "Terms. You write home every week. You eat something green. You do NOT fly anything you built yourself. And Daddy takes you on the sky-ferry and sees you all the way up to Cloudspire himself."),
    say(LEE, "...Deal."),
    say("dad", "I'll pack the snacks. And the dog's snacks. And the snacks for the dog's snacks."),
    iff({"flag": "glTruth"}, [
        n("Later, through the shed window, Lee hears people in the lane. 'Lit up like a lantern, he did.' 'Saved the town, though.' 'Smashed the old well, though.' Some curtains twitch shut as he looks out."),
        n("On the step is a bag of warm buns, with a note in Mrs Crumb's writing: FOR THE HERO. AND THE HOUND."),
    ], [
        n("Later, on the step, there's a bag of warm buns, with a note in Mrs Crumb's writing: GET WELL SOON, LOVE. NOBODY KNOWS WHAT HAPPENED. Lee does, a little bit. He feels worse, somehow."),
    ]),
    n("Charlee pushes the grey stone deep under Lee's pillow, where nobody will find it, and looks very pleased with himself."),
    say(LEE, "...Okay. Okay. We're going to Cloudspire."),
    stage("g13"),
    run("toFerry"),
]


# ---------------- finds: little things to pick up on each map ----------------
HAT = "Lee pockets it. Loughlan will want this. Loughlan wants every hat."
S["findSalt"] = [
    n("A woolly fishing beanie is snagged on a lobster pot by the harbour steps. It smells powerfully of fish."),
    say(LEE, "Old Salt's spare. He's got about nine."), n(HAT),
    sett(**{"hat.salt": True}), toast("Hat for Loughlan: Old Salt's beanie!"),
]
S["findPottle"] = [
    mood("funny"),
    n("Behind Mr Pottle's ladder: a knitted tea cosy, and a fat coil spring off an old mattress."),
    say(LEE, "A spring like that stores energy when you squash it, and gives it all back at once. That's going in a gadget."),
    say(LEE, "And the tea cosy is... basically a hat."), n(HAT),
    n("From somewhere above, very quietly: \"Hmm.\""),
    sett(**{"hat.pottle": True, "glSpring": True}),
    toast("Found a coil spring, and a hat for Loughlan: a tea cosy!"),
]
S["findScarecrow"] = [
    mood("funny"),
    n("A scarecrow guards a patch of cliff-top cabbages. It is wearing a really excellent knitted hat."),
    say(LEE, "Sorry, mate. You don't feel the cold."), n("Charlee growls at the scarecrow, just in case."), n(HAT),
    sett(**{"hat.scarecrow": True}), toast("Hat for Loughlan: a scarecrow's hat!"),
]
S["findFossil"] = [
    mood("wonder"),
    n("A grey stone on the quarry floor has a perfect coil pressed into it, ribbed like a snail shell."),
    say(LEE, "An ammonite! This was alive in the sea, millions and millions of years ago. This quarry used to be the bottom of an ocean."),
    say(CHARLEE, "Wuff?"), say(LEE, "No, you can't eat it. It's rock now."),
    sett(glFossil=True), toast("Found an ammonite fossil!"),
]
S["findBalaclava"] = [
    n("A woolly balaclava lies on a ledge, grey with quarry dust. Someone lost it years ago."),
    say(LEE, "It's got a hole for your face. Loughlan's going to look like a tiny bank robber."), n(HAT),
    sett(**{"hat.quarry": True}), toast("Hat for Loughlan: a balaclava!"),
]

# ---------------- who stands where ----------------
def actor(id, map, x, y, look, talk, when=None, name=None):
    a = {"id": id, "map": map, "x": x, "y": y, "look": look, "talk": talk}
    if when: a["when"] = when
    if name: a["name"] = name
    return a

DAY = {"stage": ["g1", "g2", "g3", "g8", "g9"]}
SQUARE = {"stage": [*DAY["stage"], "g10"]}  # still there when the grey ship comes
actors = [
    actor("mum", "gl-puddlebrook", 6, 6, "mum", [run("mum")], {"stage": ["g1", "g2", "g3", "g4"]}),
    actor("pram", "gl-puddlebrook", 7, 7, "loughlan", [n("Baby Loughlan, fast asleep, wearing somebody else's hat.")], {"stage": ["g1", "g2", "g3"]}, "Loughlan"),
    actor("wake-mum", "gl-shed", 3, 4, "mum", [say("mum", "Rest, Lee.")], {"stage": "g12"}, "Orla"),
    actor("wake-pram", "gl-shed", 3, 5, "loughlan", [n("Loughlan is asleep, both fists up by his ears.")], {"stage": "g12"}, "Loughlan"),
    actor("wake-dad", "gl-shed", 5, 5, "dad", [say("dad", "Back to sleep, champ.")], {"stage": "g12"}, "Daddy"),
    actor("dad", "gl-puddlebrook", 8, 9, "dad", [run("dad")], DAY),
    actor("jude", "gl-puddlebrook", 14, 8, "jude", [run("jude")], {"stage": ["g2", "g3"]}),
    actor("mayor", "gl-puddlebrook", 17, 10, "mayor", [run("mayor")], {"stage": ["g2", "g3"]}),
    actor("baker", "gl-puddlebrook", 20, 7, "baker", [run("baker")], {"stage": ["g1", "g2", "g3", "g9", "g10"]}),
    actor("fisher", "gl-puddlebrook", 15, 16, "fisher", [run("fisher")], SQUARE),
    actor("mo", "gl-puddlebrook", 22, 12, "mo", [run("mo")], {"stage": ["g1", "g2", "g3"]}),
    actor("mo2", "gl-puddlebrook", 22, 12, "mo", [run("moJob")], {"stage": ["g8", "g9", "g10"]}),
    actor("baker2", "gl-puddlebrook", 20, 7, "baker", [run("crumbJob")], {"stage": ["g8"]}),
    actor("kid", "gl-puddlebrook", 14, 12, "kid", [run("kid")], SQUARE),
    *[actor(f"scout{i}", "gl-puddlebrook", x, y, "scout", [], {"stage": "g10", "flag": "glScoutsDown"}, "Grey scout") for i, (x, y) in enumerate(((18, 10), (20, 11), (14, 10)))],
    actor("skarra-square", "gl-puddlebrook", 18, 12, "skarra", [], {"stage": "g10", "flag": "glSkarraDown"}, "Commander Skarra"),
    actor("pottle", "gl-puddlebrook", 21, 8, "pottle", [run("pottle")], DAY),
    # finds: a glint until picked up
    actor("f-salt", "gl-puddlebrook", 18, 17, "glint", [run("findSalt")], {"not": "hat.salt"}, "Something woolly"),
    actor("f-pottle", "gl-puddlebrook", 23, 8, "glint", [run("findPottle")], {"not": "hat.pottle"}, "Behind the ladder"),
    actor("f-scarecrow", "gl-cliffpath", 6, 7, "glint", [run("findScarecrow")], {"not": "hat.scarecrow"}, "A scarecrow"),
    # props the words promise: the jammed flour cart (then outside the bakery), Pottle's ladder, the Launcher in the quarry, the star's crater
    actor("p-cart", "gl-puddlebrook", 16, 17, "flourcart", [run("flourCart")], {"not": "glFlour"}, "Mrs Crumb's flour cart"),
    actor("p-cart2", "gl-puddlebrook", 22, 6, "flourcart", [n("Mrs Crumb's flour cart, parked very politely outside the bakery. There is a Lee-shaped dent in one sack.")], {"flag": "glFlour"}, "Mrs Crumb's flour cart"),
    actor("p-well", "gl-puddlebrook", 16, 11, "wellbroken", [n("The old well, split clean down the middle. Its little roof is lying in the street like a dropped hat."), say(LEE, "I did that. Without even trying.")], {"flag": "glWellBroken"}, "The broken well"),
    actor("p-ladder", "gl-puddlebrook", 22, 8, "stepladder", [n("Mr Pottle's stepladder. It wobbles if you look at it. It wobbles if you don't.")], DAY, "A wobbly ladder"),
    actor("p-launcher", "gl-quarry", 3, 6, "launcher", [n("The Lantern Launcher, on its side, still smoking. Not even a dent."), say(LEE, "You absolute legend.")], {"stage": ["g5", "g6"]}, "The Lantern Launcher"),
    actor("p-crater", "gl-quarry", 10, 8, "starcrater", [n("The stone in the crater hums, warm as bread.")], {"stage": "g6", "flag": "glStarLanded", "not": "glStar"}, "A glowing stone"),
    actor("p-crater2", "gl-quarry", 10, 8, "starcrater-grey", [n("Just a little crater now, still warm round the edges.")], {"stage": "g6", "flag": "glStar"}, "A little crater"),
    actor("f-fossil", "gl-quarry", 14, 10, "glint", [run("findFossil")], {"not": "glFossil"}, "A ribbed stone"),
    actor("f-balaclava", "gl-quarry", 6, 9, "glint", [run("findBalaclava")], {"not": "hat.quarry"}, "Something woolly"),
]

looks_cart = {"map": "gl-puddlebrook", "tile": "crate", "do": [run("flourCart")]}
FREE = [f"g{i}" for i in (*range(30, 70), *range(100, 108), 110) if i != 31]  # Lee can sail about: the cliff path and the quarry stay open (g31 has its own way out)
steps = [
    {"map": "gl-shed", "at": [4, 6], "do": [run("shedDoor")]},
    {"map": "gl-puddlebrook", "at": [11, 5], "do": [goto("gl-shed", 4, 5, "up")]},
    {"map": "gl-puddlebrook", "at": [5, 17], "do": [n("Locked. Through the letterbox: a cat, asleep on the mat, not getting up for anybody.")]},
    {"map": "gl-puddlebrook", "at": [31, 12], "when": {"stage": ["g4", "g5", "g6", *FREE]}, "do": [run("leaveTown")]},
    {"map": "gl-cliffpath", "at": [0, 5], "do": [run("backToTown")]},
    {"map": "gl-cliffpath", "at": [33, 4], "when": {"stage": ["g5", "g6", *FREE]}, "do": [run("toQuarry")]},
    {"map": "gl-cliffpath", "at": [33, 5], "when": {"stage": ["g5", "g6", *FREE]}, "do": [run("toQuarry")]},
    {"map": "gl-cliffpath", "at": [33, 6], "when": {"stage": ["g5", "g6", *FREE]}, "do": [run("toQuarry")]},
    {"map": "gl-quarry", "at": [0, 7], "do": [run("fromQuarry")]},
]
zones = [
    {"map": "gl-puddlebrook", "area": [14, 10, 18, 13], "when": {"stage": "g9"}, "do": [stage("g10"), run("greyShip")]},
    {"map": "gl-cliffpath", "area": [12, 2, 14, 8], "when": {"stage": "g4", "not": "glPups"}, "do": [run("pathFight")]},  # the whole width: walked round, over the grass at the top, the way out to the quarry never opened
    {"map": "gl-quarry", "area": [2, 5, 4, 9], "when": {"stage": "g5"}, "do": [run("quarryEnter")]},
    {"map": "gl-quarry", "area": [8, 6, 13, 11], "when": {"stage": "g6"}, "do": [run("star")]},
    {"map": "gl-shed", "area": [1, 5, 2, 5], "when": {"stage": ["g7", "g12"]}, "do": [run("bed")]},
]
looks = [
    looks_cart,
    {"map": "gl-shed", "tile": "table", "do": [run("shedLook")]},
    {"map": "gl-shed", "tile": "shelf", "do": [run("tanks")]},
]

# ---------------- battles ----------------
def unit(id, name, look, side, row, at, skills, **kw):
    u = {"id": id, "name": name, "look": look, "side": side, "row": row, "skills": skills, "at": at}
    u.update(kw)
    return u

LEE_U = unit(LEE, "Lee", LEE, "ally", "front", [86, 94], ["gl.combo", "gl.launch", "gl.squirt", "gl.zap", "sing"], cast=LEE, hp=50)
# Battles 2.0: the scouts are where Lee's Lantern Night gadget bag opens up
LEE_P1 = dict(LEE_U, skills=["gl.combo", "gl.launch", "gl.squirt", "gl.zap", "gl.popbang", "sing"])  # Part 1: one new idea per fight
LEE_U2 = dict(LEE_U, skills=["gl.combo", "gl.launch", "gl.sweep", "gl.shove", "gl.squirt", "gl.zap", "gl.popbang", "gl.lantern", "smoke"])  # from Part 2: the whole gadget bag
CHARLEE_U = unit(CHARLEE, "Charlee", "ash", "ally", "front", [62, 124], [], hp=30, kith=True, bonded=LEE)
battles = {
    "gl-gulls": {
        "id": "gl-gulls", "name": "Gulls at the bun stall", "backdrop": "yard",
        "intro": ["Gulls! Loud, greedy and after Mrs Crumb's buns.", "Press just as each ring closes: to keep a combo going, or to block a dive. Too early and it fails."],
        "won": "The gulls give up", "lost": "The gulls win the buns",
        "units": [dict(LEE_U, skills=["gl.combo", "gl.launch"]), CHARLEE_U,
                  unit("gu1", "Gull", "gull", "foe", "front", [170, 98], ["peck"], hp=10, kith=True, level=1),
                  unit("gu2", "Gull", "gull", "foe", "front", [194, 120], ["peck"], hp=10, kith=True, level=1),
                  unit("gu3", "Big gull", "gull:#8a949e", "foe", "back", [222, 104], ["peck"], hp=14, kith=True, level=1)],
    },
    "gl-thornpups": {
        "id": "gl-thornpups", "name": "Thornpups on the cliff path", "backdrop": "meadow",
        "intro": ["Thornpups: prickly, hungry and very rude.", "New: Squirt a thornpup (Wet), then Zap it. Salty, dirty water carries electricity!"],
        "won": "The thornpups run for it", "lost": "Chased back down the path",
        "units": [LEE_U, CHARLEE_U,
                  unit("tp1", "Thornpup", "gl-thornpup", "foe", "front", [168, 100], ["nip"], hp=20, kith=True, level=1),
                  unit("tp2", "Thornpup", "gl-thornpup", "foe", "front", [192, 120], ["nip"], hp=20, kith=True, level=1),
                  unit("tp3", "Big thornpup", "gl-thornpup:#c08a5a", "foe", "back", [222, 104], ["nip"], hp=26, kith=True, level=1)],
    },
    "gl-scouts": {
        "id": "gl-scouts", "name": "Grey scouts in the square", "backdrop": "yard",
        "intro": ["Grey scouts with humming batons.", "New: the Pop-bang. Shake, throw, and it bursts all over them."],
        "won": "The scouts are beaten", "lost": "Knocked down in the square",
        "units": [LEE_P1, CHARLEE_U,
                  unit("sc1", "Grey scout", "scout", "foe", "front", [168, 96], ["baton"], cast="warden", hp=24, level=1),
                  unit("sc2", "Grey scout", "scout", "foe", "front", [192, 118], ["baton"], cast="warden", hp=24, level=1),
                  unit("sc3", "Grey scout", "scout", "foe", "back", [222, 102], ["baton"], cast="warden", hp=20, level=1)],
    },
    "gl-skarra": {
        "id": "gl-skarra", "name": "Commander Skarra", "backdrop": "yard",
        "intro": ["Commander Skarra. Far stronger than Lee.", "She wants Charlee."],
        "won": "The Armada flees", "lost": "Skarra is too strong",
        "mustBurst": True,
        "units": [LEE_P1, CHARLEE_U,
                  unit("skarra", "Commander Skarra", "skarra", "foe", "front", [180, 104], ["baton", "gl.drain"], cast="warden", hp=84, level=8)],
    },
}
import sys
sys.path.insert(0, os.path.dirname(__file__))
import part2, part3, part4, part5, part6, part7, part8, part9, part10, districts, hidden, interiors, company, hq, critters, treasures
part2.add(globals())
part3.add(globals())
part4.add(globals())
part5.add(globals())
part6.add(globals())
part7.add(globals())
part8.add(globals())
part9.add(globals())
part10.add(globals())
districts.add(globals())
hidden.add(globals())
interiors.add(globals())
_were = ({id(a) for a in actors}, set(S), {id(t) for t in steps})  # the first story, before the cities and adventure places came
import cities; cities.add(globals())  # cities and towns: every city_*.py (cities.py says how to add one)
import adventures; adventures.add(globals())  # adventure places: every adv_*.py (adventures.py says how to add one)

import purse; purse.lighten([a for a in actors if id(a) not in _were[0]], [S[k] for k in S if k not in _were[1]], [t for t in steps if id(t) not in _were[2]])

# Brain Sparks (audit 9: choosing didn't matter in science questions): the right answer first time earns a Brain Spark
# and 10 coin, once per question. The count shows in the notebook's Ranks page.
QUIZ = [("chorePour", 1), ("choreLeaves", 0), ("lamp", 0), ("mayorHerald", 0), ("engine", 0), ("engineGo", 0), ("fog", 0),
        ("brakkTrials", 0), ("voyage", 0), ("clatterHunt", 0), ("reservoir", 0), ("tansy", 0), ("socratic", 0),
        ("still", 0), ("crossing", 0), ("gerDoors", 0), ("judeWhy", 0), ("roadStart", 0), ("lastDoor", 0), ("haldis", 0), ("sunkBell", 0)]
def _spark(key):
    return iff({"not": key}, [{"set": {key: True}}, {"add": {"brainSparks": 1}}, {"pay": -10, "then": []}, toast("Sharp thinking! +1 Brain Spark, +10 coin")])
def _quiz(steps, name, right, seen, keys=None):
    keys = keys if keys is not None else {}
    for st in steps:
        if not isinstance(st, dict): continue
        if "choose" in st and not st.get("_q"):
            st["_q"] = True
            # a re-ask of the same question (after a wrong try) shares its key, so a retry never pays
            if st["choose"] not in keys: seen[0] += 1; keys[st["choose"]] = f"bs.{name}.{seen[0]}"
            key = keys[st["choose"]]
            for i, o in enumerate(st["options"]):
                if i == right: o["do"].insert(0, _spark(key))
                else: o["do"].insert(0, {"set": {key: True}})
            for o in st["options"]: _quiz(o["do"], name, right, seen, keys)
            # move the right answer around, so it isn't always the first one
            k = (seen[0] + len(name)) % len(st["options"])
            st["options"] = st["options"][k:] + st["options"][:k]
        for k2 in ("then", "else"):
            if isinstance(st.get(k2), list): _quiz(st[k2], name, right, seen, keys)
_qn = 0
for name, right in QUIZ:
    seen = [0]; _quiz(S[name], name, right, seen); assert seen[0], name; _qn += seen[0]
assert _qn >= 28, _qn
def _unmark(x):
    if isinstance(x, dict): x.pop("_q", None); [_unmark(v) for v in x.values()]
    elif isinstance(x, list): [_unmark(v) for v in x]
_unmark(S)

# Traders (audit 10: coin had nothing to buy and the Gear tab stayed empty): each opens a stall from data/towns/shops.json.
TRADERS = {"hb-market": "gl-market", "in-weaver": "gl-cloud", "lw-gears": "gl-clang", "in-netmaker": "gl-tide",
           "in-hotbread": "gl-ember", "in-brass": "gl-sun", "fl-fish": "gl-frost"}
TRADER_LINE = {"gl-market": "The market stall sells honey salves, tea, gadget parts, a padded hoodie, and the first upgrade for Lee's wrench.",
               "gl-cloud": "Deki sells tea, salves, lucky charms and a warm yak-wool waistcoat, and can tune up Lee's wrench.",
               "gl-clang": "Big Ada lets tinkerers use the workbench for a fee: gadget parts, and proper wrench upgrades.",
               "gl-tide": "The net-maker sells salves, pearls, an oilskin coat, treasures pulled up in the nets, and early wrench upgrades.",
               "gl-ember": "Hrafn sells hot bread, salves, lava-glass charms, a lens, a thick wool coat, and early wrench upgrades.",
               "gl-sun": "Parveen makes the finest brasswork in Sunmarch, and can turn Lee's wrench into a masterpiece.",
               "gl-frost": "Saran sells warm things for cold places, a felt-lined deel, spare parts, and every wrench upgrade up to Master."}
TRADER_LOOK = {"in-brass": "sm-woman3", "fl-fish": "hettymum", "in-weaver": "baker", "in-hotbread": "fisher"}
for a in actors:
    if a["id"] in TRADERS:
        shop = TRADERS[a["id"]]
        a["talk"] = [choose(TRADER_LINE[shop] + " Buy something?", opt("Look at what's for sale", [{"shop": shop}]), opt("Just chat", a["talk"]), opt("Not now", []))]
        a["trader"] = True
        if a["id"] in TRADER_LOOK: a["look"] = TRADER_LOOK[a["id"]]
        if a["id"] == "hb-market": a["name"] = "The market stall"
assert all(any(a["id"] == k for a in actors) for k in TRADERS), "a trader is missing"
treasures.add(globals())  # treasures for the kingdom and the critters
critters.add(globals())  # wild critters to befriend in every realm
import lore; lore.build()  # the Critter Book: families, kinds, personalities, named critters
import quests; quests.add(globals())  # favours asked by district recruits, and people from the story who join
cities.finish(globals())
company.add(globals())  # recruits: join cards, party, army and lighthouse jobs
hq.add(globals())  # the lighthouse works: buildings paid for with coin and recruits
import hqrooms; hqrooms.add(globals())  # the rooms inside them
import rifts; rifts.add(globals())  # rifts with allies: envoys at the lighthouse, cold words if Lee marches on a friend, ending changes
# nobody is up in the square and down in the harbour at the same time (the first days)
for _id, _up in (("hb-salt", ("g1", "g2", "g3")), ("hb-mo", ("g1", "g2", "g3", "g8", "g9", "g10")), ("hb-pottle", ("g1", "g2", "g3", "g8", "g9"))):
    _a = next(a for a in actors if a["id"] == _id); assert "stage" not in (_a.get("when") or {}); _a["when"] = {**(_a.get("when") or {}), "stage": [f"g{i}" for i in range(1, 111) if f"g{i}" not in _up]}
import tutorials; tutorials.add(globals())  # hands-on tutorials: a practice go at each new system, then its card
import gathering; gathering.add(globals())  # the story thread: who sends Lee to the places off the road, and where each is remembered
import hqincidents; hqincidents.last(globals())  # Snooze and the Mayor, about a spoon

story = {
    "id": "godlee",
    "title": "God Lee",
    "voiced": ["opening", "contest", "star"],
    "moods": {"scenes": {"opening": "tender", "mum": "family", "contest": "hope", "pathFight": "skirmish", "quarryEnter": "mystery", "star": "wonder", "bed": "home", "greyShip": "armada", "skarra": "skarra", "afterBurst": "dread", "wakeAfter": "tender", "morning": "home"},
              "stages": {"g1": "home", "g2": "town", "g3": "town", "g4": "road", "g5": "road", "g6": "dread", "g7": "night", "g8": "town", "g9": "town", "g10": "dread", "g12": "tender", "g13": "home"}},
    "start": {"map": "gl-shed", "x": 4, "y": 4, "facing": "up", "stage": "g1", "hero": LEE, "set": {"light": "day", "notes": 0}},
    "cast": cast, "objectives": objectives, "goals": goals, "actors": actors, "steps": steps, "zones": zones, "looks": looks,
    "songs": [
        {"near": "jude", "range": 3, "do": [n("Lee does the Bap Banap dance. Jude does it too, much faster and much worse, and falls over laughing."), say("jude", "Encore, old chap! ENCORE!")]},
        {"near": "pottle", "range": 3, "do": [n("Lee does the Bap Banap dance. Mr Pottle watches with great seriousness, then does exactly the same dance, perfectly, without smiling once.")]},
        {"near": "mayor", "range": 3, "do": [say("mayor", "Is that... is that what young people do now? Splendid. Splendid!")]},
    ], "hazards": globals().get("hazards", []), "scripts": S,
}
os.makedirs(os.path.dirname(OUT), exist_ok=True)
with open(OUT, "w") as f:
    json.dump(story, f, indent=1, ensure_ascii=False)
    f.write("\n")


for id, b in battles.items():
    with open(os.path.join(BATTLES, id + ".json"), "w") as f:
        json.dump(b, f, indent=1, ensure_ascii=False)
        f.write("\n")
print("God Lee Part 1 written:", len(S), "scripts")
