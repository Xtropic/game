"""Emberglen, grown into a medium town (Part 5, g50 on). Two clans, two districts, and black lava rock all round:
  Ashfell Ledges, west:   dark, smoky and neat. Lanes like cracks in the lava, a clan hall with a long fire, a forge, a sheepfold.
  Steamrift Pools, east:  wet, warm and loud. Boardwalks between hot pools, a bath house, bun ovens, a geyser, and a rift with bridges.
The Lava Tube runs under the old town and joins the two, so the whole town is one big loop. Drawn and wired by cities.py.
Before the debate (glDebateDone) the clans aren't speaking; after it they are: sw() gives a townsperson both sorts of line."""
EM, AF, SR, TU = "gl-emberglen", "gl-eg-ashfell", "gl-eg-steamrift", "gl-eg-tube"
TA, TB, LONG = "emberglen/turfhouse_a", "emberglen/turfhouse_b", "emberglen/longhouse"
FARM, BARN = "greyford/farmhouse", "greyford/barn"
DOOR = {TA: .70, TB: .70, LONG: .53, FARM: .72, BARN: .68}
BUNS, BASKET, POTS, COAL = "cloudspire/cut_teastall", "cloudspire/cut_basketstall", "clanghammer/stall_pots", "clanghammer/stall_coal"

FOLK = {k.replace("_", "-"): v for k, v in dict(  # one figure each: nobody here shares a face
    # Ashfell: greys, browns and dark reds
    eg_gate=dict(of="rc-clem", hue=-40, light=.85), eg_teller=dict(of="rc-kaveh", hue=-15, light=.8), eg_smoke=dict(of="haddock", hue=150, light=.85), eg_cobble=dict(of="rc-pike", hue=180, light=.8, head=.36),
    eg_lava1=dict(of="rc-bramble", hue=-20, h=1.35), eg_lava2=dict(of="rc-beachkid", hue=-40, h=1.25), eg_moss=dict(of="hettymum", hue=-90, light=.85), eg_ledger=dict(of="fisher", hue=-35, light=.8),
    eg_drips=dict(of="rc-beachkid", hue=80, light=.9, h=1.35), eg_tubekid=dict(of="fen", hue=-30, light=.85, h=1.45), eg_shep=dict(of="rc-nell", hue=20), eg_backs=dict(of="doldrum", hue=20, light=.8), eg_chief=dict(of="rc-tam", hue=0, light=.85),
    eg_hallcook=dict(of="rc-hetty", hue=-40, light=.9, h=1.2), eg_wooler=dict(of="rc-sonam", hue=-25, light=.9), eg_smith=dict(of="rc-founder", hue=-15, light=.8), eg_ylva=dict(of="rc-hesketh", hue=-60, light=.85), eg_bunker=dict(of="rc-gale", hue=170, light=.9),
    # Steamrift: blues, greens and yellows
    eg_una=dict(of="rc-moss", hue=150, hair="d8a048", long=.3, new=True, bare=True, pale="4a90b0", wear=[("band", "d05a3c")], battle=True), eg_runa=dict(of="rc-lhamo", hue=190, light=1.2), eg_welcome=dict(of="rc-kaveh", hue=180, light=1.1), eg_rift=dict(of="greysailor", hue=-60), eg_bunstall=dict(of="tidewhistler1", hue=0, light=1.05),
    eg_bunkid=dict(of="rc-mo", hue=60, h=1.1), eg_washer=dict(of="rc-herder", hue=190, skin=150), eg_bather=dict(of="rc-tenzin", hue=160), eg_colours=dict(of="rc-peg", hue=60), eg_pipes=dict(of="riveter", hue=-30), eg_steamkid=dict(of="kid", hue=60, head=.42),
    eg_lostash=dict(of="rc-clem", hue=20, light=.8, new=True, bare=True, wear=[("basket", "b08a50")]), eg_mudder=dict(of="rc-oona", hue=-150), eg_bunner=dict(of="baker", hue=190), eg_bathkeep=dict(of="tidewhistler2", hue=0, light=1.05), eg_duckman=dict(of="fisher", hue=150, new=True, bare=True, hair="5a86a8"), eg_green=dict(of="rc-roya", hue=110),
    eg_spout=dict(made="geyser", h=9), eg_ram=dict(of="cs-goat", hue=0, light=.7, head=0, h=1.2), eg_chest=dict(of="cs-chest")).items()}


def lane(m, c, w, *pts):
    """A way w tiles wide through the given corners."""
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        n = max(abs(x1 - x0), abs(y1 - y0), 1); x, y = x0, y0
        for i in range(n + 1):
            nx, ny = round(x0 + (x1 - x0) * i / n), round(y0 + (y1 - y0) * i / n)
            for px, py in ((x, y), (nx, y), (nx, ny)): m.rect(px, py, min(m.w - 1, px + w - 1), min(m.h - 1, py + w - 1), c)
            x, y = nx, ny


def houses(m):
    """m.house, but the lava is cut away to make room for it first."""
    def h(p, x, y, w, **k):
        for yy in range(y - k.get("deep", 3) + 1, y + 1):
            for xx in range(x, x + w):
                if m.g[yy][xx] == "R": m.put(xx, yy, ",")
        door = DOOR[p.split("|")[0]]; dx = min(x + w - 1, int(x + w * door))
        if m.g[y + 1][dx] == "R": m.put(dx, y + 1, ".")
        m.house(p, x, y, w, door=door, **k)
    return h


def sw(C, who, after, before, flag="glVent"):
    """Lines that change once something in the story has happened."""
    who = f"{C.pid}-{who}" if who else None; return C.G["iff"]({"flag": flag}, C.lines(who, after), C.lines(who, before))


def now(C, who, sneeze, alarm):
    """The grey sniffles, until Dr Tansy's cure (glFairTest), and the evening the great spring goes cold (g54)."""
    iff, L = C.G["iff"], lambda t: C.lines(f"{C.pid}-{who}", t)
    return iff({"stage": "g54"}, L(alarm), [iff({"stage": ["g50", "g51", "g52", "g53"], "not": "glFairTest"}, L(sneeze), [])])


def tide(C, who, before, after, gather, end, flag):
    """What someone notices about the grey ships, as the story goes on: before `flag`, after it, while the lands gather (g100 on), and when it's over (g108 on)."""
    iff, L = C.G["iff"], lambda t: C.lines(f"{C.pid}-{who}", t)
    return iff({"stage": ["g108", "g109", "g110"]}, L(end), [iff({"stage": [f"g{i}" for i in range(100, 108)]}, L(gather), [iff({"flag": flag}, L(after), L(before))])])


def build(C):
    C.place("emberglen", "Emberglen", land="emberglen", region="ember")
    C.item("skyr", name="Skyr and berries", heal=.35, text="Thick, cold and a bit sour, with crowberries on top. The spoon stands up by itself.")
    C.item("ashcake", name="Mud-pot egg", heal=.25, text="Boiled in a hot spring. The shell went grey, the inside didn't, and it only smells a little bit.")
    C.charm("gl-olivine", slot="charm", name="Green lava gem", mods={"finesse": 1, "heart": 1}, note="Olivine: green crystals that grew deep down in the melted rock, and rode up inside the lava.")
    C.charm("gl-pumice", slot="charm", name="Floating stone", mods={"nerve": 2}, note="Pumice is rock froth. It's so full of bubbles that it floats in the bath.")
    C.charm("gl-tafl", slot="charm", name="The king from the longest game", mods={"wits": 1, "heart": 1}, note="He spent forty years trying to get to the edge of the board.")
    C.charm("gl-steamwatch", slot="charm", name="Una's geyser watch", mods={"wits": 2}, note="It has no numbers. It just says NOT YET, NOT YET, NOT YET, and RUN.")
    ashfell(C); steamrift(C); tube(C); ways(C); quests(C); looks(C); guide(C)


def yards(m, *boxes):
    """Moss between the houses, wherever the lava hasn't been cut away already."""
    for x0, y0, x1, y1 in boxes:
        for y in range(y0, y1 + 1):
            for x in range(x0, x1 + 1):
                if m.g[y][x] == "R": m.put(x, y, ",")


def pool(m, x, y, w, h=2, pic="hotspring"):
    """A hot pool: it blocks the way, steams (src/world/atmosphere.ts), and is painted by art() below."""
    m.rect(x, y, x + w - 1, y + h - 1, "O"); m.covered += [[i, j] for j in range(y, y + h) for i in range(x, x + w)]
    m.flat(f"made/{pic}{w}{h}", x - .25, y + h - 1, w + .5)


def ways(C):
    C.patch(EM, {**{(x, 11): "path" for x in range(1, 5)}, (0, 11): "exit", **{(30, y): "path" for y in range(12, 16)}, (31, 15): "path", (32, 15): "path", (33, 15): "exit"})
    C.thing("sign1", EM, 2, 12, "A signpost", ["*A signpost points west. It says ASHFELL LEDGES, in very neat, very straight letters."])
    C.thing("sign2", EM, 31, 14, "A signpost", ["*A signpost points east. It says STEAMRIFT POOLS! with a smiley face. Underneath: BUNS!"])
    C.way(EM, 0, 11, AF, 45, 16, "left"); C.way(EM, 33, 15, SR, 1, 15, "right")


def ashfell(C):
    m = C.district(AF, "Ashfell Ledges", start=(45, 16), fill="rock", grade={"cobble": ((122, 114, 108), .75, .72), "path": ((126, 108, 92), .5, .85), "grass": ((112, 122, 70), .35, .88)})
    m.land(17, 12, 30, 19, ":", .8, 4)                                                              # the Long Fire court, under the clan hall
    m.rect(32, 19, 41, 23, ","); m.rect(3, 18, 10, 23, ",")                                         # the smoke yard; the sheepfold
    lane(m, ":", 3, (45, 15), (30, 15)); lane(m, ":", 3, (18, 15), (3, 14)); m.rect(47, 15, 47, 17, "R")
    lane(m, ".", 2, (18, 12), (18, 8), (4, 8)); lane(m, ".", 1, (3, 9), (3, 14)); lane(m, ".", 1, (9, 9), (9, 14))      # the upper row, and two cracks down from it
    lane(m, ".", 2, (29, 13), (29, 10), (31, 9), (41, 9)); lane(m, ".", 1, (42, 9), (44, 6), (44, 3)); m.rect(43, 2, 45, 3, ",")   # the upper row, east, and a ledge
    lane(m, ".", 1, (19, 8), (19, 4), (30, 4), (30, 9)); m.rect(24, 2, 26, 3, ",")                  # the crack behind the hall
    lane(m, ".", 2, (23, 19), (23, 24)); lane(m, ".", 2, (42, 24), (30, 25), (22, 24), (12, 25), (5, 24)); lane(m, ".", 2, (41, 18), (42, 24)); lane(m, ".", 1, (2, 16), (2, 25), (5, 25))
    lane(m, ".", 1, (12, 26), (12, 31), (25, 31), (25, 26)); lane(m, ".", 1, (12, 31), (4, 31), (4, 28))   # the Backs: a narrow lane, and a dead end
    lane(m, ".", 1, (28, 26), (28, 31), (36, 31)); lane(m, ".", 2, (42, 25), (42, 31), (36, 31)); m.rect(37, 30, 40, 32, "o"); m.rect(38, 29, 39, 29, "o")   # to the lava tube
    m.exit([(46, 15), (46, 16), (46, 17)], EM, 2, 11, "right")
    [C.way(AF, x, 29, TU, 3, 8, "right") for x in (38, 39)]; m.dots("e", (38, 29), (39, 29)); m.prop("made/cave", 37, 29, 4, solid=0, dy=.05)
    h = houses(m)
    h(LONG + "|hue=-12", 21, 11, 6, deep=5, room="hall")
    h(TA, 4, 7, 4, room="wool"); h(LONG + "|wall=b8b0a4,roof=a0a070", 10, 7, 3, knock=["*A drying shed. Four hundred fish look at Lee. Lee shuts the door."]); h(TB + "|wall=c8c0b4", 14, 7, 4, knock=["*A deep voice says, \"We gave at the last eruption.\""])
    h(TB + "|roof=b0a078", 32, 8, 4, room="ylva"); h(TA + "|hue=8,wall=b8b0a4,roof=a89868", 37, 8, 4, knock=["*Somebody is telling somebody else to wipe their feet. Somebody else says it's a TURF house. It's MADE of mud."])
    h(FARM + "|wall=b4b0ac", 5, 13, 4, knock=["*A sign says: BEWARE OF THE CAT. The cat is asleep on the sign."]); h(BARN + "|wall=a8a4a0", 10, 13, 3, knock=["*Small and stony and full of soot. A brush comes out of the chimney, waves, and goes back in."]); h(TA + "|roof=a8b080", 13, 13, 4, knock=["*Three people inside are being very quiet, so that whoever is knocking goes away."])
    h(LONG + "|wall=a8a098,roof=8c8c68,hue=-20", 33, 14, 6, deep=5, room="forge"); h(BARN, 41, 14, 4, knock=["*A tiny window opens. A tiny hand gives Lee a tiny turnip. The tiny window shuts."])
    h(BARN + "|wall=c8c0b0", 12, 23, 3, knock=["*The hay loft. Something in it says \"baa\". Something else says \"SHH\"."]); h(LONG + "|roof=98a068", 17, 23, 5, room="bunk"); h(TB + "|hue=15", 26, 23, 4, knock=["*Lee knocks. The whole roof goes \"baa\". There's a sheep up there, eating the house."])
    h(FARM + "|wall=c4c0ba", 7, 30, 4, knock=["*Somebody inside is snoring in time with somebody next door."]); h(TA + "|hue=10,roof=b8a880", 14, 30, 4, knock=["*Somebody next door is snoring in time with somebody over there."]); h(LONG + "|hue=20", 20, 30, 3, knock=["*Peat, stacked to the roof. It's very old squashed plants, dried out, and it burns slow and warm."])
    h(LONG + "|hue=-25,wall=c4bcb0", 30, 30, 5, deep=4, knock=["*A sign says: LAVA TUBE LAMPS FOR HIRE. Under it: OUT OF LAMPS. Under that: IT'S NOT FAR, YOU'LL BE FINE."])
    yards(m, (8, 5, 9, 7), (13, 5, 13, 7), (18, 6, 18, 7), (4, 10, 17, 10), (36, 6, 36, 8), (27, 8, 28, 12), (20, 9, 20, 12), (39, 11, 40, 14), (31, 10, 32, 13), (15, 21, 16, 24), (22, 21, 22, 23), (25, 21, 25, 23), (30, 21, 31, 24), (11, 28, 11, 30), (18, 27, 19, 30), (23, 27, 24, 30), (35, 27, 36, 30), (29, 27, 29, 30), (20, 12, 27, 12))
    m.prop("made/shopsign:anvil", 38, 15, .9); m.prop("made/shopsign:shield", 22, 12, .9); m.prop("made/shopsign:game", 36, 8, .9)
    # the long fire, seats and stalls round it
    m.rect(21, 15, 26, 15, "F"); m.covered += [[x, 15] for x in range(21, 27)]; m.flat("made/longfire", 20.7, 15, 6.6); m.prop(COAL + "|hue=12", 27, 13, 2.1, solid=2); m.prop(POTS + "|hue=-15", 19, 18, 2.1, solid=2); m.prop("made/barrels", 27, 18, 1.8)
    # the sheepfold: a pen with one gate, and a hay heap
    m.rect(4, 18, 10, 18, "f"); m.rect(10, 19, 10, 22, "f"); m.rect(4, 19, 4, 22, "f"); m.rect(5, 22, 6, 22, "f"); m.rect(8, 22, 9, 22, "f"); m.prop("made/haystack", 5, 19, 1.5, solid=1); m.prop("made/haystack", 9, 20, 1.5, solid=1); [m.prop("made/sheep:" + c, x, y, 1.2, solid=1) for x, y, c in ((7, 19, "f0ece0"), (5, 21, "6a5a4c"), (9, 21, "f0ece0"))]; m.rect(3, 17, 10, 17, "R")
    # the smoke yard: fish racks and barrels, with a low wall round it
    m.rect(32, 19, 39, 19, "S"); m.rect(32, 20, 32, 23, "S"); m.prop("made/barrels", 34, 21, 1.8); m.prop("made/crates", 39, 22, 2); m.put(37, 21, "F"); m.hang("made/washing:21", 33, 22, 4.6, 1.8); m.prop("made/barrels", 33, 23, 1.8)
    for x, y in ((20, 13), (28, 17), (8, 16), (15, 9), (20, 25), (43, 30), (31, 15), (15, 26)): m.prop("made/lantern", x, y, 1)
    for x, y in ((8, 10), (17, 10), (40, 11), (11, 26), (4, 27), (29, 27)): m.dots("m", (x, y)) if m.g[y][x] == "," else None
    m.dots("x", (13, 10)) if m.g[10][13] in ",." else None; m.prop("made/crates", 7, 26, 2) if m.g[26][7] in ",." else None
    m.dots("R", (17, 17), (30, 13), (35, 24), (20, 26))

    C.room("hall", "Ashfell Clan Hall", ["k_kkk_kk", "________", "t______t", "t______t", "t______t", "________", "m______m", "________"], tables=["mug", "pie", "lamp"], things=[("made/rug:7a3a34", 1.6, 6, 4.8), ("made/longfire", 2, 3, 4.2, 4)])
    C.room("wool", "The Wool Room", ["_____", "_____", "_____", "_____", "k___m", "_____"], things=[("made/rug:6a5a4c", .7, 4, 3.6), ("made/wool:d8cdb8", 0, 0, 1.1, 1), ("made/wool:6a5a4c", 1, 0, 1.1, 1), ("made/wool:a8603c", 4, 0, 1.1, 1), ("made/loom", 0, 3, 2.9, 3)])
    C.room("ylva", "Granny Ylva's house", ["k___k", "_____", "__t__", "_____", "b___m", "_____"], tables=["cog"], things=[("made/rug:7a3a5a", .8, 3, 3.4), ("made/firewood", 2, 0, 1.1, 1)])
    C.room("forge", "The Ashfell Forge", ["___kkk_", "_______", "_______", "_______", "x____xx", "w______"], things=[("made/stove", 0, 0, 2.8, 3), ("made/workbench", 0, 3, 2.9, 3), ("made/firewood", 6, 0, 1.1, 1)])
    C.room("bunk", "The Shepherds' Bunkhouse", ["b_b_b_b", "_______", "_______", "___t__k", "_______"], rest=True, tables=["mug"], things=[("made/rug:4a5a6a", 1.6, 2, 3.8), ("made/firewood", 0, 3, 1.1, 1)])

    P = C.person
    P("gate", AF, 43, 17, "eg-gate", "Orm, who guards the gate", [sw(C, "gate", flag="glDebateDone", after=["Welcome to Ashfell! Steamrifts are allowed in now. I've been practising. \"Hello.\" See? Didn't hurt a bit."], before=["Halt! Are you a Steamrift?", "L:No, I'm Lee.", "Good. I've got a list of what to do about Steamrifts. I've lost it. It just said FROWN."]),
      "Clan hall's straight on. The lava tube is down at the bottom, on the right."])
    P("teller", AF, 21, 16, "eg-teller", "Old Hallgrim, who tends the Long Fire", [now(C, "teller", ["AHHH-CHOO! *The Long Fire goes out in the middle. He lights it again.* That's nine times today. These grey sneezes."], ["Everybody's come to stand by my fire. The big spring's gone cold, and they're frightened. I'm not. Well. I'm holding a poker."]), "This fire's been burning for a hundred years.", "L:The same fire?", "I went to bed ONCE. We don't talk about it.",
      "In the old days every hall had a long fire down the middle. Everyone sat along both sides, so nobody had the worst seat."])
    P("smoke", AF, 35, 23, "eg-smoke", "Gudrun the fish-smoker", ["Fish! Dried fish! Hang it up in the cold wind for weeks, and it goes as hard as a plank.", "Then you hit it with a hammer, and put butter on it.", "L:The fish or the hammer?", "...Nobody's ever asked."])
    P("cobble", AF, 25, 18, "eg-cobble", "Bork, who builds walls", ["This black rock is basalt. It poured out of Old Smoulder as red-hot lava, and then it cooled down.", "My house used to be a river. Think about THAT when you sit on my step."])
    P("lava1", AF, 6, 16, "eg-lava1", "Kari", ["The floor is lava!", "L:It really is, though.", "I KNOW! I've been winning for six years!"], warm=True)
    P("lava2", AF, 4, 15, "eg-lava2", "Tinna", ["He says the floor is lava. But it's COLD lava. So I'm allowed to stand on it.", "I've explained this to him. He just jumps about."], warm=True)
    P("moss", AF, 16, 9, "eg-moss", "Solveig, who looks after the moss", [tide(C, "moss", ["Something big has been standing on my moss, up by the lava. Square feet. And grey dust in every footprint. I don't like it."], ["So it was that grey drill, all along! Look at the state of my moss. I've put up a little sign. It says SORRY, MOSS."], ["There's grey dust on the wind again. From the east. I've put a blanket over the moss."], ["Come and see! New moss, right on the edge of the old drill hole. It's as big as your thumbnail. It's not scared of ANYTHING."], "glVent"),
      "Mind the rest of it! It's one of the first things to grow on new lava. But it's slow. One footprint can take years and years to mend.", "*Charlee lifts up all his paws. He can only manage three."])
    P("ledger", AF, 31, 11, "eg-ledger", "Uncle Thorbjorn", [sw(C, "ledger", ["I went to a Steamrift birthday party on Tuesday. They sang. I had cake. I'm keeping very calm about it."], [C.G["iff"]({"flag": "glDebateDone"}, C.lines("emberglen-ledger", ["We shook hands! Me and my cousin! First time in a month. He's got very soft hands. He puts it down to the mud."]), C.lines("emberglen-ledger", ["I haven't spoken to my cousin for a month, because he's a Steamrift.", "He lives a long way off. Four minutes' walk.", "...I do miss his soup."]))])])
    P("tubekid", AF, 41, 31, "eg-tubekid", "Dag, who knows the tube", ["That's no ordinary cave. It's a lava TUBE. A river of lava went along here once, and its skin went hard, like the top of a custard.", "Then all the runny stuff drained away, and left a tunnel. It goes right under the town!", "Say something. It echoes.", "L:HELLO!", "*HELLO... Hello... hello... woof.", "*Charlee looks behind him."])
    P("shep", AF, 7, 24, "eg-shep", "Thora the shepherd", [now(C, "shep", ["Choo! Sorry. Grey sniffles. I'd take the lot of them up the hill, but I just want to sit down."], ["Biscuit won't come out from behind the hay. He KNOWS. Something's wrong with the ground."]), "Sheep like to follow. Goats like to go first. So I've got one goat, Biscuit, and he's in charge of ninety sheep.", "Where he goes, they all go. Last week he went to the bakery."])
    P("ram", AF, 7, 20, "eg-ram", "Biscuit", ["*Biscuit looks at Lee as if Lee is late.", "*He looks at the sky. He looks at Charlee. He sighs through his nose."], warm=True)
    P("backs", AF, 13, 26, "eg-backs", "Hild, who came here to think", ["This lane's called the Backs, because it's all backs.", "I come here to think. Then somebody comes round the corner and says 'What are you thinking about?'", "L:What are you thinking about?", "THERE it is."])
    P("chief", "in:hall", 3, 1, "eg-chief", "Ulf the hall-keeper", ["This is the clan hall. Mind the shield. Mind the other shield. Mind the... yes. That one.", "The walls are two metres of turf and stone. You could shout in here and the sheep outside wouldn't look up.", "*Lee shouts. Outside, very faintly, a sheep says \"What?\" It might have said \"baa\"."])
    P("hallcook", "in:hall", 2, 5, "eg-hallcook", "Asa, who counts the spoons", ["It's lamb soup tonight. My job is Counting Spoons. I've been promoted. I used to be Not Touching."], warm=True)
    P("wooler", "in:wool", 3, 1, "eg-wooler", "Bera the wool-spinner", ["Our sheep wear two coats at once. A long shiny one on top that keeps off the rain, and a soft fluffy one underneath that keeps in the warm.", "Spin them together, and you've got a jumper you could wear in a snowstorm.", "L:Don't the sheep mind?", "They're delighted. YOU try wearing two coats in July."])
    P("smith", "in:forge", 4, 3, "eg-smith", "Big Helga the smith", ["Look at the colour of the iron. Red's hot. Orange is hotter. Yellow's hotter still. The colour tells you when to hit it.", "The bellows blow air on the fire. Fire needs air to burn. More air, more hot.", "*CLANG. Charlee goes and stands outside. CLANG. Charlee goes and stands further outside."])
    P("ylva", "in:ylva", 1, 2, "eg-ylva", "Granny Ylva", ["Sit down, sit down. Not there, that's my thinking chair. Not there, that's my OTHER thinking chair."])
    P("bunker", "in:bunk", 5, 2, "eg-bunker", "Skuli, who has just come off the hill", ["Every autumn we go up the hills and bring ALL the sheep home at once. Thousands. Then everyone finds their own by the nick in its ear.", "Then we sleep for a week. Have a lie down, there's a bed free.", {"heal": True}, "*Lee has a lie down. Everyone feels a great deal better. Charlee's bed was the warmest."])
    C.shop("gl-forge", "smith", "The Ashfell Forge", "If it's hot, don't touch it. If it isn't hot, it was a minute ago.", [["up:1", 24], ["up:2", 68], ["salve", 15], ["gl-olivine", 65], ["gl-brass", 78]], "Big Helga tunes up wrenches, and sells green gems she finds inside the lava.")
    C.board("board1", AF, 35, 17, ["*NOTICE: The Clan Hall roof needs mowing. Bring your own sheep.", "*LOST: one eyebrow. Left. Last seen near the forge.", "*FOR SALE: rocks. Any size. Please. We have so many."])

    C.hat("eg-sheep", "A woolly hat knitted for a very small sheep", "Emberglen, Ashfell Ledges, the sheepfold")
    C.find("sheephat", AF, 6, 19, "*Somebody has knitted a hat for a lamb. The lamb has thrown it in the hay. It would fit a baby's head exactly. It even has ear holes, but they're in the wrong place.", "hat.eg-sheep")
    C.find("ledge", AF, 44, 2, "*A high black ledge with nobody on it. From here you can see Old Smoulder, all the way to the top. And behind a rock, there's a chest.", 50, "eg-chest", "A chest on the ledge")
    C.find("crack", AF, 25, 2, "*A crack in the lava, right behind the clan hall. Somebody has been hiding their pocket money in it. For about eighty years, by the look of the coins.", 40)
    C.find("backs", AF, 4, 28, "*The very end of the Backs. There's an old chest with a jug on top, a cat on top of the jug, and a look on top of the cat. Lee waits. The cat moves. Lee does not mention it.", 35, "eg-chest", "A chest with a cat on")
    C.find("obsidian", AF, 3, 11, "*Something shiny in the crack, as black as a wet seal. It's obsidian: lava that cooled so fast it turned to glass. Somebody has wrapped it round with string for luck.", "gl-ember")
    C.find("smokeyard", AF, 38, 20, "*Behind the fish racks, out of the smoke: a honey salve. It smells of honey. And fish. Mostly fish.", "salve")
    C.find("bunkbed", "in:bunk", 2, 0, "*Under the mattress: eleven coins and a note. DEAR SKULI, STOP LOOKING UNDER MY MATTRESS.", 11)
    C.wild(AF, "fire", 12, ["cinder-hearthling", "sootwing"], "gl-spar")


def steamrift(C):
    m = C.district(SR, "Steamrift Pools", start=(2, 15), fill="rock", grade={"cobble": ((168, 158, 140), .55, .95), "path": ((170, 150, 122), .5, .98), "grass": ((112, 150, 70), .25, 1.0), "sand": ((214, 206, 190), .92, 1.0)})
    m.land(2, 4, 21, 27, ",", 1.2, 5); m.land(26, 2, 45, 30, ",", 1.2, 8)
    lane(m, "-", 3, (22, 0), (22, 7), (21, 12), (22, 20), (24, 25), (24, 33))                       # the rift: clear cold water, a long way down
    lane(m, ".", 2, (4, 5), (20, 5)); lane(m, ".", 1, (3, 5), (3, 14)); lane(m, ":", 3, (0, 14), (20, 14)); lane(m, ".", 1, (13, 6), (13, 14))
    m.rect(4, 17, 19, 19, ":"); lane(m, ".", 2, (3, 25), (23, 25)); lane(m, ".", 1, (10, 19), (10, 25)); lane(m, ".", 1, (3, 17), (3, 25)); lane(m, ".", 1, (20, 17), (20, 25))
    lane(m, ".", 1, (8, 26), (8, 31), (22, 31), (22, 26)); m.rect(10, 30, 13, 31, "o"); m.rect(11, 29, 12, 29, "o"); lane(m, ".", 1, (8, 31), (3, 31), (3, 28))
    lane(m, ".", 2, (26, 5), (44, 5)); lane(m, ".", 2, (26, 6), (26, 12)); lane(m, ".", 2, (43, 6), (43, 12))
    m.rect(26, 12, 44, 22, "_"); m.rect(30, 22, 41, 22, ","); [m.rect(26, y, 44, y + 1, "_") for y in (12, 16, 20)]; [m.rect(x, y, x + 1, y + 1, "_") for x, y in ((26, 14), (32, 14), (43, 14), (28, 18), (39, 18))]; [m.rect(x, 12, x + 1, 22, "_") for x in (43,)]
    lane(m, ".", 2, (27, 25), (28, 28), (44, 28)); lane(m, ".", 1, (28, 22), (28, 25)); lane(m, ".", 2, (43, 22), (43, 28))
    for y0, y1 in ((5, 6), (14, 15), (25, 26)):                                                    # three bridges over the rift
        for y in range(y0, y1 + 1):
            for x in range(18, 30):
                if m.g[y][x] in "-R": m.put(x, y, "b")
    m.rect(0, 14, 1, 16, ":"); m.exit([(0, 14), (0, 15), (0, 16)], EM, 31, 15, "left")
    [C.way(SR, x, 29, TU, 32, 7, "left") for x in (11, 12)]; m.dots("e", (11, 29), (12, 29)); m.prop("made/cave", 10, 29, 4, solid=0, dy=.05)
    h = houses(m)
    h(TB + "|hue=200", 4, 4, 4, knock=["*Splash. Splash. \"Is it raining?\" shouts a voice. \"No,\" says Lee. \"Then I'm still in the bath,\" says the voice."]); h(LONG + "|wall=dcecf0,roof=a0c0a8", 9, 4, 3, knock=["*The pipe house. Every pipe goes glug. One of them goes glug-glug, and thinks it's special."]); h(TA + "|hue=170,wall=f2ead2", 15, 4, 4, knock=["*Lee knocks. A wet footprint walks up to the door from the other side, all by itself. No, it's just a very small child."])
    h(TA + "|hue=210", 4, 13, 4, room="runa"); h(TB + "|hue=100,wall=f0f0e4", 9, 13, 3, knock=["*The towel store. Lee opens the door. It takes nine minutes to get all the towels back in."]); h(LONG + "|hue=190,wall=f4ecd0", 15, 13, 5, room="buns")
    h(LONG + "|hue=160,wall=e0eedc", 4, 24, 5, knock=["*Someone is singing about soup, to some soup."]); h(TB + "|hue=150,wall=f4e6c4", 12, 24, 4, knock=["*A sign says: ROCKS BOUGHT. Under it: EXCEPT FROM ASHFELL. THEY WON'T STOP."]); h(FARM + "|wall=f2ead8", 17, 24, 3, knock=["*Soap. Bars and bars of soap. It's the cleanest shed in the world, and it's making Lee feel grubby."])
    h(TA + "|hue=140,wall=e8f0f0", 15, 30, 4, knock=["*\"Who is it?\" \"Lee.\" \"Lee WHO?\" \"...I'm not telling a joke, I'm just Lee.\" \"Oh. Shame.\""])
    h(LONG + "|wall=dcecf0,roof=98c4a0", 31, 11, 7, deep=5, room="baths")
    h(LONG + "|wall=e0e8f4,roof=b8c090", 29, 4, 4, room="hut"); h(TB + "|hue=180,wall=f0e8d0", 40, 4, 4, knock=["*A sign says: WE LIVE NEXT TO A GEYSER. YES, WE KNOW. YES, IT'S LOUD. YES, WE LIKE IT."])
    h(TB + "|hue=165,wall=e6f0f0", 27, 11, 3, knock=["*A very small, very steamy, very hot house. Every window is open. Every window has somebody's feet sticking out of it."]); h(TA + "|hue=60,wall=f4ecd4", 39, 11, 4, knock=["*The queue for the baths starts here. There's nobody in it. A sign says: YOU ARE SECOND."])
    h(LONG + "|roof=a0d8b8,wall=dcf4e6,hue=120", 31, 27, 5, deep=4, room="green"); h(TB + "|hue=215,wall=e6e0f0", 38, 27, 4, knock=["*It's warm, it's steamy and it smells of cabbage. It's the house, or it's the person. Lee doesn't ask."])
    m.prop("made/shopsign:towel", 36, 12, .9); m.prop("made/shopsign:bun", 14, 13, .9) if m.g[13][14] in ",." else None; m.prop("made/chairs", 33, 4, 2.6, solid=0)
    # hot pools, set like bricks, with boardwalks between them
    for x, y, w in ((29, 14, 3), (35, 14, 3), (39, 14, 3), (31, 18, 3), (35, 18, 3), (41, 18, 2)): pool(m, x, y, w)
    pool(m, 35, 2, 4); pool(m, 6, 8, 3); pool(m, 16, 8, 3, 1); pool(m, 5, 21, 2, 1)
    for x, y, w in ((30, 22, 5), (37, 22, 5)): m.rect(x, y, x + w - 1, y, "f")
 
    # bun square: ovens in the ground, stalls and barrels
    for x, y, p in ((5, 18, BUNS + "|hue=190"), (8, 18, BASKET + "|hue=150"), (12, 18, POTS + "|hue=200,flip=1"), (17, 18, BASKET + "|hue=60,flip=1")): m.prop(p, x, y, 2.1, solid=2)
    m.prop("made/crates", 15, 17, 2); m.prop("made/barrels", 18, 7, 1.8); m.prop("made/crates", 5, 10, 2); 
    m.prop("made/barrels", 32, 23, 1.8); m.prop("clanghammer/boiler|hue=160", 11, 9, 1.4, solid=1); m.prop("clanghammer/boiler|hue=190", 38, 23, 1.4, solid=1)
    # the mud pots, in a hollow of their own
    lane(m, ".", 1, (37, 29), (37, 31), (29, 31)); m.rect(29, 32, 35, 32, "."); [pool(m, x, 32, 2, 1, "mudpot") for x in (29, 32)]
    for x, y, i in ((7, 9, 31), (14.6, 10, 32), (28, 9, 33), (32.2, 32.4, 34), (14, 22, 35)): m.hang(f"made/washing:{i}", x, y, 4.8, 1.9)
    for x, y in ((14, 10), (4, 20), (18, 20), (30, 24), (40, 6), (29, 7), (9, 7), (37, 24)): m.prop("made/planter", x, y, 1)
    for x, y in ((2, 13), (20, 13), (27, 13), (9, 27), (27, 24), (45, 13), (19, 27), (35, 6), (30, 29)): m.prop("made/lantern", x, y, 1) if m.g[y][x] in ",.:_" else None
    m.dots("T", (12, 8), (19, 10), (30, 7), (14, 21), (9, 21)); m.dots("m", (11, 9), (17, 10), (12, 21), (41, 7)); m.dots("R", (20, 8), (27, 3), (45, 8))

    C.room("runa", "Granny Runa's house", ["m___k", "_____", "__t__", "_____", "m___b", "_____"], tables=["cog"], things=[("made/rug:3a6a90", .8, 3, 3.4), ("made/jars:3a6a7a", 2, 0, 1.0, 1)])
    C.room("buns", "The Bun Cellar", ["_______", "_______", "_sss_t_", "_______", "x____xx", "_______"], tables=["pie", "jar", "pie"], things=[("made/stove", 0, 0, 2.9, 3), ("made/stove", 3, 0, 2.9, 3), ("made/rug:3a6a90", 1.4, 5, 4)])
    C.room("baths", "The Steamrift Bath House", ["________k", "_________", "_________", "_________", "m_______m", "_________"], things=[("made/hotspring32", 0, 3, 3.4, 3, 2), ("made/hotspring32", 6, 3, 3.2, 3, 2), ("made/jars:3a6a7a", 0, 0, 1.0, 1), ("made/jars:4a8a8a", 2, 0, 1.0, 1), ("made/rug:3a8a90", 2.4, 5, 4.2)])
    C.room("hut", "The Geyser Hut", ["kk_k", "____", "_t__", "____"], tables=["book"], things=[("made/rug:3a6a90", .3, 3, 3.4)])
    C.room("green", "The Warm Garden", ["mm_mm_m", "_______", "mm_mm_m", "_______", "x_____w", "_______"])

    P = C.person
    P("welcome", SR, 3, 16, "eg-welcome", "Snorri, who says hello", [now(C, "welcome", ["Ah... ah... CHOO! *A little grey puff floats off down the street.* Everybody's got it. It makes you want to lie down and look at the ceiling."], ["Did you feel it? The big spring's gone cold! Stone cold! Something's happening up on the lava!"]), sw(C, "welcome", ["Welcome! Welcome! We've got Ashfells visiting! I've said hello to all of them. Some of them said it BACK."], ["Welcome to Steamrift! Unless you're an Ashfell. Then... oh, I'm no good at this. Welcome anyway."]), "Buns on the right. Baths over the bridge. Don't touch ANYTHING that bubbles."])
    P("rift", SR, 18, 16, "eg-rift", "Stig, who stares at the rift", ["Look down there. The ground's splitting in two! That side goes that way. This side goes this way.", "L:How fast?", "About as fast as your fingernails grow. I've been watching for nine years. It's SO exciting."])
    P("bunstall", SR, 7, 19, "eg-bunstall", "Magni the bun-seller", ["Buns! We bury the dough in the hot ground, and the volcano bakes it. No wood. No smoke. No washing up.", "The only trouble is remembering where you buried them.", "*He looks at a very large square of very bare earth."])
    P("bunkid", SR, 13, 19, "eg-bunkid", "Bibbi", ["I found a bun! It was in the ground!", "L:Is it yours?", "It's INSIDE me now."], warm=True)
    P("washer", SR, 30, 17, "eg-washer", "Leif, who washes everything", [now(C, "washer", ["It's not as hot as it was. Last month I could do a sock in a minute. Now it takes TEN. Ah-CHOO!"], ["It's going cold! My socks! Oh, never mind my socks. Go and HELP them!"]), "Hot water, straight out of the ground! Rain sinks down to the hot rock, gets warm, and comes back up. I just hold out the sock.", "That pool's for washing. That pool's for cooking. That pool's too hot for anyone. Never, ever mix them up."])
    P("bather", SR, 35, 17, "eg-bather", "A man who's been in the bath since lunch", ["*He is wearing a dressing gown and holding a teapot. He is as pink as a prawn.", "Look at my fingers! All wrinkly! They say wrinkles help you grip things when they're wet. Like the tread on a boot.", "I could grip a FISH."])
    P("colours", SR, 40, 16, "eg-colours", "Embla, who paints the pools", ["See the orange round the edge? And the green? That's not paint. It's alive. Tiny, tiny living things, too small to see, and they LOVE hot water.", "Different ones like different hotness. So every colour is a sort of thermometer.",
      tide(C, "colours", ["But that one, on the end... its edge has gone grey. They've all moved out. They knew something was wrong before we did."], ["And look at the one on the end! It was all grey round the edge while that drill was running. Now they're moving back in."], ["The one on the end has gone a bit grey again. Only on the east side."], ["Every single colour's come back. AND there's a purple one. I've never had a purple one."], "glVent")])
    P("pipes", SR, 10, 6, "eg-pipes", "Jokull the pipe-mender", [tide(C, "pipes", ["Put your ear on this pipe. Hear that? Mmmmmmmm. It started a month ago. Pipes go glug. They don't go mmmm."], ["That hum in my pipes was the grey drill! Right down under our feet, the whole time! And I'd oiled every single one."], ["Everybody's packing. Ashfell boots and Steamrift boots, all in one heap. Nobody can find a pair."], ["Listen. *Glug.* That's all. Just glug. Isn't it beautiful?"], "glVent"),
      "This pipe goes from the hot spring to the school, then to the baths, then under the street. In winter the snow melts all by itself, in a stripe.", "The cats walk to school on it. They don't go IN. They just like the walk."])
    P("steamkid", SR, 24, 26, "eg-steamkid", "Birta, who won't look down", ["This bridge is fine. I'm fine. How deep is it?", "L:Very.", "I said I'm FINE."], warm=True)
    P("lostash", SR, 6, 26, "eg-lostash", "Someone with a basket on his head", [sw(C, "lostash", ["Remember me? The basket? I don't need it now! I just come for the buns!", "...I still wear it sometimes. It's a good basket."], ["Shh! I'm an Ashfell. I'm in DISGUISE. I come for the buns.", "L:You've got a basket on your head.", "*He feels his head. He goes very still.", "What basket?"])])
    P("mudder", SR, 34, 32, "eg-mudder", "Ragga, who is covered in mud", ["The mud pots go blup, blup, blup. Hot gas comes up from below and has to push through the mud. Each bubble has a little think first.", "It's lovely for your skin. Don't use THAT one, it's boiling. Use the bucket."])
    P("runa", "in:runa", 3, 2, "eg-runa", "Granny Runa", ["Come in, dear! Wipe your feet! Wipe the dog's feet! Wipe... no, that's all of them."], when={"not": "quest.eggame.4"})
    P("bunner", "in:buns", 5, 1, "eg-bunner", "Bolli's sister Svana", ["He's the chief. I'm the one who can actually bake.", "The buns stay down in the warm for a whole day. Slow and gentle. If you hurry a bun, it sulks."])
    P("bathkeep", "in:baths", 7, 1, "eg-bathkeep", "Idunn, keeper of the baths", [now(C, "bathkeep", ["No sneezing in the pools, please. ...Ah... CHOO. Oh, bother. That was me."], ["Everybody OUT! The water's going cold! Walk, don't run! ...All right, you can run."]), "Rule one: wash first. Rule two: no running. Rule three: no geese.", "L:Why no geese?", "*She points to a dent in the wall. She doesn't say anything else.", {"heal": True}, "*Lee puts his feet in. Aaaaah. Everyone feels a great deal better."])
    P("duckman", "in:baths", 4, 3, "eg-duckman", "Grandpa Ketill and his stone", ["Watch this, watch this. It's a rock. A real rock. And... plop. It FLOATS!", "It's pumice. It came out of a volcano, all frothy, and it went hard with the bubbles still in. I've been doing this trick for sixty years."])
    P("green", "in:green", 5, 3, "eg-green", "Freydis the gardener", ["It's freezing outside, and look: tomato plants! We run the hot spring water under the beds, so the roots think it's summer.", "I grew a banana last year. ONE. We had a party for it."])
    C.thing("chart", "in:hut", 1, 1, "Una's drawings", ["*A heap of drawings, all of the same pool of water. Under every one it says NOT YET.", "*There are three hundred and six of them. The last one just says ZZZZ."])
    C.shop("gl-skyr", "bathkeep", "The Bath House counter", "Towels are free. Coming back with them is the difficult bit.", [["skyr", 10], ["ashcake", 7], ["salve", 14], ["willowbark", 10], ["gl-pumice", 55]], "Idunn sells skyr, hot-spring eggs, and stones that float.")
    C.board("board2", SR, 8, 16, ["*NOTICE: Whoever is putting washing powder in the hot pools: the bubbles have reached the school. Please stop.", "*LOST: my place in the queue.", "*WANTED: somebody to remember where the buns are. Good pay. Bring a spade."])

    C.hat("eg-shower", "A frilly bath cap with a duck on it", "Emberglen, Steamrift Pools, the bath house")
    C.find("cap", "in:baths", 0, 5, "*A frilly bath cap is hanging on a hook. It has a duck on it. The label says LOST PROPERTY, 9 YEARS. It's a baby's size.", "hat.eg-shower")
    C.find("rocks", SR, 3, 28, "*The dead end past the lava tube. Nobody comes here except the steam. And a chest, which is nice and warm to sit on.", 45, "eg-chest", "A warm chest")
    C.find("nook", SR, 44, 21, "*In the last corner of the boardwalk, tied under a plank to keep it warm: a purse. A label says: BIRTHDAY MONEY. DO NOT SPEND ON BUNS.", 30)
    C.find("behindbath", SR, 30, 9, "*Round the back of the baths, where the steam comes out, there's an egg in a sock. It's perfectly boiled.", "ashcake")
    C.find("terrace", SR, 34, 2, "*Right behind Old Grumbler, where no sensible person would stand: a chest. The lid is dented. Quite a lot has landed on it.", 50, "eg-chest", "A dented chest")
    C.find("buried", SR, 19, 19, "*A soft patch in Bun Square. Charlee digs. It isn't a bun. It's a jar of coins, with a note. DEAR ME. HERE IS WHERE I PUT IT. LOVE, ME.", 35)
    C.find("tomato", "in:green", 0, 3, "*Between the tomatoes there's a pot of honey salve with a tiny flag in it. The flag says: NOT A TOMATO.", "salve")
    C.wild(SR, "fire", 12, ["sootwing", "cinder-hearthling"], "gl-spar")


def tube(C):
    m = C.district(TU, "The Lava Tube", 36, 15, start=(4, 8), fill="rock", music="caves", sky=False, grade={"cavefloor": ((96, 86, 84), .8, .95), "rock": ((58, 48, 50), .7, .8)})
    lane(m, "o", 3, (2, 7), (9, 6), (17, 8), (25, 6), (31, 6)); lane(m, "o", 1, (13, 7), (13, 2), (21, 2)); lane(m, "o", 1, (24, 9), (24, 12), (31, 12)); m.rect(27, 11, 31, 12, "o")
    m.exit([(1, 7), (1, 8), (1, 9)], AF, 38, 30, "down"); m.exit([(34, 6), (34, 7), (34, 8)], SR, 11, 30, "down"); m.rect(32, 6, 33, 8, "o")
    for x, y in ((5, 6), (11, 6), (20, 7), (29, 6)): m.prop("made/lantern", x, y, 1) if m.g[y][x] == "o" else None
    for x, y, w, c in ((8, 5, 1.6, "8a6ac0"), (16, 6, 1.3, "5aa0b8"), (18, 1, 1.6, "8a6ac0"), (22, 5, 1.4, "c07a50"), (28, 10, 1.8, "5aa0b8"), (31, 10, 1.2, "8a6ac0"), (12, 10, 1.4, "c07a50")): m.flat("made/crystals:" + c, x, y, w)
    pool(m, 29, 11, 2, 1)
    P = C.person
    P("drips", TU, 10, 8, "eg-drips", "Stina, who counts the drips", ["See those pointy bits on the roof? They're drips. LAVA drips! The roof got so hot that it melted, and it dripped, and then the drips went hard.", "I've counted four hundred and six. Don't sneeze. I'll lose my place."])
    ch, op = C.G["choose"], C.G["opt"]; echo = lambda *t: C.lines(None, list(t))
    C.thing("echo", TU, 19, 7, "A very echoey spot", ["*The tunnel is wide here, and as round as the inside of a drum.", ch("What will Lee shout?", op("HELLO!", echo("*HELLO! ... Hello! ... hello! ... hello...", "*Sound bounces off hard walls, like a ball. The far wall is a long way off, so it takes a moment to come back.")),
        op("BUM!", echo("*BUM! ... Bum! ... bum! ... bum...", "*A long way off, in the dark, somebody giggles.")), op("CHARLEE!", echo("*CHARLEE! ... Charlee! ... charlee...", "*Charlee looks behind him. He looks behind Lee. Then he barks. WUFF! ... Wuff! ... wuff... He is thrilled. There are FOUR of him.")))])
    # one of three walls is hollow: listen, and dig at the right one
    f = "found.emberglen.hollow"; C.finds.append(f)
    for i, x, y, t in ((1, 7, 6, "*Lee knocks on the wall. Thud. That's solid rock."), (2, 23, 8, "*Lee knocks on the wall. Thud. Solid.")): C.thing(f"knock{i}", TU, x, y, "A crack in the wall", [t, "*He puts his ear to it. Nothing."])
    C.thing("knock3", TU, 26, 6, "A crack in the wall", ["*Lee knocks on the wall. DONG!", "L:It's hollow! There's a gap behind it!", "*A flap of old lava skin swings open like a cupboard. Inside, somebody has kept their treasure safe and dry for a very long time.", C.G["sett"](**{f: True}), *C.gives([45, "gl-olivine"])], when={"not": f})
    C.find("tubeend", TU, 21, 2, "*The side tunnel gets smaller, and smaller, and stops. Lee holds up his lamp. The whole wall sparkles. And there's a chest, with a hundred years of dust on it, and one very small footprint.", 60, "eg-chest", "A dusty chest")
    C.find("warmpool", TU, 31, 11, "*A little warm pool, deep underground, where nobody can see you. Somebody has left a towel, a rubber duck, and some coins to say sorry about the duck.", 20)


def art(A):
    """Emberglen's own drawings: hot springs, the long hearth, hay, sheep, signposts, crystals, and Old Grumbler going off."""
    import math
    import numpy as np
    from PIL import Image, ImageDraw, ImageFilter
    shade, rgbof, INK, thing = A.shade, A.rgbof, A.INK, A.thing
    def blob(cx, cy, rx, ry, seed, n=56): return [(cx + math.cos(a) * rx * (1 + .035 * math.sin(3 * a + seed) + .025 * math.sin(7 * a + seed * 2)), cy + math.sin(a) * ry * (1 + .04 * math.sin(4 * a + seed) + .03 * math.sin(9 * a))) for a in (i * 2 * math.pi / n for i in range(n))]
    def spring(w, h):
        def draw(im, d, k, _="1"):  # water so clear it looks blue, with a rim of living colours, on the pale stone it has left behind
            W, H = w + .5, h + .35; cx, cy = W / 2 * k, H / 2 * k; rings = [(1.0, (206, 196, 178)), (.90, (232, 224, 206)), (.83, (196, 104, 48)), (.75, (226, 158, 58)), (.67, (170, 178, 74)), (.59, (72, 176, 150)), (.49, (52, 156, 184)), (.34, (34, 112, 160)), (.19, (22, 78, 126))]
            for i, (f, c) in enumerate(rings):
                lay = Image.new("RGBA", im.size, c + (0,)); ImageDraw.Draw(lay).polygon(blob(cx, cy, W / 2 * k * .97 * f, H / 2 * k * .95 * f, w + h), fill=c + (255,)); im.alpha_composite(lay.filter(ImageFilter.GaussianBlur(k * (.012 if i < 2 else .035))))
            q = ImageDraw.Draw(im); r = np.random.default_rng(w * 7 + h)
            for _i in range(int(w * h * 3)): a, f = r.uniform(0, 6.28), r.uniform(.05, .5); x, y, z = cx + math.cos(a) * W / 2 * k * f, cy + math.sin(a) * H / 2 * k * f, r.uniform(.05, .13) * k; q.arc((x - z * 2, y - z * .6, x + z * 2, y + z * .6), 190, 330, fill=(196, 236, 240, 200), width=int(k * .02))
            st = Image.new("RGBA", im.size, (255, 255, 255, 0)); sd = ImageDraw.Draw(st)
            for _i in range(int(5 * w)): x, y, z = r.uniform(.2, .8) * W * k, r.uniform(.1, .6) * H * k, r.uniform(.14, .34) * k; sd.ellipse((x - z * 1.4, y - z * .7, x + z * 1.4, y + z * .7), fill=(255, 255, 255, 46))
            im.alpha_composite(st.filter(ImageFilter.GaussianBlur(k * .12)))
        draw.__name__ = f"hotspring{w}{h}"; thing(w + .5, h + .35)(draw)
    def mud(im, d, k, _="1"):  # a pot of hot mud, going blup
        W, H = 2.5, 1.35; r = np.random.default_rng(3)
        for f, c in ((1.0, (120, 106, 92)), (.9, (150, 134, 116)), (.78, (128, 112, 96)), (.6, (142, 126, 108))):
            lay = Image.new("RGBA", im.size, c + (0,)); ImageDraw.Draw(lay).polygon(blob(W / 2 * k, H / 2 * k, W / 2 * k * .97 * f, H / 2 * k * .95 * f, 5), fill=c + (255,)); im.alpha_composite(lay.filter(ImageFilter.GaussianBlur(k * .02)))
        q = ImageDraw.Draw(im)
        for _i in range(9): a, f, z = r.uniform(0, 6.28), r.uniform(.1, .62), r.uniform(.07, .17) * k; x, y = W / 2 * k + math.cos(a) * W / 2 * k * f, H / 2 * k + math.sin(a) * H / 2 * k * f; q.ellipse((x - z, y - z * .7, x + z, y + z * .7), fill=(166, 150, 130), outline=(92, 80, 68), width=5); q.arc((x - z * .7, y - z * .5, x + z * .2, y + z * .2), 180, 280, fill=(222, 210, 192), width=5)
    mud.__name__ = "mudpot21"; thing(2.5, 1.35)(mud)
    def lava(W, H, name):
        def draw(im, d, k, _="1"):  # crusted black on top, and glowing underneath
            r = np.random.default_rng(int(W * 7)); lay = Image.new("RGBA", im.size, (255, 92, 20, 0)); ImageDraw.Draw(lay).polygon(blob(W / 2 * k, H / 2 * k, W * .47 * k, H * .45 * k, 2), fill=(255, 104, 26, 255)); im.alpha_composite(lay.filter(ImageFilter.GaussianBlur(k * .10))); q = ImageDraw.Draw(im); n = int(W * H * 7)
            for i in range(n):
                a, f = i * 2.4, (i / n) ** .5 * .93; x, y, z = W / 2 + math.cos(a) * W * .45 * f, H / 2 + math.sin(a) * H * .42 * f, r.uniform(.17, .27); p = [((x + math.cos(b) * z * r.uniform(.8, 1.15) * 1.25) * k, (y + math.sin(b) * z * r.uniform(.8, 1.15) * .85) * k) for b in np.linspace(0, 6.28, 8)[:-1]]; v = int(r.uniform(34, 58)); q.polygon(p, fill=(v, v - 4, v - 6), outline=(150, 46, 16), width=4)
        draw.__name__ = name; thing(W, H)(draw)
    lava(6, 3.6, "lavafield"); lava(1.4, 1.3, "lavavent")
    for wh in ((4, 2), (3, 2), (2, 2), (3, 1), (2, 1)): spring(*wh)

    @thing(6.6, 1.5)
    def longfire(im, d, k, _="1"):
        shade(im, (0, 0, 6.6 * k, 1.5 * k), (126, 118, 112), lambda m: m.rounded_rectangle((.05 * k, .12 * k, 6.55 * k, 1.44 * k), int(.3 * k), fill=255)); q = ImageDraw.Draw(im); r = np.random.default_rng(3)
        for i in range(17):
            for y in (.12, 1.18): x = .12 + i * .375; q.rounded_rectangle((x * k, y * k, (x + .34) * k, (y + .25) * k), 18, fill=(lambda f: tuple(int(v * f) for v in (134, 126, 118)))(r.uniform(.8, 1.15)), outline=INK, width=4)
        q.rounded_rectangle((.34 * k, .38 * k, 6.26 * k, 1.17 * k), int(.2 * k), fill=(44, 32, 30)); glow = Image.new("RGBA", im.size, (255, 120, 30, 0)); ImageDraw.Draw(glow).rounded_rectangle((.5 * k, .55 * k, 6.1 * k, 1.08 * k), int(.2 * k), fill=(255, 110, 24, 210)); im.alpha_composite(glow.filter(ImageFilter.GaussianBlur(k * .1))); q = ImageDraw.Draw(im)
        for i in range(8): x = .5 + i * .7; q.line((x * k, 1.04 * k, (x + .62) * k, .82 * k), fill=(70, 42, 28), width=int(.13 * k)); q.line((x * k, .8 * k, (x + .6) * k, 1.02 * k), fill=(92, 58, 36), width=int(.11 * k))
        for i in range(20):
            x, h = .5 + i * .29 + r.uniform(-.06, .06), r.uniform(.42, .85)
            for f, c in ((1, (240, 98, 30, 235)), (.68, (255, 170, 48, 245)), (.36, (255, 236, 150, 255))): w = .17 * f; q.polygon([((x - w) * k, 1.0 * k), ((x - w * .7) * k, (1.0 - h * f * .5) * k), (x * k, (1.0 - h * f) * k), ((x + w * .8) * k, (1.0 - h * f * .45) * k), ((x + w) * k, 1.0 * k)], fill=c)

    @thing(1.5, 1.45)
    def haystack(im, d, k, _="1"):
        shade(im, (.05 * k, .05 * k, 1.45 * k, 1.42 * k), (222, 184, 88), lambda m: m.polygon([(.12 * k, 1.38 * k), (.16 * k, .8 * k), (.45 * k, .3 * k), (.76 * k, .1 * k), (1.06 * k, .3 * k), (1.34 * k, .8 * k), (1.38 * k, 1.38 * k)], fill=255), .6, 1.2); q = ImageDraw.Draw(im); r = np.random.default_rng(8)
        for _i in range(130): x, y = r.uniform(.22, 1.28), r.uniform(.3, 1.32); a = (x - .75) * .5; q.line((x * k, y * k, (x + a * .4) * k, (y + .16) * k), fill=((250, 222, 134), (176, 134, 54), (236, 200, 104))[int(r.integers(3))], width=6) if abs(x - .75) < .16 + (y - .1) * .55 else None

    @thing(1.3, 1.0)
    def sheep(im, d, k, col="f0ece0"):
        for x in (.34, .5, .82, .96): d.rectangle((x * k, .68 * k, (x + .07) * k, .95 * k), fill=(52, 44, 42))
        pts = [(.66 + math.cos(a) * .42, .46 + math.sin(a) * .27) for a in (i * .52 for i in range(12))]; c = rgbof(col)
        shade(im, (.08 * k, .04 * k, 1.24 * k, .86 * k), c, lambda m: ([m.ellipse(((x - .17) * k, (y - .15) * k, (x + .17) * k, (y + .15) * k), fill=255) for x, y in pts], m.ellipse((.26 * k, .2 * k, 1.06 * k, .74 * k), fill=255)), .72, 1.08); q = ImageDraw.Draw(im)
        for x, y in pts: q.arc(((x - .12) * k, (y - .1) * k, (x + .12) * k, (y + .1) * k), 200, 340, fill=tuple(int(v * .8) for v in c), width=5)
        shade(im, (0, .26 * k, .4 * k, .72 * k), (62, 52, 50), lambda m: m.ellipse((.05 * k, .3 * k, .34 * k, .68 * k), fill=255)); q = ImageDraw.Draw(im); q.ellipse((.12 * k, .42 * k, .18 * k, .48 * k), fill=(250, 246, 230)); q.ellipse((.28 * k, .3 * k, .44 * k, .4 * k), fill=(62, 52, 50), outline=INK, width=3)

    @thing(3.2, 1.2)
    def chairs(im, d, k, _="1"):
        for i, c in enumerate(((176, 126, 74), (150, 100, 60), (186, 140, 86), (140, 96, 58))):
            x = .1 + i * .78; [d.rectangle(((x + j) * k, .75 * k, (x + j + .07) * k, 1.14 * k), fill=INK) for j in (.03, .46)]; shade(im, (x * k, 0, (x + .6) * k, .7 * k), c, lambda m, x=x: m.rounded_rectangle(((x + .02) * k, .08 * k, (x + .54) * k, .62 * k), 18, fill=255)); shade(im, (x * k, .5 * k, (x + .62) * k, .9 * k), c, lambda m, x=x: m.rounded_rectangle((x * k, .6 * k, (x + .57) * k, .82 * k), 12, fill=255), .7, 1.3); d = ImageDraw.Draw(im)

    @thing(1.0, 1.5)
    def shopsign(im, d, k, what="towel"):  # a board by a door that shows what's inside
        for x in (.2, .74): d.rectangle((x * k, .9 * k, (x + .07) * k, 1.45 * k), fill=INK)
        shade(im, (0, 0, k, 1.1 * k), (206, 168, 112), lambda m: m.rounded_rectangle((.06 * k, .1 * k, .94 * k, .98 * k), 30, fill=255)); q = ImageDraw.Draw(im); dark = (58, 44, 38)
        if what == "anvil": q.polygon([(.16 * k, .36 * k), (.8 * k, .36 * k), (.8 * k, .5 * k), (.6 * k, .58 * k), (.6 * k, .7 * k), (.72 * k, .82 * k), (.28 * k, .82 * k), (.4 * k, .7 * k), (.4 * k, .58 * k), (.3 * k, .5 * k)], fill=dark)
        elif what == "shield": q.ellipse((.2 * k, .24 * k, .8 * k, .84 * k), fill=(168, 58, 44), outline=dark, width=10); q.line((.5 * k, .24 * k, .5 * k, .84 * k), fill=(236, 214, 150), width=16); q.line((.2 * k, .54 * k, .8 * k, .54 * k), fill=(236, 214, 150), width=16); q.ellipse((.41 * k, .45 * k, .59 * k, .63 * k), fill=dark)
        elif what == "bun": q.pieslice((.18 * k, .28 * k, .82 * k, 1.1 * k), 180, 360, fill=(214, 140, 66), outline=dark, width=8); [q.line((x * k, .42 * k, (x + .06) * k, .56 * k), fill=(250, 226, 170), width=9) for x in (.36, .47, .58)]
        elif what == "game": [q.rectangle(((.2 + i * .15) * k, (.26 + j * .15) * k, (.35 + i * .15) * k, (.41 + j * .15) * k), fill=(dark if (i + j) % 2 else (240, 224, 186))) for i in range(4) for j in range(4)]
        else: q.ellipse((.18 * k, .52 * k, .82 * k, .84 * k), fill=(72, 160, 190), outline=dark, width=8); [q.arc(((x - .06) * k, .2 * k, (x + .08) * k, .5 * k), 90, 270, fill=(120, 150, 160), width=11) for x in (.36, .52, .68)]

    @thing(1.3, 1.8)
    def signpost(im, d, k, _="1"):
        shade(im, (.55 * k, .1 * k, .75 * k, 1.75 * k), (128, 88, 52), lambda m: m.rectangle((.58 * k, .14 * k, .72 * k, 1.72 * k), fill=255))
        for y, f in ((.24, 1), (.68, -1)):
            p = [(.12, y), (1.0, y), (1.22, y + .17), (1.0, y + .34), (.12, y + .34)]; p = p if f > 0 else [(1.3 - x, yy) for x, yy in p]
            shade(im, (0, y * k - 8, 1.3 * k, (y + .36) * k), (176, 126, 74), lambda m, p=p: m.polygon([(x * k, yy * k) for x, yy in p], fill=255)); q = ImageDraw.Draw(im); [q.line(((.3 + i * .16) * k, (y + .17) * k, (.4 + i * .16) * k, (y + .17) * k), fill=(74, 46, 28), width=10) for i in range(4)]

    @thing(1.6, 1.2)
    def crystals(im, d, k, col="8a6ac0"):
        c = rgbof(col)
        for x, h, w in ((.3, .6, .13), (.55, 1.0, .17), (.85, .75, .15), (1.1, .95, .14), (1.32, .5, .12)):
            t = (x - .8) * .35; p = [((x - w) * k, 1.12 * k), ((x - w + t) * k, (1.12 - h * .75) * k), ((x + t) * k, (1.12 - h) * k), ((x + w + t) * k, (1.12 - h * .7) * k), ((x + w) * k, 1.12 * k)]
            shade(im, (0, 0, 1.6 * k, 1.2 * k), c, lambda m, p=p: m.polygon(p, fill=255), .6, 1.35, 3); ImageDraw.Draw(im).polygon([p[0], p[1], p[2], (x * k, 1.12 * k)], fill=tuple(min(255, int(v * 1.35)) for v in c))

    @thing(5.2, 7.4)
    def geyser(im, d, k, _="1"):  # Old Grumbler, going off
        r = np.random.default_rng(12); lay = Image.new("RGBA", im.size, (236, 246, 250, 0)); q = ImageDraw.Draw(lay)
        for i in range(260): t = r.uniform(0, 1) ** .8; y, s = 6.3 - t * 5.4, .16 + t * .95; x = 3.2 + r.normal(0, .42) * s; z = r.uniform(.12, .34) * (.6 + t * 1.1); v = int(r.uniform(214, 255)); q.ellipse(((x - z) * k, (y - z) * k, (x + z) * k, (y + z) * k), fill=(v, min(255, v + 6), 255, 120))
        im.alpha_composite(lay.filter(ImageFilter.GaussianBlur(k * .05))); core = Image.new('RGBA', im.size, (255, 255, 255, 0)); ImageDraw.Draw(core).polygon([(2.98 * k, 6.4 * k), (3.0 * k, 2.2 * k), (3.2 * k, .9 * k), (3.4 * k, 2.2 * k), (3.42 * k, 6.4 * k)], fill=(255, 255, 255, 235)); im.alpha_composite(core.filter(ImageFilter.GaussianBlur(k * .1))); q = ImageDraw.Draw(im)
        for i in range(90): a = r.uniform(-1.2, 1.2); t = r.uniform(.2, 1); x, y, z = 3.2 + a * t * 1.5, 1.2 + abs(a) * t * 2.4 + r.uniform(0, 1.6), r.uniform(.03, .08); q.ellipse(((x - z) * k, (y - z * 1.5) * k, (x + z) * k, (y + z * 1.5) * k), fill=(190, 226, 240, 235))


def looks(C):
    """Things to look at that aren't anybody: hot pools, the long fire, the pen."""
    n = C.G["n"]; C.G["looks"].extend([
        {"map": SR, "tile": "boiler", "do": [n("A hot pool, as blue as a marble, with steam curling off it. Lee holds a hand over it, high up. Whoa. You don't touch one of these. Not even with a toe.")]},
        {"map": SR, "tile": "water", "do": [n("The rift. The water is so clear and so cold that Lee can see every stone at the bottom, a long, long way down.")]},
        {"map": AF, "tile": "campfire", "do": [n("The fire crackles. It smells of peat, and somebody's toast.")]},
        {"map": AF, "tile": "hay", "do": [n("Hay, cut in summer, for the sheep to eat in winter. It still smells of sunshine.")]}])


def quests(C):
    # ---- the geyser that couldn't tell the time: collect clues, spot the pattern; Una joins ----
    C.recruit("una", "Una", "Geyser-watcher", "back", ["r.steam", "r.orders"], "scout", "eg-una", ("scholar", ["wits"], ["grit"]))
    C.person("una", SR, 39, 6, "eg-una", "Una the geyser-watcher", ["Deep down, the water gets hotter than boiling. But it CAN'T boil, because all the water on top is squashing it.", "Then a bit gets out, there's less squash, and it all boils at once. WHOOSH! That's a geyser."])
    up = "eg.up"; sett, run, iff = (C.G[k] for k in ("sett", "run", "iff"))
    C.G["S"]["egWhoosh"] = [sett(**{up: True, "view.up": 4}), {"sfx": "whoosh"}, *C.lines(None, ["*WHOOOOOOOOSH!"]), sett(**{up: False, "view.up": 0})]
    C.thing("spout", SR, 36, 3, "Old Grumbler, going off", ["*WHOOSH!"], "eg-spout", {"flag": up})
    C.thing("chairs", SR, 34, 4, "A row of chairs", ["*Somebody has put out a row of chairs. One of them has a goat's hoofprints on it.", C.G["choose"]("Sit down and wait for Old Grumbler?", C.G["opt"]("Wait... wait... NOW!", [run("egWhoosh"), *C.lines(None, ["*Everybody claps. Charlee is wet again."])]), C.G["opt"]("Not now", []))], when={"flag": "quest.eggeyser.end"})
    C.quest("eggeyser", "The geyser that couldn't tell the time", "una", ["Shh. That's Old Grumbler. He's a geyser. He goes off, WHOOSH, higher than a house!", "Everybody says he does it whenever he likes. I don't think so. I think he's got a PATTERN. But I fell asleep, and I missed him. Three times.", "Other people must have noticed. Will you ask them what time it was?"],
        [dict(todo="Ask who heard Old Grumbler today: Leif at the washing pool (Steamrift), Thora at the sheepfold, and Big Helga in the forge (Ashfell).", parts=[
            dict(who="washer", talk=["Old Grumbler? I'll say! He went off at ONE o'clock. I jumped so high, I landed in my own washing."]),
            dict(who="shep", talk=["He went at HALF PAST TWO. I know, because Biscuit looked round. Biscuit never looks round.", "*Biscuit does not look round."]),
            dict(who="smith", talk=["FOUR o'clock. My hammer was up in the air, and the whole floor went BRRRR. I hit the bucket. It was a good bucket."])]),
         dict(todo="Tell Una the three times: one o'clock, half past two, four o'clock.", who="una", talk=["One o'clock. Half past two. Four o'clock. Hang on. Hang ON.", "*She writes them in the steam on a window. She counts on her fingers. She borrows some of Lee's."],
              ask=("\"One o'clock, half past two, four o'clock. So when's the next one?\"", "Half past five", ["Five o'clock", "Whenever he likes"], ["Half past five! It's an hour and a half, EVERY time!", "L:That's in one minute.", "...THAT'S IN ONE MINUTE! Go and look! Not too close!"], "Hmm. How long from one till half past two? And from half past two till four? Is it the same? Then add that on again.")),
         dict(todo="Quick! Go and watch Old Grumbler, by the big pool on the terrace.", at=(SR, 37, 4), look="glint", name="Old Grumbler", talk=["*The pool goes very flat, and very quiet.", "*It goes down a bit, like a breath in.", "*Glup.", {"set": {"eg.up": True, "view.up": 4}}, "*WHOOOOOOOOOSH! A great white tower of steam and water goes up, and up, and up, and stands there roaring.", "L:HALF PAST FIVE! HE'S ON TIME!", C.G["iff"]({"eq": {"light": "day"}}, C.lines(None, ["*The sun shines through it, and there's a rainbow, right over the town."]), C.lines(None, ["*It's so tall that it seems to be holding up the sky."])), {"sfx": "burp"}, {"set": {"eg.up": False, "view.up": 0}}, "*Then it all comes down again. Quite a lot of it comes down on Charlee."])],
        ["He's not grumpy at all. He's PUNCTUAL!", "*She laughs so much that she has to sit down.", "Nobody ever asked him. They just said he couldn't be guessed. Here, have my old watch. I've got a better clock now. It's forty metres tall."], [70, "gl-steamwatch"],
        ["Next one in an hour and a half. EVERYONE'S coming."], yes="I'll ask them", recruit="una",
        join="You've got a sea with tides, up at your lighthouse? They come and go, with a PATTERN? Let me get my boots.", join_later=["If you ever live somewhere with something big to watch, tell me. I'm very good at watching. I'm better at it when I'm awake."])

    # ---- the longest game in the world: the two old spring-keepers, one from each clan (docs/story-thread.md) ----
    C.person("runa2", "in:ylva", 3, 2, "eg-runa", "Granny Runa", ["Four minutes! It's four minutes' walk! I've got SOUP that takes longer.", "She cheats, you know. I've missed it so much."], when={"flag": "quest.eggame.4"})
    C.quest("eggame", "The longest game in the world", "ylva", ["See this board? The king sits in the middle. He has to get to the edge, and everyone else has to stop him. People have played it since there were longships.",
        "I'm playing against my friend Runa. We were the spring-keepers, once, she and I. One from each clan. It takes two to turn the great tap, one on each side.", "Then we had a row. She said I'd moved twice. I said she'd EATEN a piece. We both went home cross. That was forty years ago.",
        sw(C, "ylva", ["We still send our moves. But we've never once visited. Neither of us likes to go first."], ["We still send our moves. But neither of us likes to go first. And now the clans aren't speaking, either."]), "The boy who takes them has hurt his toe. Would you take her my move? Tell her: \"Your king is in trouble, you old turnip.\""],
        [dict(todo="Take Ylva's move to Granny Runa. She lives in Steamrift, by the west gate. (The lava tube is the fun way.)", who="runa", talk=["She called me an old TURNIP? Oh, that's lovely. She's in a good mood.", "*She moves a piece on a board just like Ylva's. Then she frowns.", "Now, my king wants to get out. You've got young eyes. What can you see?", "*Lee looks. To the north there are two black stones. To the east, three. To the south there's one, hiding behind a mug. To the west there's only a biscuit crumb."],
              ask=("Which way should the king go?", "West, past the crumb", ["North, he can squeeze through", "South, behind the mug"], ["West! He's out! He's at the edge! I've... I've WON.", "*She looks at the board for a long time. She doesn't look very happy about it.", "Forty years. And I can't even see her face.", "L:You could. It's four minutes' walk.", "...Is that all it is? I'd need my good shawl. It's on the washing line, by the mud pots."], "*There's a stone in the way there, dear. Even I can see that, and I've got my eyes shut.")),
         dict(todo="Fetch Runa's good shawl from the washing line by the mud pots (Steamrift, in the hollow right at the bottom).", at=(SR, 35, 32), look="glint", name="A good shawl", talk=["*It's blue, with a black border. Blue for Steamrift. Black for Ashfell. Somebody knitted it a long time ago, and somebody has looked after it ever since."]),
         dict(todo="Take the shawl back to Granny Runa.", who="runa", talk=["She made me this, you know. The winter we were nine. I never told anyone who it was from.", "*She puts it on. She stands up very straight.", "Right. I'm off. Don't help me. I know where I'm going. I've known for forty years."])],
        ["*Granny Runa is sitting in Ylva's thinking chair. Ylva is letting her. They are holding hands, and shouting.", "She WON! After forty years! Look at her smug face! Oh, I've missed that face.", "L:So the game's over?", "Over? Don't be silly. Best of three.",
         sw(C, "ylva", ["And tomorrow we're going up to that tap, the two of us, to show those chiefs how it's done. Both hands on the wheel. And you say \"after you\"."], ["And if those chiefs ever stop shouting, we'll show them how to turn that tap. Both hands on the wheel. And you say \"after you\"."]),
         "Here. This is the king. He's had a long walk, and he deserves a rest. You look after him.", "You live by a big lamp, don't you? If you ever light it for us, we'll come. Both of us. We'll argue the whole way.", C.G["sett"](**{"emberglen.done": True})], [60, "gl-tafl"],
        ["We're on game two. I should think it'll be done in about forty years.", "Best thing you ever carried, that move."], yes="I'll take it to her")
    # who sends Lee: both chiefs, once they have to share (they stand in rifts.py, and run this after their own line)
    G = C.G; say, iff = G["say"], G["iff"]
    G["S"]["egSent"] = [iff({"flag": "emberglen.done"}, [
        say("grimma", "Ylva and Runa come up every morning now. They turn the tap together, and they tell us both off."), say("bolli", "It's never run better. We've got one pan of buns between two clans. Well. Between Grimma, mostly.")], [
        iff({"flag": "eg.sent"}, [G["n"]("Both chiefs look at their boots. \"Ylva,\" they say. \"Upper row, in Ashfell. Take a cushion.\"")], [G["sett"](**{"eg.sent": True}),
        say("grimma", "The spring belongs to both clans now. So every morning we meet at the tap. And every morning, nobody knows who turns it."), say("bolli", "There used to be two keepers, one from each side. Ylva, over in Ashfell. Runa, over in Steamrift. Then they had a row about a board game, and went home, and nobody's done it properly since."),
        say(G["LEE"], "And nobody ever went to ask them?"), say("grimma", "...It's been forty years. It's a bit embarrassing."), say("bolli", "They might talk to you, though. Start with Ylva. Upper row, in Ashfell. Take a cushion. She talks.")])])]


# how the old town's painting is joined to the new districts: <venv>/python tools/godlee/cities.py join emberglen
JOIN = [dict(mid=EM, ways=[(-3, 11.05, 5.6, 11.95), (30.05, 11.5, 30.95, 15.9), (30.05, 15.05, 37, 15.95)], src=(8, 11.1, 12.5, 11.9),
             things=[("made/lantern", 1.4, 10.9, 1), ("made/lantern", 31.3, 13.9, 1), ("made/lavafield", 25.5, 5.0, 6), ("made/lavavent", 24.8, 4.0, 1.4), ("made/signpost", 1.5, 13.0, 1.2), ("made/signpost", 30.9, 15.0, 1.2)])]


def guide(C):
    """While Lee looks round the districts, the story's next step and the needle point back to the old valley's gate."""
    O, goals = C.G["objectives"], C.G["goals"]
    for m, gate, side in ((AF, [46, 16], "east"), (SR, [0, 15], "west"), (TU, [1, 8], "")):
        for st in ("g50", "g51", "g52", "g53", "g54", "g55"):
            goals.setdefault(st, {})[m] = gate; O[f"{st}@{m}"] = f"The story goes on back in the old valley. Take the {side} gate." if m != TU else "The story goes on back in the old valley."
    for r in C.rooms.values():
        for st in ("g50", "g51", "g52", "g53", "g54", "g55"): O[f"{st}@{r[0]}"] = "The story goes on back in the old valley."
