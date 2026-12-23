"""Tidewhistle, grown into a medium town on its giant floating shell: the Stilt Rows, walkways and houses standing in the sea
south of the square, and the Ridge, one long street that winds round the shell's own spiral to the Tip. Open once the bell has
rung and Lee has come back by boat (g50). Sea all round. Drawn and wired by cities.py."""
import math
from strung import polewide, strung

TW, ST, RI = "gl-tidewhistle", "gl-tw-stilts", "gl-tw-ridge"
HUT, HA, HB, HC, FISH, NET, TURFA, TURFB, LONG, STORE, COTTAGE, TOWER = ("tidewhistle/reefhut", "tidewhistle/house_a", "tidewhistle/house_b", "tidewhistle/house_c", "puddlebrook/fishmarket", "puddlebrook/netloft", "emberglen/turfhouse_a",
                                                                        "emberglen/turfhouse_b", "emberglen/longhouse", "frostmoor/storehouse", "lighthouse/keeper_cottage", "tidewhistle/belltower")
DOOR = {HUT: .36, HA: .68, HB: .72, HC: .52, FISH: .78, NET: .57, TURFA: .69, TURFB: .68, LONG: .53, STORE: .35, COTTAGE: .55, TOWER: .32}
TEA, BASKET, COAL, POTS = "cloudspire/cut_teastall", "cloudspire/cut_basketstall", "clanghammer/stall_coal", "clanghammer/stall_pots"

# townspeople: painted figures in the shell town's sea greens and pinks; then animals and things (townart.py)
FOLK = {"th-" + k: v for k, v in {**dict(
    limpet=dict(of="kid", hue=200, head=.42, battle=True), tuner=dict(of="rc-kaveh", hue=-25, light=1.1), eel=dict(of="fisher", hue=-20), chowder=dict(of="rc-lhamo", hue=150, light=1.15), fiddler=dict(of="rc-gale", hue=20),
    diver=dict(of="rc-nell", hue=140), netkid=dict(of="rc-moss", hue=140, light=1.1), sponge=dict(of="tidewhistler1", hue=0), granny=dict(of="tidewhistler2", hue=0), captain=dict(of="fisher", hue=170),
    crab=dict(src="public-godlee/battle/gl-reef-crab.webp", h=.6, still=True), potter=dict(of="rc-founder", hue=20, light=1.1), purl=dict(of="rc-saran", hue=200, light=1.4), cook=dict(of="rc-bramble", hue=190), painter=dict(of="hettymum", hue=200),
    limpets=dict(of="rc-bjarki", hue=170), stargirl=dict(of="rc-yangchen", hue=60), keeper=dict(of="rc-clem", hue=-60), knots=dict(of="rc-flick", hue=100), spinner=dict(of="rc-kiteboy", hue=120), sleeper=dict(of="rc-pike", hue=150, head=.26), samphire=dict(of="oyun", hue=-50), tourist=dict(of="riveter", hue=40),
    dryfeet=dict(of="tidewhistler2", hue=0), pointer=dict(of="rc-herder", hue=120, light=1.1)), **{k: dict(made=pic, h=h) for k, pic, h in (
        ("chest", "chest", .95), ("octopus", "octopus", 1.6), ("rack", "bellrack:0", 2.3), ("bell1", "bell", 1.5), ("bell2", "bell:c89a4a", 1.1), ("bell3", "bell:e6c060", .75), ("song", "songboard", 1.1), ("boat", "rowboat", 1.2), ("boat2", "rowboat:3a7a8a", 1.2), ("lampboat", "lampboat", 2), ("lampboat2", "lampboat:d8a040", 2), ("slide", "slide", 1.7),
        ("ribs", "boatribs", 1.8), ("pots", "potrow", 1.3), ("fiddle", "fiddle", 1.5), ("sponges", "sponges", 1.1), ("parcels", "parcels", 1.1), ("telescope", "telescope", 1.8), ("rockpool", "rockpool", 1.4), ("cat", "cat", .95), ("knot", "bigknot", 1.2),
        ("soup", "vat:f0b050", 1.5), ("post", "signpost", 1.5))}}.items()}

# the walkways were under water till the shell floated free: open from Lee's first voyage back
OPEN = [*[f"g{i}" for i in range(50, 71)], *[f"g{i}" for i in range(100, 108) if i != 103], "g110"]


def door(p): d = DOOR[p.split("|")[0]]; return 1 - d if "flip=1" in p else d


def after(C, flag, new, old, who=None):
    """What somebody says once a thing has happened, and before."""
    return [C.G["iff"]({"flag": flag}, C.lines(who, new), C.lines(who, old))]


def build(C):
    C.place("tidewhistle", "Tidewhistle", land="tidewhistle", region="tide",
            cold=["The bells went quiet when you came round the corner. So did I.", "You saved this town. Then you marched on it. I can't make those two go together.", "Not today, Lee.", "The tide goes out. Maybe you should too."])
    C.item("chowder", name="Bucket of chowder", heal=.45, text="Potatoes, cream and whatever the sea was giving away today. Comes with a spoon the size of an oar.")
    C.item("seacrisps", name="Seaweed crisps", heal=.25, text="Salty, green and very crunchy. Seaweed isn't really a plant like the ones on land. It has no roots: it just holds on.")
    C.charm("gl-conch", slot="charm", name="Listening shell", mods={"wits": 1, "heart": 1}, note="That isn't the sea you can hear inside. It's the little noises all round you, bouncing about in the shell.")
    C.charm("gl-tuner", slot="charm", name="Tuning fork", mods={"presence": 1, "wits": 1}, note="Tap it and it always hums the same note. The two prongs shake hundreds of times a second.")
    C.charm("gl-postbadge", slot="charm", name="Tidewhistle post badge", mods={"nerve": 1, "finesse": 1}, note="It says: THE POST GETS THROUGH. Somebody has scratched underneath: BUT IT MIGHT BE DAMP.")
    stilts(C); ridge(C); ways(C); square(C); quests(C)


def ways(C):
    C.patch(TW, {(16, 21): "plank", (16, 22): "plank", (16, 23): "exit", (21, 2): "plank", (21, 1): "plank", (21, 0): "exit"})
    for x, y, to, tx, ty, face in ((16, 23, ST, 23, 1, "down"), (21, 0, RI, 23, 31, "up")):
        C.way(TW, x, y, to, tx, ty, face); C.steps[-1]["when"] = {"stage": OPEN}
        C.steps.append({"map": TW, "at": [x, y], "do": [C.G["iff"]({"stage": ["g41", "g43"]}, C.lines(None, ["*The walkway is under water. A rope across the way says: SLIPPERY! COME BACK WHEN IT'S DRY."]), C.lines(None, ["L:Not now, Charlee. Another day."]))]})
    # the square itself: the real bell tower, and stilt houses whose painted doors are where the doors are
    house = lambda pic, x, y, w, deep=3: dict(pic=pic, x=x - w * .025, y=y, w=w * 1.05, deep=deep)
    hung = lambda pic, x, y, w, up: dict(pic=pic, x=x, y=y, w=w, dy=-up, hang=True)
    C.repaint(TW, [house(TOWER, 15, 6, 4, 5), house(HUT + "|roof=d8a070", 5, 10, 4), house(HB + "|wall=f0e0c0,flip=1", 24, 10, 4), house(HA + "|wall=dce8d8,flip=1", 6, 16, 4), house(HUT + "|roof=8898b8", 23, 16, 4), house(HC + "|roof=e0876a", 10, 19, 4),
                   dict(pic=BASKET, x=10.7, y=11, w=1.7), dict(pic=TEA, x=12.7, y=11, w=1.7), dict(pic=POTS, x=19.7, y=11, w=1.7), dict(pic=COAL, x=21.7, y=11, w=1.7), dict(pic="made/crates", x=13, y=20, w=2.8),
                   *[q for pic, x, y, w, up in (("made/bunting:1", 9.4, 10, 5.4, 2.2), ("made/bunting:1", 18.6, 10, 5.4, 2.2), ("made/washing:3", 14.2, 17, 4.6, 2.1), ("made/washing:8", 9, 8, 5, 2)) for q in (hung(pic, x, y, w, up), *(dict(pic="made/pole", x=px - .2, y=y, w=polewide(pic, w, up)) for px in (x, x + w)))],
                   dict(pic="made/greyship", x=31, y=16, w=5.8, when={"not": ["glSavedCrew", "glLeftCrew"], "stage": ["g41", "g42", "g43", "g44"]}), dict(pic="made/rowboat", x=0.2, y=9, w=3.4), dict(pic="made/rowboat:3a7a8a", x=28, y=21, w=3.6), dict(pic="made/rowboat:d8a040", x=11.4, y=23, w=3.2)],
              [(x, y) for x0, y0, x1, y1 in ((15, 2, 18, 6), (5, 8, 8, 10), (24, 8, 27, 10), (6, 14, 9, 16), (23, 14, 26, 16), (10, 17, 13, 19), (11, 11, 11, 11), (13, 11, 13, 11), (20, 11, 20, 11), (22, 11, 22, 11), (13, 20, 15, 20)) for y in range(y0, y1 + 1) for x in range(x0, x1 + 1)],
              grade={"cobble": ((246, 226, 206), .6, 1.06)})
    for g, where in C.G["goals"].items():
        if g in OPEN and TW in where: where.update({ST: [23, 1], RI: [23, 32]})


def square(C):
    """The old square, once it's dry: people in it again, and somebody to say where the town goes on."""
    P, G, open_ = C.person, C.G, {"stage": OPEN}; dol = "tidewhistle-harbour"
    P("harbour", TW, 18, 13, "doldrum", "Harbourmistress Doldrum", [G["iff"]({"flag": "quest.twbells.end"},
        C.lines(dol, ["Every boat's in. I counted them twice. Then I sat down. I've never sat down before. It's lovely.", "Any time your lighthouse needs a harbour, Lee, it's got one."]),
        C.lines(dol, ["You're back! Good. We've got our great big bell again. But when that grey ship cracked the shell, the sea took three little ones off the porches.", "And there are still boats out there, Lee. They steer home by those bells. They can't hear the way.", "Go down the long walkway, south of the square, to the Stilt Rows. Ask for Bellamy Brine. He's in the market, by the notice board. He's the one with the ears."]))], when=open_)
    P("dryfeet", TW, 14, 16, "th-dryfeet", "A Tidewhistler with dry feet", ["Have you seen the Stilt Rows? South, down the long walkway. It was all under water last time you came! Now it's only UNDER us.", "Mind the gaps. The sea's still down there. It just isn't in my kitchen."], when=open_)
    P("pointer", TW, 19, 4, "th-pointer", "A man with sandy boots", ["North goes up to the Ridge. It's one long street, and it goes round and round like a snail.", "I set off for the Tip on Tuesday. I got talking."], when=open_)
    C.thing("southpost", TW, 17, 19, "A signpost", ["*THE STILT ROWS: SOUTH. Shops, soup, boats and bells."], look="th-post", when=open_)
    C.thing("northpost", TW, 22, 3, "A signpost", ["*THE RIDGE: NORTH. One street. You can't get lost. You can get dizzy."], look="th-post", when=open_)


def stilts(C):
    m = C.district(ST, "The Stilt Rows", start=(23, 1), fill="water", grade={"plank": ((206, 178, 140), .3, 1.05)}); R = m.rect
    def h(p, x, y, w, **k): R(x, y - 2, x + w - 1, y, "_"); m.house(p, x, y, w, door=door(p), **k)
    # the Long Plank down the middle; Bobbing Row along the top; Low Row along the bottom
    R(23, 0, 24, 27, "_"); R(3, 8, 43, 9, "_"); R(5, 26, 43, 27, "_"); R(0, 8, 2, 9, "b")
    # the Market Raft, and the bridges between, no two rows joined up the same way
    m.land(13, 13, 34, 21, "_", 0, 3); R(14, 17, 33, 21, "_"); R(12, 9, 12, 12, "b"); R(12, 12, 14, 12, "b"); R(14, 12, 14, 14, "b"); R(35, 18, 38, 18, "b"); R(37, 9, 37, 17, "b"); R(16, 21, 16, 26, "b"); R(32, 21, 32, 22, "b"); R(32, 22, 37, 22, "b"); R(37, 22, 37, 26, "b")
    # the crab garden, a sandy island to the west, and the bridge that goes round it
    m.land(2, 13, 9, 21, "%", 1.2, 8); R(5, 10, 5, 13, "b"); R(10, 17, 13, 17, "b"); R(6, 20, 6, 25, "b"); R(3, 17, 9, 17, "_"); m.dots("T", (3, 15), (8, 16)); m.dots("-", (4, 20), (3, 20), (8, 20), (4, 19)); m.dots("R", (8, 14), (2, 18), (7, 19))
    # the boatyard, to the east
    R(38, 13, 44, 19, "_"); R(41, 20, 41, 22, "b"); R(40, 22, 44, 22, "_")
    # back ways: a plank walk behind Bobbing Row, jetties, and an island with nothing on it (or is there?)
    R(44, 8, 44, 9, "_"); R(44, 3, 44, 7, "b"); R(32, 3, 43, 3, "b"); R(3, 4, 3, 7, "b"); R(3, 3, 9, 3, "b"); R(9, 28, 9, 31, "_"); R(19, 28, 19, 29, "b"); R(19, 30, 24, 30, "b"); R(33, 28, 33, 30, "_"); R(40, 28, 40, 29, "b"); m.land(35, 30, 45, 32, "%", 0, 3); R(38, 30, 42, 30, "%"); m.dots("T", (43, 31)); m.dots("R", (37, 31))
    # Bobbing Row
    h(HUT + "|roof=d8a070", 4, 7, 5, room="sponges"); h(HB + "|wall=cfe4e0", 10, 7, 4, knock=["*A bucket on a string comes down from the window. In it is a note: NOT IN. The bucket goes back up."]); h(HUT + "|roof=8898b8,flip=1", 16, 7, 5, room="post")
    h(HC + "|roof=e0876a", 26, 7, 4, knock=["*Somebody is teaching a parrot to say \"Good morning.\" \"SHAN'T,\" says the parrot."]); h(HUT + "|roof=9ab8a0", 32, 7, 5, knock=["*This house has a doorbell. And a windowbell, a chairbell, and a bell on the other bell."]); h(HA + "|wall=f4dcc4", 39, 7, 4, room="nets")
    # the Market Raft
    h(FISH + "|wall=dcecec", 15, 16, 5, room="chowder"); h(HUT + "|roof=c08878,flip=1", 27, 16, 5, knock=["*A swimming school. The first lesson is written on the door: DON'T BE FRIGHTENED. The second is: DON'T SWIM ALONE."])
    # the boatyard
    h(NET + "|wall=e8e0d0", 39, 16, 5, room="boats")
    # Low Row
    h(HA + "|wall=dce8d8,flip=1", 8, 25, 4, knock=["*A sign says: BEWARE OF THE CAT. Under it is another, much smaller sign, in fish bones: YES."]); h(HUT + "|roof=d0b060", 18, 25, 5, room="fiddle"); h(HB + "|wall=f0e0c0", 26, 25, 4, knock=["*\"Who is it?\" \"Lee.\" \"Lee who?\" \"Just Lee.\" \"Oh. I thought it was a joke.\""]); h(HC + "|wall=d0e0ee,roof=5a9a9a", 39, 25, 4, knock=["*The door is only as high as Lee's knee. A second door, higher up, says: HIGH TIDE."])
    h(STORE + "|hue=205", 32, 25, 3, knock=["*The ice house. In summer they pack fish in ice. The ice comes all the way from Frostmoor, and it's very glad to lie down."])
    for x, y, p in ((17, 19, BASKET), (20, 19, POTS + "|flip=1"), (27, 19, TEA), (30, 19, COAL + "|flip=1")): m.prop(p, x, y, 2.1, solid=2)
    for x, y in ((22, 8), (25, 9), (15, 21), (33, 20), (22, 27), (25, 26), (38, 26), (31, 9), (18, 27), (44, 13)): m.prop("made/lantern", x, y, 1)
    for pic, x, y, w in (("made/barrels", 14, 18, 1.8), ("made/crates", 32, 17, 2), ("made/crates", 43, 18, 2), ("made/barrels", 28, 27, 1.8), ("made/barrels", 35, 9, 1.8), ("made/crates", 14, 26, 2), ("made/crane", 38, 14, 1)): m.prop(pic, x, y, w)
    for x, y in ((8, 9), (15, 8), (28, 9), (38, 9), (24, 17), (12, 26), (31, 26)): m.prop("made/planter", x, y, 1)
    for x, y, i in ((9.6, 8.4, 3), (29.4, 5, 7), (12, 25, 10), (34.6, 25, 2), (20.6, 14, 5)): strung(m, f"made/washing:{i}", x, y, 4.6, 2)
    strung(m, "made/bunting:1", 21, 18, 5.6, 2.4); strung(m, "made/bunting:1", 21, 21, 5.6, 2.4)
    for col, x, y, w in (("c8503c", 42.6, 21.2, 3.4), ("3a7a8a", 9.2, 15.4, 3.2), ("d8a040", 6.2, 11.6, 3.2), ("7a5a9a", 26.6, 29.6, 3.4), ("3a8a5a", 45.2, 11, 2.7), ("c8503c", .2, 26, 3.2), ("3a7a8a", 41.6, 1.6, 3.4)): m.prop("made/rowboat:" + col, x, y, w, solid=0)
    m.dots("R", (47, 5), (20, 2), (2, 29), (28, 1), (45, 27), (12, 32), (7, 1))
    m.exit([(23, 0), (24, 0)], TW, 16, 20, "up"); m.exit([(0, 8), (0, 9)], RI, 2, 15, "right")

    C.room("post", "The Wet Post Office", ["kk_kk", "_____", "_tt__", "_____", "x___x"]); C.room("sponges", "The Sponge House", ["w_k_kk", "______", "_t__t_", "______", "______"]); C.room("chowder", "The Bottomless Pot", ["kk__ckk", "_______", "_ss_ss_", "_______", "______m"])
    C.room("nets", "The Knot Nursery", ["k_b_b", "_____", "_t___", "_____", "____m"]); C.room("boats", "The Boat Shed", ["xx_k_xx", "_______", "_______", "_______", "x_____x"]); C.room("fiddle", "The Fiddler's House", ["k_c_k", "_____", "b___t", "_____", "_____"])

    P = C.person
    P("limpet", ST, 19, 18, "th-limpet", "Limpet", ["Post! Mind your toes! Post!", "They call me Limpet because I never let go. A limpet holds on to its rock so tightly that a big wave can't shift it. That's me, with a letter."])
    P("tuner", ST, 26, 21, "th-tuner", "Bellamy Brine, bell-tuner", ["Hear that? DING. That's Mrs Purl's porch. And dong? That's the fish stall.", "Every porch has its bell, and every bell has its note. I can walk home with my eyes shut. I've fallen in twice. But I COULD."])
    P("eel", ST, 9, 31, "th-eel", "Marlow, who is watching the sea", [*C.news("eel", later=["I saw grey ships last night, a long way out. Every boat rings a bell when it goes by. They don't. That's how you know."], eve=["The grey ships have all gone one way. East. I counted till I ran out of fingers. Then I used my toes."], won=["Not one grey ship. I've been looking all morning. I've had to go back to just watching the sea."]), "The Moon's pulling on the sea, you know. All the time. That's most of what makes the tide.", "L:Is it pulling on us?", "A bit. Not enough to get me up in the morning."])
    P("diver", ST, 37, 12, "th-diver", "Coral, a diver", ["It's noisy down there! Shrimps snapping, fish grunting. Sound goes more than four times faster in water than in air.", "L:What do the fish say?", "Mostly: \"Who's that enormous lady?\""])
    P("netkid", ST, 11, 9, "th-netkid", "A girl with a fishing net", ["I caught a boot. Then I caught another boot. If I catch a pair of trousers I'm going to stop."], warm=True)
    P("oldgran", ST, 27, 26, "th-granny", "Granny Kelp", [*C.news("oldgran", later=["That grey ship's drill went right through our float chambers. And I'd only just washed the floor."], eve=["I've put a lamp in the window tonight. It isn't for anybody. Well. It's for everybody."], won=["I slept the whole night through. First time since the grey ship. Then a gull woke me up."]), "My front step's DRY. My FRONT step! Lovely and dry.", "I sat on it all morning. I'm going to sit on it again after dinner."])
    P("captain", ST, 42, 19, "th-captain", "Captain Nod", [*C.news("captain", later=["I'd have chased that grey ship off myself. But my boat was still in two halves."], eve=["If you're sailing against the grey ships, here's my advice. Know which end's the front."], won=["They say you won! I'd have been there. I was going very fast, the wrong way."]), "Built this boat myself. Every plank.", "L:Where's the front?", "*Captain Nod looks at the boat. He looks at it from the other end. He goes a bit pink.", "Pass me that saw."])
    P("crab", ST, 4, 18, "th-crab", "A very small crab", ["*The crab holds up both claws. It's either a fight or a hug.", "L:Which is it?", "*The crab thinks about it, and walks off sideways. They can walk forwards. They're just much quicker at sideways."], warm=True)
    P("chowder", "in:chowder", 3, 1, "th-chowder", "Ma Ladle", ["This pot's never been empty. My gran started it. I just keep adding.", "L:So some of this soup is... old?", "One spoonful, maybe. We call it the lucky spoonful."])
    P("sponge", "in:sponges", 2, 1, "th-sponge", "Tolly, sponge-sorter", ["Sponge isn't a plant. It's an animal! No eyes, no tummy, no brain. It just sits there, and lets the sea bring dinner.", "L:My brother Jude's a bit like that.", "Does he soak up water?", "L:Only if it's fizzy."])
    P("netter", "in:nets", 3, 1, "th-knots", "Little Sprat", ["I can tie eleven knots. I can untie nine.", "*Two of the chairs are tied to the bed. So is one of Little Sprat's shoes."], warm=True)
    P("boats", "in:boats", 3, 1, "th-keeper", "Joiner Tarn", ["Wood floats because it's lighter than the same amount of water. Iron ships float too. You've just got to put enough air in the middle.", "The trick's keeping the air IN and the sea OUT. That's the whole job, really."])
    P("fiddle", "in:fiddle", 3, 1, "th-fiddler", "Finn Reedy, fiddler", after(C, "quest.twpost.1.0", ["New strings! Listen! Diddle-iddle-iddle-PING!", "A tight string plays high and a loose string plays low. And a string in the POST plays nothing at all."], ["A tight string plays high and a loose string plays low. I had a lovely tune ready for Bell Night. It goes: diddle-iddle-iddle-PING.", "L:What's the ping?", "That's where the string broke."], "tidewhistle-fiddle"))
    C.shop("gl-stiltshop", "chowder", "The Bottomless Pot", "Hot from the pot, and a shelf of things that were stuck in the nets.", [["chowder", 17], ["seacrisps", 7], ["salve", 15], ["bandage", 6], ["gl-conch", 50], ["gl-pearl", 45]], "Ma Ladle sells chowder by the bucket, and whatever came up in the nets.")

    C.board("board", ST, 28, 21, ["*FOUND: one oar. LOST: one oar. We've told them both, but they aren't speaking.", "*SWIMMING LESSONS. Bring a towel. Bring a friend. Never go in without a grown-up watching.", "*Whoever put a bell on my goose: thank you. It was the only way to know. Signed, Everyone."])
    C.thing("seasign", ST, 22, 9, "A signpost", ["*NORTH: the square. SOUTH: the market, then Low Row, then more sea. WEST: Crab Garden, and the way round to the Ridge. EAST: boatyard. DOWN: wet."], look="th-post")
    T = C.thing
    T("parcels", "in:post", 4, 2, "A heap of parcels", ["*One is ticking. One is humming. One says THIS WAY UP on every side."], look="th-parcels")
    T("spongepile", "in:sponges", 5, 3, "The best sponges", ["*Lee squeezes one. It breathes out. He says sorry to it, just in case."], look="th-sponges")
    T("bigpot", "in:chowder", 0, 4, "The bottomless pot", ["*It's still bubbling. Something in there might be a carrot. It might be a very old carrot. It might be a carrot's grandad."], look="th-soup")
    T("knot", "in:nets", 4, 3, "Little Sprat's best knot", ["*It has a flag in it, and a spoon. Nobody is allowed to undo it, because nobody can."], look="th-knot")
    T("ribs", "in:boats", 4, 3, "A boat, nearly", ["*The ribs come first, then the planks go round the outside. It looks like a very big fish that somebody has finished eating."], look="th-ribs")
    T("fiddlething", "in:fiddle", 1, 3, "Finn's fiddle", after(C, "quest.twpost.1.0", ["*Four shiny new strings. It looks very pleased with itself."], ["*Three strings, and a curly bit where the fourth one used to be."]), look="th-fiddle")
    for i, (x, y, look) in enumerate(((21, 29, "th-boat"), (34, 29, "th-boat2"))): T(f"homeboat{i}", ST, x, y, "A boat, home again", ["*The rope's still wet. On the seat there's a flask, a woolly hat, and a note: HEARD THE TUNE. GONE TO BED." if i else "*A little lamp is still swinging on the front. Somebody has painted a new name on the side. It says: THANK YOU, LEE."], look=look, when={"flag": "quest.twbells.4"})
    C.hat("tw-gull", "A hat with a seagull on it (it might just be a seagull)", "Tidewhistle, behind Bobbing Row")
    C.find("gullhat", ST, 32, 3, "*At the very end of the back walk, on top of a post, is a hat with a seagull on it. Lee picks it up. The seagull looks at him. The seagull stays where it is. It comes with the hat.", "hat.tw-gull")
    C.find("backwalk", ST, 9, 3, "*Behind Bobbing Row, tied under the boards where only a fish would look, there's a net bag. Inside are coins and one very surprised prawn. Lee lets the prawn go.", 35)
    C.find("sandisle", ST, 38, 31, "*An island with nothing on it. Except a cross made of shells. Under the cross: a chest. Somebody was not very good at secrets.", 60, "th-chest", "A chest in the sand")
    C.find("underjetty", ST, 24, 30, "*Round the back of Low Row, at the end of the crooked little bridge, a jar is bobbing on a string. SEAWEED CRISPS, it says. KEEP DRY.", "seacrisps")
    C.find("yardend", ST, 44, 22, "*Behind the boatyard, in a coil of old rope: a honey salve. Rope burn is no joke.", "salve")
    C.find("jettyend", ST, 33, 30, "*Something is winking on the last plank. A pearl! A grain of something got into an oyster once, and the oyster wrapped it up, layer after layer, till it was smooth.", "gl-pearl")
    C.find("shed", "in:boats", 0, 3, "*Under the workbench, in the sawdust: twenty-two coins, and a note in Captain Nod's writing. FOR A NEW TAPE MEASURE.", 22)
    C.wild(ST, "marsh", 10, ["reef-brineback", "tide-wadeskin"], "gl-spar", at=(7, 18))


# ---- the Ridge: one street winding round the shell's own spiral ----
CX, CY, RX, RY, TURN = 24, 16.5, 22.6, 15.2, .44


def unrolled(x, y):
    """How many turns round the spiral a tile is, or None if it's in the sea."""
    dx, dy = (x - CX) / RX, (y - CY) / RY; r = math.hypot(dx, dy); t = (math.atan2(dx, dy) / (2 * math.pi)) % 1
    return t + math.floor((1 - r) / TURN - t + 1) if r < 1 else None


def ridge(C):
    m = C.district(RI, "The Ridge", start=(23, 31), fill="water", grade={"sand": ((240, 200, 184), .55, 1.03), "cobble": ((246, 226, 206), .6, 1.06), "cliff": ((248, 172, 156), 1.0, 1.5), "steps": (232, 170, 156)}); R = m.rect
    U = {(x, y): unrolled(x, y) for y in range(34) for x in range(48)}
    for (x, y), u in U.items():
        if u is not None: m.put(x, y, "c" if any((U.get((x + a, y + b)) or u) - u > .5 or u - (U.get((x + a, y + b)) or u) > .5 for a, b in ((1, 0), (0, 1), (1, 1), (-1, 1))) else "%")
    for y in range(17, 28): m.put(min(46, max(x for x in range(48) if m.g[y][x] != "-") + 1), y, "%")  # a beach at the Thin End, wide enough to pass somebody
    def street(*pts, w=1.05):
        for (ax, ay), (bx, by) in zip(pts, pts[1:]):
            n = int(max(abs(bx - ax), abs(by - ay)) * 4) + 1
            for i in range(n + 1):
                x, y = ax + (bx - ax) * i / n, ay + (by - ay) * i / n
                for yy in range(34):
                    for xx in range(48):
                        if abs(xx - x) < w and abs(yy - y) < w and m.g[yy][xx] == "%": m.put(xx, yy, ":")
    street((23.5, 31), (23.5, 28.5), (15, 28.5), (10.5, 26), (8, 22), (7.4, 17), (8, 12), (11, 8), (16, 5), (22, 3), (30, 3), (36, 5), (41, 8), (44, 13), (45, 18), w=.95)
    street((23.5, 28.5), (30, 27.4), (37, 24.5), (36, 20), (35.4, 15), (34, 11.5), (31, 10), (25, 9.4), (19, 10), (17, 13), (16.5, 18), (18, 21), (24, 21), (28, 19.5), (29, 16), (27, 13.4), (24, 12.6), w=.95)
    # stairs over the shell's ridges, for people who can't wait
    m.stairs(8, 17, 10, 17, across=True); m.stairs(25, 4, 25, 4); m.stairs(41, 12, 43, 12, across=True); m.stairs(24, 24, 24, 25)
    R(23, 31, 24, 33, "_"); R(0, 15, 5, 15, "b")
    def h(p, x, y, w, **k): m.house(p, x, y, w, door=door(p), **k)
    # the mouth of the shell, and the wide west side
    h(HA + "|wall=fbe4d8", 15, 27, 4, room="purl")
    h(HC + "|roof=e88a78", 4, 13, 3, knock=["*A shell-polisher's. \"It's a big shell,\" sighs a voice. \"I started when I was nine.\""]); h(TURFA, 3, 20, 4, knock=["*A roof of real grass, to keep the warm in. Somebody inside is mowing the ceiling. No: the roof. They're on the roof."]); h(HB + "|wall=f6e0d4", 5, 24, 3, knock=["*\"We've run out!\" shouts someone. Of what? \"Of EVERYTHING! It's marvellous! There's so much room!\""])
    # inside the first turn: up the east side
    h(COTTAGE, 31, 25, 4, room="cook"); h(HC + "|wall=fbeedd,roof=6aa8b0", 38, 21, 4, knock=["*A house full of clocks. None of them tick. \"They're sundials,\" says a sad voice. \"I didn't think it through.\""]); h(TURFB, 38, 16, 4, room="stars"); h(HB + "|wall=e4ecdc", 34, 10, 4, knock=["*Lee knocks. Something inside knocks back. Lee knocks twice. It knocks twice. This could go on all day."])
    # over the top
    h(HA + "|wall=e8e4f0,flip=1", 27, 8, 4, room="limpets"); h(LONG + "|wall=fbe8dc", 21, 8, 3, knock=["*A tailor's. In the window is a tiny coat with eight sleeves. It says: SOLD."]); h(STORE + "|hue=0", 18, 8, 3, knock=["*Round house, round walls, round roof. The table inside is square. It's all anyone here ever talks about."])
    # down the west side of the second turn
    h(COTTAGE + "|flip=1", 12, 14, 4, room="potter"); h(HUT + "|roof=d0b060,flip=1", 13, 20, 4, knock=["*\"Shh!\" says a voice. \"The baby's asleep!\" \"WAAAAH!\" says the baby. \"Well, she WAS.\""])
    # the Tip
    h(TOWER + "|wall=fbe6d8", 23, 15, 2, room="tip", wide=1.5)
    for c, spots in (("R", ((30, 13), (6, 9), (37, 24), (13, 29), (35, 13), (18, 3), (21, 24), (27, 23), (12, 9))), ("T", ((21, 23), (12, 28), (11, 12), (19, 23), (42, 18), (41, 22), (36, 8), (31, 14), (24, 7), (14, 9), (32, 28), (10, 6), (30, 2)))):
        for x, y in spots:
            if m.g[y][x] == "%": m.put(x, y, c)
    m.prop("made/rockgarden", 26, 30, 2, solid=2)
    for x, y, c in ((21, 20, "f28ab0"), (16, 30, "f2a82c"), (27, 23, "e0607c"), (12, 23, "f28ab0"), (19, 12, "b070c8")):
        if all(m.g[y][x + i] in "%:m" for i in range(2)): m.prop("made/flowerbed:" + c, x, y, 2)
    for x, y in ((22, 30), (6, 13), (10, 22), (12, 6), (38, 25), (36, 13), (22, 11), (15, 18), (27, 21), (45, 16)):
        if m.g[y][x] in "%:": m.prop("made/lantern", x, y, 1)
    for x, y in ((21, 28), (31, 26), (37, 18), (27, 9), (16, 15), (7, 15)):
        if m.g[y][x] in "%:": m.prop("made/planter", x, y, 1)
    m.prop("made/barrels", 29, 25, 1.8); m.prop("made/crates", 39, 23, 2); m.prop("made/loom", 20, 26, 2.2); m.prop("made/barrels", 15, 10, 1.8); m.prop(BASKET, 31, 9, 2, solid=2); m.prop(POTS, 13, 16, 2, solid=2); strung(m, "made/bunting:1", 21, 30, 5, 2.4); strung(m, "made/bunting:1", 33.4, 18, 4.4, 2.4); strung(m, "made/washing:4", 14.6, 11, 4, 2); strung(m, "made/washing:8", 32.4, 19, 4.6, 2)
    m.dots("c", (38, 28), (36, 29), (33, 30), (34, 30), (30, 31), (29, 24), (30, 24), (42, 19), (42, 20), (42, 21)); m.put(2, 19, "-")  # slivers nobody can stand on
    m.exit([(23, 33), (24, 33)], TW, 21, 3, "down"); m.exit([(0, 15)], ST, 2, 9, "right")

    C.room("purl", "Mrs Purl's", ["k_c_k", "_____", "b_t__", "_____", "_____"]); C.room("cook", "The Soup School", ["kk_ck", "_____", "_tt__", "_____", "x___m"]); C.room("stars", "The House with the Hole in the Roof", ["k_k_b", "_____", "__t__", "_____", "x____"])
    C.room("limpets", "The Rock Pool House", ["w_w_k", "_____", "w_t__", "_____", "w____"]); C.room("potter", "Clay's Pots", ["kk_kk", "_____", "_t___", "_____", "____x"]); C.room("tip", "The Bell Room at the Tip", ["k____", "_____", "_____", "_____"])

    P = C.person
    P("ridgekid", RI, 26, 28, "th-spinner", "A girl spinning round and round", ["This street goes round, and round, and ROUND, and then you're at the Tip.", "Then you turn round, and it goes round, and round, and I feel sick."], warm=True)
    P("wall", RI, 7, 18, "th-painter", "Isla, who paints the shell", ["A shell only grows at its open end. Bit by bit, round and round. So the tiny curl at the Tip is the oldest part.", "L:So that's the baby bit?", "That's right. Once, that was the whole house."])
    P("sleeper", RI, 34, 13, "th-sleeper", "Mr Driftwood", ["*Mr Driftwood is asleep standing up.", "L:Hello?", "*\"Low tide at four,\" says Mr Driftwood, and goes on snoring."])
    P("thinend", RI, 46, 21, "th-samphire", "Old Samphire, at the Thin End", ["You came all the way down here? Nobody comes down here! There's nothing here but me and the view.", "*They look at the view. A gull goes by. It's a very good view.", "Gulls can drink the sea, did you know? The salt drips out of their noses. I think that's why they look so cross."])
    P("tourist", RI, 20, 21, "th-tourist", "A man with a map", [*C.news("tourist", later=["I came here to get away from the grey ships. I'm sure this street was straight when I started."], eve=["Is it true all the lamps are going to one place? I'd come too. If I could find the way out."], won=["No more grey ships! I'm going home! It's... this way. Or it's that way."]), "I've been round four times. I keep meeting you.", "L:We've never met.", "Then I keep meeting somebody ELSE. That's worse."])
    P("purl", "in:purl", 3, 1, "th-purl", "Mrs Purl", ["I'm knitting my cat a jumper. He's already got a jumper. He was born in it. But it's the thought."])
    P("cook", "in:cook", 2, 1, "th-cook", "Cook Dollop", ["Lesson one: never cook with SEA water. Far too salty. Your tummy would send it straight back.", "Lesson two: always taste it. Lesson three: always leave some for other people. I'm still on lesson two."])
    P("stars", "in:stars", 3, 1, "th-stargirl", "Pia, who watches the stars", ["Everybody says, mend the roof, Pia. But then how would I see out?", "Starfish aren't fish. And they haven't got a brain, or any blood. They've just got arms, and a plan."], warm=True)
    P("limpetman", "in:limpets", 3, 1, "th-limpets", "Dr Whelk, who studies very small things", ["A barnacle stands on its head, all its life, and kicks its dinner into its mouth with its feet.", "L:I'm not allowed to do that.", "And a limpet's teeth! They're the strongest stuff any living thing has ever been found to make. It scrapes its dinner off solid rock."])
    P("potter", "in:potter", 2, 1, "th-potter", "Clay Dabber", ["Clay's just very, very fine mud. Squash it, spin it, bake it hard. A pot is mud that went to school."])
    T, G = C.thing, C.G
    T("cat", "in:purl", 4, 3, "Mr Mittens", ["*Mr Mittens is asleep on the wool. He's wearing the jumper. He opens one eye, to see if anybody has noticed. Then he shuts it."], look="th-cat", when={"flag": "quest.twpost.1.2"})
    T("souppot", "in:cook", 4, 3, "Today's soup", ["*Lee has a look. A pea looks back."], look="th-soup")
    T("telescope", "in:stars", 4, 2, "A telescope", ["*It points straight up through the hole. The light from some of those stars set off before Granny was born. It's only just got here.", "L:That's a really long way to come, just to be looked at."], look="th-telescope")
    T("pool", "in:limpets", 4, 3, "A rock pool, indoors", ["*A starfish, three snails and a shrimp. The shrimp waves. It might be waving at Charlee."], look="th-rockpool")
    T("potrow", "in:potter", 0, 4, "A shelf of pots", ["*Three good pots, and one that leans. The label on that one says: MY FAVOURITE."], look="th-pots")
    T("slide", RI, 29, 17, "The Mayor's children's secret", ["*A smooth pink groove runs down from the Tip, round the back of the houses and out of sight. Somebody has polished it. With their trousers.", G["choose"]("Slide all the way down to the Thin End?", G["opt"]("WHEEEE!", [G["sfx"]("squeal"), G["goto"](RI, 24, 9, "left"), *C.lines(None, ["*ROUND the top!"]), G["goto"](RI, 7, 14, "down"), *C.lines(None, ["*And ROUND the side! Charlee's ears stream out behind him like two flags."]), G["goto"](RI, 20, 29, "right"), *C.lines(None, ["C:Wuff-uff-uff-uff-UFF!"]), G["goto"](RI, 44, 22, "down"), *C.lines(None, ["*FLUMP. Lee has sand in his hat, his boots and one ear.", "L:AGAIN!"])]), G["opt"]("Not just now", []))], look="th-slide")
    C.thing("tipsign", RI, 25, 18, "A brass plate", ["*THE TIP. The oldest bit of the shell. It was here before the town, before the bells, and before anybody thought of soup."])
    C.board("board2", RI, 19, 30, ["*THIS WAY ROUND: the Tip. THAT WAY ROUND: the Thin End. STAIRS: for cheats and people with shopping.", "*PLEASE don't slide down the shell. Signed, the Mayor. (It's brilliant. Signed, the Mayor's children.)"])
    C.find("thinend", RI, 39, 27, "*Right down at the Thin End, where the shell runs out, a chest is wedged in a crack. It must have been there for years. There's a drawing of a dog inside, and fifty coins.", 50, "th-chest", "A chest in a crack")
    C.find("goldcurl", RI, 21, 16, "*In the very last curl of the shell there's a hollow just big enough for a hand. Lee's hand finds coins. And, a bit further in, somebody else's sandwich.", 40)
    C.find("westside", RI, 2, 18, "*Behind the grass-roofed house, a bucket. In the bucket, a smaller bucket. In that one, a cup. In the cup: twenty coins. That's a very careful person.", 20)
    C.find("ledge", RI, 22, 24, "*A dead end between the ridges. Somebody left a pot of chowder to cool, and then forgot which dead end it was.", "chowder")
    C.find("topwalk", RI, 34, 3, "*High on the outside of the shell, the wind is so strong that Charlee's ears are flying. Stuck in a crack: a honey salve.", "salve")
    C.find("pots", "in:potter", 4, 2, "*In the wonkiest pot on the floor: eighteen coins. Clay says nobody ever looks in the wonky ones. It's their loss.", 18)
    C.wild(RI, "marsh", 11, ["tide-wadeskin", "reef-brineback"], "gl-spar", at=(29, 26))


def SFX(name): return {"sfx": name}


def bells(C):
    """The Bell Room: three real bells to ring in any order. Low, then high, then middle is the tune; anything else starts it again."""
    iff, sett = C.G["iff"], C.G["sett"]; by = lambda id: next(a for a in C.actors if a["id"] == "tidewhistle-" + id); play = {"flag": "quest.twbells.3", "not": "quest.twbells.4"}
    again = [sett(**{"tw.low": False, "tw.high": False}), *C.lines(None, ["*Pretty. But that isn't how the words go. Lee waits till it's quiet, and starts again."])]
    by("belllow")["talk"] = [SFX("belllow"), *C.lines(None, ["*DOMMMM. Lee can feel it in his tummy."]), iff(play, [sett(**{"tw.low": True, "tw.high": False})], [])]
    by("bellhigh")["talk"] = [SFX("bellhigh"), *C.lines(None, ["*Tinnnng!"]), iff(play, [iff({"flag": "tw.low"}, [sett(**{"tw.high": True}), *C.lines(None, ["*Down... then up..."])], again)], [])]
    mid = by("bellmid"); won = mid["talk"]; mid["talk"] = [iff({**play, "flag": ["quest.twbells.3", "tw.low", "tw.high"]}, won, [SFX("bellmid"), *C.lines(None, ["*Donnng."]), iff(play, again, [])])]


def quests(C):
    hung = {"flag": "quest.twbells.3"}; T = C.thing
    T("hooks", "in:tip", 2, 0, "Three empty hooks", ["*Three empty hooks, labelled LOW, MIDDLE and HIGH. The wind blows through where the bells should be. It sounds a bit sad."], look="th-rack")
    for i, x, y, n in ((0, 6, 32, 1), (1, 12, 31, 2), (2, 14, 33, 2), (3, 3, 30, 2)): C.far(f"light{i}", ST, x, y, "A boat coming home", ["*Its little lamp is bobbing up and down."], look="th-lampboat2" if i % 2 else "th-lampboat", when={"flag": f"tw.boats{n}"})
    T("belllow", "in:tip", 0, 2, "The great big bell", ["*"], look="th-bell1", when=hung); T("bellhigh", "in:tip", 4, 2, "The tiny bell", ["*"], look="th-bell3", when=hung); T("bellmid", "in:tip", 2, 2, "The middle-sized bell", ["*Donnng."], look="th-bell2", when=hung)
    T("song", "in:tip", 4, 0, "Words on the wall", ["*DOWN goes the sun. UP comes the moon. And IN BETWEEN, we'll all be home soon.", "L:Down, up, in between. It isn't just a song. It's telling me which bells to ring!"], look="th-song")
    # ---- collect three bells, then work out which is which by their notes, then play the tune ----
    C.quest("twbells", "Three missing bells", "tuner", ["When the big bell went quiet, the shell was sitting low, and the sea came right over the walkways. It took three of my porch bells: a tiny one, a middle one and a great big one.", "Without them the Goodnight Tune's got three holes in it. We play it from the Tip every evening, so the boats know the way home. And some of them are still out there, going round and round in the dark.", "I'd look myself. But I've only got ears for it, not legs."],
        [dict(todo="Find three bells. One is jingling in the Crab Garden, the sandy island west of the market. Joiner Tarn has seen one, in the boat shed east of the market. So has Clay the potter, up on the Ridge. He's in the grey stone house with the pot stall outside.", parts=[
            dict(at=(ST, 6, 15), look="th-octopus", name="Something jingling", talk=["*Jingle. Jingle. In a rock pool the tide left behind sits an octopus. She's got the TINY bell, and she's holding on to it with three of her arms.", "L:She's not being naughty. She's playing."],
                 ask=("How does Lee get the bell back?", "Give her a puzzle she'll like more", ["Pull harder than she does", "Shout until she lets go"], ["*Lee finds a jar with a lid, pops a mussel inside, and screws it shut. He lowers it into the pool.", "*One arm lets go of the bell. Then another. Soon all eight arms are busy. Twist. Twist. POP!", "L:Octopuses love a puzzle. They really can open jars! She did that quicker than Daddy.", "*The bell is lying on the sand. The octopus is wearing the lid."], "*The octopus goes red. Then she goes spotty, and holds on tighter. She's got eight arms, and Lee has only got two. What would make her WANT to let go?")),
            dict(who="boats", talk=["Middle-sized bell? Ah. Um. Yes. I've been wearing it.", "*He lifts his hat. There's a bell under it.", "Things fall on you in a boatyard. It works a treat. But every time I nod, everybody thinks it's dinner time. Go on, take it."]),
            dict(who="potter", talk=["The great BIG bell? I found it in my garden, upside down. I planted a cabbage in it. He's called Gerald.", "*Clay lifts Gerald out, very gently, and pops him in a pot.", "There. Gerald needed more room for his roots anyway."])]),
         dict(todo="Carry the three bells up the Ridge to the Tip. It's the clock tower, right in the middle. Just keep going round!", who="hooks", talk=["*Three empty hooks, with three labels: LOW, MIDDLE and HIGH.", "*Lee taps the tiny bell. Tinnng! It shakes so fast it's nearly a squeak. He taps the great big one. Dommmm. It shakes slowly, and he can feel it in his tummy."],
              ask=("Which bell goes on the hook marked LOW?", "The great big one", ["The tiny one", "The middle one"], ["L:Big things shake slowly, and that makes a low note. Little things shake fast, and that makes a high one.", "*He ties them on, with ropes long enough to reach. Big one on LOW. Middle one on MIDDLE. Tiny one on HIGH."], "*Lee hangs it up and gives it a tap. That's not low! He takes it down again and listens to the others.")),
         dict(todo="Ring the Goodnight Tune on the three bells in the Bell Room. The words on the wall say which bell comes when.", who="bellmid", talk=[SFX("bellmid"), "*Donnng.", "*DOWN goes the sun. UP comes the moon. And in between...", SFX("porchbells"), "*It rolls down the Ridge and over the rooftops. A porch bell answers. Then another. Then all of them, all the way down to the sea.", C.G["goto"](ST, 9, 30, "down"), "*Out at the end of the jetty, Lee holds his breath. It's very quiet. Then...", C.G["sett"](**{"tw.boats1": True}), "*A light! One little boat turns round and starts for home.", C.G["sett"](**{"tw.boats2": True}), SFX("porchbells"), "*Then another. And another! Somebody out there is singing the words.", "L:Somebody should have kept it playing for them. Well. Somebody is now.", C.G["sett"](**{"tw.boats1": False, "tw.boats2": False})])],
        ["*Bellamy isn't saying anything. He's just listening, with his eyes shut and a great big smile.", "There. No holes in it. Did you see the boats? Every one of them turned round.", C.G["iff"]({"stage": "g110"}, C.lines("tidewhistle-tuner", ["And listen. Any time you need a boat, or fifty, ring something. I hear everything."]), C.lines("tidewhistle-tuner", ["And listen. If that lamp of yours is ever lit for help, I'll hear about it. I hear everything. And I'll bring every boat that came home tonight."])), {"set": {"tidewhistle.done": True}}, "This is my first tuning fork. One tap, and it always tells you the truth. You've got the ears for it, lad."], [65, "gl-tuner"],
        ["Every evening I think: that's Lee's tune. Then I think: mind the edge, Bellamy."], yes="I'll find them")

    bells(C)

    # ---- parcels with no labels: work out whose is whose, from what people say; Limpet joins ----
    C.recruit("limpet", "Limpet", "Post Runner", "back", ["r.dash", "r.patch"], "scout", "th-limpet", ("skirmisher", ["finesse"], ["might"]))
    C.quest("twpost", "The soggy post", "limpet", ["Disaster! A wave got in my bag, and all the labels have washed off! Three parcels, and I don't know whose is whose!", "One's LONG and THIN, and it goes PING. One's SQUARE and HEAVY, and it smells of onions. And one's ROUND and SOFT, and... I think it's snoring.", "I've never lost a letter. Not one! Will you help? Just listen to what people need. Then work it out."],
        [dict(todo="Three parcels, three people. Finn Reedy the fiddler lives south of the market, under the yellow roof. Mrs Purl and Cook Dollop live on the Ridge, at the way in from the old square: she's on the left, and the Cook's on the right.", parts=[
            dict(who="fiddle", talk=["Post? For me? Oh, I do hope it's come. I can't play a note without it. Diddle-iddle-iddle-nothing."],
                 ask=("Which parcel is for Finn Reedy?", "The long thin one that goes PING", ["The square one that smells of onions", "The round one that's snoring"], ["Fiddle strings! Diddle-iddle-iddle-PING! And this time it's MEANT to go ping!"], "*Finn holds it up to his ear. He shakes his head. \"I don't think I can play this, lad.\"")),
            dict(who="cook", talk=["Taste this. Go on. What does it taste of?", "L:...Hot water.", "HOT WATER! Because I'm waiting for the most important bit! Twenty hungry pupils, and nothing to make them cry!"],
                 ask=("Which parcel is for Cook Dollop?", "The square one that smells of onions", ["The long thin one that goes PING", "The round one that's snoring"], ["ONIONS! Beautiful onions! When you cut one, it lets off a gas that stings your eyes. It's the only vegetable that fights back!", "*Twenty pupils start to sniff. They've never been so happy."], "Hmm. You can't put THAT in soup. Well, you can. Once.")),
            dict(who="purl", talk=["I can't stop now, dear. My Mr Mittens has gone missing. He was asleep in my wool basket. Then I wrapped up the basket to post to my sister. Then I couldn't find him ANYWHERE."],
                 ask=("Which parcel is for Mrs Purl?", "The round one that's snoring", ["The long thin one that goes PING", "The square one that smells of onions"], ["*Mrs Purl opens the paper. Inside is a ball of wool. Inside the wool is a big ginger cat. He opens one eye.", "MR MITTENS! You've been in the POST!", "*Mr Mittens yawns. He'd been to the post office and back. He gives it four stars."], "That's very kind, dear, but it isn't what I'm missing. What I'm missing is warm, and furry, and eats a lot."))]),
         dict(todo="One more thing fell out of the bag. Take it to the Wet Post Office, the blue roof north of the market, and dry out the label.", at=("in:post", 2, 1), look="glint", name="The last parcel", talk=["*Lee holds the last parcel near the lamp. Slowly, the ink comes back.", "*TO THE ONE WHO CARRIES EVERYBODY'S POST, AND NEVER GETS ANY.", "*On the back, there are names. Granny Kelp. Bellamy. Ma Ladle. Little Sprat. It's nearly the whole town."],
              ask=("Who is it for?", "Limpet!", ["Mrs Purl's cat", "The seagull"], ["L:It's for LIMPET! She's been carrying her own present round all day, and she never knew!", "C:Wuff!"], "*Lee reads it again. Who carries everybody's post? Not that one. Though he did come in the post."))],
        ["All delivered? ALL of them? Oh, thank goodness. That's everybody.", "L:Nearly everybody. This one's for you.", "*Limpet looks at the label for a long time. For once, she isn't in a hurry.", "For me? I've never... Nobody's ever... Hang on. I've got something in my eye. It's the onions.", "*It's a pair of bright red waterproof boots. They fit perfectly. Everybody in town had measured her footprints.", "I've got something for you, too. It's my spare badge. The post gets through, Lee. It got through because of you."], [70, "gl-postbadge"],
        ["Dry feet! DRY FEET! I've been in six puddles just to check."], yes="I'll help", recruit="limpet",
        join="Do you know how many people write to a lighthouse? And who's bringing it to you? A GULL? No, no, no. You need a proper post runner. I'm coming. I've got the boots for it.", join_later=["If you ever live somewhere with a letterbox, tell me. I'll run your post to the end of the world and back. In these boots, twice."])
