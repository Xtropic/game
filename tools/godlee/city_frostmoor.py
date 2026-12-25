"""Frostmoor, grown into a medium town on the cold steppe (Part 6, g64 on). Two districts:
  The Winter Market, north:  the frozen river is the high street. Stalls stand on the ice; gers, storehouses and booths crowd both banks.
  The Ring Camp, west:       the herders' winter camp, set out in a ring as camps were long ago, with pens like a maze, a horse line,
                             the eagle hunters' rock and a snowy wood.
The market's river runs down to the camp, so the old camp, the market and the ring make one big loop. Drawn and wired by cities.py.
Inspired by winter life in Mongolia, and checked: every ger door faces south; the stove stands in the middle; guests step over the
doorstep, never on it. The edges are deep snowdrifts (the soft white of "cloud", with no drop under it: cliff=0) with clumps of "tree" (snowy pines here, and solid), never "pines", which
the game lets Lee walk through."""
import math

FM, MK, RC = "gl-frostmoor", "gl-fm-market", "gl-fm-ring"
STORE, FARM, BARN, T2 = "frostmoor/storehouse", "greyford/farmhouse", "greyford/barn", "spirecamp/tent_b"
DOOR = {STORE: .35, FARM: .72, BARN: .68, T2: .66}
GER = lambda trim, size="ger": f"made/{size}:{trim}"  # its trim's colour
TEA, BASKET, POTS, COAL = "cloudspire/cut_teastall", "cloudspire/cut_basketstall", "clanghammer/stall_pots", "clanghammer/stall_coal"

FOLK = {k.replace("_", "-"): v for k, v in dict(  # everyone dressed for the cold
    fm_batu=dict(of="rc-yangchen", hue=170, skin=140, battle=True, boots=("a8623a", .815)), fm_nomin=dict(of="rc-solongo", hue=-25, light=.9), fm_tsend=dict(of="rc-saran", hue=0, light=.95, flip=1), fm_cook=dict(of="oyun", hue=-25),
    fm_sukh=dict(of="pasang", hue=0, light=.9), fm_singer=dict(of="rc-yangchen", hue=110, skin=140, h=1.95, boots=("7a5236", .815)), fm_carver=dict(of="rc-yangchen", hue=-30, h=1.85, boots=("8a6a4a", .815)), fm_granny1=dict(of="oyun", hue=150, skin=140), fm_granny2=dict(of="oyun", hue=255, skin=140),
    fm_woman1=dict(of="rc-haldis", hue=0), fm_woman2=dict(of="rc-solongo", hue=-60, h=1.8), fm_felter=dict(of="oyun", hue=60, skin=140), fm_trader=dict(of="pasang", hue=-40, skin=140), fm_lama=dict(of="rc-lungten", hue=0),
    fm_eagler1=dict(of="pasang", hue=25, light=.9), fm_eagler2=dict(of="rc-eagler", hue=-15, light=.9), fm_herder1=dict(of="rc-saran", hue=25, light=.9), fm_herder2=dict(of="pasang", hue=15, light=.8), fm_horse=dict(of="rc-yangchen", hue=20, light=.85, h=1.9, boots=("6e4c34", .815)),
    fm_kid1=dict(of="rc-yangchen", hue=-15, h=1.2, boots=("9a6440", .815)), fm_kid2=dict(of="rc-yangchen", hue=-60, h=1.25, boots=("7a5a6a", .815)), fm_kid3=dict(of="rc-flick", hue=-20, h=1.2), fm_kid4=dict(of="rc-beachkid", hue=20, h=1.25), fm_boy=dict(of="rc-yangchen", hue=60, h=1.5, boots=("8a6242", .815)),
    fm_odval=dict(of="rc-saran", hue=0, light=1.15), fm_sled=dict(of="rc-haldis", hue=25), fm_aslak=dict(of="pasang", hue=-25, light=1.05),
    fm_yak=dict(of="cs-yak", hue=-5, light=.75, head=0, h=1.6), fm_yakback=dict(of="cs-yak", hue=-5, light=.75, head=0, h=1.6, flip=1), fm_yak2=dict(of="cs-yak", hue=0, light=.5, head=0, h=1.65), fm_yak3=dict(of="cs-yak", hue=8, light=1.3, head=0, h=1.5), fm_calf=dict(of="cs-yak", hue=8, light=1.25, head=0, h=.8), fm_goat=dict(of="cs-goat", h=1.1), fm_goat2=dict(of="cs-goat", tint="6e4c34", light=.7, head=0, h=1.0), fm_chest=dict(of="cs-chest")).items()}
for _v in FOLK.values(): _v.pop("erase", None)


def lane(m, c, w, *pts):
    """A way w tiles wide through the given corners."""
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        n = max(abs(x1 - x0), abs(y1 - y0), 1); x, y = x0, y0
        for i in range(n + 1):
            nx, ny = round(x0 + (x1 - x0) * i / n), round(y0 + (y1 - y0) * i / n)
            for px, py in ((x, y), (nx, y), (nx, ny)): m.rect(px, py, min(m.w - 1, px + w - 1), min(m.h - 1, py + w - 1), c)
            x, y = nx, ny


def houses(m):
    """m.house, but the pines are cleared to make room for it first."""
    def h(p, x, y, w, **k):
        for yy in range(y - k.get("deep", 3) + 1, y + 1):
            for xx in range(x, x + w):
                if m.g[yy][xx] == "T": m.put(xx, yy, "*")
        door = .5 if p.startswith("made/") else DOOR[p.split("|")[0]]; dx = min(x + w - 1, int(x + w * door))
        if m.g[y + 1][dx] == "T": m.put(dx, y + 1, ".")
        m.house(p, x, y, w, door=door, **k)
    return h


def grove(C, m, *keep):
    """Pines wherever nobody goes: snow more than a step from every path, house and person becomes wood, except inside the boxes in keep."""
    near = {(a["x"], a["y"]) for a in C.actors if a["map"] == m.id}; old = [r[:] for r in m.g]
    for y in range(m.h):
        for x in range(m.w):
            if old[y][x] != "*" or any(x0 <= x <= x1 and y0 <= y <= y1 for x0, y0, x1, y1 in keep): continue
            if all(old[j][i] in "*TR" and (i, j) not in near for j in range(max(0, y - 1), min(m.h, y + 2)) for i in range(max(0, x - 1), min(m.w, x + 2))): m.put(x, y, "T")


def hills(m, trees, wood=(0, 0, -1, -1)):
    """Turns the pines nobody walks among into open snowy hills with clumps of trees left standing. trees: how much of it stays wood."""
    for y in range(m.h):
        for x in range(m.w):
            if m.g[y][x] == "T" and not (wood[0] <= x <= wood[2] and wood[1] <= y <= wood[3]) and math.sin(x * .55 + 1.3 * math.sin(y * .4)) + math.sin(y * .62 + 1.1 * math.sin(x * .33) + 2) + .5 * math.sin(x * 2.1 + y * 1.7) > 4 * trees - 2: m.put(x, y, "~")


def sw(C, who, after, before, flag="glHounds"):
    """Lines that change once something in the story has happened (the sled-hounds are home)."""
    who = f"{C.pid}-{who}" if who else None; return C.G["iff"]({"flag": flag}, C.lines(who, after), C.lines(who, before))


def tide(C, who, before, after, gather, end, flag):
    """What someone notices about the grey ships, as the story goes on: before `flag`, after it, while the lands gather (g100 on), and when it's over (g108 on)."""
    iff, L = C.G["iff"], lambda t: C.lines(f"{C.pid}-{who}", t)
    return iff({"stage": ["g108", "g109", "g110"]}, L(end), [iff({"stage": [f"g{i}" for i in range(100, 108)]}, L(gather), [iff({"flag": flag}, L(after), L(before))])])


def build(C):
    C.place("frostmoor", "Frostmoor", land="frostmoor", region="frost")
    C.item("aaruul", name="Dried curds", heal=.25, text="Milk curds, dried on the roof till they're as hard as pebbles. Suck, don't bite. They last all winter.")
    C.item("milktea", name="Salty milk tea", heal=.35, text="Hot, milky and salty. The first sip is a surprise. The second is a hug.")
    C.charm("gl-anklebone", slot="charm", name="Lucky ankle bone", mods={"finesse": 1, "nerve": 1}, note="A sheep's ankle bone has four sides: horse, camel, sheep and goat. Horse is the lucky one.")
    C.charm("gl-khadag", slot="charm", name="Blue silk scarf", mods={"presence": 1, "heart": 1}, note="Blue like the sky. You give it with both hands, to show you mean it.")
    C.charm("gl-horsehair", slot="charm", name="Horsehair bow string", mods={"heart": 2}, note="It sang to a yak once, and she listened.")
    C.charm("gl-postbell", slot="charm", name="The post rider's spare bell", mods={"finesse": 2}, note="Ting, ting, ting. It means: somebody's coming, and they're in a hurry. Put the kettle on.")
    market(C); ring(C); ways(C); quests(C); looks(C); sent(C); guide(C)


SNOW = {"cloud": ((236, 242, 250), .85, 1.06), "path": ((186, 170, 150), .6, 1.0), "cobble": ((170, 164, 160), .7, .95)}


def ways(C):
    C.patch(FM, {**{(x, y): "snow" for x in (25, 26, 27) for y in (15, 16)}, **{(x, y): "stonewall" for x in (25, 26, 27) for y in (17, 18)}, (15, 0): "exit", **{(15, y): "trail" for y in range(1, 7)}, **{(14, y): "trail" for y in range(6, 10)}, (0, 19): "exit", **{(x, 19): "trail" for x in range(1, 13)}})
    camp(C); C.way(FM, 15, 0, MK, 23, 32, "up"); C.way(FM, 0, 19, RC, 45, 20, "left")
    # after the ice gorge, while somebody's hurt, nobody goes shopping: the ways out are kept, kindly, till the morning
    for id, x, y, look, name in (("hush1", 15, 1, "fm-granny2", "A quiet neighbour"), ("hush2", 1, 19, "fm-herder2", "A quiet herder")):
        C.person(id, FM, x, y, look, name, ["Not tonight, little one. Go and sit with your friend. He needs you."], when={"stage": "g67"}, warm=True)


def market(C):
    m = C.district(MK, "The Winter Market", start=(23, 31), fill="tree", grade=SNOW, cliff=0)
    m.land(1, 2, 46, 31, "*", 1.5, 3)
    lane(m, "_", 5, (0, 15), (9, 14), (19, 16), (30, 15), (41, 13)); m.rect(44, 11, 46, 19, "~"); m.flat("made/icefall", 43.4, 19, 4); m.rect(0, 14, 2, 20, "_"); m.rect(0, 14, 0, 20, "T")   # the frozen river: the high street
    m.exit([(0, 16), (0, 17)], RC, 9, 2, "down")
    # the banks: low walls along the river, with ramps down to the ice
    for x in range(2, 45):
        ys = [y for y in range(8, 24) if m.g[y][x] == "_"]
        if ys:
            if x not in (7, 8, 22, 23, 24, 35, 36, 43): m.put(x, min(ys) - 1, "S")
            if x not in (4, 5, 15, 16, 23, 24, 38, 39, 43): m.put(x, max(ys) + 1, "S")
    lane(m, ".", 2, (3, 11), (17, 11), (22, 11), (43, 10)); lane(m, ".", 1, (4, 5), (43, 5)); [lane(m, ".", 1, (x, 5), (x, 11)) for x in (2, 13, 22, 34, 43)]   # north bank, and the lane behind
    lane(m, ".", 1, (2, 22), (44, 22)); lane(m, ".", 2, (3, 27), (44, 27)); [lane(m, ".", 1, (x, 22), (x, 27)) for x in (2, 12, 31, 40)]; lane(m, ".", 2, (23, 20), (23, 33))   # south bank: two lanes, and the gate street
    lane(m, ".", 1, (8, 28), (8, 31), (3, 31)); lane(m, ".", 1, (36, 28), (36, 31), (42, 31))                             # two little dead ends
    [lane(m, ".", 1, (x, 11), (x, 14)) for x in (7, 23, 35)]
    m.exit([(23, 33), (24, 33)], FM, 15, 2, "down"); m.rect(21, 32, 22, 33, "T"); m.rect(25, 32, 26, 33, "T")
    h = houses(m)
    # north bank, by the river
    h(GER("c8502e"), 3, 10, 4, deep=2, room="sukh"); h(FARM + "|snow=1,roof=f4f8ff,wall=f0e4d0", 8, 10, 5, deep=4, room="kitchen"); h(GER("2e6ab0"), 14, 10, 4, deep=2, knock=["*You don't knock at a ger. You shout. \"HOLD YOUR DOG!\" shouts Lee. \"We haven't got one!\" shouts somebody. \"Hold YOURS!\" Charlee has never been so proud."])
    h(STORE, 18, 10, 3, knock=["*A storehouse full of wool. Lee leans on the door, and it leans back."]); h(GER("3a8a5a", "bigger"), 24, 10, 6, deep=3, room="song"); h(STORE + "|hue=200,storey=1", 30, 10, 3, knock=["*Four floors of hats. Lochlann must never, ever hear about this place."])
    h(BARN + "|snow=1,wall=f0e8dc,roof=e8ecf4", 36, 9, 6, deep=4, room="hall")
    # the lane behind
    h(GER("8a4a9a"), 5, 4, 4, deep=2, knock=["*Two people inside are playing a game with bones. \"HORSE!\" shouts one. \"That's a goat,\" says the other. \"It's a FAST goat.\""]); h(GER("d09a2c"), 14, 4, 4, deep=2, knock=["*It smells of milk and woodsmoke. Somebody is singing a baby to sleep. Lee tiptoes away. Charlee's claws go tik, tik, tik."])
    h(GER("2a8a94"), 28, 4, 4, deep=2, knock=["*A lady opens the door, puts a hot stone in each of Lee's pockets, and shuts it again. Oh, that's NICE."]); h(GER("b03a5a"), 36, 4, 4, deep=2, knock=["*Nobody's in. There's a note on the door. GONE TO THE MARKET. IF YOU ARE THE GOAT, NO."])
    # south bank
    h(GER("5a6ac0"), 3, 26, 4, deep=2, room="games"); h(STORE + "|hue=30", 8, 26, 3, knock=["*Dried meat and flour, up off the ground where the mice can't get it. A mouse on the step looks very cross about it."]); h(GER("c8502e"), 14, 26, 4, deep=2, knock=["*A voice says, \"Come in, but mind the step!\" You must never tread on a ger's doorstep. Lee steps over it, bumps his head on the top, and decides to come back later."])
    h(FARM + "|snow=1,roof=f4f8ff,wall=dce4ec", 18, 26, 4, room="post"); h(GER("2e6ab0"), 26, 26, 4, deep=2, knock=["*Somebody is beating a drum, or a carpet, or a drum with a carpet on it."]); h(STORE + "|hue=150", 32, 26, 3, knock=["*The candle store. No knocking. No smoking. No sneezing."]); h(GER("3a8a5a"), 36, 26, 4, deep=2, room="scarf"); h(GER("d09a2c"), 41, 26, 4, deep=2, knock=["*Six children in one bed look at Lee. \"We're not asleep,\" says one. \"We ARE,\" say the others."])
    # booths on the south bank by the river, and stalls standing on the ice
    m.prop("made/barrels", 7, 21, 1.8) if m.g[21][7] == "*" else None
    for x, y, p in ((10, 17, TEA + "|hue=200"), (13, 17, BASKET + "|hue=20"), (18, 18, POTS + "|hue=190"), (21, 18, COAL + "|hue=-10,flip=1"), (27, 18, BASKET + "|hue=210,flip=1"), (30, 17, TEA + "|hue=100"), (34, 16, POTS + "|flip=1"), (37, 16, BASKET + "|hue=130"), (40, 15, COAL + "|hue=220")): m.prop(p, x, y, 2.1, solid=2)
    m.prop("made/carpets", 5, 18, 2.8, solid=2); m.prop("made/spices", 25, 16, 2); m.prop("made/barrels", 15, 15, 1.8); m.prop("made/crates", 42, 17, 2)
    for x, y in ((8, 16), (16, 17), (28, 15), (36, 14)): m.hang("made/bunting:1", x, y, 5, 2.4)
    # the little temple yard: white shrines and a sky-pole, behind the storehouses
    m.rect(18, 2, 27, 4, "*")
    for x in (18, 24): m.prop("made/chorten", x, 4, 2, solid=2)
    m.prop("cloudspire/cut_pole", 22, 3, 1.5, solid=1)
    for x, y in ((6, 12), (13, 12), (21, 13), (26, 13), (33, 12), (2, 21), (17, 21), (22, 28), (25, 28), (33, 21), (42, 21), (25, 31), (22, 31)): m.prop("made/lantern", x, y, 1) if m.g[y][x] in "*." else None
    for pic, x, y, w in (("made/crates", 9, 21, 2), ("made/barrels", 28, 21, 1.8), ("made/crates", 10, 30, 2), ("made/barrels", 38, 30, 1.8), ("made/crates", 15, 29, 2), ("made/barrels", 28, 29, 1.8), ("made/crates", 41, 7, 2), ("made/barrels", 11, 4, 1.8), ("made/crates", 31, 29, 2)): m.prop(pic, x, y, w) if all(m.g[y][x + i] == "*" for i in (0, 1)) else None
    m.prop("made/haystack", 32, 4, 1.5, solid=1); m.dots("T", (10, 3), (12, 7), (33, 7), (17, 30), (34, 30), (5, 29), (29, 24), (44, 24), (13, 24), (26, 7), (3, 7), (40, 29), (12, 29)); m.dots("R", (43, 3), (20, 24))

    C.room("sukh", "Grandfather Sukh's ger", ["k___k", "_____", "_____", "____b", "_____", "_____"], things=[("made/rug:a83a34", .5, 4, 4), ("made/stove", 1, 2, 2.9, 3), ("made/firewood", 0, 4, 1.1, 1)])
    C.room("kitchen", "The Dumpling Pot", ["_______", "_______", "_sss___", "_______", "tt___tt", "_______"], tables=["pie", "pie", "mug"], things=[("made/stove", 0, 0, 2.9, 3), ("made/steamers", 3, 0, 2, 1), ("made/steamers", 5, 0, 2, 2), ("made/rug:a83a34", 1.5, 5, 4)])
    C.room("song", "The Song Ger", ["__kkk__", "_______", "_______", "b_____b", "_______", "_______", "_______"], things=[("made/rug:2e6ab0", 1.4, 5, 4.2), ("made/stove", 2, 3, 2.9, 3), ("made/cushions:1", 0, 5, 2, 2), ("made/cushions:3", 5, 5, 2, 2)])
    C.room("hall", "The Trading Hall", ["___kkk___", "_________", "_________", "_________", "_ss___ss_", "_________", "x_______x", "_________"], tables=["jar", "cloth", "book"], things=[("made/carpets", 0, 0, 2.9, 3), ("made/carpets", 6, 0, 2.9, 3), ("made/spices", 1, 2, 2, 2), ("made/jars", 6, 2, 1, 1), ("made/wool:d8cdb8", 7, 2, 1.1, 1), ("made/rug:a83a34", 2.4, 7, 4.2)])
    C.room("games", "The Bone Players' ger", ["k_kkk", "_____", "_____", "____b", "_____", "_____"], things=[("made/rug:3f7a56", .5, 4, 4), ("made/stove", 1, 2, 2.9, 3)])
    C.room("post", "The Post Riders' Rest", ["b_b_b_k", "_______", "_______", "_______", "x_t____", "_______"], rest=True, tables=["mug"], things=[("made/rug:6a5a4c", 1.5, 4, 4), ("made/stove", 2, 2, 2.9, 3), ("made/firewood", 6, 4, 1.1, 1)])
    C.room("scarf", "The Blue Scarf Shop", ["kk_kk", "_____", "_sss_", "_____", "_____", "_____"], tables=["cloth", "cloth", "cloth"], things=[("made/rug:2e6ab0", .5, 5, 4), ("made/wool:5a8ad0", 0, 4, 1.1, 1), ("made/wool:3a6ac0", 4, 4, 1.1, 1)])

    P = C.person
    P("gate", MK, 25, 29, "fm-odval", "Auntie Odval at the gate", when={"not": "quest.fmletter.end"}, talk=["Welcome to the Winter Market! In summer, this is a river. In winter, it's the high street. We just move the shops.", "Every morning we drill a hole, and measure the ice. It has to be thicker than my arm is long, or nobody goes on it. Never, ever go on ice until a grown-up has checked it."])
    P("tsend", MK, 20, 19, "fm-tsend", "Tsend, who sells one of everything", ["One boot! One mitten! One ear-flap! If you've lost ONE, I've got the other!", "L:Where do you find them?", "Everybody drops one. Nobody ever drops two."])
    P("teaman", MK, 11, 15, "fm-woman1", "Oyuna the tea-seller", ["Tea! With milk! And SALT! Go on. Don't make that face till you've tried it.", "*Lee tries it. He makes the face. Then he finishes the cup.", "They always finish the cup."])
    P("ice", MK, 33, 17, "fm-kid1", "Ganaa, who slides", ["Watch this! Wheeeeee...", "*He slides past.", "...eeeeee! Ice is slippery because the very top of it is always a tiny bit runny!", "*He slides past the other way.", "How do I STOP?"], warm=True)
    P("fur", MK, 39, 14 - 1, "fm-trader", "Dorj the boot-seller", ["Boots! Felt inside, leather outside, and the toes turn up.", "L:Why do the toes turn up?", "Some say it's so you don't scratch the ground when you walk. I say it's because they're happy boots."])
    P("cold", MK, 30, 12, "fm-herder2", "An old man with ice in his beard", ["Cold? This isn't cold. When it's cold, your breath freezes and falls on your boots.", "Do you know, when it's forty below, everyone agrees. Forty below is forty below on BOTH kinds of thermometer.", "*Charlee has stopped listening. Charlee is inside Lee's coat."])
    P("lama", MK, 21, 6, "fm-lama", "The lama with the broom", ["Walk round the white shrines the way the sun goes. It's a good place to put down your worries.", "L:Do people come back for them?", "Hardly ever. I sweep them up."])
    P("queuegoat", MK, 12, 21, "fm-goat", "A goat in the queue", ["*The goat is waiting. It isn't clear what for. There are now four people waiting behind it."], warm=True)
    P("queue", MK, 14, 21, "fm-granny1", "A lady behind the goat", ["I don't know what we're queueing for, dear. But the goat got here first, and the goat looks very sure."])
    P("crunch", MK, 18, 28, "fm-kid3", "Zaya, who listens to snow", [tide(C, "crunch", ["When the grey blizzard came, I went out to listen. I walked on the grey snow, and it didn't make ANY noise. Not a crump. Not a squeak. I ran home."], ["All the grey snow's gone. I've checked. I jumped on everything."], ["There's a bit of quiet snow again. Out on the east side. I've put a stick in it, so nobody steps there."], ["I've walked on every bit of snow there is. It ALL squeaks. I'm so tired."], "glHounds"),
      "Walk on this bit. Hear that? When it's a bit cold, snow goes crump. When it's VERY cold, snow goes squeeeak.", "I can tell how many jumpers to wear with my eyes shut. Today is a three-jumper squeak."], warm=True)
    P("wool", MK, 41, 28, "fm-woman2", "Sarnai the camel-hair seller", ["Camels with two humps grow a great big winter coat. In spring it falls off all by itself, in lumps. We just walk along behind with a sack.", "It's the only animal that undresses for you."])
    P("back", MK, 7, 6, "fm-carver", "Bold the carver", ["I'm carving a horse's head. It's for the top of a fiddle. Every fiddle here has a horse on it.", "This is the fourth one today. The first three came out as ducks."])
    P("sukh", "in:sukh", 4, 1, "fm-sukh", "Grandfather Sukh", ["Come in, come in. Come and get warm. Mind the stove. It's always in the middle, so nobody's far from it.",
      C.G["iff"]({"flag": "quest.fmletter.end"}, C.lines("frostmoor-sukh", ["The box is empty. *He shows Lee. He's shown everybody.* Fifty winters, and it's EMPTY.", "I keep dumplings in it now."]), C.lines("frostmoor-sukh", ["I was a post rider, you know. The fastest on the steppe. These days it takes me a while to get to the door."]))])
    P("cook", "in:kitchen", 4, 1, "fm-cook", "Auntie Khulan", ["Buuz! Little steamed dumplings, full of meat and hot soup. Bite a tiny hole first and drink the soup, or it goes down your chin.", "*Lee has soup on his chin.", "They never listen. It's fine. That's what chins are for."])
    P("eater", "in:kitchen", 5, 3, "fm-herder1", "A herder with a very full mouth", ["Mmf mmf mmmf.", "L:Pardon?", "Mmf. MMMF.", "*He gives Lee a thumbs up. It seems to have been about dumplings."])
    P("throat", "in:song", 2, 1, "fm-singer", "Chuluun the throat singer", ["*He takes a breath. Out comes a growl as low as a bear. Then, on top of it, a whistle as high as a bird. Both at once. Out of ONE man.", "You sing the low note. Then you change the shape of your mouth, till one of the little high notes hiding inside it comes out to play.", "My grandfather learned it from the wind. I learned it from my grandfather. He was easier to ask."])
    P("nomin", "in:song", 4, 1, "fm-nomin", "Nomin the fiddle-player", ["It's called a horse-head fiddle. Only two strings. You'd be surprised how much you can say with two."])
    P("bookkeep", "in:hall", 4, 1, "fm-woman2", "Madam Erdene of the Trading Hall", ["People ride for ten days to get here. They bring wool, and they go home with tea.", "Long ago tea was pressed into hard bricks, and you could pay for a sheep with it. Then drink the change."])
    P("lost", "in:hall", 4, 5, "fm-kid4", "A girl on somebody's shoulders", ["*There's nobody under her. She's standing on a sack.", "I'm being TALL. It's my turn. It's been my turn since Tuesday."], warm=True)
    P("bones", "in:games", 4, 1, "fm-granny2", "Granny Tsetseg, the bone champion", ["Sheep's ankle bones! Every one has four sides. Horse, camel, sheep, goat. You flick yours, and hit one that matches.", "I've been champion for thirty years. My secret is, I'm very good at remembering. My other secret is, I'm sitting on the good ones."])
    P("batu", MK, 20, 28, "fm-batu", "Batu, who wants to ride", ["Riders used to carry the post right across the steppe. A new horse at every camp, and off again! They could go further in a day than most people went in a week."])
    P("resting", "in:post", 5, 1, "fm-woman1", "A post rider with her boots off", ["Shh. My feet are asleep. I'm just waiting for the rest of me.", {"heal": True}, "*Lee has a sit by the stove. Everyone feels a great deal better. Charlee is so close to it that he's steaming."])
    P("scarves", "in:scarf", 2, 1, "fm-granny1", "Mrs Altan, who sells scarves", ["Blue silk, for the big blue sky. When you want to say thank you, or welcome, or I'm proud of you, you give one of these. With both hands. Never just one.", "It means: all of me is saying this, not just half."])
    C.shop("gl-buuz", "cook", "The Dumpling Pot", "Everything's hot. The bench is hot. The cook is hot. Mind the soup.", [["milktea", 11], ["aaruul", 7], ["salve", 15], ["willowbark", 10], ["gl-anklebone", 60]], "Auntie Khulan sells milk tea and dried curds, and lucky bones she wins at games.")
    C.shop("gl-khadag", "scarves", "The Blue Scarf Shop", "Please try things on. Please take them off again.", [["gl-khadag", 65], ["gl-pompom", 30], ["gl-frostbead", 68], ["salve", 15]], "Mrs Altan sells silk scarves the colour of the sky.")
    C.board("board1", MK, 26, 28, ["*NOTICE: The river will be a river again in spring. Please move your shop BEFORE then. Yes, Tsend, this means you.", "*FOUND: one mitten. LOST: one mitten. (Somebody has drawn an arrow from one to the other.)", sw(C, None, ["*THANK YOU to whoever brought the sled-hounds home. The kennels are very noisy again. It's wonderful."], ["*MISSING: every sled-hound in Frostmoor. Big ones, small ones, and Birch. Please, please look out for them."])])

    C.thing("fall", MK, 43, 16, "The frozen waterfall", ["*Here the river tips over a ledge, and all of it has frozen on the way down. Some of the icicles are as thick as Lee.", "*If you put your ear close, you can hear water, still running, right inside."])
    C.hat("fm-teapot", "A tiny felt hat with a very pointy top", "Frostmoor, the Winter Market, behind the carpets")
    C.find("teahat", MK, 4, 17, "*Behind the rolled-up carpets there's a tiny felt hat with a point on top like a tent. It's either for a baby, or for a teapot.", "hat.fm-teapot")
    C.find("woodpile", MK, 3, 30, "*At the end of the little lane, behind the woodpile, a chest. Somebody's written on it in the frost: YOU FOUND IT. BRRR.", 50, "fm-chest", "A frosty chest")
    C.find("eastend", MK, 42, 31, "*Under the last pine there's a purse, frozen as stiff as a biscuit. Lee warms it in his hands till it opens.", 40)
    C.find("shrine", MK, 26, 4, "*Behind the white shrine, somebody has left a honey salve and a note. FOR SORE KNEES. I HAVE BEEN WALKING ROUND THIS ALL DAY.", "salve")
    C.find("frozen", MK, 43, 19, "*Where the river goes over the edge, it has frozen solid, halfway through falling. There's something caught behind the icicles. It's a coil of copper wire.", "gl-copper")
    C.find("bones", "in:games", 4, 4, "*Under the bench: a very small pile of coins. Granny Tsetseg looks the other way and whistles.", 12)
    C.find("hall", "in:hall", 8, 3, "*Behind a tower of tea bricks: a tidy pile of coins, and a note. CHANGE. Nobody seems to know whose.", 30)
    hills(m, .42)
    C.wild(MK, "snow", 16, ["fog-reedcat", "snow-strider"], "gl-spar6")


def ring(C):
    m = C.district(RC, "The Ring Camp", start=(45, 20), fill="tree", grade=SNOW, cliff=0)
    m.land(1, 1, 46, 32, "*", 1.6, 9)
    # the ring road, round the whole camp, and the spokes into the middle
    pts = [(round(21 + 10.5 * math.cos(a * math.pi / 16)), round(17 + 7.2 * math.sin(a * math.pi / 16))) for a in range(33)]; lane(m, ".", 2, *pts)
    lane(m, ".", 2, (21, 9), (21, 26)); lane(m, ".", 2, (32, 20), (46, 20)); lane(m, ".", 2, (8, 0), (8, 7), (13, 11)); lane(m, ".", 1, (2, 17), (10, 17))
    lane(m, ".", 2, (21, 25), (21, 31)); lane(m, ".", 1, (6, 31), (40, 31)); lane(m, ".", 1, (30, 24), (34, 31))
    lane(m, ".", 1, (10, 7), (31, 7)) ; lane(m, ".", 1, (31, 7), (31, 13))
    m.exit([(8, 0), (9, 0)], MK, 2, 16, "right"); m.exit([(47, 20), (47, 21)], FM, 2, 19, "right"); m.rect(46, 20, 46, 21, ".")
    h = houses(m)
    h(GER("8a4a9a"), 11, 6, 4, deep=2, room="felt"); h(GER("2a8a94", "bigger"), 17, 6, 5, deep=3, room="elder"); h(GER("b03a5a"), 24, 6, 4, deep=2, knock=["*Somebody inside is telling a very long joke. Lee waits for the end. It's about a camel. Nobody laughs. Then everybody does."])
    h(GER("c8502e"), 3, 16, 4, deep=2, knock=["*Lee pats the wall. It's felt: thick, squashed-up wool, two or three layers of it. Outside it's freezing. Inside, somebody is sweating and eating noodles."]); h(GER("5a6ac0"), 3, 23, 4, deep=2, knock=["*It takes about an hour to put up a ger, and about an hour to take it down. The people in this one are having a row about which way round they're going."])
    h(GER("3a8a5a"), 14, 16, 4, deep=2, room="doctor"); h(GER("2e6ab0"), 25, 16, 4, deep=2, knock=["*A boy pokes his head out of the door. \"We're all in here,\" he says. \"All what?\" \"All of us.\" There seem to be about nineteen."])
    h(GER("d09a2c"), 9, 30, 4, deep=2, knock=["*Somebody's asleep, and somebody's telling them they're not asleep, they're just resting."]); h(GER("8a4a9a"), 15, 30, 4, deep=2, room="school"); h(GER("2a8a94"), 25, 30, 4, deep=2, knock=["*A sign with a picture of a bear on it. Under it: NOT REALLY. WE JUST LIKE THE QUIET."])
    h(STORE + "|hue=15", 41, 29, 3, knock=["*The saddle store. Every saddle has its owner's name on. One just says MINE."]); h(STORE + "|hue=190", 28, 12, 3, knock=["*Hay to the ceiling. Something in the hay is having a lovely time."])
    h(GER("b03a5a"), 34, 7, 4, deep=2, room="eagle")
    # the middle: the ring fire, seats, and the stone heap on its little rise
    m.dots("F", (20, 20), (23, 20)); m.dots("x", (19, 19), (24, 19)); m.dots("R", (17, 22), (19, 22), (18, 23)); m.prop("cloudspire/cut_pole", 18, 22, 1.5, solid=1); m.prop("made/barrels", 25, 22, 1.8)
    m.prop("made/loom", 13, 20, 3); m.prop("made/carpets", 15, 18, 2.8, solid=2); m.prop("made/loom", 14, 23, 3) if all(m.g[23][x] in "*." for x in (14, 15, 16)) else None
    h(T2, 26, 20, 3, knock=["*A travelling tinker's tent. Everything in it is hanging up, including the tinker, who is asleep in a hammock."])
    # the pens: a maze of fences, with hay at its heart
    pens = ["fffffffffff", "f....f....f", "f.ff...ff.f", "f.fy...f..f", "f.fffff.f.f", "f.......f.f", "f...fffff.f", "f...f.....f", "fff.fffffff"]
    for j, row in enumerate(pens):
        for i, c in enumerate(row): m.put(35 + i, 10 + j, "*" if c == "." else c)
    lane(m, ".", 1, (38, 18), (38, 20)); lane(m, ".", 1, (33, 10), (33, 20))
    # the horse line, and the eagle hunters' rock with its stair
    m.rect(36, 24, 43, 24, "f"); [m.prop("made/haystack", x, 25, 1.5, solid=1) for x in (36, 40, 43)]; m.prop("made/barrels", 38, 27, 1.8); m.prop("made/crates", 36, 29, 2)
    m.rect(33, 2, 45, 4, "~"); m.rect(39, 1, 45, 2, "*"); m.rect(39, 3, 45, 4, "S"); m.stairs(41, 3, 42, 4); lane(m, ".", 1, (42, 5), (42, 9), (32, 9)); m.rect(44, 5, 46, 10, "T")
    # the snowy wood, down in the corner, with a clearing in it
    m.rect(1, 26, 7, 30, "T"); m.rect(3, 28, 5, 29, "*"); lane(m, "*", 1, (5, 29), (6, 31)); m.dots("T", (12, 26), (14, 25), (9, 27), (29, 27), (31, 28), (12, 3), (15, 2), (28, 3), (30, 5), (8, 20), (9, 13), (30, 2), (6, 8), (24, 2))
    m.dots("R", (33, 15), (26, 25), (13, 27)); m.rect(2, 20, 2, 24, "T"); m.prop("made/haystack", 10, 21, 1.5, solid=1)
    for pic, x, y, w in (("made/barrels", 8, 23, 1.8), ("made/crates", 12, 8, 2), ("made/barrels", 26, 8, 1.8), ("made/barrels", 19, 28, 1.8), ("made/crates", 23, 28, 2), ("made/barrels", 14, 12, 1.8)): m.prop(pic, x, y, w) if all(m.g[y][x + i] == "*" for i in range(round(w))) else None
    m.hang("made/washing:41", 10, 9, 4.8, 1.8); m.hang("made/bunting:1", 18, 18, 5, 2.4); m.hang("made/washing:42", 26, 28, 4.6, 1.8)
    for x, y in ((18, 8), (23, 8), (7, 5), (45, 19), (33, 19), (20, 28), (13, 17), (33, 23), (7, 16)): m.prop("made/lantern", x, y, 1) if m.g[y][x] in "*." else None

    C.room("felt", "The Felt-Maker's ger", ["___kk", "_____", "_____", "_____", "_____", "_____"], things=[("made/rug:8a6a4c", .5, 4, 4), ("made/stove", 1, 2, 2.9, 3), ("made/wool:e8e0d0", 0, 0, 1.1, 1), ("made/wool:c8b898", 1, 0, 1.1, 1), ("made/wool:6a5a4c", 0, 4, 1.1, 1), ("made/wool:e8e0d0", 4, 4, 1.1, 1)])
    C.room("elder", "The Big Ger", ["__kkk__", "_______", "_______", "b_____b", "_______", "_______"], things=[("made/rug:a83a34", 1.4, 4, 4.2), ("made/stove", 2, 3, 2.9, 3), ("made/cushions:2", 0, 5, 2, 2), ("made/firewood", 6, 5, 1.1, 1)])
    C.room("doctor", "The Animal Doctor's ger", ["kk_kk", "_____", "_____", "____b", "_____", "_____"], things=[("made/rug:3f7a56", .5, 4, 4), ("made/stove", 1, 2, 2.9, 3), ("made/jars:3a6a7a", 4, 4, 1, 1), ("made/jars", 0, 4, 1, 1)])
    C.room("school", "The Round School", ["kkk_k", "_____", "_____", "_____", "_____", "t___t", "_____"], tables=["book", "book", "lamp"], things=[("made/rug:d09a2c", .5, 5, 4), ("made/stove", 1, 2, 2.9, 3)])
    C.room("eagle", "The Eagle Hunters' ger", ["kk_kk", "_____", "_____", "____b", "_____", "_____"], things=[("made/rug:8a3a34", .5, 4, 4), ("made/stove", 1, 2, 2.9, 3), ("made/firewood", 0, 4, 1.1, 1)])

    P = C.person
    P("welcome", RC, 40, 22, "fm-herder1", "Ochir, who watches the road", [sw(C, "welcome", ["You're meant to shout \"HOLD YOUR DOG!\" when you visit somebody. And we can, now! Listen to them all!"], ["You're meant to shout \"hold your dog\" when you visit somebody. Nobody's shouted it for days. There aren't any dogs to hold."]),
      "Market's up the frozen river, past the big gers. Pens are on the right. Don't let the goats see your scarf."])
    P("ringman", RC, 24, 22, "fm-herder2", "Old Tömör by the fire", [tide(C, "ringman", ["There were ships in that blizzard. Grey ones. I counted three. Nobody believes me, because I also counted nine moons once."], ["They believe me about the ships now. They still don't believe me about the moons."], ["Grey ships, every night, all going the same way. I stopped counting at forty. I didn't want to know the next number."], ["I sat up all night to count grey ships. Not one. So I counted stars. It takes longer, but it's nicer."], "glHounds"),
      "Long ago the whole camp would stand in a ring, like this. The chief in the middle, and everybody round the outside, looking after each other.", "It also means that whoever lost at cards has to go the long way round for the milk."])
    P("stones", RC, 20, 24, "fm-granny2", "A lady with three stones", ["This heap of stones is an ovoo. Travellers stop, and walk round it three times, the way the sun goes, and add a stone. It says thank you to the land.", "*Lee finds a stone. Charlee finds a stone. Charlee doesn't want to put his down. In the end, he does."])
    P("snouts", RC, 34, 14, "fm-kid1", "Naran, who's counting", ["There are five animals every herder should have. Horse, camel, sheep, goat, and cow. A yak counts as a cow.", "L:What about a dog?", "A dog isn't an animal. A dog is FAMILY.", "*Charlee sits up very straight."], warm=True)
    P("goatboy", RC, 37, 19, "fm-boy", "Tulga, who's in charge of the yaks", ["I've got forty yaks and one shovel. You can work out the rest.", "She's being very good, that goat. It's making me nervous."])
    P("goat", RC, 42, 19, "fm-goat", "A goat who knows the way out", ["*This goat got out of the pens an hour ago. It has come back in, to watch everyone else try."], warm=True)
    P("horses", RC, 38, 25, "fm-horse", "Enkhee, who looks after the horses", ["They're all up on the hill, having breakfast. They scrape the snow away with their hooves, to get at the grass. They'll be back for the hay. They always are.", "Steppe horses are small, but they'll run all day, and they grow a winter coat like a sofa. Don't call them ponies. They can hear you from there."])
    P("kidrider", RC, 39, 28, "fm-kid3", "Maralaa, beside a barrel", ["This is my horse. He's called Lightning.", "L:It's a barrel.", "He's very FAT Lightning.", "I'm in the big race next summer. We ride for miles and miles. You have to be small and brave. I'm both."], warm=True)
    P("eagler", RC, 43, 2, "fm-eagler2", "Aisulu the eagle hunter", [tide(C, "eagler", ["She won't fly today. Something grey went over the gorge in the night, with no lights on. She put her head under her wing, and she's kept it there."], ["She's flying again. She goes up, and round, and she looks east for a long time. Then she comes back to me."], ["All the eagles are sitting on this rock, and they're all looking east. I've never seen that before."], ["She flew east this morning, as far as I could see. There was nothing in the sky but her."], "glHounds"),
      "My family came here from the high mountains in the west. My father taught me, and his mother taught him.", "The eagle I fly with is a she. The girls are bigger than the boys. She weighs as much as a fat pet cat, and she sits on my arm like a feather. Well. Like a fat pet cat.", "She isn't mine, not really. After some winters together, I'll take her up the mountain, and say thank you, and let her go."])
    P("eagler2", "in:eagle", 4, 1, "fm-eagler1", "Erlan, Aisulu's uncle", ["She wears a little leather hood when she's resting. If she can't see, she stays calm. Off comes the hood, and whoosh.", "I tried it on my nephew. It only works on eagles."])
    P("sled", RC, 28, 22, "fm-sled", "Dolgor, who mends sledges", [sw(C, "sled", ["Listen to that howling! Isn't it horrible? Isn't it LOVELY? I've mended every sledge twice, just to be near it."], ["Nine sledges, all mended. And nobody to pull them.", "They're clever dogs. They'll be trying to get home. I leave a lamp out."])])
    P("wood", RC, 11, 25, "fm-carver", "Ganbold the woodcutter", ["See that bare tree in the wood? It's not dead. It's a larch. It looks like a pine, but it drops all its needles in winter and grows new ones in spring.", "It's the only one with any sense. Why hold up all that snow?"])
    P("sleepy", RC, 6, 17, "fm-granny2", "Granny Odval on the step", ["I sit here with my door open. Every day, even in the cold. If somebody's lost in the snow, they'll see the light.", "Nobody's been lost for years. I don't mind. It means they all know the way."])
    P("felter", "in:felt", 1, 3, "fm-felter", "Mönkh the felt-maker", ["You lay out the wool. You sprinkle water on it. You roll it up tight, and pull it round behind a horse for half a day.", "When you unroll it, it isn't wool any more. It's a wall. The horse gets the credit."])
    P("elder", "in:elder", 3, 1, "fm-trader", "Elder Baatar", ["Sit, sit. The place at the back, facing the door, is the best one. It's for special guests. Yes, you. Yes, and him.", "*Charlee sits in the best seat in the camp. He looks as if he's been expecting this.", "On the steppe, a traveller is always let in. Next time it's snowing, the traveller might be me."])
    P("dulmaa", "in:doctor", 4, 1, "fm-granny1", "Grandmother Dulmaa, the animal doctor", ["Sheep, goats, camels, yaks. They all come to me. They can't tell me where it hurts, so I have to listen very hard."], when={"not": "quest.fmsong.4"})
    P("teacher", "in:school", 4, 1, "fm-woman2", "Miss Uyanga, the teacher", ["We move four times a year, and the school comes too. We fold it up and put it on a camel.", "L:You put the SCHOOL on a CAMEL?", "The children are always very sorry when the camel's late. So they say."])
    P("pupil", "in:school", 1, 4, "fm-kid2", "Saikhan, at the back", ["Miss Uyanga asked me what seven eights are. I said, \"In summer, or in winter?\" She's still thinking about it."], warm=True)
    for i, x, y, look, t in ((1, 43, 23, "fm-yak2", "*A yak as big as a shed. It breathes out, and Lee disappears for a moment."), (2, 37, 27, "fm-yak3", "*This yak has hay on its nose. Nobody has told it."), (3, 34, 12, "fm-yak", "*This one has stopped in the way. It isn't stuck. It's thinking."), (4, 34, 24, "fm-yak2", "*Under all that hair there's a face. Probably.")):
        if (x, y) not in {(a["x"], a["y"]) for a in C.actors if a["map"] == RC}: C.person(f"yak{i}", RC, x, y, look, "A yak", [t], warm=True)
    C.board("board2", RC, 24, 10, ["*CAMP LIST. Milk the yaks: Tulga. Feed the goats: Tulga. Catch the goats: everyone.", "*THE STARS ARE VERY GOOD TONIGHT. Bring a blanket and lie on your back. Meet at the ring fire.", "*WHO KEEPS PUTTING A HAT ON THE STONE HEAP? It's very kind, but please stop."])

    C.hat("fm-ovoo", "The stone heap's woolly hat", "Frostmoor, the Ring Camp, by the stone heap")
    C.find("ovoohat", RC, 16, 21, "*There's a woolly hat here, blown off the stone heap. The label says: IT LOOKED COLD.", "hat.fm-ovoo")
    C.find("wood", RC, 3, 28, "*A little clearing in the snowy wood, so quiet you can hear the snow land. In the middle there's a chest with a cap of snow on it, like a cake.", 55, "fm-chest", "A chest like a cake")
    C.find("maze", RC, 40, 17, "*The very last corner of the pens. There's a tin nailed to a post, and a note: WELL DONE. THE GOATS NEVER FIND THIS ONE.", 45)
    C.find("rock", RC, 39, 1, "*The end of the eagles' rock. The whole white steppe is spread out down there, for ever and ever. And stuck in a crack, one long brown feather.", "gl-feather")
    C.find("behindbig", RC, 27, 3, "*Behind the gers, out of the wind, someone has buried a jar in the snow to keep it cold. It's dried curds. There's a note: TULGA, NO.", "aaruul")
    C.find("saddles", RC, 44, 30, "*Round behind the saddle store, a chest. Inside there are coins, and one very small stirrup. Maralaa has written her name on it already.", 40, "fm-chest", "A chest behind the saddles")
    C.find("westend", RC, 2, 14, "*Tucked in the snow behind the last ger: a honey salve, in a tiny felt coat. Somebody was worried it would get chilly.", "salve")
    grove(C, m, (13, 11, 30, 24), (3, 27, 6, 31), (39, 1, 45, 2), (35, 10, 45, 18)); hills(m, .3, (0, 25, 9, 33))
    C.wild(RC, "snow", 16, ["snow-strider", "plateau-ironback"], "gl-spar6")


def looks(C):
    n = C.G["n"]; C.G["looks"].extend([
        {"map": RC, "tile": "campfire", "do": [n("The ring fire. It's dried dung, not wood. There aren't many trees on the steppe, but there are a LOT of yaks. It burns lovely and hot. Charlee keeps sniffing it, and looking at the yaks, and looking at it again.")]},
        {"map": MK, "tile": "campfire", "do": [n("A little fire, for warming your hands on. Front, then back. Then Charlee's front, then Charlee's back.")]},
        {"map": RC, "tile": "hay", "do": [n("Hay, saved from the summer. It smells like July.")]},
        {"map": RC, "tile": "fence", "do": [n("The pens. The walls keep the wind off the animals. The gates keep the animals out of the soup.")]}])


def quests(C):
    # ---- the letter that never got there: a forgotten post rider, and who the letter was for; Batu joins (docs/story-thread.md) ----
    C.recruit("batu", "Batu", "Post rider", "front", ["r.dash", "r.orders"], "scout", "fm-batu", ("rider", ["finesse"], ["might"]))
    C.quest("fmletter", "The letter that never got there", "batu", ["Can you keep a secret? It's my grandfather. Sukh. He was the best post rider there ever was.", "He's got a little box, and he won't let me open it. He says there's one letter in there. ONE that never got delivered. In his whole life.",
        "He used to come to the fire every night and tell everybody the news. Now he just sits and looks at the box. He won't talk to me about it. He might talk to you."],
        [dict(todo="Talk to Grandfather Sukh about the box. (The Winter Market, the ger with the red band, right by the river, at the west end.)", who="sukh", talk=["Batu told you, did he? Hmph. ...Well. Sit down.", "Fifty winters ago I had one letter left. The snow came down so thick that I couldn't see my own horse. She turned round and took me home. She was cleverer than me.", "Next day I went back. But a camp can move, on the steppe. They'd packed up their gers and gone. I looked for two winters.",
                "L:And nobody ever came to ask about it?", "Nobody knew. It's only a letter. *He holds the box very tightly.* But somebody wrote it, and somebody never got it. And I'm too old to ride.", "L:I'm not.",
                "*He looks at Lee for a long time. Then he opens the box, and ties a little bell on Lee's coat.", "If you carry the post, you wear the bell. That way, they hear you coming. Ask Elder Baatar, in the Ring Camp. He never forgets a camp."]),
         dict(todo="Show the letter to Elder Baatar. (The Big Ger, at the top of the Ring Camp.)", who="elder", talk=["*Ting, ting.* A post bell! I haven't heard one of those since I had hair.", "*He holds the letter up to the light. The snow has washed off the name. But under it, very small, there's one line.", "*TO THE GIRL IN THE LAST GER ON THE WEST SIDE, WHO KEEPS HER DOOR OPEN.", "Hm! Families always put their gers in the same place in the ring. So she'd be on the west side still. Now then, post rider."],
              ask=("\"The sun comes up in the east. If the morning sun is on your nose, where's the west?\"", "Behind me", ["In front of me", "Up"], ["Behind you! Good. Then off you go, to the west side. And look for an open door."], "Ha! Then you'd ride straight into the sunrise. Where does the sun go to BED?")),
         dict(todo="Find the girl on the west side of the Ring Camp, who keeps her door open.", who="sleepy", talk=["*Ting, ting. An old, old lady looks up from her step. Behind her, the door is wide open, and the light is on.", "Post? For ME? Nobody writes to me, little one. Everyone I know lives in shouting distance.", "*She opens it. Her hands are shaking a bit, so Lee helps.",
                "*DEAR ODVAL. YOU DON'T KNOW MY NAME. I WAS THE MAN IN THE SNOW. I SAW YOUR LIGHT, AND YOUR DOOR WAS OPEN, AND YOU GAVE ME SOUP. I WENT BEFORE YOU WOKE UP. I NEVER SAID THANK YOU.", "*I HAVE A LITTLE GIRL NOW. I'VE CALLED HER ODVAL, AFTER YOU. SO THAT SHE'LL LEAVE HER DOOR OPEN TOO.",
                "I thought he'd just gone. I thought he didn't like the soup.", "*She reads it again. Then she holds it against her coat.", "There's a girl with my name. She'd be all grown up. I wonder where she is."],
              ask=("Another Odval... Lee has heard that name before. Where?", "The lady at the market gate!", ["The boot-seller, on the ice", "The goat in the queue"], ["You KNOW her? She's HERE? Oh, run! Run, post rider! Ring the bell!"], "*Lee thinks. No, that wasn't it. Somebody by a gate told him to mind the ice. Now, who was that?")),
         dict(todo="Run and tell the other Odval! She's at the south gate of the Winter Market.", who="gate", talk=["*Ting, ting, ting!", "Slow down, slow down! What is it?", "*Lee tells her. All of it. The snow, and the soup, and the open door.", "My father told me that story every night. The girl with the light on. He wrote to her, and he never heard back. He always wondered.", "L:She got it. She got it today.", "*Auntie Odval takes off her good blue scarf, and folds it over both her hands.",
                "You give one of these with BOTH hands. It means all of me is saying it. I'm going to take it to her myself. Mind the gate for me!"])],
        ["You DID it? It got there?", "*Batu runs all the way to his grandfather's ger. Lee hears the bell go ting. Then he doesn't hear anything for a while.", "*When Batu comes back, his nose is very red. He says it's the cold.", "He's coming to the fire tonight. He wants to tell everybody the news. HIS news.", "He says you're to keep the bell. And he says, that big lamp of yours: if you ever light it for us, we'll come. He says a rider can see a lamp from a very long way off.", C.G["sett"](**{"frostmoor.done": True})], [70, "gl-postbell"],
        ["He's told that story every night this week. It's got a wolf in it now."], yes="I'll talk to him", recruit="batu",
        join="I've been thinking. There are lots of people the grey ships have cut off. Nobody's bringing them any letters. A lighthouse could send some. If it had a rider.", join_later=["If you ever need something carried, fast, you ring that bell. I'll hear it."])
    # afterwards the two Odvals are together, on the step
    C.person("odval2", RC, 4, 17, "fm-odval", "Auntie Odval", ["She made me soup. The SAME soup. Dad always said it needed salt.", "It does. I'm not going to tell her."], when={"flag": "quest.fmletter.end"}, warm=True)

    # ---- the song for a yak: horsehair, a fiddle, and a mother who won't look ----
    C.quest("fmsong", "A song for a yak", "nomin", ["Listen. *She draws the bow. It goes: skrrrk.* My strings have snapped, both of them. And today of all days.", "There's a yak at the Ring Camp who's had a calf, much too early, in all this cold. And she won't look at it. She won't let it feed.", "There's an old song for that. People sing it to a mother camel who won't look at her baby. I don't know if it works on yaks. But I can't even try it without strings. Will you help?"],
        [dict(todo="Ask Enkhee for some horsehair. He's by the horse line, in the Ring Camp.", who="horses", talk=["For Nomin's fiddle? I've got just the thing. When I comb their tails, I keep all the loose ones.", "*He pulls down a long, long bundle, tied with a bit of blue wool. There are hundreds and hundreds of hairs in it, and it shines like water.", "That's from old Thunder. He's very proud of his tail. Tell her it's from him."]),
         dict(todo="Take the horsehair to Nomin, in the Song Ger.", who="nomin", talk=["Perfect. Each string isn't one hair, you see. It's more than a hundred, all lying side by side. One fat string, and one thin one."],
              ask=("\"So. Which one sings the low note?\"", "The fat one", ["The thin one", "The one nearest the horse"], ["That's right. A heavy string wobbles more slowly, and slow wobbles make low notes.", "*She tunes it. She plays one long, soft note, and everyone in the ger stops talking.", "Grandmother Dulmaa knows the words. Take her the fiddle. Her hands are better for this than mine. And walk softly."], "Think of a big bell and a little bell. Which one goes DONG?")),
         dict(todo="Carry the fiddle to Grandmother Dulmaa, the animal doctor. (The Ring Camp, the ger inside the ring, on the left.)", who="dulmaa", talk=["Ah. You've brought it. Good. Bring it to the pens, child, and stand by me. It isn't a loud song. It's hardly a song at all.", "It just says the same thing, over and over. This one's yours. This one's yours. This one's yours."]),
         dict(todo="Go to the yak and her calf. (The pens in the Ring Camp, just inside the gate.)", at=(RC, 36, 17), look="fm-yakback", name="A yak with her back turned", talk=["*The mother yak won't turn round. Close by, on very wobbly legs, is the smallest yak in the world. It's shivering.", "*Grandmother Dulmaa begins to play. She sings, very low. The same few notes, round and round. Snow comes down. Nobody moves.", "*Nothing happens for a long time.", "*Then one big ear turns.", "*The yak looks round. She looks for a good long while. And then she puts down her great heavy head, and starts to lick the snow off her calf.", "*Lee finds that he's holding Charlee quite tightly."])],
        ["Grandmother Dulmaa brought my fiddle back herself. She told me. She let it feed? She really did? Oh.", "*Nomin sits down, and doesn't say anything for a bit.", "I don't know why it works. My grandmother didn't know, either. Maybe everybody just needs somebody to say it to them enough times.", "This string's left over. You keep it."], [60, "gl-horsehair"],
        ["They've called the calf Lee. I hope you don't mind. It's a girl."], yes="I'll get you some strings")
    C.person("yakmum", RC, 36, 17, "fm-yak", "The mother yak", ["*She looks at Lee. Then she moves, just a little, so that he can see the calf.", "*She's very proud. She'd like you to say so."], when={"flag": "quest.fmsong.5"}, warm=True)
    C.person("yakcalf", RC, 37, 16, "fm-calf", "The smallest yak in the world", [C.G["iff"]({"flag": "quest.fmsong.5"}, C.lines(None, ["*Meh.", "*She falls over. She gets up. She looks round, to check that everyone saw."]), C.lines(None, ["*It's shivering. It looks up at Lee. Then it looks at its mother's back."]))], when={"flag": "quest.fmsong.4"}, warm=True)
    C.person("dulmaa2", RC, 39, 19, "fm-granny1", "Grandmother Dulmaa", [C.G["iff"]({"flag": "quest.fmsong.5"}, C.lines("frostmoor-dulmaa2", ["Look at the pair of them. I've been a doctor for fifty years, and I still don't know why that works.", "I just know you mustn't stop too soon."]), C.lines("frostmoor-dulmaa2", ["Softly, now. Go to the mother, and stand still."]))], when={"flag": "quest.fmsong.4"})
    games(C)


def games(C):
    """Three small things to do: catch a goat, slide on the ice, and play the ankle bones."""
    G = C.G; iff, sett, toast, choose, opt, run = (G[k] for k in ("iff", "sett", "toast", "choose", "opt", "run")); N = lambda *t: C.lines(None, list(t)); f = "fm.goat"
    # a goat loose in the maze: it hops off twice, and then runs out of maze
    for i, (x, y, t) in enumerate(((42, 15, ["*It's Tulga's best climber. It looks at Lee. It looks at the fence. Hup!", "*It lands on the other side, and trots off round the maze, waving its tail."]), (40, 13, ["*It lets Lee get this close. THIS close. Hup!", "*Over it goes. Charlee sits down and applauds."]), (43, 13, ["*There's nowhere left to hop. Lee has half a biscuit, though. The goat thinks about that.", "*It sits down, and lets Lee tie a bit of string round its neck. It looks as if this was its plan all along."])), 1):
        C.person(f"loose{i}", RC, x, y, "fm-goat2", "A goat on the loose", [*N(*t), sett(**{f"{f}.{i + 1}": True}), toast("It went further in! Follow that goat." if i < 3 else "Got it! Tell Tulga, by the gate.")], when={"flag": f"{f}.{i}", "not": f"{f}.{i + 1}"}, warm=True)
    a = next(a for a in C.actors if a["id"] == "frostmoor-goatboy"); L = lambda *t: C.lines(a["id"], list(t))
    a["talk"] = [iff({"flag": f + ".end"}, a["talk"], [iff({"flag": f + ".4"}, L("You CAUGHT her? Nobody's ever caught her! I've been standing here since breakfast!", "Here. It's my goat money. I've been saving it for a day like this.") + [sett(**{f + ".end": True}), *C.gives(30)],
        [iff({"flag": f + ".1"}, L("She's still in there. She's laughing at me. I can tell."), L("I'm in charge of the yaks. And the goats. And there's one goat I can't catch. She's in the maze.", "I built that maze so they couldn't get OUT. She just likes it.") + [choose("Catch the goat for Tulga?", opt("I'll get her!", [sett(**{f + ".1": True}), toast("Catch the goat in the pens.")]), opt("Not now", []))])])])]; C.finds.append(f + ".done")
    a["talk"][0]["else"][0]["then"].insert(2, sett(**{f + ".done": True}))
    # Ganaa's slide
    a = next(a for a in C.actors if a["id"] == "frostmoor-ice")
    a["talk"] = [*a["talk"], choose("Have a slide?", opt("Wheeeeee!", [{"sfx": "squeal"}, G["goto"](MK, 7, 16, "left"), *N("*WHEEEEEEEEEE! Past the pots! Past the tea! Past a very surprised lady!", "*Lee stops. Charlee doesn't. Charlee goes past, sitting down, going round and round, looking delighted.")]), opt("Not now", []))]
    # the ankle bones: remember what she threw
    a = next(a for a in C.actors if a["id"] == "frostmoor-bones"); L = lambda *t: C.lines(a["id"], list(t)); S = G["S"]; oops = L("Ha! No. You blinked."); again = lambda i: [choose("Another go?", opt("Yes!", [run(f"fmBones{i}")]), opt("Not now", []))]
    rounds = [("An easy one, to start.", "*She throws two bones. HORSE, then CAMEL.", "\"What was the FIRST one?\"", ["Horse", "Camel", "Goat"]), ("Not bad. Now three.", "*Click, click, click. GOAT, then SHEEP, then HORSE.", "\"What was in the MIDDLE?\"", ["Sheep", "Goat", "Horse"]),
              ("Hmm! Now a hard one. Watch my hands.", "*Four bones. CAMEL, GOAT, HORSE, GOAT. Then she sweeps ONE of them into her sleeve. Now there's a camel, a horse and a goat.", "\"Which one did I take?\"", ["Goat", "Sheep", "Camel"])]
    for i, (say, throw, q, os_) in enumerate(rounds, 1):
        win = [run(f"fmBones{i + 1}")] if i < 3 else L("...Well, I'll be jiggered. Thirty years, and I've been beaten by a boy with a dog.") + [iff({"flag": "fm.bones"}, L("Best of three hundred?"), L("Take this one. It's my second-luckiest. It always lands on horse. Nearly.") + [sett(**{"fm.bones": True}), *C.gives("gl-anklebone")])]
        o = [opt(os_[0], win), opt(os_[1], oops + again(i)), opt(os_[2], oops + again(i))]; S[f"fmBones{i}"] = L(say) + N(throw) + [choose(q, *(o[i % 3:] + o[:i % 3]))]
    a["talk"] = [*a["talk"], choose("Play the bones with Granny Tsetseg?", opt("Let's play!", [run("fmBones1")]), opt("Not now", []))]
    # out of doors at g67 even the lake can wait
    st = next(x for x in C.steps if x["map"] == FM and x["at"] == [0, 12]); st["do"] = [iff({"stage": "g67"}, N("*The lake can wait. Lee's place is by the fire tonight."), st["do"])]


def sent(C):
    """Who sends Lee: Grandmother Oyun, back by her fire once the hounds are home (after her part in part6.py is over)."""
    G = C.G; iff = G["iff"]; L = lambda t: C.lines("oyun", t); late = [f"g{i}" for i in (68, 69, *range(100, 111))]
    C.G["actors"].append(G["actor"]("frostmoor-oyun", FM, 16, 8, "oyun", [iff({"flag": "frostmoor.done"},
        L(["Sukh was at the fire last night. He talked till the moon went down. I'd forgotten how much he talks.", "Somebody noticed him. That was well done, lightbulb."]),
        L(["Listen to those hounds. They won't stop telling each other about it.", "There's one voice missing at my fire, though. Old Sukh. He carried everybody's news for forty winters. Now nobody brings him any.", "With grey ships about, people stay in, and shut their doors. That's when you lose somebody, and don't notice.", "His grandson Batu is at the Winter Market, up the north path. Go and see what he needs."]))], {"stage": late}, "Grandmother Oyun"))


def guide(C):
    """While Lee looks round the districts, the story's next step and the needle point back to Oyun's camp."""
    O, goals = C.G["objectives"], C.G["goals"]; O["g64?glOyun"] = "Which way did the blizzard blow? Look at the ger doors in Oyun's camp."; O["g64"] = "The sled-hounds are lost. Ask Grandmother Oyun (by the fire in her camp), then find which way they went."
    goals["g64"][FM + "?glOyun"] = [11, 5]
    for st in ("g64", "g65"): goals[st][MK] = [23, 32]; goals[st][RC] = [46, 20]


def camp(C):
    """Oyun's old camp (maps.py), painted with the same gers as the rest of the town, a lake that's frozen, and its two storehouses."""
    awake = [f"g{i}" for i in (64, 65, *range(68, 111))]  # not in the sad scene, g67
    C.thing("post1", FM, 14, 6, "The signpost", ["*UP: THE WINTER MARKET. HOT DUMPLINGS. LEFT: THE RING CAMP. MIND THE GOAT."], when={"stage": awake})
    C.thing("post2", FM, 3, 20, "The signpost", ["*LEFT: THE RING CAMP. MIND THE GOAT. Something has eaten the corner of the sign."], when={"stage": awake})
    C.dress(FM, [("made/ger:c8502e", 4, 5, 3), ("made/ger:2e6ab0", 10, 4, 3), ("made/ger:3a8a5a", 18, 5, 3), ("made/ger:d09a2c", 5, 12, 3), ("made/ger:8a4a9a", 22, 11, 3), (STORE, 25, 4, 3), (STORE + "|hue=200", 25, 18, 3),
        ("made/signpost", 13.6, 5, 1.2, 1), ("made/signpost", 2, 18, 1.2, 1), ("made/lantern", 17, 2, 1, 1), ("made/haystack", 7, 17, 1.5, "flat"), ("made/icelake", 13.9, 20, 8.9, "flat")],
        cover=[(4, 3, 6, 5), (10, 2, 12, 4), (18, 3, 20, 5), (5, 10, 7, 12), (22, 9, 24, 11), (25, 3, 27, 4), (25, 17, 27, 18), (7, 17, 7, 17)], grade={**SNOW, "water": ((196, 220, 236), .9, 1.25), "rock": ((176, 188, 208), .85, 1.12), "path": ((186, 170, 150), .6, 1.0)})


def art(A):
    """Frostmoor's own drawings: gers, and a river frozen as it fell."""
    import numpy as np
    from PIL import Image, ImageDraw, ImageFilter
    shade, rgbof, INK, thing = A.shade, A.rgbof, A.INK, A.thing
    def ger(W, H, name):
        def draw(im, d, k, col="c8502e"):  # white felt on a round frame, ropes round it, a crown to let the smoke out, one painted door
            c, felt = rgbof(col), (240, 236, 226); cx = W / 2; top, eave, foot = H * .20, H * .52, H * .93; rx = W * .455
            d.ellipse(((cx - rx * 1.03) * k, (foot - .22) * k, (cx + rx * 1.03) * k, (foot + .17) * k), fill=(120, 130, 150, 120))
            wall = lambda m: (m.rectangle(((cx - rx) * k, eave * k, (cx + rx) * k, (foot - .12) * k), fill=255), m.ellipse(((cx - rx) * k, (foot - .30) * k, (cx + rx) * k, (foot + .06) * k), fill=255))
            shade(im, ((cx - rx) * k - 9, eave * k - 9, (cx + rx) * k + 9, (foot + .1) * k), felt, wall, .70, 1.06); q = ImageDraw.Draw(im); r = np.random.default_rng(int(W * 10))
            for i in range(1, 16):  # folds in the felt
                x = cx - rx + 2 * rx * i / 16; q.line((x * k, (eave + .16) * k, (x + r.uniform(-.02, .02)) * k, (foot - .10) * k), fill=(204, 198, 186), width=5)
            for y in (.40, .74): yy = eave + (foot - eave) * y; q.arc(((cx - rx) * k, (yy - .20) * k, (cx + rx) * k, (yy + .16) * k), 4, 176, fill=(142, 104, 66), width=int(.045 * k))
            roof = [(cx + rx * 1.08 * np.cos(a), eave + .10 + .20 * np.sin(a)) for a in np.linspace(np.pi, 0, 30)] + [(cx + W * .10, top), (cx - W * .10, top)]
            shade(im, ((cx - rx * 1.1) * k, (top - .1) * k, (cx + rx * 1.1) * k, (eave + .4) * k), (246, 243, 236), lambda m: m.polygon([(x * k, y * k) for x, y in roof], fill=255), .74, 1.05); q = ImageDraw.Draw(im)
            for i in range(-6, 7): q.line(((cx + i * W * .014) * k, (top + .04) * k, (cx + rx * 1.02 * i / 6.4) * k, (eave + .10 + .19 * (1 - (i / 6.4) ** 2) ** .5) * k), fill=(212, 206, 196), width=5)
            band = [(cx + rx * 1.085 * np.cos(a), eave + .10 + .21 * np.sin(a)) for a in np.linspace(np.pi, 0, 40)]; q.line([(x * k, y * k) for x, y in band], fill=INK, width=int(.17 * k)); q.line([(x * k, y * k) for x, y in band], fill=c, width=int(.13 * k))
            for i in range(1, 39, 2): x, y = band[i]; z = .038; q.polygon([(x * k, (y - z) * k), ((x + z) * k, y * k), (x * k, (y + z) * k), ((x - z) * k, y * k)], fill=(246, 224, 168))
            shade(im, ((cx - W * .13) * k, (top - .14) * k, (cx + W * .13) * k, (top + .12) * k), c, lambda m: m.ellipse(((cx - W * .115) * k, (top - .11) * k, (cx + W * .115) * k, (top + .09) * k), fill=255)); q = ImageDraw.Draw(im); q.ellipse(((cx - W * .085) * k, (top - .08) * k, (cx + W * .085) * k, (top + .05) * k), fill=(64, 46, 40))
            for i in (-1, 0, 1): q.line(((cx + i * W * .05) * k, (top - .08) * k, (cx + i * W * .05) * k, (top + .05) * k), fill=(232, 178, 92), width=6)
            q.rectangle(((cx + W * .045) * k, (top - .42) * k, (cx + W * .075) * k, top * k), fill=(84, 82, 86), outline=INK, width=4); sm = Image.new("RGBA", im.size, (236, 238, 244, 0)); sd = ImageDraw.Draw(sm)
            for i in range(5): z = .06 + i * .028; x, y = cx + W * .06 + i * .09, top - .46 - i * .085; sd.ellipse(((x - z) * k, (y - z) * k, (x + z) * k, (y + z) * k), fill=(236, 238, 244, 150 - i * 22))
            im.alpha_composite(sm.filter(ImageFilter.GaussianBlur(k * .03))); w, dt = min(.46, W * .12), eave + .18
            shade(im, ((cx - w - .1) * k, (dt - .1) * k, (cx + w + .1) * k, (foot + .08) * k), c, lambda m: m.rounded_rectangle(((cx - w - .06) * k, (dt - .06) * k, (cx + w + .06) * k, (foot + .05) * k), 10, fill=255), .75, 1.15); shade(im, ((cx - w) * k, dt * k, (cx + w) * k, foot * k), (206, 104, 44), lambda m: m.rectangle(((cx - w + .03) * k, (dt + .03) * k, (cx + w - .03) * k, (foot + .02) * k), fill=255), .72, 1.18, 3); q = ImageDraw.Draw(im)
            h = foot - dt; q.rounded_rectangle(((cx - w * .62) * k, (dt + h * .16) * k, (cx + w * .62) * k, (dt + h * .84) * k), 12, outline=(246, 206, 112), width=9); z = w * .30; my = dt + h * .5; q.polygon([(cx * k, (my - z * 1.2) * k), ((cx + z) * k, my * k), (cx * k, (my + z * 1.2) * k), ((cx - z) * k, my * k)], fill=(54, 112, 170), outline=(246, 206, 112), width=6); q.ellipse(((cx + w * .70) * k, (my - .03) * k, (cx + w * .70 + .06) * k, (my + .03) * k), fill=(240, 208, 120))
            for x, z in ((cx - rx * .8, .22), (cx + rx * .72, .26), (cx - rx * .45, .16)): q.ellipse(((x - z) * k, (foot - .04) * k, (x + z) * k, (foot + .15) * k), fill=(246, 249, 254))
        draw.__name__ = name; thing(W, H)(draw)
    ger(4.2, 3.15, "ger"); ger(6.2, 4.2, "bigger")

    def soft(im, k, pts, blur):  # cuts a picture to a shape whose edge melts away
        m = Image.new("L", im.size, 0); ImageDraw.Draw(m).polygon(pts, fill=255); m = m.filter(ImageFilter.GaussianBlur(k * blur)); a = np.array(im); a[..., 3] = (a[..., 3] * (np.asarray(m) / 255.)).astype(np.uint8); im.paste(Image.fromarray(a), (0, 0))

    @thing(8.9, 7.4)
    def icelake(im, d, k, _="1"):  # frozen right across, with a few long cracks and some drifted snow
        d.rectangle((0, 0, im.width, im.height), fill=(186, 212, 228)); r = np.random.default_rng(5); lay = Image.new("RGBA", im.size, (0, 0, 0, 0)); q = ImageDraw.Draw(lay)
        for _i in range(26): x, y, z = r.uniform(0, 8.9) * k, r.uniform(0, 7.4) * k, r.uniform(.4, 1.1) * k; q.ellipse((x - z * 1.6, y - z * .5, x + z * 1.6, y + z * .5), fill=((226, 240, 248, 120), (156, 194, 216, 110))[_i % 2])
        im.alpha_composite(lay.filter(ImageFilter.GaussianBlur(k * .25))); q = ImageDraw.Draw(im)
        for _i in range(9):
            x, y, a = r.uniform(.8, 7.4), r.uniform(.8, 6.4), r.uniform(0, 6.28); p = [(x * k, y * k)]
            for _j in range(6): a += r.uniform(-.5, .5); x += np.cos(a) * .38; y += np.sin(a) * .26; p.append((x * k, y * k))
            q.line(p, fill=(140, 176, 200, 255), width=6); q.line([(u + 4, v + 6) for u, v in p], fill=(244, 250, 254, 255), width=4)
        soft(im, k, [((4.45 + np.sign(np.cos(a)) * abs(np.cos(a)) ** .42 * 4.3 * (1 + .015 * np.sin(5 * a))) * k, (3.7 + np.sign(np.sin(a)) * abs(np.sin(a)) ** .42 * 3.5) * k) for a in np.linspace(0, 6.283, 80)], .07)

    @thing(4, 9)
    def icefall(im, d, k, _="1"):
        r = np.random.default_rng(4); shade(im, (0, 0, 4 * k, 9 * k), (196, 222, 238), lambda m: m.polygon([(.5 * k, .2 * k), (3.6 * k, 0), (3.9 * k, 4 * k), (3.5 * k, 8.9 * k), (.3 * k, 8.8 * k), (.1 * k, 4 * k)], fill=255), .82, 1.14, 2); q = ImageDraw.Draw(im)
        for i in range(70):
            x, y, h, w = r.uniform(.3, 3.6), r.uniform(.2, 7.4), r.uniform(.7, 2.0), r.uniform(.07, .19); v = r.uniform(.84, 1.08); col = tuple(min(255, int(u * v)) for u in (206, 230, 244))
            q.polygon([((x - w) * k, y * k), ((x + w) * k, y * k), ((x + w * .3) * k, (y + h * .7) * k), (x * k, (y + h) * k), ((x - w * .4) * k, (y + h * .6) * k)], fill=col, outline=(142, 178, 204), width=3); q.line(((x - w * .4) * k, (y + .06) * k, (x - w * .15) * k, (y + h * .6) * k), fill=(250, 253, 255), width=7)
        soft(im, k, [(.7 * k, .4 * k), (2 * k, .25 * k), (3.4 * k, .4 * k), (3.6 * k, 3 * k), (3.35 * k, 6 * k), (3.6 * k, 8.5 * k), (2 * k, 8.75 * k), (.5 * k, 8.4 * k), (.65 * k, 5 * k), (.4 * k, 2.4 * k)], .16)
