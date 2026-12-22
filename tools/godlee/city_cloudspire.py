"""Cloudspire, the first city (Part 2, g20 on): the Market Steps, the Weavers' Quarter, Monastery Heights, and the Cloud
Docks with the Undercliff, on ledges of the mountain above the clouds. Drawn and wired by cities.py."""

CS, TE, KM = "gl-cloudspire", "gl-terraces", "gl-kitemeadow"
MK, WV, HT, DK = "gl-cs-market", "gl-cs-weavers", "gl-cs-heights", "gl-cs-docks"
H1, H2, H3, WIDE, TILE, MILL, STORE, LONG, HALL, DZONG = ("cloudspire/cut_house1", "cloudspire/cut_house2", "cloudspire/cut_house3", "init/init_wide", "tidewhistle/house_c", "clanghammer/millhouse",
                                                          "frostmoor/storehouse", "emberglen/longhouse", "clanghammer/enginehall", "cloudspire/monastery")
DOOR = {H1: .69, H2: .53, H3: .29, WIDE: .69, TILE: .52, MILL: .33, STORE: .35, LONG: .53, HALL: .70, DZONG: .68}
TEA, BASKET, COAL, POTS = "cloudspire/cut_teastall", "cloudspire/cut_basketstall", "clanghammer/stall_coal", "clanghammer/stall_pots"


def _p(of, hue=0, hair=None, *wear, **kw): return dict(of=of, new=True, hue=hue, **({"hair": hair} if hair else {}), **({"wear": [tuple(w.split(":")) for w in wear]} if wear else {}), **kw)
GREY, WHITE, BLACK, BROWN = "a8a4a0", "dcd8d0", "2e2a30", "5a3a28"
# everyone in the city has a face of their own: one painted figure each, dressed for the mountains
FOLK = {"cs-" + k: v for k, v in dict(
    # the Market Steps
    warden=_p("rc-tam", 150, BLACK, "felt:7a3a2c", pale="b8a48c"), chimi=_p("baker", 25, "b8452e", pale="f0dcb8"), namgay=_p("tidewhistler1", 20, None, "moustache:2a2226", face=(103, 33, 150, 76), pale="e8c890", bare=True), ugyen=_p("doldrum", 210, WHITE, "scarf:3a6a90", face=(72, 17, 107, 53)),
    wangdi=_p("rc-pike", 15, None, swap=[("b84a20", WHITE)], pale="d8c8a8"), karma=_p("mo", 290, "6a3a26", "band:b8402e"), lhaden=_p("kid", 340, BLACK, long=.36, bare=True), sister=_p("rc-beachkid", 330, BLACK, "basket:b88a4c", h=1.05, bare=True), zam=_p("rc-sigga", 330, BLACK, "band:c8822c", face=(58, 31, 113, 86), long=.38),
    deck=_p("rc-hesketh", 20, None, flip=True, bare=True), tsomo=_p("hettymum", 250, BLACK, pale="f0d8c0", bare=True), ninecups=_p("rc-bramble", 90, BLACK, "moustache:2e2a30", pale="d8c0a0"), choden=_p("skye", 230, None, swap=[("c83a28", BLACK)], face=(56, 30, 90, 74)), hatboy=_p("riveter", 160, None, pale="c8b088"),
    yeshi=_p("rc-crumb", 215, None, "scarf:8a4a78", pale="e8d4b8", bare=True), pelden=_p("haddock", 150, "3c7a5c", pale="f0dcc0", bare=True), pem=_p("rc-saran", 20, None, "glasses:3a2c28", pale="c8a888"),
    # the Weavers' Quarter
    jigme=_p("hetty", 320, BLACK, "wool:3a6a90", h=1.2, bare=True), gembo=_p("pottle", 170, "34406a", pale="d8c8a8"), rabten=_p("tansy", 60, None, "wool:a83a5c", pale="d89a8c", face=(40, 24, 70, 62)), kezang=_p("tidewhistler2", 300, BLACK, "scarf:c8822c", bare=True), phuntsho=_p("snooze", 325, GREY, "band:2e5aa0", bare=True),
    pelmo=_p("clatter", 120, None, "band:e0b030", pale="e8d0d8", face=(46, 25, 90, 61), bare=True), samten=_p("rc-kaveh", 345, None, light=.85, bare=True), balcony=_p("farrokh", 150, "6a4a8a", face=(61, 25, 97, 55), pale="c8b8a0"), dolkar=_p("rc-peg", 230, None, flip=True), singer=_p("rc-solongo", 335, None, face=(64, 60, 104, 102)),
    norzom=_p("rc-bertram", 60, None, "glasses:3a2c28", swap=[("a83a20", BLACK)], pale="e0ccb0"), penjor=_p("rc-clem", 40, WHITE, "glasses:3a2c28", "moustache:dcd8d0", pale="e8dcc0"), choezom=_p("oyun", 60, None, bare=True),
    # Monastery Heights
    zangpo=_p("rc-lungten", 28, None, "glasses:6a4a28", "beard:dcd8d0", light=1.12, flip=True), jamyang=_p("rc-tenzin", 335, None, "glasses:3a2c28", light=.8, bare=True), kuenga=_p("rc-kiteboy", 0, BLACK, "wool:c8822c", erase=[(0, 0, 96, 84), (0, 0, 74, 150)], pale="c86a3c", face=(97, 92, 178, 150)), nima9=_p("rc-lhamo", 90, None, "scarf:a83a5c"),
    phub=_p("rc-bjarki", 190, BLACK, "felt:3a6a90"), choki=_p("rc-roya", 20, None, flip=True), yudon=_p("rc-beachkid", 200, BLACK, bare=True), rinchen=_p("rc-herder", 335, BLACK, "glasses:3a2c28", light=.95, skin=.12, face=(56, 20, 98, 62)), thinley=_p("azar", 130, BLACK, light=1.2, pale="e0a860", bare=True, skin=.32),
    brothercook=_p("bolli", 330, BLACK, "band:8a2f28", pale="d88a4c", face=(86, 23, 133, 63)), hermit=_p("fisher", 330, "7a5a3c", light=.8, pale="c8b8a0"),
    # the Cloud Docks and the Undercliff
    sangay=_p("rc-flick", 200, None), lobsang=_p("rc-founder", 200, None, "band:e0b030"), little=_p("rc-gale", 150, None, "wool:3c7a5c", pale="e8d4b0"), tandin=_p("rc-eagler", 12, None, face=(86, 39, 141, 87)), kinley=_p("rc-oona", 150, GREY, "straw:d8b878"),
    dawa=_p("rc-tock", 140, BLACK, "felt:5a6a3c", pale="c8a888"), sherab=_p("fen", 330, BROWN, "wool:c8452e", h=1.3, pale="e8d4b0", bare=True), seldon=_p("rc-sonam", 200, GREY, "scarf:7a4a86", face=(63, 37, 104, 83)), yeshey=_p("rc-nell", 20, BLACK, flip=True), nima=_p("grimma", 160, BROWN, "band:d8b878"),
    dechen=_p("rc-fenwick", 200, GREY, "felt:2f4a78", pale="8a9ab8"), wangmo=_p("rc-crumb", 120, None, "glasses:3a2c28", "band:c8822c", pale="d8c0a0", bare=True, flip=True), chogyal=_p("rc-temur", 345, None, face=(93, 28, 150, 66)),
    # the two who join the lighthouse
    tash=_p("rc-shirin", 170, None, battle=True), dema=_p("rc-moss", 335, None, battle=True),
    # and the animals
    mayor=dict(src="public-godlee/battle/gl-loftbuck.webp", h=1.25, still=True, extra="sash"), goat=dict(src="public-godlee/battle/gl-loftbuck.webp", h=1.2, still=True), thief=dict(src="public-godlee/battle/gl-treeloper.webp", hue=-16, light=1.1, head=0, h=1.0, still=True, extra="hat"), greenflags=dict(made="greenflags", h=1.35), dyedflags=dict(made="greenflags:dyed", h=1.35), kites=dict(made="kites", h=4.6), stallcover=dict(made="stallcover", h=2.85),
    tenpa=_p("rc-bahram", 200, None, face=(61, 28, 108, 62), pale="c8b8a0"), copper=_p("hettymum", 20, GREY, "scarf:2f6a5c", pale="e8c8a0", bare=True), lham=_p("rc-peg", 335, BLACK, "straw:d8b878"), yak=dict(src="public-godlee/painted/people/norbu.webp", hue=8, light=.62, head=0, h=1.75, still=True), chest=dict(made="chest", h=.95)).items()}


WALLS = dict(teahouse=("window", 1.3, "thangka:a83a34", 3.4), hats=("masks", .5, "window", 3.9), inn=("thangka:3f7a56", .6, "window", 3, "window", 5.4, "masks", 7.2), dumplings=("window", .7, "window", 5.6), maps=("window", 1.0, "thangka:3a6a90", 3.1, "window", 4.8),
             looms=("window", 3.8,), tailor=("thangka:7a4a86", 3.0, "window", 4.4), toys=("masks", .3, "window", 2.4, "masks", 4.0), cushions=("window", .4, "masks", 2.7, "window", 5.2), library=("window", 3.6, "thangka:a83a34", 5.1, "window", 6.3), greathall=("thangka:a83a34", .5, "thangka:2e5aa0", 1.8, "thangka:c08a34", 6.2, "thangka:3f7a56", 7.5),
             bell=("window", 0, "window", 3.7), kitchen=("window", 3.2, "thangka:c08a34", 5.6), hermit=("window", 1.0, "thangka:2e5aa0", 2.8), boatshed=("window", .4, "window", 6.8), harbour=("thangka:2e5aa0", .4, "window", 2.8, "masks", 5.0), tinker=("window", 3.8, "masks", .6), cheese=("window", 1.9,))


def build(C):
    room = C.room  # what hangs on each room's back wall
    def hung(id, *a, things=(), **kw):
        w = WALLS[id]; room(id, *a, things=[(f"made/{w[i]}", w[i + 1], -1, dict(window=1.25, masks=1.5).get(w[i], .85)) for i in range(0, len(w), 2)] + list(things), **kw)
    C.room = hung
    C.place("cloudspire", "Cloudspire", land="cloudspire", region="cloud")
    # things sold or found only up here
    C.item("momo", name="Steamed momo", heal=.35, text="A fat little dumpling, pinched shut in eighteen pleats. Somebody counted.")
    C.item("buttertea", name="Butter tea", heal=.3, text="Tea, salt and yak butter. It tastes like soup in disguise, and warms you right down to your socks.")
    C.charm("gl-loupe", slot="charm", name="Map-maker's loupe", mods={"wits": 2}, note="A little lens you hold right up to your eye, to see the smallest marks on a map.")
    C.charm("gl-bellbead", slot="charm", name="Little bronze bell", mods={"presence": 2}, note="Bronze is copper with some tin melted in. It's harder than either of them, and it rings.")
    C.charm("gl-windcup", slot="charm", name="Wind cup", mods={"finesse": 1, "wits": 1}, note="Four little cups on a stick. The harder the wind blows, the faster it spins, so you can measure it.")
    C.charm("gl-splashscarf", slot="charm", name="Scarf of every colour", mods={"heart": 2}, note="Splashed by six dye pots at once. Nobody could do it again if they tried.")
    market(C); weavers(C); heights(C); docks(C)
    ways(C); hiding(C); quests(C); thanks(C)


def ways(C):
    """The gates from the old town: a stair off the high street, the sky-boat pier, the Terraces' north path, the Kite Meadow's east path."""
    C.patch(CS, {**{(x, 18): "path" for x in range(17, 28)}, (26, 19): "path", (27, 19): "path", **{(x, y): "steps" for x in (26, 27) for y in (20, 21)}, (26, 22): "exit", (27, 22): "exit", (33, 11): "exit", (33, 13): "exit"})
    C.way(CS, 26, 22, MK, 23, 2); C.way(CS, 27, 22, MK, 24, 2); C.way(CS, 33, 11, DK, 1, 8, "right"); C.way(CS, 33, 13, DK, 1, 8, "right")
    C.patch(TE, {**{(7, y): "path" for y in range(2, 11)}, (7, 1): "steps", (7, 0): "exit"}); C.way(TE, 7, 0, HT, 10, 31, "up")
    C.patch(KM, {**{(x, 10): "path" for x in range(27, 31)}, (31, 10): "bridge", (32, 10): "bridge", (33, 10): "exit"}); C.way(KM, 33, 10, HT, 1, 20, "right")


    # the story's needle, from anywhere in the city, back to the old square
    C.guide({MK: (23, 0), WV: (21, 0), HT: (44, 33), DK: (0, 8), TE: (0, 11), KM: (15, 19)}, to=CS)


    # the old farm and the meadow, painted like the rest of the mountain: cliffs under them, stone walls, trees to walk behind
    C.dress(TE, [(H1, 10.7, 8, 5.4), ("made/bunting:1", 10, 10, 5, "hang")],
            cover=[(11, 4, 16, 8)], stone=True)
    C.dress(KM, [(H2, 24.8, 13, 4.3), ("made/bunting:1", 14, 4, 5, "hang")], cover=[(25, 11, 28, 13)], stone=True)


def market(C):
    m = C.district(MK, "The Market Steps", start=(23, 4), fight=(20, 17), stone=True, grade={"cobble": ((206, 178, 142), .75, 1.08), "grass": ((120, 150, 70), .15, 1.0)}, shade=[(0, 13, 48, 34, .07), (0, 23, 48, 34, .09)])
    m.land(1, 2, 46, 32, ",", 1.6, 3); m.land(2, 3, 45, 31, ":", 1.6, 3)
    # three terraces, one above the other: a retaining wall and three stairs between each
    for y, ways in ((11, (9, 23, 37)), (21, (8, 21, 35))):
        m.wall(0, y, 47, y + 1)
        for x in ways: m.stairs(x, y, x + 1, y + 1)
    m.rect(22, 4, 25, 5, ":"); m.stairs(23, 1, 24, 3); m.exit([(23, 0), (24, 0)], CS, 26, 20, "up")                       # up to the square
    # top step: tea house, hats, the tower, the potter, the inn, the granary
    h = lambda p, *a, **k: m.house(p, *a, door=DOOR[p.split("|")[0]], **k)
    h(H1 + "|wall=f2d9a0", 4, 8, 5, room="teahouse"); h(TILE + "|roof=d87858,wall=f6e6d0", 11, 8, 4, room="hats"); h(H3 + "|storey=1,hue=30", 17, 8, 3, knock=["*The door is locked. A sign says: GONE TO LUNCH. The sign is very old."])
    h(H2 + "|wall=e9b7a0,hue=150", 27, 8, 4, knock=["*A potter's house. Through the window: four hundred bowls, and one potter, asleep in the biggest."])
    h(WIDE + "|hue=215", 32, 8, 6, room="inn"); h(STORE + "|hue=20", 41, 8, 3, knock=["*The granary. Something inside goes: squeak. Then something else goes: SHHH."])
    # middle step: the bazaar, round the dragon fountain
    h(H2 + "|hue=100,wall=f6eccc", 3, 18, 4, knock=["*Somebody inside is practising the trumpet. Nobody inside is good at the trumpet."]); h(H1 + "|hue=210,wall=e0ecf4", 39, 18, 5, room="maps")
    m.prop("cloudspire/cut_basin", 22, 17, 3, deep=2)
    for x, y, p in ((10, 15, TEA), (13, 15, BASKET), (16, 15, COAL + "|hue=40"), (28, 15, POTS), (31, 15, BASKET + "|hue=210,flip=1"), (34, 15, TEA + "|hue=250,flip=1"),
                    (11, 19, POTS + "|hue=170,flip=1"), (14, 19, COAL + "|hue=130,flip=1"), (29, 19, BASKET + "|hue=60"), (32, 19, COAL + "|hue=260"), (35, 19, BASKET + "|hue=130")): m.prop(p, x, y, 2.1, solid=2)
    m.prop("made/spices", 18, 19, 2); m.prop("made/carpets", 26, 19, 3 * .9, solid=2)
    m.prop("cloudspire/cut_pole", 19.4, 14, 1.5, solid=1); m.prop("cloudspire/cut_pole", 26.4, 14, 1.5, solid=1)
    for x, y in ((9, 17), (15, 17), (28, 17), (33, 17)): m.hang("made/bunting:1", x, y, 5, 2.6)
    # bottom step: cooks, stables, the lookout deck
    h(LONG + "|wall=f0dfc4", 3, 28, 5, knock=["*The yak stables. A sign says: PLEASE DO NOT TELL THE YAKS ANY SECRETS."]); h(TILE + "|roof=8aa8c8,wall=f4e2b4", 11, 28, 4, room="dumplings"); h(MILL + "|hue=10", 16, 28, 3, knock=["*A tall, thin house. A tall, thin voice says: \"No thank you!\""])
    h(H2 + "|hue=220", 25, 28, 4, knock=["*A family is having an argument about whose turn it is to feed the goat. It's the goat's turn, apparently."]); h(H3 + "|storey=1,wall=f0cfa8,hue=170", 30, 28, 3, knock=["*Four floors, forty stairs, and a note: DELIVERIES, PLEASE THROW."])
    h(H1 + "|hue=120,wall=f6f0e0", 38, 28, 5, knock=["*Music and stamping feet. A dancing class! Somebody has clearly trodden on somebody."])
    m.rect(8, 30, 9, 32, "_"); m.rect(5, 31, 12, 32, "_")                                          # the lookout deck over the clouds
    m.stairs(21, 30, 22, 32); m.exit([(21, 33), (22, 33)], WV, 21, 2, "down")      # down to the Weavers' Quarter
    m.stairs(44, 1, 45, 3); m.exit([(44, 0), (45, 0)], HT, 44, 31, "up")                       # the pilgrim stair, up to the monastery
    m.rect(45, 29, 46, 30, "."); m.exit([(47, 29), (47, 30)], DK, 1, 13, "right")             # the east gate, along the ledge to the docks
    for x in (3, 20, 25, 39, 44): m.prop("made/lantern", x, 10, 1)
    for x in (4, 20, 25, 42): m.prop("made/lantern", x, 20, 1)
    for x in (20, 23, 37): m.prop("made/lantern", x, 29, 1)
    m.prop("made/barrels", 33.6, 25, 1.8, solid=0); m.prop("made/crates", 43, 25, 2); m.prop("made/crates", 38, 20, 2)
    for x, y in ((9, 9), (16, 5), (31, 9), (38, 5), (22, 14), (25, 14), (8, 19), (15, 24), (24, 28), (34, 28)): m.prop("made/planter", x, y, 1)
    for x, y, p in ((11, 10, BASKET + "|hue=40"), (15, 10, TEA + "|hue=20,flip=1"), (31, 10, POTS + "|flip=1"), (34, 10, COAL + "|hue=30"), (24, 24, TEA + "|hue=80"), (30, 24, POTS + "|hue=300,flip=1"), (41, 24, BASKET + "|hue=30,flip=1")): m.prop(p, x, y, 2.1, solid=2)
    m.hang("made/turnips", 23.75, 19, 1.5, 1.35)
    m.prop("made/spices", 27, 24, 2); m.prop("made/barrels", 11, 24, 1.8); m.prop("made/crates", 16, 20, 2)

    # ---------------- rooms ----------------
    C.room("teahouse", "The Thousand Cups", ["kkkkkkkk", "________", "_t__t___", "________", "_t__t__m", "________"], tables=["mug", "jar"], things=[("made/rug:3a6a90", 1.5, 5, 5), ("made/stove", 5, 1, 3, 3)])
    C.room("hats", "Choden's Hats", ["______", "______", "_t____", "______", "m_____"], tables=["towel"], things=[("made/rug:7a4a86", 1, 4, 4), ("made/hatstand", 0, 1, 2, 2), ("made/hatstand", 4, 1, 2, 2)])
    C.room("inn", "The Snoring Yak Inn", ["b_b_b_b_c", "_________", "__tt_____", "________m", "ss_______", "_________"], tables=["mug", "lamp", "book"], rest=True, things=[("made/rug:3f7a56", 2.5, 5, 4), ("made/cushions:4", 6, 4, 2, 2)])
    C.room("dumplings", "The Dumpling Kitchen", ["kkkkkkkk", "________", "_ttt____", "________", "________", "________"], tables=["pie", "jar", "pie"], things=[("made/stove", 3, 1, 3, 3), ("made/steamers", 6, 1, 2, 2), ("made/steamers", 6, 4, 2, 2), ("made/steamers", 0, 4, 2, 2)])
    C.room("maps", "The Folded Map", ["kkk_kkk", "_______", "__ttt__", "_______", "x_____k", "_______"], tables=["book", "lamp", "book"], things=[("made/rug:3a6a90", 1.2, 4, 4.6)])

    # ---------------- people ----------------
    P = C.person
    P("warden", MK, 26, 5, "cs-warden", "Warden Tobgay", ["Welcome to the Market Steps! Weavers down the far stairs. Docks through the east gate. Monastery up the pilgrim stair.",
      "If you get lost, follow your nose. If it smells of yak, turn round."])
    P("chimi", MK, 12, 16, "cs-chimi", "Auntie Chimi", ["Tea! Hot tea! Two sips and you'll grow a moustache!", "L:Really?", "No. But it's very good tea."])
    P("spice", MK, 20, 18, "cs-namgay", "Namgay the spice-seller", ["See these red threads? Saffron. Each one is picked by hand out of a purple crocus, and a flower only has three.", "That's why it's the dearest spice in the whole world, and why nobody is allowed to... to... ah...", "*AAAH-CHOO! A small red cloud drifts off over the market.", "...That was forty coins."])
    P("carpets", MK, 30, 17, "cs-ugyen", "Ugyen the carpet-seller", ["Finest carpets on the mountain! Feel that! A hundred knots in every square as wide as your thumb!", "L:Do they fly?", "Everything flies if you throw it off the edge, dear. I don't do refunds."])
    P("goat", MK, 19, 24, "cs-mayor", "The Deputy Mayor", ["*A goat in a very small sash that says DEPUTY MAYOR. Nobody else wanted the job.", "*It looks at Lee. A goat's pupils are wide, flat bars, so it can see nearly all the way round without turning its head.", "*It is keeping an eye on the whole market. It is also eating the minutes of the last meeting."], warm=True)
    P("grandwang", MK, 5, 20, "cs-wangdi", "Grandfather Wangdi", ["Two hundred and six. Two hundred and seven...", "L:What are you counting?", "Pigeons. Every day. It's very important work.", "*A pigeon flies off.", "...Two hundred and SIX. Oh, now I have to start again."])
    P("juggler", MK, 24, 19, "cs-karma", "Kelsang the juggler", ["Watch! Three turnips! Four turnips! FIVE turnips!", "*For one second it is the best thing Lee has ever seen. Then it is raining turnips.", "I've nearly got it. The trick is: don't watch your hands. Watch the top, where they slow down. Things always slow down at the top."])
    P("lhaden", MK, 12, 23, "cs-lhaden", "Lhaden", ["I know EVERY hiding place in the market. There's one behind the tea house. Oh no. I've told you.", "There's one down on the lookout deck too, but I'm NOT telling you about that one."], warm=True)
    P("twin", MK, 14, 23, "cs-sister", "Lhaden's little sister", ["I'm hiding. You can't see me.", "*She has put a basket on her head. The rest of her is not in the basket."], warm=True)
    P("stablegirl", MK, 9, 26, "cs-zam", "Stable girl Zam", ["Yaks have bigger lungs than cows, and big strong hearts. That's how they can climb where the air is thin.", "And they never spit. That's camels. Yaks just sneeze on you, on purpose."])
    P("deck", MK, 11, 31, "cs-deck", "An old lady with a telescope", C.tale("deck", ["Pull up a bit of floor. Best seat in the city. Look: nothing but cloud, all the way to the edge of the world.", "Every cloud down there is only tiny drops of water. But one big puffy one weighs as much as a hundred elephants.", "L:So why doesn't it fall down?", "The drops are so small the air can hold them up. Like dust in a sunbeam. Elephants should try it."],
      ["*Her telescope is pointing at the sky. She doesn't look round.", "Five grey ships. I watched them come. I thought they were weather.", "I've looked out for this city for thirty years, and I never said a word till they were overhead. So now I look up AND down."],
      ["I've counted three grey ships this week, all going the other way. And do you know what else? There's a light down there at night, on the headland, right by the sea.", "L:That's us. That's the lighthouse.", "Is it? Then I'll wave. You won't see me. I'll wave anyway."],
      ["No grey ships for nine days. They've all gone east. That's not good news, is it?", "*She folds up the telescope, and puts it in Lee's hands for a moment. It's warm.", "Have a look. That's what you're looking after."],
      ["Nothing but cloud, all the way to the edge of the world! Isn't it WONDERFULLY dull?"],
      ["I was up on my roof when that bell went. I saw every door in the city open at once. EVERY door!", "Thirty years I've been looking at the clouds. I was pointing the wrong way."]))
    P("teakeep", "in:teahouse", 4, 1, "cs-tsomo", "Tsomo of the Thousand Cups", ["Sit, sit. The tall jar is butter tea. The small jar is for people who are brave.", "Up here water boils before it's as hot as it gets down by the sea. So we brew our tea for longer, and we never rush."])
    P("teaguest", "in:teahouse", 3, 4, "cs-ninecups", "A man who has been here since breakfast", ["This is my ninth cup. I can hear colours.", "*He goes back to staring at the teapot. The teapot, very slowly, seems to be winning."])
    P("choden", MK, 14, 10, "cs-choden", "Choden the hat-maker", ["Hats! Warm hats, tall hats, hats for goats!"])
    P("hatboy", "in:hats", 3, 1, "cs-hatboy", "Choden's apprentice", ["Felt isn't woven. You take wool, hot water and soap, and squash it and rub it until all the hairs grab hold of each other.", "Then it's a hat! Or a slipper. It depends how it goes, to be honest."])
    P("innkeep", "in:inn", 1, 5, "cs-yeshi", "Mother Yeshi", C.tale("innkeep", ["Four beds, clean sheets, and only one of them snores.", "L:The beds snore?", "The one by the wall. We've stopped asking why.", {"heal": True}, "*Lee has a sit down and a biscuit. Everyone feels a great deal better."],
      ["Shh. There's eleven people asleep in my cellar. They've been down there since the grey ships came. They say it's the food.", "Upstairs I've got four empty beds. Even the one that snores has gone quiet.", {"heal": True}, "*Lee has a sit down and a biscuit. Everyone feels a great deal better."],
      ["They've come up out of the cellar, one at a time. Mostly when I was frying onions.", "The bed's started snoring again. I nearly cried.", {"heal": True}, "*Lee has a sit down and a biscuit. Everyone feels a great deal better."],
      ["Sit. Eat. I won't ask where you're off to. I've made it for eight, so nobody goes without.", {"heal": True}, "*Lee has a sit down and a very large lunch. Everyone feels a great deal better."],
      ["Full house! Every bed! There's a man in the bath, and he says he's never slept better.", {"heal": True}, "*Lee has a sit down and a biscuit. Everyone feels a great deal better."],
      ["BONG, it went, and all eleven of them were up my cellar stairs and out of the door before I'd put the pan down!", "They've left their boots. And a tuba. I don't know whose the tuba is.", {"heal": True}, "*Lee has a sit down and a biscuit. Everyone feels a great deal better."]))
    P("cook", "in:dumplings", 4, 2, "cs-pelden", "Auntie Pelden", ["Pinch, turn, pinch, turn. Eighteen pleats, and not one of them lets the soup out.", "The steam does the cooking. It carries heat right into the dough. That's why steam burns worse than you'd think, so hands OFF my baskets."])
    C.shop("gl-momo", "cook", "The Dumpling Kitchen", "Everything here is steamed, including the cook.", [["momo", 9], ["buttertea", 12], ["salve", 15], ["gl-pompom", 30]], "Auntie Pelden sells hot momos and butter tea, and a few odd things left behind by customers.")

    P("ice", MK, 37, 16, "cs-tenpa", "Tenpa the ice-seller", ["Ice! Fresh from the top of the mountain! It was as big as a house when I set off.", "I wrap it in straw. Straw is full of still air, and heat is very bad at getting through still air. The same trick keeps you warm in a woolly jumper."])
    P("copper", MK, 10, 20, "cs-copper", "Gonpo, who beats copper pots", ["Tap it! *Ting!* Copper lets heat run through it faster than nearly anything. That's why the soup's hot everywhere at once.", "It's also why the handle is wood. I only forgot that once."])
    P("lham", MK, 37, 20, "cs-lham", "Lham the basket-weaver", ["Bamboo isn't a tree, you know. It's a grass. Some kinds can grow nearly a metre in a day.", "My uncle hung his coat on one at breakfast. He had to borrow a ladder at supper."])
    C.person("pem", MK, 6, 30, "cs-pem", "Grandmother Pem", ["I've got eleven yaks. I used to have twelve, but I count better now."])
    C.person("dumpling", MK, 4, 29, "cs-yak", "Dumpling", ["*Dumpling is home. She gazes at the clouds. The clouds, Lee feels, are learning a lot.", "C:Wuff.", "*Dumpling breathes out, very slowly. Charlee sits down and tries it too."], when={"flag": "quest.csyak.end"}, warm=True)
    for i, x in enumerate((13, 31)): C.thing(f"flags{i}", MK, x, 21, "New flags", ["*New festival flags, snapping in the wind. Every green one, Lee helped to make."], "cs-greenflags", {"flag": "quest.csdye.end"})

    for i, x in enumerate((6, 26)): C.thing(f"dyed{i}", MK, x, 21, "Lee's flags", ["*Orange, purple, and a good deep yak brown. Lee dyed those. Every single one."], "cs-dyedflags", {"flag": "city.dye.done"})

    # ---------------- things to look at and to find ----------------
    C.thing("fountain", MK, 23, 18, "The dragon fountain", ["*A stone dragon spits water into a painted bowl. Somebody has knitted it a scarf.", "*The water runs down here from the snow at the very top. No pump. It just wants to go downhill, and the dragon happens to be in the way."])
    C.board("board1", MK, 28, 10, ["*NOTICE: Will whoever keeps feeding the Deputy Mayor important papers please stop.", "*LOST: one hat. Red. Extremely good. See Choden. She's the one shouting.", "*FOUND: one tooth. Not mine. I've counted."])
    C.hat("cs-tea", "A striped tea cosy with a hole for the spout", "Cloudspire, the Market Steps, under the bunting")
    C.find("teahouse", MK, 5, 5, "*Round the back of the tea house, under a cracked cup: somebody's forgotten savings.", 25)
    C.find("deck", MK, 6, 32, "*A tin box is wedged under the last plank of the deck, right over the clouds. Lee holds his breath and hooks it out with his boot.", 40, "cs-chest", "A tin box")
    C.find("granary", MK, 44, 5, "*Behind the granary, a family of mice has been keeping a shop. Three buttons, one candle end, and a perfectly good pot of honey salve.", "salve")
    C.find("backlane", MK, 23, 25, "*In the lane beside the houses there's an old chest nobody has opened in years. Inside: coins, and a note. WELL DONE. NOW PUT THE LID BACK.", 35, "cs-chest", "An old chest")
    C.find("wall", MK, 18, 23, "*A loose stone at the foot of the wall. Behind it, wrapped in a leaf, still warm: somebody's hidden lunch. Finders keepers.", "momo")
    C.find("cosy", MK, 17, 17, "*There's a stripy tea cosy lying under the bunting. It's exactly the size of a baby's head.", "hat.cs-tea")
    C.wild(MK, "scree", 5, ["mistwing", "terrace-doe"])



def weavers(C):
    m = C.district(WV, "The Weavers' Quarter", start=(21, 4), fight=(32, 16.5), stone=True, grade={"cobble": ((190, 148, 122), .75, .98), "grass": ((130, 146, 70), .2, 1.0)})
    m.land(1, 2, 46, 32, ",", 1.6, 7); m.land(2, 3, 45, 31, ":", 1.6, 7); m.stairs(21, 1, 22, 3); m.exit([(21, 0), (22, 0)], MK, 21, 31, "up")
    h = lambda p, *a, **k: m.house(p, *a, door=DOOR[p.split("|")[0]], **k)
    # a maze: five narrow lanes across, and one-tile alleys between the houses, some of which go nowhere
    b = lambda p, x, y, w, **k: h(p, x, y, w, deep=5, wide=1.16 if w == 4 else 1.05, **k)
    m.rect(21, 4, 22, 6, ":"); m.rect(20, 3, 20, 8, "S"); m.rect(23, 3, 23, 8, "S")                                            # the street in from the market
    h(H2 + "|wall=e2a88c,hue=30", 3, 8, 4, knock=["*Clack-clack, clack-clack. Somebody is weaving, and singing, and not stopping for visitors."]); h(H3 + "|hue=190,wall=f3e6c8", 8, 8, 3, knock=["*A voice from the third floor: \"The door's stuck! Has been since spring! Use the rope!\" There is no rope."])
    h(WIDE + "|hue=40,wall=f0c890", 12, 8, 5, room="tailor"); h(MILL + "|hue=200", 17, 8, 3, knock=["*A thin tower full of thread, all the way up. Pull one end and it all goes round."])
    h(H1 + "|hue=100", 25, 8, 4, knock=["*A cat is sitting in the letter box. It doesn't look as if it plans to move."]); h(TILE + "|roof=e0a050,wall=eec8a8", 30, 8, 4, room="toys")
    h(MILL + "|storey=1,hue=20", 35, 8, 3, knock=["*Five floors of people shout \"COME IN!\" and nobody opens the door."]); h(H2 + "|hue=230,wall=f6f0de", 39, 8, 5, knock=["*Shhh. A sign says: BABY ASLEEP AT LAST."])
    b(H1 + "|wall=c9d8b4,hue=100", 3, 15, 5, knock=["*Somebody has left one very long sock on the doorstep. It goes in through the door and keeps going."]); b(STORE + "|hue=215", 9, 15, 4, knock=["*The wool store. Lee puts his ear to the door. It is the quietest place he has ever listened to."])
    b(H2 + "|hue=150,wall=f1dcb6", 14, 15, 4, knock=["*Two people inside are folding a very big sheet. They have been folding it since Tuesday."]); b(H3 + "|storey=1,hue=40,wall=e8b89a", 19, 15, 3, knock=["*Hop... hop... hop. Somebody is looking for their other shoe."])
    b(LONG + "|wall=f2dcc0", 40, 15, 5, room="cushions")
    b(TILE + "|roof=c06a58,wall=f4e0c8", 3, 22, 4, knock=["*A grumpy voice says, \"We've already GOT a hero, thank you.\""]); b(H1 + "|hue=35,wall=eab6a4", 8, 22, 5, knock=["*Nobody in. Through the window, a loom with a half-finished tiger on it. So far it's a very cross nose."])
    b(H3 + "|hue=120,wall=f0e2d2", 15, 22, 3, knock=["*The smallest door in the city. Lee knocks. A tiny voice says, \"Wrong size.\""]); b(H2 + "|hue=200", 19, 22, 5, knock=["*It smells of soap and hot irons. Something inside goes: PSSSSHT."])
    b(STORE + "|hue=60", 41, 22, 3, knock=["*A dovecote. Everyone inside is saying \"coo\". One of them says it in a very deep voice."])
    b(LONG + "|wall=e8c4b0,roof=c8a060", 3, 29, 5, knock=["*Someone is telling a bedtime story. Lee waits for the end. The bear gets the honey."]); b(H3 + "|hue=60", 9, 29, 3, knock=["*Locked. A note says: IF YOU CAN READ THIS YOU ARE TOO CLOSE."])
    b(H1 + "|hue=250,wall=f5e8c0", 14, 29, 4, knock=["*A dog barks. Charlee barks back. They seem to agree about something."]); b(TILE + "|roof=9a86b8,wall=e6d8ea", 19, 29, 4, knock=["*The dream catcher's house. No, wait: the drain catcher's. He's a plumber."])
    b(H2 + "|hue=20,wall=e0c0a0", 25, 29, 4, knock=["*A granny opens the door, gives Lee a boiled sweet, and shuts it again. It's the best door yet."]); b(HALL + "|hue=-12,roof=d8b070", 30, 29, 8, room="looms"); b(H1 + "|hue=140,wall=f4e4d8", 40, 29, 4, knock=["*Nobody answers, but the curtain twitches. Then the other curtain. Then the first one again."])
    # alleys walled off at one end, and walls right across a lane: you have to go round
    m.dots("S", (11, 8), (24, 8), (29, 8), (38, 8), (13, 15), (39, 15), (13, 22), (18, 22), (25, 22), (44, 22), (8, 29), (13, 29), (24, 29), (29, 29), (39, 29))
    for x, y in ((19, 9), (31, 9), (11, 16), (27, 23), (39, 9)): m.rect(x, y, x, y + 1, "S")
    m.rect(25, 11, 25, 15, "S"); m.rect(25, 18, 25, 21, "S"); m.rect(45, 6, 46, 24, "~")
    # the dye yard: walls, four gates, six great vats
    m.rect(26, 11, 37, 11, "S"); m.rect(26, 20, 37, 20, "S"); m.rect(26, 11, 26, 20, "S"); m.rect(37, 11, 37, 20, "S"); m.rect(31, 11, 32, 11, ":"); m.rect(29, 20, 30, 20, ":"); m.rect(26, 16, 26, 17, ":"); m.rect(37, 17, 37, 18, ":")
    for x, y, c in ((28, 14, "b8342c"), (31, 14, "e0b030"), (34, 14, "2e5aa0"), (28, 18, "7a3c7c"), (31, 18, "d8d0b8"), (34, 18, "3c7a4c")): m.prop("made/vat:" + c, x, y, 2)
    m.prop("made/loom", 28, 22, 3); m.prop("made/loom", 34, 22, 3); m.prop("made/carpets", 40, 24, 2.8, solid=2); m.prop("made/barrels", 23, 11, 1.8)
    for x, y, i in ((8, 9, 1), (18, 9, 2), (32.5, 9, 3), (40, 9, 4), (4, 16, 5), (13, 16, 6), (19, 16, 11), (5, 23, 7), (15, 23, 8), (39, 16, 9), (28, 23, 10)): m.prop(f"made/washline:{i}", x, y, 5, solid=0)
    m.dots("x", (4, 10), (33, 24), (44, 10), (38, 19), (23, 17)); m.dots("T", (2, 12), (2, 26))
    for x, y in ((9, 5), (28, 5), (30, 10), (9, 17), (17, 24), (39, 18)): m.prop("made/planter", x, y, 1)
    for x, y in ((20, 10), (24, 13), (13, 17), (22, 24), (39, 24)): m.prop("made/lantern", x, y, 1)
    m.rect(0, 16, 3, 17, "_"); m.rect(44, 25, 46, 26, "b"); m.exit([(47, 25), (47, 26)], DK, 1, 25, "right")                              # west balcony; the rope bridge to the Undercliff

    C.room("looms", "The Great Loom Hall", ["___k_k___", "_________", "_________", "_________", "_________", "_________", "m_______m", "_________"], things=[("made/carpets", 0, 0, 3, 3), ("made/carpets", 6, 0, 3, 3), ("made/loom", 0, 2, 3, 3), ("made/loom", 6, 2, 3, 3), ("made/loom", 0, 5, 3, 3), ("made/loom", 6, 5, 3, 3), ("made/rug:a83a34", 2.5, 7, 4)]); C.room("tailor", "Norzom the Tailor", ["___k_k", "______", "_tt__m", "______", "______"], tables=["towel", "lamp"], things=[("made/carpets", 0, 0, 3, 3), ("made/rug:c08a34", 1, 4, 4)])
    C.room("toys", "Old Penjor's Toys", ["kkkkkk", "______", "_____x", "______", "m_____"], things=[("made/toyshelf", 0, 1, 2.9, 3), ("made/toyshelf", 3.1, 1, 2.9, 3), ("made/rug:3f7a56", 1, 4, 4)]); C.room("cushions", "The House of a Hundred Cushions", ["_______", "_______", "___t___", "_______", "_______", "_______"], tables=["mug"], things=[("made/rug:a83a34", 1.5, 4, 4), ("made/cushions:1", 0, 0, 2, 2), ("made/cushions:2", 5, 0, 2, 2), ("made/cushions:3", 0, 3, 2, 2), ("made/cushions:5", 5, 3, 2, 2), ("made/cushions:6", 0, 5, 2, 2), ("made/cushions:7", 5, 5, 2, 2)])
    P = C.person
    P("jigme", WV, 22, 13, "cs-jigme", "Jigme", ["I've been round this corner nine times now.", "L:Are you lost?", "No! ...Yes. I LIVE here."], warm=True)
    P("post", WV, 27, 10, "cs-gembo", "Postman Gembo", ["No numbers on the doors. No names. Just \"the blue one, next to the one that smells of soup\".", "Today somebody painted theirs. I've been standing here for an hour."])
    P("socks", WV, 5, 17, "cs-rabten", "Aunt Rabten, who knits socks", ["I only ever knit one of each. Pairs are for people with no imagination.", "Yak wool is best. The soft under-hair traps the air, and it's the trapped air that keeps your toes warm. The wool just holds it there."])
    P("wash", WV, 16, 17, "cs-kezang", "Kezang the washerwoman", ["Hang the washing up high, where the wind can get at it. Moving air carries the wet away. That's all drying is.", "Mind the green shirt. It bites. ...No, it doesn't. I just don't like it."])
    P("dyer", WV, 30, 16, "cs-phuntsho", "Master Phuntsho the dyer", ["Blue comes from the leaves of a plant called indigo. When the cloth comes out of the pot it's yellowy-green. Then the air touches it, and it turns blue while you watch.", "I've done it ten thousand times. I still say \"ooh\"."])
    P("silk", WV, 32, 22, "cs-pelmo", "Pelmo, who winds silk", ["One silkworm spins one cocoon out of one single thread. Do you know how long it can be? Nearly a kilometre.", "L:Out of something that small?", "It does it in about three days, and it never once says it's busy."])
    P("watchman", WV, 4, 24, "cs-samten", "Samten the night watchman", ["Zzz... halt... who goes... zzz...", "*He is fast asleep, standing up, holding a lantern. It is the middle of the day, so fair enough."])
    P("balcony", WV, 0, 16, "cs-balcony", "An old man on the balcony", ["My wife says I come out here to think. I come out here because there are no stairs in it.", "Look at that sky. It's a deeper blue up here than down below. There's less air above us to scatter the light."])
    P("loomer", "in:looms", 4, 2, "cs-dolkar", "Dolkar, keeper of the looms", ["The long threads that stand still are the warp. The one that runs back and forth is the weft. Over, under, over, under.", "One thread is nothing much. Ten thousand of them, all holding on to each other? You could hang a yak from it.", "We did, once. For a bet."])
    P("singer", "in:looms", 4, 5, "cs-singer", "The girl who sings the pattern", ["We don't write the patterns down. I sing them, and everyone weaves what I sing.", "Yesterday I had hiccups. Go and look at the blue one. It's got forty extra birds."])
    P("tailor", "in:tailor", 4, 1, "cs-norzom", "Norzom the tailor", ["Arms up. Hmm. Turn round. Hmm. Have you always been this shape?", "L:I think so.", "Never mind. I've dressed worse. I've dressed the Deputy Mayor. She ate the trousers."])
    P("toys", "in:toys", 1, 3, "cs-penjor", "Old Penjor the toy-maker", ["Watch this top. Standing still, it falls over. Spinning, it stays up. The faster it goes, the harder it is to tip.", "I've made nine hundred tops, two hundred kites, and one wooden duck that frightens people. Don't look at the duck.", "*Lee looks at the duck. The duck is already looking at Lee."])
    P("cushy", "in:cushions", 3, 1, "cs-choezom", "Granny Choezom", ["A hundred cushions, and every one of them has a name. You are standing on Gerald.", "*Lee gets off Gerald."])
    C.board("board2", WV, 28, 10, ["*NOTICE: The Weavers' Quarter Street Map. Somebody has drawn a neat little arrow: YOU ARE HERE. The rest of the map is one big scribble.", "*FOR SALE: one ladder. Goes up. Has not been tested going down.", "*WARNING: the wooden duck has moved again."])
    C.hat("cs-sock", "A very long sock, worn as a hat", "Cloudspire, the Weavers' Quarter, beside the wool store")
    C.find("sock", WV, 13, 13, "*The end of the longest sock in the world. It's a bit damp. It would fit a baby's head, if the baby was very proud of it.", "hat.cs-sock")
    C.find("behind", WV, 4, 4, "*A dead end behind the houses, and at the end of it, an old chest with a spider for a lock. The spider steps politely aside.", 45, "cs-chest", "An old chest")
    C.find("cornerjar", WV, 43, 4, "*Behind the last house, a jar marked BUTTONS (GOOD ONES). Under the buttons: coins.", 30)
    C.find("well", WV, 13, 20, "*A tiny alley that goes nowhere at all. Except that somebody has left a honey salve on the step at the end, with a note: FOR WHOEVER GETS LOST.", "salve")
    C.find("dyepot", WV, 36, 13, "*In the corner of the dye yard, wedged behind the blue vat: a woolly pom-pom. It has been in all six pots. It looks delighted.", "gl-pompom")
    C.find("lane", WV, 44, 30, "*At the very bottom of the last alley: a chest under a pile of washing. The washing is not Lee's. The chest isn't either, but it says TAKE ONE. It means coins, probably.", 40, "cs-chest", "A chest")
    C.find("cushion", "in:cushions", 6, 3, "*Down the back of Gerald's cousin, Barbara: fourteen coins, a comb and half a biscuit. Granny Choezom says finders keepers. Charlee has already found the biscuit.", 14)
    C.wild(WV, "scree", 5, ["terrace-doe", "spirecrest"])


def heights(C):
    m = C.district(HT, "Monastery Heights", start=(10, 30), fight=(23.5, 18), stone=True, grade={"cobble": ((224, 214, 194), .7, 1.18), "path": ((214, 200, 172), .4, 1.05), "grass": ((112, 152, 84), .2, 1.05)})
    m.land(1, 2, 46, 31, ",", 1.8, 11)
    m.rect(15, 14, 31, 22, ":"); m.rect(10, 10, 11, 30, "."); m.rect(3, 20, 15, 20, "."); m.rect(32, 15, 45, 15, "."); m.rect(44, 11, 45, 30, "."); m.rect(36, 14, 38, 14, "."); m.rect(41, 10, 45, 10, "."); m.rect(22, 23, 23, 30, "."); m.rect(12, 30, 21, 30, "."); m.rect(24, 30, 43, 30, ".")
    m.stairs(10, 31, 11, 32); m.exit([(10, 33), (11, 33)], TE, 7, 1, "down"); m.stairs(44, 31, 45, 32); m.exit([(44, 33), (45, 33)], MK, 44, 2, "down"); m.rect(1, 20, 2, 20, "b"); m.exit([(0, 20)], KM, 32, 10, "left")
    h = lambda p, *a, **k: m.house(p, *a, door=DOOR[p.split("|")[0]], **k)
    h(DZONG, 19, 13, 9, deep=4, room="library"); h(HALL + "|hue=-10,roof=d8a860,wall=fff4e4", 33, 13, 8, room="greathall"); m.house("tidewhistle/belltower|wall=f6ead6,hue=-14", 41, 9, 4, door=.32, room="bell")
    h(H2 + "|hue=18,wall=f6dcc0", 3, 9, 4, knock=["*A monk's little house. A sign on the door says: OUT. BACK WHEN I'M WISER."]); h(H3 + "|hue=15", 8, 9, 3, knock=["*Somebody inside is humming one long low note. Lee waits for them to breathe in. He's still waiting."])
    h(LONG + "|wall=fbeedd", 4, 17, 5, room="kitchen"); h(TILE + "|roof=b8a088,wall=fff0dc", 37, 27, 4, room="hermit")
    for x, y, w in ((17, 21, 1.3), (19, 21, 1.3), (26, 21, 1.3), (28, 21, 1.3)): m.prop("cloudspire/cut_drum", x, y, w, solid=1)
    m.prop("cloudspire/cut_drum|hue=200", 16, 17, .9); m.prop("cloudspire/cut_drum|hue=40", 30, 17, 1.7, solid=1); m.prop("cloudspire/cut_drum|hue=110", 14, 25, 1.2)
    for x, y in ((7, 24), (7, 29), (12, 16), (41, 20)): m.prop("made/chorten", x, y, 2, solid=2)
    for x, y in ((14.6, 15), (31, 15)): m.prop("cloudspire/cut_pole", x, y, 1.6, solid=1)
    for x, y in ((14, 19), (28, 19), (17, 26), (25, 26)): m.hang("made/bunting:1", x, y, 5, 2.4)
    # gardens: lotus ponds, raked sand, beds of marigolds, and clipped hedges with one way in
    m.prop("made/lotuspond", 17, 26, 3, deep=2); m.prop("made/lotuspond", 26, 26, 3, deep=2); m.prop("made/rockgarden", 30, 25, 2); m.prop("made/rockgarden", 20, 28, 2)
    for x, y, c in ((24, 28, "f2a82c"), (27, 28, "f2a82c"), (17, 28, "e0607c"), (13, 23, "f2a82c"), (33, 25, "b070c8"), (3, 14, "e0607c"), (28, 9, "f2a82c"), (34, 7, "b070c8")): m.prop("made/flowerbed:" + c, x, y, 3)
    for x, y in ((15, 22), (31, 22), (20, 14), (27, 14), (9, 19), (12, 19), (43, 13), (43, 16), (21, 23), (24, 23), (9, 28), (12, 25)): m.prop("made/planter", x, y, 1)
    for x, y in ((8, 26), (30, 12), (42, 28)): m.prop("made/chorten", x, y, 2, solid=2)
    m.rect(13, 23, 14, 23, "m"); m.rect(12, 27, 15, 28, "m"); m.dots("T", (16, 24), (21, 24), (24, 24), (29, 23), (31, 28), (33, 23), (33, 28), (16, 27))
    # the pine wood round the hermit's hut, with a clearing at its heart
    m.dots("P", (34, 17), (36, 18), (38, 17), (40, 18), (35, 20), (37, 21), (39, 22), (34, 22), (36, 24), (42, 23), (41, 25), (35, 26), (43, 27), (42, 17), (33, 19), (3, 12), (2, 24), (4, 27), (5, 30), (3, 5), (13, 4), (15, 6), (30, 5), (36, 5), (39, 4), (16, 9), (31, 8))
    m.dots("R", (13, 12), (30, 10), (5, 23), (39, 24)); m.dots("m", (4, 11), (6, 12), (8, 14), (29, 8), (33, 6), (35, 8), (14, 9))
    for x, y in ((18, 14), (28, 14), (9, 22), (12, 22), (43, 14), (43, 22)): m.prop("made/lantern", x, y, 1)

    C.room("library", "The Monastery Library", ["___kk_kk___", "___________", "_tt_____tt_", "___________", "k___ttt___k", "___________", "m_________m", "___________"], tables=["book", "lamp", "book"], things=[("made/rug:8a3a34", 3, 6, 5), ("made/scrolls", 0, 0, 3, 3), ("made/scrolls", 8, 0, 3, 3)])
    C.room("greathall", "The Great Hall", ["m_______m", "_________", "_________", "_________", "_________", "_________", "c_______c", "_________"], things=[("made/rug:c08a34", 2.5, 7, 4), ("made/altar", 3, 0, 3, 3), ("made/longhorn", 6.1, 2.35, 2.8), ("made/sandpicture", 3, 4, 3, 3, 2), ("made/cushions:4", 7, 4, 2, 2)])
    C.room("bell", "The Bell Tower", ["xxxxx", "_____", "_____", "_____", "k____", "_____"], things=[("made/bell", 1, 2, 3, 3, 2)]); C.room("kitchen", "The Monks' Kitchen", ["kkkkkk_", "_______", "_tttt_x", "_______", "w____xx", "_______"], tables=["pie", "jar", "mug", "pie"], things=[("made/stove", 0, 1, 3, 3)])
    C.room("hermit", "The Quiet Hut", ["b___k", "_____", "__t__", "_____"], tables=["mug"], things=[("made/rug:3a6a90", .7, 3, 3.6)])
    P = C.person
    P("abbot", "in:library", 5, 1, "cs-zangpo", "Abbot Zangpo", ["Long ago, two young monks were looking at a flag. One said, \"The flag is moving.\" The other said, \"No, the wind is moving.\"", "Their teacher said, \"It's your minds that are moving.\"", "L:So who was right?", "I've thought about that for forty years. Isn't it lovely when a question is bigger than its answer?"])
    P("librarian", "in:library", 9, 3, "cs-jamyang", "Brother Jamyang, who dusts the books", ["These books have no backs. Long loose pages, wrapped in cloth, between two boards. That's how we've always made them here.", "Please don't sneeze. The last person to sneeze in here put the year of the dog after the year of the soup."])
    P("dema", HT, 43, 11, "cs-dema", "Dema the bell-ringer", [C.G["iff"]({"flag": "cloudspire.hush"}, C.lines("cloudspire-dema", ["I used to love noon. One ring, and out they'd all come. Now it's just me and the pigeons.", "*A pigeon looks at Lee as if it would like to go indoors too."]), C.lines("cloudspire-dema", ["Morning, noon and sunset. That's me. If you're ever late for dinner on this mountain, it's my fault.", "One ring, and every door in the city opens. It's the best feeling in the world."]))])
    P("sweeper", HT, 24, 15, "cs-kuenga", "Kuenga, the smallest monk", ["Every morning I sweep the leaves. Every night the wind puts them back.", "The Abbot says that's the lesson. I think it's just leaves.", "Shall I tell you a secret? He counts his coins round the back of the monastery, where he thinks nobody goes."], warm=True)
    P("pilgrim", HT, 20, 22, "cs-nima9", "Aum Nima, on her nine hundredth lap", ["Always go round the prayer wheels the way the sun goes. Clockwise. And turn each one as you pass.", "Nine hundred times round today. My legs are very wise now. They keep telling me to sit down."])
    P("flags", HT, 13, 15, "cs-phub", "Phub, who hangs the flags", C.tale("flags", ["Blue, white, red, green, yellow. Always in that order. Sky, air, fire, water, earth.", "The wind wears them out, and we hang new ones. We don't mind. That's what they're for."],
      ["See these? I didn't hang them grey. They WERE blue and white and red and green and yellow. Then a grey ship's shadow went over.", "I can't make myself take them down. If I do, there'll be nothing up there at all."],
      ["The colour never came back into the old ones. So we sat up all night and sewed new ones. The wind doesn't care what colour they are. But we do.", "That's what flags are for, I think. They're how you say you're still here."],
      ["I've sewn one extra. It's got every colour on it, and a small brown splodge. That's the dog.", "C:Wuff!", "It'll be flying when you come back. Both of you. I'm not taking it down till then."],
      ["Blue, white, red, green, yellow. And one with a dog on it. That one stays up for good."],
      ["I heard the bell. I looked down, and there were kites. Red, blue, yellow, everything. The whole sky was full of colour.", "So I'm taking the grey ones down. I'm going to need a LOT of thread."]))
    P("nun", HT, 23, 27, "cs-choki", "Sister Choki, the gardener", ["Bend down. Now you're as tall as a bee. See how the petals point at the middle? The flower is telling the bee where to go.", "I talk to the marigolds. They're better listeners than the lotuses. The lotuses are a bit stuck up."])
    P("stars", HT, 5, 11, "cs-yudon", "Yudon, who is waiting for night", ["Stars twinkle because the air is always wobbling, and their light has to wobble down through it. Up here there's less air, so they hardly twinkle at all.", "L:But it's the middle of the day.", "I like to get a good seat."])
    P("sand", "in:greathall", 2, 4, "cs-rinchen", "Brother Rinchen and his picture of sand", ["Careful! It's all sand. Every colour. Three weeks' work, a few grains at a time.", "L:It's amazing. Where will you hang it?", "Nowhere. When it's finished, we sweep it up and give it to the wind.", "*Lee opens his mouth. Then he shuts it, and thinks about that for a while."])
    P("horns", "in:greathall", 7, 1, "cs-thinley", "Brother Thinley and his very long horn", ["It's longer than I am, twice. It folds up like a telescope. Long tubes make low notes. You feel it in your tummy before you hear it.", "*BWOOOOOOOOOOM.", "*Charlee answers. It goes on for some time."])
    P("cookm", "in:kitchen", 4, 1, "cs-brothercook", "Brother Cook", ["Soup for sixty. The secret is to start with a very big pot.", "L:What's the next bit of the secret?", "There isn't one. People never believe me."])
    P("hermit", "in:hermit", 3, 1, "cs-hermit", "The Silent Hermit", [C.G["iff"]({"flag": "city.hermit"}, C.lines(None, ["*The Silent Hermit holds up a slate. It says: ELEVEN MINUTES. He looks extremely proud.", "L:Well done!", "*He opens his mouth to say thank you. He shuts it again, just in time."]), C.lines("cloudspire-hermit", ["I have not spoken a word for eleven years.", "L:You just did.", "That was nine. ...Fourteen. ...Oh, BOTHER."]) + [C.G["sett"](**{"city.hermit": True})])])
    C.shop("gl-monk", "cookm", "The Monks' Kitchen", "Soup is free. Everything else pays for the roof.", [["buttertea", 11], ["momo", 10], ["willowbark", 10], ["salve", 14]], "Brother Cook sells what's left after lunch, and a few small treasures to help mend the roof.")
    C.board("board3", HT, 13, 29, ["*NOTICE: Three old wheels, a family. Be polite and turn them in the right order. The baby first, because babies can't wait. Then Grandfather, who can see over everybody. Last of all the shy one, who is hiding.", "*Under that, in a child's writing: something GOOD happens. I'm not aloud to say what.", "*The word ALOUD has been corrected, twice."])
    # a small puzzle: three old wheels, turned in the right order
    G = C.G; f = "city.wheels"; iff, sett, toast = G["iff"], G["sett"], G["toast"]
    C.thing("wheel1", HT, 16, 17, "The smallest wheel", [iff({"flag": f + ".done"}, C.lines(None, ["*It spins round with a happy little squeak."]), C.lines(None, ["*Lee gives it a push. It spins, light and quick, and starts to hum."]) + [sett(**{f + ".1": True, f + ".2": False})])])
    C.thing("wheel2", HT, 30, 17, "The tallest wheel", [iff({"flag": f + ".done"}, C.lines(None, ["*It rumbles round, slow and sure."]), [iff({"flag": f + ".1"}, C.lines(None, ["*It takes both hands. It rumbles round, and the little wheel's hum gets deeper. Something's working."]) + [sett(**{f + ".2": True})], C.lines(None, ["*It turns, then clunks to a stop. Something else should have gone first."]))])])
    C.thing("wheel3", HT, 14, 25, "The wheel among the flowers", [iff({"flag": f + ".done"}, C.lines(None, ["*It's still turning, very slowly, all by itself."]), [iff({"flag": f + ".2"}, C.lines(None, ["*Lee turns it. All three wheels hum the same note at once... and a little drawer slides open in the stone underneath."]) + [sett(**{f + ".done": True}), *C.gives([50, "salve"])],
            C.lines(None, ["*It turns, then stops with a sigh. Not yet, it seems to say."]) + [sett(**{f + ".1": False, f + ".2": False})])])]); C.finds.append(f + ".done")
    C.find("clearing", HT, 38, 19, "*A clearing in the middle of the pines, where the needles are soft and nobody's shouting. And right in the middle, half buried, a chest.", 50, "cs-chest", "A chest in the pines")
    C.find("behindz", HT, 23, 8, "*Behind the great white monastery, where nobody ever walks, somebody has left a perfect little row of coins on the wall. Then a gap. Then a note: DON'T TELL THE ABBOT I COUNT THEM.", 35)
    C.find("tower", HT, 40, 7, "*Round the side of the bell tower there's a ledge, and on the ledge is a nest, and in the nest is a honey salve. The crow looks at Lee. Lee leaves a shiny button. Fair's fair.", "salve")
    C.find("cliffedge", HT, 4, 30, "*On the very edge of the garden, tucked under a pine root: a warm paper bag. Still-warm momos. Somebody's picnic has been abandoned in a hurry. There are bees.", "momo")
    C.thing("ring", "in:bell", 3, 2, "The bell rope", ["*Lee looks at Dema's rope. The rope looks at Lee.", "*BONNNNNNNNNNNNNG.", "*Every pigeon in Cloudspire takes off at once. Far below in the market, somebody shouts, \"TWO HUNDRED AND... oh, for goodness' SAKE!\"", "C:Awooooooo!"], when={"flag": "quest.csbell.end"})
    C.find("shelf", "in:library", 0, 5, "*Between two very old books, pressed as flat as a leaf: a feather from an eagle.", "gl-feather")
    C.wild(HT, "meadow", 6, ["spirecrest", "terrace-doe"])


def docks(C):
    m = C.district(DK, "The Cloud Docks", start=(2, 8), fight=(38, 27), stone=True, grade={"cobble": ((206, 176, 144), .7, 1.08), "path": ((214, 174, 126), .5, 1.04), "grass": ((150, 164, 82), .4, 1.04), "cliff": ((186, 156, 126), .55, 1.2)}, shade=[(0, 19, 48, 34, .05)])
    m.rect(1, 7, 46, 14, ":"); m.rect(3, 15, 44, 18, "c"); m.land(2, 17, 45, 32, ",", .8, 9); m.rect(3, 17, 44, 18, "c")
    for x in (9, 20, 31, 42): m.rect(x, 1, x + 1, 6, "_")                                                       # four piers out over the clouds
    for x, y, c in ((12.2, 5, "b8402e"), (23.2, 4.6, "2f6ea8"), (34.2, 5.2, "3d8a56"), (2.4, 4.8, "d09a2c")): m.prop("made/skyboat:" + c, x, y, 5.8, solid=0, dy=.4)
    m.exit([(0, 8)], CS, 32, 11, "left"); m.exit([(0, 13), (0, 14)], MK, 45, 29, "left"); m.rect(1, 25, 3, 26, "b"); m.exit([(0, 25), (0, 26)], WV, 45, 25, "left")
    h = lambda p, *a, **k: m.house(p, *a, door=DOOR[p.split("|")[0]], **k)
    h(HALL + "|hue=0,roof=b89878", 3, 12, 7, room="boatshed"); h(LONG + "|wall=e6d4bc", 11, 12, 4, knock=["*A warehouse. The label on the door says: ROPE. Under it, in smaller letters: AND ONE GHOST (OF ROPE)."]); h(STORE + "|hue=200", 16, 12, 3, knock=["*Tea, floor to ceiling. The whole door smells like a hug."])
    h(WIDE + "|hue=205,wall=f0f0e8", 22, 12, 6, room="harbour"); h(MILL + "|hue=0", 30, 12, 3, knock=["*Cogs, belts, and somebody shouting \"NOT THAT ONE!\""]); h(TILE + "|roof=6888a8,wall=d8e4ea", 34, 12, 4, knock=["*A sailors' boarding house. Forty hammocks, all snoring in the same key."]); h(H1 + "|hue=25,wall=e8c8a8", 39, 12, 5, knock=["*A cheese warehouse. Lee doesn't knock twice."])
    m.prop("made/crane", 18.4, 7, 2.6, solid=2); m.prop("made/crane", 40, 7, 2.4, solid=2); m.prop("made/crates", 4, 8, 2.2, solid=2); m.prop("made/barrels", 28, 8, 1.9); m.prop("made/crates", 37, 8, 2); m.prop("made/barrels", 14, 14, 1.8, solid=0); m.prop("made/crates", 20, 14, 2)
    m.stairs(10, 15, 11, 18); m.stairs(37, 15, 38, 18); m.rect(24, 17, 26, 18, "o")                                 # two stairs down the cliff, and a cave at its foot
    # the Undercliff: shacks on a broken ledge, with rope bridges over the gaps
    m.rect(15, 21, 17, 32, "~"); m.rect(15, 19, 17, 19, "."); m.rect(29, 23, 31, 32, "~"); m.rect(15, 26, 17, 26, "b"); m.rect(29, 28, 31, 28, "b"); m.rect(4, 25, 14, 26, "."); m.rect(4, 20, 44, 20, "."); m.rect(18, 26, 28, 26, "."); m.rect(28, 27, 28, 28, "."); m.rect(32, 28, 43, 28, "."); m.rect(38, 21, 39, 27, ".")
    s = lambda pic, *a, **k: m.house("tidewhistle/reefhut" + pic, *a, door=.64 if "flip" in pic else .36, **k)
    s("", 4, 24, 5, room="tinker"); s("|roof=9ab8a0,flip=1", 9, 30, 4, knock=["*A shack on legs. The whole thing sways. \"It's meant to do that!\" shouts somebody inside, not sounding sure."]); s("|roof=d8a070,wall=e8d8b8", 21, 24, 5, knock=["*Wind chimes made of spoons. Somebody has very few spoons left."])
    h(TILE + "|roof=8a7a68,wall=c8c0b0", 24, 30, 4, room="cheese"); s("|roof=8898b8,flip=1", 33, 26, 4, knock=["*A shack full of birds. Not cages. The birds just like it here."]); s("|roof=c08878", 40, 26, 4, knock=["*\"Password?\" says a voice. Lee thinks. \"Please?\" \"...That's never the password, but it's nice you asked.\""]); h(H2 + "|hue=170,wall=cdbca4", 34, 31 - 1, 4, knock=["*Half a house. The other half fell off, years ago. The front half is doing fine."])
    m.prop("made/barrels", 19, 23, 1.8, solid=1); m.prop("made/crates", 41, 30, 2, solid=2); m.flat("made/cave", 23, 18, 4);
    for pic, x, y, w in (("made/crates", 3, 28, 2), ("made/barrels", 21, 29, 1.8), ("made/barrels", 32, 22, 1.8), ("made/loom", 20, 31, 2.6), ("made/crates", 13, 21, 2), ("made/barrels", 43, 22, 1.8), ("made/crates", 27, 23, 2), ("made/barrels", 39, 29, 1.8)): m.prop(pic, x, y, w)
    m.prop("made/lantern", 13, 24, 1); m.prop("made/lantern", 19, 29, 1); m.prop("made/lantern", 32, 27, 1); m.prop("made/lantern", 27, 20, 1); m.prop("made/washline:12", 9, 21, 4.8, solid=0); m.prop("made/washline:13", 32, 21, 4.8, solid=0)
    m.dots("R", (44, 27), (6, 29), (22, 20)); m.dots("T", (12, 22), (43, 21)); [m.prop("made/planter", *a, 1) for a in ((7, 27), (20, 28), (22, 28))]

    m.prop("made/windsock", 42, 2, 1.7, solid=1)
    C.room("boatshed", "Nima's Boat Shed", ["x_kkk_xx_", "_________", "_________", "_________", "x_______t", "_________"], tables=["cog"], things=[("made/boathull", 2, 3, 5, 5, 2)]); C.room("harbour", "The Harbour Office", ["kk_k_kk", "_______", "__ttt__", "_______", "m_____x", "_______"], tables=["book", "lamp", "clock"], things=[("made/rug:3f7a56", 1.2, 4, 4.6)])
    C.room("tinker", "Granny Wangmo's Workshop", ["kkkkkk", "______", "_____x", "______", "x_____"], things=[("made/workbench", 0, 1, 3, 3)]); C.room("cheese", "The Cheese Cellar", ["kkkkk", "_____", "_____", "_____", "_____"], things=[("made/cheeses", 0, 1, 2, 2), ("made/cheeses", 3, 1, 2, 2)])
    P = C.person
    P("pilot", DK, 13, 8, "cs-sangay", "Pilot Sangay", ["The balloon's full of hot air. Hot air spreads out, so it weighs less than the cold air round it, and up she goes!", "To come down, you let it cool. Or you hit something. I like the first way."])
    P("lobsang", DK, 25, 8, "cs-lobsang", "Big Lobsang", ["Pulleys! Loop the rope round two wheels, and you only pull half as hard. But you have to pull twice as far.", "You never get something for nothing. Except this hat. I found this hat."])
    P("lobsang2", DK, 27, 14, "cs-little", "Little Lobsang", ["I'm Little Lobsang. She's Big Lobsang. Yes, I'm taller. I was here SECOND."])
    P("wind", DK, 43, 4, "cs-tandin", "Tandin the wind-watcher", C.tale("wind", ["See the long sock on the pole? When it hangs down, no wind. When it stands straight out, stay in bed.", "I name the winds. That one's Kevin. The cold one's Aunt Yangki. You don't argue with Aunt Yangki."],
      ["Those grey ships. I've watched the wind all my life, and I'll tell you what frightened me. The sock never moved.", "Ships that size, right over our heads, and not a breath of wind. They don't ride the air. They just push it out of the way."],
      ["I've got a new sock. It's yellow. If a grey ship comes, I turn it upside down, and every pilot on the pier can see it.", "Kevin has been a great help. Aunt Yangki says she'd like a word with whoever flies those ships."],
      ["All my winds have gone round to the east. Even Kevin. It's as if they want to see what happens.", "If you're going that way, wrap up. Aunt Yangki's behind you. She'd never say so."],
      ["Listen to that! Four winds, all talking at once, and not one ship in the way. I've missed the noise."],
      ["Did you feel it? When the bell went, all my winds sat up. And in came the boats, nose to tail, twenty-six of them!", "I counted them on my fingers. Then I had to borrow somebody else's."]))
    P("fisher", DK, 21, 2, "cs-kinley", "Old Kinley, who fishes in the clouds", ["Shh. Thirty years I've fished off this pier.", "L:In the CLOUDS? What have you caught?", "Two hats, a kite, one very surprised goose, and a cold."])
    P("porter", DK, 8, 14, "cs-dawa", "Porter Dawa", ["Everything in this city goes up or down on somebody's back. Usually mine."])
    P("swift", DK, 27, 21, "cs-sherab", "Sherab", ["Those little black birds are swifts. They can stay up in the air for months. They even SLEEP up there.", "I tried sleeping standing up. I woke up in the washing."], warm=True)
    P("under", DK, 13, 28, "cs-seldon", "Auntie Seldon of the Undercliff", ["People upstairs say, \"Poor you, living under the city.\" I say, \"Poor YOU. Your floor is my roof, and I've got the better view.\""])
    P("bridge", DK, 33, 29, "cs-yeshey", "Yeshey, who mends the bridges", ["A rope bridge should wobble. If it wobbles, it's bending. It's the ones that can't bend that snap.", "Jump on it! Go on! ...Not YOU, dog."])
    P("goatd", DK, 40, 22, "cs-goat", "A goat who is not the Deputy Mayor", ["*This goat has no sash. It looks at Lee as if to say: I ran against her. It was very close."], warm=True)
    P("nima", "in:boatshed", 5, 1, "cs-nima", "Nima the boat-builder", ["Every plank overlaps the next one, like the tiles on a roof. Keeps the weather out and the biscuits in.", "This one's called the Second Try. Don't ask about the first one."])
    P("master", "in:harbour", 3, 1, "cs-dechen", "Harbour-mistress Dechen", ["Sixteen boats in, fifteen boats out. That's a good day. Yesterday it was sixteen in and seventeen out, and I'm still very worried."])
    P("tinker", "in:tinker", 4, 1, "cs-wangmo", "Granny Wangmo the tinker", ["Broken? Lovely! A thing that works never teaches you anything. A broken one shows you all its secrets.", "L:That's what my shed is for!", "*They look at each other the way two people do when they both own too many screwdrivers."])
    P("cheese", "in:cheese", 2, 1, "cs-chogyal", "Chogyal the cheese-keeper", ["Yak cheese, dried by the fire till it's as hard as a stone. You don't bite it. You keep it in your cheek and wait.", "This bit? I started it on Monday."])
    C.shop("gl-tinker", "tinker", "Granny Wangmo's Workshop", "If it's broken, she's got two of it.", [["salve", 15], ["gl-spring", 28], ["gl-magnet", 42], ["gl-copper", 58], ["gl-windcup", 50], ["up:1", 24]], "Granny Wangmo sells springs, magnets, and a thing for catching wind, and she'll tune up Lee's wrench.")
    C.board("board4", DK, 32, 14, ["*DEPARTURES: The Tea Boat. The Post Boat. The Other Tea Boat.", "*LOST: one yak. Brown. Large. Enjoys company. See Grandmother Pem in the market.", "*PLEASE do not feed the clouds."])
    C.find("pier", DK, 9, 1, "*Right at the end of the first pier, tied to a post by a bit of blue string and hanging out over nothing: a purse. Lee pulls it up, very, very slowly.", 45)
    C.find("cave", DK, 25, 18, "*A little cave in the foot of the cliff. It's dry, and dark, and just inside there's a chest with a painted cloud on the lid.", 60, "cs-chest", "A chest in the cave")
    C.find("warehouse", DK, 29, 10, "*Between two warehouses, behind a coil of rope, somebody has dropped a honey salve. It's rolled there all by itself. It looks quite proud.", "salve")
    C.find("undershack", DK, 13, 30, "*In the long grass beside the swaying shack there's a chest, tied to the shack with string. The shack sways. The chest sways. Lee sways a bit too.", 40, "cs-chest", "A chest on a string")
    C.find("farpier", DK, 32, 1, "*Caught on a nail at the end of the pier, a paper bag from the Dumpling Kitchen. Two momos. The clouds haven't got them yet.", "momo")
    C.find("lastledge", DK, 43, 30, "*The very last ledge in the city. After this there's only sky. Somebody has scratched on the rock: I GOT THIS FAR. Under it, a little pile of coins, for whoever gets this far too.", 55)
    C.find("cellar", "in:cheese", 4, 4, "*Behind the oldest cheese there's a gap, and in the gap, something shiny.", 20)


def quests(C):
    # ---- the thief of hats: a chase over the roofs ----
    C.hat("cs-fox", "Choden's best red hat (a little bit chewed)", "Cloudspire, the thief of hats")
    monkey = dict(look="cs-thief", name="The thief")
    C.quest("csthief", "The thief of hats", "choden", ["STOP! THIEF! My best red hat! It took me a MONTH!", "*Something small with a stripy tail goes hopping along the roof above the tea stall. It is wearing a very good hat.", "It's that treeloper again. It never even PAYS. You've got quick feet. Will you catch it?"],
        [dict(todo="Catch the hat thief! It's hopping about the market: first along the stalls on the middle step, then down on the bottom street.", chase=[((9, 16), "It's seen Lee! It's off along the stalls!"), ((14, 17), "Boing!"), ((19, 15), "Past the fountain!"), ((25, 15), "Under the bunting!"), ((28, 17), "It stops to wave the hat. Cheeky!"),
                 ((32, 17), "It's making for the steps!"), ((36, 20), "Down it goes!"), ((35, 23), "Down the steps, and along the bottom street!"), ((31, 23), "Boing!"), ((27, 23), "Boing!"), ((23, 24), "It's slowing down...")],
              at=(MK, 20, 26), talk=["*The treeloper stops to get its breath back. It is wearing the hat. It looks at Lee. It looks at Charlee.", "C:Wuff.", "*It puts its thumb on its nose, takes three huge jumps from roof to roof, and is gone. South. Down towards the Weavers' Quarter."], **monkey),
         dict(todo="The thief went over the roofs to the Weavers' Quarter. Look among the washing lines.", chase=[((25, 9), "There! Down the alley!"), ((24, 12), "Boing!"), ((22, 14), "Round the corner!"), ((18, 16), "Under the washing!")],
              at=(WV, 12, 17), talk=["*There it is, hiding under a washing line, between two enormous pairs of pants."], **monkey, ask=("How does Lee get close?", "Sit down, yawn, and look at something else", ["Run at it, shouting", "Do a treeloper impression"],
              ["*Lee sits down. He yawns. He finds a beetle very interesting indeed.", "*The treeloper can't bear it. It creeps closer. And closer. It taps Lee on the head... then snatches his biscuit and swings away, laughing, towards the docks.", "L:Hey! Now it's got a hat AND a biscuit."], "*The treeloper thinks this is the best game ever. It hangs upside down, just out of reach, and waits to see what Lee will do next.")),
         dict(todo="The thief swung off to the Cloud Docks. Something's sitting by the cranes.", at=(DK, 17, 7), talk=["*The treeloper has run out of city. There's nothing in front of it but sky. It hugs the hat and looks very small.", "L:You don't want the hat, do you? You want a swap.", "*Some clever monkeys do just the same: they take things so that people will swap them for food. Lopers must have had the same idea.", "*Lee holds out an apricot. The treeloper thinks. It holds out the hat. They both let go at exactly the same time.", "*Then it pats Charlee on the nose and strolls off, like someone who's had a very good day at work."], **monkey)],
        ["My HAT! You... you SWAPPED for it? In all these years I never once thought of asking it what it wanted.", "*She turns the hat round. There's a bite out of the brim.", "I can't sell this now. Take it. Don't you know somebody very small who likes hats?"], [60, "hat.cs-fox"],
        ["I leave an apricot on the roof every morning now. Haven't lost a hat since."], yes="I'll catch it!")

    # ---- the map in three pieces; Tsering joins ----
    C.recruit("tsering", "Tsering", "Map-maker", "back", ["r.orders", "r.sling"], "scout", "cs-tash", ("scholar", ["wits"], ["might"]))
    P = C.person("tsering", "in:maps", 5, 3, "cs-tash", "Tsering the map-maker", ["A map is a promise. It says: somebody has been here before you, and they came back to tell you about it."])
    C.quest("csmap", "The map in three pieces", "tsering", ["Mind the floor, it's drying. The FLOOR is drying. I ran out of paper.", "My great-grandmother drew a treasure map of this city. Then her three children had a row about it, and tore it in three.", "One bit went to the weavers. One went up to the monastery. One went down to the docks. I can read any map in the world, but only if it's all in one place."],
        [dict(todo="Find the three pieces of the map: one with the weavers, one up at the monastery, one down at the docks.", parts=[
            dict(left="with the weavers", at=(WV, 33, 21), look="glint", name="Something papery", talk=["*Somebody has used a very old bit of paper to stop a loom from wobbling. It's got half a compass on it. Lee swaps it for a folded leaf."]),
            dict(left="up at the monastery", at=(HT, 29, 27), look="glint", name="Something papery", talk=["*Somebody has folded it into a paper boat and sailed it on the lotus pond. There's a beetle on board. Lee waits for the beetle to get off."]),
            dict(left="down at the docks", at=(DK, 30, 20), look="glint", name="Something papery", talk=["*Wrapped round a very old, very hard bit of cheese. The map part has survived. So has the cheese. Nothing could hurt that cheese."])]),
         dict(todo="Take the pieces to Tsering in the Folded Map (the market, middle step, on the right).", who="tsering", talk=["Oh! Oh, look at it! Hold that corner. No, that's my sleeve.", "The thin lines join up places that are the same height. Clever, isn't it? You can see a hill on a flat bit of paper."],
              ask=("\"Now look here, by the X. All the lines squeeze up tight together. What does that tell you?\"", "It's very steep there", ["It's very flat there", "It's very old there"], "Yes! Lots of height in very little space. It's a CLIFF. The X is at the bottom of the cliff, where the bird shacks are, by the crooked rock!", "Hmm, no. Every line you cross means you've gone up or down a step. So lots of lines close together means...?")),
         dict(todo="Dig at the X: the Undercliff, below the docks. Past the second rope bridge, by the rocks at the far right-hand end.", at=(DK, 42, 27), look="glint", name="X marks the spot", talk=["*Charlee digs. Lee digs. Clunk.", "*It's a little tin box. Inside: a lens in a brass ring, some old coins, and a letter in three different kinds of handwriting.", "*\"Sorry about the map.\" \"No, I'M sorry.\" \"I'm sorriest. Whoever finds this: share it. We should have.\""])],
        ["They said sorry. All three of them. And nobody ever knew.", "*Tsering reads it twice. Then she blows her nose on something that turns out to be the north coast.", "The lens is yours. It's a map-maker's loupe. And half the coins. We're sharing, remember."], [100, "gl-loupe"],
        ["I've drawn the whole city now. The Weavers' Quarter took nine goes and I cried twice."], yes="I'll find the pieces", recruit="tsering",
        join="Will you take me with you? The edges of my maps are going grey, one by one, and I don't know what's under there any more. A lighthouse is the best place in the world to look from. Let me get my pens.", join_later=["If you ever have a place of your own that needs maps, come and find me. I travel light. I travel with nine bags, but they're light."])

    # ---- nobody wants to be first; Dema joins. It needs the raid (glClashDone), and its end is the city's done flag ----
    C.recruit("dema", "Dema", "Bell-ringer", "back", ["r.jingle", "r.tonic"], "teach", "cs-dema", ("singer", ["presence"], ["might"]))
    C.quest("csbell", "After you", "dema", ["I haven't rung it. Not since the grey ships. I rang it that day as a warning, you see, as hard as I could. So now when people hear it, they'll think...", "*She looks down at the city. All the curtains are shut.", "They won't come out. I've stood here for days, watching. A door opens a crack. Then it shuts again.", "Would you knock on a few? You were there. They saw you. Just find out what they're waiting for."],
        [dict(todo="Find out what people are waiting for: Tsomo at the Thousand Cups (the market), Old Penjor the toy-maker (the Weavers' Quarter) and Nima the boat-builder (the docks).", parts=[
            dict(left="Tsomo, at the Thousand Cups (the market)", who="teakeep", talk=["I was in the stands. I saw that little old lady put down her flask, and hold up the sky with her two hands.", "And I ran. I never went back to say thank you.", "L:She'd say you did the right thing. Then she'd ask for a cup of tea.", "...I'd open the shop again. I would! But I'm not going to be the FIRST. If Nima came out, I'd come out."]),
            dict(left="Old Penjor the toy-maker (the Weavers' Quarter)", who="toys", talk=["*The duck is at the window, keeping watch.", "I've made a hundred new kites. It's no good flying one on your own, though. You just look silly.", "If Tsomo opened up her tea house, I'd be out there like a shot. But somebody else has to go first."]),
            dict(left="Nima the boat-builder (the docks)", who="nima", talk=["The Second Try's all ready to fly. She's been ready for a week.", "I'm not frightened! I'm just... sanding. If I saw old Penjor's kites go up, I'd know it was all right. Then I'd go. After him."])]),
         dict(todo="Go back to Dema at the bell tower and work it out.", who="dema", talk=["Well? What are they waiting for?", "L:Each other. Tsomo's waiting for Nima. Nima's waiting for Penjor. And Penjor's waiting for Tsomo.", "*Dema draws it with her finger on the dusty wall. It goes round, and round, and round.", "Then it'll never happen! Everyone's going \"after you\", and nobody's ever first!"],
              ask=("How can Lee get them all out?", "Make them all go first, at the very same moment", ["Ask Tsomo again, but louder", "Tell them there's cake"], ["L:Nobody has to be first if everybody goes together. They just need something that says NOW. Something the whole city can hear.", "*Lee looks at the tower. Dema looks at the tower.", "...Oh! Oh, that's what it's FOR."], "*Lee thinks about it. But whoever he asks will only say \"after you\" again. Is there a way that nobody has to be first?")),
         dict(todo="Ring the great bell, inside the tower (top right of Monastery Heights).", at=("in:bell", 2, 2), look="glint", name="The great bell", talk=["*It's a very big bell, and a very long rope. Lee takes hold. Charlee takes hold of Lee.", "*BONNNNNNNNNNNNNNNNG.", "*It rolls down over the roofs, over the market, over the piers, and out across the clouds.", "*For a moment, nothing. Then a door. Then another. Then ALL the doors, all the way down the mountain, bang, bang, bang, like a round of applause.", "*A hundred kites go up. And out at the docks, one after another, the sky-boats lift their noses out of the mist and come sailing in.", {"set": {"cloudspire.hush": False, "cloudspire.out": True}}])],
        ["They came out. They all came out. Did you see their faces? Every one of them thought they were the only one who was scared.", "L:I should have come back sooner, to see if you were all right. I'm sorry.", "You came. That's the bit that counts.", "*She lays one hand flat on the bell. It's still humming.", C.G["iff"]({"stage": [f"g{i}" for i in range(104, 111)]}, C.lines("cloudspire-dema", ["Listen. That big lamp of yours. I hope you never need it for anything but ships. But if you do, I'll ring this till my arms drop off."]), C.lines("cloudspire-dema", ["Listen. That big lamp of yours. If you ever light it because you need somebody, I'll ring this till my arms drop off. And every sky-boat on the mountain will come."]))], [70, "gl-bellbead", {"set": {"cloudspire.done": True}}],
        ["Morning, noon and sunset again. They open their doors before I've even finished ringing."], yes="I'll go and knock", recruit="dema", needs="glClashDone",
        join="Kuenga can ring it while I'm away. He has to jump. But a lighthouse that can only shine isn't much use in fog, is it? You need somebody to make a NOISE. That's me.", join_later=["When there's room for one more up at that lighthouse, come and find me. I'll be packed."])

    d = next(a for a in C.actors if a["id"] == "cloudspire-dema"); G = C.G  # if Lee only meets her at the very end, the city has come out without him
    d["talk"] = [G["iff"]({"stage": [f"g{i}" for i in range(100, 111)], "not": "quest.csbell.1"}, C.lines("cloudspire-dema", ["They all came out in the end, you know. After the grey ships. It took them weeks. Everybody was waiting for somebody else to go first.", "I had a bell the whole time, and I never thought to ring it. I won't make that mistake twice."])
                 + [G["iff"]({"flag": "chair.nan"}, [G["say"]("dema", "Have you got room for a bell-ringer, up at that lighthouse? A lamp's not much use in fog. You need somebody to make a NOISE."), G["sett"](**{"met.dema": True}), G["toast"]("Dema the bell-ringer joins the lighthouse! Menu > Party: choose who travels with Lee.")], [])], d["talk"])]

    # ---- the lost yak ----
    C.quest("csyak", "Has anyone seen Dumpling?", "pem", ["Have you seen a yak? Brown. Big. Kind eyes. Answers to Dumpling.", "She's not run away. She's just... friendly. She wanders in, and people are too polite to say anything."],
        [dict(todo="Ask Auntie Chimi at the tea stall if she's seen a yak.", who="chimi", talk=["A yak? Is that what that was? I thought it was a very quiet lady in a coat.", "Drank a whole bucket of tea and didn't pay. Then off down the stairs to the Weavers' Quarter."]),
         dict(todo="Ask the washerwoman in the Weavers' Quarter.", who="wash", talk=["Oh, I've seen her! She ate four socks, a curtain, and the left half of my husband's trousers.", "Then she heard the big horns up at the monastery. Her ears went up, and off she trotted. Went right up the pilgrim stair, like a person."]),
         dict(todo="Look for Dumpling where the big horns are: the Great Hall, up on Monastery Heights.", at=("in:greathall", 1, 3), look="cs-yak", name="Dumpling the yak", talk=["*Among the cushions, perfectly still, gazing at nothing at all, stands an enormous yak.", "*Lee looks at Brother Rinchen. Brother Rinchen puts a finger to his lips.", "*\"She came on Tuesday,\" he whispers. \"We thought she was a visitor with a lot of hair. She has not moved for three days. She is the best in the class.\"", "L:Dumpling? Pem's got your dinner.", "*One ear twitches. The best pupil in the monastery gets up, bows, and follows her nose home."])],
        ["DUMPLING! Oh, you big hairy pudding, where have you BEEN?", "L:She's been meditating. The monks say she's very good at it.", "*Dumpling breathes out, slowly. She does look wiser. She also looks like she's eaten a curtain."], [50, "buttertea"],
        ["She goes up to the monastery on Tuesdays now. They've given her a cushion. Well. Nine cushions."], yes="I'll find her")

    # ---- the porter's parcels: a way to see the whole city ----
    C.quest("csparcel", "Three parcels and a bad knee", "porter", ["Ow, ow, ow. It's my knee. It's these stairs. There are four thousand and six, and I've met all of them.", "Three parcels left, and they're all over the city. Would you? Young knees are a wonderful thing."],
        [dict(todo="Deliver three parcels: the inn (the market, top step), the Great Loom Hall (the Weavers' Quarter), and the monks' kitchen (Monastery Heights).", parts=[
            dict(left="the inn (the market, top step)", who="innkeep", talk=["For me? Ooh. *She rips it open.* Earplugs! Forty pairs! Now we can put guests in the room with THE BED."]),
            dict(left="the Great Loom Hall (the Weavers' Quarter)", who="loomer", talk=["At last! Gold thread, from down the valley. Do you know we've been weaving a sunrise with no gold in it? It looked like a puddle."]),
            dict(left="the monks' kitchen (Monastery Heights)", who="cookm", talk=["My new spoon! *It is as tall as Lee.* The old one fell in the soup. We never found it. The soup's been a bit woody."])])],
        ["All three? Already? And you're not even puffing!", "Here. Half of what I'd get. And a tip, from an old porter: up is hard on the lungs, down is hard on the knees, and biscuits help with both."], [55, "momo"],
        ["The knee's much better, thank you. It's the other one now."], yes="Give them here")

    # ---- the green that wouldn't ----
    C.quest("csdye", "The missing green", "dyer", ["Disaster! The festival flags need green, and my green pot's gone off. It smells like a frog's birthday.", "I've plenty of blue. But I need something else to go with it. Bright petals, fresh picked. They grow in Sister Choki's garden, up at the monastery."],
        [dict(todo="Fetch bright petals from the garden on Monastery Heights.", who="nun", talk=["Petals for the dyer? Of course. Take the marigolds that have finished with the bees. Ask them first.", "*Lee asks the marigolds. They don't say no. He fills his pockets with yellow."]),
         dict(todo="Take the petals back to Master Phuntsho in the dye yard.", who="dyer", talk=["You've got them! Look at that yellow! Now, the big moment. Everyone always gets this wrong, so think."],
              ask=("Which pot should the yellow cloth go into next, to make it green?", "The blue one", ["The red one", "The green one, but quickly"], ["*In goes the yellow. Up comes... green. A big, bright, frog-free green.", "Yellow and then blue. I love it when it works. It ALWAYS works, and I love it anyway."], "Ooh, no! Red on yellow makes orange, and that old green would make everybody faint. Think: what goes with yellow to make green?"))],
        ["Every green flag on this mountain, you made that. You can tell people.", "And have this. It got splashed. Every colour at once. I could never do it again if I tried."], [40, "gl-splashscarf"],
        dyeing(C), yes="I'll get the petals")


def hiding(C):
    """After the grey ships ("cloudspire.hush", set in part2.py) the city stays indoors until Lee rings the bell in "After you"."""
    C.hush("cloudspire.hush", dict(warden=["Welcome to the... oh, who am I welcoming? There's nobody here. They've all gone in and shut their curtains.", "I'm only out because it's my job to be out. I don't like it."],
        goat=["*The Deputy Mayor is still at her post. She has not run away. She has, however, eaten the evacuation notice."], choden=["Quick! Come away from the open! ...Oh. It's you. Nobody's buying hats. Nobody's OUT."], chimi=["*There's nobody at the tables. She's made tea for forty, out of habit."],
        pem=["I ought to be inside. But somebody has to see to the yaks."], wash=["I'll be quick. I don't like being out from under a roof, not since those ships."], dyer=["I keep looking up. I've dyed the same sock four times."], nun=["The marigolds don't know there's anything wrong. I come out here to stand next to them."],
        porter=["Nobody to carry for. I miss moaning about it."], sweeper=["*He is sweeping very quietly, and looking at the sky between sweeps."], deck=None, wind=None, flags=None, dema=None))
    for x, y in ((13, 15), (16, 15), (28, 15), (31, 15), (34, 15), (29, 19), (32, 19), (11, 19), (14, 19), (35, 19)): C.thing(f"cover{x}", MK, x, y, "A covered stall", ["*Covered up and tied down. There's a note pinned to it: BACK WHEN THE SKY IS."], "cs-stallcover", {"flag": "cloudspire.hush"})


def thanks(C):
    """Once the bell has rung: kites everywhere, three friends in the street, and a thank-you from each when it's all done."""
    for m, i, x, y in ((MK, 0, 8, 11), (MK, 1, 26, 11), (MK, 2, 43, 21), (WV, 3, 25, 14), (WV, 4, 39, 15), (HT, 5, 41, 19), (HT, 6, 29, 23), (DK, 7, 22, 15), (DK, 8, 40, 15)):
        C.thing(f"kites{i}", m, x, y, "Kites", ["*Old Penjor's kites. A hundred of them, all pulling at once, as if they'd like to take the city with them."], "cs-kites", {"flag": "quest.csbell.4"})
    for a in C.actors:  # the three who were waiting for each other are all outside...
        if a["id"] in ("cloudspire-teakeep", "cloudspire-toys", "cloudspire-nima"): a["when"] = {"not": "cloudspire.out"}
    trio = ["*Tsomo, Old Penjor and Nima are all standing in the street at once.", "After you!", "*\"No, no, after YOU!\" \"I couldn't possibly!\" They all start laughing, and they can't stop.", "*Then they all go in for tea, together. It takes them quite a while to get through the door.", {"set": {"cloudspire.out": False}}]
    for id, x, look, name in (("out1", 27, "cs-tsomo", "Tsomo"), ("out2", 25, "cs-penjor", "Old Penjor"), ("out3", 29, "cs-nima", "Nima")): C.person(id, MK, x, 13, look, name, trio, when={"flag": "cloudspire.out"}, warm=True)
    for who, talk in dict(teakeep=["You rang it, didn't you? I was out of the door with the teapot in my hand before I knew I'd moved!", "And there was Nima. And there was old Penjor. All of us in the street, going \"after you, after you\", and laughing.", "I've sent that old lady of yours a tin of my best. There's a card in it. It just says thank you."],
            toys=["All hundred of them! Up, up, up! Did you SEE them?", "*The duck has been put outside, to enjoy it. It isn't enjoying it."], nima=["She flies! The Second Try! I heard the bell, and I jumped in, and I was halfway to the Terraces before I remembered to be frightened."],
            sweeper=["I'm allowed to ring the bell when Dema's away! I have to jump.", "It lifts me right off the floor. That's the good bit."], warden=["Look at it! You can't move for elbows! I've been trodden on six times this morning. It's WONDERFUL."]).items(): C.afterwards(who, talk, "quest.csbell.4")


def dyeing(C):
    """Six vats and three orders, once the green is mended: Lee dips a cloth and sees what the colours make. Orange (she says how many pots),
    purple (a wash first), and brown, which takes all three. Returns what Phuntsho says from then on."""
    G = C.G; iff, sett, toast, choose, opt = (G[k] for k in ("iff", "sett", "toast", "choose", "opt")); f = "city.dye."; r, y, b = (f + c for c in "ryb"); say = lambda *t: C.lines("cloudspire-dyer", list(t)); tell = lambda *t: C.lines(None, list(t))
    wash = {r: False, y: False, b: False}; on = {"flag": f + "on", "not": f + "done"}
    now = iff({"flag": [r, y, b]}, tell("*Red and yellow and blue, all together. The cloth is brown. A deep, warm, yak-coloured brown."), [iff({"flag": [r, y]}, tell("*Red and yellow. The cloth comes up orange, as bright as a marigold."), [iff({"flag": [r, b]}, tell("*Red and blue. The cloth comes up purple. It looks like something a king would sit on."),
          [iff({"flag": [y, b]}, tell("*Yellow and blue. Green again! Lee is getting good at green."), [iff({"flag": r}, tell("*Splosh. The cloth is red."), [iff({"flag": y}, tell("*Splosh. The cloth is yellow."), tell("*Splosh. The cloth is blue."))])])])])])
    for id, x, yy, name, c in (("vatr", 29, 14, "The red pot", r), ("vaty", 32, 14, "The yellow pot", y), ("vatb", 35, 14, "The blue pot", b)): C.thing(id, WV, x, yy, name, [iff({"flag": c}, tell("*It's been in this one already. It couldn't get any more so."), [sett(**{c: True}), now])], when=on)
    C.thing("vatw", WV, 32, 18, "The washing pot", [sett(**wash), *tell("*Lee swishes the cloth round in the wash. Swish, swish, swish. White as a cloud, ready to start again.")], when=on)
    empty = [iff({"flag": r}, say("Hmm! Lovely, but not what I asked for. Give it a wash in the white pot, and have another go."), [iff({"flag": y}, say("Hmm! Lovely, but not what I asked for. Give it a wash in the white pot, and have another go."), [iff({"flag": b}, say("Hmm! Lovely, but not what I asked for. Give it a wash in the white pot, and have another go."), say("The cloth's still white! Dip it in a pot, any pot. Go up to one and see what happens."))])])]
    o1, o2 = toast("Dye the cloth orange in the big pots, then show Phuntsho."), toast("Dye the cloth purple, then show Phuntsho."); o3 = toast("Dye the cloth brown, then show Phuntsho.")
    third = [iff({"flag": [r, y, b]}, say("Brown! You got BROWN! It took me nine years to find that one, and I cried.", "It takes every pot I've got. All three, holding hands. There's nothing left in the whole yard for me to teach you, so I'd better pay you.") + [sett(**{f + "done": True, **wash}), *C.gives([75, "salve"])], [iff({"flag": f + "3"}, empty, empty)])]
    second = [iff({"flag": [r, b], "not": [y]}, say("Purple! Hundreds of years ago, purple was so hard to make that mostly only kings and queens could wear it. And you made it with a stick.", "Last one. It's a hard one. The flag for the yak race has to be brown, yak brown. I shan't tell you how many pots. I'll only say I was very surprised.") + [sett(**{f + "3": True, **wash}), o3], empty)]
    first = [iff({"flag": [r, y], "not": [b]}, say("ORANGE! Look at it! You could warm your hands on it!", "Next: purple, for the Abbot's birthday. Here's a clean cloth. If you make a muddle, wash it in the white pot and start again.") + [sett(**{f + "2": True, **wash}), o2], empty)]
    C.finds.append(f + "done")
    return [iff({"flag": f + "done"}, say("Ooh! Look at that blue go. ...Sorry. I never get tired of it."), [iff({"flag": f + "3"}, third, [iff({"flag": f + "2"}, second, [iff({"flag": f + "on"}, first,
        say("You've got the eye for this. I've three more flags to dye, and only two hands. Do you want a go in the big pots?") + [choose("Have a go?", opt("Yes, please!", say("First one: orange. It takes two pots. Dip the cloth in one, then in the other, and bring it to me. You can't break anything. I've tried.") + [sett(**{f + "on": True, **wash}), o1]), opt("Not now", []))])])])])]


# how the old town's finished painting is joined to the city: <venv>/python tools/godlee/cities.py join cloudspire
JOIN = [dict(mid=CS, stone=True, ways=[(17.0, 18.15, 27.9, 18.95), (26.1, 18.2, 27.9, 20.1)], src=(16.3, 19.1, 17.0, 21.6), stairs=[(26, 20, 28, 23.0)],
             things=[("made/lantern", 24.9, 20.3, 1), ("made/lantern", 28.1, 20.3, 1), ("made/gatebeam", 24.2, 18.2, 5.6)])]
