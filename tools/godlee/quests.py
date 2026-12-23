"""God Lee's recruitment quests and story recruits (Mathew 2026-12-21: "a lot of them need to be part of the story in
some way, we also need to increase the number of recruits").

Two ways in, besides the council chairs and the story friends in company.py:
  - QUESTS: people Lee meets in the districts ask for a small favour first (find something in another district of the
    same realm, calm a wild critter fight, answer one true question, bring coin or a salve, or help after a story event).
    Flags quest.<id>.1, .2, ... mark each step; the last sets recruited.<id> (the game shows the join card).
  - STORY: people tied to what happened in the parts (a sailor Lee saved, the engine's stoker, the hound-keeper...) wait
    where it happened once it has, and join after a few lines (flag met.<id>; company.py joins them on it).
Called from part1.py after the critters (the quest fights copy their wild battles) and before company.py.
Facts must be true. Nothing here hints at what comes later.
"""
import json, os
from critters import spot_on, MAPS
from company import COMPANY, stages

HQ = stages(30, 69) + stages(100, 110)  # when Lee can sail about (hq.py HQ_STAGES)
def after(a, b=110): return [s for s in HQ if a <= int(s[1:]) <= b]

PB, HB, BS, OR, GV = "gl-puddlebrook", "gl-harbour", "gl-brookside", "gl-orchard", "gl-greyvillage"
CS, TE, KM, SR = "gl-cloudspire", "gl-terraces", "gl-kitemeadow", "gl-skyreef"
CH, LW, TW, MG = "gl-clanghammer", "gl-lowerworks", "gl-tidewhistle", "gl-mangroves"
EM, BB, SM, GD, FM, FL, LH = "gl-emberglen", "gl-blacksand", "gl-sunmarch", "gl-garden", "gl-frostmoor", "gl-frozenlake", "gl-lighthouse"

# Tasks: ("find", map, what Lee finds, line when found, instruction) | ("fight", map with wild critters, instruction)
#        ("quiz", question, right, wrong, wrong, reply if right, reply if wrong) | ("pay", coin, instruction)
#        ("salve", instruction) | ("story", flag, instruction)
# A quest: the giver's request (their first task's instruction follows as a toast), then one or two tasks.
QUESTS = {
    # ----- the seventeen people met in the districts -----
    "tashi": ("Spirecrests keep pinching the feathers off my arrows. Calm the flock in the meadow and I'm yours.",
              [("fight", KM, "Calm the spirecrests in Kitemeadow.")]),
    "kiteboy": ("My best kite blew away down to the tea terraces! Get it back and I'll come. Promise.",
                [("find", TE, "a red kite tangled in a tea bush", "Lee untangles it. Only one bit of string snapped, and Charlee ate that.", "Find Pema's kite on the tea terraces."),
                 ("quiz", "Pema waggles the kite. \"Bet you don't know what holds it up.\"", "Wind pushing on its tilted face, while the string holds it", "Kites are lighter than air", "The string pulls it upwards",
                  "Yes! The wind pushes it up and back, and the string stops it blowing away. Science!", "Nope! Try again, clever clogs.")]),
    "founder": ("I'll build your lighthouse anything. First I need my lucky tongs: I left them up in the top town.",
                [("find", CH, "a pair of huge, scorched tongs", "They weigh as much as Charlee. Lee drags them.", "Find Big Ada's tongs in Clanghammer's top town."),
                 ("quiz", "Big Ada taps the tongs on her anvil. \"Quick one. What do I add to iron to make steel?\"", "A little carbon", "A little salt", "A little gold",
                  "Right! A pinch of carbon makes iron much harder and stronger. Too much and it snaps.", "Ha! No. Think about what's in the coal smoke.")]),
    "reefkeeper": ("Something keeps tipping over my baby corals. Calm the critters by the town, and answer me one question.",
                   [("fight", TW, "Calm the critters in Tidewhistle."),
                    ("quiz", "Kai holds up a twig of pink coral. \"So what is coral, really?\"", "Tiny animals called polyps that build stony homes", "A kind of pink rock", "A sea plant, like seaweed",
                     "That's it. Each little bump is a polyp. Millions of them built this reef.", "People always say that. Look closer: those bumps have tiny arms.")]),
    "eagler": ("My eagle's leather hood blew away over the moor. She won't settle without it.",
               [("find", FM, "a little leather hood with a tassel", "It's soft and warm. An eagle wears one to keep calm, like a sleep mask.", "Find Bolat's eagle hood in Frostmoor.")]),
    "herder": ("My youngest yak's bell is gone, and now I can't hear where she's got to. Somewhere in the town, I think.",
               [("find", CS, "a dented brass yak bell", "Lee shakes it. Somewhere far off, a yak goes MMMRRF and comes trotting.", "Find Dorji's yak bell in Cloudspire.")]),
    "beachkid": ("My crab Snip ran off to the hot springs! Find him, then I'll come. And Snip comes too.",
                 [("find", EM, "a small crab in a teacup", "Snip is sitting in somebody's teacup like it's a bath. He snaps at Charlee. Charlee sneezes.", "Find Hekla's crab Snip in Emberglen."),
                  ("quiz", "Hekla scoops up a handful of beach. \"Why is our sand black?\"", "It's lava rock, ground down by the waves", "The volcano burnt it", "Squids spilt their ink on it",
                   "Yes! Black basalt, smashed small by the sea. Snip agrees.", "No! Even Snip knows that one. Try again.")]),
    "roya": ("My new seeds are in a sack I left in the town square. Fetch them, then answer me a gardener's riddle.",
             [("find", SM, "a little sack of seeds", "Melon, mint, pomegranate. The sack rattles like a maraca.", "Find Roya's seed sack in Sunmarch."),
              ("quiz", "Roya tips a can over the mint. \"Why do desert gardeners water at dawn and dusk, never at noon?\"", "It's cooler, so less water dries up into the air", "Plants are asleep at noon", "Water is heavier at noon",
               "Exactly. In the midday sun half of it would evaporate before the roots got a sip.", "No, dear. Think about the hot sun and a puddle.")]),
    "saran": ("Fog cats have been stealing my fish off the ice. Calm them, and I'll leave the lake to my nephew.",
              [("fight", FL, "Calm the critters on the frozen lake.")]),
    "hesketh": ("My bees swarmed and flew off down to Greyford. Find the swarm and tell me where it hangs.",
                [("find", GV, "a buzzing swarm of bees on a branch", "Thousands of bees, hanging in a humming clump round their queen. Lee doesn't touch it. Charlee REALLY doesn't touch it.", "Find Old Mother Hesketh's bee swarm in Greyford."),
                 ("quiz", "Old Mother Hesketh smiles. \"Thank you, dear. Now. Why do bees visit flowers?\"", "For nectar and pollen, and they carry pollen from flower to flower", "To have a nap in the petals", "To eat the petals",
                  "Clever. No bees, no apples. That's why I love them.", "Ha! No. Bees are far too busy for naps.")]),
    "pike": ("Thornpups are digging up my turnips. See them off and I'll dig for you instead.",
             [("fight", OR, "Calm the thornpups in the orchard.")]),
    "nell": ("I've lost the key to the top lock somewhere in the top town. Find it, then tell me how a lock works.",
             [("find", CH, "a big iron lock key", "It has a ribbon on it that says NELL'S. DO NOT TOUCH. Lee touches it.", "Find Lock-keeper Nell's key in Clanghammer."),
              ("quiz", "Nell spins the key. \"So. How does a canal lock lift a boat uphill?\"", "The lock fills with water and the boat floats up", "A crane lifts the boat", "The boat climbs the gates",
               "That's it. Shut the gates, let the water in, and up she floats.", "No! Have you ever seen a boat climb? Try again.")]),
    "lungten": ("A teacher must test a pupil. One question, and then I will gladly come.",
                [("quiz", "Brother Lungten folds his hands. \"Why is it harder to breathe up here than by the sea?\"", "The air is thinner, so each breath has less oxygen", "The clouds use up the air", "Mountains are too cold for lungs",
                  "Good. Thin air, less oxygen in every breath. That is why we walk slowly.", "Not quite. Think about the air itself.")]),
    "sonam": ("I dropped my picking basket in Kitemeadow. Bring it back, and answer a tea picker's question.",
              [("find", KM, "a woven basket of tea leaves", "The leaves are still fresh and smell of grass.", "Find Sonam's basket in Kitemeadow."),
               ("quiz", "Sonam holds up a leaf. \"A tea bush makes its own food. What does it use?\"", "Sunlight, water and air", "Only soil", "Moonlight",
                "Yes! Green leaves catch sunlight and turn water and air into sugar.", "No, the soil only gives water and a few minerals. Try again.")]),
    "dunn": ("Pond newts are nesting in my mill race and jamming the wheel. Calm them, then tell me what turns it.",
             [("fight", BS, "Calm the critters in Brookside."),
              ("quiz", "Miller Dunn leans on a sack. \"What turns a water mill's wheel?\"", "Moving water pushing on its paddles", "The millstones pull it round", "Wind blowing on the water",
               "Right. The brook does all the work. I just do the grumbling.", "No, no. Look at the brook.")]),
    "moss": ("Prove you're a climber, not a kite on legs. I dropped my chalk bag somewhere up here.",
             [("find", SR, "a little bag of chalk", "Climbers dust their hands with chalk so sweat doesn't make them slip.", "Find Moss's chalk bag on Skyreef."),
              ("quiz", "Moss points at the yellow crust on the rock. \"Bet you can't tell me what lichen is.\"", "A fungus and an alga living together", "A kind of moss", "Bird droppings, gone hard",
               "YES. Two living things sharing one house. Nobody steps on the yellow.", "NO. And don't step on it while you think.")]),
    "haldis": ("Mend the bridge to the bird stack first. Then I'll know you can tie a knot I'd trust.",
               [("story", "glSkyBridge", "Help Haldis mend the bird-stack bridge on Skyreef.")]),
    # ----- new people in the districts -----
    "mo": ("Zoom's got a cold. Isopods need damp. Bring a honey salve for his shell and answer me this.",
           [("salve", "Bring Mo a honey salve (shops sell them)."),
            ("quiz", "Mo puts Zoom on a wet leaf. \"Why do woodlice and isopods hide under damp logs?\"", "They breathe through gill-like parts that must stay damp", "They're shy of the Moon", "Logs are their favourite food",
             "Yes! If they dry out, they can't breathe. Zoom says thank you.", "Nope. Zoom is disappointed.")]),
    "peg": ("I dropped a whole bag of letters in Brookside. Find it and I'll deliver for the lighthouse.",
            [("find", BS, "a postbag stuffed with letters", "One letter is addressed to \"The Moon\". Lee decides not to ask.", "Find Peg's postbag in Brookside.")]),
    "fizz": ("The foreman says I'm too small for the big works. Calm the beetles down there and I'll prove him wrong.",
             [("fight", LW, "Calm the beetles in the Lower Works."),
              ("quiz", "Fizz holds up two gears, a big one and a small one. \"If the big one turns once, how does the small one turn?\"", "Faster: more than once round", "Slower: less than once round", "It doesn't turn at all",
               "YES! Fewer teeth, so it has to spin round more times to keep up.", "Nope. Count the teeth and think again.")]),
    "oona": ("A storm took my best net float to the mangroves. Fetch it and I'll mend your nets for ever.",
             [("find", MG, "a glass net float", "A green glass ball, tangled in the roots. It floats, so it can hold a net up.", "Find Oona's net float in the mangroves.")]),
    "katla": ("Cinder pups are scaring the walkers off the black sand. Calm them, then I'll guide for you.",
              [("fight", BB, "Calm the critters on the black sand."),
               ("quiz", "Katla points at the glacier. \"Why is old glacier ice so blue?\"", "Thick ice soaks up red light, so blue is left", "It's full of blue minerals", "It reflects the sky",
                "Right! Thick, packed ice swallows the red end of the light. Blue gets through.", "No. That's what everyone guesses. Try again.")]),
    "nasrin": ("I read the stars for the caravans. Answer me about the sky, and I'll read them for you.",
               [("quiz", "Nasrin points up. \"Which star do travellers use to find north?\"", "The North Star, which hardly moves all night", "The brightest star in the sky", "Whichever star rises first",
                 "Yes. All the others wheel round it in the night. It stays put, over the north.", "No. The brightest one moves across the sky like the rest.")]),
    "bahram": ("Help me keep the ice, and I'll keep your stores cold. First, a question about my ice house.",
               [("quiz", "Bahram pats the tall mud dome. \"How does my ice house keep ice frozen all through the hot summer?\"", "Very thick mud walls keep the heat out", "The dome is full of snow clouds", "Mud is naturally cold",
                 "That's it. Walls thicker than your arm is long. The heat can't get through.", "No. Think about a woolly hat, but for ice.")]),
    "solongo": ("Sing with me, and calm the critters on the moor. Then I'll sing for your lighthouse.",
                [("fight", FM, "Calm the critters on Frostmoor.")]),
    "tenzin": ("My kettle boils, but the tea won't brew right. Bring me coin for better tea, and a good answer.",
               [("pay", 20, "Bring Brother Tenzin 20 coin for tea."),
                ("quiz", "Brother Tenzin lifts the lid. \"Why does water boil at a lower heat up here?\"", "There's less air pressing down on it", "Mountain water is lighter", "The kettle is closer to the Sun",
                 "Good. Less air pushing on the water, so it boils before it gets as hot. That's why our tea is weaker!", "No. Think about the air.")]),
    "yangchen": ("My yak calf bolted into the town, scared of the critters there. Calm them so she'll come home.",
                 [("fight", CS, "Calm the critters in Cloudspire town.")]),
    "bramble": ("My cider press snapped its screw. Lend me 25 coin for a new one and I'll press for you.",
                [("pay", 25, "Bring Bramble 25 coin for a new press screw.")]),
}

# Who gives a new district quest, and where they stand (people already on a map keep their place).
NEW_GIVERS = {"mo": ("hb-mo", None, None), "bahram": ("gd-ice", None, None), "solongo": ("fl-sing", None, None), "tenzin": ("te-boil", None, None),
              "yangchen": ("km-herder", None, None),
              "peg": ("q-peg", PB, "Peg is sorting letters into piles: \"near\", \"far\" and \"smells funny\"."),
              "fizz": ("q-fizz", LW, "Fizz is polishing a gear bigger than her head."),
              "oona": ("q-oona", TW, "Oona's fingers fly over a net, knotting and knotting."),
              "katla": ("q-katla", BB, "Katla is lacing up her walking boots, very tightly."),
              "nasrin": ("q-nasrin", GD, "Nasrin is drawing star shapes in the sand with a stick."),
              "bramble": ("q-bramble", OR, "Bramble is glaring at a broken cider press."),
              }

# People tied to the story: where they wait, when (flag, stages), and what they say (2-4 lines; "rhea" is Lee, "" narration).
STORY = [
    dict(id="crumb", map=PB, flag="glFlour", st=after(30), lines=[("crumb", "Lee! You freed my flour cart and never even asked for a bun."), ("rhea", "I did eat the one that fell off."),
         ("crumb", "An army marches on its stomach, and so does a lighthouse. I'm coming to cook for you all."), ("", "Mrs Crumb packs eleven rolling pins. Nobody asks why.")]),
    dict(id="clem", map=GV, flag="glNeedle", st=after(32), lines=[("clem", "When Greyford went grey, I sat by my well for days and forgot why I'd dug it."),
         ("clem", "Then you came, and the colour came back. I still can't find my other boot, mind."), ("rhea", "It's on your head."), ("clem", "...So it is. A lighthouse needs a well-digger. I'm coming.")]),
    dict(id="tock", map=CH, flag="glEngine", st=after(34), lines=[("tock", "That engine was stuck fast, and I'd tried everything. You got it going with a pipe for a lever and a lot of brain."),
         ("tock", "I've shovelled for it all my life. It runs itself now. You look like you need a shoveller."), ("rhea", "Can you shovel things that aren't coal?"), ("tock", "Snow, soup, sandbags. Point me at it.")]),
    dict(id="wren", map=CS, flag="glKind", st=after(30), lines=[("wren", "Tilly's new one, a proper Lightkeeper! I hear you keep critters at that lighthouse."),
         ("rhea", "It's mostly a shed with a sign on it."), ("wren", "Then it needs a keeper. They feel the grey coming before we do, you know. Look after them, and they'll warn you."), ("wren", "And bring one to the Critter League. Any critter can fight. I want to know which ones will STAY. The first ring's on Puddlebrook green.")]),
    dict(id="flick", map=CS, flag="glRace", st=after(30), lines=[("flick", "You're the one who raced Kade round the spire! I've been practising ever since."),
         ("flick", "I can steer a sky-boat through a washing line without touching a sock. Mostly."), ("flick", "Take me to your lighthouse. I'll scout from the sky.")]),
    dict(id="lhamo", map=CS, flag="glClashDone", st=after(30), lines=[("lhamo", "Tilly taught me to brew tea when I was smaller than this teapot. She taught me to think, too."),
         ("lhamo", "She says you're her best pupil yet. I'm not jealous. I'm a little bit jealous."),
         ("lhamo", "Will you do something for her, and for me? Go down the new stair, into the rest of the city. Nobody there has opened their curtains since the grey ships."),
         ("lhamo", "They saw what Tilly did for them, and they don't know what to do about it. Look in on them. Start with Dema, at the bell tower, right at the top of Monastery Heights. Her bell's gone very quiet."), ("lhamo", "Let me teach at your lighthouse. Brains and tea, the way Tilly does it.")]),
    dict(id="gale", map=LH, flag="glSavedCrew", st=after(49), lines=[("", "A sailor in a patched grey coat is waiting on the grass by the path. The grey badge has been unpicked from the collar."),
         ("gale", "You came back for us in the flood. I've thought about it every night since."), ("gale", "I'm done with grey ships. Can a sailor join a lighthouse?")]),
    dict(id="gale", map=LH, flag="glLeftCrew", st=after(49), lines=[("", "A sailor in a patched grey coat is waiting on the grass by the path. The grey badge has been unpicked from the collar."),
         ("gale", "Doldrum's lifeboat fished me out of the sea, and you got a whole town up the ridge. Nobody was lost."), ("gale", "I'm done with grey ships. Can a sailor join a lighthouse?")]),
    dict(id="bjarki", map=EM, flag="glFairTest", st=after(51), lines=[("bjarki", "I had the grey sniffles! I sneezed my hat into the hot spring. Twice!"),
         ("bjarki", "Your fair test found the medicine that really works. Now I'm better, and I'm FAST."), ("rhea", "How fast?"), ("bjarki", "Fast enough to run messages for a lighthouse. Please?")]),
    dict(id="sigga", map=EM, flag="glDebateDone", st=after(53), lines=[("sigga", "Our clans stopped speaking, all because of that spring. You got them asking questions instead of shouting."),
         ("sigga", "Grimma and Bolli are sharing the big pool now. In turns. It's a start."), ("sigga", "The springs can spare one keeper. Warm water soothes sore muscles, and your fighters will have plenty.")]),
    dict(id="shirin", map=SM, flag="glQanat", st=after(61), lines=[("shirin", "The well's flowing, so my camels can drink! I look after them all: Azar's fast ones, who carry people, and Farrokh's big slow ones, who carry everything else."),
         ("shirin", "When the grey ships go over, they won't eat. They all stand in a ring, with the little ones in the middle."), ("shirin", "Animals need somewhere bright and safe, now more than ever. So I'm coming to your lighthouse. I'm good at buying things, too. You have to be, with camels.")]),
    dict(id="kaveh", map=SM, flag="glQanat", st=after(61), lines=[("kaveh", "My family have dug qanats for longer than anyone can count. A gentle slope, all the way from the hills."),
         ("kaveh", "Too steep and the water wears the tunnel away. Too flat and it stops."), ("kaveh", "You went down there without a fuss. That's a digger. I'll bring my shovel to your lighthouse.")]),
    dict(id="temur", map=FM, flag="glHounds", st=after(68), lines=[("temur", "You found my sled-hounds! Every one, even Tumble, who mostly falls over."),
         ("temur", "I hear you keep critters at your lighthouse. I know animals, and animals know me."), ("temur", "Let me look after your kennel. The hounds have Grandmother Oyun.")]),
    dict(id="fenwick", map=LH, flag="glSkyeHome", st=after(100), lines=[("", "A trooper in grey stands to attention on the grass by the path. There is a daisy tied to her baton."),
         ("fenwick", "Sergeant Fenwick. I crossed the bridge with Skye."), ("fenwick", "I've drilled troopers for years. I'd like to drill some who are allowed to smile.")]),
    dict(id="tam", map=LH, flag="glReunited", st=after(100), lines=[("tam", "I was one of the guards by the cages. You beat us fair and square, and you didn't even gloat."),
         ("tam", "I was grey a long time. I'd like to learn some colours. Is there a job for a guard who's sorry?"), ("rhea", "There's a job for anyone who wants one.")]),
    dict(id="bertram", map=PB, flag="glBertramLit", st=["g109", "g110"], lines=[("bertram", "Six Golden Wicks I won, and never once a lantern like that one."),
         ("bertram", "I'm big, I'm strong, and I'm very good at carrying things up stairs. A lighthouse is mostly stairs."), ("rhea", "Stairs and a lamp."), ("bertram", "Then I'll carry the lamp too.")]),
]


def add(G):
    say, n, opt, choose, iff, sett, toast, actor, run = (G[k] for k in ("say", "n", "opt", "choose", "iff", "sett", "toast", "actor", "run"))
    S, actors, battles = G["S"], G["actors"], G["battles"]
    byid = {c["id"]: c for c in COMPANY}
    def line(who, t): return n(t) if who == "" else say(who, t)
    def spot(m):
        behind = [(x, y) for x0, x1, y0, y1 in ((11, 15, 9, 11), (24, 28, 4, 6), (20, 24, 0, 1), (3, 7, 9, 10)) for x in range(x0, x1 + 1) for y in range(y0, y1 + 1)] if m == "gl-lighthouse" else []  # behind the buildings Lee puts up there
        taken = behind + [(a["x"], a["y"]) for a in actors if a["map"] == m]; which = len([a for a in actors if a["map"] == m]) % 2
        at = spot_on(m, taken, which, open_around=4, extra=("plank", "bridge"))
        for _ in range(6):  # never where Lee steps out of a door
            if at and f'"goto": {{"map": "{m}", "x": {at[0]}, "y": {at[1]},' in json.dumps(G["steps"]): taken = taken + [tuple(at)]; at = spot_on(m, taken, which, open_around=4, extra=("plank", "bridge"))
        assert at, f"no free spot on {m}"
        return at
    joined = lambda c: [say(c["id"], c["join"]["line"]), sett(**{f"recruited.{c['id']}": True}), toast(f"{c['name']} joins the lighthouse! Menu > Party: choose who travels with Lee.")]

    # new givers who aren't on a map yet
    for rid, (aid, m, chat) in NEW_GIVERS.items():
        if m: x, y = spot(m); actors.append(actor(aid, m, x, y, byid[rid]["look"], [n(chat)], None, byid[rid]["name"]))
        else: next(a for a in actors if a["id"] == aid)["name"] = byid[rid]["name"]

    favours = {}  # data/godlee/favours.json: the notebook's Favours page lists what each person asked for
    def place(m): return json.load(open(os.path.join(MAPS, f"{m}.json"))).get("name", m[3:].title()) if m else ""
    for rid, (ask, tasks) in QUESTS.items():
        c = byid[rid]
        fa = next(a for a in actors if a["id"] == c["join"]["actor"])
        favours[rid] = dict(name=c["name"], where=place(fa["map"]), steps=[(f"Answer {c['name']}'s question." if t[0] == "quiz" else t[-1]) for t in tasks])
        a = next(a for a in actors if a["id"] == c["join"]["actor"])
        q = lambda k: f"quest.{rid}.{k}"
        back = f"Go back to {c['name']}."
        remote = lambda k: tasks[k][0] in ("find", "fight")
        instr = lambda k: f"Answer {c['name']}'s question." if tasks[k][0] == "quiz" else tasks[k][-1]
        talk = a["talk"]
        here = [None] * len(tasks)  # what talking to the giver does while task k is under way
        for k in range(len(tasks) - 1, -1, -1):
            t, kind = tasks[k], tasks[k][0]
            # after task k: join (last task done at the giver), go straight on to the next task at the giver, or a toast
            if k + 1 == len(tasks): then = [toast(back)] if remote(k) else joined(c)
            elif remote(k + 1): then = [toast(instr(k + 1))]
            else: then = [toast(back)] if remote(k) else here[k + 1]
            done = [sett(**{q(k + 2): True}), *then]
            if kind == "quiz":
                _, question, right, w1, w2, yes, no = t
                opts = [opt(right, [say(rid, yes), *done]), opt(w1, [say(rid, no)]), opt(w2, [say(rid, no)])]
                r = (len(rid) + k) % 3
                here[k] = [choose(question, *(opts[r:] + opts[:r]))]
            elif kind == "pay":
                here[k] = [choose(f"{t[2]} Pay {t[1]} coin?", opt(f"Pay {t[1]} coin", [{"pay": t[1], "then": [say(rid, "Thank you! That's a weight off."), *done], "else": [n("Lee hasn't got enough coin yet.")]}]),
                                  opt("Not yet", []), opt("Just chat", talk))]
            elif kind == "salve":
                here[k] = [iff({"atLeast": {"have.salve": 1}}, [choose(t[1], opt("Give a honey salve", [{"add": {"have.salve": -1}}, say(rid, "Lovely. There, Zoom, all better."), *done]), opt("Not now", []))],
                               [choose(t[1], opt("I'll find one", []), opt("Just chat", talk))])]
            elif kind == "story":
                here[k] = [iff({"flag": t[1]}, [say(rid, "You did it. I'd trust that knot with my life. Well, with my lunch."), *done],
                               [choose(t[2], opt("I'm on it", []), opt("Just chat", talk))])]
            else:  # find or fight happen elsewhere in the realm: the giver reminds Lee
                here[k] = [choose(t[-1], opt("I'm on it", []), opt("Just chat", talk))]
                m = t[1]
                x, y = spot(m)
                when = {"flag": [q(k + 1), "chair.nan"], "not": [q(k + 2), f"recruited.{rid}"]}
                if kind == "find":
                    S[f"quest.{rid}.find"] = [n(f"Lee finds {t[2]}."), n(t[3]), *done]
                    actors.append(actor(f"q-{rid}-find", m, x, y, "glint", [run(f"quest.{rid}.find")], when, f"For {c['name'].split()[-1]}: look here"))
                else:
                    wild, bid = battles[f"gl-wild-{m[3:]}"], f"gl-quest-{rid}"
                    battles[bid] = {**wild, "id": bid, "name": f"A favour for {c['name']}: {wild['name'].split(': ', 1)[-1]}", "units": [{**u, "level": 12, "hp": 62} if u.get("side") == "foe" and u.get("level", 0) > 12 else dict(u) for u in wild["units"]],  # he can't run from a favour, so it is never harder than the land round it
                                    "intro": [f"Calm them for {c['name']}! Lee's Soft whistle (on the Team tab) calms a critter."]}
                    S[f"quest.{rid}.fight"] = [n("Critters! Here's the trouble."), {"battle": bid, "win": [n("The critters settle down and wander off, calm as anything."), *done],
                                                                                   "lose": [n("The critters scatter. Try again when Lee's ready.")]}]
                    actors.append(actor(f"q-{rid}-fight", m, x, y, "glint", [run(f"quest.{rid}.fight")], when, f"For {c['name'].split()[-1]}: critters here"))
        # the giver: ask once the council exists, then each task in turn, then join
        chain = joined(c)
        for k in range(len(tasks) - 1, -1, -1):
            chain = [iff({"flag": q(k + 2)}, chain, here[k])]
        start = [say(rid, ask), sett(**{q(1): True}), *([toast(instr(0))] if remote(0) else here[0])]
        inner = talk[0] if len(talk) == 1 and isinstance(talk[0], dict) and "choose" in talk[0] else None
        first = ({**inner, "options": [opt(f"Ask {c['name']} to join the lighthouse", start), *inner["options"]]} if inner  # a trader: one menu, not a chat inside a chat
                 else choose(f"{c['name']} might join the lighthouse. Ask?", opt(f"Ask {c['name']} to join the lighthouse", start), opt("Just chat", talk)))
        a["talk"] = [iff({"flag": "chair.nan", "not": f"recruited.{rid}"}, [iff({"flag": q(1)}, chain, [first])], talk)]
        if a["map"] in ("gl-orchard", "gl-greyvillage"):  # while Greyford is grey, its people are grey stone: no asking (round 3 audit)
            a["talk"] = [iff({"stage": "g32", "not": "glNeedle"}, talk, a["talk"])]

    # people from the story
    for s in STORY: favours.setdefault(s["id"], dict(name=byid[s["id"]]["name"], where=place(s["map"]), flag=s["flag"], stages=s["st"], story=True))
    with open(os.path.join(MAPS, "..", "godlee", "favours.json"), "w") as f: json.dump(favours, f, indent=1); f.write("\n")
    AT = {"tock": (8, 12), "bertram": (18, 13)}  # spots the picker chose that the painted buildings cover (round 5 audit: Tock stood behind the tower at 6,7)
    for i, s in enumerate(STORY):
        c, m = byid[s["id"]], s["map"]
        x, y = AT.get(s["id"]) or spot(m)
        key = f"story.{s['id']}.{i}"
        S[key] = [*[line(w, t) for w, t in s["lines"]], sett(**{f"met.{s['id']}": True}), toast(f"{c['name']} joins the lighthouse! Menu > Party: choose who travels with Lee.")]
        actors.append(actor(f"q-{s['id']}-{i}", m, x, y, c["look"], [run(key)], {"flag": [s["flag"], "chair.nan"], "not": f"met.{s['id']}", "stage": s["st"]}, c["name"]))
