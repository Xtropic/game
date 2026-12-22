"""Higglebridge, a market town in Puddlebrook's land (open from Lee's first visit home after the raid): the Haggle, a steep little
town of lanes round a clock that's always wrong, and Duckpaddle Wharf, on both banks of the river Paddle with shops on its bridge.
Everybody here haggles backwards: buyers offer more, sellers ask for less. Woods and fields all round. Drawn and wired by cities.py."""

from townart import strung

BS, MK, WH = "gl-brookside", "gl-hg-haggle", "gl-hg-wharf"
NET, SALT, FISH, WATER, FARM, STORE, LONG, MILL, HALL, TOWER = ("puddlebrook/netloft", "puddlebrook/salthut", "puddlebrook/fishmarket", "puddlebrook/watermill", "greyford/farmhouse", "frostmoor/storehouse",
                                                                "emberglen/longhouse", "clanghammer/millhouse", "clanghammer/enginehall", "tidewhistle/belltower")
BARN, BRICK, COTTAGE = "greyford/barn", "clanghammer/brickhouse", "lighthouse/keeper_cottage"
DOOR = {NET: .57, SALT: .38, "greyford/barn": .67, "clanghammer/brickhouse": .68, "lighthouse/keeper_cottage": .55, FISH: .78, WATER: .69, FARM: .66, STORE: .35, LONG: .53, MILL: .33, HALL: .70, TOWER: .32}
TEA, BASKET, COAL, POTS = "cloudspire/cut_teastall", "cloudspire/cut_basketstall", "clanghammer/stall_coal", "clanghammer/stall_pots"

# townspeople: painted figures in Higglebridge's greens, blues and rust; then animals and things (townart.py)
FOLK = {"hg-" + k: v for k, v in {**dict(
    tuppence=dict(of="haddock", hue=150, battle=True), marrable=dict(of="rc-hesketh", hue=-28), mayor=dict(of="rc-clem", hue=200), clerk=dict(of="hettymum", hue=150), cheese=dict(of="rc-bramble", hue=170),
    baker=dict(of="rc-lhamo", hue=-14, light=1.15), goatherd=dict(of="rc-pike", hue=140, head=.46), goat=dict(src="public-godlee/battle/gl-loftbuck.webp", h=1.2, still=True), candle=dict(of="rc-sigga", hue=0, light=1.12), snail=dict(of="kid", hue=60, head=.42),
    twin1=dict(of="rc-flick", hue=0), twin2=dict(of="rc-flick", hue=215), gran=dict(of="rc-saran", hue=40, light=1.35), gent=dict(of="fisher", hue=170), bargee=dict(of="rc-nell", hue=190), keeper=dict(of="rc-kaveh", hue=190),
    scrap=dict(of="rc-founder", hue=170), angler=dict(of="rc-bjarki", hue=120, h=1.35), ducks=dict(of="rc-beachkid", hue=0, light=1.1, h=1.3), porter=dict(of="rc-tock", hue=160), miller=dict(of="bolli", hue=0, light=1.05),
    painter=dict(of="rc-oona", hue=120), ropes=dict(of="rc-gale", hue=-120), nan=dict(of="oyun", hue=150), stick=dict(of="rc-yangchen", hue=130), swanman=dict(of="riveter", hue=170), bargekid=dict(of="rc-kiteboy", hue=0, light=1.2), doorman=dict(of="rc-herder", hue=100),
    ox=dict(src="public-godlee/battle/gl-bellower.webp", h=1.5, still=True, hue=-8, light=.82, head=0)), **{k: dict(made=pic, h=h) for k, pic, h in (
        ("chest", "chest", .95), ("crew", "pumpkin:1", 2.6), ("maureen", "pumpkin:0", 2.3), ("winner", "pumpkin:2", 2.3), ("swan", "swan", 1.25), ("duckfamily", "ducklings", .85), ("duck", "duck", .85), ("clockwork", "clockwork", 2.5), ("scales", "scales", 1.9),
        ("millstone", "millstone", 1.5), ("snailrace", "snailrace", 1.2), ("chalk", "chalkline", 1.02), ("post", "signpost", 1.5), ("door", "loosedoor", 1.7), ("easel", "easel", 1.5), ("knot", "bigknot", 1.2), ("bigcheese", "cheese", 1.1), ("candles", "candles", 1.2))}}.items()}

# when the lane from Brookside is open: never while Lee is chasing something or something is chasing him
OPEN = [*[f"g{i}" for i in range(30, 71) if i not in (41, 43)], *[f"g{i}" for i in (100, 101, 102, 104, 105, 106, 107)], "g110"]


def after(C, flag, new, old, who=None):
    """What somebody says once a thing has happened, and before."""
    return [C.G["iff"]({"flag": flag}, C.lines(who, new), C.lines(who, old))]


def door(p): d = DOOR[p.split("|")[0]]; return 1 - d if "flip=1" in p else d
def pond(m, cx, cy, rx, ry):
    for y in range(34):
        for x in range(48):
            if ((x - cx) / rx) ** 2 + ((y - cy) / ry) ** 2 < 1: m.put(x, y, "-")


def build(C):
    C.place("higglebridge", "Higglebridge", land="puddlebrook", region="puddle",
            cold=["Oh. It's you. I don't feel like haggling today.", "We were neighbours. That's what hurts.", "Not today, Lee.", "I've got nothing to say. Not even backwards."])
    C.item("pumpkinpie", name="Pumpkin pie", heal=.4, text="Still warm. A pumpkin has seeds inside, so really it's a fruit. So this is a fruit pie. So it's healthy.")
    C.item("picklejar", name="Jar of pickles", heal=.25, text="Vinegar is too sour for the germs that make food go bad, so pickles keep for months. Eating one makes your ears wiggle.")
    C.charm("gl-abacus", slot="charm", name="Pocket abacus", mods={"wits": 1, "presence": 1}, note="Beads on wires, for doing sums by sliding. People were using counting frames long before there were calculators.")
    C.charm("gl-rosette", slot="charm", name="Best in Show rosette", mods={"heart": 1, "presence": 1}, note="It says BEST IN SHOW. Somebody has added, in pencil: (AND DUCKS).")
    C.charm("gl-bobweight", slot="charm", name="Little brass pendulum", mods={"grit": 1, "wits": 1}, note="A short pendulum swings quickly and a long one swings slowly. Making it heavier hardly changes it at all.")
    haggle(C); wharf(C); ways(C); quests(C)


def ways(C):
    """The lane past Grandad and Granny's cottage in Brookside."""
    C.patch(BS, {(0, 8): "exit"}); C.way(BS, 0, 8, MK, 45, 15, "left"); C.steps[-1]["when"] = {"stage": OPEN}
    C.steps.append({"map": BS, "at": [0, 8], "do": C.lines(None, ["*The market road goes on through the trees to Higglebridge.", "L:Not now, Charlee. Another day."])})
    C.thing("fingerpost", BS, 1, 7, "A fingerpost", ["*HIGGLEBRIDGE, THAT WAY. A market town. Bring your pocket money. We'll do our best not to take it."], look="hg-post")
    goals = C.G["goals"]
    for g in ("g31",): goals.setdefault(g, {}).update({MK: [46, 15], WH: [14, 1], BS: [32, 8]})


def haggle(C):
    m = C.district(MK, "The Haggle", start=(45, 15), fill="tree", grade={"cobble": ((196, 180, 156), .55, 1.06), "path": ((190, 160, 116), .3, 1.02)})
    h = lambda p, *a, **k: m.house(p, *a, door=door(p), **k); R = m.rect
    m.land(1, 1, 46, 32, ",", 1.3, 5)
    # streets: Pudding Lane along the top, the square and the High Street, Cobblers' Row, Bottom Lane, and Tumble Lane straight down the hill
    R(15, 8, 44, 9, ":"); R(17, 14, 33, 20, ":"); R(34, 14, 47, 16, ":"); R(14, 9, 15, 33, "."); R(16, 25, 33, 26, ":"); R(32, 23, 45, 24, ":"); R(16, 31, 44, 31, "."); R(44, 10, 45, 30, "."); R(3, 14, 13, 14, ".")
    for x, y0, y1 in ((22, 4, 8), (31, 3, 8), (21, 10, 13), (29, 10, 13), (34, 10, 13), (39, 10, 13), (21, 20, 25), (26, 20, 25), (31, 20, 25), (21, 27, 31), (26, 27, 31), (31, 27, 31), (40, 17, 23), (37, 25, 31), (42, 25, 27)): R(x, y0, x, y1, ".")
    R(18, 3, 43, 3, "."); R(15, 8, 16, 8, "."); R(5, 25, 13, 25, ".")
    # Pudding Lane, facing south
    h(COTTAGE, 17, 7, 4, knock=["*Somebody inside is counting sheep out loud. \"Four hundred and nine... four hundred and... zzzzz.\""])
    h(NET + "|wall=f0d8c8", 23, 7, 4, room="pies"); h(STORE, 28, 7, 3, knock=["*The seed store. A sign says: PLEASE DON'T SNEEZE. WE HAD IT ALL SORTED."])
    h(SALT + "|wall=dfe8d0", 32, 7, 5, knock=["*\"Go away!\" shouts a voice. Then, in a hurry: \"No, wait, I got that backwards. Come in! No, I'm in the bath. Go away!\""])
    h(LONG + "|wall=f6e8d0", 38, 7, 4, room="snails"); h(MILL + "|hue=190", 43, 7, 2, knock=["*The thinnest house in Higglebridge. The man inside has to go outside to turn round."], wide=1.4)
    # the square: the clock tower, the Weigh House, and the High Street
    h(TOWER + "|wall=f2e6cc,hue=-10", 17, 15, 4, room="clock"); h(HALL + "|wall=fff0dc,roof=c8a890", 22, 13, 7, room="weigh")
    h(BRICK, 30, 13, 4, knock=["*A dentist. The sign says: PAINLESS! Under it, smaller: FOR ME."]); h(FISH + "|wall=e0ecec", 35, 13, 4, room="candles"); h(LONG + "|wall=f0d8b8", 40, 13, 4, knock=["*Through the letter box comes a smell of toast. Then a hand, holding toast. Then the hand goes back in."])
    # west side, by the green
    h(SALT + "|wall=f6e0b8,flip=1", 3, 13, 5, knock=["*Nobody in. A note says: GONE TO BUY SOMETHING. MIGHT BE A WHILE. THE SELLER KEEPS LOWERING THE PRICE."]); h(WATER + "|wall=f0e8dc", 9, 13, 5, knock=["*An old mill with no river. A plaque says: THE RIVER USED TO BE HERE. IT MOVED. WE DIDN'T."])
    # Cobblers' Row
    h(NET + "|wall=d8e4ee,flip=1", 17, 24, 4, knock=["*Tap-tap-tap. A shoemaker. In the window there is one enormous boot. The label says: NOT FOR A GIANT. WE JUST GOT THE SUMS WRONG."]); h(MILL + "|hue=30", 22, 24, 3, knock=["*Three floors of umbrellas. The shop is called IT MIGHT."])
    h(SALT + "|wall=eed8c0", 27, 24, 4, room="cheese"); h(FARM + "|wall=dce8d8", 35, 22, 5, knock=["*Upstairs, somebody is learning the tuba. So, whether they like it or not, is everyone else."]); h(FISH + "|wall=f4e4c0,flip=1", 41, 22, 4, knock=["*A wig shop. All the wigs turn to look at Lee. No. That one's a cat."])
    # Bottom Lane
    h(LONG + "|wall=e4d4c4", 17, 30, 4, knock=["*A very small voice says, \"Mum says she's not in.\" A bigger voice says, \"Well done, darling.\""]); h(FISH + "|wall=f0dcd0", 22, 30, 4, knock=["*A button shop. The door does up down the front, with eleven buttons."])
    h(COTTAGE + "|flip=1", 27, 30, 4, knock=["*The dovecote. One hundred doves and one very confused chicken."]); h(NET + "|wall=f4eccc", 32, 30, 5, room="twins"); h(SALT + "|wall=e6d6e4,flip=1", 38, 30, 4, knock=["*A sign: LOST PROPERTY OFFICE. Under it: WE'VE LOST THE KEY."])
    # Mrs Marrable's allotments, at the top of the hill
    R(2, 2, 2, 13, "T"); m.put(3, 2, "T"); R(3, 3, 12, 3, "f"); R(3, 10, 6, 10, "f"); R(9, 10, 12, 10, "f"); R(13, 3, 13, 7, "f"); R(3, 4, 12, 10, ","); R(13, 8, 13, 10, "."); R(4, 7, 13, 7, "."); m.dots("m", (8, 6), (11, 9), (11, 6)); m.dots("y", (12, 4), (3, 9))
    m.dots("m", (14, 11), (15, 13), (14, 17), (15, 20), (14, 22), (15, 28), (14, 30)); m.put(13, 7, "."); m.prop("made/barrels", 10, 9, 1.8)
    for x, y, c in ((5, 5, "e88a2a"), (9, 5, "6a9a3a"), (4, 9, "8aa83a"), (7, 9, "e88a2a")): m.prop("made/flowerbed:" + c, x, y, 3 if x != 7 else 2)
    # the green, with its pond and the goat
    pond(m, 6.6, 19.3, 3.9, 2.4); h(COTTAGE, 8, 24, 4, knock=["*A tiny old man opens the door, says \"Not today, thank you,\" and closes it. Then he opens it again, to see if Lee is still there."]); m.dots("T", (3, 17), (12, 23), (4, 23), (11, 16)); m.dots("R", (11, 19), (3, 18)); m.dots("m", (3, 20), (11, 21), (12, 18), (5, 23))
    # the bottom field, behind a hedge with one gap
    R(4, 27, 12, 27, "T"); R(7, 27, 7, 27, ","); h(BARN, 8, 30, 4, knock=["*The barn is full of hay. From deep inside, a voice says, \"Forty-eight, forty-nine, fifty! Coming, ready or not!\""]); m.dots("y", (4, 29), (5, 30), (5, 29), (12, 28), (13, 30)); m.dots("m", (6, 31), (4, 28))
    # the market
    for x, y, p in ((23, 17, BASKET), (26, 17, POTS), (29, 17, COAL), (23, 20, TEA + "|flip=1"), (28, 20, BASKET + "|hue=18,flip=1"), (36, 17, POTS), (42, 17, COAL + "|flip=1"), (17, 20, POTS + "|flip=1")): m.prop(p, x, y, 2.1, solid=2)
    for x, y in ((22, 15), (27, 15), (35, 15), (18, 26), (27, 26)): strung(m, "made/bunting:1", x, y, 5, 2.4)
    for x, y in ((21, 14), (33, 14), (34, 18), (44, 19), (24, 25), (30, 25), (16, 28), (16, 10), (41, 9), (27, 9), (34, 24), (25, 31)): m.prop("made/planter", x, y, 1)
    for x, y in ((22, 16), (32, 19), (39, 17), (16, 23), (33, 26), (42, 10), (22, 10)): m.prop("made/lantern", x, y, 1)
    m.prop("made/crates", 32, 17, 2); m.prop("made/barrels", 19, 18, 1.8); m.prop("made/crates", 36, 19, 2); m.prop("made/barrels", 28, 28, 1.8, solid=0); m.prop("made/crates", 42, 28, 1, solid=1); m.prop("made/flowerbed:e0607c", 36, 10, 3); m.prop("made/flowerbed:f2a82c", 41, 19, 3); m.prop("made/flowerbed:b070c8", 23, 10, 3)
    strung(m, "made/washing:4", 17.5, 28, 4.8, 1.8); strung(m, "made/washing:9", 32, 11, 4.8, 1.8)
    m.dots("T", (27, 4), (37, 4), (16, 5), (42, 4), (38, 19), (35, 27)); m.dots("T", (39, 26)); m.dots("m", (18, 4), (24, 4), (34, 4), (40, 4), (35, 25), (24, 27), (29, 27), (18, 27))
    R(16, 32, 44, 32, "f")  # a fence along the bottom of the town: the wood starts behind it
    m.exit([(47, 15), (47, 16)], BS, 1, 8, "right"); m.put(47, 14, "T"); m.put(46, 14, ","); m.exit([(14, 33), (15, 33)], WH, 14, 2, "down")

    C.room("pies", "The Pie Shop", ["kk__ccx", "_______", "_ss_ss_", "_______", "m_____m"]); C.room("snails", "The Snail Stables", ["k_m_kk", "______", "_t__t_", "______", "x____m"])
    C.room("clock", "Inside Old Backwards", ["x_k_x", "_____", "_____", "k___x", "_____", "_____"]); C.room("weigh", "The Weigh House", ["kkk_x_kkk", "_________", "_tt___ss_", "_________", "x_______m", "_________"])
    C.room("candles", "Dip and Daughter, Candles", ["kk_c_k", "______", "_t__t_", "______", "______"]); C.room("cheese", "The Whiffy Cellar", ["xk_kx", "_____", "x___x", "_____", "_____"]); C.room("twins", "The House with a Line Down the Middle", ["b_k_k_b", "_______", "_t___t_", "_______", "_______"])

    P = C.person
    P("mayor", MK, 27, 14, "hg-mayor", "Mayor Lobb", [*C.news("mayor", later=["We had a town meeting about the grey ships. Everybody was frightened. So everybody brought cake. There was a LOT of cake."], eve=["I've written to the lighthouse. I said: how much help do you want? And whatever you say, we'll offer more."], won=["It's over! I was going to make a speech. Then I thought, no. I'll just ring the bell."]), "Welcome to Higglebridge, the only town in Haloria that haggles BACKWARDS!", "L:Backwards?", "Watch. How much for that pot?", "*\"Six coins!\" shouts somebody by the stalls. \"Never! I'll give you SEVEN!\" \"You villain! FIVE!\" \"TEN!\" \"Oh, just TAKE it!\"", "You see? Everybody goes home feeling lovely. Try it yourself, with Ma Crust in the pie shop on Pudding Lane. And if you like helping people, Tuppence is just down there by the stalls. She needs it.", "I swapped her a fish for this spade. I don't need a spade. Best swap I ever made!"])
    P("tuppence", MK, 25, 19, "hg-tuppence", "Tuppence", ["Morning! Want to swap something? I'll swap anything. I swapped my surname once. Got a very nice cake for it.", "The fish? That was the Mayor's. Don't tell him, but I'd have taken a much smaller fish."])
    P("marrable", MK, 7, 8, "hg-marrable", "Mrs Marrable", ["Talk to your vegetables, that's my secret. Every morning I tell the carrots they're doing very well.", "It might be the talking. It might be the barrow of old manure. Plants can't eat it, but worms and tiny germs break it down into food for the roots."])
    P("goatherd", MK, 9, 16, "hg-goatherd", "Alby and his goat", ["This is Duchess. She's eaten my hat, my lunch, and the sign that said DO NOT FEED THE GOAT.", "A goat's got one stomach with four rooms in it. The food goes in, comes back up for another chew, and goes down again.", "L:So she gets to eat everything twice?", "And she STILL wants my sandwich."])
    P("goat", MK, 8, 16, "hg-goat", "Duchess", ["*Duchess looks at Lee. Duchess looks at Lee's sleeve. Duchess starts to lean.", "C:Wuff.", "*Duchess pretends she was only admiring it."], warm=True)
    P("gent", MK, 34, 19, "hg-gent", "A man who has lost the time", after(C, "quest.hgswap.end", ["What's the time, lad?", "L:It's exactly what the clock says.", "*He looks up. He checks his watch. He takes his watch off and throws it in the pond.", "Won't be needing THAT."], ["What's the time, lad?", "L:The clock says twenty past ten.", "Ah. Then it's either ten to four or Thursday."], "higglebridge-gent"))
    P("gran", MK, 25, 26, "hg-gran", "Granny Wattle", after(C, "quest.hgswap.end", ["Did you hear him? BONG! I dropped my knitting. I dropped my tea. I dropped my other knitting.", "I've been on time for everything today. I don't care for it. You have to wait for all the others."], ["When I was a girl, that clock was only wrong twice a day.", "L:Stopped clocks are RIGHT twice a day.", "Not that one, dear. It really tried."], "higglebridge-gran"))
    P("twin1", MK, 20, 25, "hg-twin1", "Ivy", ["My sister Olive and I aren't speaking. Tell her I said hello."], warm=True)
    P("twin2", MK, 42, 24, "hg-twin2", "Olive", ["My sister Ivy and I aren't speaking. Tell her I said hello BACK, and she's got my blue sock."], warm=True)
    C.thing("door", MK, 42, 29, "A door", ["*It's a very nice door. Lee opens it. There's nothing behind it but more Higglebridge."], look="hg-door")
    P("lodger", MK, 43, 29, "hg-doorman", "A man with a new door", ["Bought this door this morning. Lovely door.", "L:Where are you taking it?", "Home. I've got to be quick. Somebody might get in."])
    P("pies", "in:pies", 3, 1, "hg-baker", "Ma Crust", ["Pumpkin pie! Leek pie! Surprise pie!", "L:What's in the surprise pie?", "I don't know. That's why it's MY favourite too."])
    P("snail", "in:snails", 3, 3, "hg-snail", "Dilly, snail trainer", ["This is Lightning. This is Thunder. That one's Kevin.", "A snail has thousands of teeth. Really! They're on its tongue, and they're so tiny you'd need a magnifying glass.", "Lightning set off for the shop on Monday. We're all very proud."], warm=True)
    P("weigher", "in:weigh", 4, 2, "hg-clerk", "Miss Scruple of the Weigh House", ["A pan on each side. When they hang level, both sides weigh the same. No springs, no tricks.", "Which is heavier, a sack of feathers or a sack of stones?", "L:The stones.", "And if there's a stone's weight in EACH sack?", "L:...Then they're the same. You tricked me!", "The feathers one is just much, MUCH bigger. We had to leave it outside."])
    P("candle", "in:candles", 2, 1, "hg-candle", "Tallow Dip", ["Everybody thinks it's the string that burns. Mostly it's the wax! The flame melts it, it creeps up the string, and it turns into a gas. THAT'S what's burning.", "Blow one out and you'll see a ribbon of white smoke. That's wax that missed its turn."])
    P("cheese", "in:cheese", 2, 1, "hg-cheese", "Mr Rindle", ["See the holes? Tiny living things in the cheese breathe out gas, and the gas makes bubbles. The cheese sets round them.", "L:So the holes are cheese burps.", "Young man, I have waited THIRTY YEARS for somebody to say that."])
    T = C.thing
    T("clockwork", "in:clock", 2, 0 + 1, "Old Backwards, from the inside", after(C, "quest.hgswap.end", [C.G["sfx"]("bong"), "*TICK. TOCK. BONG! BONG! BONG!", "*Outside, somebody shouts \"LUNCH!\" You can hear them all running.", "L:They do that every time."], ["*A clock face, a heap of cogs, and a pendulum as tall as Lee. Tick... ... ...tock. Somebody has pinned up a note: BE PATIENT WITH HIM."]), look="hg-clockwork")
    T("bigscales", "in:weigh", 5, 4, "The big scales", ["*On one side, a sack of feathers as big as a cow. On the other side, a stone as big as a loaf. The pans are perfectly level.", "C:Wuff?", "L:I know. It's true, though."], look="hg-scales")
    T("winner", "in:weigh", 2, 4, "Big Maureen", ["*FIRST PRIZE. BEST IN SHOW. (AND DUCKS). She looks even bigger indoors."], look="hg-winner", when={"flag": "quest.hgpumpkin.end"})
    for i, (x, y) in enumerate(((28, 14), (19, 14))): T(f"float{i + 1}", WH, x, y, "Big Maureen, afloat", ["*There she goes!"], look="hg-crew", when={"flag": f"hg.float{i + 1}"})
    T("home", MK, 6, 5, "Big Maureen, home again", ["*She's back. The ducks are back as well. They've brought luggage."], look="hg-crew", when={"flag": "quest.hgpumpkin.5", "not": "quest.hgpumpkin.end"})
    T("race", "in:snails", 1, 4, "The Snail Derby", ["*The Snail Derby. It started on Monday. Kevin is winning, because Kevin is asleep and rolled.", "L:Come ON, Lightning!", "*Lightning goes back inside to think about it."], look="hg-snailrace")
    T("bigcheese", "in:cheese", 3, 3, "The whiffiest cheese of all", ["*Lee leans in for a sniff. His eyebrows try to leave.", "C:Wuff!", "*Charlee thinks it's the best thing that has ever happened."], look="hg-bigcheese")
    T("candlerack", "in:candles", 1, 4, "A rack of candles", ["*Tall ones, short ones, and one shaped like Tallow Dip. It's a very good likeness. It's a bit drippy round the nose."], look="hg-candles")
    for i in (1, 2, 3): T(f"line{i}", "in:twins", 3, i, "The line down the middle", ["*A white line, painted right down the middle of the house. One side has a sign: IVY'S. The other side has a sign: OLIVE'S.", "*There's one sock on each side. They match.", "L:They could just... swap.", "*On the floor, across the line, somebody has left a biscuit. There's a bite out of each end."], look="hg-chalk")
    C.find("sock", "in:twins", 6, 3, "*Behind the table on Olive's side, there's a jar marked FOR IVY'S BIRTHDAY. DON'T TELL HER. Next to it is a jar marked SPARE. TAKE SOME. Lee takes some.", 15)
    C.shop("gl-higgle", "pies", "The Upside-Down Counter", "She asks for less, you offer more, and you meet in the middle. The prices here are the middle.", [["pumpkinpie", 14], ["picklejar", 4], ["salve", 15], ["bandage", 6], ["gl-abacus", 45], ["gl-spring", 30]], "Ma Crust sells hot pies, jars of pickles, and whatever people swapped for them.")

    # haggling backwards, with Ma Crust: Lee offers more, she asks for less
    o, choose = C.G["opt"], C.G["choose"]; L = lambda *a: C.lines("higglebridge-pies", list(a)); oops = L("Other way round, dear! In this town YOU go up, and I go down. Have a think, and try me again.")
    deal = L("*Ma Crust throws both hands in the air. \"FORTY! For a PIE! Oh, you TERRIBLE boy, just TAKE it!\"", "*Everybody in the shop claps.", "L:That was brilliant. Did I win?", "We both did, dear. That's the point of it.") + [C.G["sett"](**{"haggled.pie": True})] + C.gives("pumpkinpie")
    game = L("Haggle with me? Oh, go on then! One pumpkin pie. That'll be fourteen coins.") + [choose("What does Lee say?", o("Never! I'll give you TWENTY!", L("Twenty?! I couldn't! I'd never sleep! TEN!") + [choose("What does Lee say?", o("Ten? That's a fair price.", L("*Ma Crust looks a tiny bit let down. \"You were doing so well! Try me again, and this time, don't be sensible.\"")), o("THIRTY! And that's my LAST offer!", L("You villain! Think of my poor heart! FIVE, and I'll carry it home for you!") + [choose("What does Lee say?", o("FORTY! And you can keep the change!", deal), o("Five. Deal.", oops))]))]), o("Too much! I'll give you ten.", oops))]
    pies = next(a for a in C.actors if a["id"] == "higglebridge-pies"); menu = pies["talk"][0]; menu["options"].insert(1, o("Haggle backwards!", [C.G["iff"]({"flag": "haggled.pie"}, L("Not again, dear, you'd clean me out. I'd be giving away the oven."), game)]))
    C.board("board", MK, 30, 19, [*after(C, "quest.hgpumpkin.end", ["*VEG SHOW RESULTS. First: Big Maureen. Second: a leek. Third: Colin, who has said sorry."], ["*THE BIG VEG SHOW! Bring your biggest! No painting potatoes orange. We know it was you, Colin."]), "*FOR SALE: one trumpet. Will pay you to take it. Signed, the whole street.",
        *after(C, "quest.hgswap.end", ["*THE TOWN CLOCK IS RIGHT. If you're early, that's your own fault now."], ["*THE TOWN CLOCK is running late. This notice was meant to go up last week."])])
    C.thing("sign", MK, 13, 17, "A crooked signpost", ["*TUMBLE LANE. Steeper than it looks. DOWN: Duckpaddle Wharf and the river. UP: Mrs Marrable's garden. PLEASE HOLD ON TO YOUR POTATOES."], look="hg-post")
    T("sign2", MK, 16, 27, "A fingerpost", ["*STRAIGHT DOWN: DUCKPADDLE WHARF. THIS WAY: COBBLERS' ROW. BACK UP: the clock, the market and lunch, if anybody knows when that is."], look="hg-post")
    T("welcome", MK, 46, 14, "A big wooden sign", ["*WELCOME TO HIGGLEBRIDGE! PLEASE PAY MORE."], look="hg-post")
    P("greeter", MK, 42, 15, "hg-stick", "A boy selling directions", ["Directions! Lovely fresh directions! I'll pay you a penny to take one.", "The market's straight along here. Tuppence is by the stalls, and she needs somebody clever.", "The river's past the clock and down Tumble Lane. And the lady shouting about a pumpkin is right up at the top.", "L:Thanks! That's really useful.", "I know! I'm giving them away!"])
    C.thing("duckpond", MK, 6, 22, "The duck pond", ["*There are no ducks on the duck pond. There's a tiny sign on a stick: GONE TO THE WHARF. BACK FOR BREAD.", "L:Ducks are better off with oats or peas, really. Bread fills them up, and there's not much goodness in it."])
    C.hat("hg-teapot", "A knitted teapot hat, with a spout", "Higglebridge, the Haggle, behind Pudding Lane")
    C.find("teapothat", MK, 44, 3, "*On a fence post behind the thinnest house, somebody has hung a knitted hat shaped like a teapot. There's a tag: TO FIT A VERY SMALL TEAPOT, OR A BABY.", "hat.hg-teapot")
    C.find("garden", MK, 21, 5, "*Behind the houses, in the long grass, a flowerpot is upside down. Under it: coins, and a snail with a number 7 painted on.", 25)
    C.find("hedge", MK, 13, 31, "*Right at the back of the bottom field, behind the barn, there's an old chest. It's full of straw. Under the straw: coins. Under the coins: more straw.", 40, "hg-chest", "A chest in the hay")
    C.find("weed", MK, 4, 5, "*In between two rows of beans, a worm is having a stretch. Next to it is a lost purse. The worm didn't want it. Worms haven't got pockets. They haven't got lungs either. They breathe through their skin.", 20)
    C.find("alley", MK, 42, 27, "*A little dead end behind the wig shop. On the step is a honey salve with a note: FOR WHOEVER NEEDS IT. PLEASE HAGGLE WITH YOURSELF.", "salve")
    C.find("yard", MK, 34, 21, "*Behind the crates, somebody has dropped a jar of pickles. It isn't even cracked. It's had a very exciting day.", "picklejar")
    C.find("cellar", "in:cheese", 0, 4, "*Behind the whiffiest cheese of all, where nobody else has ever dared to look: fifteen coins.", 15)
    C.find("scales", "in:weigh", 1, 5, "*Under the big scales, where small things roll: eighteen coins. Miss Scruple says that's why they never quite balanced.", 18)
    C.wild(MK, "meadow", 3, ["market-reedcat", "reedcat"], at=(12, 20))


def wharf(C):
    m = C.district(WH, "Duckpaddle Wharf", start=(14, 2), fill="tree", grade={"cobble": ((166, 160, 152), .6, .96), "path": ((176, 150, 116), .4, .98), "grass": ((110, 142, 78), .2, .98)})
    h = lambda p, *a, **k: m.house(p, *a, door=door(p), **k); R = m.rect
    m.land(1, 1, 46, 32, ",", 1.3, 12)
    # the river Paddle, running west to east, out to the sea in the end
    bank = [13, 13, 13, 13, 13, 12, 12, 12, 12, 12, 12, 12, 13, 13, 13, 13, 13, 13, 13, 13, 13, 13, 13, 13, 13, 13, 13, 13, 13, 13, 13, 12, 12, 12, 11, 11, 11, 11, 11, 11, 12, 12, 12, 13, 13, 13, 13, 13]
    for x in range(48): R(x, bank[x], x, bank[x] + (7 if 33 < x < 43 else 5), "-")
    # north bank: the quay; a back lane; south bank: Eel Street, Bobbin Lane, and a cut (a little canal) that makes the end an island
    R(14, 0, 15, 11, "."); R(12, 8, 44, 10, ":"); R(12, 11, 33, 12, "_"); R(31, 11, 33, 11, "_"); R(2, 12, 4, 12, "."); R(3, 11, 11, 11, "."); R(16, 3, 44, 3, "."); R(44, 4, 45, 11, "."); R(2, 5, 2, 12, "."); R(2, 5, 13, 5, "."); R(43, 11, 45, 12, ".")
    for x in (21, 26, 31, 36, 41): R(x, 4, x, 8, ".")
    R(2, 19, 33, 20, ":"); R(17, 19, 28, 20, ":"); R(2, 25, 29, 26, ":"); R(3, 31, 30, 31, "."); R(2, 19, 2, 31, "."); R(8, 21, 8, 24, "."); R(13, 21, 13, 31, "."); R(18, 21, 18, 31, "."); R(23, 21, 23, 30, "."); R(29, 21, 29, 31, "."); R(7, 27, 7, 31, ".")
    R(32, 18, 33, 33, "-"); R(33, 21, 33, 21, "-"); R(34, 19, 46, 32, ","); R(34, 24, 45, 25, "."); R(38, 26, 38, 31, "."); R(35, 31, 44, 31, "."); R(45, 13, 47, 18, "-"); R(44, 19, 45, 31, ".")
    R(32, 25, 33, 25, "b"); R(32, 31, 33, 31, "b")
    # three bridges: the Higgle Bridge (wide enough for shops), the plank one by the mill, the wobbly one at the end
    R(20, 13, 27, 18, ":"); R(8, 12, 8, 18, "b"); R(8, 17, 8, 18, "b"); R(44, 13, 44, 18, "b")
    m.dots("S", (20, 13), (27, 13), (20, 18), (27, 18))
    for x, y, p in ((20, 15, POTS), (20, 17, BASKET), (26, 15, TEA + "|flip=1"), (26, 17, COAL + "|flip=1")): m.prop(p, x, y, 2.05, solid=2)
    # jetties and an island nobody can see from the street
    R(17, 13, 17, 15, "_"); R(30, 13, 30, 15, "_"); R(38, 16, 38, 18, "_"); R(36, 14, 41, 15, "%"); m.dots("T", (36, 14)); m.dots("R", (41, 14), (41, 15)); R(11, 18, 11, 18, "_"); R(11, 16, 11, 17, "_")
    m.rect(38, 18, 38, 19, "_")
    # houses, north bank
    h(WATER, 3, 10, 6, room="mill"); h(COTTAGE, 9, 10, 3, knock=["*The miller's house. Everything in it has a fine coat of flour, and that includes the cat."]); h(SALT + "|wall=e8e0cc", 16, 7, 5, knock=["*A rope-maker's. The rope goes in at one end of the shed and, a long, long way off, comes out of the other."]); h(HALL + "|roof=a8b8c0,wall=e8eef0", 27, 7, 4, knock=["*Warehouse One. It's full of boxes. The boxes are full of smaller boxes. Nobody has found the end yet."], wide=1.25, deep=2)
    h(NET + "|wall=f4dcc8", 22, 7, 4, room="barge"); h(FISH + "|wall=dce4e8", 32, 7, 4, knock=["*An eel-smoker's. A sign says: NO EELS TODAY. THEY WERE TOO SLIPPERY."]); h(STORE + "|hue=30", 37, 7, 3, room="scrap"); h(LONG + "|wall=f0e4d0", 42, 7, 2, knock=["*Somebody inside is telling a joke. Lee waits. \"...so the duck said, put it on my BILL!\" Eleven people groan."], wide=1.6)
    # south bank, Eel Street
    h(LONG + "|wall=f4e8cc", 3, 24, 5, knock=["*\"Is that the plumber?\" shouts a voice. \"No!\" says Lee. \"Then who's been HOLDING this pipe?\""]); h(FISH + "|wall=f2d8c0", 9, 24, 4, room="ducks"); h(COTTAGE, 14, 24, 4, knock=["*Five bunks of sleepy bargees. The house itself seems to be rocking slightly."])
    h(SALT + "|wall=d8e8e0,flip=1", 19, 24, 4, room="paint"); h(LONG + "|wall=e8d0c0", 24, 24, 5, knock=["*A school for tying knots. The door handle has been tied to the other door handle. Top marks."])
    # Bobbin Lane
    h(NET + "|wall=e8d8b8,flip=1", 3, 30, 4, knock=["*A tiny window opens. \"We gave at the office!\" The window shuts. It opens. \"What IS an office?\""]); h(LONG + "|wall=e0e4d4", 8, 30, 4, knock=["*A pepper store. Lee sneezes. Charlee sneezes. The door sneezes."]); h(COTTAGE + "|flip=1", 14, 30, 4, knock=["*There's a queue of cats outside. They all look at Lee. There is, he now sees, a back of the queue."]); h(FISH + "|wall=f6ecd0,flip=1", 19, 30, 4, knock=["*Somebody has painted a door on the wall next to the door. Lee knocks on the wrong one. Twice."]); h(SALT + "|wall=f0dcdc", 24, 30, 5, knock=["*\"Come in!\" says a voice. The door's locked. \"Sorry! Come in LATER!\""])
    # the end of town, over the cut
    h(LONG + "|wall=f4ecd8,flip=1", 34, 23, 4, knock=["*The lock-up. It has one cell. In the cell is a goose. The goose knows what it did."]); h(NET + "|wall=dce8f0", 39, 23, 5, room="rope"); h(MILL + "|hue=110", 40, 30, 3, knock=["*The very last house. A sign says: END OF TOWN. On the back it says: START OF TOWN."])
    # wharf things
    for col, x, y in (("3a7a8a", 10, 15), ("8a4a6a", 30.8, 16)): m.prop("made/barge:" + col, x, y, 5, solid=0)
    for x, y in ((4, 15), (33.6, 13.6), (42.4, 14.6), (18.6, 17)): m.prop("made/ducklings", x, y, 2.1, solid=0)
    for x, y in ((2, 16.5), (15.5, 17.6), (37, 13)): m.prop("made/duck:c8b088", x, y, 1, solid=0)
    m.prop("made/bench", 4, 21, 1.9)
    m.prop("made/crane", 18, 11, 2.6, solid=2); m.prop("made/crane", 32, 10, 2.4, solid=2)
    for pic, x, y, w in (("made/crates", 12, 9, 2), ("made/barrels", 28, 11, 1.8), ("made/crates", 24, 9, 2), ("made/barrels", 34, 10, 1.8), ("made/crates", 40, 9, 2), ("made/barrels", 4, 19, 1.8), ("made/crates", 15, 20, 2), ("made/barrels", 30, 20, 1.8), ("made/crates", 25, 26, 2), ("made/barrels", 10, 26, 1.8), ("made/crates", 36, 27, 2), ("made/loom", 34, 29, 2.6)): m.prop(pic, x, y, w)
    for x, y in ((9, 11), (19, 20), (28, 20), (29, 9), (39, 10), (6, 20), (15, 26), (22, 26), (35, 25), (43, 25)): m.prop("made/lantern", x, y, 1)
    for x, y in ((20, 9), (30, 8), (12, 20), (24, 20), (5, 26), (27, 27), (19, 26), (39, 24), (36, 24)): m.prop("made/planter", x, y, 1)
    for x, y, i in ((8.5, 28, 3), (13.6, 22, 7), (17.6, 27, 10), (26.6, 22, 5), (36.2, 5, 2)): strung(m, f"made/washing:{i}", x, y, 4.8, 1.9)
    strung(m, "made/bunting:1", 21.5, 14, 5, 2.2); strung(m, "made/bunting:1", 21.5, 18, 5, 2.2)
    m.dots("T", (4, 4), (9, 3), (5, 7), (17, 2), (24, 2), (35, 2), (39, 2), (11, 7), (35, 20), (42, 20), (37, 29), (42, 27), (39, 28)); m.dots("m", (6, 4), (10, 6), (7, 3), (8, 7), (28, 2), (33, 2), (37, 20), (40, 20), (37, 28), (41, 26), (43, 28), (4, 21), (12, 28)); m.dots("R", (10, 13), (34, 12), (3, 17), (46, 20))
    R(3, 32, 30, 32, "f")
    R(35, 18, 35, 18, "-"); m.exit([(14, 0), (15, 0)], MK, 14, 31, "up")

    C.room("mill", "The Paddle Mill", ["xx_k_xx", "_______", "x_tt___", "_______", "x_____k", "_______"]); C.room("barge", "The Barge House", ["k_kk_b_", "_______", "__tt___", "_______", "x_____m"]); C.room("scrap", "Rusk's Useful Rubbish", ["xkx_kxx", "_______", "x_tt__x", "_______", "xx____x", "_______"])
    C.room("ducks", "The Duck Hospital", ["w_k_yy", "______", "yy__t_", "______", "______"]); C.room("paint", "Dab the Sign-painter", ["kk_kk", "_____", "_t__x", "_____", "_____"]); C.room("rope", "The Knotty House", ["k_c_k", "_____", "b_t__", "_____", "_____"])

    P = C.person
    P("bargee", WH, 16, 11, "hg-bargee", "Nettie Plank, bargee", [*C.news("bargee", eve=["It's very quiet on the river. Biscuit keeps looking up at the sky."], won=["No grey ships! I keep looking up, and it's only birds."]), C.G["iff"]({"flag": "quest.hgswap.end"}, C.lines("higglebridge-bargee", ["Mrs Crumb's flour goes by river now, on every tide. She sends us back buns as big as my head. Biscuit eats them. And the bags.", C.G["iff"]({"stage": "g110"}, C.lines("higglebridge-bargee", ["Any time you need a boat, Lee, you know where we are."]), C.lines("higglebridge-bargee", ["I meant it, Lee. If that lamp's ever lit for help, we'll come up the river."]))]), [*C.news("bargee", first=["See those sacks? That's Mrs Crumb's flour. It should have gone ages ago. But a grey ship came over the road, and the carters all hid.", "I'd take it by river. But nobody can tell me when the tide turns. The town clock's wrong!"], later=["More grey ships went over on Monday. The carters won't go out at all now. Poor Mrs Crumb, she's still waiting for that flour.", "I'd take it by river. But I have to catch the tide, and the town clock's wrong!"])]), "That's my barge ox, Biscuit, having a think. On a road he can pull a cart. On the river he can pull a whole boatload.", "Water holds the boat up for him, you see. It hardly rubs at all."])
    P("bridge", WH, 23, 16, "hg-keeper", "Old Wilf, who minds the bridge", [*C.news("bridge", first=["When the grey ship came, forty people hid under this bridge. And a pig. Nobody pushed."], later=["They still come and look, those grey ships. I look back. I've got a very good stern look."], eve=["I've swept under the bridge, and put some blankets out. Just in case anybody needs to hide again."], won=["Nobody's hidden under the bridge since you got back. I put the blankets away. The pig was a bit sad."]), "This bridge has stood three hundred years, and there's not a drop of glue in it.", "It's the arches, down underneath. Every stone leans on the next one. The more you put on top, the tighter they squeeze.", "L:So it's held up by being squashed?", "Aren't we all, lad, on market day."])
    P("angler", WH, 30, 15, "hg-angler", "Perkin, who is fishing", ["Shh. I've nearly got one.", "*Lee looks. There's a carrot on the end of the line.", "I'm not fishing for FISH. I'm fishing for my rabbit."], warm=True)
    P("nan", WH, 4, 26, "hg-nan", "Mrs Trickle", ["Every river's in a hurry to get downhill. It never stops to ask where downhill IS. It just feels for the lowest place.", "And the last lowest place is nearly always the sea."])
    P("porter", WH, 27, 10, "hg-porter", "Porter Stubb", ["Sixty barrels of apples today. Lift with your legs, not your back. That's the first rule.", "The second rule is, don't stand under the crane. The third rule used to be about apples. Then we ate the apples."])
    P("child", WH, 9, 20, "hg-stick", "A girl with a stick", ["You drop a stick off one side of the bridge, and run across, and wait for it to come out.", "I've been here since Wednesday. I think it's lost."], warm=True)
    P("swan", WH, 40, 25, "hg-swanman", "A man who is being followed", ["Don't look now. Is there a swan behind me?", "*There is a swan behind him.", "L:...No.", "Thank you. That's very kind."])
    P("miller", "in:mill", 5, 1, "hg-miller", "Miller Grist", [*(lambda g: [C.G["iff"]({"flag": "higglebridge.done"}, C.lines("higglebridge-miller", ["They've taken every sack! Every one! I can see my bed! I'd forgotten it was blue."]), g)])(C.news("miller", first=["I keep on grinding, and the sacks keep on piling up. Nobody dares to drive them. I can't get to my own bed."], later=["When a grey ship goes over, the wheel still turns. That's the good thing about a river. It doesn't look up."], eve=["I'm grinding day and night. If people are going to be brave, they'll want toast."], won=["I slept till TEN. I've never seen ten before. It's ever so bright."])), "The river pushes the wheel. The wheel turns the shaft. The shaft turns the stones. I sit here and eat a bun.", "The big gear goes round once, and the little one goes round eight times. That's how you turn a slow river into a fast stone."])
    P("bargekid", "in:barge", 5, 3, "hg-bargekid", "Nettie's little brother", ["I live on a boat, and I get seasick on LAND. It keeps on not moving."], warm=True)
    P("scrap", "in:scrap", 4, 1, "hg-scrap", "Miss Rusk", ["Rubbish? There's no such thing. There's only things that are waiting.", "Iron goes rusty when air and water get at it together. So I keep it dry, and give it a rub of oil. It says thank you by not falling to bits."])
    P("ducks", "in:ducks", 3, 1, "hg-ducks", "Dr Quill, duck doctor", ["Pull up a bucket. This is Gladys. She's got hiccups. Quack. Hic. Quack. Hic.", "Ducks don't get wet, you know. They comb oil into their feathers from a spot near their tail, and the water just rolls off.", "And they can sleep with one half of their brain, and keep one eye open for foxes. I tried it. I walked into a door."])
    P("paint", "in:paint", 2, 1, "hg-painter", "Dab", ["I paint all the signs. Everybody pays me by the letter, so I've stopped using short words.", "*The sign on Dab's door says: PRACTITIONER OF ORNAMENTAL LETTERING, KINDLY KNOCK ENTHUSIASTICALLY."])
    P("rope", "in:rope", 1, 1, "hg-ropes", "Hitch and his knots", ["One thread snaps. Twist lots together and it's a string. Twist strings the OTHER way and it's a rope. The twists fight each other, so it can't come undone.", "This knot's called a bowline. It hardly ever slips, and it still unties easily. I wish my shoes knew it."])
    T = C.thing
    T("ox", WH, 13, 10, "Biscuit the barge ox", ["*Biscuit is chewing. Biscuit looks at the river. Biscuit looks at the sacks. Biscuit thinks: not before my bun."], look="hg-ox")
    T("theswan", WH, 41, 25, "The swan", ["*The swan looks at Lee. The swan puts its head on one side. The swan did NOT ask for witnesses."], look="hg-swan")
    T("duckfamily", WH, 6, 12, "A duck and three ducklings", ["*A duck goes past, very important, with three ducklings behind her. The last one stops to look at Charlee.", "C:Wuff.", "*\"Peep,\" says the duckling. It runs to catch up."], look="hg-duckfamily")
    T("millstone", "in:mill", 3, 4, "The millstones", ["*One heavy stone sits still. Another one turns on top of it. Grain goes in at the middle, and flour comes out round the edge. The floor hums in Lee's feet."], look="hg-millstone")
    T("gladys", "in:ducks", 4, 3, "Gladys", ["*\"Quack. Hic. Quack. Hic.\"", "L:Boo!", "*\"QUACK!\" Everybody waits.", "*\"...Hic.\""], look="hg-duck")
    T("easel", "in:paint", 3, 3, "A sign, still wet", ["*It says: WET PAINT. The paint is wet. Dab says it's his most honest work."], look="hg-easel")
    T("bigknot", "in:rope", 3, 3, "The Big Knot", ["*A knot as big as a dog. A label says: TIED BY HITCH, AGE 6. NOBODY KNOWS HOW. NOT EVEN HITCH."], look="hg-knot")
    C.board("board2", WH, 16, 9, [*after(C, "higglebridge.done", ["*BOATS OUT: Nettie, every tide. Biscuit has been given a bun."], ["*BOATS OUT: Nettie, when somebody knows what time it is."]), "*PLEASE don't haggle with the ducks. They always win.", "*FOUND: a stick. Came out from under the bridge. Belongs to somebody patient."])
    C.thing("goosesign", WH, 38, 21, "A stone duck", ["*A stone duck in a stone hat. The words underneath say: ADMIRAL PADDLE. FOUND A TOWN HERE BY SITTING DOWN."])
    C.find("jetty", WH, 17, 15, "*At the end of the jetty, a string goes down into the water. Lee pulls it up. A bottle! In the bottle: coins, and a note. WELL PULLED.", 25)
    C.find("island", WH, 40, 15, "*A tiny sandy island in the middle of the river. It's got one tree, one rock, and one chest. Somebody has planted a flag that says MINE. Then, under it: OH ALL RIGHT, YOURS.", 55, "hg-chest", "A chest on the island")
    C.find("millrace", WH, 9, 4, "*Behind the mill, in the roots of an old tree, there's a hole with a squirrel's savings in it. Lee leaves the nuts and takes the coins. Squirrels bury far more nuts than they ever find again. Some of the rest grow into trees.", 30)
    C.find("backgarden", WH, 34, 2, "*Up behind the warehouses, a pie is cooling on a wall. The note says: SPARE. MADE ONE TOO MANY. I ALWAYS DO.", "pumpkinpie")
    C.find("underbridge", WH, 11, 16, "*Down some slippery planks there's a place right by the water where nobody looks. In an old boot: a honey salve. In the other old boot: a frog. It's his boot.", "salve")
    C.find("lastlane", WH, 36, 30, "*The very end of town. A chest is hiding behind the loom. It's not very good at it.", 45, "hg-chest", "A chest behind the loom")
    C.find("scrapheap", "in:scrap", 1, 5, "*Under a heap of bent spoons: a coil spring, good as new. \"Told you,\" says Miss Rusk. \"It was waiting.\"", "gl-spring")
    C.wild(WH, "marsh", 4, ["fen-wadeskin", "market-reedcat"], at=(36, 20))


def quests(C):
    # ---- who took Big Maureen? clues, and one good think ----
    C.quest("hgpumpkin", "Who took Big Maureen?", "marrable", ["She's GONE! Big Maureen! The biggest pumpkin in Haloria! I only went in for a cup of tea!", "She was as big as a cow, and orange, and the Show's about to start. Somebody's taken her!", "You look like a boy who notices things. Will you find out who did it?"],
        [dict(todo="Look for clues in Mrs Marrable's garden, at the top of Tumble Lane.", at=(MK, 12, 8), look="glint", name="A clue", talk=["*There's a big round dent in the soil. A snapped green stalk. And no footprints. Not one.", "*The gate is wide open. Then there's a long stripe of flat daisies, going down, down, down Tumble Lane.", "L:No footprints. So nobody walked in here. Hmm. Who saw something?", "C:Wuff.", "L:Good point. Who HEARD something?"]),
         dict(todo="Go down Tumble Lane and ask who heard something: Ivy, near the bottom, on the right. Then Perkin, down at the river, on the jetty past the bridge.", parts=[
             dict(who="twin1", talk=["I heard thunder! Rumble, rumble, RUMBLE, all down the lane! But there wasn't a cloud in the sky.", "And then my washing had a big orange smear on it. Olive says it was me. It was NOT me."]),
             dict(who="angler", talk=["There was a massive SPLASH! All over my sandwiches!", "Then an orange island went past. It was going that way, with the river.", "I didn't tell anyone. Would YOU have believed me?"])]),
         dict(todo="Look at the bottom of Tumble Lane, where it meets the river, and work out what happened.", at=(WH, 14, 11), look="glint", name="An orange smear", talk=["*There's a scrape of orange on the edge of the quay. Lee looks back up the hill. He looks down at the water. He thinks about thunder, and an orange island."],
              ask=("Who took Big Maureen?", "Nobody. She rolled down the hill and floated away!", ["A very strong burglar", "The goat. It's always the goat"], ["L:Nobody took her! The stalk snapped. She rolled down the lane, and that was the thunder. Then, SPLASH.", "L:And pumpkins FLOAT! They're full of air in the middle. People even race in giant ones. So she's gone wherever the river goes.", "*Lee looks down the river. It goes past the bridge, and past the cranes, to the far end of the wharf."], "*Lee thinks. But there weren't any footprints. And what made the thunder? And the splash?")),
         dict(todo="Follow the river to the far end of Duckpaddle Wharf. Look by the wobbly bridge.", at=(WH, 43, 12), look="hg-crew", name="Something very big and orange", talk=["*There she is, stuck fast on the bank: Big Maureen, the biggest pumpkin in Haloria.", "*And on top of her sits a duck, with six ducklings, all looking extremely comfortable.", "L:Um. Excuse me. That's a pumpkin.", "*The duck looks at Lee as if to say: this is a BOAT.", "*Nettie brings Biscuit and a long rope. \"All aboard who's quacking aboard!\"", C.G["sett"](**{"hg.float1": True}), C.G["goto"](WH, 24, 16, "right"), "*Everybody runs to the bridge to look. Here she comes!", C.G["sett"](**{"hg.float1": False, "hg.float2": True}), "*Under the bridge she goes, and out the other side. The ducks don't even look up.", "C:Wuff!", C.G["sett"](**{"hg.float2": False}), "*And that's how Big Maureen went home: up the river, crew and all."])],
        ["Oh, MAUREEN! You daft lump! You went on a trip!", "*She's put on the big scales in the Weigh House. The ducks won't get off. So they weigh the ducks too.", "*The judge looks at Big Maureen for a long time. Then she writes: FIRST PRIZE. BEST IN SHOW. Then she writes: (AND DUCKS).", "This rosette's yours, my dear. Nobody pinched her at all, and I'd have gone on being cross with the whole town. Thank you for looking properly."], [60, "gl-rosette"],
        ["She's going to be soup for the whole town. And I've kept forty of her seeds. Forty Maureens! I'm going to need a gate that SHUTS."], yes="I'll find out")

    # ---- a button for a clock: swap, and swap, and swap again; Tuppence joins ----
    C.recruit("tuppence", "Tuppence", "Swapper", "back", ["r.speech", "r.sling"], "trade", "hg-tuppence", ("talker", ["presence"], ["might"]))
    C.quest("hgswap", "A button for a clock", "tuppence", ["See our clock? Old Backwards. His hammer fell off, so he can't bong. And he's running slow, so nobody knows when it's lunch.", "Miss Rusk at the scrapyard has just the hammer. But she won't take money. She only swaps. And all I've got is this.", "*She holds out one shiny red button.", "I bet you can swap a button into a clock. I just can't leave my stall. Will you try?"],
        [dict(todo="Swap the button. Go past the clock tower and down Tumble Lane to the river. Nettie Plank is on the quay, holding her trousers up.", who="bargee", talk=["Don't make me laugh, I'll have to let go! My button's popped off, and it's gone in the river.", "*Lee holds out the red button.", "You LIFE-saver! I'll give you this good long rope for it. No? Two ropes! All right, one rope, but it's a VERY good one."]),
         dict(todo="Swap the rope. Go back up Tumble Lane. Alby's on the green, on the left by the pond, and his goat keeps wandering off.", who="goatherd", talk=["She's eaten her rope again. That's nine. Is that one going spare?", "*Duchess looks at the new rope. She looks at the pie shop. She sighs.", "Here, have this cheese for it. It's from Mr Rindle's cellar. I'd hold it a long way away from you, if I was you."]),
         dict(todo="Swap the cheese. Go down to the river and turn right for the big bridge. Old Wilf is on it, and he's missed his lunch.", who="bridge", talk=["Lunch? I haven't had lunch. How can I? The clock never says it's lunchtime!", "*His nose twitches. His whole face lights up.", "Is that a WHIFFY? Oh, you good lad. I've nothing to swap but my old boathook. It's a pole with a hook on, twice as long as you."]),
         dict(todo="Swap the boathook. Miss Rusk's scrapyard is on this side of the river. It's the round house with the thatched roof.", who="scrap", talk=["My best hat's been stuck on the crane since March. I've tried jumping. I've tried shouting.", "*Lee holds out the boathook. Miss Rusk goes very quiet. Then she goes outside. There's a clang, and a cheer.", "Got it! Right. Fair's fair. One clock hammer, solid brass. And a little spare pendulum, because I like your face."]),
         dict(todo="Take the hammer up Tumble Lane to the clock tower, by the market.", at=("in:clock", 2, 2), look="glint", name="Old Backwards", talk=["*Cogs, dust, and a pendulum as tall as Lee. Tick... ... ...tock. Lee hooks the hammer back on. Click!", "L:That's the bong done. But he's still slow. The pendulum's swinging too slowly.", "*There's a little nut under the weight. It can move the weight up or down."],
              ask=("How does Lee make the pendulum swing faster?", "Move the weight up, so it's shorter", ["Move the weight down, so it's longer", "Paint it red, because red goes faster"], ["*Lee turns the nut. Up goes the weight, just a little. Tick. Tock. Tick. Tock.", "L:A shorter pendulum swings quicker. It's the same with a swing in the park.", "*The big hand shivers. It jumps. And high above, for the first time in years...", C.G["sfx"]("bong"), "*BONG. BONG. BONG."], "*Lee thinks about swings. On long ropes, you go slow and sleepy. On short ones, you go back and forth much quicker. So which way should the weight go?"))],
        ["*The whole square has stopped. Everybody is looking up. Old Wilf is crying into his cheese.", "That's him! That's Old Backwards! He's RIGHT!", "*\"LUNCH!\" shouts somebody. And the whole town runs.", C.G["say"]("higglebridge-bargee", "Is that the RIGHT time? Then I can catch the tide! Biscuit! Up! We're taking Mrs Crumb her flour!"), C.G["iff"]({"stage": "g110"}, C.lines(None, ["*Down at the quay all the carters run to help. Every sack in the mill goes on board."]), C.lines(None, ["*Down at the quay the carters come out from behind their carts. One picks up a sack. Then they all do."])), "L:Everybody gave a bit more than they had to. That's how it got mended.", C.G["iff"]({"stage": "g110"}, C.lines("higglebridge-bargee", ["And I'll tell you what, Lee. Any time you need a boat, I'll come. Biscuit too."]), C.lines("higglebridge-bargee", ["And I'll tell you what, Lee. If that lighthouse lamp is ever lit for help, I'll come. Biscuit too. With a full boat."])), {"set": {"higglebridge.done": True}}, "You turned a button into a clock. That's the best swap there's ever been. Here, I'm giving you this, and I'm not haggling. Well. Do you want LESS?"], [70, "gl-bobweight"],
        ["Two lunches I had yesterday. One by the clock, and one because I didn't believe it."], yes="I'll try", recruit="tuppence",
        join="I've swapped everything there is to swap in this town. Your lighthouse has ships coming in, and strange things from far away. I'll swap you my stall for a bunk. Deal? DEAL!", join_later=["If you ever have a place that needs a swapper, come and find me. I'd swap this whole stall for an adventure."])
