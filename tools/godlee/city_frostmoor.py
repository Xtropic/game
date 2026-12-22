"""Frostmoor, grown into a medium town on the cold steppe (Part 6, g64 on). Two districts:
  The Winter Market, north:  the frozen river is the high street. Stalls stand on the ice; gers, storehouses and booths crowd both banks.
  The Ring Camp, west:       the herders' winter camp, set out in a ring as camps were long ago, with pens like a maze, a horse line,
                             the eagle hunters' rock and a snowy wood.
The market's river runs down to the camp, so the old camp, the market and the ring make one big loop. Drawn and wired by cities.py.
Inspired by winter life in Mongolia, and checked: every ger door faces south; the stove stands in the middle; guests step over the
doorstep, never on it. The edges are snowy hills ("cliff", coloured white) with clumps of "tree" (snowy pines here, and solid), never "pines", which
the game lets Lee walk through."""
import math

FM, MK, RC = "gl-frostmoor", "gl-fm-market", "gl-fm-ring"
GA, GB, STORE, FARM, HALL, T1, T2 = "frostmoor/ger_a", "frostmoor/ger_b", "frostmoor/storehouse", "greyford/farmhouse", "clanghammer/enginehall", "spirecamp/tent_a", "spirecamp/tent_b"
DOOR = {GA: .70, GB: .64, STORE: .35, FARM: .72, HALL: .70, T1: .60, T2: .66}
TEA, BASKET, POTS, COAL = "cloudspire/cut_teastall", "cloudspire/cut_basketstall", "clanghammer/stall_pots", "clanghammer/stall_coal"

FOLK = {k.replace("_", "-"): v for k, v in dict(
    fm_batu=dict(of="rc-yangchen", hue=170, battle=True), fm_nomin=dict(of="rc-solongo", hue=195), fm_tsend=dict(of="rc-tenzin", hue=-25, light=.85), fm_cook=dict(of="rc-lhamo", hue=-20),
    fm_sukh=dict(of="azar", hue=20), fm_singer=dict(of="rc-herder", hue=200), fm_carver=dict(of="rc-herder", hue=100, light=.85), fm_granny1=dict(of="oyun", hue=160), fm_granny2=dict(of="oyun", hue=265),
    fm_woman1=dict(of="rc-sonam", hue=-20, light=.9), fm_woman2=dict(of="rc-shirin", hue=190), fm_felter=dict(of="rc-lhamo", hue=130), fm_trader=dict(of="azar", hue=-60), fm_lama=dict(of="rc-lungten", hue=0),
    fm_eagler1=dict(of="rc-kaveh", hue=-35, light=.9), fm_eagler2=dict(of="rc-eagler", hue=-15, light=.9), fm_herder1=dict(of="pasang", hue=90), fm_herder2=dict(of="rc-kaveh", hue=170), fm_horse=dict(of="rc-herder", hue=-30),
    fm_kid1=dict(of="rc-kiteboy", hue=0, h=1.25), fm_kid2=dict(of="rc-yangchen", hue=-70, h=1.25), fm_kid3=dict(of="rc-flick", hue=140, h=1.2), fm_boy=dict(of="rc-yangchen", hue=70, h=1.5), fm_saran=dict(of="rc-saran", hue=0, light=1.15),
    fm_yak=dict(of="cs-yak", hue=-5, light=.75, head=0, h=1.6), fm_calf=dict(of="cs-yak", hue=8, light=1.25, head=0, h=.95), fm_goat=dict(of="cs-goat", h=1.1), fm_chest=dict(of="cs-chest")).items()}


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
        door = DOOR[p.split("|")[0]]; dx = min(x + w - 1, int(x + w * door))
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
            if m.g[y][x] == "T" and not (wood[0] <= x <= wood[2] and wood[1] <= y <= wood[3]) and math.sin(x * .55 + 1.3 * math.sin(y * .4)) + math.sin(y * .62 + 1.1 * math.sin(x * .33) + 2) + .5 * math.sin(x * 2.1 + y * 1.7) > 4 * trees - 2: m.put(x, y, "c")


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
    market(C); ring(C); ways(C); quests(C); looks(C); sent(C)


SNOW = {"water": ((196, 220, 236), .9, 1.25), "cliff": ((232, 239, 248), .93, 1.0), "path": ((186, 170, 150), .6, 1.0), "cobble": ((170, 164, 160), .7, .95)}


def ways(C):
    C.patch(FM, {(15, 0): "exit", **{(15, y): "trail" for y in range(1, 7)}, **{(14, y): "trail" for y in range(6, 10)}, (0, 19): "exit", **{(x, 19): "trail" for x in range(1, 13)}})
    C.way(FM, 15, 0, MK, 23, 32, "up"); C.way(FM, 0, 19, RC, 45, 20, "left")
    # after the ice gorge, while somebody's hurt, nobody goes shopping: the ways out are kept, kindly, till the morning
    for id, x, y, look, name in (("hush1", 15, 1, "fm-granny2", "A quiet neighbour"), ("hush2", 1, 19, "fm-herder2", "A quiet herder")):
        C.person(id, FM, x, y, look, name, ["Not tonight, little one. Go and sit with your friend by the fire."], when={"stage": "g67"}, warm=True)


def market(C):
    m = C.district(MK, "The Winter Market", start=(23, 31), fill="tree", grade=SNOW)
    m.land(1, 2, 46, 31, "*", 1.5, 3)
    lane(m, "_", 5, (0, 15), (9, 14), (19, 16), (30, 15), (41, 13)); m.rect(44, 11, 46, 19, "-"); m.rect(0, 14, 2, 20, "_"); m.rect(0, 14, 0, 20, "T")   # the frozen river: the high street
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
    h(GA, 3, 10, 4, room="sukh"); h(FARM + "|roof=f4f8ff,wall=f0e4d0", 8, 10, 5, deep=4, room="kitchen"); h(GB + "|hue=180", 14, 10, 4, knock=["*\"Hold your dog!\" shouts somebody inside. That's how you say hello at a ger. Charlee has never been so proud."])
    h(STORE, 18, 10, 3, knock=["*A storehouse full of wool. Lee leans on the door, and it leans back."]); h(GA + "|hue=215,roof=f0f0f4", 24, 10, 6, deep=4, room="song"); h(STORE + "|hue=200,storey=1", 30, 10, 3, knock=["*Four floors of hats. Loughlan must never, ever hear about this place."])
    h(HALL + "|hue=-20,roof=f0f2fa", 35, 9, 8, deep=4, room="hall")
    # the lane behind
    h(GB, 5, 4, 4, knock=["*Two people inside are playing a game with bones. \"HORSE!\" shouts one. \"That's a goat,\" says the other. \"It's a FAST goat.\""]); h(GA + "|hue=120", 14, 4, 4, knock=["*It smells of milk and woodsmoke. Somebody is singing a baby to sleep. Lee tiptoes away. Charlee's claws go tik, tik, tik."])
    h(GB + "|hue=60,wall=f0e4d0", 28, 4, 4, knock=["*A lady opens the door, puts a hot stone in each of Lee's pockets, and shuts it again. Oh, that's NICE."]); h(GA + "|hue=20", 36, 4, 4, knock=["*Nobody's in. There's a stick across the door. That means: back soon."])
    # south bank
    h(GB + "|hue=200", 3, 26, 4, room="games"); h(STORE + "|hue=30", 8, 26, 3, knock=["*Dried meat and flour, up off the ground where the mice can't get it. A mouse on the step looks very cross about it."]); h(GA + "|hue=170,wall=f2ecd8", 14, 26, 4, knock=["*A voice says, \"Come in, but mind the step!\" You must never tread on a ger's doorstep. Lee steps over it, bumps his head on the top, and decides to come back later."])
    h(FARM + "|roof=f4f8ff,wall=dce4ec", 18, 26, 4, room="post"); h(GB + "|hue=-25", 26, 26, 4, knock=["*Somebody is beating a drum, or a carpet, or a drum with a carpet on it."]); h(STORE + "|hue=150", 32, 26, 3, knock=["*The candle store. No knocking. No smoking. No sneezing."]); h(GA + "|hue=250", 36, 26, 4, room="scarf"); h(GB + "|hue=100,roof=f4f4f8", 41, 26, 4, knock=["*Six children in one bed look at Lee. \"We're not asleep,\" says one. \"We ARE,\" say the others."])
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
    m.dots("y", (32, 3)); m.dots("T", (10, 3), (12, 7), (33, 7), (17, 30), (34, 30), (5, 29), (29, 24), (44, 24), (13, 24), (26, 7), (3, 7), (40, 29), (12, 29)); m.dots("R", (43, 3), (20, 24))

    C.room("sukh", "Grandfather Sukh's ger", ["kk_kk", "_____", "b_c_b", "_____", "x___w", "_____"])
    C.room("kitchen", "The Dumpling Pot", ["kk_cc_k", "_______", "_sss___", "_______", "tt___tt", "_______"])
    C.room("song", "The Song Ger", ["m_kkk_m", "_______", "b__c__b", "b_____b", "_______", "x_____x", "_______"])
    C.room("hall", "The Trading Hall", ["kkkk_kkkk", "_________", "_ss___ss_", "_________", "_ss___ss_", "_________", "x_______x", "_________"])
    C.room("games", "The Bone Players' ger", ["k_k_k", "_____", "b_c_t", "_____", "x____", "_____"])
    C.room("post", "The Post Riders' Rest", ["b_b_b_k", "_______", "___c___", "_______", "x_t___w", "_______"], rest=True)
    C.room("scarf", "The Blue Scarf Shop", ["kk_kk", "_____", "_sss_", "_____", "m___x", "_____"])

    P = C.person
    P("gate", MK, 25, 29, "fm-saran", "Auntie Odval at the gate", when={"not": "quest.fmletter.end"}, talk=["Welcome to the Winter Market! In summer, this is a river. In winter, it's the high street. We just move the shops.", "Keep to the bits with stalls on. We drill a hole every morning to see how thick the ice is. If it's thinner than my hand is long, we all stay home."])
    P("tsend", MK, 20, 19, "fm-tsend", "Tsend, who sells one of everything", ["One boot! One mitten! One ear-flap! If you've lost ONE, I've got the other!", "L:Where do you find them?", "Everybody drops one. Nobody ever drops two."])
    P("teaman", MK, 11, 15, "fm-woman1", "Oyuna the tea-seller", ["Tea! With milk! And SALT! Go on. Don't make that face till you've tried it.", "*Lee tries it. He makes the face. Then he finishes the cup.", "They always finish the cup."])
    P("ice", MK, 33, 17, "fm-kid1", "Ganaa, who slides", ["Watch this! Wheeeeee...", "*He slides past.", "...eeeeee! Ice is slippery because the very top of it is always a tiny bit runny!", "*He slides past the other way.", "How do I STOP?"], warm=True)
    P("fur", MK, 39, 14 - 1, "fm-trader", "Dorj the boot-seller", ["Boots! Felt inside, leather outside, and the toes turn up.", "L:Why do the toes turn up?", "Some say it's so you don't scratch the ground when you walk. I say it's because they're happy boots."])
    P("cold", MK, 30, 12, "fm-herder2", "An old man with ice in his beard", ["Cold? This isn't cold. When it's cold, your breath freezes and falls on your boots.", "Do you know, when it's forty below, everyone agrees. Forty below is forty below on BOTH kinds of thermometer.", "*Charlee has stopped listening. Charlee is inside Lee's coat."])
    P("lama", MK, 21, 6, "fm-lama", "The lama with the broom", ["Walk round the white shrines the way the sun goes. It's a good place to put down your worries.", "L:Do people come back for them?", "Hardly ever. I sweep them up."])
    P("goat", MK, 12, 21, "fm-goat", "A goat in the queue", ["*The goat is waiting. It isn't clear what for. There are now four people waiting behind it."], warm=True)
    P("queue", MK, 14, 21, "fm-granny1", "A lady behind the goat", ["I don't know what we're queueing for, dear. But the goat got here first, and the goat looks very sure."])
    P("crunch", MK, 18, 28, "fm-kid3", "Zaya, who listens to snow", [tide(C, "crunch", ["When the grey blizzard came, I went out to listen. I walked on the grey snow, and it didn't make ANY noise. Not a crump. Not a squeak. I ran home."], ["All the grey snow's gone. I've checked. I jumped on everything."], ["There's a bit of quiet snow again. Out on the east side. I've put a stick in it, so nobody steps there."], ["I've walked on every bit of snow there is. It ALL squeaks. I'm so tired."], "glHounds"),
      "Walk on this bit. Hear that? When it's a bit cold, snow goes crump. When it's VERY cold, snow goes squeeeak.", "I can tell how many jumpers to wear with my eyes shut. Today is a three-jumper squeak."], warm=True)
    P("wool", MK, 41, 28, "fm-woman2", "Sarnai the camel-hair seller", ["Camels with two humps grow a great big winter coat. In spring it falls off all by itself, in lumps. We just walk along behind with a sack.", "It's the only animal that undresses for you."])
    P("back", MK, 7, 6, "fm-carver", "Bold the carver", ["I'm carving a horse's head. It's for the top of a fiddle. Every fiddle here has a horse on it.", "This is the fourth one today. The first three came out as ducks."])
    P("sukh", "in:sukh", 3, 1, "fm-sukh", "Grandfather Sukh", ["Come in, come in. You sit on that side, the guests' side. Mind the stove. It's always in the middle, so nobody's far from it.",
      C.G["iff"]({"flag": "quest.fmletter.end"}, C.lines("frostmoor-sukh", ["The box is empty. *He shows Lee. He's shown everybody.* Fifty winters, and it's EMPTY.", "I keep dumplings in it now."]), C.lines("frostmoor-sukh", ["I was a post rider, you know. The fastest on the steppe. These days it takes me a while to get to the door."]))])
    P("cook", "in:kitchen", 4, 1, "fm-cook", "Auntie Khulan", ["Buuz! Little steamed dumplings, full of meat and hot soup. Bite a tiny hole first and drink the soup, or it goes down your chin.", "*Lee has soup on his chin.", "They never listen. It's fine. That's what chins are for."])
    P("eater", "in:kitchen", 5, 3, "fm-herder1", "A herder with a very full mouth", ["Mmf mmf mmmf.", "L:Pardon?", "Mmf. MMMF.", "*He gives Lee a thumbs up. It seems to have been about dumplings."])
    P("throat", "in:song", 2, 1, "fm-singer", "Chuluun the throat singer", ["*He takes a breath. Out comes a growl as low as a bear. Then, on top of it, a whistle as high as a bird. Both at once. Out of ONE man.", "You sing the low note. Then you change the shape of your mouth, till one of the little high notes hiding inside it comes out to play.", "My grandfather learned it from the wind. I learned it from my grandfather. He was easier to ask."])
    P("nomin", "in:song", 4, 1, "fm-nomin", "Nomin the fiddle-player", ["It's called a horse-head fiddle. Only two strings. You'd be surprised how much you can say with two."])
    P("bookkeep", "in:hall", 4, 1, "fm-woman2", "Madam Erdene of the Trading Hall", ["People ride for ten days to get here. They bring wool, and they go home with tea.", "Long ago tea was pressed into hard bricks, and you could pay for a sheep with it. Then drink the change."])
    P("lost", "in:hall", 4, 5, "fm-kid3", "A girl on somebody's shoulders", ["*There's nobody under her. She's standing on a sack.", "I'm being TALL. It's my turn. It's been my turn since Tuesday."], warm=True)
    P("bones", "in:games", 3, 1, "fm-granny2", "Granny Tsetseg, the bone champion", ["Sheep's ankle bones! Every one has four sides. Horse, camel, sheep, goat. You flick yours, and hit one that matches.", "I've been champion for thirty years. My secret is, I'm very good. My other secret is, I'm sitting on the good ones."])
    P("batu", MK, 20, 28, "fm-batu", "Batu, who wants to ride", ["Riders used to carry the post right across the steppe. A new horse at every camp, and off again! They could go further in a day than most people went in a week."])
    P("resting", "in:post", 5, 1, "fm-woman1", "A post rider with her boots off", ["Shh. My feet are asleep. I'm just waiting for the rest of me.", {"heal": True}, "*Lee has a sit by the stove. Everyone feels a great deal better. Charlee is so close to it that he's steaming."])
    P("scarves", "in:scarf", 2, 1, "fm-granny1", "Mrs Altan, who sells scarves", ["Blue silk, for the big blue sky. When you want to say thank you, or welcome, or I'm proud of you, you give one of these. With both hands. Never just one.", "It means: all of me is saying this, not just half."])
    C.shop("gl-buuz", "cook", "The Dumpling Pot", "Everything's hot. The bench is hot. The cook is hot. Mind the soup.", [["milktea", 11], ["aaruul", 7], ["salve", 15], ["willowbark", 10], ["gl-anklebone", 60]], "Auntie Khulan sells milk tea and dried curds, and lucky bones she wins at games.")
    C.shop("gl-khadag", "scarves", "The Blue Scarf Shop", "Please try things on. Please take them off again.", [["gl-khadag", 65], ["gl-pompom", 30], ["gl-frostbead", 68], ["salve", 15]], "Mrs Altan sells silk scarves the colour of the sky.")
    C.board("board1", MK, 26, 28, ["*NOTICE: The river will be a river again in spring. Please move your shop BEFORE then. Yes, Tsend, this means you.", "*FOUND: one mitten. LOST: one mitten. (Somebody has drawn an arrow from one to the other.)", sw(C, None, ["*THANK YOU to whoever brought the sled-hounds home. The kennels are very noisy again. It's wonderful."], ["*MISSING: every sled-hound in Frostmoor. Big ones, small ones, and Birch. Please, please look out for them."])])

    C.hat("fm-teapot", "A tiny felt hat with a very pointy top", "Frostmoor, the Winter Market, behind the carpets")
    C.find("teahat", MK, 4, 17, "*Behind the rolled-up carpets there's a tiny felt hat with a point on top like a tent. It's either for a baby, or for a teapot.", "hat.fm-teapot")
    C.find("woodpile", MK, 3, 30, "*At the end of the little lane, behind the woodpile, a chest. Somebody's written on it in the frost: YOU FOUND IT. BRRR.", 50, "fm-chest", "A frosty chest")
    C.find("eastend", MK, 42, 31, "*Under the last pine there's a purse, frozen as stiff as a biscuit. Lee warms it in his hands till it opens.", 40)
    C.find("shrine", MK, 26, 4, "*Behind the white shrine, somebody has left a honey salve and a note. FOR SORE KNEES. I HAVE BEEN WALKING ROUND THIS ALL DAY.", "salve")
    C.find("frozen", MK, 43, 19, "*Where the river goes over the edge, it has frozen solid, halfway through falling. There's something caught behind the icicles. It's a coil of copper wire.", "gl-copper")
    C.find("bones", "in:games", 4, 4, "*Under the bench: one ankle bone, horse side up. Granny Tsetseg looks the other way and whistles.", "gl-anklebone")
    C.find("hall", "in:hall", 8, 3, "*Behind a tower of tea bricks: a tidy pile of coins, and a note. CHANGE. Nobody seems to know whose.", 30)
    hills(m, .42)
    C.wild(MK, "snow", 16, ["fog-reedcat", "snow-strider"], "gl-spar6")


def ring(C):
    m = C.district(RC, "The Ring Camp", start=(45, 20), fill="tree", grade=SNOW)
    m.land(1, 1, 46, 32, "*", 1.6, 9)
    # the ring road, round the whole camp, and the spokes into the middle
    pts = [(round(21 + 10.5 * math.cos(a * math.pi / 16)), round(17 + 7.2 * math.sin(a * math.pi / 16))) for a in range(33)]; lane(m, ".", 2, *pts)
    lane(m, ".", 2, (21, 9), (21, 26)); lane(m, ".", 2, (32, 20), (46, 20)); lane(m, ".", 2, (8, 0), (8, 7), (13, 11)); lane(m, ".", 1, (2, 17), (10, 17))
    lane(m, ".", 2, (21, 25), (21, 31)); lane(m, ".", 1, (6, 31), (40, 31)); lane(m, ".", 1, (30, 24), (34, 31))
    lane(m, ".", 1, (10, 7), (31, 7)) ; lane(m, ".", 1, (31, 7), (31, 13))
    m.exit([(8, 0), (9, 0)], MK, 2, 16, "right"); m.exit([(47, 20), (47, 21)], FM, 2, 19, "right"); m.rect(46, 20, 46, 21, ".")
    h = houses(m)
    h(GB + "|hue=190", 11, 6, 4, room="felt"); h(GA, 17, 6, 5, deep=4, room="elder"); h(GB + "|hue=-15", 24, 6, 4, knock=["*\"Hold your dog!\" says a voice. \"I'm holding him,\" says Lee. \"Good,\" says the voice. \"Mine's asleep, and he needs it.\""])
    h(GA + "|hue=100", 3, 16, 4, knock=["*Lee pats the wall. It's felt: thick, squashed-up wool, two or three layers of it. Outside it's freezing. Inside, somebody is sweating and eating noodles."]); h(GB + "|hue=30", 3, 23, 4, knock=["*It takes about an hour to put up a ger, and about an hour to take it down. The people in this one are having a row about which way round they're going."])
    h(GA + "|hue=210,wall=f4ead8", 14, 16, 4, room="doctor"); h(GB + "|hue=150", 25, 16, 4, knock=["*A boy pokes his head out of the door. \"We're all in here,\" he says. \"All what?\" \"All of us.\" There seem to be about nineteen."])
    h(GB, 9, 30, 4, knock=["*Somebody's asleep, and somebody's telling them they're not asleep, they're just resting."]); h(GA + "|hue=170", 15, 30, 4, room="school"); h(GB + "|hue=220,roof=f2f2f8", 25, 30, 4, knock=["*A sign with a picture of a bear on it. Under it: NOT REALLY. WE JUST LIKE THE QUIET."])
    h(STORE + "|hue=15", 41, 29, 3, knock=["*The saddle store. Every saddle has its owner's name on. One just says MINE."]); h(STORE + "|hue=190", 28, 12, 3, knock=["*Hay to the ceiling. Something in the hay is having a lovely time."])
    h(GA + "|hue=-20", 34, 7, 4, room="eagle")
    # the middle: the ring fire, seats, and the stone heap on its little rise
    m.dots("F", (20, 20), (23, 20)); m.dots("x", (19, 19), (24, 19)); m.dots("R", (17, 22), (19, 22), (18, 23)); m.prop("cloudspire/cut_pole", 18, 22, 1.5, solid=1); m.prop("made/barrels", 25, 22, 1.8)
    m.prop("made/loom", 13, 20, 3); m.prop("made/carpets", 15, 18, 2.8, solid=2); m.prop("made/loom", 14, 23, 3) if all(m.g[23][x] in "*." for x in (14, 15, 16)) else None
    h(T2, 26, 20, 3, knock=["*A travelling tinker's tent. Everything in it is hanging up, including the tinker, who is asleep in a hammock."])
    # the pens: a maze of fences, with hay at its heart
    pens = ["fffffffffff", "f....f....f", "f.ff.f.ff.f", "f.fy...f..f", "f.fffff.f.f", "f.......f.f", "f...fffff.f", "f...f.....f", "fff.fffffff"]
    for j, row in enumerate(pens):
        for i, c in enumerate(row): m.put(35 + i, 10 + j, "*" if c == "." else c)
    lane(m, ".", 1, (38, 18), (38, 20)); lane(m, ".", 1, (33, 10), (33, 20))
    # the horse line, and the eagle hunters' rock with its stair
    m.rect(36, 24, 43, 24, "f"); m.dots("y", (36, 25), (40, 25), (43, 25)); m.prop("made/barrels", 38, 27, 1.8); m.prop("made/crates", 36, 29, 2)
    m.rect(33, 2, 45, 4, "c"); m.rect(39, 1, 45, 2, "*"); m.rect(39, 3, 45, 4, "S"); m.stairs(41, 3, 42, 4); lane(m, ".", 1, (42, 5), (42, 9), (32, 9)); m.rect(44, 5, 46, 10, "T")
    # the snowy wood, down in the corner, with a clearing in it
    m.rect(1, 26, 7, 30, "T"); m.rect(3, 28, 5, 29, "*"); lane(m, "*", 1, (5, 29), (6, 31)); m.dots("T", (12, 26), (14, 25), (9, 27), (29, 27), (31, 28), (12, 3), (15, 2), (28, 3), (30, 5), (8, 20), (9, 13), (30, 2), (6, 8), (24, 2))
    m.dots("R", (33, 15), (26, 25), (13, 27)); m.rect(2, 20, 2, 24, "T"); m.dots("y", (10, 21), (30, 10), (13, 4))
    for pic, x, y, w in (("made/crates", 4, 18, 2), ("made/barrels", 8, 23, 1.8), ("made/crates", 12, 8, 2), ("made/barrels", 26, 8, 1.8), ("made/barrels", 19, 28, 1.8), ("made/crates", 23, 28, 2), ("made/barrels", 14, 12, 1.8)): m.prop(pic, x, y, w) if all(m.g[y][x + i] == "*" for i in range(round(w))) else None
    m.hang("made/washing:41", 10, 9, 4.8, 1.8); m.hang("made/bunting:1", 18, 18, 5, 2.4); m.hang("made/washing:42", 26, 28, 4.6, 1.8)
    for x, y in ((18, 8), (23, 8), (7, 5), (45, 19), (33, 19), (20, 28), (13, 17), (33, 23), (7, 16)): m.prop("made/lantern", x, y, 1) if m.g[y][x] in "*." else None

    C.room("felt", "The Felt-Maker's ger", ["yy_kk", "_____", "y_c_t", "_____", "x___m", "_____"])
    C.room("elder", "The Big Ger", ["m_kkk_m", "_______", "b__c__b", "_______", "x_____w", "_______"])
    C.room("doctor", "The Animal Doctor's ger", ["kk_kk", "_____", "t_c_b", "_____", "y___x", "_____"])
    C.room("school", "The Round School", ["kkk_k", "_____", "t_c_t", "_____", "t___t", "_____"])
    C.room("eagle", "The Eagle Hunters' ger", ["kk_kk", "_____", "b_c_b", "_____", "m___x", "_____"])

    P = C.person
    P("welcome", RC, 40, 22, "fm-herder1", "Ochir, who watches the road", [sw(C, "welcome", ["HOLD YOUR DOG! ...That just means hello. Our own hounds are back, and they've told everyone about you."], ["Hold your dog! ...That's how we say hello here. Only nobody's got a dog to hold, just now. It feels wrong. It's too quiet."]),
      "Market's up the frozen river, past the big gers. Pens are on the right. Don't let the goats see your scarf."])
    P("ringman", RC, 24, 22, "fm-herder2", "Old Tömör by the fire", [tide(C, "ringman", ["There were ships in that blizzard. Grey ones. I counted three. Nobody believes me, because I also counted nine moons once."], ["They believe me about the ships now. They still don't believe me about the moons."], ["Grey ships, every night, all going the same way. I stopped counting at forty. I didn't want to know the next number."], ["I sat up all night to count grey ships. Not one. So I counted stars. It takes longer, but it's nicer."], "glHounds"),
      "Long ago the whole camp would stand in a ring, like this. The chief in the middle, and everybody round the outside, looking after each other.", "It also means that whoever lost at cards has to go the long way round for the milk."])
    P("stones", RC, 20, 24, "fm-granny1", "A lady with three stones", ["This heap of stones is an ovoo. Travellers stop, and walk round it three times, the way the sun goes, and add a stone. It says thank you to the land.", "*Lee finds a stone. Charlee finds a stone. Charlee doesn't want to put his down. In the end, he does."])
    P("snouts", RC, 34, 14, "fm-kid1", "Naran, who's counting", ["There are five animals every herder should have. Horse, camel, sheep, goat, and cow. A yak counts as a cow.", "L:What about a dog?", "A dog isn't an animal. A dog is FAMILY.", "*Charlee sits up very straight."], warm=True)
    P("goatboy", RC, 37, 19, "fm-boy", "Tulga, who's in charge of the yaks", ["I've got forty yaks and one shovel. You can work out the rest."])
    P("goat", RC, 40, 19, "fm-goat", "A goat who knows the way out", ["*This goat got out of the pens an hour ago. It has come back in, to watch everyone else try."], warm=True)
    P("horses", RC, 38, 25, "fm-horse", "Enkhee, who looks after the horses", ["They stay outside all winter. They scrape the snow away with their hooves to find the grass. And look at that coat! They're basically a sofa.", "Steppe horses are small, but they'll run all day. Don't call them ponies. They can hear you."])
    P("kidrider", RC, 41, 26, "fm-kid3", "Maralaa, on a barrel", ["This is my horse. He's called Thunder.", "L:It's a barrel.", "He's very FAT Thunder.", "I'm in the big race next summer. We ride for miles and miles. You have to be small and brave. I'm both."], warm=True)
    P("eagler", RC, 43, 2, "fm-eagler2", "Aisulu the eagle hunter", [tide(C, "eagler", ["She won't fly today. Something grey went over the gorge in the night, with no lights on. She put her head under her wing, and she's kept it there."], ["She's flying again. She goes up, and round, and she looks east for a long time. Then she comes back to me."], ["All the eagles are sitting on this rock, and they're all looking east. I've never seen that before."], ["She flew east this morning, as far as I could see. There was nothing in the sky but her."], "glHounds"),
      "My family came here from the high mountains in the west. My father taught me, and his mother taught him.", "The eagle I fly with is a she. The girls are bigger than the boys. She's as heavy as a big cat, and she sits on my arm like a feather. Well. Like a big cat.", "She isn't mine, not really. After some winters together, I'll take her up the mountain, and say thank you, and let her go."])
    P("eagler2", "in:eagle", 3, 1, "fm-eagler1", "Erlan, Aisulu's uncle", ["She wears a little leather hood when she's resting. If she can't see, she stays calm. Off comes the hood, and whoosh.", "I tried it on my nephew. It only works on eagles."])
    P("sled", RC, 28, 22, "fm-saran", "Dolgor, who mends sledges", [sw(C, "sled", ["Listen to that howling! Isn't it horrible? Isn't it LOVELY? I've mended every sledge twice, just to be near it."], ["Nine sledges, all mended. And nobody to pull them.", "They're clever dogs. They'll be trying to get home. I leave a lamp out."])])
    P("wood", RC, 11, 25, "fm-carver", "Ganbold the woodcutter", ["See that bare tree in the wood? It's not dead. It's a larch. It looks like a pine, but it drops all its needles in winter and grows new ones in spring.", "It's the only one with any sense. Why hold up all that snow?"])
    P("sleepy", RC, 5, 17, "fm-granny2", "Granny Odval on the step", ["I sit here with my door open. Every day, even in the cold. If somebody's lost in the snow, they'll see the light.", "Nobody's been lost for years. I don't mind. It means they all know the way."])
    P("felter", "in:felt", 1, 3, "fm-felter", "Mönkh the felt-maker", ["You lay out the wool. You sprinkle water on it. You roll it up tight, and pull it round behind a horse for half a day.", "When you unroll it, it isn't wool any more. It's a wall. The horse gets the credit."])
    P("elder", "in:elder", 3, 1, "fm-trader", "Elder Baatar", ["Sit, sit. The place at the back, facing the door, is for guests. Yes, you. Yes, and him.", "*Charlee sits in the best seat in the camp. He looks as if he's been expecting this.", "On the steppe, a traveller is always let in. Next time it's snowing, the traveller might be me."])
    P("dulmaa", "in:doctor", 3, 1, "fm-granny1", "Grandmother Dulmaa, the animal doctor", ["Sheep, goats, camels, yaks. They all come to me. They can't tell me where it hurts, so I have to listen very hard."])
    P("teacher", "in:school", 3, 1, "fm-woman2", "Miss Uyanga, the teacher", ["We move four times a year, and the school comes too. We fold it up and put it on a camel.", "L:You put the SCHOOL on a CAMEL?", "The children are always very sorry when the camel's late. So they say."])
    P("pupil", "in:school", 0, 3, "fm-kid2", "Saikhan, at the back", ["Our school hasn't got any corners. So nobody can ever be sent to stand in one."], warm=True)
    C.board("board2", RC, 24, 10, ["*CAMP LIST. Milk the yaks: Tulga. Feed the goats: Tulga. Catch the goats: everyone.", "*THE STARS ARE VERY GOOD TONIGHT. Bring a blanket and lie on your back. Meet at the ring fire.", "*WHO KEEPS PUTTING A HAT ON THE STONE HEAP? It's very kind, but please stop."])

    C.hat("fm-ovoo", "The stone heap's woolly hat", "Frostmoor, the Ring Camp, by the stone heap")
    C.find("ovoohat", RC, 16, 21, "*There's a woolly hat here, blown off the stone heap. The label says: IT LOOKED COLD.", "hat.fm-ovoo")
    C.find("wood", RC, 3, 28, "*A little clearing in the snowy wood, so quiet you can hear the snow land. In the middle there's a chest with a cap of snow on it, like a cake.", 55, "fm-chest", "A chest like a cake")
    C.find("maze", RC, 41, 17, "*The very middle of the pens. There's a tin nailed to a post, and a note: WELL DONE. THE GOATS NEVER FIND THIS ONE.", 45)
    C.find("rock", RC, 39, 1, "*The end of the eagles' rock. The whole white steppe is spread out down there, for ever and ever. And stuck in a crack, one long brown feather.", "gl-feather")
    C.find("behindbig", RC, 27, 3, "*Behind the gers, out of the wind, someone has buried a jar in the snow to keep it cold. It's dried curds. There's a note: TULGA, NO.", "aaruul")
    C.find("saddles", RC, 45, 30, "*Round behind the saddle store, a chest. Inside there are coins, and one very small stirrup. Maralaa has written her name on it already.", 40, "fm-chest", "A chest behind the saddles") if m.g[30][45] == "*" else None
    C.find("westend", RC, 2, 14, "*Tucked in the snow behind the last ger: a honey salve, in a tiny felt coat. Somebody was worried it would get chilly.", "salve")
    grove(C, m, (13, 11, 30, 24), (3, 27, 6, 31), (39, 1, 45, 2), (35, 10, 45, 18)); hills(m, .3, (0, 25, 9, 33))
    C.wild(RC, "snow", 16, ["snow-strider", "plateau-ironback"], "gl-spar6")


def looks(C):
    n = C.G["n"]; C.G["looks"].extend([
        {"map": MK, "tile": "water", "do": [n("Here the river tips over a ledge, and all of it has frozen on the way down. Icicles as thick as tree trunks. If you put your ear close, you can hear water, still running, right inside.")]},
        {"map": RC, "tile": "campfire", "do": [n("The ring fire. It's dried dung, not wood. There aren't many trees on the steppe, but there are a LOT of yaks. It burns hot, and it hardly smells at all. Charlee looks a bit disappointed.")]},
        {"map": MK, "tile": "campfire", "do": [n("A little fire, for warming your hands on. Front, then back. Then Charlee's front, then Charlee's back.")]},
        {"map": RC, "tile": "hay", "do": [n("Hay, saved from the summer. It smells like July.")]},
        {"map": RC, "tile": "fence", "do": [n("The pens. The walls keep the wind off the animals. The gates keep the animals out of the soup.")]}])


def quests(C):
    # ---- the letter that never got there: a forgotten post rider, and who the letter was for; Batu joins (docs/story-thread.md) ----
    C.recruit("batu", "Batu", "Post rider", "front", ["r.dash", "r.orders"], "scout", "fm-batu", ("rider", ["finesse"], ["might"]))
    C.quest("fmletter", "The letter that never got there", "batu", ["Can you keep a secret? It's my grandfather. Sukh. He was the best post rider there ever was.", "He's got a little box, and he won't let me open it. He says there's one letter in there. ONE that never got delivered. In his whole life.",
        "He used to come to the fire every night and tell everybody the news. Now he just sits and looks at the box. He won't talk to me about it. He might talk to you."],
        [dict(todo="Talk to Grandfather Sukh about the box. (The Winter Market, the first ger on the north bank, top left.)", who="sukh", talk=["Batu told you, did he? Hmph. ...Well. Sit down.", "Fifty winters ago I had one letter left. The snow came down so thick that I couldn't see my own horse. She turned round and took me home. She was cleverer than me.", "Next day I went back. But a camp can move, on the steppe. They'd packed up their gers and gone. I looked for two winters.",
                "L:And nobody ever came to ask about it?", "Nobody knew. It's only a letter. *He holds the box very tightly.* But somebody wrote it, and somebody never got it. And I'm too old to ride.", "L:I'm not.",
                "*He looks at Lee for a long time. Then he opens the box, and ties a little bell on Lee's coat.", "If you carry the post, you wear the bell. That way, they hear you coming. Ask Elder Baatar, in the Ring Camp. He never forgets a camp."]),
         dict(todo="Show the letter to Elder Baatar. (The Big Ger, at the top of the Ring Camp.)", who="elder", talk=["*Ting, ting.* A post bell! I haven't heard one of those since I had hair.", "*He holds the letter up to the light. The snow has washed off the name. But under it, very small, there's one line.", "*TO THE GIRL IN THE LAST GER ON THE WEST SIDE, WHO KEEPS HER DOOR OPEN.", "Hm! Families always put their gers in the same place in the ring. So she'd be on the west side still. Now then, post rider."],
              ask=("\"The sun comes up in the east. If the morning sun is on your nose, where's the west?\"", "Behind me", ["In front of me", "Up"], ["Behind you! Good. Then off you go, to the west side. And look for an open door."], "Ha! Then you'd ride straight into the sunrise. Where does the sun go to BED?")),
         dict(todo="Find the girl on the west side of the Ring Camp, who keeps her door open.", who="sleepy", talk=["*Ting, ting. An old, old lady looks up from her step. Behind her, the door is wide open, and the light is on.", "Post? For ME? Nobody writes to me, little one. Everyone I know lives in shouting distance.", "*She opens it. Her hands are shaking a bit, so Lee helps.",
                "*DEAR ODVAL. YOU DON'T KNOW MY NAME. I WAS THE MAN IN THE SNOW. I SAW YOUR LIGHT, AND YOUR DOOR WAS OPEN, AND YOU GAVE ME SOUP. I WENT BEFORE YOU WOKE UP. I NEVER SAID THANK YOU.", "*I HAVE A LITTLE GIRL NOW. I'VE CALLED HER ODVAL, AFTER YOU. SO THAT SHE'LL LEAVE HER DOOR OPEN TOO.",
                "I thought he'd just gone. I thought he didn't like the soup.", "*She reads it again. Then she holds it against her coat.", "There's a girl with my name. She'd be all grown up. I wonder where she is."],
              ask=("Another Odval... Lee has heard that name before. Where?", "The lady at the market gate!", ["The boot-seller, on the ice", "The goat in the queue"], ["You KNOW her? She's HERE? Oh, run! Run, post rider! Ring the bell!"], "*Lee thinks. No, that wasn't it. Somebody told him to keep to the bits with stalls on. Somebody by a gate...")),
         dict(todo="Run and tell the other Odval! She's at the south gate of the Winter Market.", who="gate", talk=["*Ting, ting, ting!", "Slow down, slow down! What is it?", "*Lee tells her. All of it. The snow, and the soup, and the open door.", "My father told me that story every night. The girl with the light on. He wrote to her, and he never heard back. He always wondered.", "L:She got it. She got it today.", "*Auntie Odval takes off her good blue scarf, and folds it over both her hands.",
                "You give one of these with BOTH hands. It means all of me is saying it. I'm going to take it to her myself. Mind the gate for me!"])],
        ["You DID it? It got there?", "*Batu runs all the way to his grandfather's ger. Lee hears the bell go ting. Then he doesn't hear anything for a while.", "*When Batu comes back, his nose is very red. He says it's the cold.", "He's coming to the fire tonight. He wants to tell everybody the news. HIS news.", "He says you're to keep the bell. And he says, that big lamp of yours: if you ever light it for us, we'll come. He says a rider can see a lamp from a very long way off.", C.G["sett"](**{"frostmoor.done": True})], [70, "gl-postbell"],
        ["He's told that story every night this week. It's got a wolf in it now."], yes="I'll talk to him", recruit="batu",
        join="I've been thinking. There are lots of people the grey ships have cut off. Nobody's bringing them any letters. A lighthouse could send some. If it had a rider.", join_later=["If you ever need something carried, fast, you ring that bell. I'll hear it."])
    # afterwards the two Odvals are together, on the step
    C.person("odval2", RC, 4, 17, "fm-saran", "Auntie Odval", ["She made me soup. The SAME soup. Dad always said it needed salt.", "It does. I'm not going to tell her."], when={"flag": "quest.fmletter.end"}, warm=True)

    # ---- the song for a yak: horsehair, a fiddle, and a mother who won't look ----
    C.quest("fmsong", "A song for a yak", "nomin", ["Listen. *She draws the bow. It goes: skrrrk.* My strings have snapped, both of them. And today of all days.", "There's a yak at the Ring Camp who's had a calf, much too early, in all this cold. And she won't look at it. She won't let it feed.", "There's an old song for that. People here have songs for sheep, and camels, and cows. But I can't play it without strings. Will you help?"],
        [dict(todo="Ask Enkhee for some horsehair. He's by the horse line, in the Ring Camp.", who="horses", talk=["For Nomin's fiddle? Take it from the tail. Just the loose ones. Stand at the SIDE. Never behind.", "*He combs the long tail with his fingers, and talks to the horse the whole time. A hundred long hairs, and the horse never even looks round."]),
         dict(todo="Take the horsehair to Nomin, in the Song Ger.", who="nomin", talk=["Perfect. Each string isn't one hair, you see. It's more than a hundred, all lying side by side. One fat string, and one thin one."],
              ask=("\"So. Which one sings the low note?\"", "The fat one", ["The thin one", "The one nearest the horse"], ["That's right. A heavy string wobbles more slowly, and slow wobbles make low notes.", "*She tunes it. She plays one long, soft note, and everyone in the ger stops talking.", "Grandmother Dulmaa knows the words. Take her the fiddle. Her hands are better for this than mine. And walk softly."], "Think of a big bell and a little bell. Which one goes DONG?")),
         dict(todo="Carry the fiddle to Grandmother Dulmaa, the animal doctor. (The Ring Camp, the ger inside the ring, on the left.)", who="dulmaa", talk=["Ah. You've brought it. Good. Bring it to the pens, child, and stand by me. It isn't a loud song. It's hardly a song at all.", "It just says the same thing, over and over. This one's yours. This one's yours. This one's yours."]),
         dict(todo="Go to the yak and her calf, in the pens.", at=(RC, 36, 17), look="fm-yak", name="A yak with her back turned", talk=["*The mother yak is standing with her face to the fence. Behind her, on very wobbly legs, is the smallest yak in the world. It's shivering.", "*Grandmother Dulmaa begins to play. She sings, very low. The same few notes, round and round. Snow comes down. Nobody moves.", "*Nothing happens for a long time.", "*Then one big ear turns.", "*The yak looks round. She looks for a good long while. And then she puts down her great heavy head, and starts to lick the snow off her calf.", "*Lee finds that he's holding Charlee quite tightly."])],
        ["She let it feed? She did? Oh.", "*Nomin sits down, and doesn't say anything for a bit.", "I don't know why it works. My grandmother didn't know, either. Maybe everybody just needs somebody to say it to them enough times.", "This string's left over. You keep it."], [60, "gl-horsehair"],
        ["They've called the calf Lee. I hope you don't mind. It's a girl."], yes="I'll get you some strings")
    # afterwards, mother and calf are together in the pens
    C.person("yakmum", RC, 36, 17, "fm-yak", "The mother yak", ["*She looks at Lee. Then she moves, just a little, so that he can see the calf.", "*She's very proud. She'd like you to say so."], when={"flag": "quest.fmsong.5"}, warm=True)
    C.person("yakcalf", RC, 37, 16, "fm-calf", "The calf called Lee", ["*Meh.", "*She falls over. She gets up. She looks round, to check that everyone saw."], when={"flag": "quest.fmsong.5"}, warm=True)


def sent(C):
    """Who sends Lee: Grandmother Oyun, back by her fire once the hounds are home (after her part in part6.py is over)."""
    G = C.G; iff = G["iff"]; L = lambda t: C.lines("oyun", t); late = [f"g{i}" for i in (68, 69, *range(100, 111))]
    C.G["actors"].append(G["actor"]("frostmoor-oyun", FM, 16, 8, "oyun", [iff({"flag": "frostmoor.done"},
        L(["Sukh was at the fire last night. He talked till the moon went down. I'd forgotten how much he talks.", "Somebody noticed him. That was well done, lightbulb."]),
        L(["Listen to those hounds. They won't stop telling each other about it.", "There's one voice missing at my fire, though. Old Sukh. He carried everybody's news for forty winters. Now nobody brings him any.", "With grey ships about, people stay in, and shut their doors. That's when you lose somebody, and don't notice.", "His grandson Batu is at the Winter Market, up the north path. Go and see what he needs."]))], {"stage": late}, "Grandmother Oyun"))


# how the old camp's painting is joined to the new districts: <venv>/python tools/godlee/cities.py join frostmoor
JOIN = [dict(mid=FM, ways=[(15.05, -3, 15.95, 6.9), (14.05, 6.1, 15.95, 6.9), (14.05, 6.1, 14.95, 9.95), (14.05, 9.05, 15.95, 9.95), (15.05, 9.05, 15.95, 11.2), (-3, 19.05, 13.9, 19.95)], src=(13.1, 15, 13.9, 18.8),
             things=[("made/lantern", 16.2, 1.95, 1), ("made/lantern", 1.2, 18.9, 1)])]
