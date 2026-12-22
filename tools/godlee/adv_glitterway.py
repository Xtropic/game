"""The Glitterway: a journey over the back of Old Creaker, the glacier north of Frostmoor's camp (Part 6: open from stage g64, never
before). All of it is in the open air. The ice is going soft in the middle of winter, and nobody knows why. Two puzzle ideas:
  sliding    on ice Lee can't stop or turn: he slides till a boulder, a wall or rough snow stops him
  steam      Sarnai's brass wheels let steam from the hot spring through pipes under the ice, or shut it off. On: pools are open water
             and ice pillars melt away. Off: the wind freezes the pools hard enough to slide on, and the pillars grow back
  1 The Glacier's Foot  white and blue: slide straight across a frozen pool. At the end, the same place at night, under the aurora
  2 The Sunny Slides    gold snow and turquoise ice: bounce from boulder to boulder
  3 The Frozen Falls    blue and jade: the steam wheels, freezing a pool and melting a pillar, then a lake that needs both
  4 The Flower Field    pink and lilac: giant frost flowers, a sledge that slides too, one wheel that undoes what it does
  5 The Green Spring    moss and warm water: two wheels at once, then Old Grumble, asleep in the gap where the cold wind should come through
  6 The Clear Hall      sun shining through a wall of old clear ice, and what it has kept
True things: glaciers are squashed snow and creep downhill under their own weight; water swells as it freezes, so ice floats with about
nine tenths of it under; thick ice looks blue because it soaks up red light first; cold air is heavy and runs downhill off a glacier.
Mammoths are found in frozen ground and the old ice in it, not in glaciers, which never stop moving. She stays where she is."""
import random
import company, critters  # noqa: F401
from icerooms import check, route, words, solve, find

MO, HA, DR, GA, GR, OL, FM = "gl-gw-mouth", "gl-gw-halls", "gl-gw-drip", "gl-gw-garden", "gl-gw-grumble", "gl-gw-old", "gl-frostmoor"
B = "public-godlee/battle/bd-"
FOLK = {"bd-grumble": dict(src=B + "grumble.webp", h=2.7, still=True), "bd-grumbleice": dict(src="tools/godlee/props/frostmoor/bd-grumbleice.webp", h=2.7, still=True), "bd-moss": dict(src=B + "mossroller.webp", h=.8, still=True),
        "bd-moth": dict(src=B + "frostmoth.webp", h=1.05, still=True), "bd-wing": dict(src=B + "rimewing.webp", h=1.0, still=True), "bd-beetle": dict(src=B + "rimebeetle.webp", h=.85, still=True),
        "bd-sledge": dict(made="sledge", h=1.0), "bd-floe": dict(made="floe", h=1.35), "bd-cutter": dict(of="riveter", hue=20), "bd-tuya": dict(src="tools/godlee/props/frostmoor/bd-tuya.webp", h=1.45, still=True)}
JOIN = [dict(mid="gl-frostmoor", ways=[], things=[("made/bluesign", 19.6, 2.1, 1.7), ("made/serac:7fd0f0", 23.2, .9, 2.2), ("made/serac_m:9fe0f6", 20.1, .5, 1.5)])]  # after collage.py gl-frostmoor: the signpost to the glacier (cities.py join glitterway)
Q = lambda k: f"quest.glitterway.{k}"
F = lambda k: f"glitterway.{k}"
STEAM = dict(name="A steam wheel", up="Hisssss! Steam runs through the pipes. Drip, drip, drip!", down="The steam stops, and the wind does the rest. Crackle, crackle, CRACK!")
NOW, LATER, AFTER = {"stage": ["g64", "g65"]}, {"stage": [f"g{i}" for i in range(100, 110)]}, {"stage": "g110"}  # before the gorge; the last days; when it is all over
HERE = ["g64", "g65"] + [f"g{i}" for i in range(100, 111)]  # in Frostmoor before the ice gorge, or back by boat once the roads are safe

A1 = ["##########X###",
      "##iiiiiiiiii##",
      "#iiiiiiiiiiii#",
      "#iiiiiiiiiiii#",
      "#iiiiiiiiiiRi#",
      "##Riiiiiiiii##",
      "###E##########"]
B1 = ["##############X#####",
      "###iiiiiiiiiiiiii###",
      "##iiiiiiiiiiiiiiii##",
      "#iiRiiiiiiiiiiiiiii#",
      "SiiiiRiiiiiiiiiiiii#",
      "#iiiiiiiiiiiiiiiiii#",
      "#iiiRiiiiiiiiiiiiii#",
      "##iiiiiiiiiiiRiiii##",
      "###iiiiiiiiiiiiiR###",
      "#####E##############"]
C1 = ["###############X####",
      "###iiiiiiiiiiiPii###",
      "##iiiiRiiiiiiiiiii##",
      "1.iiiiiiiiiRiiiiiii#",
      "#wiiiiiiiiiiiiiiiii#",
      "EiiiiiiRiiiiiiiiiii#",
      "#iiiiiiiiiiiiiiiiii#",
      "##iiiiiiiiiiiiiPii##",
      "###iiiiiiiiiwiiii###",
      "####################"]
D1 = ["###########X####",
      "###########G####",
      "##iiiiiiiRRiii##",
      "#iiiiiiiiiiiiiR#",
      "#iiiiiRiiiiiiii#",
      "#iRiiiiBRiiiiii#",
      "#RiiiRiiiiiiRii#",
      "Tiiiiiiiiiiiiii#",
      "##iiiiiRiiiiRi##",
      "####E###########"]
M1 = ["###############X#####",
      "###iiiiiiiiiiiPii####",
      "##iiiiiiiiPiiiiiii###",
      "#iiPiiiwiiiiiiiiwii##",
      "#iiiiiiiiiiiPiiiiii.1",
      "#iiiiiiiiiiiiiiiiii##",
      "SiRiiiiiiiiiiiiiiii##",
      "##wiiiiiiiiiiiiiii###",
      "###iiiiiiPiiiiiiP####",
      "####E################"]
F1 = ["################X#####",
      "###iiiiiiiiviiiiiii###",
      "##iiiiviiiiiiiiiiQii##",
      "#iiiiiiiiiiiiiiiiiiii#",
      "1.iiiiiiiiiiiiiiiiii.2",
      "#iiiiwiiiiiiiiiiQiiii#",
      "#Riiiiiiiiiiwiiiiiiii#",
      "##iPiiiiiiiiiiiiiiii##",
      "###iiiQiiiviiiiPiii###",
      "#####E################"]
G1 = ["##########a##############",
      "###iiiKiii.#.X.#iiiiiiii#",
      "##iiiiiiii#...#iiiiiiii##",
      "#iiiiiiiiiiiKiiiiiiiiii##",
      "#iiiiiiiiiiiiiiiiiiiiii##",
      "b.iiiiiiiiiiRiiiiiiiii###",
      "#iiiiiiiiiiiiiiiiiiiiii##",
      "#iiiiiiiiiiJiiiiiiiiiii##",
      "#iiRKiiiiiiiiiiiiiiiii.c#",
      "#iiiiiiiiiiiiiiiiiiiiiK##",
      "##iiiHiiiKiiiiiiiiiiii###",
      "###iiiiiiiiiiHiiiiiii####",
      "###########E#############"]


def lay(A, m, x0, y0, g, name, warm=(None, None), hatch=None, floor="*", first=()):
    """Lays a room of ice (icerooms.py) on map m, and proves it. warm: the flags of wheels 1 and 2 (both start warm). hatch: {letter: (id, talk)}."""
    check(name, g, 3 if any(c in "".join(g) for c in "12") else 0); at = lambda c: [(x + x0, y + y0) for x, y in find(g, c)]; rocks = at("R"); every = [(x + x0, y + y0, c) for y, r in enumerate(g) for x, c in enumerate(r)]
    for x, y, c in every: m.put(x, y, "i" if c in "iRwPvQHJK" else floor if c in ".EXSTBG12abc" else "R")
    for z, (p, q) in enumerate((("w", "P"), ("v", "Q"))):
        if at(p): m.pool(warm[z], at(p))
        if at(q): m.pillar(warm[z], *at(q))
    for c, h in zip("HJK", "abc"):
        if at(c): m.pillar(F(f"hatch.{h}"), *at(c))
    for i, (x, y) in enumerate(rocks): m.prop(f"made/iceboulder:{(x * 3 + y + i) % 4}", x - .12, y, 1.24, solid=0, dy=.1); m._cover(x, y, x, y, "L")
    for z, c in enumerate("12"):
        for x, y in at(c): A.vent(f"{name}-{c}", m, x, y, warm[z], first=first, **STEAM)
    for h, (x, y) in [(h, p) for h in "abc" for p in at(h)]:
        fl = F(f"hatch.{h}")
        for on, col in (({"flag": fl}, "e2703a"), ({"not": fl}, "8a949e")): m.items.append(dict(pic="made/draught:" + col, x=x - .3, y=y, w=1.6, dy=.05, when=on))
        m._cover(x, y, x, y, "L"); A.thing(f"hatch-{h}", m.id, x, y, "An old steam hatch", [A.iff({"flag": fl}, A.lines(None, ["Steam is pouring out of it."]), A.lines(None, hatch[h]) + [A.sett(**{fl: True}), A.sfx("clank"), A.toast("Hisssss! Some of the ice pillars are melting!")])])


def stone(A, m, x, y, g, name, warm=(None, None), done=None, after=()):
    """A route stone by the way into a room: a clue, or the whole way, worked out from the room as it stands."""
    wheels = [w for w in warm if w]
    def say(st):
        r = route(g, st, need=28 if name == "hall" else 0)
        if r is None: return None  # hatches can't be opened in that order
        w = words(r); half = words(r[:(len(r) + 1) // 2])
        return [A.choose("The lamp in the route stone flickers. Ask it the way?", A.opt("Just a clue", A.lines(None, [f"*Scratched in the stone, from this doorway: \"Begin like this: {half}. Then think.\""])),
                A.opt("The whole way, please", A.lines(None, [f"*Scratched in the stone, from this doorway: \"{w[0].upper() + w[1:]}.\""])), A.opt("No, I'll work it out", A.lines(None, ["L:Don't tell me. I'll get it."])))]
    if name == "hall":
        talk = say(0)
        for st in sorted(range(1, 8), key=lambda s: bin(s).count("1")):
            if say(st << 2): talk = [A.iff({"flag": [F(f"hatch.{h}") for i, h in enumerate("abc") if st >> i & 1]}, say(st << 2), talk)]
    elif not wheels: talk = say(0)
    elif len(wheels) == 1: talk = [A.iff({"flag": wheels[0]}, say(3), say(2))]
    else: talk = [A.iff({"flag": wheels[0]}, [A.iff({"flag": wheels[1]}, say(3), say(1))], [A.iff({"flag": wheels[1]}, say(2), say(0))])]
    if done: talk = [A.iff({"flag": done}, A.lines(None, list(after)), A.lines(None, ["*A little sledge is scratched on this one, and an arrow pointing at a slab on the left. \"If it's not where it was, go out and come back in.\""]) + talk)]
    m.prop("made/routestone", x, y, 1, solid=0); m._cover(x, y, x, y, "L"); A.thing(f"stone-{name}", m.id, x, y, "A route stone", talk)


def build(A):
    G = A.G; S, sett, toast, iff, opt, choose, n, goto, fade = (G[k] for k in ("S", "sett", "toast", "iff", "opt", "choose", "n", "goto", "fade")); mood = lambda m: {"mood": m}; N = "glitterway-nergui"
    A.place("glitterway", "The Glitterway", land="frostmoor", region="frost", music="gl-glitterway"); A.level(F("none"), []); G["cast"][N] = "Nergui"
    A.hat("teacosy", "Nergui's second-best tea cosy", "The Glitterway: Nergui, for all four of Sarnai's pages"); A.hat("bobble", "A bobble hat older than Grandad", "The Glitterway, across the thin ice in the Flower Field")
    A.charm("gl-bluecoat", slot="outfit", name="Sarnai's glacier coat", hp=30, mods={"grit": 2, "nerve": 1}, note="Felt outside, fur inside. Warm coats don't make heat. They trap still air, and stop you losing yours.")
    A.charm("gl-slitgoggles", slot="charm", name="Wooden snow goggles", mods={"finesse": 2, "nerve": 1}, note="Bright snow can burn your eyes. Two thin slits let in just enough light to see by. People in the far north have made goggles like these for about two thousand years.")
    W = {k: F("warm." + k) for k in ("gap", "bend", "lake", "fern", "one", "two")}
    K = critters.K
    for sp, fam, nm, pic, tm in (("veil-mistwing", "mistwing", "Rimewing", "bd-rimewing", "proud"), ("ice-gloamer", "gloamer", "Frostmoth", "bd-frostmoth", "gentle"), ("siege-delver", "delver", "Rime beetle", "bd-rimebeetle", "stubborn"), ("drove-cat", "reedcat", "Mossroller", "bd-mossroller", "curious")):
        critters.KINDS[sp] = K(sp, fam, nm, "", tm); critters.OWN[sp] = pic
    foe = lambda name, look, skills, hp, lv, **k: dict(name=name, look=look, skills=skills, hp=hp, level=lv, **k); FIGHT = dict(backdrop="snow", late=10)

    # ================================================================ the way there, from Frostmoor
    A.patch(FM, {(22, 0): "exit", **{(22, y): "trail" for y in range(1, 7)}, **{(21, y): "trail" for y in range(6, 12)}})
    first = iff({"not": F("been")}, [sett(**{F("been"): True, **{w: True for w in W.values()}})])
    G["steps"].append({"map": FM, "at": [22, 0], "do": [iff({"stage": HERE}, [first, goto(MO, 22, 24, "up")], [n("The path up to the glacier. Not now. There are friends to look after here.")])]})
    A.person("tuya", FM, 24, 2, "bd-tuya", "Tuya", [], when={"stage": HERE}, warm=True)
    next(a for a in A.actors if a["id"] == "glitterway-tuya")["talk"] = [iff({"flag": "recruited.nergui"}, A.lines("glitterway-tuya", ["Uncle Nergui's gone to live in a lighthouse! He's left me in charge of the glacier. I've told it to behave."]), [iff({"flag": F("done")}, A.lines("glitterway-tuya", ["Uncle Nergui says you found something wonderful. He won't tell me what. He just keeps smiling at his soup."]),
             A.lines("glitterway-tuya", ["This path goes up to Old Creaker. It's a glacier. That's a river, but made of ice."]) + [iff(NOW, A.lines("glitterway-tuya", ["Before the hounds went missing, they kept howling at it. Every night, ever since the grey ships flew over the top. Grandmother Oyun says a hound only howls like that for somebody who's been left behind.", "L:Who's up there?", "Only my uncle Nergui. And he isn't left behind. He's just slow. Will you go and see?"]), A.lines("glitterway-tuya", ["The hounds are home, but they won't stop howling at it. Grandmother Oyun says a hound only howls like that for somebody who's been left behind.", "L:Who's up there?", "Only my uncle Nergui. And he isn't left behind. He's just slow. Will you go and see?"]))])])]

    # ================================================================ 1. The Blue Door
    m = A.cave(MO, "The Glacier's Foot", 46, 28, (22, 26), dark=None, open=True, px=72, face="9fd4ee", top="dcecf6", tall=3.0, cap="a8d4ff", grade={"rock": [[214, 230, 240], .9, 1.25]})
    m.fill(0, 8, 45, 27, "*"); wood = [(x, y) for y in range(8, 28) for x in range(46) if x in (0, 45) or (y == 27 and not 20 < x < 24)]
    for x, y in ((1, 24), (2, 26), (3, 25), (43, 25), (44, 23), (42, 26), (1, 20), (44, 19), (1, 10), (44, 9), (12, 26), (33, 26), (37, 25)): wood.append((x, y))
    rnd = random.Random(8)
    m.ice(m.fill(9, 11, 36, 16, "i"))
    for x0, x1 in ((6, 9), (36, 39)): m.fill(x0, 8, x1, 18, "R")
    for x in (10, 35): m.put(x, 11, "R"); m.put(x, 16, "R")
    m.fill(1, 8, 5, 12, "R"); m.fill(40, 8, 44, 12, "R")
    for i, (x, y) in enumerate(((14, 13), (18, 14), (26, 12), (31, 14))): m.prop(f"made/iceboulder:{i}", x - .12, y, 1.24, solid=0, dy=.1); m._cover(x, y, x, y, "L")
    for x, y in wood: m.put(x, y, "L"); m.covered.append([x, y])
    for x, y in sorted([p for p in wood if rnd.random() < .8] + [(x, y) for x in range(-3, 49) for y in range(28, 32) if rnd.random() < .5 and not 19 < x < 25] + [(x, y) for x in (-3, -2, -1, 46, 47, 48) for y in range(9, 28) if rnd.random() < .5], key=lambda p: p[1]): w = rnd.uniform(1.5, 2.3); m.items.append(dict(pic=f"made/snowpine:{rnd.choice(('2f7f66', '3a8f70', '27705e'))}", x=round(x + .5 - w / 2 + rnd.uniform(-.25, .25), 2), y=y, w=round(w, 2), dy=rnd.uniform(0, .2)))
    m.items.append(dict(pic="made/icearch", x=20.6, y=8, w=4.8, dy=.3)); m.fill(22, 8, 23, 8, "*"); m.put(22, 7, "*"); m.put(23, 7, "*")
    m.prop("frostmoor/ger_b", 11, 21, 4, deep=2); m.prop("made/corerack", 16, 21, 1.6, solid=2); m.prop("made/glaciertable", 38, 21, 2.8, solid=2); m.prop("made/crates", 15, 23, 1.6)
    for x, y in ((26, 19), (30, 20), (34, 19)): m.prop("made/stake", x, y, .9, solid=1)
    m.items.append(dict(pic="made/cheeseplate", x=10.2, y=19, w=.9, dy=.1, when={"flag": F("settled")})); m.wide, m.lift = 1.25, .8; m.fill(37, 23, 41, 24, "-"); m.items.append(dict(pic="made/iceberg", x=37.2, y=24, w=3.6, dy=.1)); m.prop("made/mossballs", 6, 23, 1.3, solid=1); m.decal("made/mossballs", 4.2, 21.4, .8)
    m.items.append(dict(pic="made/oldhole", x=12.6, y=9, w=1.9, dy=.1)); m.put(13, 9, "L"); m.covered.append([13, 9])
    m.aurora({"flag": F("evening")}); m.scatter([("made/peak:bcd4f0", 8), ("made/peak_m:cfe0f6", 6.5)], 6, 4, gap=1); m.scatter([("made/serac:8fd4f0", 2.6), ("made/serac_m:6fbce8", 2), ("made/iceridge:8fcff0", 5), ("made/crevasse:1", 5.5)], 16, 2, gap=1.2)
    A.door(m, [(21, 27), (22, 27), (23, 27)], (FM, 22, 1), "down", do=[sett(**{F("evening"): False}), iff({"flag": F("came")}, [sett(**{F("settled"): True})])])
    ask = [mood("funny"), "Ssh! Don't rush it.", "*A man in wooden goggles is staring very hard at a wall of blue ice as tall as a church. The ice isn't doing anything.", "L:Is it... supposed to do something?", "It's MOVING! Twelve centimetres since yesterday. For Old Creaker, that's a gallop!",
           "Nergui. Glacier measurer. It means No Name. My mum chose it to confuse bad luck. Mostly it confuses the post.", "L:I'm Lee, and this is Charlee. How can ice move?",
           "Snow falls up there, year after year, and squashes the snow underneath into ice. When there's enough, the whole lot creeps downhill under its own weight, like very thick honey.", mood("mystery"),
           "But there's something wrong with Old Creaker. It's the middle of winter, and he's DRIPPING! Every night a freezing wind used to come pouring down off the top. It's stopped. It stopped the week the grey ships flew over. And ever since, there's been a rumbling, all night long. I've written down four thousand ice quakes!",
           "Right at the top, past the Glitterway, is a place called the Clear Hall. My great-grandmother Sarnai went up there once. She wouldn't say what she'd found. She only said: keep it cold.",
           "L:And now it's getting warm.", "I'd go myself. But I keep falling down holes."]
    start = A.lines(N, ask) + [choose("Go up and find out what's wrong?", opt("We'll find out", [*A.lines(N, ["Splendid! The way up is through the Blue Door, over the pool. It's frozen, so you can't stop and you can't turn. You just go till something stops you.", "If you get stuck, ask a route stone. Sarnai put them there. She thought of everything."]), sett(**{Q(1): True}), toast("New: ice! Walk onto it and you'll slide until something stops you.")]), opt("Not yet", A.lines(N, ["No hurry. It's a glacier."])))]
    A.person("nergui", MO, 21, 20, "bd-nergui", "Nergui", [iff({"flag": Q(1)}, A.lines(N, ["Straight across the pool! Push off from the snow, and let the ice do the rest."]), start)], when={"not": [Q(2), F("done")]}, warm=True)
    A.person("cutter", MO, 30, 23, "bd-cutter", "An ice cutter", [iff(AFTER, ["I cut a block this morning, and it sparkled. I'd forgotten it did that. No grey in it at all."], [])], when={}, warm=True)
    next(a for a in A.actors if a["id"] == "glitterway-cutter")["talk"] = [iff(AFTER, A.lines("glitterway-cutter", ["I cut a block this morning, and it SPARKLED. I'd forgotten it did that. Not a speck of grey."]), [iff(LATER, A.lines("glitterway-cutter", ["The grey ships have all gone over east, they say. I don't like it. When a wolf goes quiet, you look behind you.", "I've left some good clean ice by the path, for anybody who's walking your way with sore feet."]), A.lines("glitterway-cutter", ["See this block? There's a grey line in it, thin as a hair. That's the week the ships flew over. It snowed grey for a day.", "L:So the glacier's written it down.", "It writes everything down, lad. Somebody will read that in a thousand years, and wonder what on earth we did about it."]))])]
    A.thing("ger", MO, 12, 21, "Nergui's ger", [iff({"flag": "recruited.nergui"}, A.lines(None, ["*A note is pinned to the door: \"GONE TO SEE IF A LIGHTHOUSE MOVES. PLEASE FEED GRUMBLE.\""]), A.lines(None, ["*A round felt tent. A note is pinned to the door: \"GONE TO WATCH THE GLACIER. BACK BY SPRING.\""]))]); A.thing("cores", MO, 16, 21, "Sticks of ice", ["*Long sticks of ice, lying in a rack. There are tiny bubbles in them.", "L:You drill them out of a glacier. Every layer is a year's snow, and the bubbles are air from when it was squashed shut.", "L:So you can find out what the air was like thousands and thousands of years ago. That's a time machine made of ice."])
    A.thing("table", MO, 39, 21, "A rock on a stalk", ["*A flat rock, balanced on a leg of ice like a table.", "L:The rock keeps the sun off the ice under it. All the ice round it melted, and that bit didn't. It stood in its own shade.", "*Charlee looks underneath for dinner. It isn't that sort of table."])
    A.thing("stake", MO, 30, 20, "A measuring pole", ["*Three striped poles in a row. A label says: \"ALL THREE WERE OPPOSITE THE TENT WHEN I PUT THE KETTLE ON.\" Underneath, in smaller writing: \"IN AUTUMN.\""])
    A.thing("berg", MO, 37, 23, "A little iceberg", ["*A lump of ice bobs in a pool. The water's so clear that Lee can see the rest of it, going down and down.", "L:Nine tenths of it is under the water. Water swells up when it freezes, so ice is a bit lighter than the water it came from. Just enough to float.", "L:If ice sank, ponds would freeze from the bottom up, and the fish would have nowhere to go."])
    A.thing("micesign", MO, 6, 23, "Balls of moss", ["*Fluffy green balls, all over the snow. Somebody has stuck in a sign: \"GLACIER MICE. PLEASE DON'T FEED THEM. THEY'RE MOSS.\"", "L:They're real! Moss grows right round a pebble, and then the balls roll along on the ice, a couple of centimetres a day, all going the same way. Nobody's quite sure why.", "*One of them has a bite out of it. Charlee is looking at the sky."])
    A.thing("chutehole", MO, 13, 9, "A round hole in the ice", [iff({"flag": F("done")}, A.lines(None, ["*The bottom end of the long slide. It's much too slippery to climb. Nergui has tried. There's a dent."]), A.lines(None, ["*A smooth round hole in the ice, high up, with a lump of snow under it. Cold air blows out. It's as slippery as soap.", "L:We'd never get up that. It's like the bottom of a slide."]))])
    A.door(m, [(22, 7), (23, 7)], (HA, 22, 34), "up", when={"flag": Q(1)}, shut=["*A tall blue doorway in the ice, with steps going up to a patch of bright sky. From far away comes a deep, slow rumble.", "L:I'd better find out what this place is first. That man looks as if he knows."], do=[iff({"not": Q(2)}, [sett(**{Q(2): True})])])
    A.aim(m, {"not": [Q(1), F("done")]}, "There's a man staring at the glacier. Talk to him.", (21, 20)); A.aim(m, {"flag": Q(1), "not": F("done")}, "Slide across the frozen pool to the Blue Door.", (22, 8)); A.aim(m, {"flag": F("done")}, "Old Creaker is safe and cold. The path back to camp is south.", (22, 27))

    # ================================================================ 2. The Slide Halls
    m = A.cave(HA, "The Sunny Slides", 46, 38, (22, 34), dark=None, open=True, tall=1.7, face="5cc6dc", top="fffaf0", cap="96c8f6", bed="a8e6f0", grade={"rock": [[255, 236, 190], .95, 1.5], "snow": [[255, 244, 216], .55, 1.03], "ice": [[120, 216, 232], .6, 1.0]})
    m.fill(20, 32, 25, 37, "*"); m.room(28, 18, 8, 3, "*"); m.fill(27, 21, 31, 22, "*"); m.fill(25, 14, 30, 16, "*"); m.fill(34, 0, 39, 2, "*"); m.room(9, 19, 6, 3, "*"); m.tunnel([(14, 19), (21, 19)], 2, "*"); m.tunnel([(29, 21), (29, 23)], 1, "*"); m.tunnel([(27, 13), (27, 16)], 1, "*"); m.fill(20, 6, 21, 8, "*")
    lay(A, m, 19, 24, A1, "first"); lay(A, m, 22, 3, B1, "bounce"); m.put(22, 31, "*"); m.fill(21, 31, 23, 31, "*"); 
    m.put(24, 32, "*"); stone(A, m, 24, 32, A1, "first"); m.put(28, 14, "*"); stone(A, m, 28, 14, B1, "bounce")
    A.door(m, [(20, 37), (21, 37), (22, 37), (23, 37), (24, 37), (25, 37)], (MO, 22, 9), "down"); A.door(m, [(34, 0), (35, 0), (36, 0), (37, 0), (38, 0), (39, 0)], (DR, 12, 34), "up", do=[iff({"not": Q(3)}, [sett(**{Q(3): True})])])
    for x, y in ((5, 18), (34, 19), (22, 17)): m.prop("made/frostflower", x, y, 1.5, solid=1)
    [m.items.append(dict(pic="made/flagpole", x=x, y=17, w=.5, dy=0)) for x in (24.75, 29.75)]; m.hang("made/bunting:1", 25, 17, 5, 1.7); m.hang("made/bunting:2", 7, 17, 5, 1.6); m.prop("made/corerack", 9, 17, 1.6, solid=2); m.prop("made/crates", 12, 18, 1.6); m.scatter([("made/crevasse:1", 7), ("made/crevasse_m:2", 6), ("made/iceridge:6fd6ea", 6), ("made/iceridge_m:9be4f0", 5)], 15, 7, gap=1); m.scatter([("made/serac:5fd0e4", 3), ("made/serac_m:8fe4ea", 2), ("made/serac:ffd27a", 2.4), ("made/serac_m:ffe2a0", 1.7), ("made/stake", 1)], 44, 8, gap=1.2)
    A.zone(m, (20, 31, 25, 35), {"not": F("whizz")}, [sett(**{F("whizz"): True}), mood("funny"), "*Lee comes out on top of the glacier, into the sunshine, and has to screw up his eyes. Gold snow. Blue ice. Little flags, snapping in the breeze. It goes on for ever.", "L:The ice really is blue! It soaks up the red part of the light first. In an ice cube you'd never notice. When it's as thick as a house, only the blue gets through.",
            "*WHOOSH! Nergui shoots past on his bottom, holding a cup of tea perfectly level.", {"say": N, "text": "\"Good afternoon!\""}, "L:Weren't you at the bottom?", {"say": N, "text": "\"I fell UP something! It's much the quickest way!\""}, "*His voice gets smaller and smaller. Far away there is a bump.", {"say": N, "text": "\"Didn't spill a drop!\""}, mood("")])
    wings = A.fight("rimewings", "The Rimewings", [foe("Rimewing", "bd-rimewing", ["peck", "c.gust"], 20, 2), foe("Rimewing", "bd-rimewing", ["peck", "c.gust"], 20, 2), foe("Big Rimewing", "bd-rimewing", ["peck", "c.dive"], 26, 2, back=True)], ["Rimewings! They think this is their ice.", "Birds hate a bang. What have you got that goes bang?"], "The Rimewings settle down", "Flapped at from all sides", **FIGHT)
    A.zone(m, (23, 15, 34, 20), {"not": F("wings")}, ["*Something flutters overhead. Something else says a very rude word in Bird.", "*Three round shapes drop out of the sky and puff themselves up in front of Lee.", "L:It's all right! We're only passing through!", "*They don't believe him.", wings([sett(**{F("wings"): True}), "*The biggest one coughs up a small icicle, looks embarrassed, and shuffles aside.", "L:Friends? Friends."])])
    for i, (x, y) in enumerate(((33, 17), (24, 20))): A.person(f"wing{i}", HA, x, y, "bd-wing", "A Rimewing", [["*It has built a nest out of icicles. It looks extremely uncomfortable, and extremely proud."], ["*The Rimewing slides three steps, falls over, gets up, and looks round to see if anyone noticed.", "L:I saw nothing."]][i], when={"flag": F("wings")}, warm=True)
    A.thing("cores2", HA, 9, 17, "Nergui's notebook", ["*A rack of ice, and a notebook. \"The top stick is from the year I was born. The bottom one fell as snow before anybody had thought of soup.\"", "*Under that: \"Slept badly. ICE QUAKE No. 3,981. It went GRRRNNNK, and then a sort of pheeeew. No grey ships today. Nobody up here knows what they were looking for.\"", "L:Pheeeew? What sort of ice goes pheeeew?"])
    A.find("teacup", HA, 5, 20, ["*A teacup, frozen to the floor. The tea is still in it. Lee chips it free, and finds it was standing on a pile of coins."], 25)
    page = lambda i, m, x, y, *t: A.find(f"page{i}", m, x, y, ["*A page from an old notebook, in a neat round hand.", *t, sett(**{F(f"page{i}"): True})], [], name="A page from Sarnai's notebook")
    page(1, HA, 20, 7, "*\"DAY 3. Measured the glacier. It has moved a hand's width since breakfast yesterday. I was overtaken by a snail. The snail looked smug. Grumble has eaten my gloves. Sarnai.\"")
    A.aim(m, {"flag": F("done")}, "Old Creaker is safe. Slide about as much as you like. The way back to camp is south.")
    A.aim(m, {"not": F("wings")}, "Slide from boulder to boulder, and find the way up.", (29, 24)); A.aim(m, None, "Bounce across the big slide to the way up.", (36, 3))

    # ================================================================ 3. The Drip Gallery
    m = A.cave(DR, "The Frozen Falls", 50, 38, (12, 34), dark=None, open=True, tall=2.6, face="3fae9c", top="e6faf4", cap="7cc8e8", bed="9ce6ff", vein="a8f0dc", grade={"rock": [[196, 236, 226], .95, 1.45], "snow": [[214, 246, 240], .7, 1.0], "ice": [[104, 190, 214], .65, 1.0]})
    m.fill(10, 32, 15, 37, "*"); m.room(12, 30, 7, 3, "*"); m.fill(10, 19, 15, 27, "*"); m.pool(W["gap"], (10, 22, 15, 24)); m.room(12, 17, 6, 2, "*"); m.fill(17, 16, 24, 18, "*"); m.fill(20, 16, 20, 18, "i"); m.pillar(W["gap"], (20, 16), (20, 17), (20, 18))
    lay(A, m, 25, 12, C1, "bend", (W["bend"], None)); m.put(24, 16, "*"); stone(A, m, 24, 16, C1, "bend", (W["bend"], None)); m.fill(38, 9, 42, 11, "*"); m.room(39, 6, 8, 3, "*"); m.fill(31, 3, 33, 8, "*")
    lake = m.fill(10, 2, 30, 8, "i"); 
    for x, y in ((10, 2), (30, 2), (10, 8), (30, 8)): m.put(x, y, "R")
    m.pool(W["lake"], [p for p in lake if p[0] > 10 and p not in ((30, 2), (30, 8)) and not (19 <= p[0] <= 21 and p[1] in (3, 4))]); m.fill(19, 3, 21, 4, "*"); m.fill(10, 2, 10, 8, "R"); m.pool(W["lake"], (10, 5, 10, 5)); m.fill(3, 3, 9, 7, "*"); m.fill(4, 0, 8, 2, "*"); m.put(3, 3, "R"); m.put(3, 7, "R")
    for i, (x, y) in enumerate(((13, 7), (14, 2), (25, 3))): m.prop(f"made/iceboulder:{i}", x - .12, y, 1.24, solid=0, dy=.1); m._cover(x, y, x, y, "L")
    A.door(m, [(10, 37), (11, 37), (12, 37), (13, 37), (14, 37), (15, 37)], (HA, 36, 1), "down"); A.door(m, [(4, 0), (5, 0), (6, 0), (7, 0), (8, 0)], (GA, 8, 34), "up", do=[iff({"not": Q(4)}, [sett(**{Q(4): True})])])
    A.vent("v-gap1", m, 8, 29, W["gap"], **STEAM, first=["*A brass wheel on a pipe, green with age. Under it is a neat label: \"STEAM ON / STEAM OFF. S.\"", "L:There are pipes under the ice, and they're hot! There must be a warm spring somewhere, sending steam all the way down here.", "L:Turn it on, and things melt. Turn it off, and that wind will freeze them solid. This is BRILLIANT."]); A.vent("v-gap2", m, 9, 17, W["gap"], **STEAM); A.vent("v-lake1", m, 32, 3, W["lake"], **STEAM); A.vent("v-lake2", m, 4, 6, W["lake"], **STEAM)
    [m.items.append(dict(pic=f"made/icefall:{i}", x=x, y=y, w=w, dy=.25)) for i, (x, y, w) in enumerate(((11.2, 1, 3.6), (15.4, 1, 4.2), (22.4, 1, 4), (26.4, 1, 3.4), (37.6, 2, 6.6), (32.6, 3, 4), (7.6, 14, 4.2), (12, 14, 3.4), (27.6, 12, 4.4), (32.4, 12, 4.8), (17.6, 15, 2.6)), 1)]; m.scatter([("made/crevasse:3", 6), ("made/iceridge:8fe0d0", 5.5), ("made/iceridge_m:a8ecd8", 4.4)], 11, 3, gap=1); m.scatter([("made/snowpine", 2), ("made/snowpine_m:3a8f70", 2.8), ("made/snowpine", 1.5), ("made/serac:8fe0d0", 2.4)], 64, 5, gap=.9)
    for x, y in ((16, 31), (7, 18), (36, 8)): m.prop("made/frostflower:b8f0ea", x, y, 1.4, solid=1)
    A.zone(m, (7, 27, 17, 32), {"not": F("drip")}, [sett(**{F("drip"): True}), "*Waterfalls! Dozens of them, blue and green, and not one of them is moving. They've frozen in the middle of falling.", "L:Except... drip, drip, drip. The bottoms are melting, and there's a pool right across the path. Nergui's right. That should be frozen solid."])
    A.zone(m, (12, 15, 19, 19), {"not": F("curtain"), "flag": F("drip")}, [sett(**{F("curtain"): True}), "*A pillar of ice, as thick as a tree, stands right in the path to the east.", "L:The cold froze the pool, and it grew this as well. What's good for the pool is bad for the pillar. Hmm! There's another wheel here."])
    bt = A.fight("beetles", "The Rime beetles", [foe("Rime beetle", "bd-rimebeetle", ["nip", "c.sting"], 24, 2, states={"wet": 3}), foe("Rime beetle", "bd-rimebeetle", ["nip", "c.shell"], 28, 2, states={"wet": 3})], ["Two rime beetles. Their shells are as shiny as a teapot.", "They've been sitting under the drips, so they're soaking wet. What does electricity do to wet things?"], "The beetles wander off", "Bumped by beetles", **FIGHT)
    m.lift = 1.4; A.zone(m, (33, 3, 46, 6), {"not": F("beetles")}, [{"look": {"x": 41, "y": 1, "secs": 2}}, "*The biggest waterfall of all. It's as tall as a house, and it stands there like candle wax: blue at the bottom, and green as a bottle at the top.", "L:It froze a skin at a time, from the outside in. If you put your ear on it, you can hear the river still running down the middle!", "*Lee puts his ear on it. So does Charlee. Behind them, two boulders stand up. They have legs.", bt([sett(**{F("beetles"): True}), "*The beetles bow politely, bump heads, and go back to being boulders.", {"look": {"x": 21, "y": 5, "secs": 2.6}}, "*Far out on an island in the lake, somebody is waving.", "L:Hello! Are you all right?", {"say": N, "text": "\"PERFECTLY! No hurry!\""}])])
    A.person("beetle", DR, 42, 7, "bd-beetle", "A Rime beetle", ["*It's polishing itself on the wet ice. Lee can see his own face in it. His face has an icicle on its nose."], when={"flag": F("beetles")}, warm=True)
    tea = [mood("funny"), "Hello! Sit down! I'd offer you a biscuit, but I've been here since lunchtime.", "L:How did you get onto an island?", "I fell off a cliff. Only a little one. That slab of ice over there is the ferry, and I've got the paddle, and I'm here, and it's there. It's been a very long lunchtime.", "Here, take it. Warm the lake up again and she'll float. Ice always floats. It's the only thing up here you can rely on.", "L:Do you want to come across?", "No, no. I'll fall off something."]
    A.person("nergui3", DR, 20, 3, "bd-nergui", "Nergui", [iff({"flag": F("paddle")}, A.lines(N, ["Warm the lake, then paddle over. I'll be along as soon as I've fallen down something."]), A.lines(N, tea) + [mood(""), sett(**{F("paddle"): True}), toast("Got the paddle! Now the floe needs open water.")])], when={"not": Q(4)}, warm=True)
    page(2, DR, 21, 4, "*\"DAY 9. Dropped lunch in the lake. ICE FLOATS. Water swells when it freezes, so ice is lighter than water. CHEESE SINKS. I am very hungry. Grumble isn't speaking to me. Sarnai.\"")
    A.boat("floe", m, "bd-floe", (30, 5), (31, 5), (10, 5), (9, 5), {"flag": [F("paddle"), W["lake"]]}, [iff({"flag": W["lake"]}, A.lines(None, ["*A flat slab of ice, bobbing at the edge of the lake. It's big enough to stand on, but there's nothing to push it along with.", "*The paddle is on the island, with Nergui.", "L:Of course it is."]), A.lines(None, ["*The slab is frozen fast in the lake. It won't budge until the water's open again."]))], name="A floe", deck=8); fl = next(a for a in A.actors if a["id"] == "glitterway-floe")
    A.aim(m, {"flag": F("done")}, "Old Creaker is safe. Slide about as much as you like. The way back to camp is south.")
    A.aim(m, {"flag": W["gap"], "not": F("curtain")}, "Water in the way. Is there a way to freeze it?", (9, 29)); A.aim(m, {"not": F("curtain")}, "The pool is frozen. Slide across!", (12, 20)); A.aim(m, {"not": [F("beetles"), W["gap"]]}, "An ice pillar blocks the path. Warm it up!", (10, 17)); A.aim(m, {"not": F("beetles")}, "Go east, and find a way across the bend. The wheel changes the ice.", (40, 12))
    A.aim(m, {"flag": W["lake"], "not": F("paddle")}, "The man on the island has the paddle. How could Lee reach him?", (33, 3)); A.aim(m, {"not": F("paddle")}, "The lake is frozen. Slide to the island.", (20, 4)); A.aim(m, {"not": W["lake"]}, "Got the paddle. Now the floe needs open water.", (33, 3)); A.aim(m, None, "Ride the floe across, and go on up.", (5, 2))

    # ================================================================ 4. The Feather Garden
    m = A.cave(GA, "The Flower Field", 54, 38, (8, 34), dark=None, open=True, tall=1.7, face="b48ce0", top="ffe2ef", cap="b49cf0", bed="d2d0ff", grade={"rock": [[255, 206, 228], .95, 1.5], "snow": [[255, 206, 226], .8, 1.0], "ice": [[186, 176, 246], .6, 1.0], "cavefloor": [[255, 214, 232], .97, 1.0]})
    m.fill(6, 32, 12, 37, "*"); m.room(10, 28, 9, 3, "*"); m.fill(17, 28, 22, 30, "*"); m.fill(20, 31, 30, 34, "*")
    lay(A, m, 24, 21, D1, "sledge") ; m.fill(32, 18, 38, 20, "*"); m.room(37, 14, 11, 4, "*"); m.fill(7, 15, 28, 18, "*")
    lay(A, m, 4, 5, M1, "fern", (W["fern"], None)); m.fill(2, 10, 3, 12, "*"); m.fill(16, 0, 22, 3, "*"); m.put(19, 4, "*")
    m.put(27, 31, "*"); stone(A, m, 27, 31, D1, "sledge", done="set.glitterway-sledge", after=["*\"Well pushed,\" says the scratching on the back. She thought of everything."]); m.put(9, 15, "*"); stone(A, m, 9, 15, M1, "fern", (W["fern"], None))
    A.gate(m, 35, 22, 1, "slabdoor", shut={"not": "set.glitterway-sledge"}, pic="made/icedoor"); A.shoved("sledge", m, 31, 26, "bd-sledge", (24, 28), ["*The slab sinks under the sledge. Somewhere a chain rattles, and the door of ice slides down into the snow.", "L:It needed something heavy. Good old sledge!"], name="An old sledge", hint="Walk into it and keep walking to push it. On ice it won't stop till something stops it, just like Lee."); next(i for i in m.look["decals"] if i[0] == "made/plate")[0] = "made/slab"
    A.door(m, [(6, 37), (7, 37), (8, 37), (9, 37), (10, 37), (11, 37), (12, 37)], (DR, 5, 1), "down"); A.door(m, [(16, 0), (17, 0), (18, 0), (19, 0), (20, 0), (21, 0), (22, 0)], (GR, 10, 42), "up", do=[iff({"not": Q(5)}, [sett(**{Q(5): True})])])
    m._cover(9, 27, 9, 27, "F"); m.items.append(dict(pic="made/stove", x=8.7, y=27, w=1.6, dy=.05)); A.thing("rest-garden", GA, 9, 27, "Sit by the stove", A.lines(None, ["*An iron stove, a kettle and two old cushions: Sarnai's camp. Nergui keeps it lit. Lee and Charlee get warm right down to their toes and their claws."]) + [{"heal": True}, toast("Everyone feels better. Game saved.")])
    m.scatter([("made/iceflower:ffa6d6", 3.6), ("made/iceflower_m:c9a4ff", 4.2), ("made/iceflower:ffd08a", 2.2), ("made/iceflower_m:9ad8ff", 3), ("made/iceflower:ff9ac4", 1.7), ("made/iceflower_m:b48cff", 1.5), ("made/iceridge:d8c4ff", 4.6)], 120, 4, gap=.5); m.prop("made/crates", 12, 26, 1.8); m.prop("frostmoor/ger_a", 3, 27, 3.4, deep=2); m.prop("made/corerack", 14, 27, 1.6, solid=2)
    A.person("nergui4", GA, 11, 29, "bd-nergui", "Nergui", [*A.lines(N, ["There you are! What kept you? I fell off a lovely cliff. Straight here. Landed on a cushion.", "This was Sarnai's camp. She came all this way with a sledge, a stove and forty pounds of cheese.", "L:Why would you bring forty pounds of cheese?", "Nobody knows! She didn't even LIKE cheese.", "The ice door past the slide won't open. There's a slab, and it wants something heavy. I tried sitting on it. Not enough lunch."])], when={"flag": Q(4), "not": Q(5)}, warm=True)
    for i, (x, y, c) in enumerate(((29, 14, "9ad8ff"), (33, 11, "c9a4ff"), (40, 11, "9ad8ff"), (45, 14, "ffa6d6"), (31, 16, "c9a4ff"), (42, 17, "9ad8ff"), (36, 11, "ffa6d6"), (4, 29, "c9a4ff"), (12, 18, "ffd08a"), (17, 15, "ffa6d6"), (22, 18, "9ad8ff"), (26, 15, "c9a4ff"), (43, 12, "ffd08a"), (34, 17, "ffa6d6"), (20, 34, "c9a4ff"))): m.prop("made/iceflower:" + c, x, y, 1, solid=1); m.items[-1].update(x=x - .85, w=2.7)
    m.fill(34, 14, 39, 14, "o"); A.zone(m, (30, 13, 44, 17), {"not": F("feathers")}, [sett(**{F("feathers"): True}), mood("wonder"), "*Lee stops. The low sun has turned the whole valley pink, and it's full of flowers. They're taller than he is, and every petal is a feather of ice.", "L:It's frost! When the air's cold and still, the damp in it turns straight into ice, without ever being water. It grows like a plant, but it isn't one.", "*Charlee holds his breath, in case he breaks it.", mood("")])
    moths = A.fight("moths", "The Frostmoths", [foe("Frostmoth", "bd-frostmoth", ["c.glim", "nip"], 24, 2, states={"cold": 3}), foe("Frostmoth", "bd-frostmoth", ["c.glim", "c.sting"], 24, 2, states={"cold": 3}), foe("Queen Frostmoth", "bd-frostmoth", ["c.glim", "c.gust"], 34, 3, back=True, states={"cold": 3})], ["Frostmoths! They'll throw glitter in your eyes.", "They're cold already, so make them hot. Hot after cold makes a thermal crack."], "The moths dance away", "Glittered all over", **FIGHT)
    A.thing("queen", GA, 40, 13, "The tallest flower", [iff({"flag": F("moths")}, A.lines(None, ["*The tallest flower in the field. A frostmoth is asleep on it, with its wings folded like a letter."]), [*A.lines(None, ["*The tallest flower in the field. One of its petals opens. It has eyes on.", "*The petals are WINGS. Lee has just prodded a queen."]), choose("The Queen Frostmoth looks cross.", opt("Ready, Charlee?", [moths([sett(**{F("moths"): True}), "*The Queen shakes herself, and a purse drops out of the flower. It's been stuck in there for years, and it's been tickling her.", "L:So THAT's why she was cross."]), iff({"flag": F("moths")}, A.gives([60, "gl-slitgoggles"]))]), opt("Back away slowly", A.lines(None, ["L:Sorry, Your Majesty."])))])], look="bd-moth")
    A.wild(GA, "snow", 15, ["ice-gloamer", "veil-mistwing"], "gl-spar6")
    A.thing("moss", GA, 46, 15, "A ball of moss", [*A.lines(None, ["*A glacier mouse: a round, fluffy ball of moss. Lee crouches down for a better look.", "*It sneezes."]), choose("It's shivering.", opt("Warm it with your breath", [*A.lines(None, ["*Lee cups his hands round it and breathes out, slowly. Two yellow buttons pop up. Then two eyes. Then a very small smile.", "L:You're not moss at all! You're somebody!", "*It rolls once round his boots, bumps into Charlee's nose, and stays there."]), {"kith": {"species": "drove-cat", "level": 14, "id": "gl-mossroller", "name": "Roly", "temperament": "curious"}}, toast("A mossroller joins! Menu > Party: choose a critter to travel with Lee.")]), opt("Leave it to sleep", A.lines(None, ["*Lee tiptoes away. It sneezes again."])))], look="bd-moss", when={"not": "kith.gl-mossroller"})
    m.room(47, 5, 4, 1, "*"); m.fill(45, 7, 49, 9, "-"); m.fill(44, 11, 48, 11, "*"); m.fill(46, 10, 48, 10, "*"); thin = [(47, 9), (47, 8), (47, 7)]; A.crumble(m, thin, "Crack! The thin ice breaks up behind him!"); m.items[:] = [{**i, "pic": "made/thinice"} if i["pic"] == "made/rotplank" else i for i in m.items]
    m.fill(41, 5, 43, 5, "*"); m.put(41, 6, "*"); A.drop(m, [(41, 6)], (41, 10), "L:Down we go!"); m.put(41, 10, "*")
    A.find("bobble", GA, 48, 4, ["*Somebody has hung a hat on a spike of ice, and forgotten it for about a hundred years. It's frozen as stiff as a bucket.", "L:Loughlan won't mind. He can thaw it."], "hat.bobble", name="A frozen hat"); A.thing("thinsign", GA, 45, 11, "A little sign", ["*\"THIN ICE. It will hold you once. Don't dawdle. S.\"", "L:The way back must be over that ledge."])
    page(3, GA, 2, 11, "*\"DAY 14. Every night, cold air comes pouring down off the high ice, through the Windgate. Cold air is HEAVY. It runs downhill like water. Nothing could possibly block a gap that size. Sarnai.\"", "L:Hmm.")
    A.aim(m, {"flag": F("done")}, "Old Creaker is safe. Slide about as much as you like. The way back to camp is south.")
    A.aim(m, {"not": "set.glitterway-sledge"}, "The door needs something heavy on the slab. Push the sledge across the ice.", (29, 32)); A.aim(m, {"not": Q(5)}, "Go through the ice flowers, and along to the skating pond. The way up is in its far corner.", (8, 15)); A.aim(m, None, "The way up is at the far side of the skating pond.", (19, 5))

    # ================================================================ 5. The Grumble
    m = A.cave(GR, "The Green Spring", 54, 46, (10, 42), dark=None, open=True, tall=1.9, face="54607a", top="f2fbea", cap="8cd08c", bed="a8e2ee", grade={"rock": [[222, 236, 244], .95, 1.45], "grass": [[112, 186, 84], .65, 1.04], "ice": [[128, 214, 226], .6, 1.0]}); o = ","
    m.fill(8, 41, 14, 45, o); m.room(11, 38, 8, 3, o); m.fill(9, 34, 14, 36, o); lay(A, m, 6, 24, F1, "double", (W["one"], W["two"]), floor=o); m.fill(20, 20, 24, 23, o); m.room(14, 17, 9, 4, o); m.fill(20, 18, 39, 21, o); m.put(37, 17, o)
    lay(A, m, 26, 4, G1, "hall", hatch={"a": ["*It's rusted shut. Lee hangs on the handle. Charlee hangs on Lee. CLUNK."], "b": ["*One good kick, and it squeals open. Warm air, and a smell of old pennies."], "c": ["*The wheel spins, and warm air comes roaring up from the springs."]}, floor=o); m.put(39, 4, o); m.put(39, 3, o); m.fill(36, 0, 42, 2, "*")
    m.put(12, 35, o); stone(A, m, 12, 35, F1, "double", (W["one"], W["two"])); m.put(36, 18, o); stone(A, m, 36, 18, G1, "hall")
    A.door(m, [(8, 45), (9, 45), (10, 45), (11, 45), (12, 45), (13, 45), (14, 45)], (GA, 19, 1), "down"); A.door(m, [(36, 0), (37, 0), (38, 0), (39, 0), (40, 0), (41, 0), (42, 0)], (OL, 8, 26), "up", do=[iff({"not": Q(6)}, [sett(**{Q(6): True})])])
    m.prop("made/hotspring", 8, 16, 3.2, solid=3); m.prop("made/hotspring", 25, 20, 2.6, solid=2); m.prop("made/hotspring", 6, 38, 2.6, solid=2); [m.prop("made/fern", x, y, 1.5, solid=1) for x, y in ((14, 14), (19, 16), (30, 18), (33, 21), (17, 39), (9, 41), (13, 41), (23, 22), (11, 20))]; m.scatter([("made/crevasse:4", 5.5), ("made/iceridge:a8dcd8", 5)], 8, 9, gap=1); m.scatter([("made/fern", 1.7), ("made/snowpine:3f9a4e", 2.8), ("made/snowpine_m:2f7f66", 2), ("made/fern_m:7cc850", 1.4), ("made/snowpine:57a848", 1.5)], 120, 5, gap=.8)
    for x, y in ((12, 40), (16, 36), (17, 19), (28, 21)): m.prop("made/mossballs", x, y, 1.2, solid=1)
    for i, (x, y) in enumerate(((6, 40), (18, 37), (20, 15), (9, 19))): m.prop(f"made/iceboulder:{i}", x - .1, y, 1.2, solid=1)
    A.zone(m, (6, 35, 16, 41), {"not": F("rock")}, [sett(**{F("rock"): True}), mood("mystery"), "*GREEN! After all that ice, it almost hurts. Moss as deep as a pillow, a pool of warm blue water, and steam drifting about in the sunshine.", "L:It's the hot spring! The water's warm all winter, so the moss never freezes. This is where all Sarnai's steam comes from.", "*GRRRRRNNNNNNNK. The ground shakes. Little rings run across the water. Pheeeeeeew."])
    A.thing("hair", GR, 18, 16, "Something caught on a rock", ["*A single hair, caught in a crack in a rock. It's reddish brown, thick, and longer than Lee's arm.", "L:It's not Charlee's. It's not a yak's. It's not anybody's.", "*Charlee sniffs it. His tail goes very slowly from side to side. It smells of a very long time ago."])
    page(4, GR, 22, 16, "*\"DAY 20. I have been to the top. I found HER. I shan't write down who. You'll have to go and look, like I did. Go quietly. Grumble's too wide for the last bit, so I've told him to wait. Sarnai.\"")
    A.thing("spring", GR, 9, 16, "A warm pool", ["*Warm water, bubbling up from deep in the ground. This is where the warm air comes from.", iff({"flag": F("beat")}, A.lines(None, ["*It smells faintly of wet Grumble."]), A.lines(None, ["L:There's always been warm water up here. So why is the warm winning NOW? What's happened to the cold wind?"]))])
    boss = A.fight("grumble", "Old Grumble", [foe("Old Grumble", "bd-grumble", ["maul", "c.boom", "c.horns", "c.fog"], 56, 3, states={"wet": 3})], ["Old Grumble has been woken up. He is NOT a morning person.", "He's dripping wet from the thaw. What does Frost spray do to wet things?"], "Old Grumble is properly awake", "Flattened by a yawn", boss=True, **FIGHT)
    hatches = {"flag": [F("hatch.a"), F("hatch.b"), F("hatch.c")]}
    seen = [mood("funny"), "*GRRRRRNNNNNNNK, goes the thing in the doorway. Pheeeeeew.", "L:That's not an ice quake. That's a SNORE.", "*A huge shaggy critter is jammed in the Windgate like a cork in a bottle. He's fast asleep, and covered in ice.", "L:He must have squeezed in for a nap, and frozen there! The cold wind can't get past his bottom. That's why everything's melting!", "*Lee knocks on the ice. Bonk, bonk. He doesn't even twitch.", mood(""), "L:We'll have to thaw him out. There's a brass tag on his collar, but I can't read it through the ice. There are three old steam hatches round here. If I open all three, that should do it.", sett(**{F("seen"): True}), toast("Open the three steam hatches round the ice.")]
    A.person("grumble", GR, 39, 4, "bd-grumbleice", "Something enormous", [iff({"flag": F("seen")}, A.lines(None, ["*Bonk, bonk. The ice is as thick as a door. He snores on.", "L:All three hatches. Then he'll come loose."]), A.lines(None, seen))], when={"not": [F("beat"), F("loose")]}, warm=True)
    A.zone(m, (26, 4, 50, 16), {**hatches, "not": [F("loose")]}, [sett(**{F("loose"): True, F("seen"): True}), "*Steam roars in from three sides. Drip. Drip. CRACK! A sheet of ice slides off the big critter and smashes on the floor.", "*The snoring stops.", "L:Uh-oh."])
    A.person("grumble2", GR, 39, 4, "bd-grumble", "Old Grumble", [mood("heroic"), *A.lines(None, ["*One eye opens. Then the other. He's been asleep for weeks and weeks, he's soaking wet, and somebody has opened all the windows."]), choose("Old Grumble puts his head down.", opt("Ready, Charlee?", [boss([sett(**{F("beat"): True}), "*Old Grumble stops. He blinks. Then he gives the longest yawn in the history of yawns, and an icicle falls out of his ear.", "L:You had ice in your ears! No wonder you were grumpy.", mood("tender"), "*He lets Lee rub the frost off his old brass tag. GRUMBLE, it says. PULLS FOR SARNAI. And underneath, in the same neat round hand: WAIT HERE. BACK SOON.",
                "L:Sarnai. But she was Nergui's GREAT-grandmother.", "*Old Grumble looks past Lee, down the path, the way he must have looked every day. There's nobody there. There hasn't been for a very long time.", "L:She must have gone home by the quick way down, and never been able to climb back up. And nobody told him.", "L:So he's been guarding her gate all this time. And when the grey ships came over he was frightened, and there was nobody to tell him it was all right, so he hid in the only place he knew.",
                "L:Somebody should have come back up for you.", "*Charlee walks up to the big shaggy nose, and leans on it.", "*After a while Old Grumble breathes out. He shakes himself, squeezes out of the gap with a pop, and plods off towards the warm pool.", mood("wonder"), "*And behind him, through the Windgate, comes the wind. It pours past Lee's knees like water, clean and sharp and freezing, and away down the glacier. Far below, all the dripping stops.", toast("The Windgate is open! The way on is north.")])]), opt("Give him a minute", A.lines(None, ["*He's still working out which way up he is."])))], when={"flag": F("loose"), "not": F("beat")}, warm=True)
    A.person("grumble3", GR, 12, 16, "bd-grumble", "Old Grumble", ["*Old Grumble is sitting in the warm pool, up to his chin. He's humming. It makes ripples.", "L:You can stop waiting now, you know.", "*He thinks about it. Then he shuts his eyes, and hums a bit louder."], when={"flag": F("beat"), "not": F("done")}, warm=True)
    A.person("nergui5", GR, 15, 38, "bd-nergui", "Nergui", [iff({"flag": F("beat")}, A.lines(N, ["Snoring? Four thousand ice quakes, and every one of them was SNORING?", "L:He's called Grumble. He used to pull Sarnai's sledge. She told him to wait.", "*Nergui opens his mouth. He shuts it again. He sits down on a rock.", "She hurt her leg on the way down, and she never could climb again. She was always asking people to go up for her. We thought she wanted somebody to look at the VIEW.", "*He rubs his nose, and looks at the snow for a bit.", "He's still here? Oh, the poor old lad. ...The cheese! Forty pounds of cheese! It was for HIM!"]), A.lines(N, ["Did you feel that? Ice quake number four thousand, one hundred and twelve! Magnificent!", "L:It went pheeeew at the end.", "They all do. I'm writing a paper about it."]))], when={"flag": Q(5), "not": F("cold")}, warm=True)
    A.aim(m, {"flag": F("done")}, "Old Creaker is safe. Slide about as much as you like. The way back to camp is south.")
    A.aim(m, {"not": F("seen")}, "Two wheels now, and two lots of ice. Find out what's making that noise!", (22, 24)); A.aim(m, {"not": F("loose")}, "Open the three steam hatches, to thaw the sleeper out.", (37, 16)); A.aim(m, {"not": F("beat")}, "He's awake. Talk to him. Carefully.", (39, 5)); A.aim(m, None, "The cold wind is back. Go north through the Windgate, to the Clear Hall.", (39, 1))

    # ================================================================ 6. The Old Ground
    m = A.cave(OL, "The Clear Hall", 42, 30, (8, 26), dark=None, open=True, tall=2.6, face="86d8f4", vein="ffffff", top="fdfeff", cap="8cd0f4", bed="a8e6f8", grade={"rock": [[235, 246, 252], .95, 1.45], "snow": [[226, 246, 255], .55, 1.02], "ice": [[150, 228, 246], .55, 1.06]}, px=72); o = "*"
    m.fill(6, 25, 11, 29, o); m.room(9, 22, 5, 3, o); m.fill(13, 19, 20, 23, o); m.room(22, 14, 13, 4, o); m.fill(15, 11, 27, 12, o); m.ice([(x, y) for y in range(13, 19) for x in range(10, (28, 29, 29, 28, 26, 24)[y - 13]) if m.g[y][x] == "*"], m.fill(16, 16, 17, 18, o)); m.room(35, 21, 4, 3, o); m.tunnel([(33, 15), (33, 19)], 2, o)
    m.items.append(dict(pic="made/mammoth", x=16.2, y=10, w=10, dy=.45)); m.items.append(dict(pic="made/frostveil", x=16.2, y=10, w=10, dy=.45, when={"flag": F("cold")}))
    A.door(m, [(6, 29), (7, 29), (8, 29), (9, 29), (10, 29), (11, 29)], (GR, 39, 1), "down")
    m.look["faces"] = [[[-3, 15, 15.4, 24], [156, 108, 68]]]; m.decal("made/earthbits", 5.5, 17.25, 6.6)
    m.items.append(dict(pic="made/sunbeams", x=15.6, y=17, w=11.2, dy=0, flat=True, when={"not": F("none")})); m.wide, m.lift = 1.4, 1.9; m.items.append(dict(pic="made/gully", x=36.6, y=30, w=3, dy=0, flat=True)); m.scatter([("made/iceridge:9fe0f6", 5.4), ("made/iceridge_m:bfeaf8", 4.6), ("made/serac:9fe4f4", 2.6), ("made/serac_m:c8f0fa", 2), ("made/serac:ffe6a8", 2.2), ("made/crevasse:2", 5)], 24, 6); m.scatter([("made/peak:c8dcf4", 7)], 5, 3)
    A.zone(m, (4, 19, 14, 26), {"not": F("ground")}, [sett(**{F("ground"): True}), "*The glacier stops here. Beside the path is a high bank of brown earth, as hard as brick, with tiny roots still in it.", "L:This isn't ice. It's ground. It's been frozen for thousands and thousands of years, and it's never thawed. It's called permafrost.", "*The sun is out, and it's very quiet. Lee finds that he's whispering."])
    A.zone(m, (14, 11, 29, 13), {"not": F("her")}, [sett(**{F("her"): True}), mood("wonder"), "*A hall with no roof, and walls of clear ice as tall as houses. The sun is shining right through them, and blue light ripples over the snow, over Charlee, over Lee's hands.", "*There's a shape in it. It's bigger than a boulder. It's bigger than a ger.", "*Long brown hair, hanging down to the ground. A high, round head. Two great white tusks, curling like a ribbon.", "L:Charlee. It's a mammoth.", "*Charlee sits down. He doesn't make a sound.", "*She looks as if she's asleep. She isn't. She died a very, very long time ago. But the cold has kept every hair.",
            "L:She was never in the glacier. Glaciers are always moving. It would have carried her away. She must have lain down by a pond, one autumn, and the pond froze, and the mud covered it, and it never thawed again. Not once.", "L:That's who Sarnai found.", "*A drop of water runs down the ice, past her closed eye.", "L:There's steam in the pipes here too. If she thaws, there'll be nothing left of her. Charlee, we've got to turn it off!", toast("Turn off the great steam wheel, at the far end.")])
    A.thing("m-hair", OL, 17, 11, "Her coat", ["*Long hairs on the outside, as thick as fishing line, and soft woolly fur underneath.", "L:Two coats, one on top of the other. And under that, fat as thick as my hand is wide. She'd have been warm in a blizzard."], when={"flag": F("her")}); A.thing("m-tummy", OL, 20, 11, "Her tummy", ["L:In frozen mammoths, people have found their last meal, still inside. Grass, and moss, and buttercups. So we know there were buttercups where mammoths lived, even though it's only ice and mud there now.", "*Lee tries to imagine it. A wide green plain, all yellow with flowers, and a mammoth having lunch."], when={"flag": F("her")})
    A.thing("m-ear", OL, 23, 11, "Her ear", ["*Her ear is tiny: not much bigger than Lee's two hands.", "L:Elephants in hot countries have huge ears, to cool themselves down. She needed to keep her heat in. So: little ears."], when={"flag": F("her")}); A.thing("m-tusk", OL, 25, 11, "Her tusks", ["L:A tusk grows a new layer every single day, like the rings in a tree. You can read it. How old she was. Good summers and hungry winters.", "L:The layers even hold a trace of the places where she ate. Scientists read one mammoth's whole life that way, and drew a map of everywhere he'd ever walked."], when={"flag": F("her")})
    m._cover(33, 13, 33, 13, "L")
    for on, c in (({"flag": F("cold")}, "4aa8e0"), ({"not": F("cold")}, "e2703a")): m.items.append(dict(pic="made/draught:" + c, x=32.4, y=13, w=2.2, dy=.05, when=on))
    A.thing("great", OL, 33, 13, "The great wheel", [iff({"flag": F("cold")}, A.lines(None, ["*It's turned as far as it will go. OFF, says the brass. The cold is staying."]), [mood("tender"), *A.lines(None, ["*The biggest wheel of all, with a card tied to it: \"KEEP HER COLD.\" Lee takes hold. Charlee takes hold of Lee.", "*It turns. The hissing stops. The cold wind comes in through the gate, very softly, and settles.", "*The drop of water stops, half way down the ice. Then the frost comes. It spreads across the wall in ferns and feathers, and all round her it goes still.", "L:There. You can stay just as you are."]), sett(**{F("cold"): True}), toast("She's safe. The Clear Hall is frozen hard again.")])], when={"flag": F("her")})
    A.person("nergui6", OL, 21, 14, "bd-nergui", "Nergui", [mood("tender"), *A.lines(N, ["*Nergui is standing in front of the ice. He's gone very quiet. He doesn't say anything for a long time."]), iff({"flag": F("told")}, A.lines(N, ["I think I'll stay with her a little while. Sarnai left something for you, round the corner."]), [*A.lines(N, ["So this is who she meant. Keep HER cold.", "L:Should we get her out?", "She's safe here. Out there she'd be gone in days. We can learn from her without moving her at all. A drawing. A measurement. One hair that's fallen out by itself.", "And next year I'll come back, and say good morning, and she'll still be here. Thank you, Lee.", "There's a chest round the corner with my great-grandmother's name on it. I think it's been waiting for you."]), sett(**{F("told"): True})])], when={"flag": F("cold"), "not": F("done")}, warm=True)
    for on, s_ in (({"flag": F("chest")}, "1"), ({"not": F("chest")}, "0")): m.items.append(dict(pic="made/oldchest:" + s_, x=35.7, y=20, w=1.6, dy=.05, when=on))
    m._cover(36, 20, 36, 20, "L"); A.thing("chest", OL, 36, 20, "Sarnai's chest", [iff({"flag": F("chest")}, A.lines(None, ["*Empty now, except for a smell of cheese."]), [iff({"flag": F("cold")}, [mood("triumph"), *A.lines(None, ["*A red chest, and a card in a neat round hand.", "*\"FOR WHOEVER KEPT HER COLD. It's a good coat. Wear it, don't frame it. Sarnai.\"", "*Under the card is a long blue coat, with fur inside as soft as a kitten. And under the coat, wrapped in a sock, is the rest of the expedition's money."]), sett(**{F("chest"): True}), *A.gives(["gl-bluecoat", 200])], A.lines(None, ["*A red chest with SARNAI painted on it. There's a card: \"Not yet. Is she cold enough?\""]))])], when={"flag": F("her")})
    m.put(37, 23, "*")
    RUN = lambda again: [*A.ride([(37, 23), (38, 25), (38, 28), (38, 31)], "glitterway-chute"), fade("Wheeeeeeeeee!"), *([sett(**{F("evening"): True})] if again else []), goto(MO, 14, 10, "down"), *A.ride([(13, 10), (13, 14), (13, 17), (15, 18), (19, 18)], "glitterway-sledge2"), *([] if again else [G["run"]("bd.finale")])]
    out = [*A.lines(None, ["*Lee climbs on. Charlee gets ready to gallop alongside. The runners tip over the edge...", mood("heroic"), "*WHEEEEEEEEEEEE!", "*Left! Right! Under a frozen waterfall! Through the pink flowers! Past two very surprised beetles!", "*Charlee's ears stream out behind him like two flags."]), sett(**{F("done"): True, F("rode"): True}), *RUN(False)]
    again = RUN(True)
    A.thing("chute", OL, 37, 23, "Sarnai's other sledge", [iff({"flag": F("chest")}, [*A.lines(None, ["*A sledge, at the top of a long, smooth gully of ice. It goes down, and down, and round, all the way to the glacier's foot. A label says: \"QUICK WAY OUT. HOLD ON TO YOUR HAT.\""]), choose("Ride it out?", opt("Hold on tight!", [iff({"flag": F("done")}, again, out)]), opt("Not yet", []))], A.lines(None, ["*A sledge, at the top of a long, smooth gully of ice. It goes all the way down to the glacier's foot.", "L:That's our way out. But we're not finished here."]))], look="bd-sledge", when={"flag": F("her")}); A.thing("sledge2", MO, 13, 10, "Sarnai's other sledge", ["*It's ready for another go. You'd have to climb all the way up again first."], look="bd-sledge", when={"flag": F("done")})
    A.aim(m, {"not": F("her")}, "It's very quiet. Slide up and see what Sarnai found.", (21, 12)); A.aim(m, {"not": F("cold")}, "Turn off the great steam wheel, before she thaws.", (33, 14)); A.aim(m, {"not": F("chest")}, "She's safe. Open Sarnai's chest, round the corner.", (36, 21)); A.aim(m, None, "The sledge is the quick way out.", (37, 24))

    for q in A.maps.values(): q.look["turf"] = "snow"
    A.maps[OL].look["turf"] = "sand"; A.maps[GR].look["turf"] = "grass"

    # ================================================================ the end
    S["bd.finale"] = [mood("funny"), *A.lines(N, ["*The sledge shoots out of the ice, over the pool, and stops in the snow with a FLUMP. Charlee skids past it, sits down, and looks extremely pleased with himself.", "What kept you?", "*Nergui is waiting by the pool.", "L:You were BEHIND us!", "I fell past you. Twice. I waved."]), mood("tender"),
        *A.lines(N, ["*Something very large is coming out of the Blue Door, very slowly. It's Old Grumble. He's walked all the way down."]), sett(**{F("coming"): True}), *A.ride([(22, 9), (22, 13), (23, 16), (23, 18)], "glitterway-grumble5", solo=True, soft=True), sett(**{F("came"): True}), *A.lines(N, ["*He stops in front of Nergui, and sniffs his orange hat. He sniffs it for a long time.", "It was hers. She knitted it.", "*The big shaggy head comes down, ever so gently, until it's resting on Nergui's shoulder.", "Hello, old lad. We're a bit late. Sorry."]),
        *A.lines(N, [{"set": {F("evening"): True}}, "*It's getting dark, and one by one the stars come out. Then something else does. A ribbon of green light, right across the sky, curling like smoke. Then another. Then pink along the edge.", "L:(very quietly) It's the aurora.", "L:Tiny bits of the Sun come flying all the way here, and when they hit the top of the air, it glows. The green is oxygen. It's the same stuff we're breathing.", "*All the colours are in the ice as well, upside down. Old Creaker gives one long, slow, comfortable creak.", "Hear that? No dripping. No snoring. That's the sound of a happy glacier.", "Not everyone who finds a treasure knows to leave it where it is. She'd have liked you, my great-grandmother.", "That lighthouse of yours. If you ever light the lamp because you need somebody, he'll come. I can tell. He isn't fast. But he's very, very good at not giving up."]), mood("triumph"), toast("The Glitterway is finished! Go back whenever you like."), {"sfx": "ding"}]
    pages = {"flag": [F(f"page{i}") for i in range(1, 5)]}; cosy = [*A.lines(N, ["All four of her pages! You found all of them! Then you must have this. It's my second-best tea cosy. I'm told you know somebody who wears them.", "L:He'll never take it off."]), *A.gives("hat.teacosy")]
    chat = [*A.lines(N, ["I've been reading about mammoths. Do you know what the babies ate?", "L:Milk?", "Milk. And their mum's poo. Baby elephants do it too! It gives them the right sort of tiny bugs in the tummy, so they can digest grass.", "*Charlee looks, for once, a little bit shocked."])]
    A.recruit("nergui", "Nergui", "Glacier measurer", "back", ["r.frost", "r.orders"], "scout", "bd-nergui", ("scholar", ["wits", "grit"], ["finesse"]))
    tail = iff({"flag": "chair.nan"}, [choose("Ask Nergui to join the lighthouse?", opt("Come with us!", [*A.lines(N, ["A lighthouse? Does it move?", "L:No.", "Not even a LITTLE bit? ...I'd better come and check."]), sett(**{"met.nergui": True, F("settled"): True}), toast("Nergui joins the lighthouse! Menu > Party: choose who travels with Lee.")]), opt("Not just now", []))], A.lines(N, ["If you ever have a home with room for a man and a kettle, come and find me."]))
    A.person("nergui7", MO, 21, 18, "bd-nergui", "Nergui", [iff({**pages, "not": "hat.teacosy"}, cosy, []), *chat, tail], when={"flag": F("done"), "not": ["met.nergui", "recruited.nergui"]}, warm=True)
    A.person("grumble5", MO, 22, 9, "bd-grumble", "Old Grumble", ["*He looks at Lee, and breathes out."], when={"flag": F("coming"), "not": F("came")}, warm=True)
    A.person("grumble6", MO, 23, 18, "bd-grumble", "Old Grumble", ["*Old Grumble leans on Nergui. Nergui leans on Old Grumble. Neither of them is in any hurry."], when={"flag": [F("done"), F("came")], "not": F("settled")}, warm=True)
    A.person("grumble4", MO, 9, 19, "bd-grumble", "Old Grumble", ["*Old Grumble has made himself a hollow in the snow, just outside Nergui's ger. There's a plate beside it with a very large piece of cheese on.", iff(AFTER, A.lines(None, ["*He looks up at Lee, and gives one short, contented snore. He isn't even asleep."]), A.lines(None, ["*He isn't looking down the path any more."]))], when={"flag": F("settled")}, warm=True)
    A.thing("cosy", MO, 11, 23, "A note for Lee", [iff(pages, cosy, A.lines(None, ["*\"LEE. If you ever find all four of Sarnai's pages, there's a present in it for you. N. (No Name)\""]))], when={"flag": [F("done"), "met.nergui"], "not": "hat.teacosy"})
    A.quests.append(dict(id="glitterway", name="The Glitterway", giver=N, steps=["Slide across the frozen pool to the Blue Door, north of Frostmoor's camp.", "Bounce up over the Sunny Slides.", "Use the steam wheels to get past the Frozen Falls.", "Find a way through the Flower Field.", "Find out what's making the rumbling.", "Go up to the Clear Hall, and keep it cold.", "Take the quick way out!"])); A.where = {"glitterway": ("Nergui", MO)}
    A.goal(F("done"), quiet=[F("vented"), F("rode"), F("told"), F("moths"), F("evening"), "kith.gl-mossroller", "hat.teacosy", "met.nergui", "recruited.nergui"], apart=["cosy", "grumble5"],  # the note is on open snow, but only once he has joined, which the test takes no notice of
           first={"stage": "g64", "glStar": True, "glKind": True, "chair.nan": True, "glOyun": True})
