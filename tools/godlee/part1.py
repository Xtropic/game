"""God Lee, Part 1 "The falling star": Puddlebrook, Lantern Night, the star in the quarry.
Writes data/godlee/story.json (the whole God Lee story; later parts add to it) and the Part 1 battles.

Engine ids: the hero is "rhea" and the bonded partner "ash" (src/edition/edition.ts names them Lee and Charlee).
Stages start "g". Spoken lines are in quotes; narration is not. No word here should hint at what comes later."""
import json, os

ROOT = os.path.join(os.path.dirname(__file__), "../..")
OUT = os.path.join(ROOT, "data/godlee/story.json")
BATTLES = os.path.join(ROOT, "data/battle")


def say(who, text): return {"say": who, "text": '"' + text + '"'}
def n(text): return {"say": "", "text": text}
def stage(s): return {"stage": s}
def run(s): return {"run": s}
def fade(c): return {"fade": c}
def goto(m, x, y, facing="down"): return {"goto": {"map": m, "x": x, "y": y, "facing": facing}}
def sett(**kw): return {"set": kw}
def toast(t): return {"toast": t}
def mood(m): return {"mood": m}
def iff(cond, then, els=None):
    s = {"if": cond, "then": then}
    if els is not None: s["else"] = els
    return s
def opt(label, do): return {"label": label, "do": do}
def choose(prompt, *options): return {"choose": prompt, "options": list(options)}

LEE, CHARLEE = "rhea", "ash"

cast = {
    LEE: "Lee", CHARLEE: "Charlee", "mum": "Mum", "dad": "Dad", "jude": "Jude", "loughlan": "Loughlan",
    "mayor": "Mayor Pennyworth", "baker": "Mrs Crumb", "fisher": "Old Salt", "mo": "Mo", "kid": "A small girl",
}

objectives = {
    "g1": "The Lantern Launcher is finished. Leave the shed (the door is at the bottom) and find Mum.",
    "g2": "Take the Lantern Launcher to Mayor Pennyworth on the stage in the square.",
    "g3": "The contest is at sundown. Look around town, then tell the Mayor you're ready.",
    "g4": "The Launcher shot off east. Follow Charlee out of town along the cliff path (east edge of the square).",
    "g5": "Charlee has the scent. Keep going east to the old quarry.",
    "g6": "Something came down in the middle of the quarry. Go and look.",
    "g7": "Go home. Your bed is in the shed.",
    "g8": "Morning. Mum is calling from the house.",
}

S = {}

# ---------------- the shed: a new game starts here ----------------
S["opening"] = [
    mood("tender"), {"join": CHARLEE},
    n("Lee's shed smells of oil, toast and dog."),
    say(LEE, "Last bolt... and... done. Charlee, look. The Lantern Launcher. It's finished."),
    n("Charlee lifts one enormous floppy ear, then the other, and thumps his tail on the floor."),
    say(CHARLEE, "Wuff."),
    say(LEE, "It throws a lantern higher than the church spire. Probably. Unless it blows up. It won't blow up."),
    n("Charlee looks at the Launcher. Charlee looks at Lee. Charlee slowly walks behind the crate."),
    say(LEE, "Fine. You'll see. Tonight's Lantern Night, and this year somebody from Puddlebrook wins who isn't twice my size."),
    say("mum", "Le-ee! Breakfast! And bring that dog, he's eaten the washing line again!"),
    toast("Walk with the arrow keys, WASD or the left stick. Press Enter or A to talk. Your goal is at the top left."),
]

S["shedLook"] = [n("Half-built gadgets: a self-buttering toaster, a sock sorter, a pair of springy boots that only jump left.")]
S["shedDoor"] = [
    iff({"stage": "g1"}, [goto("gl-puddlebrook", 11, 6)], [goto("gl-puddlebrook", 11, 6)]),
]

# ---------------- Puddlebrook in the morning ----------------
S["mum"] = [
    iff({"stage": "g1"}, [
        say("mum", "There he is. The inventor. Did you sleep in that shed again?"),
        say(LEE, "A bit. It's finished, Mum. The Launcher."),
        say("mum", "Is it the one that set fire to your father's eyebrows?"),
        say(LEE, "That was the old one. This one has a safety fuse."),
        say("mum", "Then go on, take it to the Mayor before the square fills up. And Lee? Whatever happens tonight, I'm proud of you."),
        say(LEE, "Mum. Nothing's happened yet."),
        say("mum", "I'm getting it in early."),
        n("Charlee steals a slice of toast from the windowsill on the way past."),
        stage("g2"),
    ], [
        iff({"stagePrefix": "g"}, [say("mum", "Go on, you'll be late. And keep that dog off the bunting.")]),
    ]),
]

S["dad"] = [
    say("dad", "Lantern Night! Your brothers have been up since dawn. Which worries me."),
    say(LEE, "Where are they?"),
    say("dad", "No idea. That also worries me."),
]

S["jude"] = [
    iff({"stage": "g2"}, [
        say("jude", "Is that it? The famous Launcher? It's smaller than you said."),
        say("loughlan", "Everything's smaller than Lee says."),
        say(LEE, "Don't touch it."),
        say("jude", "We weren't going to touch it."),
        say("loughlan", "We were going to look at it very closely with our hands."),
        n("Charlee growls, very softly, at Loughlan's pocket. Loughlan puts his hand over it."),
        say("jude", "Good luck tonight, little brother-genius. You'll need it."),
    ], [
        iff({"stage": "g3"}, [
            say("loughlan", "We're not up to anything."),
            say("jude", "He means we're definitely not up to anything."),
        ], [say("jude", "What? We're just standing here.")]),
    ]),
]

S["mayor"] = [
    iff({"stage": "g2"}, [
        say("mayor", "Ah! Young Lee! And what is... that?"),
        say(LEE, "The Lantern Launcher, Mayor. It throws a lantern higher than anyone's ever thrown one. By about four houses."),
        say("mayor", "Splendid, splendid. Leave it by the stage with the other entries. Big Bertram Hobb has entered his arms again, of course."),
        say(LEE, "His arms?"),
        say("mayor", "He throws the lantern. With his arms. He's won six years running. Sundown, Lee. Don't be late."),
        stage("g3"),
        toast("Talk to people around town. When you're ready, talk to the Mayor again."),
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
    say("fisher", "Clear sky tonight. Good for lanterns. Good for falling stars too, my old mum used to say."),
    say(LEE, "Have you ever seen one land?"),
    say("fisher", "Seen one? Lad, I've seen nothing but fish for sixty years."),
]
S["mo"] = [
    say("mo", "Lee! Is that the Launcher? Can I press the button? Can I? I won't break it."),
    say(LEE, "You broke my last three gadgets, Mo."),
    say("mo", "They were already broken. I just found out first."),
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
    say("mayor", "Higher than the bakery chimney! Can anyone beat that? Young Lee?"),
    say(LEE, "Okay. Okay. Fuse lit. Three... two..."),
    n("The fuse fizzes green. Fuses aren't supposed to fizz green."),
    say(LEE, "That's not my fuse."),
    n("The Launcher leaps off the stage sideways, bounces off the well, ricochets off a stall full of buns and rockets away east over the rooftops, trailing sparks and one very surprised paper lantern."),
    mood("tension"),
    n("Somewhere at the back of the crowd, two people are laughing much louder than everyone else."),
    say("jude", "It went really far though."),
    say("loughlan", "You can't say it didn't go far."),
    say(LEE, "You swapped my fuse! That was Loughlan's sparkler fuse!"),
    say("loughlan", "It was a joke! It was supposed to go 'fzzz' and make green smoke! It wasn't supposed to... leave."),
    choose("Lee is furious.",
           opt("\"You've ruined everything!\"", [
               say(LEE, "A whole year I built that! You've ruined everything!"),
               n("Jude opens his mouth for a joke, then closes it again. Loughlan stares at his shoes."),
               {"set": {"glAngry": True}},
           ]),
           opt("\"Just help me find it.\"", [
               say(LEE, "I don't care whose joke it was. Just help me find it."),
               say("jude", "...Yeah. Okay. Sorry, Lee."),
               {"set": {"glCalm": True}},
           ])),
    n("Charlee doesn't wait. His nose goes down, his ears go up, and he's off across the square toward the east road."),
    say(LEE, "Charlee! Wait for me!"),
    stage("g4"),
]

# ---------------- the cliff path and the quarry ----------------
S["leaveTown"] = [
    goto("gl-cliffpath", 1, 5, "right"),
]
S["backToTown"] = [goto("gl-puddlebrook", 30, 12, "left")]

S["pathFight"] = [
    n("Something rustles in the gorse. Three pairs of yellow eyes. Thornpups, all prickles and bad temper, and they want Lee's buns."),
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
    mood("dread"),
    n("The old quarry. Nobody has cut stone here since Grandma was little. The Launcher lies on its side by the rim, still smoking, still in one piece."),
    say(LEE, "There you are! Not even a dent. I am a genius."),
    n("Charlee isn't looking at the Launcher. He's looking up."),
    stage("g6"),
]

S["star"] = [
    mood("lull"),
    n("A light is falling out of the sky. Not a lantern. Too bright, too white, too fast."),
    n("It comes down in the middle of the quarry with a sound like a giant bell being rung underwater. The ground shivers. Then everything goes very still."),
    say(LEE, "Charlee... stay behind me."),
    n("Charlee does not stay behind Lee. Charlee never stays behind Lee."),
    n("In a little crater lies a stone the size of an apple, glowing gold, humming softly, warm as bread."),
    say(LEE, "It's a star. It's an actual star. Charlee, a real star fell out of the sky and nobody saw it but us."),
    choose("The star is humming.",
           opt("Pick it up", [n("Lee picks it up.")]),
           opt("Poke it with a stick first", [n("Lee pokes it with a stick. Nothing happens. He picks it up.")])),
    n("For one heartbeat the light runs up Lee's arms like warm water. His hair stands on end. Charlee's ears stand on end."),
    n("Then it's gone. The stone in his hand is grey and cold and ordinary."),
    say(LEE, "Oh. It went out."),
    say(CHARLEE, "...Wuff?"),
    say(LEE, "Must have been a dud. Typical. First star I ever find and it's broken."),
    mood("tender"),
    say("jude", "LEE! Are you down there? Are you dead?"),
    say("loughlan", "If you're dead, can I have your shed?"),
    n("Jude and Loughlan come skidding down the quarry slope, out of breath and covered in gorse."),
    say(LEE, "You followed me?"),
    say("jude", "Obviously. You can't carry that thing home on your own. You've got arms like string."),
    say("loughlan", "And... we're sorry. About the fuse. It was meant to be funny."),
    iff({"flag": "glAngry"}, [
        say(LEE, "It wasn't funny."),
        say("loughlan", "I know. It was a bit funny when it hit the buns though."),
        n("Lee tries very hard not to smile, and fails."),
    ], [
        say(LEE, "It was a bit funny when it hit the buns."),
        say("loughlan", "Right? RIGHT?"),
    ]),
    n("The three of them carry the Launcher home between them in the dark, arguing about who's carrying the most. Charlee carries the grey stone in his mouth, and won't give it back."),
    fade("Home."),
    sett(light="night"),
    goto("gl-puddlebrook", 11, 6, "up"),
    stage("g7"),
]

S["bed"] = [
    iff({"stage": "g7"}, [
        n("Lee lies awake for a long time. His fingertips tingle, the way they do after a bad shock off the toaster."),
        say(LEE, "Night, Charlee."),
        n("Charlee is asleep already, curled round the grey stone, snoring."),
        fade("Morning."),
        sett(light="day"),
        stage("g8"),
        goto("gl-shed", 4, 4, "down"),
        {"end": "gl-part1a"},
    ], [n("It's the middle of the day. There's far too much to do.")]),
]

# ---------------- who stands where ----------------
def actor(id, map, x, y, look, talk, when=None, name=None):
    a = {"id": id, "map": map, "x": x, "y": y, "look": look, "talk": talk}
    if when: a["when"] = when
    if name: a["name"] = name
    return a

DAY = {"stage": ["g1", "g2", "g3"]}
actors = [
    actor("mum", "gl-puddlebrook", 6, 6, "mum", [run("mum")], {"stage": ["g1", "g2", "g3", "g4"]}),
    actor("dad", "gl-puddlebrook", 8, 9, "dad", [run("dad")], DAY),
    actor("jude", "gl-puddlebrook", 14, 8, "jude", [run("jude")], {"stage": ["g2", "g3"]}),
    actor("loughlan", "gl-puddlebrook", 15, 8, "loughlan", [run("jude")], {"stage": ["g2", "g3"]}),
    actor("mayor", "gl-puddlebrook", 17, 10, "mayor", [run("mayor")], {"stage": ["g2", "g3"]}),
    actor("baker", "gl-puddlebrook", 20, 7, "baker", [run("baker")], DAY),
    actor("fisher", "gl-puddlebrook", 15, 16, "fisher", [run("fisher")], DAY),
    actor("mo", "gl-puddlebrook", 22, 12, "mo", [run("mo")], DAY),
    actor("kid", "gl-puddlebrook", 12, 12, "kid", [run("kid")], DAY),
]

steps = [
    {"map": "gl-shed", "at": [4, 6], "do": [run("shedDoor")]},
    {"map": "gl-puddlebrook", "at": [11, 5], "do": [goto("gl-shed", 4, 5, "up")]},
    {"map": "gl-puddlebrook", "at": [31, 12], "when": {"stage": ["g4", "g5", "g6"]}, "do": [run("leaveTown")]},
    {"map": "gl-cliffpath", "at": [0, 5], "do": [run("backToTown")]},
    {"map": "gl-cliffpath", "at": [33, 4], "when": {"stage": ["g5", "g6"]}, "do": [run("toQuarry")]},
    {"map": "gl-quarry", "at": [0, 7], "do": [run("fromQuarry")]},
]
zones = [
    {"map": "gl-cliffpath", "area": [12, 4, 14, 8], "when": {"stage": "g4", "not": "glPups"}, "do": [run("pathFight")]},
    {"map": "gl-quarry", "area": [2, 5, 4, 9], "when": {"stage": "g5"}, "do": [run("quarryEnter")]},
    {"map": "gl-quarry", "area": [8, 6, 13, 11], "when": {"stage": "g6"}, "do": [run("star")]},
    {"map": "gl-shed", "area": [2, 5, 2, 5], "do": [run("bed")]},
]
looks = [
    {"map": "gl-shed", "tile": "table", "do": [run("shedLook")]},
    {"map": "gl-shed", "tile": "shelf", "do": [run("shedLook")]},
]

story = {
    "id": "godlee",
    "title": "God Lee",
    "voiced": ["opening", "contest", "star"],
    "moods": {"scenes": {"opening": "tender", "mum": "home", "contest": "hope", "pathFight": "skirmish", "quarryEnter": "dread", "star": "lull", "bed": "home"},
              "stages": {"g1": "home", "g2": "town", "g3": "town", "g4": "road", "g5": "road", "g6": "dread", "g7": "night", "g8": "home"}},
    "start": {"map": "gl-shed", "x": 4, "y": 4, "facing": "up", "stage": "g1", "hero": LEE, "set": {"light": "day", "notes": 0}},
    "cast": cast, "objectives": objectives, "actors": actors, "steps": steps, "zones": zones, "looks": looks,
    "songs": [], "hazards": [], "scripts": S,
}
os.makedirs(os.path.dirname(OUT), exist_ok=True)
with open(OUT, "w") as f:
    json.dump(story, f, indent=1, ensure_ascii=False)
    f.write("\n")

# ---------------- battles ----------------
def unit(id, name, look, side, row, at, skills, **kw):
    u = {"id": id, "name": name, "look": look, "side": side, "row": row, "skills": skills, "at": at}
    u.update(kw)
    return u

LEE_U = unit(LEE, "Lee", LEE, "ally", "front", [86, 94], ["strike", "sing", "smoke"], cast=LEE)
CHARLEE_U = unit(CHARLEE, "Charlee", "ash", "ally", "front", [62, 124], [], hp=30, kith=True, bonded=LEE)
battles = {
    "gl-thornpups": {
        "id": "gl-thornpups", "name": "Thornpups on the cliff path", "backdrop": "meadow",
        "intro": ["Thornpups: prickly, hungry and very rude.", "Charlee fights beside Lee. Time your hits as the ring closes."],
        "won": "The thornpups run for it", "lost": "Chased back down the path",
        "units": [LEE_U, CHARLEE_U,
                  unit("tp1", "Thornpup", "reedcat:#b8864a", "foe", "front", [168, 100], ["pounce"], hp=14, kith=True, level=1),
                  unit("tp2", "Thornpup", "reedcat:#a8764a", "foe", "front", [192, 120], ["pounce"], hp=14, kith=True, level=1),
                  unit("tp3", "Big thornpup", "reedcat:#8a5a32", "foe", "back", [222, 104], ["pounce"], hp=20, kith=True, level=2)],
    },
}
for id, b in battles.items():
    with open(os.path.join(BATTLES, id + ".json"), "w") as f:
        json.dump(b, f, indent=1, ensure_ascii=False)
        f.write("\n")
print("God Lee Part 1 written:", len(S), "scripts")
