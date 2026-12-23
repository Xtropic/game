"""God Lee: rooms behind the town doors (Mathew 2026-12-13: "We should be able to enter more buildings in towns").

Each house in ROOMS gets its own small map, gl-in-<id>, in its region's style (floor, walls and furniture follow the
region; the interim painted ground comes from tools/godlee/collage.py until the painting thread paints it). Its door
in the town takes Lee in, and the exit at the bottom of the room brings him back out under the door. Every room has
someone or something to talk to, and some have a small find (once). Called from part1.py with its globals, like the
parts. Facts must be true. Nothing here hints at what comes later in the story.

Rooms are drawn as letters (walls added round them, the exit in the middle of the bottom wall):
  _ floor   t table   k shelf   b bed   x crate   m plant   c hearth   y hay   w water butt   s stall/counter
"""
import json, os

OUT = os.path.join(os.path.dirname(__file__), "../../data/maps")


class Grid:
    def __init__(self, w, h, fill): self.w, self.h, self.g = w, h, [[fill] * w for _ in range(h)]
    def put(self, x, y, c): assert 0 <= x < self.w and 0 <= y < self.h, (x, y); self.g[y][x] = c
    def rect(self, x0, y0, x1, y1, c):
        for y in range(y0, y1 + 1):
            for x in range(x0, x1 + 1): self.put(x, y, c)


def save(id, name, music, legend, g, spawn, rest=False):
    rows = ["".join(r) for r in g.g]
    for r in rows:
        for ch in r: assert ch in legend, (id, ch)
    m = {"id": id, "name": name, "music": music, **({"rest": True} if rest else {}), "legend": legend, "rows": rows,
         "entities": [{"id": "start", "kind": "spawn", "x": spawn[0], "y": spawn[1]}]}
    with open(os.path.join(OUT, id + ".json"), "w") as f:
        json.dump(m, f, indent=1); f.write("\n")

OUT_LEGEND = {"#": "iwall", "_": "plank", "t": "table", "k": "shelf", "b": "bed", "x": "crate", "m": "flowers",
              "c": "campfire", "y": "hay", "w": "well", "s": "stall", "e": "exit"}
FLOOR = {"puddle": "plank", "cloud": "plank", "tide": "plank", "frost": "plank", "reef": "plank",
         "clang": "cobble", "grey": "plank", "ember": "plank", "sun": "cobble"}


def room(id, name, region, plan, rest=False):
    """Writes data/maps/gl-in-<id>.json from a plan (rows without the outer walls). Returns (map id, exit x, height)."""
    w, h = len(plan[0]) + 2, len(plan) + 2
    g = Grid(w, h, "_")
    g.rect(0, 0, w - 1, 0, "#"); g.rect(0, h - 1, w - 1, h - 1, "#"); g.rect(0, 0, 0, h - 1, "#"); g.rect(w - 1, 0, w - 1, h - 1, "#")
    for y, r in enumerate(plan):
        assert len(r) == w - 2, (id, r)
        for x, c in enumerate(r):
            g.put(x + 1, y + 1, c)
    ex = w // 2
    g.put(ex, h - 1, "e")
    assert g.g[h - 2][ex] == "_", (id, "the tile inside the exit must be floor")
    legend = dict(OUT_LEGEND, _=FLOOR[region])
    mid = "gl-in-" + id
    save(mid, name, "home", legend, g, (ex, h - 2), rest=rest)
    return mid, ex, h


def add(G):
    say, n, run, goto, sett, toast, iff, opt, choose = (G[k] for k in ("say", "n", "run", "goto", "sett", "toast", "iff", "opt", "choose"))
    actor, mood = G["actor"], G["mood"]
    S, actors, steps, cast = (G[k] for k in ("S", "actors", "steps", "cast"))
    LEE = G["LEE"]

    def find(flag, item, what):
        """A small find, once: a line, then the item."""
        return iff({"not": flag}, [n(what), sett(**{flag: True}), {"add": {"have." + item: 1}}, toast("Found: a honey salve" if item == "salve" else "Found: " + item)],
                   [n("Nothing else here.")])

    cast.update({"hbaker": "Mrs Crumb the baker", "clerk": "The mayor's clerk", "neighbour": "Mrs Gully", "netter": "Bet the net-mender", "monger": "Bryn the fishmonger", "millwife": "Mrs Dunn", "monk2": "Brother Tenzin",
                 "weaver": "Deki the weaver", "herdgirl": "Yangchen, Dorji's daughter", "teamaker": "Old Karma", "pressman": "Cider Joe",
                 "apprentice": "Kai's apprentice", "seedkeeper": "Roya's seed-keeper, Shirin",
                 "turfer": "Granny Sigrun", "bakerem": "Hrafn the baker", "stilt": "A stilt-house fisher",
                 "netmaker": "The net-maker", "brass": "Parveen the brass-maker", "windman": "Old Kaveh", "rope": "Haldis's cousin Ivar",
                 "smelter": "A foundry hand", "sneezer": "A sneezing neighbour", "luteplayer": "The lute player"})

    BAKER_IN = {"stage": ["g%d" % i for i in range(0, 120) if i not in (1, 2, 3, 8, 9)]}
    PB, HB, BS = "gl-puddlebrook", "gl-harbour", "gl-brookside"
    CS, TE, KM, OR, GV = "gl-cloudspire", "gl-terraces", "gl-kitemeadow", "gl-orchard", "gl-greyvillage"
    LW, MG, EM, SM, GD, TW, SR = "gl-lowerworks", "gl-mangroves", "gl-emberglen", "gl-sunmarch", "gl-garden", "gl-tidewhistle", "gl-skyreef"

    # (town, door, id, name, region, plan, [(actor id, x, y, look, talk, when, name)])  coordinates are inside the room
    ROOMS = []

    # ======================================================== Puddlebrook
    S["inHomeCot"] = [n("Loughlan's cot. There is a baby-sized dent in the middle, surrounded by a ring of other people's woolly hats, like a nest."),
                      say(LEE, "He's built a hat fortress.")]
    S["inHomeChair"] = [n("Daddy's armchair. It has a Daddy-shaped dip and a faint smell of cheese and onion crisps."),
                        n("Lee sits in it for a second. The cushion lets out a long, rude noise."), say(LEE, "...That was the CHAIR.")]
    S["inHomeWall"] = [n("Jude has drawn on the wall in crayon. It is a map. There is a big red X on the biscuit tin."),
                       say(LEE, "He's even put in a compass rose. North is pointing at the biscuits too.")]
    S["inHomeDesk"] = [n("Orla's desk: piles of papers with very small writing, a red pen, and a mug that says SMALL PRINT, BIG TROUBLE."),
                       find("in.homeSalve", "salve", "In the drawer, next to the plasters, there's a honey salve. Orla always keeps a spare.")]
    S["inHomeJude"] = [say("jude", "Behold, my map! X marks the biscuits. Not a word to Daddy."),
                       n("Jude puts a crayony finger to his lips, very loudly.")]
    S["inHomeBed"] = [n("Lee's bed, his own pillow, and Charlee's blanket on the end."),
                      n("Coming home always makes everyone feel better. Charlee has already claimed the pillow.")]
    ROOMS.append((PB, (7, 5), "home", "Lee's house", "puddle", [
        "k__t_____",
        "______m__",
        "b________",
        "__x____t_",
        "_________",
        "_________"],
        [("in-home-cot", 3, 2, "glint", run("inHomeCot"), None, "Loughlan's cot"),
         ("in-home-chair", 7, 4, "glint", run("inHomeChair"), None, "Daddy's armchair"),
         ("in-home-wall", 2, 0, "glint", run("inHomeWall"), None, "Jude's wall"),
         ("in-home-desk", 8, 3, "glint", run("inHomeDesk"), None, "Orla's desk"),
         ("in-home-bed", 1, 3, "glint", run("inHomeBed"), None, "Lee's bed"),
         ("in-home-jude", 5, 3, "jude", run("inHomeJude"), {"stage": ["g1", "g8", "g9"]}, "Jude")]))

    S["inBakery"] = [mood("funny"), say("hbaker", "Mind the flour, love, it gets everywhere. I found some in my ear last Tuesday."),
                     say("hbaker", "Bread rises because the yeast is alive. It eats the sugar and breathes out bubbles of gas, and the dough traps them."),
                     say(LEE, "So bread is basically full of yeast burps."),
                     say("hbaker", "Don't put that on the sign."),
                     find("in.bakerySalve", "salve", "She slips Lee a little pot with the loaf. \"Honey salve. For scrapes. And Charlee's nose.\"")]
    ROOMS.append((PB, (20, 5), "bakery", "The bakery", "puddle", [
        "kkk_____c",
        "________x",
        "_ss___ss_",
        "_________",
        "m_______m"],
        [("in-baker", 5, 2, "baker", run("inBakery"), BAKER_IN, "Mrs Crumb")]))

    S["inMayorHouse"] = [say("clerk", "The mayor is out announcing things. I stay here and write down what he announced, in case anybody asks."),
                         say("clerk", "Nobody has ever asked."),
                         n("A whole shelf is labelled ANNOUNCEMENTS. One folder just says: WEATHER (NICE)."),]
    ROOMS.append((PB, (26, 5), "mayor", "The mayor's house", "puddle", [
        "kkkkk_k",
        "_______",
        "__tt___",
        "_______",
        "m_____m"],
        [("in-clerk", 4, 3, "fisher", run("inMayorHouse"), None, "The mayor's clerk")]))

    S["inGully"] = [say("neighbour", "Oh, it's you! Come in, wipe your paws. Not you, Lee. Charlee."),
                    say("neighbour", "I've been watching the starlings. Hundreds of them, turning all at once like smoke. Each bird only copies the seven or so birds nearest it, and yet the whole cloud moves together."),
                    say(LEE, "No leader at all?"),
                    say("neighbour", "Not one. Like this village on a market day.")]
    ROOMS.append((PB, (5, 13), "gully", "Mrs Gully's cottage", "puddle", [
        "k__m___",
        "_______",
        "b___t__",
        "_______"],
        [("in-gully", 4, 1, "hettymum", run("inGully"), None, "Mrs Gully")]))

    S["inPottleHome"] = [n("Mr Pottle's house is very tidy. Every wellington boot he has ever fished out of the sea stands in pairs along the wall."),
                         n("There are forty-one pairs, all polished."),
                         say(LEE, "His house is cleaner than the sea is.")]
    S["inPottleKettle"] = [n("A kettle, two mugs, and a note pinned above them in tiny careful writing: \"Hmm.\""),
                           say(LEE, "Even his notes are quiet.")]
    ROOMS.append((PB, (26, 13), "pottle", "Mr Pottle's house", "puddle", [
        "xxxxxx_",
        "_______",
        "_t___b_",
        "_______"],
        [("in-pottle-boots", 3, 2, "glint", run("inPottleHome"), None, "The boots"),
         ("in-pottle-kettle", 1, 2, "glint", run("inPottleKettle"), None, "The kettle")]))

    # ======================================================== the Harbour
    S["inSaltHut"] = [n("Old Salt's hut. He's out on the quay, but the door's always open. A sign says: COME IN. MIND THE CAT. (THERE IS NO CAT.)"),
                      n("A ship in a bottle sits on the shelf. Lee peers at it. There is a tiny Old Salt on the deck, waving."),
                      n("Beside it, a jar of sea salt, labelled in big letters: FROM THE ROCKS, BY THE RIVERS, LEFT BY THE SUN."),
                      say(LEE, "That's right, actually. Rivers wash salt out of rocks into the sea, and when the sun dries the water off, the salt stays.")]
    ROOMS.append((HB, (4, 4), "salt", "Old Salt's hut", "puddle", [
        "k_____",
        "______",
        "b__t__",
        "______"],
        [("in-salt", 1, 1, "glint", run("inSaltHut"), None, "The ship in a bottle")]))

    S["inNetLoft"] = [say("netter", "A net's just holes tied together with string. The trick is the knots."),
                      say("netter", "A sheet bend joins two ropes, even when one's thicker than the other. Sailors have tied it for hundreds of years."),
                      n("She shows Lee. He gets it on the third go. Charlee gets tangled in the practice net and lies down in it, defeated.")]
    ROOMS.append((HB, (10, 4), "netloft", "The net loft", "puddle", [
        "yy____",
        "______",
        "_t__xx",
        "______"],
        [("in-netter", 3, 1, "tidewhistler1", run("inNetLoft"), None, "Bet the net-mender")]))

    S["inFishMarket"] = [say("monger", "Fresh this morning! Mackerel, crab, and a lobster called Derek who is NOT for sale. He's the manager."),
                         say("monger", "Lobsters aren't red till they're cooked, you know. Alive, they're dark blue-green, so they hide on the sea floor."),
                         n("Derek waves a claw at Charlee. Charlee hides behind Lee.")]
    ROOMS.append((HB, (25, 4), "fishmarket", "The fish market", "puddle", [
        "sssssss",
        "_______",
        "x_____x",
        "_w___w_"],
        [("in-monger", 4, 2, "tidewhistler2", run("inFishMarket"), None, "Bryn the fishmonger")]))

    # ======================================================== Brookside
    S["inMill"] = [say("millwife", "No candles in here, love. Flour dust floating in the air can catch fire all at once from one spark."),
                   say("millwife", "So we sweep every day and keep the lamps outside. My husband says I'm fussy. The mill's still standing, isn't it?"),
                   n("Everything in the mill is very gently shaking. So is Mrs Dunn. So, after a minute, is Lee.")]
    ROOMS.append((BS, (20, 5), "mill", "The water mill", "puddle", [
        "yy__xx",
        "______",
        "__tt__",
        "______"],
        [("in-miller", 2, 3, "th-painter", run("inMill"), None, "Mrs Dunn")]))

    S["inGrandadsTV"] = [n("Grandad's golf trophies, lined up on the mantelpiece. Every single one says RUNNER-UP."),
                         say(LEE, "He told me he won all of these.")]
    S["inGrannyTin"] = [n("Granny's biscuit tin. Inside: no biscuits, just buttons, string, and three spare reading glasses."),
                        find("in.grannySalve", "salve", "Under the buttons is a honey salve with a label in Granny's writing: FOR LEE'S KNEES.")]
    ROOMS.append((BS, (8, 6), "grans", "Grandad and Granny's cottage", "puddle", [
        "kkk_m__",
        "_______",
        "b__t___",
        "_______"],
        [("in-trophies", 2, 2, "glint", run("inGrandadsTV"), None, "The mantelpiece"),
         ("in-granny-tin", 5, 3, "glint", run("inGrannyTin"), None, "Granny's biscuit tin")]))

    # ======================================================== Cloudspire, the Terraces, the Kite Meadow
    S["inWeaver"] = [say("weaver", "Every pattern on this cloth means something. This one is a mountain. This one is a cloud. This one is me getting bored and doing a zigzag."),
                     say("weaver", "The red comes from madder root, and the yellow from a plant that grows by the river. We boil them with the wool."),
                     n("Charlee sits on the loom. He is now part of the pattern.")]
    ROOMS.append((CS, (21, 16), "weaver", "The weaver's house", "cloud", [
        "k__x__",
        "______",
        "_tt___",
        "______"],
        [("in-weaver", 4, 2, "wren", run("inWeaver"), None, "Deki the weaver")]))

    S["inMonkHouse"] = [mood("funny"), say("monk2", "Come in. We are sitting very still. You may join us, if you can."),
                        n("Lee sits very still. Charlee sits very still. A fly lands on Charlee's nose."),
                        n("Charlee lasts four seconds."),
                        say("monk2", "Not bad. My first time, I lasted three.")]
    ROOMS.append((CS, (11, 17), "monk", "The meditation house", "cloud", [
        "m____m",
        "______",
        "______",
        "m____m"],
        [("in-monk", 3, 1, "rc-tenzin", run("inMonkHouse"), None, "Brother Tenzin")]))

    S["inTeaHouse"] = [say("teamaker", "Green tea, black tea, all real tea comes from the same bush. The difference is what you do to the leaves after you pick them."),
                       say("teamaker", "Black tea leaves are left to darken in the air first. Green ones are heated quickly so they stay green."),
                       say(LEE, "Like a cut apple going brown?"),
                       say("teamaker", "Exactly like that. Clever boy. Have a cup.")]
    ROOMS.append((TE, (13, 8), "teafactory", "The tea drying house", "cloud", [
        "yyy_yyy",
        "_______",
        "__ttt__",
        "_______"],
        [("in-teamaker", 3, 1, "tidewhistler2", run("inTeaHouse"), None, "Old Karma")]))

    S["inHerderHut"] = [say("herdgirl", "Yak hair keeps out the wind better than anything. We spin it, weave it, make tents out of it."),
                        say("herdgirl", "Yaks live high up where the air is thin. They have big lungs and big hearts, so they get enough air."),
                        n("A yak puts its head through the window. It is enormous. It looks at Lee's cap with great interest.")]
    ROOMS.append((KM, (26, 13), "herder", "The herder's stone hut", "cloud", [
        "yy__c",
        "_____",
        "b__x_",
        "_____"],
        [("in-herder", 2, 2, "rc-yangchen", run("inHerderHut"), None, "Yangchen")]))

    # ======================================================== Greyford and the Orchard
    S["inCiderBarn"] = [say("pressman", "Apples in the top, squash 'em flat, juice out the bottom. Simple."),
                        say("pressman", "You can't grow a Bramley from a Bramley pip, you know. Plant a pip and you get a brand new kind of apple. All the Bramleys in the world were grafted from one tree."),
                        say(LEE, "So every Bramley is a bit of the same tree?"),
                        say("pressman", "That's it. Planted by a girl in her garden, over two hundred years ago.")]
    ROOMS.append((OR, (22, 3), "ciderbarn", "The cider barn", "puddle", [
        "xxx__yy",
        "_______",
        "__tt___",
        "_______"],
        [("in-pressman", 5, 3, "fisher", run("inCiderBarn"), None, "Cider Joe")]))

    def grey(colour, grey_line):
        return iff({"flag": "glNeedle"}, colour, [n(grey_line)])
    S["inGrey1"] = [grey([say("greyfolk", "The colour's back in everything! I keep staring at my own socks. They're GREEN."),
                          say("greyfolk", "Do you know, I'd forgotten green was a colour.")],
                         "Everything in here is grey: the curtains, the cups, the cat. A woman sits at the table, not moving.")]
    S["inGrey2"] = [grey([say("greyfolk", "I'm making soup. I put in carrots just to look at them. Orange! Brilliant!")],
                         "A man stands by a cold stove, holding a carrot. It's grey too.")]
    S["inGrey3"] = [mood("tender"), grey([say("greyfolk", "The baby laughed this morning. First time in weeks. We all cried."),
                          find("in.greySalve", "salve", "\"Here. For whoever fixed it. It's only a salve, but it's my best one.\"")],
                         "A cradle rocks very slowly by itself. The room is quiet and grey.")]
    S["inGrey4"] = [grey([say("greyfolk", "Look, a rainbow in the window glass! Light gets split up when it bends through the edge. Isn't it lovely?")],
                         "Two children sit on the floor with a pile of grey crayons, not drawing.")]
    for i, door in enumerate([(6, 4), (18, 4), (6, 12), (18, 12)], 1):
        ROOMS.append((GV, door, "grey%d" % i, "A Greyford house", "grey", [
            "k_____",
            "______",
            "b__t__",
            "______"][:4],
            [("in-grey%d" % i, 2, 2, "kid" if i == 4 else ("baker" if i % 2 else "fisher"), run("inGrey%d" % i), None, "A villager")]))

    # ======================================================== Clanghammer's Lower Works
    S["inFoundry"] = [say("smelter", "Iron melts at about one thousand five hundred degrees. That's even hotter than lava."),
                      say("smelter", "Pour it into a sand mould and it sets in the shape you made. That's casting."),
                      n("A row of little cast-iron isopods sits on the shelf, made from the scraps. Lee picks one up. It is the best thing he has ever seen.")]
    S["inWorkshop"] = [say("riveter", "A rivet goes in red hot. As it cools, it shrinks, and pulls the two plates together tighter than you could ever squeeze them."),
                       say(LEE, "Things get smaller when they cool down. That's why bridges have gaps in them."),
                       say("riveter", "Ha! You'll be on the night shift before you know it.")]
    ROOMS.append((LW, (22, 5), "foundry", "The little foundry", "clang", [
        "c_c_kk",
        "______",
        "xx__t_",
        "______"],
        [("in-smelter", 3, 2, "riveter", run("inFoundry"), None, "A foundry hand")]))
    ROOMS.append((LW, (6, 8), "workshop", "The rivet workshop", "clang", [
        "kk__xx",
        "______",
        "_tt___",
        "______"],
        [("in-riveter", 4, 3, "riveter", run("inWorkshop"), None, "A riveter")]))

    # ======================================================== the Mangroves and Tidewhistle
    S["inReefHut"] = [say("apprentice", "Coral looks like rock, but it's alive. Each bump is a tiny animal, a polyp, building itself a stony cup."),
                      say("apprentice", "Millions of them, over thousands of years, make a reef. The biggest one in the world can be seen from space."),
                      n("A jar on the table holds a hermit crab in a shell that is clearly a thimble.")]
    ROOMS.append((MG, (28, 9), "reefhut", "The reef keeper's hut", "tide", [
        "k__w_",
        "_____",
        "_t__b",
        "_____"],
        [("in-keeper", 2, 2, "kid", run("inReefHut"), None, "Kai's apprentice")]))

    S["inStilt1"] = [say("stilt", "The tide comes right up under the floor twice a day. You get used to the sloshing."),
                     say("stilt", "Our houses are on stilts so the water goes under, not in. Mostly."),
                     n("A pair of socks drips from a bell above the door. Every drip makes it ring, very quietly.")]
    S["inStilt2"] = [say("stilt", "BAIL! BAIL! Oh, hello. Sorry. A wave came in the window."),
                     say("stilt", "Water always finds the lowest place it can get to. It's our house, mostly."),
                     n("Lee helps bail. Charlee helps by drinking some of it.")]
    S["inNetMaker"] = [say("netmaker", "Every net in Tidewhistle comes from this room. Mind the hooks."),
                       say("netmaker", "We tie a bell to the end of each one. When a fish swims in, the net tugs and the bell rings."),
                       find("in.netSalve", "salve", "\"Here, take this. Salve for rope burns. Handy if you ever try net-making.\"")]
    ROOMS.append((TW, (6, 10), "stilt1", "A stilt house", "tide", [
        "k____",
        "_____",
        "b_t__",
        "_____"],
        [("in-stilt1", 3, 1, "tidewhistler1", run("inStilt1"), None, "A stilt-house fisher")]))
    ROOMS.append((TW, (25, 10), "stilt2", "A stilt house", "tide", [
        "w___w",
        "_____",
        "__t_b",
        "_____"],
        [("in-stilt2", 2, 1, "tidewhistler2", run("inStilt2"), None, "A stilt-house fisher")]))
    ROOMS.append((TW, (24, 16), "netmaker", "The net-maker's house", "tide", [
        "yyy_yy",
        "______",
        "_tt___",
        "______"],
        [("in-netmaker", 4, 2, "tidewhistler1", run("inNetMaker"), None, "The net-maker")]))

    # ======================================================== Emberglen
    S["inTurfKnit"] = [say("turfer", "Turf walls, see? Blocks of grass and earth, stacked up thick. They keep the cold out better than stone."),
                       say("turfer", "And the floor's warm because the hot spring water runs under it in a pipe. No fire needed."),
                       n("She holds up her knitting: a jumper with a volcano on the front. The volcano has a face. It looks pleased.")]
    S["inHotBread"] = [say("bakerem", "Rye bread, baked in the hot ground. Bury the pot by the spring, dig it up tomorrow. A whole day, slowly."),
                       say("bakerem", "The ground does the work. Heat from deep in the Earth, coming up for free."),
                       find("in.rySalve", "salve", "He wraps a warm loaf and a little pot together. \"Honey salve. For burnt fingers. Ask me how I know.\"")]
    S["inSneeze"] = [say("sneezer", "ACHOO! Ash. It gets up your nose. Excuse me. ACHOO!"),
                     say("sneezer", "Volcanic ash isn't soft like fire ash. It's tiny bits of rock and glass, so we wear cloths over our faces when it falls."),
                     n("Charlee sneezes in sympathy. Then can't stop.")]
    S["inWarmTurf"] = [n("A turf house, warm as toast. Three cats are asleep on the warmest bit of floor, in a perfect row."),
                       say(LEE, "They've found the hot pipe. Cats are better at physics than people.")]
    for (door, rid, script, look) in [((4, 9), "turf1", "inTurfKnit", "grimma"), ((24, 8), "hotbread", "inHotBread", "kid"),
                                      ((26, 15), "turf2", "inSneeze", "tansy"), ((5, 15), "turf3", "inWarmTurf", "glint")]:
        nm = {"hotbread": "The hot-bread bakery"}.get(rid, "A turf house")
        who = {"inTurfKnit": "Granny Sigrun", "inHotBread": "Hrafn the baker", "inSneeze": "A sneezing neighbour", "inWarmTurf": "The warm floor"}[script]
        ROOMS.append((EM, door, rid, nm, "ember", [
            "k___c",
            "_____",
            "b_t__",
            "_____"],
            [("in-" + rid, 3, 2, "baker" if look in ("grimma", "tansy") else look, run(script), None, who)]))

    # ======================================================== Sunmarch and the Garden
    S["inWindTower"] = [say("windman", "Come in out of the sun. Feel how cool it is? These mud-brick walls are as thick as my arm is long."),
                        say("windman", "Thick walls soak up the day's heat slowly, then give it back at night. Cool all day, warm after dark."),
                        say(LEE, "So the walls are a giant heat sponge."),
                        say("windman", "A slow one. Like me.")]
    S["inBlueDoor"] = [n("Someone is playing a long-necked lute. Lee sits and listens. Charlee howls along, badly."),
                       say("luteplayer", "The strings make the sound, but the round wooden belly makes it loud. It wobbles with the strings and pushes far more air.")]
    S["inBrass"] = [say("brass", "Brass is copper and zinc, melted together. Copper alone is pink. Add zinc and it turns gold."),
                    say("brass", "Then I punch star-shaped holes, put a candle inside, and the whole room fills with stars."),
                    n("She lights one. The walls fill with stars. Charlee tries to catch one for some time.")]
    S["inGardenHouse"] = [say("seedkeeper", "This is where I keep my seeds. Each one is a whole plant, packed small, waiting for water."),
                          say("seedkeeper", "Some seeds can wait hundreds of years and still grow. Someone grew a date palm from a two-thousand-year-old seed."),
                          find("in.gardenSalve", "salve", "\"Here. Honey and rose. For sunburn, scratches, sore paws.\"")]
    ROOMS.append((SM, (5, 6), "windtower", "A house with a wind tower", "sun", [
        "m__w__",
        "______",
        "_tt__b",
        "______"],
        [("in-windman", 4, 1, "rc-kaveh", run("inWindTower"), None, "Old Kaveh")]))
    ROOMS.append((SM, (25, 6), "bluedoor", "The house with the blue door", "sun", [
        "k____m",
        "______",
        "__t___",
        "______"],
        [("in-lute", 2, 1, "sm-man2", run("inBlueDoor"), None, "The lute player")]))
    ROOMS.append((SM, (5, 15), "brass", "The brass-maker's house", "sun", [
        "kkk__c",
        "______",
        "_tt___",
        "______"],
        [("in-brass", 4, 2, "sunny", run("inBrass"), None, "Parveen the brass-maker")]))
    ROOMS.append((GD, (28, 16), "seedhouse", "The seed house", "sun", [
        "kk__mm",
        "______",
        "__tt__",
        "______"],
        [("in-gardener", 4, 3, "sm-woman5", run("inGardenHouse"), None, "Parisa the seed-keeper")]))

    # ======================================================== Skyreef
    S["inRopeHut"] = [say("rope", "My cousin does the walking. I do the rope. Twist the fibres one way to make a strand, then twist three strands together the other way."),
                      say("rope", "The twists push against each other, and that holds it tight. Untwist it and it falls apart in your hands."),
                      n("A coil of rope on the floor is shaped exactly like a sleeping cat. Lee checks. It's rope.")]
    S["inBirdHut"] = [n("Feathers everywhere. A fulmar is sitting in the soup pot, looking very comfortable."),
                      say(LEE, "Fulmars can spit oil at anything that bothers them. Let's not bother it."),
                      n("Lee backs out very slowly. Charlee goes first.")]
    ROOMS.append((SR, (15, 6), "ropehut", "The rope hut", "reef", [
        "yy__x",
        "_____",
        "_t___",
        "_____"],
        [("in-rope", 3, 2, "fisher", run("inRopeHut"), None, "Ivar the rope-maker")]))
    ROOMS.append((SR, (19, 6), "birdhut", "The bird hut", "reef", [
        "y___y",
        "_____",
        "__c__",
        "_____"],
        [("in-birdhut", 3, 1, "glint", run("inBirdHut"), None, "The soup pot")]))

    # -------------------------------------------------------- write the maps, doors and exits
    built, regions = [], {}
    for town, door, rid, name, region, plan, people in ROOMS:
        mid, ex, h = room(rid, name, region, plan, rest=rid in ("home", "grans"))
        built.append(mid); regions[mid] = region
        # the room's door replaces anything else written on that doorstep (the old one-line peeks through the window)
        steps[:] = [s for s in steps if not (s.get("map") == town and s.get("at") == list(door))]
        steps.append({"map": town, "at": list(door), "do": [goto(mid, ex, h - 2, "up")]})
        steps.append({"map": mid, "at": [ex, h - 1], "do": [goto(town, door[0], door[1] + 1, "down")]})
        for aid, x, y, look, talk, when, nm in people:
            actors.append(actor(aid, mid, x + 1, y + 1, look, [talk], when, nm))
    for a in actors:
        if a["id"] == "hb-hat": a.update(map="gl-in-netloft", x=6, y=2)
        if a["id"] == "mg-hat": a.update(map="gl-in-reefhut", x=5, y=2, name="A hook by the door")
        if a["id"] == "hb-market": a.update(x=21)
        if a["id"] == "or-hat": a.update(map="gl-in-ciderbarn", x=6, y=2)
    json.dump({mid: ("puddle" if r == "grey" else r) for mid, r in regions.items()}, open(os.path.join(os.path.dirname(__file__), "interiors.json"), "w"), indent=1)
    G["INTERIORS"] = built
