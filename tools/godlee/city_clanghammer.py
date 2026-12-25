"""Clanghammer, the cliff mill town (Part 3, g34 on): the Hammer Yards on the edge of the gorge, Pipe Alley and the Steam
Market in a cleft of the rock, the Cliff Terraces stacked up the gorge wall, and the Old Workings underneath it all.
Drawn and wired by cities.py; its own drawings (forges, cranes, pipes, wheels, the Big Kettle) are at the bottom, in art()."""


CH, LW = "gl-clanghammer", "gl-lowerworks"
YD, MK, TR, OD = "gl-ch-yards", "gl-ch-market", "gl-ch-terraces", "gl-ch-old"
MILL, BRICK, HALL, BARN, FARM = "clanghammer/millhouse", "clanghammer/brickhouse", "clanghammer/enginehall", "greyford/barn", "greyford/farmhouse"
KEEP, STONE, TOWER, TOWER2, LOFT, SALT, WATER = "lighthouse/keeper_cottage", "gloam/house", "gloam/tower_a", "gloam/tower_b", "puddlebrook/netloft", "puddlebrook/salthut", "puddlebrook/watermill"
DOOR = {MILL: .33, BRICK: .69, HALL: .70, BARN: .66, FARM: .60, KEEP: .55, STONE: .54, TOWER: .31, TOWER2: .29, LOFT: .57, SALT: .37, WATER: .70, "made/kettle": .457}
COAL, POTS, TEA, BASKET = "clanghammer/stall_coal", "clanghammer/stall_pots", "cloudspire/cut_teastall", "cloudspire/cut_basketstall"

FOLK = {k.replace("_", "-"): v for k, v in dict(
    ch_smith=dict(of="rc-snooze", hue=200, skin=130), ch_forger=dict(of="rc-pike", hue=-30, light=.8), ch_carter=dict(of="rc-clem", hue=190), ch_carter2=dict(of="rc-tock", hue=170, light=.85), ch_cook=dict(of="baker", hue=200),
    ch_rigger=dict(of="wren", hue=-70, light=1.05), ch_maud=dict(of="rc-founder", hue=170, light=1.1), ch_miller=dict(of="hettymum", hue=-60, battle=True), ch_patterns=dict(of="rc-oona", hue=190), ch_gateman=dict(of="riveter", hue=150, light=.9), ch_sweep=dict(of="rc-yangchen", hue=230, light=.6),
    ch_tea=dict(of="hettymum", hue=150), ch_baker=dict(of="rc-bramble", hue=20), ch_clock=dict(of="rc-lhamo", hue=190), ch_clockgirl=dict(of="hetty", hue=170, skin=250), ch_bath=dict(of="bolli", hue=170), ch_organ=dict(of="bertram", hue=170, light=1.05),
    ch_shopper=dict(of="rc-peg", hue=140), ch_nut=dict(of="fisher", hue=170), ch_twin1=dict(of="kid", hue=290, head=.42), ch_twin2=dict(of="kid", hue=200, head=.42, h=1.05), ch_plumber=dict(of="rc-moss", hue=170, head=.27, skin=228), ch_gran=dict(of="rc-hesketh", hue=-60),
    ch_wash=dict(of="rc-sigga", hue=180), ch_teacher=dict(of="doldrum", hue=200), ch_boy=dict(of="rc-bjarki", hue=150, h=1.35), ch_girl=dict(of="rc-beachkid", hue=110, h=1.2), ch_inn=dict(of="rc-crumb", hue=110), ch_pigeon=dict(of="rc-kaveh", hue=-60, light=1.1), ch_gran2=dict(of="oyun", hue=130), ch_liftman=dict(of="rc-clem", hue=80, light=.9),
    ch_wick=dict(of="rc-fenwick", tint="4c78a8", hue=150, head=.30, skin=215, battle=True), ch_hob=dict(of="rc-gale", hue=100, light=1.05, battle=True), ch_curator=dict(of="tansy", hue=60, tint="b89a6a"), ch_miner=dict(of="rc-yangchen", hue=100), ch_mush=dict(of="rc-saran", hue=0, tint="8a9a62", head=.36), ch_dot=dict(of="rc-flick", hue=230, h=1.35), ch_digger=dict(of="rc-pike", hue=170, light=.8, head=.26),
    ch_hen=dict(made="hen", h=.72), ch_nest=dict(made="nest", h=1.15), ch_chick=dict(made="chick", h=.42), ch_trolley=dict(made="trolley", h=1.25), ch_chest=dict(made="chest", h=.95)).items()}


def build(C):
    C.place("clanghammer", "Clanghammer", land="clanghammer", region="clang", cold=["We heard. We've nothing to say to you.", "The hammers stopped for a whole minute when the news came. Go away, please.", "You ate at our table.", "We mend things here. You break them."])
    # things sold or found only here
    C.item("pasty", name="Yard pasty", heal=.4, text="A meal with a pie round it. The thick crust is a handle, for people with sooty fingers.")
    C.item("gingerbrew", name="Hot ginger brew", heal=.3, text="It fizzes, it steams, and it goes right up your nose.")
    C.charm("gl-pulley", slot="charm", name="Little brass pulley", mods={"might": 2}, note="A wheel with a groove for a rope. With two of them you can lift something twice as heavy as you could on your own.")
    C.charm("gl-tick", slot="charm", name="Clock with one hand", mods={"finesse": 2}, note="It only shows the hours. The clockmaker says that's quite enough to worry about.")
    C.charm("gl-minerlamp", slot="charm", name="Miner's lamp", mods={"nerve": 2}, note="Fine wire mesh all round the flame. The metal soaks up the heat, so the flame can't get out.")
    C.charm("gl-hotbrick", slot="charm", name="Pocket brick", mods={"grit": 2}, note="Leave it by the forge all day and it keeps your hands warm all night. Brick lets its heat go slowly.")
    C.hat("ch-scuttle", "A very small coal scuttle", "Clanghammer, the Hammer Yards, behind the coal")
    C.hat("ch-funnel", "A copper funnel with a chin strap", "Clanghammer, Pipe Alley, at the end of a dead end")
    C.hat("ch-hardhat", "A hard hat made for a hen", "Clanghammer, eleven lunches")
    yards(C); market(C); terraces(C); old(C)
    ways(C); lowerworks(C); quests(C); signs(C); thread(C); square(C)


# what people have seen of the grey ships, as the story goes on (docs/story-thread.md). Never more than Lee himself knows by then.
MOVES = [("g34", "g34"), ("g35", "g71"), ("g72", "g84"), ("g85", "g107"), ("g108", "g110")]
def news(C, who, *said):
    """Puts this person's news before whatever else they say: one set of lines for each of MOVES (g34 split by whether the engine runs: the first set is before, the second after)."""
    a = next(a for a in C.actors if a["id"] == f"clanghammer-{who}"); iff = C.G["iff"]; out = []
    for (lo, hi), lines in reversed(list(zip(MOVES, said))): out = [iff({"stage": [f"g{i}" for i in range(int(lo[1:]), int(hi[1:]) + 1)]}, C.lines(a["id"], lines), out)]
    a["talk"] = [iff({"flag": "kd.broken.clanghammer"}, a["talk"], [iff({"stage": "g34", "flag": "glEngine"}, C.lines(a["id"], said[1]), out), *a["talk"]])]


def thread(C):
    """Clanghammer's part of the story's thread: the valve nobody came back to open, the grey ships, and a promise. Snooze sends Lee (part3.py, snoozeTalk)."""
    C.errand("chcold", "Forewoman Snooze", "The old lighthouse", ["Find out why the Old Workings are still cold. (Clanghammer: the gap in the rocks on the right, the Hammer Yards, then the stair at the bottom.)"])
    iff, sett, toast = (C.G[k] for k in ("iff", "sett", "toast")); L = lambda *t: C.lines(None, list(t))
    C.maps[OD].prop("made/valve", 24.7, 7, 1.6, solid=1)
    C.thing("valve", OD, 25, 7, "A great red valve", [iff({"flag": "ch.warm"}, L("*The pipe is warm. Somebody has knitted it a little hat."), [iff({"flag": "glEngine"},
        L("*A pipe as fat as a barrel, stone cold, and a red wheel with a label. HEAT, FOR DOWN HERE. SHUT WHEN THE ENGINE STOPS. OPEN WHEN IT STARTS.", "*It's shut. There are a lot of small footprints in the dust in front of it. People have come to look at it, and gone away again.", "L:They waited. Somebody should have come back down.", "*Lee takes hold of the wheel. Charlee takes hold of Lee. They pull.", "*Creak. Creak. CLUNK. And then, a long way off, a gurgle. It gets nearer. The pipe shivers, and ticks, and begins to be warm.", "*All down Lantern Street, doors open. Nobody says much. They just put their hands on the pipe, one after another, and leave them there.")
        + [sett(**{"ch.warm": True, "quest.chcold.2": True}), toast("The Old Workings are warm again. Snooze will want to know.")],
        L("*A pipe as fat as a barrel, stone cold, and a red wheel with a label. HEAT, FOR DOWN HERE. OPEN WHEN THE ENGINE STARTS.", "*There's no point yet. The great engine isn't running."))])])
    C.maps[OD].swap("ch.warm", 14, 13.2, 6.2, after="made/lanterns"); C.maps[OD].swap("ch.warm", 23.6, 7, 1.1, after="made/vent")
    for who, cold in (("miner", ["*She's wearing three coats, and somebody else's hat.", "It's been cold down here since the engine stopped. We don't know why it did. We thought perhaps we'd done something.", "L:You didn't do anything. The grey ships jammed it.", "...Oh. Nobody said. Thank you for saying."]),
                      ("lampgirl", ["The lamps are the warmest thing down here, just now. I polish them slowly.", "The heat used to come in by that big red valve near the stair. It says to open it when the engine starts. But nobody's ever come to tell us it has."])):
        a = next(a for a in C.actors if a["id"] == f"clanghammer-{who}"); a["talk"] = [iff({"not": ["ch.warm", "kd.broken.clanghammer"]}, C.lines(a["id"], cold), a["talk"])]
    news(C, "gate", ["Grey ships, yesterday! I counted them in. Nobody asked me to. I just thought somebody ought to know how many."],
         ["No grey ships today. I still count. None. None. None. It's my favourite number."],
         ["They went over us in the night, high up, no lights, and they never even slowed down. I rang the bell till my arm hurt. But you can't ring a bell as far as a lighthouse."],
         ["Not one ship for days. The whole sky's gone quiet. I don't like it. When a hammer goes quiet, it's on its way down."],
         ["A grey ship came in this morning, and I nearly rang the bell. Then somebody leaned out and asked, very politely, if we could paint it. They wanted yellow."])
    news(C, "telescope", ["See that scrape on the far wall? That's where a grey ship leaned, yesterday. That rock took millions of years to get like that. It didn't even say sorry."],
         ["The swallows went when the ships came. I put crumbs out every morning, in case. Look! Two of them are back."],
         ["The swallows all flew off again last night, every one. They know before we do."],
         ["There's a line of grey along the bottom of the sky, out east. It's been there a week. It isn't weather."],
         ["The grey line's gone. I looked for it all morning, and I couldn't find where it used to be. And there are so many swallows, I've run out of crumbs."])
    news(C, "digger", ["We heard them drilling, yesterday, right through the rock. It hurt your teeth. Then the engine stopped, and so did everything."],
         ["They were after the hot spring, those ships. There's a hole in my ceiling. I've put a bucket under it, and a chair, so we can look up at the sky. It's quite nice, really."],
         ["The rock's been humming again. Very far off. They've not come for us. They've gone for somebody else, and I don't feel as pleased as I thought I would."],
         ["Half the town's got a bag packed by the door. Nobody's asked us to go anywhere. We just thought we'd like to be ready."],
         ["I took the bucket away from under that hole today. We're going to put a window in."])


def square(C):
    """The old top town, which has always had a square and never had anybody in it: cold and worried until Lee mends the engine, and then having the time of its life."""
    iff = C.G["iff"]; P = C.person
    def two(id, x, y, look, name, before, after, **kw): P(id, CH, x, y, look, name, [iff({"flag": "glEngine"}, C.lines(f"clanghammer-{id}", after), C.lines(f"clanghammer-{id}", before))], **kw)
    two("buns", 12, 13, "ch-cook", "Mrs Batch, who sells hot buns", ["Cold buns! Lovely cold buns! ...No, it's not the same, is it?", "I bake them on the engine's own pipes. No engine, no heat. I've been sitting on this one to warm it up."],
        ["HOT BUNS! Hot off the pipe! Listen to me, I'm shouting it! I haven't been able to shout it all day!", "*She gives one to Lee, one to Charlee, and one, after thinking about it, to the engine."])
    two("boomer", 20, 13, "ch-twin1", "Hattie, who is being the engine", ["We're being the engine, so nobody forgets how it goes. I'm BOOM.", "*She looks at the hall. She does it again, a bit more quietly."], ["BOOM! *She jumps.* It's louder than me now! It's SO much louder than me!", "I'm not even cross!"], warm=True)
    two("hisser", 21, 13, "ch-boy", "Otis, who is also being the engine", ["I'm hiss. It's harder than it looks. You have to come in at exactly the right time.", "*Hiss."], ["Hisssssss! It's doing it WITH me! Did you hear? It came in exactly when I did!"], warm=True)
    two("oldhand", 11, 9, "ch-pigeon", "Old Gudgeon, sixty years a stoker", ["Forty years I shovelled for her, and twenty more I've sat here to listen. I set my heart by that engine.", "*He puts his hand flat on the wall of the hall, and waits, and takes it away again."],
        ["*He's leaning back against the warm wall of the hall, and his eyes shut. His foot is going. Boom, hiss. Boom, hiss.", "Don't tell me who mended her. I could hear it was somebody kind. They didn't force the valve."])
    two("knitter", 22, 19, "ch-gran", "Mrs Purl, who is knitting something enormous", ["It's a blanket. For the engine. I know it's silly. But she's cold, and I had the wool."], ["She doesn't need a blanket now, does she? So I've cut a hole in it, and it's a jumper for the gate.", "It'll need sleeves. Everybody says it won't. But it will."])


def signs(C):
    """A signpost at every gate, and the needle that leads back to the story."""
    C.toward(CH, [0, 11], {YD: [0, 8], MK: [23, 0], TR: [47, 12], OD: [23, 0], LW: [15, 0]})
    C.maps[YD].sign(3, 10, ["*LEFT, THE WAY YOU CAME IN: Clanghammer town, and the Great Engine.", "*STRAIGHT ON: the big hammer, then the cranes. DOWN THE MIDDLE ROAD, then the stair at the bottom: the Old Workings.", "*A smaller sign, nailed on crooked: PLEASE STOP ASKING THE HEN."])
    C.maps[MK].sign(26, 4, ["*UP THE STAIR: Clanghammer town, and the Great Engine.", "*LEFT: Pipe Alley, the Warm Pools, and the long stair up to the Cliff Terraces. RIGHT, past the Big Kettle: the canal and the Lower Works.", "*Somebody has added: TEA IN EVERY DIRECTION."])
    C.maps[TR].sign(43, 11, ["*RIGHT, through the gap in the rocks: Clanghammer town, and the Great Engine.", "*DOWN AND DOWN AND DOWN, bottom left: the long stair to the Steam Market.", "*Somebody has added: AND THEN UP AND UP AND UP."])
    C.maps[OD].sign(25, 4, ["*UP THE STAIR: the Hammer Yards. After that, left, for Clanghammer town and the Great Engine.", "*LEFT, along the river: the Lower Works. RIGHT: the water wheels. DOWN: Old Bess."])


def ways(C):
    """The gates from the old town. Top town: tunnels in its east and west walls, below the road, a stair in its south wall. Lower Works: both ends of the canal,
    and a stone walk over the lock gate, so both banks can be walked."""
    C.patch(CH, {**{(x, y): "cobble" for x in (1, 30) for y in (14, 15)}, **{(x, y): "exit" for x in (0, 31) for y in (14, 15)},
                 (9, 20): "steps", (10, 20): "steps", (9, 21): "exit", (10, 21): "exit", **{(x, y): "rock" for x in (0, 1, 2, 3, 28, 29, 30, 31) for y in (5, 6) if (x, y) != (28, 6)}})  # two old ways out that led nowhere, over painted rock
    for y in (14, 15): C.way(CH, 31, y, YD, 1, y - 6, "right"); C.way(CH, 0, y, TR, 46, y - 2, "left")
    C.way(CH, 9, 21, MK, 23, 2); C.way(CH, 10, 21, MK, 24, 2)
    C.patch(LW, {(0, 9): "exit", (31, 17): "exit", (15, 13): "water", **{(12, y): "steps" for y in range(12, 16)}}); C.way(LW, 0, 9, MK, 46, 19, "left"); C.way(LW, 31, 17, OD, 1, 25, "right")
    C.thing("sign", CH, 18, 19, "A signpost", ["*THE GREAT ENGINE: straight up. You can't miss it. It's the size of a hill.", "*HAMMER YARDS: the gap in the rocks on the right, below the pass road. CLIFF TERRACES: the gap in the rocks on the left, below the boat landing.", "*STEAM MARKET: the little stair, bottom left. LOWER WORKS: the big stair.", "*Under that, in very small letters: LOST? ASK SOMEBODY SOOTY."])


def lowerworks(C):
    """The old Lower Works, dressed like the rest of the city: Big Ada's foundry, the lock with a barge in it, and the great screw. Its own people and doors stay put."""
    C.dress(LW, [("clanghammer/boiler", 5.4, 6, 3.6), (BRICK + "|wall=d8b8a0", 3.6, 8, 4.2), (MILL + "|wall=cfc0b4,hue=-10", 7.7, 8, 3.2), ("made/chimney", 9.6, 5, 1.5),
                 (BRICK + "|hue=-12,wall=e6dcd0,flip=1", 20.8, 5, 4.4), ("made/screw", 24.9, 11, 3.2), ("made/workbench", 23, 9, 2.8), ("made/lockgate", 18.8, 15, 1.4), ("made/barge", 13.5, 14, 4),
                 ("made/heap:coal", 1, 4, 2, 2), ("made/cart:hot", 12, 5, 1.8, 2), ("made/ingots", 11, 7, 1.3, 1), ("made/anvil", 9, 10, 1.2), ("made/heap:sand", 28, 4, 2.2, 2), ("made/pipewall", 28, 7, 2.2, 2),
                 ("made/cogs", 20, 8, 2.2, 2), ("made/barrels", 21, 17, 1.8, 2), ("made/crates", 5, 18, 2, 2), ("made/heap:ore", 9, 18, 2.6, 2), ("made/cart:scrap", 24, 18, 1.8, 2), ("made/crates", 27.6, 17, 1.4),
                 *[(k, x - dx, y + dy, w, *n) for x, y in ((2, 9), (13, 8), (18, 8), (29, 9), (8, 16), (18, 17), (26, 16)) for k, w, dx, dy, n in (("made/pool", 5, 2, 1.4, ("flat",)), ("made/steamlamp", 1, 0, 0, (1,)))]],
            cover=[(3, 3, 10, 8), (21, 3, 24, 5), (26, 3, 26, 11), (19, 12, 19, 15), (8, 10, 9, 10), (28, 17, 28, 17), (24, 9, 24, 9)],
            grade={"cobble": ((150, 140, 134), .6, .92), "path": ((176, 144, 112), .5, .85), "rock": ((112, 98, 92), .55, .82), "water": ((60, 140, 160), .5, .9)}, rise=1.7, drop="cliff", sky=False)
    P = C.person
    P("bargee", LW, 21, 10, "ch-carter2", "Skipper Bram, waiting for the lock", ["That's my barge, the Slow Doris. Twenty tonnes of coal, and one horse can pull her. Water holds her up, so there's nothing to lift. You just have to get her going.", "L:How do you stop her?", "You start stopping her yesterday."])
    P("duckgirl", LW, 6, 16, "ch-twin1", "Tib, who is counting ducks", ["There were six ducks. Then there were five ducks. Then one popped up behind me and said QUACK.", "Now there are six ducks and I need new socks."], warm=True)


def H(m): return lambda p, *a, **k: m.house(p, *a, door=DOOR[p.split("|")[0]], **k)
def lamps(m, *at, warm=True):
    for x, y in at:
        if warm: m.flat("made/pool", x - 2, y + 1.4, 5)
        m.prop("made/steamlamp", x, y, 1)
def vent(m, x, y): m.prop("made/vent", x, y, 1.1, solid=1); m.put(x, y, "O")  # a boiler tile: the game lets real steam off it
def forge(m, x, y): m.prop("made/forge", x, y, 3, deep=2); m.put(x + 1, y, "F")  # a fire tile: real sparks fly up from it
def rail(m, x0, y0, x1, y1):
    if y0 == y1: [m.flat("made/railh", x, y0, min(4, x1 + 1 - x)) if x1 + 1 - x >= 4 else m.flat("made/railh", x1 - 3, y0, 4) for x in range(x0, x1 + 1, 4)]
    else: [m.flat("made/railv", x0, min(y + 3, y1), 1) for y in range(y0, y1 + 1, 4)]


ROCKY = dict(fill="rock", drop="cliff", rise=1.7, music="caves")


def yards(C):
    m = C.district(YD, "The Hammer Yards", start=(2, 8), grade={"cobble": ((150, 140, 136), .6, .98), "path": ((176, 144, 112), .5, .85), "rock": ((112, 98, 92), .55, .82), "cliff": ((138, 126, 118), .7, .85), "water": ((60, 140, 160), .5, .9)}, river=[(43, -4), (43, 2), (46.5, 7), (49, 14), (47.5, 21), (45.5, 26), (40, 31.5), (36.5, 34), (37, 38)], **ROCKY)
    # the gorge, down the east side and round the corner
    m.rect(40, 0, 47, 33, "c"); m.rect(34, 29, 47, 33, "c"); m.rect(36, 0, 47, 4, "c")
    m.land(1, 3, 15, 12, ":", 1, 3); m.land(14, 3, 36, 20, ":", 1, 5); m.land(33, 6, 44, 28, ":", 1.2, 8); m.land(2, 16, 17, 31, ":", 1, 4); m.land(17, 20, 35, 30, ":", 1, 6)
    m.rect(0, 8, 14, 9, "."); m.rect(15, 9, 17, 10, "."); m.rect(4, 11, 5, 18, "."); m.rect(18, 18, 42, 19, "."); m.rect(3, 18, 18, 19, "."); m.rect(23, 20, 24, 30, ".")
    m.exit([(0, 8), (0, 9)], CH, 29, 14, "left"); m.stairs(23, 30, 24, 32); m.exit([(23, 33), (24, 33)], OD, 23, 3, "down")
    m.rect(12, 13, 16, 16, "R"); m.rect(18, 21, 18, 24, "R")
    # the mill race: out of the rock, over the wheel, and away into the gorge
    m.rect(30, 2, 31, 15, "-"); m.rect(30, 15, 45, 16, "-"); m.rect(30, 9, 31, 10, "b"); m.rect(33, 15, 34, 16, "b"); m.rect(39, 15, 40, 16, "b")
    m.flat("made/waterfall", 44.5, 20, 3)  # and over the edge it goes
    h = H(m)
    h(BRICK + "|wall=e2b08c,hue=12", 3, 7, 4, room="canteen"); m.prop("made/chimney", 7.2, 6, 1.5, solid=1); h(MILL + "|storey=1,hue=-16,wall=d8d2c4", 10, 7, 3, knock=["*The Yards' office. A sign says: IF IT'S NOT ON FIRE, IT CAN WAIT."])
    forge(m, 15, 7); h(HALL + "|roof=a89c98,wall=e6d6c6", 19, 7, 8, room="forge"); m.prop("made/chimney:8a4a38", 27.2, 6, 1.5, solid=1)
    h(TOWER + "|wall=e8c8a0,roof=b86848", 33, 9, 3, room="whistle")
    m.prop("made/hammer", 20, 15, 6.6, deep=2, solid=6); m.prop("made/wheel", 26.6, 15.4, 5, solid=0); m.prop("made/ingots", 18, 15, 1.4, solid=1); m.prop("made/anvil", 18, 12, 1.3, solid=1); m.prop("made/anvil", 28, 9, 1.3, solid=1)
    h(BRICK + "|wall=c98a6c,roof=9a94a0", 36, 21, 4, room="patterns"); h(TOWER2 + "|wall=dcb898,roof=6c7480", 40, 12, 3, knock=["*The rope store. Lee can hear somebody inside, counting. \"Four thousand and six. Four thousand and... oh, bother.\""])
    m.prop("made/gantry", 39, 26, 5.6, solid=3)
    m.prop("made/gantry:4c8a80", 37, 13, 5, solid=2)
    # the cart sheds, and lanes between the heaps
    h(BARN + "|roof=a8a4b0", 3, 23, 5, knock=["*The cart shed. Forty carts, all parked in neat rows, and a cat asleep in every one. That's forty cats."]); h(SALT + "|slate=74808e,wall=e0d2c0", 10, 23, 4, knock=["*A sign on the door: DANGER. HOT. Under it: ALSO CAKE. Under that: NO CAKE LEFT."])
    for x, y, k in ((3, 27, "coal"), (7, 27, "ore"), (11, 27, "coal"), (14, 28, "slag"), (5, 30, "coal"), (9, 30, "slag")): m.prop("made/heap:" + k, x, y, 3, solid=3)
    h(FARM + "|roof=b07860,wall=f0e0cc", 19, 27, 4, knock=["*Clang. Clang. Clang. \"Come in!\" Clang. \"I said come in!\" Clang. Nobody can hear anybody."]); h(MILL + "|storey=1,wall=d8a080,hue=-14", 26, 27, 3, knock=["*A riveter's house. The door knocker is a rivet. It was put on with six more rivets."]); h(LOFT + "|slate=8a6458,wall=e4d8cc", 30, 26, 4, knock=["*Somebody is singing in the bath. The bath seems to be joining in."])
    rail(m, 3, 19, 42, 19)
    m.prop("made/cart:coal", 8, 19, 1.8, solid=2); m.prop("made/cart:hot", 20, 19, 1.8, solid=2); m.prop("made/cart:scrap", 29, 19, 1.8, solid=2); m.prop("made/cart:ore", 13, 19, 1.8, solid=2)
    m.prop("made/crates", 12, 11, 2, solid=2); m.prop("made/barrels", 6, 11, 1.8, solid=2); m.prop("made/cogs", 33, 13, 2.6, solid=2); m.block(36, 26, 2); m.swap("won.crane", 35.7, 26, 2.5, before="made/wheel:dry"); m.swap("won.crane", 36, 26, 2, after="made/crates"); m.prop("made/barrels", 42, 22, 1.8, solid=2); m.prop("made/cog", 21, 23, 1.5, solid=1); m.prop("made/heap:ore", 14, 23, 2.4, solid=2); m.prop("made/cogs", 25, 13, 2.2, solid=2); m.prop("made/crates", 37, 8, 2, solid=2); m.prop("made/heap:sand", 32, 22, 2.4, solid=2); m.prop("made/barrels", 3, 25, 1.8, solid=1); m.prop("made/ingots", 27, 16, 1.4, solid=1)
    vent(m, 14, 11); vent(m, 25, 11); vent(m, 34, 23)
    lamps(m, (2, 11), (17, 12), (22, 11), (33, 17), (42, 17), (7, 25), (22, 29))
    m.dots("R", (3, 5), (37, 27), (16, 30))

    C.room("canteen", "The Bent Spoon Canteen", ["______x", "_______", "_______", "______t", "_t__t__", "_______"], things=[("made/rug:a8542e-1", 1.6, 4.6, 4), ("made/stove", 0, 0, 3, 3), ("made/pies", 3, 0, 2.9, 3)], tables=['pie', 'mug'], walls=("brick", "98483a"), floor="plank")
    C.room("forge", "The Red Door Forge", ["________", "________", "_t__t__x", "________", "xx____w_", "________"], things=[("made/forge", 0, 0, 3, 3), ("made/forge", 4, 0, 3, 3), ("made/anvil", 3, 2, 1.2, 1)], tables=['iron', 'cog'])
    C.room("whistle", "The Whistle House", ["____x", "_____", "_____", "x____"], things=[("made/pipewall", 0, 0, 2.3, 2), ("made/steamwhistle", 2, 0, 2, 2)], tables=["cog"], walls=("brick", "98604a"), floor="plank")
    C.room("patterns", "The Pattern Loft", ["______", "______", "_tt__x", "______", "x___t_"], things=[("made/rug:6a5a48-2", 1, 4, 4), ("made/workbench", 0, 0, 3, 3), ("made/cogs", 3, 0, 2.8, 3)], tables=['cog', 'book'], walls=("wood", "a87a4c"), floor="plank")
    P = C.person; iff = C.G["iff"]
    P("gate", YD, 5, 10, "ch-gateman", "Gateman Ferris", [iff({"flag": "glEngine"}, C.lines("clanghammer-gate", ["Hear that? BOOM-hiss. That's the great engine, that is. I never knew how much I liked it till it stopped."]), C.lines("clanghammer-gate", ["The great engine's stopped, up in the hall. The forges have their own fires, so we carry on. But it's not the same without the boom."])),
      "Welcome to the Yards. Big hammer in the middle. Cranes on the cliff. If something's glowing, don't sit on it."])
    P("smith", YD, 17, 9, "ch-smith", "Merrin the smith", ["Look at the colour of the iron and you'll know how hot it is. Red is hot. Orange is hotter. Yellow's hotter still, and white is the hottest of all.", "L:What about black?", "Black could be ANYTHING. That's the one that gets you."])
    P("hammerer", YD, 19, 17, "ch-forger", "Old Thumper, who minds the big hammer", ["Water turns the wheel. The wheel turns a cog. Every tooth on the cog pushes the tail down, and up goes the head.", "Then the tooth slips off, and... wait for it...", "*WHUMP. Lee's feet leave the ground. So do Charlee's ears.", "Nobody ever has to lift it. The river does that. It never gets tired, and it never asks for biscuits."])
    P("carter", YD, 11, 17, "ch-carter", "Cobb the carter", ["One of these carts weighs more than a horse. And I can push it with one finger! Watch.", "Smooth steel wheels on smooth steel rails. There's hardly anything to rub, so off it goes.", "*Off it goes. Cobb watches it. Cobb starts to run.", "STOPPING it is the other half of the job!"])
    P("carter2", YD, 32, 21, "ch-carter2", "Cobb's brother, also Cobb", ["We're both called Cobb. Mum was very busy."])
    P("rigger", YD, 35, 24, "ch-rigger", "Sal the rigger", ["Never stand under a load. Never stand under a crane. Never stand under a seagull.", "I learned those in order, and the last one was the worst."])
    P("edge", YD, 42, 24, "ch-gran2", "A lady on the edge of the gorge", ["A river cut that. Just water and little stones, rubbing away, for more years than anybody can count.", "Shout something! Go on! It shouts back.", "L:HELLO!", "*Hello... hello... lo...", "The sound goes over there, bounces off the rock, and comes home. Count how long it takes. The longer it is, the wider the gorge."])
    P("sweep", YD, 8, 28, "ch-sweep", "Smudge, the smallest sweep", ["I've got the best job. I get to go up INSIDE things.", "L:Isn't it dark?", "It's all right. I sing. Then the chimney sings back, and it's like having a friend with a very deep voice."], warm=True)
    P("ingot", YD, 25, 22, "ch-maud", "Big Maud the ladle-carrier", ["Hot metal coming through! Mind your toes! Mind your nose! Mind your... is that a DOG?", "*Charlee sits down and is very good indeed until the hot metal has gone by."])
    P("canteen", "in:canteen", 1, 2, "ch-cook", "Dolly at the hatch", ["Pasties! Hot pasties! Meat at one end, jam at the other. Start at the right end, or it's a very strange dinner."])
    P("eater", "in:canteen", 4, 2, "ch-gateman", "A very full riveter", ["That was my lunch. And that was my lunch. And that one was my lunch too.", "I don't know what's going on with that whistle, but I can't do my belt up."])
    P("forgehand", "in:forge", 4, 1, "ch-smith", "Forge-mistress Odile", ["We make chain in here. One link at a time, and every link has to be good. How strong is a chain?", "L:As strong as... its weakest link?", "HA! He knows! Somebody give this boy a hammer. A small one. Smaller."])
    P("forgeboy", "in:forge", 6, 3, "ch-boy", "Puff-the-bellows", ["I squeeze the bellows and the fire goes WHOOMPH. Fire needs air to burn, same as we need it to breathe. More air, hotter fire.", "I've got the strongest left arm in Clanghammer. Just the left one. I walk in circles."])
    P("patterner", "in:patterns", 3, 1, "ch-patterns", "Isaura the pattern-maker", ["Before you make a thing in iron, you make it in wood. Press the wood into damp sand, take it out, and there's a hole just the right shape. Pour in the iron!", "I've made cogs, taps, gates and a bath with feet. I dream in wood. It's very knotty."])
    C.shop("gl-canteen", "canteen", "The Bent Spoon", "All the spoons are bent. Nobody will say who did it.", [["pasty", 12], ["gingerbrew", 9], ["salve", 15], ["gl-hotbrick", 55], ["gl-apron", 78]], "Dolly sells pasties, hot ginger brew, and a brick that keeps your pockets warm.")
    C.board("board1", YD, 9, 11, ["*NOTICE: Would whoever is riding in the coal carts please stop. You know who you are. You have a tail.", "*FOUND: one eyebrow. Please collect from the forge.", "*LUNCH IS AT TWELVE. Only at twelve. Please ignore the whistle until further notice."])
    C.thing("race", YD, 32, 14, "The mill race", ["*Water comes shooting out of the rock, drops onto the paddles of the great wheel, and round it goes. Creak, splash, creak, splash.", "*Then it pours away over the edge of the cliff, in no hurry at all, as if it hadn't just picked up a hammer as heavy as an elephant."])
    C.find("scuttle", YD, 3, 29, "*Right at the back, behind the last heap of coal, there's a tiny coal scuttle with a ribbon on it. It's exactly the size of a baby's head.", "hat.ch-scuttle")
    C.find("heaps", YD, 12, 30, "*A dead end between the heaps. Somebody has hidden a chest here, and then hidden the chest under a sign that says NO CHEST HERE.", 45, "ch-chest", "NO CHEST HERE")
    C.find("quay", YD, 43, 10, "*Right on the edge of the gorge, tucked under a coil of rope: a honey salve, for rope burns.", "salve")
    C.find("spout", YD, 35, 4, "*Where the water comes out of the rock, it's washed something out with it. Three old coins, and a very clean pebble. Charlee wants the pebble.", 30)
    C.find("underarm", YD, 36, 27, "*Under the big crane, where nobody is supposed to stand, somebody has dropped their wages. Lee is very quick.", 40)
    C.find("chimneyfoot", YD, 13, 5, "*Behind the office, somebody has left a pasty to keep warm on a pipe. There's a note: DEAR SEAGULL, NOT YOURS.", "pasty")
    C.find("spareparts", "in:patterns", 5, 4, "*In a drawer full of wooden cogs there's one that isn't wooden. It's a coil of good copper wire.", "gl-copper")
    C.wild(YD, "scree", 7, ["coal-delver", "glass-delver"])


def market(C):
    m = C.district(MK, "Pipe Alley and the Steam Market", start=(23, 3), grade={"cobble": ((186, 146, 116), .65, 1.0), "path": ((196, 150, 108), .5, .95), "rock": ((122, 98, 88), .55, .8), "water": ((70, 170, 168), .55, 1.05)}, **ROCKY)
    m.land(2, 3, 21, 22, ":", 1, 3); m.land(20, 3, 30, 12, ":", 1, 5); m.land(22, 8, 45, 24, ":", 1, 6); m.land(2, 21, 21, 31, ":", 1, 9); m.land(20, 22, 44, 31, ":", 1, 2); m.rect(30, 3, 45, 8, "R"); m.land(33, 3, 42, 9, ":", .8, 4)
    m.stairs(23, 1, 24, 2); m.exit([(23, 0), (24, 0)], CH, 9, 19, "up"); m.stairs(5, 1, 6, 3); m.exit([(5, 0), (6, 0)], TR, 9, 32, "up"); m.rect(44, 19, 46, 20, "."); m.exit([(47, 19), (47, 20)], LW, 1, 9, "right")
    m.rect(23, 3, 24, 30, "."); m.rect(25, 19, 43, 20, "."); m.rect(4, 9, 22, 9, "."); m.rect(4, 15, 22, 15, ".")
    h = H(m)
    # Pipe Alley: three crooked rows of tall houses, with pipes across from roof to roof
    h(MILL + "|hue=10,wall=e8c8a8", 8, 8, 3, knock=["*A voice comes out of a pipe by the door. \"Who is it?\" Lee talks into the pipe. \"It's Lee.\" There's a long gurgle. \"...Did you say TREES?\""]); h(BRICK + "|wall=f0dcc0,roof=b88868", 12, 8, 4, room="clocks"); h(TOWER + "|wall=e6cdae,roof=7c94a0", 17, 8, 3, knock=["*Nobody in. The kettle inside is having a lovely time on its own."])
    h(KEEP + "|roof=a89078", 3, 14, 4, knock=["*A sign says: PIPES MENDED. SOUP MADE. SOMETIMES IN THE SAME PIPE."]); h(BRICK + "|wall=c8a088,hue=22", 8, 14, 4, knock=["*Drip. Drip. Drip. \"I'm FIXING it!\" shouts somebody. Drip."]); h(MILL + "|storey=1,wall=dccfbe", 13, 14, 3, knock=["*Six floors, six doorbells, six people all shouting \"IT'S FOR YOU!\""]); h(SALT + "|slate=8c5a48,wall=e8d8c4", 17, 14, 4, room="lampshop")
    h(TOWER2 + "|wall=e6b48c,roof=a87458", 3, 20, 3, knock=["*The tall house leans on the fat house. The fat house doesn't seem to mind."]); h(LOFT + "|slate=66727e,wall=ecdcc8", 7, 20, 4, knock=["*A very small dog barks behind the door. Charlee looks proud of it."]); h(FARM + "|roof=c09070,wall=e8d4bc", 13, 20, 4, room="pies"); m.prop("made/chimney", 17.3, 19, 1.5, solid=1)
    for x, y, w, p in ((10.4, 7, 2.2, "made/pipeh"), (15.4, 7, 2.2, "made/pipeh:5a8a80"), (6.4, 13, 2.2, "made/pipeh:5a8a80"), (11.4, 13, 2.2, "made/pipeh:9a5c46")):
        m.prop(p, x, y, w, solid=0, dy=-1.75)  # from one roof to the next: both ends go in behind the houses, and people walk under
    # the Steam Market, round the Big Kettle
    m.house("made/kettle", 31, 16, 7, door=.457, deep=3, room="kettle", wide=1.0)
    for x, y, p in ((26, 13, TEA), (31, 11, BASKET + "|hue=200"), (39, 13, POTS), (42, 13, COAL + "|hue=40,flip=1"), (26, 18, COAL), (28.2, 18, POTS + "|hue=160,flip=1"), (39, 18, TEA + "|hue=230,flip=1"), (41.2, 18, BASKET + "|hue=70"),
                    (27, 23, POTS + "|hue=60"), (30, 23, TEA + "|hue=120"), (33, 23, COAL + "|hue=200,flip=1"), (36, 23, BASKET + "|hue=300,flip=1"), (39, 23, POTS + "|hue=220,flip=1")): m.prop(p, x, y, 2.1, solid=2)
    m.prop("made/organ", 35, 6, 4.4, deep=2); m.prop("made/streetclock", 26, 10, 1.8, solid=1); m.prop("made/isopod", 40, 28, 3.6, deep=2); m.prop("made/pipewall", 42, 9, 2.6, solid=2); m.prop("made/pipewall", 27, 6, 2.6, solid=2)
    h(BRICK + "|wall=e8d2b0,hue=30", 25, 29, 4, room="dentist"); h(MILL + "|storey=1,wall=ceb8a4,hue=-20", 31, 29, 3, knock=["*A dancing school. The dance is called the Hot Pipe. You learn it very fast."]); h(STONE + "|wall=e6c8a4,roof=b88a68", 35, 29, 4, knock=["*Somebody is practising the triangle. They're up to the hard bit. Ting."])
    # the warm pools
    h(HALL + "|roof=88a8a0,wall=eee6d6", 8, 25, 7, room="baths"); m.rect(3, 26, 6, 29, "-"); m.rect(9, 28, 13, 30, "-"); m.rect(16, 28, 19, 30, "-"); m.rect(7, 26, 7, 30, "_"); m.rect(8, 27, 19, 27, "_"); m.rect(14, 28, 15, 30, "_")
    vent(m, 3, 24); vent(m, 21, 28); vent(m, 25, 15); vent(m, 43, 16); vent(m, 5, 17); vent(m, 21, 6); vent(m, 12, 11); vent(m, 34, 21)
    lamps(m, (4, 7), (11, 17), (18, 17), (29, 16), (38, 16), (25, 24), (43, 24), (22, 25), (29, 5))
    m.prop("made/crates", 19, 11, 2, solid=2); m.prop("made/barrels", 3, 10, 1.8, solid=2); m.prop("made/spices", 41, 22, 2, solid=2); m.prop("made/cogs", 35, 9, 2.4, solid=2); m.prop("made/barrels", 38, 30, 1.8, solid=1); m.prop("made/planter", 24, 27, 1); m.prop("made/planter", 30, 27, 1); m.prop("made/planter", 36, 17, 1); m.prop("made/planter", 38, 26, 1)
    m.hang("made/bunting:1", 27, 20, 5, 2.4); m.hang("made/bunting:1", 38, 20, 5, 2.4); m.hang("made/washing:21", 7, 11, 4.6, 3.6); m.hang("made/washing:22", 9.6, 20, 4.4, 2.9)
    m.rect(43, 29, 44, 30, ":"); m.put(44, 30, "e"); C.steps.append({"map": MK, "at": [44, 30], "do": C.lines(None, ["*DO NOT SLIDE DOWN THIS. Lee looks at Charlee. Charlee looks at Lee.", "*WHEEEEEEEEEEEEEEEEEE!"]) + [C.G["goto"](OD, 4, 16, "down")]})   # the round hole behind the statue: a slide to the Old Workings

    C.room("kettle", "Inside the Big Kettle", ["_______", "_______", "_t__t__", "_______", "_t__t_m", "_______"], things=[("made/rug:b8683a-3", 1.4, 5, 4), ("made/stove", 0, 0, 3, 3), ("made/jars", 4, 0, 3, 3)], tables=['mug', 'pie', 'mug'], walls=("plate", "c4703e"), floor="plank")
    C.room("clocks", "Tick and Daughter", ["______", "______", "_t__t_", "______", "x___m_"], things=[("made/rug:4a6a5a-0", 1, 4, 4), ("made/clockwall:1", 0, 0, 3, 3), ("made/clockwall:2", 3, 0, 3, 3)], tables=['clock', 'cog'], walls=("plaster", "5e8670"), floor="plank")
    C.room("pies", "The Upper Crust", ["______", "______", "_sss__", "______"], things=[("made/forge", 0, 0, 2.9, 3), ("made/pies", 3, 0, 2.9, 3)], tables=['pie'], walls=("tile", "e8c890"))
    C.room("lampshop", "The Lamp Shop", ["_____", "_____", "_t__x", "_____"], things=[("made/rug:7a3a4e-1", .8, 3, 3.4), ("made/lampshelf:1", 0, 0, 3, 3), ("made/lampshelf:2", 3, 0, 2, 2)], tables=['lamp'], walls=("wood", "6c4a4a"), floor="plank")
    C.room("baths", "The Warm Pools", ["_______", "_______", "_______", "m_____m", "_______"], things=[("made/rug:3a8a90-2", 1.5, 4, 4), ("made/pipewall", 2.2, 0, 2.5, 3), ("made/pool2", 0, 1, 2, 2, 2), ("made/pool2:d8a0a8", 5, 1, 2, 2, 2)], walls=("tile", "7ab8b8"))
    C.room("dentist", "The House of Useful Noises", ["_____", "_____", "_tt__", "_____"], things=[("made/jars", 0, 0, 3, 3), ("made/organ", 3, 0, 2, 2)], tables=['jar'], walls=("plaster", "b89ac0"), floor="plank")
    P = C.person
    P("plumber", MK, 20, 10, "ch-plumber", "Tamsin the pipe-fitter", ["Copper's hot water. Green's cold water. Red-brown is steam. And that little thin one is gossip.", "L:Gossip?", "Put your ear on it. The baker's cross about something."])
    P("lost", MK, 7, 11, "ch-shopper", "A lady with a very long list", ["Bolts, buns, a bucket. Buns, bolts, a... I've been round this alley four times and I always come out at the baths.", "I've had four baths."])
    P("teaurn", MK, 29, 13, "ch-tea", "Hettie, who sells tea outside the tea shop", ["They sell tea in there. I sell tea out here. It's the same tea. We're sisters. We're not speaking.", "*She pours Lee half a cup and shouts at the kettle: \"HE LIKED MINE BETTER!\""])
    P("nuts", MK, 25, 17, "ch-nut", "Chester Nut", ["Nuts! Bolts! Washers! Nuts you can eat! Nuts you can't!", "L:How do I know which is which?", "Bite it. If it bites back, it's a bolt."])
    P("rusty", MK, 41, 15, "ch-gran", "Mrs Filbert, who sells grease", ["Know what rust is? Iron, air and water, all making friends. Keep one of them out and it can't happen.", "So that's what grease is for. It's a raincoat for a bolt."])
    P("organist", MK, 38, 8, "ch-organ", "Maestro Bombardo", ["You have come to hear the great steam organ! Each pipe sings one note. The long pipes sing low, the short pipes sing high.", "*He cracks his fingers, and plays. It is beautiful. It's so beautiful that it's a whole minute before anyone notices his hat is on fire."])
    G = C.G; C.actors[-1]["talk"] += [G["choose"]("\"You have clever fingers. Would you like to play her?\"", G["opt"]("Play the steam organ", [{"minigame": "organ"}, G["iff"]({"flag": "won.organ", "not": "paid.organ"}, C.lines("clanghammer-organist", ["*Everybody in the market is clapping. A baby is clapping. A man has put down his soup to clap.", "They threw pennies! They NEVER throw pennies! Here, half are yours."]) + [G["sett"](**{"paid.organ": True}), *C.gives(40)])]), G["opt"]("Not now", []))]
    P("twin1", MK, 32, 20, "ch-twin1", "Bettie", ["We're having a contest. Who can be quiet the longest. I'm winning."], warm=True)
    P("twin2", MK, 33, 20, "ch-twin2", "Lettie", ["*She says nothing. She points at Bettie. She does a very small victory dance."], warm=True)
    P("statuefan", MK, 39, 30, "ch-girl", "Alfie's sister Bryn", ["That's the Great Woodlouse. When the first tunnel fell in, they followed the woodlice, and the woodlice knew the way out. They like the damp, you see, and the damp was coming from the river.", "They're not insects. They're cousins of crabs. They breathe with a sort of gill, so they must never dry out."])
    P("bather", MK, 14, 27, "ch-inn", "A lady in a very large towel", ["The water comes from deep down, where the rocks are hot. By the time it gets here it's just right.", "I came for ten minutes. That was on Monday."])
    P("rubber", MK, 5, 25, "ch-carter2", "A man guarding a rubber duck", ["It's not mine. I'm looking after it for a friend. ...It IS mine. Its name is Admiral."])
    P("kettle", "in:kettle", 3, 1, "ch-tea", "Nettle, who runs the Big Kettle", ["Welcome inside the kettle! Everyone asks. Yes, it used to boil. No, not any more. Yes, we checked.", "When water boils it turns to steam, and steam takes up far more room than water does. That's why a kettle whistles. It's all trying to get out of one little hole."])
    P("poet", "in:kettle", 6, 3, "ch-boy", "A poet", ["Ode to a teapot. \"O teapot. O teapot. O pot of tea.\" That's all I've got.", "It's been three years."])
    P("clocker", "in:clocks", 2, 1, "ch-clock", "Mistress Tick", ["A clock is a falling weight and something that won't let it fall. That's the tick. And that's the tock. Let it go, a tooth at a time.", "Want to know a secret? A swinging string about a metre long takes one second to go each way. Doesn't matter if it's a stone or a spoon on the end. Try it at home."])
    P("clockgirl", "in:clocks", 5, 3, "ch-clockgirl", "And Daughter", ["All the clocks in here say something different. Mum says they're all right, somewhere in the world.", "That's actually true! When it's noon here, it's midnight on the far side."])
    P("piemaker", "in:pies", 4, 1, "ch-baker", "Mr Crumble", ["The secret of a good pie? Cold hands, hot oven, and never EVER let a dog in the...", "*Everyone looks at Charlee. Charlee looks at the ceiling. There is pastry on his nose."])
    P("lamper", "in:lampshop", 3, 3, "ch-gran", "Old Mother Glim", ["This lamp went down the mines. See the wire mesh round the flame? The metal carries the heat away so fast that the fire can't get through.", "A clever bit of kitchen sieve, that's all it is. It saved ever so many people."])
    P("bathman", "in:baths", 3, 1, "ch-bath", "Bath-master Olaf", ["No running. No diving. No singing in the hot pool. You may HUM.", "Soap's clever, you know. One end of it loves water. The other end loves grease. It holds hands with both, and off comes the muck."])
    P("noises", "in:dentist", 2, 1, "ch-curator", "Professor Clatterby, who collects noises", ["Shh! I've got a creak in this jar. And that's a very rare plop.", "L:Can you keep a noise in a jar?", "No. But don't tell the jars."])
    C.shop("gl-ticks", "clocker", "Tick and Daughter", "A stopped clock is right twice a day. The others try harder.", [["gl-tick", 58], ["gl-gyro", 68], ["gl-spring", 28], ["gl-brass", 78], ["up:1", 24]], "Mistress Tick sells springs, spinning weights, and a clock with only one hand.")
    C.shop("gl-lamps", "lamper", "The Lamp Shop", "If it glows, she's got it. If it doesn't, she'll sell you the oil.", [["gl-minerlamp", 60], ["gl-lens", 68], ["gingerbrew", 10], ["salve", 15]], "Old Mother Glim sells lamps, lenses and something hot for the cold tunnels.")
    C.board("board2", MK, 19, 26, ["*STEAM MARKET: open when the whistle blows. (Which whistle? The market whistle. NOT the lunch whistle. NOT the kettle.)", "*LOST: one tea trolley. Answers to nothing. Does not stop.", "*Mr Crumble says: it was EIGHT pies and he counted them. Nobody has named any names. The nose was golden."])
    C.find("funnel", MK, 3, 6, "*The very end of Pipe Alley. There's nothing here but a drip. And, hung up under the drip, a shiny copper funnel. With a chin strap. Somebody made this for a baby, and nobody knows why.", "hat.ch-funnel")
    C.find("backrow", MK, 6, 18, "*A gap between two houses that's just wide enough for one boy and one dog, if the dog breathes in. At the end, an old chest.", 45, "ch-chest", "An old chest")
    C.find("organback", MK, 40, 5, "*Behind the organ, where all the pennies roll when people throw them and miss.", 38)
    C.find("poolside", MK, 15, 30, "*At the end of the boards, folded inside a towel that's been here so long it has moss: a honey salve.", "salve")
    C.find("kettlespout", MK, 39, 15, "*Under the spout of the Big Kettle there's a saucer. In the saucer, a tip for the kettle. The kettle isn't spending it.", 25)
    C.find("crumbs", MK, 18, 21, "*A trail of crumbs goes round the corner, behind a chimney, and up to a small dog with no crumbs at all on him, honest. He's left one.", "pasty")
    C.find("woodlouse", MK, 44, 28, "*Behind the Great Woodlouse there's a round black hole with a brass rim. DO NOT SLIDE DOWN THIS, says a sign. Somebody has dropped a coin purse right on the edge.", 35)
    C.find("teacup", "in:kettle", 6, 5, "*There's a coin at the bottom of the plant pot. And another. It's a money plant. (It's a fern. But still.)", 15)
    C.wild(MK, "scree", 7, ["market-reedcat", "clay-delver"])


def terraces(C):
    m = C.district(TR, "The Cliff Terraces", start=(45, 12), grade={"cobble": ((176, 164, 156), .6, 1.05), "grass": ((116, 134, 82), .3, .95), "path": ((186, 160, 130), .5, .95), "rock": ((120, 106, 100), .5, .84), "cliff": ((146, 134, 124), .7, .9)}, cliff=2.1, wallcolour=[132, 116, 104], river=[(4, -4), (3, 1), (.5, 6), (-.6, 11), (-2.3, 17), (-2.2, 23), (-.5, 28), (5, 34.5), (14, 35.6), (24, 35), (33, 36), (44, 35), (52, 37)], **ROCKY)
    m.rect(0, 0, 44, 33, "c"); m.rect(7, 0, 47, 2, "R"); m.rect(44, 0, 47, 33, "R")
    T = [(8, 2, 45, 8), (4, 9, 46, 15), (2, 16, 44, 22), (5, 23, 45, 29)]                          # four ledges, one above the other
    for i, (x0, y0, x1, y1) in enumerate(T): m.land(x0, y0, x1, y1, ":", .8, 11 + i)
    for y in (8, 15, 22, 29): m.rect(0, y, 44, y + 1, "c")
    m.rect(29, 2, 30, 8, "c"); m.rect(29, 6, 30, 7, "b"); m.rect(19, 16, 21, 22, "c"); m.rect(19, 20, 21, 21, "b")                         # gaps with rope bridges
    m.rect(45, 12, 46, 13, "."); m.exit([(47, 12), (47, 13)], CH, 2, 14, "right"); m.stairs(9, 29, 10, 32); m.exit([(9, 33), (10, 33)], MK, 5, 3, "down")
    for x, y in ((15, 8), (9, 15), (12, 22), (33, 22)): m.rect(x, y, x, y + 1, "s"); m.flat("made/ladder", x + .02, y + 1, .96)           # ladders
    for x, y in ((38, 8), (25, 15), (40, 22)): m.stairs(x, y, x + 1, y + 1)                                                      # and stairs
    m.rect(1, 20, 3, 21, "_"); m.rect(1, 19, 2, 21, "_"); m.rect(29, 29, 34, 30, "_"); m.rect(30, 31, 33, 31, "_")                             # two decks out over the gorge
    h = H(m)
    # top ledge
    h(FARM + "|roof=8ca0a8,wall=f0e4d2", 10, 5, 4, knock=["*\"Mind the step!\" shouts somebody. There is no step. There's quite a lot of sky, though."]); h(MILL + "|hue=26,wall=dcd4cc", 17, 5, 3, knock=["*A family of nine lives here. All nine have a cold. Lee backs away slowly."]); h(BRICK + "|wall=f2e2c6,roof=a87c68", 22, 5, 4, room="school")
    h(KEEP + "|roof=c08870", 32, 5, 4, room="pigeons"); h(TOWER + "|wall=e2c0a0,roof=9c5c48", 36, 5, 3, knock=["*Somebody very high up lowers a basket on a string. There's a note in it. SHUT THE GATE. There's no gate."]); h(SALT + "|slate=6c7a8c,wall=e8dccc", 40, 5, 4, knock=["*Snoring. Then a small voice: \"Dad's on nights. Shhh.\""])
    # second ledge, where the tunnel from the top town comes out
    h(BRICK + "|wall=cc9070,hue=8", 6, 12, 4, knock=["*A sign: NO HAWKERS, NO SINGERS, NO GOATS. A goat has eaten the corner."]); h(LOFT + "|slate=965c46,wall=f0e6da", 11, 12, 4, room="laundry"); h(MILL + "|hue=18,wall=e8dcc8,storey=1", 17, 12, 3, knock=["*Knock, knock. \"Who's there?\" Lee. \"Lee who?\" Lee thinks. \"...Just Lee.\" \"That's a terrible joke,\" says the door."])
    h(KEEP + "|roof=a08c84,wall=f4d8bc", 28, 12, 3, knock=["*Two people are arguing about the best way to stack coal. They've been married forty years. It's always this."]); h(FARM + "|roof=b88c74,wall=e2d8d0", 33, 12, 4, room="inn"); h(TOWER2 + "|wall=dcc8b4,roof=8c9ca4", 40, 12, 3, knock=["*An old man opens the door, looks at Charlee, says, \"No, thank you, we've got one,\" and shuts it."])
    # third ledge
    h(STONE + "|wall=ecd0ac,roof=a8705c", 4, 19, 4, room="nine"); h(MILL + "|hue=-10,wall=f0dcc8", 10, 19, 3, knock=["*Something is bubbling. It smells of cabbage, socks, or both."]); h(BRICK + "|wall=e6dcd0,hue=-14", 14, 19, 4, knock=["*Brass polish and floor wax. The cleanest doorstep in the city. Lee doesn't dare stand on it."])
    h(KEEP + "|roof=a49488,wall=f0e0d0", 23, 19, 4, knock=["*Four children are stuck in one jumper. \"We're FINE,\" say all of them."]); h(TOWER + "|wall=d0a488,roof=7c8894", 29, 19, 3, knock=["*A brass plate: MIDWIFE. A second brass plate: ALSO CLOCKS."]); h(BARN + "|roof=b49484", 34, 19, 4, knock=["*A woman is knitting a scarf for the chimney. \"It gets cold up there,\" she says."])
    # bottom ledge
    h(MILL + "|wall=dccabc,hue=40", 6, 26, 3, knock=["*The last house before the stairs. A sign says: STAIRS. Another says: MORE STAIRS."]); h(FARM + "|roof=9c90a4,wall=f0dccc", 13, 26, 4, knock=["*Somebody plays one note on a trombone. Somebody else throws a shoe."]); h(SALT + "|slate=7c6a72,wall=f0e2d0", 24, 26, 4, room="allotment"); h(BRICK + "|wall=d8b094,roof=94887c", 36, 26, 4, knock=["*A big family is counting its children. \"...Seven, eight, nine. NINE? Who's the extra one?\" Somebody small tries to look like a chair."])
    # two lifts: bottom ledge to top ledge, and third to second
    def lift(a, b, words):
        for (x, y), (tx, ty) in ((a, b), (b, a)):
            m.prop("made/lift", x - 1, y, 3, deep=1); m.put(x, y, "e"); C.steps.append({"map": TR, "at": [x, y], "do": C.lines(None, words) + [C.G["goto"](TR, tx, ty + 1, "down")]})
    lift((20, 26), (27, 5), ["*Clunk. Rattle. Whirrrr. On the other end of the cable there's a great iron weight. When it goes down, the lift goes up, so the engine hardly has to pull at all."])
    lift((43, 26), (23, 12), ["*Clunk. Rattle. Ding. There's a little seat. Charlee has it."])
    m.rect(44, 2, 44, 5, "R"); m.rect(8, 3, 8, 4, "c")
    for x, y, i in ((5, 14, 31), (30, 14, 32), (12, 21, 33), (35, 21, 35), (16, 7, 38)): m.hang(f"made/washing:{i}", x, y, 4.7, 3.2)
    m.prop("made/chimney", 14.3, 4, 1.4, solid=1); m.prop("made/chimney:8a4a38", 37.2, 11, 1.5, solid=1); m.prop("made/chimney:9c5440", 32.2, 18, 1.4, solid=1); m.prop("made/pipewall", 38, 18, 2.4, solid=2); m.prop("made/pipewall", 9, 25, 2.2, solid=2)
    for x, y in ((11, 7), (24, 7), (44, 6), (6, 14), (20, 14), (36, 14), (8, 21), (30, 21), (14, 28), (39, 28)): m.prop("made/planter", x, y, 1)
    lamps(m, (20, 7), (32, 7), (8, 14), (32, 14), (43, 14), (4, 21), (23, 21), (37, 21), (12, 28), (28, 28))
    m.prop("made/barrels", 41, 7, 1.8, solid=2); m.prop("made/crates", 16, 21, 2, solid=2); m.prop("made/barrels", 18, 28, 1.8, solid=1); m.prop("made/cog:6c7480", 43, 20, 1.5, solid=1); m.prop("made/basket", 15, 13, 1.7, solid=1)
    m.prop("made/flowerbed:e86a5a", 23, 28, 3.9, solid=0); m.dots("T", (30, 25), (32, 25)); vent(m, 34, 25)

    C.room("school", "The Ledge School", ["____kk", "______", "_t_t__", "______", "_t_t_m", "______"], things=[("made/blackboard", .6, 0, 3, 4)], tables=['book'], walls=("plaster", "e6d4a4"), floor="plank")
    C.room("pigeons", "The Pigeon Loft", ["___yy", "_____", "y___x", "_____"], things=[("made/pigeonholes", 0, 0, 3, 3)], tables=["cog"], walls=("wood", "8c7a68"), floor="plank")
    C.room("laundry", "The Great Laundry", ["______", "______", "_ss___", "______", "x___m_"], things=[("made/tub:8ab0c0", 0, 0, 2, 2), ("made/tub:c8b088", 2, 0, 2, 2), ("made/basket", 4, 0, 1.9, 2)], tables=['towel'], walls=("tile", "dce4e0"))
    C.room("inn", "The Last Ledge Inn", ["b_b_b_c", "_______", "_______", "ss___t_", "_______"], rest=True, things=[("made/rug:5a4a7a-3", 1.6, 3, 4)], tables=['mug', 'pie'], walls=("plaster", "a8b890"), floor="plank")
    C.room("nine", "Number Nine, Third Ledge", ["___k_b", "______", "_t____", "______"], things=[("made/rug:a83a34-0", 1.6, 3, 3.6), ("made/stove", 0, 0, 2.9, 3)], tables=['mug'], walls=("plaster", "dca89a"), floor="plank")
    C.room("allotment", "Mr Leek's Glasshouse", ["_______", "_______", "m_m_m_m", "_______", "m_mwm__", "_______"], things=[("made/flowerbed:e86a5a", 0, 0, 3, 3), ("made/flowerbed:f2d24c", 4, 0, 3, 3)], walls=("glass", "a8d4d0"), floor="path")
    P = C.person
    P("liftman", TR, 45, 14, "ch-liftman", "Uplift the lift-man", [C.G["iff"]({"flag": "glEngine"}, [], C.lines("clanghammer-liftman", ["The great engine's stopped, and the top town's gone cold. We're lucky up here. We've got our own little boiler for the pipes and the lifts. It can't do the whole city, though. It's doing its best."])), "Two lifts, four ladders, and one hundred and ninety-one steps. That's the Cliff Terraces. We've all got VERY good legs.", "One lift's along here, and goes down to the bottom. The other's up on the top ledge. Mind the doors. There aren't any doors."])
    P("washer", TR, 13, 14, "ch-wash", "Ma Suds", ["On a cliff, the wind blows up as well as along. So the washing dries from underneath. It's the best drying in the world.", "It's also why nobody here wears a kilt."])
    P("kiddo", TR, 24, 14, "ch-boy", "Alfie", ["I'm going to jump off the edge with an umbrella.", "L:Don't do that.", "That's what everyone says. That's why I'm only doing it off the bottom step.", "*He does. He falls exactly one step. He is delighted."], warm=True)
    P("telescope", TR, 2, 20, "ch-gran2", "Granny Vane, who watches the gorge", ["Best view in Clanghammer. See the swallows? They're BELOW us. We're looking down on birds.", "Look at the rock over there. Stripes! Each stripe was mud, once, at the bottom of a sea. The lowest ones are the oldest. It's a cake, and it took millions of years to bake."])
    P("postie", TR, 27, 21, "ch-shopper", "Posy the post", ["Number One is on the top ledge. Number Two is on the bottom. Number Three is next to Number Forty.", "Whoever numbered this street was sliding down it at the time."])
    P("coalman", TR, 34, 21, "ch-carter", "Hod the coal-man", ["Coal's old forest. Really! Giant swampy plants, from before there were any dinosaurs, squashed flat for three hundred million years.", "Every lump of it's a bit of very old sunshine. You're welcome."])
    P("singer", TR, 17, 27, "ch-inn", "A woman who sings while she does the steps", ["*Step one! La! Step two! La la! Step three! ...* I've got a hundred and eighty-eight verses to go. Don't wait for me."])
    P("planter", TR, 21, 6, "ch-gran", "Mrs Trellis", ["I grow beans up the drainpipe. The pipe's warm, so the beans think it's summer. Don't tell them.", "*She whispers to the beans. \"Lovely day again, isn't it?\""])
    P("sitter", TR, 32, 30, "ch-sweep", "Mim, sitting on the end of the deck", ["If you sit here at supper time, you can smell everybody's supper at once.", "Tonight it's stew, fish, stew, burnt, stew, and somebody's having pancakes."], warm=True)
    P("teacher", "in:school", 3, 1, "ch-teacher", "Miss Pinion", ["Today's question. A little cog with ten teeth turns a big cog with twenty. The little cog goes round twice. How far does the big one go?", "L:Once!", "*She gives him a gold star. It's made of real brass. He's going to keep it for ever."])
    P("pupil", "in:school", 5, 3, "ch-girl", "A pupil at the back", ["*Somebody passes Lee a note. It says: DO YOU LIKE FROGS. There are two boxes, YES and YES."], warm=True)
    P("pigeons", "in:pigeons", 3, 1, "ch-pigeon", "Old Perch and forty pigeons", ["Take a pigeon a long way away, let it go, and it comes straight home. It can tell the way by the sun. And it can feel which way is north, the way a compass does.", "Me, I got lost on the way to the shop."])
    P("laundress", "in:laundry", 4, 1, "ch-wash", "Bubbles, who runs the wash", ["Hot pipes under the floor, all day long. Not too hot, not too cool. This is the nicest spot in the whole city, and I'm the only one who knows it."])
    P("innkeep", "in:inn", 1, 2, "ch-inn", "Mrs Overhang", ["Beds are bolted down. It's only a LITTLE slope.", {"heal": True}, "*Lee has a lie down. He wakes up at the other end of the bed. Everyone feels a great deal better."])
    P("ninegran", "in:nine", 3, 1, "ch-gran2", "Gran at Number Nine", ["Come in, come in, wipe your feet. Not you, love. The dog's already done his. What lovely manners.", "I've lived on this ledge for eighty years. I've never once dropped anything off the edge. ...One husband. But he was wearing a rope."])
    P("leek", "in:allotment", 4, 1, "ch-digger", "Mr Leek", ["Glass lets the sunshine in, and keeps the warm from blowing away. So it's always spring in here.", "This is my prize marrow. I read to it. It likes the sad ones."])
    C.board("board3", TR, 40, 14, ["*THE CLIFF TERRACES. Please do not lean on the view.", "*WOULD WHOEVER is knocking on the pipes at night please STOP. Signed, everyone. Under that: IT'S NOT US. Signed, everyone.", "*LADDER RACES on Sunday. Up only. We learned our lesson about down."])
    C.find("edge", TR, 1, 19, "*Hanging under the very end of the deck, on a bent nail, over more air than Lee has ever seen in one place: a purse. He lies on his tummy. Charlee sits on his legs. Got it.", 50)
    C.find("topcorner", TR, 9, 4, "*The highest, furthest corner of the highest ledge. Somebody has left a chest up here with a note. WELL CLIMBED.", 50, "ch-chest", "A chest on the top ledge")
    C.find("beans", TR, 43, 6, "*Behind the last house, a row of upside-down flower pots. Lee looks under the third one. It's always the third one.", "salve")
    C.find("gap", TR, 22, 17, "*In the gap behind the houses, a kite, a boot, a doll's arm and eleven coins. The wind puts everything here in the end.", 32)
    C.find("ledgeback", TR, 5, 10, "*Somebody has been growing wild honey in a chimney pot. There's a jar of salve on the wall, FOR ANYONE WHO IS KIND TO BEES.", "salve")
    C.find("understair", TR, 7, 28, "*Under the bottom stair: a pasty in a tin, a comic, and a cushion. It's somebody's secret place. Lee takes the pasty and leaves some coins, which is only fair.", "pasty")
    C.find("marrow", "in:allotment", 6, 4, "*Behind the marrow there's a watering can, and in the watering can there's a little cog on a string that keeps it from rattling. It rattles.", 20)
    C.find("nest", "in:pigeons", 1, 3, "*One pigeon has built her nest out of sticks, string, and one very good feather that isn't hers.", "gl-feather")
    C.wild(TR, "scree", 7, ["mistwing", "coal-delver"])


def old(C):
    m = C.district(OD, "The Old Workings", start=(23, 4), grade={"cavefloor": ((128, 112, 118), .7, .72), "cobble": ((140, 126, 128), .6, .74), "rock": ((84, 78, 96), .65, .55), "water": ((44, 108, 128), .6, .7), "path": ((150, 122, 104), .5, .7)}, wallcolour=[92, 82, 92], fill="rock", drop="cliff", rise=1.9, music="caves", sky=False)
    m.land(13, 3, 35, 13, "o", 1, 3); m.land(33, 8, 46, 31, "o", 1, 5); m.land(12, 22, 34, 32, "o", 1, 7); m.land(2, 3, 11, 11, "o", 1.4, 9); m.land(2, 13, 9, 19, "o", 1, 4); m.land(0, 22, 13, 28, "o", .6, 8); m.land(3, 28, 9, 32, "o", 1, 6)
    m.stairs(23, 1, 24, 3); m.exit([(23, 0), (24, 0)], YD, 23, 30, "up"); m.rect(0, 25, 1, 26, "o"); m.exit([(0, 25), (0, 26)], LW, 30, 17, "left")
    # tunnels between the caverns
    m.rect(11, 7, 14, 8, "o"); m.rect(6, 11, 7, 14, "o"); m.rect(9, 16, 16, 17, "o"); m.rect(15, 12, 16, 23, "o"); m.rect(27, 12, 28, 23, "o"); m.rect(5, 18, 6, 23, "o"); m.rect(33, 25, 35, 26, "o"); m.rect(17, 16, 27, 17, "o"); m.rect(6, 28, 7, 29, "o"); m.exit([(4, 13)], MK, 43, 30, "left"); m.flat("made/ladder", 4, 14, .9)  # the way back up from the slide
    # the river under the mountain
    m.rect(39, 6, 41, 33, "-"); m.rect(10, 19, 38, 20, "-")
    m.rect(39, 11, 41, 12, "b"); m.rect(39, 25, 41, 26, "b"); m.rect(15, 19, 16, 20, "b"); m.rect(27, 19, 28, 20, "b")
    h = H(m)
    # Lantern Street
    h(HALL + "|roof=8c8498,wall=c8bcc4", 14, 8, 7, room="museum"); h(TOWER2 + "|wall=c0a890,roof=80747c", 27, 8, 3, room="lamproom"); h(STONE + "|wall=c8b4a0,roof=8c6c60", 31, 8, 4, knock=["*A house with no windows. \"What would we look at?\" says somebody inside, quite cheerfully."])
    h(SALT + "|slate=5c5870,wall=b8aca8", 29, 29, 4, room="tinker"); h(BRICK + "|wall=b49c94,hue=-18", 42, 16, 4, knock=["*A miller lives here, with the wheels going round all night right under the bed. He says he can't sleep anywhere else."]); h(FARM + "|roof=80788c,wall=c0b0a8", 34, 14, 4, room="mushrooms")
    # the wheel hall, Old Bess, and the graveyard of machines
    for y in (17, 22, 31): m.prop("made/wheel", 37.8, y + .3, 4.6, solid=0)
    m.swap("won.crane", 18.6, 20.2, 3.6, after="made/wheel"); m.swap("city.bess.done", 18, 27.05, 7.6, after="made/bessfire"); m.swap("city.bess.done", 26, 27.4, 6.2, after="made/lanterns"); m.swap("city.bess.done", 11.5, 23, 6.2, after="made/lanterns")
    m.prop("made/bess", 18, 27, 7.6, deep=2, solid=7); m.prop("made/cogs", 13, 25, 2.6, solid=2); m.prop("made/cog", 26, 29, 1.7, solid=1); m.prop("made/cog:70747e", 15, 30, 1.8, solid=1); m.prop("made/cogs", 20, 31, 2.8, solid=2); m.prop("made/pipewall", 14, 28, 2.2, solid=2)
    m.prop("made/cart:scrap", 32, 24, 1.8, solid=2); m.prop("made/cart:moss", 7, 25, 1.8, solid=2); m.prop("made/cart:ore", 3, 15, 1.8, solid=2); m.prop("made/crates", 44, 21, 2, solid=2); m.prop("made/barrels", 35, 22, 1.8, solid=1); m.prop("made/heap:slag", 42, 30, 2.8, solid=2); m.prop("made/crates", 20, 11, 2, solid=2); m.prop("made/anvil", 34, 29, 1.3, solid=1)
    rail(m, 1, 26, 12, 26); rail(m, 17, 17, 28, 17); rail(m, 15, 12, 15, 18)
    # the glow-worm grotto
    for x, y in ((2.5, 4.6), (6, 4.2), (4, 10.6), (7.4, 9.2)): m.flat("made/glowworms", x, y, 4)
    for x, y in ((3, 9), (9, 5), (8, 18), (6, 31), (44, 26), (36, 30), (25, 11), (28, 14)): m.flat("made/pool:5ae0c0", x - 1.6, y + 1.2, 4); m.prop("made/mushrooms", x, y, 1.4, solid=1)
    lamps(m, (18, 11), (22, 5), (26, 11), (32, 11), (12, 16), (22, 16), (26, 16), (4, 24), (11, 24), (25, 24), (30, 31), (37, 24), (36, 11), (43, 23), (7, 13), (17, 30), (43, 12), (8, 29))
    m.dots("R", (5, 7), (33, 31), (45, 28), (2, 17))

    C.room("museum", "The Museum of Things That Nearly Worked", ["_______", "_______", "_t___t_", "_______", "x_____x", "_______", "_t___t_", "_______"], things=[("made/cogs", 0, 0, 2.8, 3), ("made/workbench", 4, 0, 3, 3), ("made/squarewheel", 2, 4, 3, 3), ("made/rug:5a5a78-1", 1.5, 7, 4)], tables=['teapot', 'clock', 'cog', 'lamp'], walls=("plaster", "5c7896"), floor="plank")
    C.room("lamproom", "Wick's Lamp Room", ["____k", "_____", "_t__x", "_____"], things=[("made/rug:3a5a86-2", .8, 3, 3.4), ("made/lampshelf:1", 0, 0, 3, 3)], tables=['lamp'], walls=("stone", "4c5668"))
    C.room("tinker", "The Den at the Bottom", ["____b", "_____", "_tt_x", "_____"], things=[("made/rug:6a5a48-3", .8, 3, 3.4), ("made/workbench", 0, 0, 3, 3)], tables=['cog', 'mug'], walls=("stone", "6a6068"), floor="cavefloor")
    C.room("mushrooms", "The Mushroom House", ["______"] * 6, things=[(f"made/mushrooms", x, y, 1, 1) for x, y in ((0, 0), (1, 0), (3, 0), (5, 0), (0, 2), (2, 2), (5, 2), (0, 4), (4, 4), (5, 4))], walls=("stone", "58505e"), floor="cavefloor")
    P = C.person
    P("miner", OD, 22, 12, "ch-miner", "Little Seam", ["These tunnels are older than the town. My great-gran's great-gran dug this bit. With a SPOON, she said.", "It's quite safe. Every prop's checked on Mondays. I check them. I've got a hat."])
    P("digger", OD, 13, 17, "ch-digger", "Digger Lode", ["Drip. Hear it? Water, coming down through the rock, and every drop leaves a tiny speck of stone behind.", "Wait a thousand years and you've got a stone icicle about as long as your hand. I started this one off. I'll be sorry to miss the end."])
    P("wheeler", OD, 36, 17, "ch-miller", "Millrace Mags", ["Three wheels, one river. Each one takes a bit of the push out of the water, and hands it to a machine.", "The big wheels turn slowly but they're ever so strong. Put your hand on the wall. Feel that? The whole rock's humming."])
    P("fishy", OD, 37, 27, "ch-nut", "A man fishing in the dark", ["There's fish down here with no eyes. They don't need them. Nothing to see! They feel the water moving, all down their sides, instead.", "They still know when I'm coming. I think it's the sandwiches."])
    P("echo", OD, 5, 16, "ch-twin2", "Pim, who is talking to the tunnel", ["HELLO! *Hello.* YOU'RE SILLY! *You're silly.* ...It started it."], warm=True)
    P("lampgirl", OD, 31, 10, "ch-clockgirl", "A girl polishing a lamp", ["Two hundred and twelve lamps. When I've done the last one, the first one's dirty.", "I don't mind. When I'm finished, it's like I've switched on the stars."])
    P("sleeper", OD, 24, 30, "ch-carter", "Someone asleep standing up, next to a very big cog", ["*Zzzz... left a bit... zzzz... mind the... zzzz... not the CUSTARD...*"])
    P("curator", "in:museum", 3, 1, "ch-curator", "Doctor Almost, the curator", ["Welcome! The Upside-down Umbrella. The Square Wheel. The Silent Alarm Clock. And our finest: a chocolate teapot!", "Everybody laughs. But look at the next room, and the next. Every machine that works is standing on a pile of ones that nearly did."])
    P("visitor", "in:museum", 6, 5, "ch-shopper", "A visitor", ["I've been staring at this one for an hour. It's so clever. I can't work out what it does.", "L:I think that's the light switch."])
    P("mushroomer", "in:mushrooms", 4, 1, "ch-mush", "Aunt Morel", ["A mushroom's not a plant. It can't make its own food from light, so it doesn't need any. It eats old wood. Perfect, down here!", "The ones that glow are only showing off. You can't eat those. You can read by them, though."])
    P("den", "in:tinker", 3, 1, "ch-pigeon", "Old Cinder, who came down for a spanner", ["I came down here to fetch a spanner. That was forty years ago. It was very quiet, and there was a chair.", "L:Did you find the spanner?", "*He thinks for a long time. He looks under the cushion.", "...Well, I never."])
    C.board("board4", OD, 29, 12, ["*THE OLD WORKINGS. Up: the Hammer Yards. Left, along the river: the Lower Works. Round and round: everybody, the first time.", "*OLD BESS, the first engine in Clanghammer. She hasn't run for sixty years. There are three brass handles: FILL, LIGHT, OPEN. The bit that says which order has been eaten by something.", "*FIRST you need something to boil. THEN you need to boil it. THEN let it push. Honestly. It's not hard. Signed, Great-Gran."])
    # Old Bess: three handles, in the order that makes an engine go
    G = C.G; f = "city.bess"; iff, sett = G["iff"], G["sett"]; ran = {"flag": f + ".done"}
    C.thing("bess1", OD, 18, 28, "The handle marked LIGHT", [iff(ran, C.lines(None, ["*The fire's burning nicely. It smells of toast, for some reason."]), [iff({"flag": f + ".1"}, C.lines(None, ["*Lee turns it. A flame goes WHUP under the boiler, and the water starts to grumble."]) + [sett(**{f + ".2": True})], C.lines(None, ["*Click. Click. Nothing. There's no water in the boiler, and Old Bess is far too sensible to light a fire under an empty pot."]))])])
    C.thing("bess2", OD, 21, 28, "The handle marked FILL", [iff(ran, C.lines(None, ["*Glug, glug, glug. She's got plenty."]), C.lines(None, ["*Lee turns it. Glug, glug, glug. Water runs down a pipe and into the boiler."]) + [sett(**{f + ".1": True})])])
    C.thing("bess3", OD, 24, 28, "The handle marked OPEN", [iff(ran, C.lines(None, ["*Boom... hiss. Boom... hiss. The great beam rocks up and down, slow as breathing. Sixty years asleep, and she hasn't forgotten a thing."]), [iff({"flag": f + ".2"}, C.lines(None, ["*Lee turns it. Steam rushes into the tall iron tube and pushes. And pushes. Something enormous goes creeeeeeak...", "*BOOM. Hiss. BOOM. Hiss. The great green beam tips up, and tips down, and the wheel begins to turn. Dust falls off her like snow.", "*All along the tunnels, people come out of their doors. Nobody says anything. One old man takes off his hat.", "*And a little brass drawer pops open at the bottom, with sixty years of dust on it, and a prize in it."]) + [sett(**{f + ".done": True}), *C.gives([60, "gl-gyro"])], C.lines(None, ["*It turns, and there's a tiny sad puff of air. There's no steam in her yet."]))])]); C.finds.append(f + ".done")
    C.find("grotto", OD, 4, 5, "*The roof is covered in tiny blue lights, like a sky that somebody has pulled down close. Glow-worms. They're really baby flies, and they shine to catch their supper.", 30, "glint", "The end of the tunnel")
    C.find("landing", OD, 8, 14, "*Everything that anybody ever dropped down the hole in the market lands here. One glove. Nine buns. A purse.", 28)
    C.find("farbank", OD, 45, 10, "*Over the bridge and round the back of the miller's house, a chest, still wet. The river must have brought it.", 55, "ch-chest", "A wet chest")
    C.find("wheelfoot", OD, 43, 27, "*Down by the last wheel, going round and round on one paddle, is a shiny thing. Lee waits. Here it comes. Here it comes... missed. Here it comes... GOT it.", "gl-magnet")
    C.find("boneyard", OD, 33, 28, "*In the boiler of a dead machine, somebody has left their lunch. It's still warm, so somebody will be back.", "pasty")
    C.find("southhole", OD, 4, 30, "*The lowest place in the whole city. There's no more down. Scratched on the wall: MY SPOON BROKE HERE. And under it, on a little shelf, a chest.", 60, "ch-chest", "A chest at the bottom of everything")
    C.find("showcase", "in:museum", 0, 5, "*Down the side of the Machine For Finding Lost Coins: a lost coin. Several, in fact. So it nearly worked.", 22)
    C.wild(OD, "scree", 8, ["clay-delver", "glass-delver"])


def quests(C):
    # ---- hot pies: a delivery, with a puzzle in it ----
    C.quest("chpies", "Hot pies, cold tunnels", "piemaker", ["Three pies, ordered hot. And I've only got two legs, and one of them's asleep.", "They've got to get there HOT. A cold pie is just sad bread. But it's a long way, and there's a draught."],
        [dict(todo="Ask Ma Suds on the Cliff Terraces for something to keep the pies hot.", who="washer", talk=["Keep them hot? I've got tin foil hats, wet towels, and a thick woolly blanket. What do you fancy?"],
              ask=("What will keep a hot pie hot?", "The thick woolly blanket", ["The wet towel", "A nice cool breeze"], ["That's it. Wool's full of tiny pockets of air, and heat can't get through still air very fast.", "It doesn't MAKE anything warm, you know. It just stops the warm from getting away. Off you go!"], "Ooh, no. That'd cool it down in no time. Drying water carries heat off with it. That's why you shiver when you get out of the bath.")),
         dict(todo="Deliver three hot pies: Sal the rigger (the Hammer Yards), Miss Pinion (the school, on the top ledge of the Terraces) and Millrace Mags (the Old Workings, by the river).", parts=[
            dict(who="rigger", talk=["Still HOT! Look at that steam! I'm going to eat it standing up, and I'm not sharing it with that seagull.", "*The seagull has heard this before. The seagull is patient."]),
            dict(who="teacher", talk=["Class! What's this? It's a circle! And if I cut it like so, what have we got?", "*\"LUNCH!\" shouts the whole class."]),
            dict(who="wheeler", talk=["Hot pie! Down HERE! Do you know how long it's been since I had a hot pie? They're always cold by the second bridge.", "*She holds it for a while before she eats it. Just to feel it."])])],
        ["All three? Hot? With a BLANKET? I've been running! For eleven years I've been running!", "Take these. I made two too many. ...I made two too many on purpose."], [50, "pasty", "pasty"],
        ["I've bought a sheep. Well. I've bought a blanket, but I'm calling it Sheep."], yes="I'll take them")

    # ---- the runaway tea trolley: a chase through every district ----
    P = C.person
    P("dot", YD, 8, 10, "ch-dot", "Dot Sprocket, inventor (aged nine)", ["I'm building a new one. This one has a BRAKE. I'd never thought of a brake before. Isn't it funny, the things you don't think of?"])
    tr = dict(look="ch-trolley", name="Trundle")
    C.quest("chtrolley", "The trolley that wouldn't stop", "dot", ["Have you seen a tea trolley? It's got a little steam engine and two sugars. I made it! It brings you your tea all by itself!", "It's very, very good at going. I may have forgotten about stopping.", "It went THAT way. And then it went the other way. Please catch Trundle before the tea gets cold!"],
        [dict(todo="Catch Trundle the tea trolley, by the big hammer in the Hammer Yards. It's quick, but it runs out of puff.", at=(YD, 23, 17), flee=(17, 11, 32, 19), talk=["*GOT it! Lee holds on to the handle with both hands. Trundle stops. It pours him a cup of tea.", "L:Oh. Thank you very...", "*TOOT! Off it goes, straight through his legs, over the bridge, and away down to the Steam Market."], **tr),
         dict(todo="Trundle is loose among the stalls in the Steam Market. Corner it!", at=(MK, 30, 20), flee=(25, 17, 43, 24), talk=["*Got it again! Trundle rattles in Lee's arms like a kettle with a secret. He can't hold on for ever."], **tr, ask=("How does Lee stop something that only goes forwards?", "Stand a bucket over its chimney", ["Ask it nicely", "Race it"],
              ["*Fire needs air. No air, no fire. Lee creeps up with a bucket... lower... lower...", "*Trundle sneezes. The bucket shoots off like a cork, lands on a lamp-post, and the trolley rattles off up the long stair to the Terraces. UP the stair. Nobody can work out how.", "L:That nearly worked!"], "*Lee tries. Trundle gives him a biscuit and goes faster. But look: a little fire, a little boiler, a little chimney. What does a fire need, that Lee could take away?")),
         dict(todo="Trundle went up the long stair to the Cliff Terraces. Look on the wooden deck, on the bottom ledge.", at=(TR, 31, 31), talk=["*Trundle is at the very end of the deck, with nothing in front of it but sky. It backs up. It puffs. It's going to JUMP.", "L:No! Wait! What does that red tap do?"], **tr,
              ask=("The needle on the dial is right round in the red. What should Lee do?", "Open the tap and let the steam out", ["Put more coal on", "Sit on the lid"], ["*Hisssssssssss. Out comes the steam, in one long happy sigh. The needle goes down. The wheels go slower... and slower... and stop.", "*It was the steam pushing it along, all the time. Let the steam out, and there's no more push.", "*Trundle gives a very small toot. It sounds like somebody who's had a lovely day out and would like to go home now."], "*The needle creeps up. That's NOT helping! All that steam is squashed inside, pushing. How could it get out?"))],
        ["TRUNDLE! Look at you, you're covered in biscuits! Did you have a nice time?", "You let the steam out? Of COURSE! A tap to let it go! I'll put a big one on the side, and paint it red, and write STOP on it.", "Here, have my second-best thing. I've already had my best thing. It's him."], [70, "gl-tick"],
        ["Trundle's got a STOP tap now. He goes to the end of the yard and back. Mostly back."], yes="I'll catch it!")

    # ---- the crane that wouldn't lift: a repair; Hob joins ----
    C.recruit("hob", "Hob Girder", "Crane driver", "front", ["r.lift", "r.shield"], "build", "ch-hob", ("vanguard", ["might"], ["wits"]), short="Hob")
    P("hob", YD, 38, 24, "ch-hob", "Hob the crane driver", ["That's Big Marigold. She's a crane. I named her. She's yellow, and she's big.", "I named the seagull too. He's called Stop That."])
    C.quest("chcrane", "Big Marigold won't lift", "hob", ["Big Marigold won't lift. See that new wheel for the Old Workings? Every time I pick it up, her nose goes down and her bottom goes up. And so does mine.", "Her old iron weight fell in the gorge, and the rope's had it, and there's a wheel gone out of the pulley. I can't leave her. She'd be sad. Would you find me the bits?"],
        [dict(todo="Find three things for the crane: a heavy iron weight (the Old Workings), a strong rope (Ma Suds, on the Cliff Terraces) and a pulley wheel (Chester Nut, in the Steam Market).", parts=[
            dict(at=(OD, 28, 31), look="glint", name="A great lump of iron", talk=["*Among the dead machines there's a block of iron as big as Charlee. Lee pulls. Charlee pulls. It doesn't notice.", "L:Right. Lever.", "*He finds a long bar, and wedges it under, and leans on the far end. Up she comes, easy as anything, and into a cart. The cart does the rest."]),
            dict(who="washer", talk=["Rope? Take my number one line. It's held forty wet blankets in a gale, and once a visiting uncle.", "See how it's twisted? Lots of little threads, all wound round each other. One thread's nothing. A thousand can hold up a cow."]),
            dict(who="nuts", talk=["A pulley wheel! Best brass, one owner, hardly squeaks. For Marigold? Then it's free. She lifted my piano out of the baths.", "L:How did your piano get into the...", "We don't talk about it."])]),
         dict(todo="Take everything back to Hob, by the cranes in the Hammer Yards.", who="hob", talk=["You got them ALL? Rope's on. Wheel's on. Look at that, she's grinning.", "Now, the iron weight goes on her short arm, behind her. But how far back? That's the clever bit. Hop in. YOU'RE driving."], play="crane", lost=["No hurry. Marigold's not going anywhere. That's sort of the problem."])],
        ["*Far below, in the Old Workings, somebody shouts. Then there's a creak, and a splash, and another creak. The new wheel is turning.", "That wheel's been sat there for a year, and you did it before tea. Do you know what you are? You're a counterweight. You sit at the other end, and everybody goes up.", "This was Marigold's first pulley. She wants you to have it. I asked.", "And listen. You came back up with every single bit. So if that lamp of yours ever gets lit because YOU need somebody, I'm coming. With every steam cart in this Yard. I don't care how high up it is. I've got a crane.", C.G["sett"](**{"clanghammer.done": True})], [90, "gl-pulley"],
        ["Marigold's lifting like a dream. Go and see the wheel! It's in the river, in the Old Workings, by the first bridge."], yes="I'll find them", recruit="hob",
        join="Those grey ships only came for us because they thought nobody would notice. I'd like to live somewhere that notices. And a lighthouse must have LOADS of heavy things. Can I come? My sister's going to look after Marigold. I've written her a list. The crane, I mean. I wrote the crane a list.", join_later=["If you ever get a place of your own, and there's something in it that's too heavy... shout. I'll hear you. I've got very big ears."])

    # ---- the knocking in the pipes: a mystery; Wick joins ----
    C.recruit("wick", "Wick", "Lamplighter", "back", ["r.ember", "r.dash"], "scout", "ch-wick", ("skirmisher", ["nerve"], ["might"]))
    P("wick", "in:lamproom", 3, 3, "ch-wick", "Wick the lamplighter", ["I light every lamp in the Old Workings, and I put them all out again. Somebody has to be the last one in the dark. I don't mind it. It's only the light, having a rest."])
    C.quest("chknock", "Something is knocking", "wick", ["Shh. Did you hear it? No. Not now. It only does it morning and evening.", "Knock. Knock-knock. All along the Cliff Terraces, INSIDE the pipes. They say it's Old Tapper, the ghost of a miner who can't find his other boot.", "Everyone up there's frightened, and nobody's sleeping. I don't believe in ghosts. I believe in going to look. But I can't leave my lamps. Will you?"],
        [dict(todo="Ask about the knocking on the Cliff Terraces: Gran at Number Nine (third ledge), and Bubbles in the Great Laundry (second ledge).", parts=[
            dict(who="ninegran", talk=["Every morning, love, just when the heat comes on. Knock. Knock-knock. Then it stops, once the pipe's too hot to touch.", "And again at night, when the pipe's going cold. I always knock back. It's only polite."]),
            dict(who="laundress", talk=["Funny you should ask. I hang the towels on that pipe. In the morning, when it's cold, the end of the pipe just touches my chalk mark. By lunch it's gone PAST it. By a whole finger!", "L:The pipe moves?", "It doesn't move, silly. It's a pipe. ...Does it?"])]),
         dict(todo="Look at the tall pipes on the third ledge of the Cliff Terraces, on the right.", at=(TR, 40, 18), look="glint", name="The knocking pipe", talk=["*A long, long pipe, held to the wall by iron hoops. It's just warming up. Lee puts his hand on it, and waits, and listens.", "*Nothing. Nothing. Then the pipe gives a tiny jerk under his fingers.", "*KNOCK.", "*Charlee jumps straight into Lee's arms. Lee nearly jumps into Charlee's.", "L:Cold pipe, touching the mark. Hot pipe, past the mark. And it knocks when it's heating up, and when it's cooling down..."],
              ask=("So who is Old Tapper?", "The pipe itself, growing as it gets hot", ["A ghost with a hammer", "A very big mouse"], ["L:Metal gets a tiny bit bigger when it's hot! The pipe's so long that all the tiny bits add up. It gets stuck in the hoop, and pushes, and pushes...", "L:...and then it slips. KNOCK! And at night it cools down and shrinks, and does it all again.", "*Lee folds up his scarf and tucks it round the pipe, inside the hoop. He waits. The pipe slides, as smooth as butter.", "*Silence. Lovely, warm, ordinary silence. Then, from every window on the ledge: \"...Has it STOPPED?\""], "*Lee thinks about it. But a ghost or a mouse wouldn't care if the pipe was hot or cold. What happens to METAL when it heats up?")),],
        ["It's the PIPE? It gets longer when it's hot, and it knocks when it slips? Oh, that's so much better than a ghost.", "I'll go round tonight with a bag of old scarves, and do every hoop on the cliff. ...I might leave one. For Gran. She'll miss having someone to knock to.", "Take this lamp. It's the best one I've got. You went and looked. That's what a lamp is for.", "And if yours is ever lit for you, I'll see it. I always see them. I'll come."], [80, "gl-minerlamp"],
        ["Gran still knocks good night to the pipe. And I've left it just loose enough to answer."], yes="I'll go and look", recruit="wick",
        join="A lighthouse. That's just one lamp. One very, VERY big lamp. I've looked after two hundred and twelve little ones. I think I'm ready.", join_later=["If you ever find a light that needs looking after, will you tell me? I'd come. I'd run."])

    # ---- eleven lunches: something silly ----
    P("foreman", YD, 14, 10, "ch-liftman", "Under-foreman Crisp", ["Lunch is at twelve. Once. I've had it painted on the wall. I may have it painted on the hen."])
    C.quest("chhen", "Eleven lunches", "foreman", ["*PEEEEEEEP! A whistle blows. Everyone in the Yards puts down their tools.", "NO! It is NOT lunch time! That's the ELEVENTH lunch today! Nobody's done a stroke of work since breakfast. They can't bend over!", "There's something in the Whistle House. It pecks. I'm not going back in there. Would you?"],
        [dict(todo="Look in the Whistle House, over the bridge from the big hammer.", at=("in:whistle", 2, 1), look="ch-hen", name="Something in the Whistle House", talk=["*A hen is sitting on the whistle rope. She's fluffed up as big as a cushion. She glares at Lee.", "*She shuffles round to get comfy. The rope goes down. PEEEEEEEP!", "L:You've got eggs under there! You've picked the warmest place you could find.", "*She pecks his boot. There's a label round her neck. BRENDA. She's not cross. She's just very, very busy.", "L:We need to find you somewhere better. Somewhere warm, but not TOO warm."]),
         dict(todo="Find Brenda a warm nest. Ask Mr Crumble about his oven (Steam Market), Bath-master Olaf about his pools (Steam Market), and Bubbles about her laundry (Cliff Terraces).", parts=[
            dict(who="piemaker", talk=["A hen? In my OVEN? Lad. Think about what you're saying.", "*Lee thinks about what he's saying. He goes a bit pink."]),
            dict(who="bathman", talk=["Eggs in the pool? They'd drown, poor things! An egg breathes, you know. There are thousands of tiny holes in the shell. Also, there's a rule about splashing."]),
            dict(who="laundress", talk=["A hen on my towels? On the warm pipes? With eggs?", "*She thinks about it for a whole second.", "I've got a basket right here. I'll warm it up."])]),
         dict(todo="Tell Brenda. She's in the Whistle House, in the Hammer Yards.", at=("in:whistle", 2, 1), look="ch-hen", name="Brenda", talk=["*Brenda opens one eye."],
              ask=("Which is the best nest for eggs?", "The laundry: as warm as a hen", ["The pie oven: as hot as a pie", "The hot pool: as wet as a duck"], ["L:An egg needs to be about as warm as you are, for three whole weeks. Not hot. Just cuddled.", "*Brenda looks at the laundry basket. She looks at the soft towels. She steps in, very slowly, like a queen getting into a carriage.", "*Lee carries her, and nine eggs, and a basket, all the way up the Cliff Terraces. Nobody blows a whistle. Nobody dares."], "*Brenda gives him a look. It's a look that says: these are my CHILDREN. Try again."))],
        ["Listen. ...Nothing! No whistle! They're WORKING! Oh, it's the most beautiful sound in the world.", "*Just then, from a long way up the cliff, comes a noise. Cheep. Cheep cheep. Cheep cheep cheep cheep cheep cheep.", "...They've hatched, haven't they. *He blows his nose.* I'm not crying. It's the smoke. I made this for her, but it's too small. Would you know anybody it would fit?"], [60, "hat.ch-hardhat"],
        ["Nine chicks. I go up at lunch time. At TWELVE. Once. ...All right, twice."], yes="I'll look")

    C.thing("chicks", "in:laundry", 0, 2, "Brenda", ["*Brenda is sitting in a basket of warm towels, looking extremely pleased with herself.", "*Cheep. Cheep cheep. Nine small yellow faces look out from under her, all in a row. The smallest one looks at Charlee, and decides that he is its mum."], look="ch-nest", when={"flag": "quest.chhen.end"})
    C.thing("chick", YD, 13, 10, "The smallest chick", ["*Cheep. It has come all the way down the cliff to look for Charlee.", "*Charlee lies down, very slowly. The chick climbs up onto his nose, and goes to sleep. Nobody moves for quite a long time."], look="ch-chick", when={"flag": "quest.chhen.end"})
    C.thing("trundle", YD, 7, 10, "Trundle, with a tap", ["*TOOT. Trundle rolls up, stops all by itself, and pours Lee a cup of tea. There's a big red tap on its side. It says STOP.", "L:Two sugars, please.", "*It had already put them in."], look="ch-trolley", when={"flag": "quest.chtrolley.end"})


# how the old town's finished painting is joined to the city: <venv>/python tools/godlee/cities.py join clanghammer
JOIN = [dict(mid=CH, rims=True, patch=[(5, 18.3, 9.2, 22), (10.8, 18.8, 14, 22), (4.6, 1.2, 8.2, 3.6), (16.5, .2, 23, 2.4), (28.6, 12, 31.4, 14.2), (0, 12, 2.4, 14.4), (26, 16.8, 29, 18.6)],
             swaps=[("made/steamup", 12.8, 15.4, 1.6, "glEngine"), ("made/steamup", 17.7, 15.4, 1.6, "glEngine"), ("made/bunting:1", 13.4, 11.4, 5.2, "glEngine"), ("made/bunting:1", 5.4, 13.2, 5.2, "glEngine"), ("made/bunting:1", 21.2, 8.6, 5.2, "glEngine")], ways=[(29.4, 14.0, 32, 16.0), (0, 14.0, 2.6, 16.0)], src=(8.9, 13.9, 12.7, 16.6), stairs=[(9, 20, 11, 22)],
             things=[("made/steamlamp", 28.7, 14.1, 1), ("made/signpost", 28.2, 17.3, 1.5), ("made/steamlamp", 2.3, 14.1, 1), ("made/signpost", 2.3, 17.3, 1.4), ("made/steamlamp", 8.0, 20.3, 1), ("made/steamlamp", 11.0, 20.3, 1), ("made/signpost", 17.75, 20.1, 1.5)])]


# ---------------------------------------------------------------- drawings of its own (cityart.py asks for them)
def art(A):
    import math
    import numpy as np
    from PIL import Image, ImageDraw, ImageFilter
    shade, rgbof, INK, D = A.shade, A.rgbof, A.INK, ImageDraw.Draw
    IRON, STEEL, COPPER, BRASS, BRICK, WOOD = (78, 82, 92), (138, 146, 158), (196, 112, 62), (218, 170, 74), (168, 82, 58), (150, 102, 58)
    dim = lambda c, f: tuple(int(max(0, min(255, v * f))) for v in c[:3])

    def box(im, k, x0, y0, x1, y1, c, r=0, dark=.55, lite=1.25, line=4): shade(im, (x0 * k - 8, y0 * k - 8, x1 * k + 8, y1 * k + 8), c, lambda m: m.rounded_rectangle((x0 * k, y0 * k, x1 * k, y1 * k), int(r * k), fill=255), dark, lite, line)
    def oval(im, k, x0, y0, x1, y1, c, dark=.55, lite=1.3, line=4): shade(im, (x0 * k - 8, y0 * k - 8, x1 * k + 8, y1 * k + 8), c, lambda m: m.ellipse((x0 * k, y0 * k, x1 * k, y1 * k), fill=255), dark, lite, line)
    def poly(im, k, pts, c, dark=.55, lite=1.25, line=4): xs, ys = [p[0] for p in pts], [p[1] for p in pts]; shade(im, (min(xs) * k - 8, min(ys) * k - 8, max(xs) * k + 8, max(ys) * k + 8), c, lambda m: m.polygon([(x * k, y * k) for x, y in pts], fill=255), dark, lite, line)
    def bar(im, k, x0, y0, x1, y1, w, c):  # a beam or strut, lit along its top edge
        d = D(im); d.line((x0 * k, y0 * k, x1 * k, y1 * k), fill=INK, width=int((w + .05) * k)); d.line((x0 * k, y0 * k, x1 * k, y1 * k), fill=dim(c, .85), width=int(w * k)); d.line((x0 * k, (y0 - w * .18) * k, x1 * k, (y1 - w * .18) * k), fill=dim(c, 1.25), width=max(3, int(w * .3 * k)))
    def rivets(im, k, pts, c=(232, 206, 150), r=.03):
        for x, y in pts: D(im).ellipse(((x - r) * k, (y - r) * k, (x + r) * k, (y + r) * k), fill=c, outline=INK[:3], width=3)
    def glow(im, k, x, y, r, c, a=150):
        g = Image.new("RGBA", im.size, (*c, 0)); D(g).ellipse(((x - r) * k, (y - r) * k, (x + r) * k, (y + r) * k), fill=(*c, a)); im.alpha_composite(g.filter(ImageFilter.GaussianBlur(k * r * .32)))
    def puffs(im, k, at, a=170, c=(244, 246, 248)):
        g = Image.new("RGBA", im.size, (*c, 0)); d = D(g)
        for x, y, r in at: d.ellipse(((x - r) * k, (y - r) * k, (x + r) * k, (y + r) * k), fill=(*c, a))
        im.alpha_composite(g.filter(ImageFilter.GaussianBlur(k * .07)))
    def bricks(im, k, x0, y0, x1, y1, c=BRICK, h=.17, w=.36, seed=1):  # courses of brick over a filled shape
        r = np.random.default_rng(seed); d = D(im); j = 0; y = y0
        while y < y1 - .02:
            x = x0 - (w / 2 if j % 2 else 0)
            while x < x1:
                a, b = max(x, x0), min(x + w, x1)
                if b - a > .04: d.rectangle((a * k + 3, y * k + 3, b * k - 3, min(y + h, y1) * k - 3), fill=dim(c, .82 + r.random() * .36 - .22 * (y - y0) / (y1 - y0)))
                x += w
            y += h; j += 1
    def cogwheel(im, k, x, y, R, c, n=12, hole=.3, spokes=5, turn=0., line=4):
        pts = []
        for i in range(n * 4): a = turn + i / (n * 4) * math.tau; q = R if i % 4 in (0, 1) else R * .82; pts.append((x + math.cos(a) * q, y + math.sin(a) * q))
        poly(im, k, pts, c, .55, 1.3, line); d = D(im); d.ellipse(((x - R * .66) * k, (y - R * .66) * k, (x + R * .66) * k, (y + R * .66) * k), outline=dim(c, .5), width=max(4, int(R * .06 * k)))
        for i in range(spokes):
            a = turn + (i + .5) / spokes * math.tau; q = R * .43; d.ellipse(((x + math.cos(a) * q - R * .13) * k, (y + math.sin(a) * q - R * .13) * k, (x + math.cos(a) * q + R * .13) * k, (y + math.sin(a) * q + R * .13) * k), fill=dim(c, .3), outline=INK[:3], width=3)
        oval(im, k, x - R * hole * .6, y - R * hole * .6, x + R * hole * .6, y + R * hole * .6, dim(c, 1.15), line=3); oval(im, k, x - R * .07, y - R * .07, x + R * .07, y + R * .07, (60, 52, 48), line=2)
    def gauge(im, k, x, y, r, a=-.6):
        oval(im, k, x - r, y - r, x + r, y + r, BRASS); D(im).ellipse(((x - r * .75) * k, (y - r * .75) * k, (x + r * .75) * k, (y + r * .75) * k), fill=(246, 240, 222), outline=INK[:3], width=4)
        d = D(im); [d.line(((x + math.cos(t) * r * .55) * k, (y + math.sin(t) * r * .55) * k, (x + math.cos(t) * r * .7) * k, (y + math.sin(t) * r * .7) * k), fill=(60, 50, 44), width=5) for t in np.linspace(2.4, 7, 8)]; d.line((x * k, y * k, (x + math.cos(a) * r * .6) * k, (y + math.sin(a) * r * .6) * k), fill=(196, 48, 36), width=9)
    def pipe(im, k, x0, y0, x1, y1, w, c, joints=()):  # straight, up-and-down or across, with a shine along it and flanges
        x0, x1, y0, y1 = min(x0, x1), max(x0, x1), min(y0, y1), max(y0, y1); d = D(im); across = x1 - x0 > y1 - y0
        X0, Y0, X1, Y1 = (x0, y0 - w / 2, x1, y0 + w / 2) if across else (x0 - w / 2, y0, x0 + w / 2, y1)
        d.rectangle((X0 * k - 5, Y0 * k - 5, X1 * k + 5, Y1 * k + 5), fill=INK)
        n = 16
        for i in range(n):
            f = .5 + .85 * math.exp(-((i / (n - 1) - .3) / .22) ** 2) + .12 * (i / n)
            if across: d.rectangle((X0 * k, (Y0 + w * i / n) * k, X1 * k, (Y0 + w * (i + 1) / n) * k), fill=dim(c, f))
            else: d.rectangle(((X0 + w * i / n) * k, Y0 * k, (X0 + w * (i + 1) / n) * k, Y1 * k), fill=dim(c, f))
        for j in joints:
            b = (j - .09, y0 - w * .68, j + .09, y0 + w * .68) if across else (x0 - w * .68, j - .09, x0 + w * .68, j + .09)
            box(im, k, *b, dim(c, 1.05), .02); q = w * .5; rivets(im, k, [(j, y0 - q), (j, y0 + q)] if across else [(x0 - q, j), (x0 + q, j)])
    def hub(im, k, x, y, r, c=(190, 52, 40)):  # a valve wheel
        d = D(im); d.ellipse(((x - r) * k, (y - r) * k, (x + r) * k, (y + r) * k), outline=INK[:3], width=int(r * .42 * k)); d.ellipse(((x - r * .94) * k, (y - r * .94) * k, (x + r * .94) * k, (y + r * .94) * k), outline=c, width=int(r * .28 * k))
        for i in range(3): a = i * math.pi / 3 + .3; d.line(((x - math.cos(a) * r * .8) * k, (y - math.sin(a) * r * .8) * k, (x + math.cos(a) * r * .8) * k, (y + math.sin(a) * r * .8) * k), fill=c, width=int(r * .2 * k))
        oval(im, k, x - r * .2, y - r * .2, x + r * .2, y + r * .2, BRASS, line=2)

    @A.thing(1.6, 5.6)
    def chimney(im, d, k, col="a8523a"):
        c = rgbof(col); poly(im, k, [(.42, 1.0), (1.18, 1.0), (1.36, 5.5), (.24, 5.5)], c)
        for i in range(25):
            y = 1.05 + i * .178; x0, x1 = .45 - (y - 1) * .04, 1.15 + (y - 1) * .04; bricks(im, k, x0, y, x1, y + .17, c, .17, .3, i)
        q = Image.new("RGBA", im.size, (0, 0, 0, 0)); D(q).polygon([(1.0 * k, 1 * k), (1.18 * k, 1 * k), (1.36 * k, 5.5 * k), (1.02 * k, 5.5 * k)], fill=(30, 14, 20, 110)); im.alpha_composite(q)
        for y in (1.6, 4.4): box(im, k, .36 - (y - 1) * .03, y, 1.24 + (y - 1) * .03, y + .13, (92, 92, 100), .02)
        box(im, k, .3, .82, 1.3, 1.08, dim(c, 1.1), .04); D(im).ellipse((.46 * k, .82 * k, 1.14 * k, .98 * k), fill=(40, 28, 28)); puffs(im, k, [(.8, .66, .2), (.95, .42, .22), (1.18, .24, .18)], 150, (214, 212, 210))

    @A.thing(6, 1.3)
    def pipeh(im, d, k, col="c4703e"):  # a great pipe slung across the street
        pipe(im, k, 0, .5, 6, .5, .56, rgbof(col), (.4, 2.1, 3.9, 5.6)); q = D(im)
        for x in (1.2, 4.8): q.line((x * k, 0, x * k, .25 * k), fill=INK, width=12)
        for x in (2.1, 3.9): puffs(im, k, [(x, .98, .1), (x + .1, 1.12, .12)], 120)

    @A.thing(6, 2)
    def pipes3(im, d, k, _="1"):  # three pipes side by side, all different
        for y, w, c, j in ((.3, .36, (88, 132, 122), (.8, 3.1, 5.3)), (.82, .5, COPPER, (1.5, 4.2)), (1.4, .3, (150, 92, 70), (.5, 2.6, 4.9))): pipe(im, k, 0, y, 6, y, w, c, j)
        hub(im, k, 3.1, .82, .26); puffs(im, k, [(1.5, 1.2, .12), (1.62, 1.02, .1)], 120)

    @A.thing(3.2, 9.6)
    def screw(im, d, k, _="1"):  # an Archimedes screw: a great spiral in an open iron trough, lifting water from the canal to the pipe at the top
        for x in (.62, 2.58): bar(im, k, x, 9.3, x, 1.2, .2, IRON)
        box(im, k, .8, 1.3, 2.4, 9.5, (62, 74, 84), .3); n = 9
        for i in range(n):  # the spiral: each turn a bright copper blade with water sitting on it
            y = 1.75 + i * .84; poly(im, k, [(.86, y + .5), (2.34, y), (2.34, y + .34), (.86, y + .84)], COPPER, .5, 1.35); poly(im, k, [(.95, y + .40), (2.22, y - .02), (2.22, y + .08), (.95, y + .52)], (96, 190, 212), .85, 1.25, 2)
        q = Image.new("RGBA", im.size, (0, 0, 0, 0)); D(q).rectangle((2.05 * k, 1.5 * k, 2.38 * k, 9.4 * k), fill=(16, 22, 36, 90)); D(q).rectangle((.98 * k, 1.5 * k, 1.1 * k, 9.4 * k), fill=(255, 255, 255, 60)); im.alpha_composite(q)
        for y in (3.4, 5.9, 8.4): box(im, k, .5, y, 2.7, y + .2, STEEL, .03); rivets(im, k, [(.66, y + .1), (2.54, y + .1)], r=.04)
        pipe(im, k, 1.6, 1.5, 3.1, 1.5, .4, COPPER, (2.7,)); cogwheel(im, k, 1.6, .85, .78, BRASS, 12, .3, 4); box(im, k, .5, 1.5, 2.7, 1.74, STEEL, .04)
        puffs(im, k, [(.7, 9.35, .16), (1.2, 9.45, .2), (2.0, 9.45, .2), (2.55, 9.35, .15)], 200, (214, 240, 246))

    @A.thing(1.4, 4.6)
    def lockgate(im, d, k, _="1"):  # a pair of lock gates seen from the bank: thick timbers, iron straps and a walkway along the top
        box(im, k, .12, .1, 1.28, .62, (150, 144, 138), .04); box(im, k, .12, 4.0, 1.28, 4.5, (150, 144, 138), .04)
        for i in range(8): box(im, k, .38, .55 + i * .44, 1.02, .97 + i * .44, dim(WOOD, .8 + .12 * (i % 2)), .02)
        for y in (1.0, 2.2, 3.4): box(im, k, .3, y, 1.1, y + .14, IRON, .02); rivets(im, k, [(.42, y + .07), (.98, y + .07)], r=.035)
        bar(im, k, .7, .3, .7, 4.2, .12, dim(WOOD, 1.2)); hub(im, k, .7, 2.3, .26)
        for y in (1.6, 2.9): puffs(im, k, [(1.12, y, .1), (1.24, y + .14, .09)], 190, (214, 240, 246))

    @A.thing(4.4, 1.9)
    def barge(im, d, k, col="3a7a86"):  # a coal barge with a little painted cabin
        c = rgbof(col); poly(im, k, [(.1, .85), (.5, 1.6), (3.9, 1.6), (4.3, .85)], c); poly(im, k, [(.05, .76), (4.35, .76), (4.24, .98), (.16, .98)], (206, 72, 52)); q = D(im)
        for i in range(9): x = 1.5 + i * .26; oval(im, k, x, .42 + .12 * ((i * 7) % 3), x + .42, .86 + .1 * ((i * 5) % 2), (54, 52, 60), line=2)
        box(im, k, .45, .2, 1.42, .84, (226, 190, 96), .05); box(im, k, .36, .1, 1.5, .28, (150, 56, 48), .04); box(im, k, .6, .42, .84, .66, (150, 204, 220), .03); box(im, k, 1.02, .4, 1.24, .82, (96, 60, 44), .02); q.line((1.3 * k, .14 * k, 1.3 * k, 0), fill=INK, width=16)
        for x in (.9, 1.9, 2.9, 3.5): oval(im, k, x, 1.1, x + .28, 1.38, (238, 226, 196), line=2)
        puffs(im, k, [(.4, 1.62, .14), (1.4, 1.7, .16), (2.6, 1.7, .16), (3.8, 1.62, .14)], 190, (206, 236, 246))

    @A.thing(3, 3)
    def pipewall(im, d, k, _="1"):  # a clump of standing pipes with a gauge and a valve
        for x, y0, w, c in ((.35, .5, .3, COPPER), (.95, .1, .42, (96, 136, 126)), (1.65, .7, .5, COPPER), (2.45, .3, .34, (150, 92, 70))): pipe(im, k, x, y0, x, 2.92, w, c, (y0 + .3, 2.3)); oval(im, k, x - w / 2, y0 - w * .3, x + w / 2, y0 + w * .3, dim(c, 1.1))
        pipe(im, k, .35, 1.4, 2.45, 1.4, .24, (150, 92, 70), (.7, 2.1)); gauge(im, k, 1.65, 1.42, .32); hub(im, k, .95, 1.95, .27); box(im, k, .08, 2.8, 2.92, 2.98, (96, 88, 84), .03)

    @A.thing(1.3, 2)
    def vent(im, d, k, _="1"):
        puffs(im, k, [(.62, .95, .3), (.8, .6, .28), (.52, .36, .22), (.9, .28, .16)], 165); pipe(im, k, .65, 1.05, .65, 1.8, .4, COPPER, (1.5,)); poly(im, k, [(.32, 1.05), (.98, 1.05), (.86, 1.24), (.44, 1.24)], dim(COPPER, 1.15)); box(im, k, .2, 1.72, 1.1, 1.94, IRON, .03)

    @A.thing(1, 2.5)
    def steamlamp(im, d, k, _="1"):
        glow(im, k, .5, .55, .3, (255, 214, 120), 150); bar(im, k, .5, .9, .5, 2.4, .1, IRON); box(im, k, .28, 2.24, .72, 2.44, IRON, .05); box(im, k, .38, 1.55, .62, 1.66, IRON, .03)
        poly(im, k, [(.26, .3), (.74, .3), (.64, .86), (.36, .86)], (255, 226, 138), .9, 1.12); poly(im, k, [(.5, .04), (.82, .32), (.18, .32)], (60, 96, 88)); q = D(im); q.line((.5 * k, .32 * k, .5 * k, .86 * k), fill=INK, width=7); box(im, k, .32, .84, .68, .93, IRON, .02)

    @A.thing(3, 3.6)
    def forge(im, d, k, _="1"):  # a brick hearth under a hood, with the fire showing
        poly(im, k, [(.7, 1.25), (2.3, 1.25), (1.9, .1), (1.1, .1)], (104, 92, 90)); box(im, k, 1.05, .02, 1.95, .2, (86, 80, 82), .02); box(im, k, .2, 1.2, 2.8, 3.5, dim(BRICK, .8), .06); bricks(im, k, .24, 1.25, 2.76, 3.46, BRICK)
        shade(im, (.6 * k, 1.5 * k, 2.4 * k, 3.1 * k), (255, 148, 44), lambda m: (m.pieslice((.65 * k, 1.55 * k, 2.35 * k, 3.25 * k), 180, 360, fill=255), m.rectangle((.65 * k, 2.4 * k, 2.35 * k, 3.0 * k), fill=255)), .75, 1.2, 8); q = D(im)
        for x, h, c in ((.95, .75, (255, 98, 26)), (1.3, 1.05, (255, 176, 48)), (1.68, .85, (255, 128, 30)), (2.02, .7, (255, 100, 26)), (1.48, .7, (255, 238, 150))): q.polygon([((x - .2) * k, 2.86 * k), (x * k, (2.9 - h) * k), ((x + .2) * k, 2.86 * k)], fill=c)
        for i in range(8): oval(im, k, .72 + i * .2, 2.72, .92 + i * .2, 2.92, ((58, 46, 46), (210, 70, 24))[i % 2], line=2)
        glow(im, k, 1.5, 2.4, .8, (255, 160, 60), 70); box(im, k, .1, 3.0, 2.9, 3.2, (118, 110, 108), .04); box(im, k, .45, 1.2, 2.55, 1.36, IRON, .02)

    @A.thing(7, 6)
    def hammer(im, d, k, _="1"):  # the great tilt-hammer: a cam lifts it, its own weight drops it
        box(im, k, .2, 5.3, 6.8, 5.9, (112, 106, 104), .05); box(im, k, .75, 4.35, 2.1, 5.45, IRON, .06); box(im, k, .5, 4.1, 2.35, 4.45, STEEL, .05); box(im, k, .95, 3.9, 1.9, 4.14, (255, 150, 50), .06, .85, 1.25); glow(im, k, 1.42, 4.0, .62, (255, 160, 60), 120)
        for x in (3.5, 4.7): bar(im, k, x, 5.6, x, 1.0, .34, WOOD)
        bar(im, k, 3.2, .95, 5.0, .95, .4, WOOD); bar(im, k, 3.5, 4.6, 4.7, 2.6, .18, dim(WOOD, .85)); bar(im, k, 1.4, 2.35, 6.3, 3.15, .4, dim(WOOD, 1.12))
        box(im, k, .72, 1.35, 2.1, 3.35, IRON, .1); box(im, k, .6, 3.0, 2.22, 3.4, STEEL, .06); rivets(im, k, [(.95, 1.6), (1.85, 1.6), (.95, 2.75), (1.85, 2.75)], r=.06); q = D(im); q.line((.82 * k, 2.0 * k, 2.0 * k, 2.0 * k), fill=BRASS, width=14)
        oval(im, k, 3.88, 2.5, 4.36, 2.98, BRASS); cogwheel(im, k, 6.0, 4.2, .92, IRON, 8, .34, 4); [box(im, k, x, 5.15, x + .2, 5.45, STEEL, .02) for x in (3.4, 4.6)]

    @A.thing(5, 5)
    def wheel(im, d, k, how="wet"):  # a waterwheel, seen a little from the side ("dry": not in the water yet)
        for a in range(16): t = a / 16 * math.tau; x, y = 2.5 + math.cos(t) * 2.1, 2.5 + math.sin(t) * 2.1; bar(im, k, 2.5 + math.cos(t) * 1.72, 2.5 + math.sin(t) * 1.72, 2.5 + math.cos(t + .06) * 2.4, 2.5 + math.sin(t + .06) * 2.4, .2, dim(WOOD, .82))
        q = D(im)
        for r, w, c in ((2.2, .2, dim(WOOD, .8)), (1.72, .16, dim(WOOD, 1.05))): q.ellipse(((2.5 - r) * k, (2.5 - r) * k, (2.5 + r) * k, (2.5 + r) * k), outline=INK[:3], width=int((w + .06) * k)); q.ellipse(((2.5 - r + .03) * k, (2.5 - r + .03) * k, (2.5 + r - .03) * k, (2.5 + r - .03) * k), outline=c, width=int(w * k))
        for a in range(4): t = a / 4 * math.pi + .2; bar(im, k, 2.5 - math.cos(t) * 1.75, 2.5 - math.sin(t) * 1.75, 2.5 + math.cos(t) * 1.75, 2.5 + math.sin(t) * 1.75, .17, WOOD)
        oval(im, k, 2.12, 2.12, 2.88, 2.88, IRON); oval(im, k, 2.34, 2.34, 2.66, 2.66, BRASS)
        for x, y in () if how == "dry" else ((.55, 3.6), (1.0, 4.2), (1.7, 4.65), (2.6, 4.8), (3.4, 4.6)): puffs(im, k, [(x, y, .16), (x + .2, y + .1, .12)], 190, (206, 236, 246))

    @A.thing(6, 7)
    def gantry(im, d, k, col="c8902e"):  # an iron crane: a braced tower, a long arm, a block and hook, a weight on the short end
        c = rgbof(col); box(im, k, 1.6, 6.5, 4.0, 6.95, (112, 106, 104), .05)
        for x0, x1 in ((1.9, 2.35), (3.7, 3.25)): bar(im, k, x0, 6.6, x1, 1.9, .2, c)
        for i in range(5): y = 6.3 - i * .88; w = .82 - i * .06; bar(im, k, 2.8 - w, y, 2.8 + w - .06, y - .84, .09, dim(c, .85)); bar(im, k, 2.8 + w, y, 2.8 - w + .06, y - .84, .09, dim(c, .85))
        bar(im, k, .35, 1.75, 5.7, 1.35, .24, c); bar(im, k, 2.8, .4, 5.4, 1.32, .08, IRON); bar(im, k, 2.8, .4, .7, 1.68, .08, IRON); bar(im, k, 2.8, .35, 2.8, 1.6, .16, c)
        box(im, k, .1, 1.72, 1.15, 2.7, IRON, .05); rivets(im, k, [(.3, 1.95), (.95, 1.95), (.3, 2.48), (.95, 2.48)], r=.05); box(im, k, 2.25, 1.75, 3.4, 2.65, (120, 58, 44), .06); box(im, k, 2.45, 1.95, 3.0, 2.35, (190, 224, 232), .03, .8, 1.1)
        q = D(im); q.line((5.3 * k, 1.4 * k, 5.3 * k, 3.6 * k), fill=INK, width=10); oval(im, k, 5.08, 1.18, 5.52, 1.62, BRASS); box(im, k, 5.12, 3.5, 5.48, 3.95, IRON, .06); q.arc((5.12 * k, 3.86 * k, 5.5 * k, 4.4 * k), 300, 200, fill=INK, width=22); q.arc((5.14 * k, 3.88 * k, 5.48 * k, 4.38 * k), 300, 200, fill=STEEL, width=12)

    @A.thing(2, 1.7)
    def cart(im, d, k, load="coal"):
        c = {"coal": (52, 50, 58), "hot": (255, 138, 44), "ore": (168, 104, 74), "scrap": STEEL, "pies": (222, 164, 88), "moss": (96, 142, 84)}[load]; r = np.random.default_rng(len(load))
        for i in range(16): x, y, s = r.uniform(.4, 1.6), r.uniform(.3, .62), r.uniform(.12, .2); oval(im, k, x - s, y - s * .8, x + s, y + s * .8, dim(c, r.uniform(.85, 1.15)), line=3)
        if load == "hot": glow(im, k, 1, .4, .6, (255, 160, 60), 110)
        poly(im, k, [(.1, .56), (1.9, .56), (1.66, 1.28), (.34, 1.28)], (104, 88, 84)); box(im, k, .05, .5, 1.95, .66, IRON, .03); q = D(im); [q.line((x * k, .68 * k, (1 + (x - 1) * .8) * k, 1.26 * k), fill=dim(IRON, .8), width=10) for x in (.55, 1, 1.45)]
        for x in (.55, 1.45): oval(im, k, x - .24, 1.14, x + .24, 1.62, IRON); oval(im, k, x - .08, 1.3, x + .08, 1.46, BRASS, line=2)

    def rails(im, k, w, h, across):
        q = D(im)
        for i in range(int((w if across else h) / .5)):
            t = .12 + i * .5; b = (t, .12, t + .22, .88) if across else (.12, t, .88, t + .22); q.rectangle([v * k for v in b], fill=(84, 62, 48), outline=(56, 40, 34), width=4)
        for t in (.28, .68):
            b = (0, t, w, t + .08) if across else (t, 0, t + .08, h); q.rectangle([v * k for v in b], fill=(150, 156, 166), outline=(60, 58, 64), width=4)
    @A.thing(4, 1)
    def railh(im, d, k, _="1"): rails(im, k, 4, 1, True)
    @A.thing(1, 4)
    def railv(im, d, k, _="1"): rails(im, k, 1, 4, False)

    @A.thing(2, 2)
    def cog(im, d, k, col="8a5a3c"): cogwheel(im, k, 1, 1, .96, rgbof(col), 12, .34, 5, .1)
    @A.thing(3, 2.2)
    def cogs(im, d, k, _="1"): cogwheel(im, k, 2.1, 1.15, .86, (142, 92, 62), 12, .32, 5, .2); cogwheel(im, k, .82, 1.35, .74, (112, 118, 128), 10, .34, 4); cogwheel(im, k, 1.5, 1.72, .42, BRASS, 8, .36, 4, .3)

    @A.thing(3, 2)
    def heap(im, d, k, load="coal"):
        c = {"coal": (56, 54, 62), "ore": (172, 100, 70), "slag": (126, 122, 126), "sand": (212, 178, 122)}[load]; r = np.random.default_rng(5)
        for j in range(7):
            y = 1.72 - j * .22
            for i in range(9 - j): s = r.uniform(.15, .24); x = 1.5 + (i - (8 - j) / 2) * .3 + r.uniform(-.06, .06); oval(im, k, x - s, y - s * .85, x + s, y + s * .7, dim(c, r.uniform(.8, 1.2)), .5, 1.4, 3)

    @A.thing(1.5, 1.2)
    def anvil(im, d, k, _="1"): box(im, k, .45, .72, 1.05, 1.15, WOOD, .04); poly(im, k, [(.05, .28), (1.4, .2), (1.4, .42), (1.05, .5), (1.0, .72), (.5, .72), (.46, .5), (.3, .46)], STEEL); box(im, k, .62, .06, 1.16, .2, (255, 150, 50), .03, .85, 1.2)
    @A.thing(1.5, 1)
    def ingots(im, d, k, _="1"):
        glow(im, k, .75, .5, .5, (255, 160, 60), 120)
        for x, y in ((.1, .6), (.55, .6), (1.0, .6), (.32, .32), (.78, .32)): poly(im, k, [(x + .06, y), (x + .38, y), (x + .44, y + .28), (x, y + .28)], (255, 146, 50) if x < .6 else (222, 90, 40), .8, 1.25, 3)

    @A.thing(7, 7.4)
    def kettle(im, d, k, _="1"):  # the Big Kettle: a tea shop in a copper kettle as big as a house
        puffs(im, k, [(6.3, 1.5, .3), (6.45, 1.0, .34), (6.2, .55, .3), (6.6, .4, .24)], 190); q = D(im)
        q.arc((1.5 * k, .15 * k, 5.1 * k, 4.6 * k), 188, 352, fill=INK, width=int(.42 * k)); q.arc((1.55 * k, .2 * k, 5.05 * k, 4.55 * k), 188, 352, fill=(112, 70, 44), width=int(.32 * k)); q.arc((1.68 * k, .3 * k, 4.95 * k, 4.5 * k), 200, 300, fill=(162, 112, 72), width=int(.08 * k))
        poly(im, k, [(5.2, 4.6), (6.15, 1.95), (6.75, 1.95), (6.62, 2.3), (5.9, 5.2)], COPPER, .6, 1.3); oval(im, k, 6.05, 1.8, 6.85, 2.14, dim(COPPER, .55))
        shade(im, (.2 * k, 1.7 * k, 6.2 * k, 6.9 * k), COPPER, lambda m: m.ellipse((.35 * k, 1.85 * k, 6.05 * k, 7.0 * k), fill=255), .42, 1.5, 7)
        hi = Image.new("RGBA", im.size, (255, 226, 180, 0)); D(hi).ellipse((1.0 * k, 2.3 * k, 2.3 * k, 4.6 * k), fill=(255, 226, 180, 120)); im.alpha_composite(hi.filter(ImageFilter.GaussianBlur(k * .22)))
        q = D(im); [q.arc((.35 * k, (y - 1.0) * k, 6.05 * k, (y + .5) * k), 14, 166, fill=(120, 60, 36), width=9) for y in (3.1, 4.55)]; rivets(im, k, [(.75 + i * .4, 3.36 + math.sin(i / 12 * math.pi) * .22) for i in range(13)], (244, 190, 130), .045)
        box(im, k, .5, 6.1, 5.9, 7.3, dim(BRICK, .8), .05); bricks(im, k, .55, 6.15, 5.85, 7.26, BRICK); shade(im, (1.9 * k, 1.5 * k, 4.6 * k, 2.4 * k), dim(COPPER, 1.1), lambda m: m.ellipse((1.95 * k, 1.62 * k, 4.45 * k, 2.32 * k), fill=255)); oval(im, k, 2.95, 1.2, 3.45, 1.72, BRASS)
        shade(im, (2.5 * k, 4.9 * k, 3.95 * k, 7.35 * k), (118, 44, 38), lambda m: (m.pieslice((2.6 * k, 5.0 * k, 3.8 * k, 6.2 * k), 180, 360, fill=255), m.rectangle((2.6 * k, 5.6 * k, 3.8 * k, 7.28 * k), fill=255)), .7, 1.2, 9); q = D(im); q.line((3.2 * k, 5.05 * k, 3.2 * k, 7.26 * k), fill=(70, 26, 24), width=8); q.ellipse((3.5 * k, 6.2 * k, 3.64 * k, 6.34 * k), fill=BRASS)
        for x in (1.35, 4.95): oval(im, k, x - .42, 4.0, x + .42, 4.84, BRASS); q = D(im); q.ellipse(((x - .32) * k, 4.1 * k, (x + .32) * k, 4.74 * k), fill=(255, 226, 140), outline=INK[:3], width=5); q.line((x * k, 4.1 * k, x * k, 4.74 * k), fill=INK, width=7); q.line(((x - .32) * k, 4.42 * k, (x + .32) * k, 4.42 * k), fill=INK, width=7)

    @A.thing(5, 4.4)
    def organ(im, d, k, _="1"):  # the steam organ
        for i, h in enumerate((1.5, 2.0, 2.5, 2.95, 3.2, 2.95, 2.5, 2.0, 1.5)):
            x = .75 + i * .44; pipe(im, k, x, 3.4 - h, x, 3.4, .32, BRASS if i % 2 else COPPER, ()); poly(im, k, [(x - .2, 3.4 - h), (x + .2, 3.4 - h), (x + .13, 3.54 - h), (x - .13, 3.54 - h)], dim(BRASS, 1.1), line=3); D(im).ellipse(((x - .1) * k, 2.9 * k, (x + .1) * k, 3.04 * k), fill=(56, 34, 28))
        puffs(im, k, [(1.7, .75, .2), (2.55, .22, .2), (2.75, .1, .14), (3.4, .7, .18)], 150); box(im, k, .2, 3.0, 4.8, 4.3, (134, 48, 44), .08); box(im, k, .45, 3.2, 4.55, 3.5, (246, 236, 210), .02, .9, 1.05); q = D(im)
        for i in range(20): q.line(((.45 + i * .205) * k, 3.2 * k, (.45 + i * .205) * k, 3.5 * k), fill=(90, 70, 60), width=4)
        for i in range(19):
            if i % 7 not in (2, 6): q.rectangle(((.6 + i * .205) * k, 3.2 * k, (.7 + i * .205) * k, 3.38 * k), fill=(40, 30, 32))
        for x in (.7, 1.9, 3.1, 4.3): oval(im, k, x - .2, 3.7, x + .2, 4.1, BRASS, line=3)
        gauge(im, k, 2.5, 3.9, .28)

    @A.thing(3, 5.4)
    def lift(im, d, k, _="1"):  # a cage on a cable, between two rails
        for x in (.4, 2.6): bar(im, k, x, 5.3, x, .5, .16, IRON)
        for y in (1.2, 2.2): bar(im, k, .4, y, 2.6, y, .08, dim(IRON, .85))
        bar(im, k, .25, .5, 2.75, .5, .24, (150, 60, 44)); q = D(im); q.line((1.5 * k, .6 * k, 1.5 * k, 2.8 * k), fill=INK, width=12); cogwheel(im, k, 1.5, .62, .52, BRASS, 10, .3, 4); box(im, k, .6, 2.75, 2.4, 5.2, (86, 66, 52), .04, .6, 1.1)
        box(im, k, .74, 3.0, 2.26, 5.05, (58, 48, 46), .02, .8, 1.1); glow(im, k, 1.5, 3.35, .42, (255, 212, 120), 150)
        for i in range(6): bar(im, k, .82 + i * .27, 3.0, .82 + i * .27, 5.05, .05, BRASS)
        box(im, k, .5, 2.6, 2.5, 2.88, (170, 66, 48), .05); box(im, k, .5, 5.02, 2.5, 5.32, IRON, .03); box(im, k, 1.1, 2.3, 1.9, 2.62, (240, 226, 190), .03, .9, 1.05); q = D(im); q.polygon([(1.25 * k, 2.52 * k), (1.36 * k, 2.38 * k), (1.47 * k, 2.52 * k)], fill=(60, 120, 80)); q.polygon([(1.55 * k, 2.4 * k), (1.66 * k, 2.54 * k), (1.77 * k, 2.4 * k)], fill=(180, 60, 46))

    @A.thing(1, 3)
    def ladder(im, d, k, _="1"):
        for x in (.22, .78): bar(im, k, x, 0, x, 3, .11, WOOD)
        for i in range(9): bar(im, k, .22, .2 + i * .33, .78, .2 + i * .33, .08, dim(WOOD, 1.15))

    @A.thing(4, 3.4)
    def isopod(im, d, k, _="1"):  # a bronze woodlouse, the town's favourite statue
        c = (168, 126, 70); box(im, k, .3, 2.5, 3.7, 3.32, (142, 136, 130), .05); box(im, k, .15, 2.36, 3.85, 2.6, (164, 158, 150), .04); box(im, k, 1.4, 2.78, 2.6, 3.12, BRASS, .03)
        for i in range(7): x = .72 + i * .42; bar(im, k, x, 2.0, x - .1, 2.4, .08, dim(c, .7))
        for i in range(8): x = .35 + i * .4; h = 1.35 * math.sin((i + 1.6) / 10.2 * math.pi) + .35; shade(im, (x * k - 9, (2.25 - h) * k - 9, (x + .62) * k + 9, 2.3 * k), dim(c, .9 + .05 * (i % 2)), lambda m: m.pieslice((x * k, (2.25 - h) * k, (x + .62) * k, (2.25 + h * .75) * k), 180, 360, fill=255), .5, 1.45)
        oval(im, k, 3.1, 1.5, 3.72, 2.22, dim(c, 1.05)); oval(im, k, 3.42, 1.68, 3.54, 1.8, (40, 30, 24), line=2); q = D(im)
        for a in ((3.55, 1.6, 3.85, 1.1), (3.45, 1.55, 3.55, .95)): q.line([v * k for v in a], fill=INK, width=20); q.line([v * k for v in a], fill=dim(c, 1.2), width=10)

    @A.thing(1.8, 4.2)
    def streetclock(im, d, k, _="1"):
        bar(im, k, .9, 1.6, .9, 4.0, .16, (52, 84, 78)); box(im, k, .5, 3.84, 1.3, 4.14, (52, 84, 78), .04); cogwheel(im, k, .9, .92, .86, BRASS, 16, .3, 5); q = D(im); q.ellipse((.28 * k, .3 * k, 1.52 * k, 1.54 * k), fill=(248, 242, 224), outline=INK[:3], width=8)
        for i in range(12): a = i / 12 * math.tau; q.line(((.9 + math.cos(a) * .48) * k, (.92 + math.sin(a) * .48) * k, (.9 + math.cos(a) * .56) * k, (.92 + math.sin(a) * .56) * k), fill=INK, width=9)
        q.line((.9 * k, .92 * k, 1.2 * k, .72 * k), fill=INK, width=16); q.line((.9 * k, .92 * k, .78 * k, .44 * k), fill=INK, width=11)

    @A.thing(8, 6.2)
    def bess(im, d, k, _="1"):  # Old Bess, the first engine: fire under a boiler, a piston, and a great rocking beam
        g = (66, 112, 92); box(im, k, .2, 5.5, 7.8, 6.1, (110, 104, 102), .05); box(im, k, .5, 3.6, 2.9, 5.6, g, .5); gauge(im, k, 1.7, 4.4, .36); box(im, k, 1.0, 5.0, 2.4, 5.55, (60, 48, 46), .08); [D(im).line(((1.15 + i * .22) * k, 5.08 * k, (1.15 + i * .22) * k, 5.5 * k), fill=(150, 90, 60), width=8) for i in range(6)]
        pipe(im, k, 1.7, 2.6, 1.7, 3.65, .34, COPPER, (3.1,)); pipe(im, k, 1.7, 2.6, 3.0, 2.6, .34, COPPER, (2.4,)); box(im, k, 2.7, 2.4, 3.5, 5.5, IRON, .06); rivets(im, k, [(2.86, 2.6 + i * .52) for i in range(6)] + [(3.34, 2.6 + i * .52) for i in range(6)], r=.04); bar(im, k, 3.1, 2.4, 3.1, 1.35, .1, STEEL)
        poly(im, k, [(4.0, 5.5), (5.3, 5.5), (4.9, 1.7), (4.4, 1.7)], (150, 142, 134)); bricks(im, k, 4.3, 2.2, 5.0, 5.4, (168, 158, 148), .3, .5, 3)
        poly(im, k, [(2.5, .8), (4.65, .35), (6.9, 1.35), (6.9, 1.8), (4.65, 1.55), (2.5, 1.35)], g); oval(im, k, 4.35, .7, 4.95, 1.3, BRASS); [oval(im, k, x, y, x + .24, y + .24, BRASS, line=2) for x, y in ((2.95, .95), (6.5, 1.45))]
        bar(im, k, 6.62, 1.6, 6.3, 3.6, .14, STEEL); cogwheel(im, k, 6.3, 4.2, 1.28, (128, 66, 50), 18, .3, 6)

    @A.thing(1.6, 1.3)
    def mushrooms(im, d, k, _="1"):  # foxfire: toadstools that shine in the dark
        for x, y, r in ((.45, .75, .3), (1.05, .55, .38), (1.3, .95, .22), (.75, 1.0, .18)): glow(im, k, x, y, r * .8, (120, 240, 200), 110); box(im, k, x - r * .22, y, x + r * .22, y + r * .9, (206, 226, 210), .03, .8, 1.1, 3); shade(im, ((x - r) * k - 8, (y - r) * k - 8, (x + r) * k + 8, y * k + 14), (112, 224, 190), lambda m: m.pieslice(((x - r) * k, (y - r * .9) * k, (x + r) * k, (y + r * .9) * k), 180, 360, fill=255), .75, 1.25, 3)
    @A.thing(5, 3.4)
    def pool(im, d, k, col="ffc470"): [glow(im, k, 2.5, 1.7, r, rgbof(col), 34) for r in (.5, .8, 1.05)]
    @A.thing(4, 2)
    def glowworms(im, d, k, _="1"):
        r = np.random.default_rng(9)
        for _i in range(60): x, y = r.uniform(.2, 3.8), r.uniform(.15, 1.85); s = r.uniform(.02, .045); glow(im, k, x, y, s * 2.4, (110, 236, 255), 120) if _i % 3 == 0 else None; D(im).ellipse(((x - s) * k, (y - s) * k, (x + s) * k, (y + s) * k), fill=(206, 255, 250))

    @A.thing(1.6, 2.2)
    def signpost(im, d, k, _="1"):
        bar(im, k, .8, .3, .8, 2.1, .13, WOOD)
        for y, s, c in ((.3, 1, (228, 206, 160)), (.72, -1, (206, 178, 126)), (1.14, 1, (228, 206, 160))): poly(im, k, [(.8 - s * .62, y), (.8 + s * .5, y), (.8 + s * .74, y + .16), (.8 + s * .5, y + .32), (.8 - s * .62, y + .32)], c, .8, 1.1); D(im).line(((.8 - .42) * k, (y + .16) * k, (.8 + .36) * k, (y + .16) * k), fill=(92, 66, 46), width=9)

    def shelf(im, k, w, h, rows):  # an empty set of shelves; returns where each row's things stand
        box(im, k, .06, .1, w - .06, h - .04, (112, 76, 48), .04, .7, 1.1); ys = [.1 + (h - .2) * (i + 1) / rows for i in range(rows)]; box(im, k, .16, .2, w - .16, h - .12, (66, 44, 32), .02, .85, 1.05); [box(im, k, .1, y - .08, w - .1, y + .02, WOOD, .01) for y in ys]; return [y - .08 for y in ys]
    @A.thing(3, 2)
    def pies(im, d, k, _="1"):  # a counter of pies
        for y, xs in zip(shelf(im, k, 3, 2, 2), ((.5, 1.17, 1.84, 2.5), (.5, 1.17, 1.84, 2.5))):
            for x in xs: poly(im, k, [(x - .28, y - .2), (x + .28, y - .2), (x + .2, y), (x - .2, y)], (196, 128, 66), line=3); shade(im, ((x - .34) * k, (y - .5) * k, (x + .34) * k, (y - .1) * k), (232, 178, 100), lambda m: m.pieslice(((x - .3) * k, (y - .42) * k, (x + .3) * k, (y + .02) * k), 180, 360, fill=255), .75, 1.2, 3)
    @A.thing(3, 2.3)
    def clockwall(im, d, k, seed="1"):  # clocks, none of them agreeing
        r = np.random.default_rng(int(seed)); box(im, k, .06, .1, 2.94, 2.24, (104, 72, 50), .04, .75, 1.1)
        for x, y, q in ((.55, .6, .36), (1.4, .5, .3), (2.3, .66, .42), (.85, 1.5, .44), (1.75, 1.35, .32), (2.5, 1.65, .34)):
            oval(im, k, x - q, y - q, x + q, y + q, (BRASS, COPPER, STEEL, (120, 52, 46))[int(r.integers(4))], line=3); e = D(im); e.ellipse(((x - q * .8) * k, (y - q * .8) * k, (x + q * .8) * k, (y + q * .8) * k), fill=(248, 242, 224), outline=INK[:3], width=4)
            for l, w in ((.45, 12), (.68, 8)): a = r.uniform(0, 6.28); e.line((x * k, y * k, (x + math.cos(a) * q * l) * k, (y + math.sin(a) * q * l) * k), fill=INK, width=w)
    @A.thing(3, 2)
    def lampshelf(im, d, k, seed="1"):
        r = np.random.default_rng(int(seed)); ys = shelf(im, k, 3, 2, 2)
        for y in ys:
            for x in (.5, 1.0, 1.5, 2.0, 2.5): c = ((255, 220, 120), (255, 170, 90), (150, 230, 210), (240, 240, 220))[int(r.integers(4))]; glow(im, k, x, y - .32, .2, c, 120); box(im, k, x - .14, y - .46, x + .14, y - .12, c, .05, .85, 1.15, 3); box(im, k, x - .17, y - .12, x + .17, y, BRASS, .02, line=3); poly(im, k, [(x, y - .64), (x + .17, y - .44), (x - .17, y - .44)], IRON, line=3)
    @A.thing(3, 2)
    def jars(im, d, k, _="1"):
        r = np.random.default_rng(4)
        for y in shelf(im, k, 3, 2, 3):
            for i in range(7): x = .4 + i * .37; h = r.uniform(.24, .4); c = ((196, 108, 62), (92, 140, 150), (222, 190, 120), (150, 72, 72), (110, 140, 90))[int(r.integers(5))]; box(im, k, x - .13, y - h, x + .13, y, c, .05, .7, 1.3, 3); box(im, k, x - .1, y - h - .07, x + .1, y - h + .01, BRASS, .01, line=2)
    @A.thing(2, 1.8)
    def tub(im, d, k, col="8ac0c8"):  # a copper of hot water and suds
        puffs(im, k, [(.6, .3, .18), (1.1, .2, .16), (1.45, .36, .15)], 150); poly(im, k, [(.12, .72), (1.88, .72), (1.68, 1.66), (.32, 1.66)], COPPER); oval(im, k, .1, .45, 1.9, 1.0, dim(COPPER, 1.1)); oval(im, k, .22, .52, 1.78, .93, rgbof(col), .85, 1.2, 3); [box(im, k, x, 1.6, x + .16, 1.76, IRON, .02, line=3) for x in (.4, 1.44)]
        for x, y, q in ((.6, .68, .16), (.85, .74, .12), (1.3, .7, .17), (1.1, .64, .1)): oval(im, k, x - q, y - q * .8, x + q, y + q * .7, (244, 248, 250), .88, 1.05, 2)
    @A.thing(3, 2.2)
    def blackboard(im, d, k, _="1"):
        box(im, k, .06, .1, 2.94, 1.9, WOOD, .03); box(im, k, .2, .24, 2.8, 1.76, (48, 78, 66), .01, .9, 1.1); e = D(im); w = (236, 240, 230)
        for x, r, n in ((.75, .26, 10), (1.5, .44, 16)): e.ellipse(((x - r) * k, (.95 - r) * k, (x + r) * k, (.95 + r) * k), outline=w, width=9); [e.line(((x + math.cos(i / n * math.tau) * r) * k, (.95 + math.sin(i / n * math.tau) * r) * k, (x + math.cos(i / n * math.tau) * (r + .07)) * k, (.95 + math.sin(i / n * math.tau) * (r + .07)) * k), fill=w, width=9) for i in range(n)]
        [e.line((2.15 * k, y * k, 2.62 * k, y * k), fill=w, width=8) for y in (.6, .8, 1.0, 1.2)]; box(im, k, .5, 1.84, 2.5, 1.98, dim(WOOD, 1.15), .01, line=3)
    @A.thing(3, 2.3)
    def pigeonholes(im, d, k, _="1"):  # nest boxes, most of them full
        ys = shelf(im, k, 3, 2.3, 3); r = np.random.default_rng(6); [box(im, k, x - .03, .18, x + .03, 2.2, WOOD, .01, line=2) for x in (.75, 1.5, 2.25)]
        for y in ys:
            for x in (.42, 1.12, 1.88, 2.6):
                if r.random() < .78: c = ((150, 158, 176), (206, 206, 210), (128, 118, 126))[int(r.integers(3))]; oval(im, k, x - .22, y - .3, x + .16, y, c, .7, 1.2, 3); oval(im, k, x + .04, y - .46, x + .24, y - .24, dim(c, .85), .7, 1.2, 3); poly(im, k, [(x + .23, y - .38), (x + .32, y - .34), (x + .23, y - .31)], (230, 160, 70), line=2)

    @A.thing(2.4, 1.6)
    def basket(im, d, k, _="1"):  # a basket of warm washing
        for x, y, r, c in ((.7, .6, .4, (238, 232, 218)), (1.3, .45, .45, (150, 190, 214)), (1.75, .65, .36, (228, 168, 150))): oval(im, k, x - r, y - r * .7, x + r, y + r * .7, c, .75, 1.1)
        poly(im, k, [(.25, .7), (2.15, .7), (1.9, 1.5), (.5, 1.5)], (190, 140, 84)); q = D(im); [q.line((.3 * k, y * k, 2.1 * k, y * k), fill=(130, 88, 48), width=7) for y in (.9, 1.1, 1.3)]; [q.line((x * k, .74 * k, (1.2 + (x - 1.2) * .8) * k, 1.46 * k), fill=(150, 104, 58), width=7) for x in (.6, 1.0, 1.4, 1.8)]

    @A.thing(1.2, 1.2)
    def hen(im, d, k, _="1"):  # Brenda
        c = (184, 92, 52); q = D(im); [q.line((x * k, .95 * k, x * k, 1.14 * k), fill=(224, 164, 60), width=12) for x in (.5, .68)]; poly(im, k, [(.02, .22), (.3, .5), (.3, .85), (.1, .6)], dim(c, .7)); oval(im, k, .12, .42, .92, 1.02, c); oval(im, k, .66, .16, 1.0, .66, dim(c, 1.1)); shade(im, (.24 * k, .55 * k, .7 * k, .9 * k), dim(c, .8), lambda m: m.ellipse((.28 * k, .58 * k, .66 * k, .86 * k), fill=255), .7, 1.2, 3)
        poly(im, k, [(.96, .36), (1.16, .44), (.96, .5)], (240, 180, 60), line=3); [oval(im, k, x, .05, x + .13, .22, (206, 48, 40), line=2) for x in (.7, .8, .9)]; oval(im, k, .92, .5, 1.02, .66, (206, 48, 40), line=2); q = D(im); q.ellipse((.84 * k, .31 * k, .93 * k, .4 * k), fill=(30, 22, 20))

    @A.thing(3, 5.4)
    def waterfall(im, d, k, _="1"):  # the mill race going over the edge: a bright lip, then long falling threads that fade into mist
        lay = Image.new("RGBA", im.size, (0, 0, 0, 0)); q = D(lay); r = np.random.default_rng(6)
        q.polygon([(0, .15 * k), (1.5 * k, .05 * k), (2.2 * k, .5 * k), (2.6 * k, 5.3 * k), (.9 * k, 5.3 * k), (.55 * k, 2.1 * k), (0, 2.05 * k)], fill=(74, 158, 184, 255))
        for i in range(46):
            t = r.random(); x0, x1 = .75 + t * 1.4, .95 + t * 1.6; y = .25 + r.random() * 3.6; h = .5 + r.random() * 1.2; f = lambda v: x0 + (x1 - x0) * (v / 5)
            q.line((f(y) * k, y * k, f(y + h) * k, (y + h) * k), fill=((226, 246, 250), (150, 212, 228), (52, 126, 158))[i % 3] + (225,), width=int(r.integers(8, 20)))
        q.line((1.2 * k, .24 * k, 1.6 * k, .24 * k, 2.1 * k, .62 * k), fill=(240, 252, 254, 255), width=22); a = np.array(lay).astype(np.float32); yy = np.arange(a.shape[0])[:, None] / a.shape[0]
        xx = np.arange(a.shape[1])[None, :] / a.shape[1]; a[..., 3] *= np.clip((1.02 - yy) / .42, 0, 1) * np.clip(np.maximum((xx - .1) / .3, (yy - .38) / .06), 0, 1); im.alpha_composite(Image.fromarray(a.astype(np.uint8), "RGBA").filter(ImageFilter.GaussianBlur(3))); puffs(im, k, [(1.2, 4.6, .4), (1.9, 4.8, .45), (2.5, 4.5, .3)], 90, (214, 236, 244))

    @A.thing(6.2, 2.9)
    def lanterns(im, d, k, _="1"):  # a string of lamps between two posts, lit
        for x in (.1, 6.0): bar(im, k, x, .05, x, 2.8, .1, WOOD); box(im, k, x - .1, 2.7, x + .12, 2.86, IRON, .02)
        q = D(im); q.line([((.1 + i * .295) * k, (.12 + .5 * (1 - ((i - 10) / 10) ** 2)) * k) for i in range(21)], fill=(226, 206, 164), width=8)
        for i in range(7): x = .45 + i * .85; y = .16 + .45 * (1 - ((x - 3) / 3) ** 2); glow(im, k, x, y + .32, .3, (255, 206, 110), 130); oval(im, k, x - .15, y + .1, x + .15, y + .5, ((255, 206, 104), (250, 160, 92), (255, 232, 160))[i % 3], .85, 1.12, 3); box(im, k, x - .08, y + .04, x + .08, y + .13, IRON, .02, line=2)

    @A.thing(8, 6.2)
    def bessfire(im, d, k, _="1"):  # laid over Old Bess when she's running: fire in the grate, steam, and a shine on her
        glow(im, k, 1.7, 5.25, .75, (255, 140, 40), 190); q = D(im)
        for i in range(6): x = 1.12 + i * .22; h = .3 + .12 * (i % 3); q.polygon([((x - .09) * k, 5.52 * k), (x * k, (5.52 - h) * k), ((x + .09) * k, 5.52 * k)], fill=(255, (150, 200, 110)[i % 3], 50))
        puffs(im, k, [(3.1, 1.0, .3), (3.4, .65, .34), (3.0, .35, .28), (3.7, .3, .24), (1.7, 2.3, .22), (1.45, 2.0, .2)], 180); glow(im, k, 6.3, 4.2, .9, (255, 220, 150), 60)

    @A.thing(2, 3)
    def steamwhistle(im, d, k, _="1"):  # the Yards' whistle: a great brass pipe with a mouth, and the rope that sounds it
        pipe(im, k, .8, 1.7, .8, 2.85, .3, COPPER, (2.2,)); pipe(im, k, .8, .55, .8, 1.35, .62, BRASS, (.7,)); poly(im, k, [(.4, 1.35), (1.2, 1.35), (1.08, 1.75), (.52, 1.75)], dim(BRASS, .9)); box(im, k, .5, 1.36, 1.1, 1.5, (44, 34, 30), .02); oval(im, k, .5, .34, 1.1, .72, dim(BRASS, 1.1)); puffs(im, k, [(1.35, 1.3, .16), (1.55, 1.15, .2)], 150)
        bar(im, k, .8, .3, 1.7, .3, .08, IRON); q = D(im); q.line((1.66 * k, .32 * k, 1.66 * k, 2.3 * k), fill=INK, width=20); q.line((1.66 * k, .32 * k, 1.66 * k, 2.3 * k), fill=(214, 186, 134), width=11); oval(im, k, 1.52, 2.25, 1.8, 2.55, (196, 62, 48)); box(im, k, .45, 2.78, 1.15, 2.96, IRON, .03)

    @A.thing(2, 2)
    def pool2(im, d, k, col="8ad0d0"):  # a warm pool let into the floor, with a tiled edge and a duck
        box(im, k, .03, .06, 1.97, 1.95, rgbof(col), .16, .8, 1.15); q = D(im); [q.line((x * k, .1 * k, x * k, 1.9 * k), fill=dim(rgbof(col), .7), width=4) for x in np.arange(.25, 1.9, .25)]; [q.line((.08 * k, y * k, 1.92 * k, y * k), fill=dim(rgbof(col), .7), width=4) for y in np.arange(.3, 1.9, .25)]
        box(im, k, .24, .28, 1.76, 1.74, (64, 158, 184), .12, .8, 1.2); q = D(im); [q.arc(((x - .16) * k, (y - .06) * k, (x + .16) * k, (y + .08) * k), 190, 350, fill=(206, 240, 246), width=8) for x, y in ((.55, .6), (1.3, .75), (.8, 1.1), (1.45, 1.35), (.5, 1.5))]
        oval(im, k, .95, 1.2, 1.3, 1.45, (250, 206, 66), line=3); oval(im, k, 1.18, 1.05, 1.38, 1.26, (252, 214, 84), line=3); poly(im, k, [(1.36, 1.14), (1.48, 1.18), (1.36, 1.2)], (236, 130, 44), line=2); puffs(im, k, [(.5, .3, .16), (.75, .16, .14), (1.5, .3, .15)], 130)

    @A.thing(3, 3)
    def squarewheel(im, d, k, _="1"):  # it nearly worked
        box(im, k, .3, 2.6, 2.7, 2.95, (150, 142, 134), .04); poly(im, k, [(1.5, .1), (2.75, 1.35), (1.5, 2.6), (.25, 1.35)], dim(WOOD, .9)); poly(im, k, [(1.5, .5), (2.35, 1.35), (1.5, 2.2), (.65, 1.35)], (92, 118, 146)); bar(im, k, .95, .8, 2.05, 1.9, .13, WOOD); bar(im, k, 2.05, .8, .95, 1.9, .13, WOOD); oval(im, k, 1.25, 1.1, 1.75, 1.6, BRASS); box(im, k, 1.05, 2.66, 1.95, 2.88, (244, 232, 200), .02, .95, 1.03, 3)

    @A.thing(.7, .7)
    def chick(im, d, k, _="1"):
        q = D(im); [q.line((x * k, .52 * k, x * k, .66 * k), fill=(232, 150, 50), width=9) for x in (.3, .42)]; oval(im, k, .1, .24, .54, .58, (252, 214, 84), line=3); oval(im, k, .32, .06, .62, .36, (254, 224, 104), line=3); poly(im, k, [(.6, .18), (.69, .22), (.6, .26)], (236, 130, 44), line=2); D(im).ellipse((.48 * k, .16 * k, .54 * k, .22 * k), fill=(30, 22, 20))

    @A.thing(1.7, 1.7)
    def nest(im, d, k, _="1"):  # Brenda in a basket of warm towels, and nine chicks
        im.alpha_composite(A.made("made/hen"[5:]).resize((int(1.15 * k), int(1.15 * k)), Image.LANCZOS), (int(.28 * k), 0)); q = D(im)
        oval(im, k, .1, .78, 1.6, 1.2, (240, 236, 226)); box(im, k, .1, .98, 1.6, 1.62, (190, 142, 82), .14); q = D(im)
        for y in (1.12, 1.28, 1.44): q.line((.14 * k, y * k, 1.56 * k, y * k), fill=(134, 94, 50), width=7)
        for i in range(12): q.line(((.2 + i * .12) * k, 1.02 * k, (.2 + i * .12) * k, 1.58 * k), fill=(150, 106, 58), width=5)
        for i in range(9): x = .12 + i * .165; y = .84 + .05 * (i % 2); oval(im, k, x, y, x + .19, y + .19, (252, 216, 88), line=2); q = D(im); q.ellipse(((x + .05) * k, (y + .06) * k, (x + .085) * k, (y + .1) * k), fill=(30, 22, 20)); q.polygon([((x + .1) * k, (y + .1) * k), ((x + .14) * k, (y + .12) * k), ((x + .1) * k, (y + .14) * k)], fill=(236, 130, 44))

    @A.thing(1.6, 2.6)
    def valve(im, d, k, _="1"):  # a fat heating pipe with a great red wheel on it
        pipe(im, k, .8, .1, .8, 2.45, .72, COPPER, (.35, 2.1)); hub(im, k, .8, 1.15, .58); box(im, k, .42, 1.78, 1.18, 2.02, (244, 232, 200), .02, .95, 1.03, 3); q = D(im); [q.line((.5 * k, y * k, 1.1 * k, y * k), fill=(92, 66, 46), width=6) for y in (1.86, 1.94)]; box(im, k, .2, 2.36, 1.4, 2.56, IRON, .03)

    @A.thing(1.6, 4.4)
    def steamup(im, d, k, _="1"):  # steam off the top of a tall boiler: its foot is the boiler's, so it's drawn in front of whatever the boiler is
        puffs(im, k, [(.8, 1.35, .24), (.68, 1.0, .3), (.95, .72, .32), (.7, .42, .26), (1.05, .32, .2)], 185)

    @A.thing(1.7, 2)
    def trolley(im, d, k, _="1"):  # Trundle, a tea trolley with a boiler and ideas of its own
        puffs(im, k, [(.42, .3, .16), (.3, .12, .12)], 170); pipe(im, k, .42, .4, .42, .9, .14, IRON, ()); box(im, k, .16, .8, .74, 1.5, COPPER, .12); gauge(im, k, .45, 1.08, .17); box(im, k, .7, 1.0, 1.6, 1.1, WOOD, .02); box(im, k, .1, 1.42, 1.6, 1.58, WOOD, .02); [bar(im, k, x, 1.05, x, 1.5, .06, BRASS) for x in (.82, 1.52)]
        oval(im, k, .88, .7, 1.3, 1.02, (238, 232, 220)); poly(im, k, [(1.28, .84), (1.46, .72), (1.42, .84), (1.28, .92)], (238, 232, 220), line=3); box(im, k, 1.36, .88, 1.52, 1.0, (92, 140, 190), .02, line=3); box(im, k, .9, 1.24, 1.44, 1.42, (222, 164, 88), .05, line=3)
        for x in (.42, 1.3): oval(im, k, x - .22, 1.5, x + .22, 1.94, IRON); oval(im, k, x - .07, 1.65, x + .07, 1.79, BRASS, line=2)
        q = D(im); [q.ellipse((x * k, 1.16 * k, (x + .06) * k, 1.24 * k), fill=(30, 26, 26)) for x in ()]
