"""The Bluedeep: the caves under Old Creaker, the glacier north of Frostmoor's camp (Part 6: open from stage g64, never before).
The deepest ice is going soft in the middle of winter and nobody knows why. Two puzzle ideas:
  sliding     on ice Lee can't stop or turn: he slides till a boulder, a wall or rough snow stops him
  the draught old brass wheels let warm air up from the springs, or freezing air down from above. Warm: pools are open water and ice
              pillars melt away. Cold: pools freeze hard enough to slide on, and the pillars grow back
  1 The Blue Door      outdoors, the glacier's foot: slide straight across a frozen pool
  2 The Slide Halls    blue ice with daylight in it: bounce from boulder to boulder
  3 The Drip Gallery   the draught wheels: freeze a pool to cross it, melt a pillar to pass it, then a lake that needs both
  4 The Feather Garden hoar frost, the old camp: a sledge that slides too; one wheel that undoes what it does
  5 The Grumble        bedrock: two wheels at once, then Old Grumble, asleep in the shaft where the cold should come down
  6 The Old Ground     earth frozen since long before there were towns, and what it has kept
True things: glaciers are squashed snow and creep downhill under their own weight; ice is about nine tenths as heavy as water, so it
floats with nine tenths of it under; thick ice looks blue because it soaks up red light first; cold air sinks. Mammoths are found in
frozen ground, not in glaciers, which never stop moving. She stays where she is."""
import company, critters  # noqa: F401
from icerooms import check, route, words, solve, find

MO, HA, DR, GA, GR, OL, FM = "gl-bd-mouth", "gl-bd-halls", "gl-bd-drip", "gl-bd-garden", "gl-bd-grumble", "gl-bd-old", "gl-frostmoor"
B = "public-godlee/battle/bd-"
FOLK = {"bd-grumble": dict(src=B + "grumble.webp", h=2.7, still=True), "bd-grumbleice": dict(src=B + "grumbleice.webp", h=2.7, still=True), "bd-moss": dict(src=B + "mossroller.webp", h=.8, still=True),
        "bd-moth": dict(src=B + "frostmoth.webp", h=1.05, still=True), "bd-wing": dict(src=B + "rimewing.webp", h=1.0, still=True), "bd-beetle": dict(src=B + "rimebeetle.webp", h=.85, still=True),
        "bd-sledge": dict(made="sledge", h=1.0), "bd-floe": dict(made="floe", h=1.5), "bd-tuya": dict(of="cs-girl1", hue=150, h=1.45)}
Q = lambda k: f"quest.bluedeep.{k}"
F = lambda k: f"bluedeep.{k}"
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
        for x, y in at(c): A.vent(f"{name}-{c}", m, x, y, warm[z], first=first)
    for h, (x, y) in [(h, p) for h in "abc" for p in at(h)]:
        fl = F(f"hatch.{h}")
        for on, col in (({"flag": fl}, "e2703a"), ({"not": fl}, "8a949e")): m.items.append(dict(pic="made/draught:" + col, x=x - .3, y=y, w=1.6, dy=.05, when=on))
        m._cover(x, y, x, y, "L"); A.thing(f"hatch-{h}", m.id, x, y, "An old iron hatch", [A.iff({"flag": fl}, A.lines(None, ["Warm air is pouring out of it."]), A.lines(None, hatch[h]) + [A.sett(**{fl: True}), A.sfx("clank"), A.toast("Warm air whooshes in. Some of the ice pillars are melting!")])])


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
    m.prop("made/routestone", x, y, 1, solid=0); m._cover(x, y, x, y, "L"); m.light(x, y, 2.4, "ffd670"); A.thing(f"stone-{name}", m.id, x, y, "A route stone", talk)


def build(A):
    G = A.G; S, sett, toast, iff, opt, choose, n, goto, fade = (G[k] for k in ("S", "sett", "toast", "iff", "opt", "choose", "n", "goto", "fade")); mood = lambda m: {"mood": m}; N = "bluedeep-nergui"
    A.place("bluedeep", "The Bluedeep", land="frostmoor", region="frost"); A.level(F("none"), []); G["cast"][N] = "Nergui"
    A.hat("teacosy", "Nergui's second-best tea cosy", "The Bluedeep: Nergui, for all four of Sarnai's pages"); A.hat("bobble", "A bobble hat older than Grandad", "The Bluedeep, across the thin ice in the Feather Garden")
    A.charm("gl-bluecoat", slot="outfit", name="Sarnai's glacier coat", hp=30, mods={"grit": 2, "nerve": 1}, note="Felt outside, fur inside. Warm coats don't make heat. They trap still air, and stop you losing yours.")
    A.charm("gl-slitgoggles", slot="charm", name="Wooden snow goggles", mods={"finesse": 2, "nerve": 1}, note="Bright snow can burn your eyes. Two thin slits let in just enough light to see by. People in the far north have made goggles like these for about two thousand years.")
    ICEWALL = dict(face="8fcbe8", top="3f7aa0", bed="4f9fc8", grade={"rock": [[150, 190, 214], .85, 1.2]}); W = {k: F("warm." + k) for k in ("gap", "bend", "lake", "fern", "one", "two")}
    K = critters.K
    for sp, fam, nm, pic, tm in (("veil-mistwing", "mistwing", "Rimewing", "bd-rimewing", "proud"), ("ice-gloamer", "gloamer", "Frostmoth", "bd-frostmoth", "gentle"), ("siege-delver", "delver", "Rime beetle", "bd-rimebeetle", "stubborn"), ("drove-cat", "reedcat", "Mossroller", "bd-mossroller", "curious")):
        critters.KINDS[sp] = K(sp, fam, nm, "", tm); critters.OWN[sp] = pic
    foe = lambda name, look, skills, hp, lv, **k: dict(name=name, look=look, skills=skills, hp=hp, level=lv, **k); FIGHT = dict(backdrop="snow", late=10)

    # ================================================================ the way there, from Frostmoor
    A.patch(FM, {(22, 0): "exit", (22, 1): "trail", (22, 2): "trail"})
    first = iff({"not": F("been")}, [sett(**{F("been"): True, **{w: True for w in W.values()}})])
    G["steps"].append({"map": FM, "at": [22, 0], "do": [iff({"stage": HERE}, [first, goto(MO, 22, 26, "up")], [n("The path up to the glacier. Not now. There are friends to look after here.")])]})
    A.person("tuya", FM, 24, 2, "bd-tuya", "Tuya", [], when={"stage": HERE}, warm=True)
    next(a for a in A.actors if a["id"] == "bluedeep-tuya")["talk"] = [iff({"flag": F("done")}, A.lines("bluedeep-tuya", ["Uncle Nergui says you found something wonderful. He won't tell me what. He just keeps smiling at his soup."]),
             A.lines("bluedeep-tuya", ["This path goes up to Old Creaker. It's a glacier. That's a river, but made of ice.", "My uncle Nergui is up there, listening to it. He says something's wrong underneath. Will you go and see?", "L:Does the glacier talk to him?", "It creaks. He writes it all down."]))]

    # ================================================================ 1. The Blue Door
    m = A.cave(MO, "The Blue Door", 46, 28, (22, 26), dark=None, open=True, px=72, face="9fd4ee", top="dcecf6", tall=3.0, grade={"rock": [[214, 230, 240], .9, 1.25]})
    m.fill(1, 8, 44, 27, "*"); m.fill(0, 8, 0, 27, "T"); m.fill(45, 8, 45, 27, "T"); m.fill(1, 27, 44, 27, "T"); m.fill(21, 27, 23, 27, "*")
    for x, y in ((1, 24), (2, 26), (3, 25), (43, 25), (44, 23), (42, 26), (1, 20), (44, 19), (1, 10), (44, 9), (12, 26), (33, 26), (37, 25)): m.put(x, y, "T")
    m.ice(m.fill(9, 11, 36, 16, "i"))
    for x0, x1 in ((6, 9), (36, 39)): m.fill(x0, 8, x1, 18, "R")
    for x in (10, 35): m.put(x, 11, "R"); m.put(x, 16, "R")
    m.fill(1, 8, 5, 12, "R"); m.fill(40, 8, 44, 12, "R")
    for i, (x, y) in enumerate(((14, 13), (18, 14), (26, 12), (31, 14))): m.prop(f"made/iceboulder:{i}", x - .12, y, 1.24, solid=0, dy=.1); m._cover(x, y, x, y, "L")
    m.items.append(dict(pic="made/icearch", x=20.6, y=8, w=4.8, dy=.3)); m.fill(22, 8, 23, 8, "*"); m.put(22, 7, "*"); m.put(23, 7, "*")
    m.prop("frostmoor/ger_b", 11, 21, 4, deep=2); m.prop("made/corerack", 16, 21, 1.6, solid=2); m.prop("made/glaciertable", 38, 21, 2.8, solid=2); m.prop("made/crates", 15, 23, 1.6)
    for x, y in ((26, 19), (30, 20), (34, 19)): m.prop("made/stake", x, y, .9, solid=1)
    m.fill(37, 23, 41, 24, "-"); m.items.append(dict(pic="made/iceberg", x=37.2, y=24, w=3.6, dy=.1)); m.prop("made/mossballs", 6, 23, 1.3, solid=1); m.decal("made/mossballs", 4.2, 21.4, .8)
    m.items.append(dict(pic="made/oldhole", x=12.6, y=9, w=1.9, dy=.1)); m.put(13, 9, "L"); m.covered.append([13, 9])
    A.door(m, [(21, 27), (22, 27), (23, 27)], (FM, 22, 1), "down")
    ask = [mood("funny"), "Ssh! Don't rush it.", "*A man in wooden goggles is staring very hard at a wall of ice as tall as a church. The wall of ice isn't doing anything.", "L:Is it... supposed to do something?", "It's MOVING! Twelve centimetres since yesterday. For a glacier, that's a gallop!",
           "Nergui. Glacier measurer. It means No Name. My mum chose it to confuse bad luck. Mostly it confuses the post.", "L:I'm Lee, and this is Charlee. How can ice move?",
           "Snow falls up there, year after year, and squashes the snow underneath into ice. When there's enough, the whole lot creeps downhill under its own weight, like very thick honey.", mood("mystery"),
           "But there's something wrong with Old Creaker. It's the middle of winter, and the caves underneath are DRIPPING. Warm air is coming up from the bottom. And there's a rumbling, all night long. I've written down four thousand ice quakes!",
           "Right at the bottom is the Old Ground. It's been frozen hard for longer than anybody can remember. My great-grandmother Sarnai went down there once. She wouldn't say what she'd found. She only said: keep it cold.",
           "L:And now it's getting warm.", "I'd go myself. But I keep falling down holes."]
    start = A.lines(N, ask) + [choose("Go down and find out what's wrong?", opt("We'll find out", [*A.lines(N, ["Splendid! The way in is the Blue Door, over the pool. It's frozen, so you can't stop and you can't turn. You just go till something stops you.", "If you get stuck, ask a route stone. Sarnai put them there. She thought of everything."]), sett(**{Q(1): True}), toast("New: ice! Walk onto it and you'll slide until something stops you.")]), opt("Not yet", A.lines(N, ["No hurry. It's a glacier."])))]
    A.person("nergui", MO, 21, 20, "bd-nergui", "Nergui", [iff({"flag": Q(1)}, A.lines(N, ["Straight across the pool! Push off from the snow, and let the ice do the rest."]), start)], when={"not": [Q(2), F("done")]}, warm=True)
    A.thing("ger", MO, 12, 21, "Nergui's ger", ["*A round felt tent. A note is pinned to the door: \"GONE TO WATCH THE GLACIER. BACK BY SPRING.\""]); A.thing("cores", MO, 16, 21, "Sticks of ice", ["*Long sticks of ice, lying in a rack. There are tiny bubbles in them.", "L:You drill them out of a glacier. Every layer is one winter's snow, and the bubbles are air from the day it was squashed shut.", "L:So you can find out what the air was like before anybody was here to breathe it. That's a time machine made of ice."])
    A.thing("table", MO, 39, 21, "A rock on a stalk", ["*A flat rock, balanced on a leg of ice like a table.", "L:The rock keeps the sun off the ice under it. All the ice round it melted, and that bit didn't. It stood in its own shade.", "*Charlee looks underneath for dinner. It isn't that sort of table."])
    A.thing("stake", MO, 30, 20, "A measuring pole", ["*Three striped poles in a row. A label says: \"ALL THREE WERE OPPOSITE THE TENT WHEN I PUT THE KETTLE ON.\" Underneath, in smaller writing: \"IN AUTUMN.\""])
    A.thing("berg", MO, 37, 23, "A little iceberg", ["*A lump of ice bobs in a pool. The water's so clear that Lee can see the rest of it, going down and down.", "L:Nine tenths of it is under the water. Water swells up when it freezes, so ice is a bit lighter than the water it came from. Just enough to float.", "L:If ice sank, ponds would freeze from the bottom up, and the fish would have nowhere to go."])
    A.thing("micesign", MO, 6, 23, "Balls of moss", ["*Fluffy green balls, all over the snow. Somebody has stuck in a sign: \"GLACIER MICE. PLEASE DON'T FEED THEM. THEY'RE MOSS.\"", "L:They're real! Moss grows right round a pebble, and then the balls roll along on the ice, a couple of centimetres a day, all going the same way. Nobody's quite sure why.", "*One of them has a bite out of it. Charlee is looking at the sky."])
    A.thing("chutehole", MO, 13, 9, "A round hole in the ice", [iff({"flag": F("done")}, A.lines(None, ["*The bottom end of the long slide. It's much too slippery to climb. Nergui has tried. There's a dent."]), A.lines(None, ["*A smooth round hole in the ice, high up, with a lump of snow under it. Cold air blows out. It's as slippery as soap.", "L:We'd never get up that. It's like the bottom of a slide."]))])
    A.door(m, [(22, 7), (23, 7)], (HA, 22, 34), "up", when={"flag": Q(1)}, shut=["*A tall blue doorway in the ice. A deep, slow rumble comes out of it.", "L:I'd better find out what this is before I go in. That man looks as if he knows."], do=[iff({"not": Q(2)}, [sett(**{Q(2): True})])])
    A.aim(m, {"not": [Q(1), F("done")]}, "There's a man staring at the glacier. Talk to him.", (21, 20)); A.aim(m, {"flag": Q(1), "not": F("done")}, "Slide across the frozen pool to the Blue Door.", (22, 8)); A.aim(m, {"flag": F("done")}, "Old Creaker is safe and cold. The path back to camp is south.", (22, 27))

    # ================================================================ 2. The Slide Halls
    m = A.cave(HA, "The Slide Halls", 46, 38, (22, 34), dark=.28, lamp=6, tall=1.9, **ICEWALL)
    m.tunnel([(22, 32), (22, 37)], 2, "*"); m.room(28, 18, 8, 3, "*"); m.room(9, 19, 6, 3, "*"); m.tunnel([(14, 19), (21, 19)], 2, "*"); m.tunnel([(29, 21), (29, 23)], 1, "*"); m.tunnel([(27, 13), (27, 16)], 1, "*"); m.tunnel([(36, 0), (36, 3)], 2, "*"); m.fill(20, 6, 21, 8, "*")
    lay(A, m, 19, 24, A1, "first"); lay(A, m, 22, 3, B1, "bounce"); m.put(22, 31, "*"); m.fill(21, 31, 23, 31, "*"); m.put(37, 3, "R")
    m.put(24, 32, "*"); stone(A, m, 24, 32, A1, "first"); m.put(28, 14, "*"); stone(A, m, 28, 14, B1, "bounce")
    A.door(m, [(22, 37), (23, 37)], (MO, 22, 9), "down"); A.door(m, [(36, 0), (37, 0)], (DR, 12, 34), "up", do=[iff({"not": Q(3)}, [sett(**{Q(3): True})])])
    for x, y in ((5, 18), (34, 19), (22, 17)): m.prop("made/frostflower", x, y, 1.5, solid=1)
    m.hang("made/icicles:3", 24, 17, 5, 2.6); m.hang("made/icicles:7", 6, 18, 5, 2.4); m.prop("made/corerack", 9, 17, 1.6, solid=2); m.prop("made/crates", 12, 18, 1.6)
    for x, y, r, c in ((22, 34, 5, "bfe8ff"), (28, 18, 6, "bfe8ff"), (9, 19, 5, "ffd9a0"), (26, 27, 7, "a8dcff"), (32, 8, 8, "a8dcff"), (36, 2, 4, "bfe8ff")): m.light(x, y, r, c)
    A.zone(m, (21, 31, 24, 34), {"not": F("whizz")}, [sett(**{F("whizz"): True}), mood("funny"), "*Inside, the ice is blue. Not a bit blue. Blue all the way down, like the middle of a marble.", "L:Ice soaks up the red part of the light first. In an ice cube you'd never notice. When it's as thick as a house, only the blue gets through.",
            "*WHOOSH! Nergui shoots past on his bottom, holding a cup of tea perfectly level.", {"say": N, "text": "\"Good afternoon!\""}, "L:Weren't you outside?", {"say": N, "text": "\"I fell down a hole! It's much the quickest way!\""}, "*His voice gets smaller and smaller. Far away there is a bump.", {"say": N, "text": "\"Didn't spill a drop!\""}, mood("")])
    wings = A.fight("rimewings", "The Rimewings", [foe("Rimewing", "bd-rimewing", ["peck", "c.gust"], 20, 2), foe("Rimewing", "bd-rimewing", ["peck", "c.gust"], 20, 2), foe("Big Rimewing", "bd-rimewing", ["peck", "c.dive"], 26, 2, back=True)], ["Rimewings! They think this is their ice.", "Birds hate a bang. What have you got that goes bang?"], "The Rimewings settle down", "Flapped at from all sides", **FIGHT)
    A.zone(m, (23, 15, 34, 20), {"not": F("wings")}, ["*Something flutters in the roof. Something else says a very rude word in Bird.", "*Three round shapes drop out of the icicles and puff themselves up in front of Lee.", "L:It's all right! We're only passing through!", "*They don't believe him.", wings([sett(**{F("wings"): True}), "*The biggest one coughs up a small icicle, looks embarrassed, and shuffles aside.", "L:Friends? Friends."])])
    for i, (x, y) in enumerate(((33, 17), (24, 20))): A.person(f"wing{i}", HA, x, y, "bd-wing", "A Rimewing", [["*It has built a nest out of icicles. It looks extremely uncomfortable, and extremely proud."], ["*The Rimewing slides three steps, falls over, gets up, and looks round to see if anyone noticed.", "L:I saw nothing."]][i], when={"flag": F("wings")}, warm=True)
    A.thing("cores2", HA, 9, 17, "Nergui's notebook", ["*A rack of ice, and a notebook. \"The top stick is from the year I was born. The bottom one fell as snow before anybody had thought of soup.\"", "*Under that: \"Slept badly. ICE QUAKE No. 3,981. It went GRRRNNNK, and then a sort of pheeeew.\"", "L:Pheeeew? What sort of ice goes pheeeew?"])
    A.find("teacup", HA, 5, 20, ["*A teacup, frozen to the floor. The tea is still in it. Lee chips it free, and finds it was standing on a pile of coins."], 25)
    page = lambda i, m, x, y, *t: A.find(f"page{i}", m, x, y, ["*A page from an old notebook, in a neat round hand.", *t], [], name="A page from Sarnai's notebook")
    page(1, HA, 20, 7, "*\"DAY 3. Measured the glacier. It has moved a hand's width since breakfast yesterday. I was overtaken by a snail. The snail looked smug. Sarnai.\"")
    A.aim(m, {"not": F("wings")}, "Slide from boulder to boulder, and find a way up.", (29, 24)); A.aim(m, None, "Bounce across the big hall to the way up.", (36, 3))

    # ================================================================ 3. The Drip Gallery
    m = A.cave(DR, "The Drip Gallery", 50, 38, (12, 34), dark=.42, lamp=5.4, tall=1.9, face="6fc4d0", top="22606e", bed="3f94b4", grade={"rock": [[120, 178, 190], .85, 1.1]})
    m.tunnel([(12, 32), (12, 37)], 2, "*"); m.room(12, 30, 6, 3, "*"); m.tunnel([(12, 19), (12, 27)], 2, "*"); m.pool(W["gap"], (12, 22, 13, 24)); m.room(12, 17, 5, 2, "*"); m.tunnel([(17, 17), (25, 17)], 1, "*"); m.fill(20, 17, 20, 17, "i"); m.pillar(W["gap"], (20, 17))
    lay(A, m, 25, 12, C1, "bend", (W["bend"], None)); m.put(24, 16, "*"); stone(A, m, 24, 16, C1, "bend", (W["bend"], None)); m.tunnel([(40, 9), (40, 11)], 1, "*"); m.room(39, 6, 8, 3, "*"); m.fill(31, 3, 33, 8, "*")
    lake = m.fill(10, 2, 30, 8, "i"); 
    for x, y in ((10, 2), (30, 2), (10, 8), (30, 8)): m.put(x, y, "R")
    m.pool(W["lake"], [p for p in lake if p not in ((10, 2), (30, 2), (10, 8), (30, 8))]); m.fill(19, 3, 21, 4, "*"); m.fill(10, 2, 10, 8, "R"); m.pool(W["lake"], (10, 5, 10, 5)); m.fill(3, 3, 9, 7, "*"); m.fill(5, 0, 6, 2, "*"); m.put(3, 3, "R"); m.put(3, 7, "R")
    for i, (x, y) in enumerate(((12, 5), (24, 7), (17, 7), (27, 3), (15, 2))): m.prop(f"made/iceboulder:{i}", x - .12, y, 1.24, solid=0, dy=.1); m._cover(x, y, x, y, "L")
    A.door(m, [(12, 37), (13, 37)], (HA, 36, 1), "down"); A.door(m, [(5, 0), (6, 0)], (GA, 8, 34), "up", do=[iff({"not": Q(4)}, [sett(**{Q(4): True})])])
    A.vent("v-gap1", m, 8, 29, W["gap"], first=["*A brass wheel on a pipe, green with age. Under it is a neat label: \"WARM / COLD. PLEASE SHUT THE DOOR. S.\"", "L:It's a draught wheel! One way lets warm air up from the springs. The other way lets freezing air down from the top.", "L:So I can melt things. Or freeze them!"]); A.vent("v-gap2", m, 9, 16, W["gap"]); A.vent("v-lake1", m, 32, 3, W["lake"]); A.vent("v-lake2", m, 4, 6, W["lake"])
    m.items.append(dict(pic="made/meltfall", x=43, y=4, w=2.4, dy=.2)); m.put(44, 4, "L"); m.covered.append([44, 4]); m.hang("made/icicles:5", 9, 29, 5, 2.6); m.hang("made/icicles:2", 35, 5, 5, 2.4)
    for x, y in ((16, 31), (8, 18), (36, 8)): m.prop("made/frostflower:b8f0ea", x, y, 1.4, solid=1)
    for x, y, r, c in ((12, 33, 4, "a8f0f0"), (12, 28, 6, "a8f0f0"), (12, 17, 5, "a8f0f0"), (35, 17, 8, "90e0f0"), (44, 3, 6, "fff6d8"), (20, 5, 9, "90e0f0"), (6, 5, 4, "a8f0f0")): m.light(x, y, r, c)
    A.zone(m, (7, 27, 17, 32), {"not": F("drip")}, [sett(**{F("drip"): True}), "*Drip. Drip. Drip-drip. Water runs down every wall. The passage ahead has turned into a pool.", "L:Nergui's right. It's the middle of winter. All this should be frozen solid."])
    A.zone(m, (13, 16, 18, 18), {"not": F("curtain"), "flag": F("drip")}, [sett(**{F("curtain"): True}), "*A pillar of ice, as thick as a tree, fills the passage to the east.", "L:The cold froze the pool, and it froze this too. What's good for the pool is bad for the pillar. Hmm! There's another wheel in here."])
    bt = A.fight("beetles", "The Rime beetles", [foe("Rime beetle", "bd-rimebeetle", ["nip", "c.sting"], 24, 2), foe("Rime beetle", "bd-rimebeetle", ["nip", "c.shell"], 28, 2)], ["Two rime beetles. Their shells are as shiny as a teapot.", "They've been under the waterfall, so they're soaking wet. What does electricity do to wet things?"], "The beetles wander off", "Bumped by beetles", **FIGHT)
    A.zone(m, (36, 4, 45, 8), {"not": F("beetles")}, ["*Sunlight! Far overhead there's a round hole in the ice, and meltwater comes tumbling down it.", "L:The sun melts a bit of the top, and the water drills its own hole, right through the glacier. It's called a moulin. That means a mill, because it roars like one.", "*Two boulders beside the waterfall stand up. They have legs.", bt([sett(**{F("beetles"): True}), "*The beetles bow politely, bump heads, and go back to being boulders."])])
    A.person("beetle", DR, 42, 7, "bd-beetle", "A Rime beetle", ["*It's polishing itself on the wet ice. Lee can see his own face in it. His face has an icicle on its nose."], when={"flag": F("beetles")}, warm=True)
    tea = [mood("funny"), "Hello! Sit down! I'd offer you a biscuit, but I've been here since lunchtime.", "L:How did you get onto an island?", "I fell down a hole. A different hole. That slab of ice over there is the ferry, and I've got the paddle, and I'm here, and it's there. It's been a very long lunchtime.", "Here, take it. Warm the lake up again and she'll float. Ice always floats. It's the only thing down here you can rely on.", "L:Do you want to come across?", "No, no. I'll find a hole."]
    A.person("nergui3", DR, 20, 3, "bd-nergui", "Nergui", [iff({"flag": F("paddle")}, A.lines(N, ["Warm the lake, then paddle over. I'll be along as soon as I've fallen down something."]), A.lines(N, tea) + [mood(""), sett(**{F("paddle"): True}), toast("Got the paddle! Now the floe needs open water.")])], when={"not": Q(4)}, warm=True)
    page(2, DR, 21, 4, "*\"DAY 9. Dropped lunch in the lake. ICE FLOATS. Water swells when it freezes, so ice is lighter than water. CHEESE SINKS. I am very hungry. Sarnai.\"")
    A.boat("floe", m, "bd-floe", (30, 5), (31, 5), (10, 5), (9, 5), {"flag": [F("paddle"), W["lake"]]}, [iff({"flag": W["lake"]}, A.lines(None, ["*A flat slab of ice, bobbing at the edge of the lake. It's big enough to stand on, but there's nothing to push it along with.", "*Somebody waves from an island in the middle. He's holding a paddle in one hand, and a cup of tea in the other.", "L:Of course he is."]), A.lines(None, ["*The slab is frozen fast in the lake. It won't budge until the water's open again."]))], name="A floe"); fl = next(a for a in A.actors if a["id"] == "bluedeep-floe")
    A.aim(m, {"flag": W["gap"], "not": F("curtain")}, "Water in the way. Is there a way to freeze it?", (9, 29)); A.aim(m, {"not": F("curtain")}, "The pool is frozen. Slide across!", (12, 20)); A.aim(m, {"not": [F("beetles"), W["gap"]]}, "An ice pillar blocks the passage. Warm it up!", (10, 16)); A.aim(m, {"not": F("beetles")}, "Go east, and find a way across the bend. The wheel changes the ice.", (40, 12))
    A.aim(m, {"flag": W["lake"], "not": F("paddle")}, "The man on the island has the paddle. How could Lee reach him?", (33, 3)); A.aim(m, {"not": F("paddle")}, "The lake is frozen. Slide to the island.", (20, 4)); A.aim(m, {"not": W["lake"]}, "Got the paddle. Now the floe needs open water.", (33, 3)); A.aim(m, None, "Ride the floe across, and go up.", (5, 2))

    # ================================================================ 4. The Feather Garden
    m = A.cave(GA, "The Feather Garden", 54, 38, (8, 34), dark=.36, lamp=6, tall=1.9, face="c4cdf2", top="5e6aa0", bed="7a94d8", grade={"rock": [[186, 192, 226], .85, 1.2]})
    m.tunnel([(8, 32), (8, 37)], 2, "*"); m.room(10, 28, 8, 3, "*"); m.tunnel([(17, 29), (21, 29)], 1, "*"); m.tunnel([(21, 29), (21, 32)], 1, "*"); m.tunnel([(21, 32), (28, 32)], 1, "*"); m.put(28, 31, "*")
    lay(A, m, 24, 21, D1, "sledge") ; m.tunnel([(35, 18), (35, 20)], 1, "*"); m.room(37, 14, 11, 4, "*"); m.tunnel([(8, 16), (27, 16)], 1, "*"); m.tunnel([(8, 15), (8, 15)], 1, "*")
    lay(A, m, 4, 5, M1, "fern", (W["fern"], None)); m.fill(2, 10, 3, 12, "*"); m.tunnel([(19, 0), (19, 4)], 1, "*"); m.tunnel([(18, 0), (18, 2)], 1, "*")
    m.put(27, 31, "*"); stone(A, m, 27, 31, D1, "sledge", done="set.bluedeep-sledge", after=["*\"Well pushed,\" says the scratching on the back. She thought of everything."]); m.put(9, 15, "*"); stone(A, m, 9, 15, M1, "fern", (W["fern"], None))
    A.gate(m, 35, 22, 1, "slabdoor", shut={"not": "set.bluedeep-sledge"}, pic="made/icedoor"); A.shoved("sledge", m, 31, 26, "bd-sledge", (24, 28), ["*The slab sinks under the sledge. Somewhere a chain rattles, and the door of ice slides up into the roof.", "L:It needed something heavy. Good old sledge!"], name="An old sledge", hint="Walk into it and keep walking to push it. On ice it won't stop till something stops it, just like Lee."); next(i for i in m.look["decals"] if i[0] == "made/plate")[0] = "made/slab"
    A.door(m, [(8, 37), (9, 37)], (DR, 5, 1), "down"); A.door(m, [(18, 0), (19, 0)], (GR, 10, 42), "up", do=[iff({"not": Q(5)}, [sett(**{Q(5): True})])])
    m._cover(9, 27, 9, 27, "F"); m.items.append(dict(pic="made/stove", x=8.7, y=27, w=1.6, dy=.05)); m.light(9, 27, 6, "ffb860"); A.thing("rest-garden", GA, 9, 27, "Sit by the stove", A.lines(None, ["*An iron stove, a kettle and two old cushions: Sarnai's camp. Nergui keeps it lit. Lee and Charlee get warm right down to their toes and their claws."]) + [{"heal": True}, toast("Everyone feels better. Game saved.")])
    m.prop("made/crates", 12, 26, 1.8); m.prop("frostmoor/ger_a", 3, 27, 3.4, deep=2); m.prop("made/corerack", 14, 27, 1.6, solid=2)
    A.person("nergui4", GA, 11, 29, "bd-nergui", "Nergui", [iff({"flag": F("beat")}, A.lines(N, ["It's gone quiet. No more ice quakes. What did you DO?"]), A.lines(N, ["There you are! What kept you? I fell down a lovely hole. Straight here. Landed on a cushion.", "This was Sarnai's camp. She came all this way with a sledge, a stove and forty pounds of cheese.", "L:Why would you bring forty pounds of cheese?", "That's what makes it science.", "The door past the ice hall won't open. There's a slab, and it wants something heavy. I tried sitting on it. Not enough lunch."]))], when={"flag": Q(4), "not": F("done")}, warm=True)
    for i, (x, y, c) in enumerate(((29, 13, "cfeaff"), (33, 11, "e6d8ff"), (40, 11, "cfeaff"), (45, 14, "ffe0f0"), (31, 16, "e6d8ff"), (42, 17, "cfeaff"), (36, 11, "ffe0f0"), (4, 29, "e6d8ff"))): m.prop("made/frostflower:" + c, x - .3, y, 1.7, solid=1)
    for x, y, r, c in ((8, 34, 4, "d8d8ff"), (32, 26, 8, "c8d0ff"), (37, 14, 9, "e8dcff"), (14, 10, 9, "c8d0ff"), (19, 2, 4, "d8d8ff"), (48, 4, 4, "e8dcff"), (3, 11, 3, "e8dcff")): m.light(x, y, r, c)
    m.fill(34, 14, 39, 14, "o"); A.zone(m, (30, 13, 44, 17), {"not": F("feathers")}, [sett(**{F("feathers"): True}), mood("wonder"), "*Lee stops. The whole cave is full of flowers. White ones, taller than he is, and every petal is a feather of ice.", "L:Hoar frost. When the air's cold and still, the damp in it turns straight into ice, without ever being water. It grows like a plant, but it isn't one.", "*Charlee holds his breath, in case he breaks it.", mood("")])
    moths = A.fight("moths", "The Frostmoths", [foe("Frostmoth", "bd-frostmoth", ["c.glim", "nip"], 24, 2), foe("Frostmoth", "bd-frostmoth", ["c.glim", "c.sting"], 24, 2), foe("Queen Frostmoth", "bd-frostmoth", ["c.glim", "c.gust"], 34, 3, back=True)], ["Frostmoths! They'll throw glitter in your eyes.", "They're cold already, so make them hot. Hot after cold makes a thermal crack."], "The moths dance away", "Glittered all over", **FIGHT)
    A.thing("queen", GA, 40, 13, "The tallest flower", [iff({"flag": F("moths")}, A.lines(None, ["*The tallest flower in the garden. A frostmoth is asleep on it, with its wings folded like a letter."]), [*A.lines(None, ["*The tallest flower in the garden. One of its petals opens. It has eyes on.", "*The petals are WINGS. Lee has just prodded a queen."]), choose("The Queen Frostmoth looks cross.", opt("Ready, Charlee?", [moths([sett(**{F("moths"): True}), "*The Queen shakes herself, and a purse drops out of the flower. It's been stuck in there for years, and it's been tickling her.", "L:So THAT's why she was cross."]), iff({"flag": F("moths")}, A.gives([60, "gl-slitgoggles"]))]), opt("Back away slowly", A.lines(None, ["L:Sorry, Your Majesty."])))])], look="bd-moth")
    A.wild(GA, "snow", 15, ["ice-gloamer", "veil-mistwing"], "gl-spar6")
    A.thing("moss", GA, 46, 15, "A ball of moss", [*A.lines(None, ["*A glacier mouse: a round, fluffy ball of moss. Lee crouches down for a better look.", "*It sneezes."]), choose("It's shivering.", opt("Warm it with your breath", [*A.lines(None, ["*Lee cups his hands round it and breathes out, slowly. Two yellow buttons pop up. Then two eyes. Then a very small smile.", "L:You're not moss at all! You're somebody!", "*It rolls once round his boots, bumps into Charlee's nose, and stays there."]), {"kith": {"species": "drove-cat", "level": 14, "id": "gl-mossroller", "name": "Roly", "temperament": "curious"}}, toast("Roly the mossroller joins! Menu > Party: choose a critter to travel with Lee.")]), opt("Leave it to sleep", A.lines(None, ["*Lee tiptoes away. It sneezes again."])))], look="bd-moss", when={"not": "kith.gl-mossroller"})
    m.room(47, 5, 4, 1, "*"); m.fill(45, 7, 49, 9, "-"); m.fill(46, 10, 48, 10, "*"); thin = [(47, 9), (47, 8), (47, 7)]; A.crumble(m, thin, "Crack! The thin ice breaks up behind him!"); m.items[:] = [{**i, "pic": "made/thinice"} if i["pic"] == "made/rotplank" else i for i in m.items]
    m.fill(41, 5, 43, 5, "*"); m.put(41, 6, "*"); A.drop(m, [(41, 6)], (41, 10), "L:Down we go!"); m.put(41, 10, "*")
    A.find("bobble", GA, 48, 4, ["*Somebody has hung a hat on an icicle, and forgotten it for about a hundred years. It's frozen as stiff as a bucket.", "L:Loughlan won't mind. He can thaw it."], "hat.bobble", name="A hat on an icicle"); A.thing("thinsign", GA, 45, 11, "A little sign", ["*\"THIN ICE. It will hold you once. Don't dawdle. S.\"", "L:The way back must be over that ledge."])
    page(3, GA, 2, 11, "*\"DAY 14. All the wheels are in. Cold air is heavy, so it sinks down the big shaft by itself, right to the bottom. Nothing could possibly block a hole that size. Sarnai.\"", "L:Hmm.")
    A.aim(m, {"not": "set.bluedeep-sledge"}, "The door needs something heavy on the slab. Push the sledge across the ice.", (29, 32)); A.aim(m, {"not": Q(5)}, "Go through the frost flowers, and along to the fern hall. Its way up is in the top corner.", (8, 15)); A.aim(m, None, "The way up is at the top of the fern hall.", (19, 5))

    # ================================================================ 5. The Grumble
    m = A.cave(GR, "The Grumble", 54, 46, (10, 42), dark=.62, lamp=5.4, tall=1.9, face="6c7484", top="2c323e", bed="4a6a84", grade={"rock": [[120, 126, 140], .7, .95], "cavefloor": [[128, 132, 142], .6, .95]}); o = "o"
    m.tunnel([(10, 41), (10, 45)], 2, o); m.room(11, 38, 7, 3, o); m.tunnel([(11, 34), (11, 36)], 1, o); lay(A, m, 6, 24, F1, "double", (W["one"], W["two"]), floor=o); m.tunnel([(22, 20), (22, 23)], 1, o); m.room(14, 17, 8, 3, o); m.tunnel([(20, 19), (37, 19)], 2, o); m.tunnel([(37, 17), (37, 18)], 1, o)
    lay(A, m, 26, 4, G1, "hall", hatch={"a": ["*It's rusted shut. Lee hangs on the handle. Charlee hangs on Lee. CLUNK."], "b": ["*One good kick, and it squeals open. Warm air, and a smell of old pennies."], "c": ["*The wheel spins, and warm air comes roaring up from the springs."]}, floor=o); m.put(39, 4, o); m.tunnel([(39, 0), (39, 3)], 1, o)
    m.put(12, 35, o); stone(A, m, 12, 35, F1, "double", (W["one"], W["two"])); m.put(36, 18, o); stone(A, m, 36, 18, G1, "hall")
    A.door(m, [(10, 45), (11, 45)], (GA, 19, 1), "down"); A.door(m, [(39, 0)], (OL, 8, 26), "up", do=[iff({"not": Q(6)}, [sett(**{Q(6): True})])])
    m.prop("made/hotspring", 8, 16, 2.8, solid=3); m.light(9, 16, 4, "8ff0e8")
    for x, y, r, c in ((10, 42, 4, "c8d8ff"), (12, 37, 5, "ffd9a0"), (17, 28, 8, "9fc4ea"), (17, 17, 6, "c8d8ff"), (30, 19, 5, "c8d8ff"), (38, 10, 11, "9fc4ea"), (39, 4, 5, "e0ecff")): m.light(x, y, r, c)
    for h, (x, y) in dict(a=(36, 4), b=(26, 9), c=(49, 12)).items(): m.light(x, y, 4, "ff9a50", {"flag": F(f"hatch.{h}")})
    for x, y, w in ((8, 39, 3), (14, 36, 2.4), (11, 18, 3), (17, 15, 2.6), (24, 19.3, 3), (31, 19.4, 3)): m.decal("made/scratches", x, y, w)
    for i, (x, y) in enumerate(((6, 37), (17, 39), (20, 15), (8, 18))): m.prop(f"made/iceboulder:{i}", x - .1, y, 1.2, solid=1)
    A.zone(m, (6, 35, 16, 41), {"not": F("rock")}, [sett(**{F("rock"): True}), mood("mystery"), "*The floor isn't ice any more. It's bare black rock, scratched with long lines, all going the same way.", "L:We're right underneath! The glacier drags stones along the bottom, and they scratch the ground. It's the biggest sheet of sandpaper in the world.", "*GRRRRRNNNNNNNK. The whole cave shakes. Little stones hop on the floor. Pheeeeeeew."])
    A.thing("hair", GR, 18, 16, "Something in the wall", ["*A single hair, sticking out of a crack in the rock. It's reddish brown, thick, and longer than Lee's arm.", "L:It's not Charlee's. It's not a yak's. It's not anybody's.", "*Charlee sniffs it. His tail goes very slowly from side to side. It smells of a very long time ago."])
    page(4, GR, 22, 16, "*\"DAY 20. I have been to the bottom. I found HER. I shan't write down who. You'll have to go and look, like I did. Go quietly. Sarnai.\"")
    A.thing("spring", GR, 9, 16, "A warm pool", ["*Warm water, bubbling up from deep in the ground. This is where the warm air comes from.", iff({"flag": F("beat")}, A.lines(None, ["*It smells faintly of wet Grumble."]), A.lines(None, ["L:There's always been warm air down here. So why is it winning now? What's happened to the cold?"]))])
    boss = A.fight("grumble", "Old Grumble", [foe("Old Grumble", "bd-grumble", ["maul", "c.boom", "c.horns", "c.fog"], 88, 3)], ["Old Grumble has been woken up. He is NOT a morning person.", "He's dripping wet from the thaw. What does Frost spray do to wet things?"], "Old Grumble is properly awake", "Flattened by a yawn", boss=True, **FIGHT)
    hatches = {"flag": [F("hatch.a"), F("hatch.b"), F("hatch.c")]}
    seen = [mood("funny"), "*GRRRRRNNNNNNNK, goes the thing in the doorway. Pheeeeeew.", "L:That's not an ice quake. That's a SNORE.", "*A huge shaggy critter is jammed in the bottom of the big shaft like a cork in a bottle. He's fast asleep, and covered in ice.", "L:He must have crawled in for a nap, and frozen there! The cold can't get past his bottom. That's why everything's melting!", "*Lee knocks on the ice. Bonk, bonk. He doesn't even twitch.", mood(""), "L:We'll have to thaw him out. There are three old hatches round this hall. If I open all three, the warm air should do it.", sett(**{F("seen"): True}), toast("Open the three hatches round the hall.")]
    A.person("grumble", GR, 39, 4, "bd-grumbleice", "Something enormous", [iff({"flag": F("seen")}, A.lines(None, ["*Bonk, bonk. The ice is as thick as a door. He snores on.", "L:All three hatches. Then he'll come loose."]), A.lines(None, seen))], when={"not": [F("beat"), F("loose")]}, warm=True)
    A.zone(m, (26, 4, 50, 16), {**hatches, "not": [F("loose")]}, [sett(**{F("loose"): True, F("seen"): True}), "*Warm air roars in from three sides. Drip. Drip. CRACK! A sheet of ice slides off the big critter and smashes on the floor.", "*The snoring stops.", "L:Uh-oh."])
    A.person("grumble2", GR, 39, 4, "bd-grumble", "Old Grumble", [mood("heroic"), *A.lines(None, ["*One eye opens. Then the other. He's been asleep for three weeks, he's soaking wet, and somebody has opened all the windows."]), choose("Old Grumble puts his head down.", opt("Ready, Charlee?", [boss([sett(**{F("beat"): True}), "*Old Grumble stops. He blinks. Then he gives the longest yawn in the history of yawns, and an icicle falls out of his ear.", "L:You had ice in your ears! No wonder you were grumpy.", "*He shakes himself, squeezes out of the shaft with a pop, and plods off towards the warm pool.", mood("wonder"), "*And behind him, down the shaft, comes the cold. It pours past Lee's knees like water: clean, sharp, freezing air, going down into the dark where it belongs.", toast("The shaft is open! The way down is north.")])]), opt("Give him a minute", A.lines(None, ["*He's still working out which way up he is."])))], when={"flag": F("loose"), "not": F("beat")}, warm=True)
    A.person("grumble3", GR, 12, 16, "bd-grumble", "Old Grumble", ["*Old Grumble is sitting in the warm pool, up to his chin. He's humming. It makes ripples.", "L:That's a much better place for a nap."], when={"flag": F("beat")}, warm=True)
    A.person("nergui5", GR, 15, 38, "bd-nergui", "Nergui", [iff({"flag": F("beat")}, A.lines(N, ["Snoring? Four thousand ice quakes, and every one of them was SNORING?", "*He turns to the front of his notebook and starts crossing things out."]), A.lines(N, ["Did you feel that? Ice quake number four thousand, one hundred and twelve! Magnificent!", "L:It went pheeeew at the end.", "They all do. I'm writing a paper about it."]))], when={"flag": Q(5), "not": F("done")}, warm=True)
    A.aim(m, {"not": F("seen")}, "Two wheels now, and two lots of ice. Find out what's making that noise!", (22, 24)); A.aim(m, {"not": F("loose")}, "Open the three hatches round the hall, to thaw the sleeper out.", (37, 16)); A.aim(m, {"not": F("beat")}, "He's awake. Talk to him. Carefully.", (39, 5)); A.aim(m, None, "The cold is flowing again. Follow it north, down to the Old Ground.", (39, 1))

    # ================================================================ 6. The Old Ground
    m = A.cave(OL, "The Old Ground", 42, 30, (8, 26), dark=.6, lamp=6, tall=2.4, face="8a6a4c", top="3a2c22", bed="6a5a48", grade={"rock": [[150, 118, 88], .8, .95], "cavefloor": [[150, 122, 94], .7, .9]}, px=72)
    m.tunnel([(8, 24), (8, 29)], 2, o); m.room(9, 22, 5, 3, o); m.tunnel([(13, 21), (17, 21)], 2, o); m.tunnel([(16, 16), (16, 21)], 2, o); m.room(22, 14, 13, 4, o); m.fill(15, 11, 27, 12, o); m.room(35, 21, 4, 3, o); m.tunnel([(33, 15), (33, 19)], 2, o)
    m.items.append(dict(pic="made/mammoth", x=16.2, y=10, w=10, dy=.45)); m.items.append(dict(pic="made/frostveil", x=16.2, y=10, w=10, dy=.45, when={"flag": F("cold")}))
    A.door(m, [(8, 29), (9, 29)], (GR, 39, 1), "down")
    for x, y, w in ((5, 21, 1.3), (11, 20, 1.1), (30, 12, 1.4)): m.items.append(dict(pic="made/wedge", x=x, y=y - 1, w=w, dy=-.5))
    for x, y, r, c in ((8, 26, 4, "e8d0a8"), (9, 22, 5, "e8d0a8"), (21, 9, 9, "a8e4ff"), (32, 14, 4, "ffd9a0"), (35, 21, 5, "ffd9a0")): m.light(x, y, r, c)
    A.zone(m, (4, 19, 14, 26), {"not": F("ground")}, [sett(**{F("ground"): True}), "*The ice stops. Here the walls are earth: brown and grey, and hard as brick, with tiny roots still in it.", "L:This isn't the glacier. It's the ground underneath. It's been frozen for thousands and thousands of years. It's called permafrost.", "*There's no wind, and no drip, and no rumble. Lee finds that he's whispering."])
    A.zone(m, (15, 11, 28, 16), {"not": F("her")}, [sett(**{F("her"): True}), mood("wonder"), "*A wall of clear, dark ice, as tall as a house. Lee holds up his lamp.", "*There's a shape in it. It's bigger than a boulder. It's bigger than a ger.", "*Long brown hair, hanging down to the ground. A high, round head. Two great white tusks, curling like a ribbon.", "L:Charlee. It's a mammoth.", "*Charlee sits down. He doesn't make a sound.", "*She looks as if she's asleep. She isn't. She died a very, very long time ago. But the cold has kept every hair.",
            "L:She was never in the glacier. Glaciers are always moving. It would have carried her away. She must have lain down by a pond, one autumn, and the pond froze, and the mud covered it, and it never thawed again. Not once.", "L:That's who Sarnai found.", "*A drop of water runs down the ice, past her closed eye.", "L:It's still too warm in here. If she thaws, there'll be nothing left of her. Charlee, we've got to shut the warm air out!", toast("Turn the great wheel to COLD, at the far end.")])
    A.thing("m-hair", OL, 17, 11, "Her coat", ["*Long hairs on the outside, as thick as fishing line, and soft woolly fur underneath.", "L:Two coats, one on top of the other. And under that, fat as thick as my hand is wide. She'd have been warm in a blizzard."], when={"flag": F("her")}); A.thing("m-tummy", OL, 20, 11, "Her tummy", ["L:In frozen mammoths, people have found their last meal, still inside. Grass, and moss, and buttercups. So we know there were buttercups here once, where there's only ice.", "*Lee tries to imagine it. A wide green plain, all yellow with flowers, and a mammoth having lunch."], when={"flag": F("her")})
    A.thing("m-ear", OL, 23, 11, "Her ear", ["*Her ear is tiny: not much bigger than Lee's two hands.", "L:Elephants in hot countries have huge ears, to cool themselves down. She needed to keep her heat in. So: little ears."], when={"flag": F("her")}); A.thing("m-tusk", OL, 25, 11, "Her tusks", ["L:A tusk grows a new layer every single day, like the rings in a tree. You can read it. How old she was. Good summers and hungry winters.", "L:The layers even hold a trace of the places where she ate. Scientists read one mammoth's whole life that way, and drew a map of everywhere he'd ever walked."], when={"flag": F("her")})
    m._cover(33, 13, 33, 13, "L")
    for on, c in (({"flag": F("cold")}, "4aa8e0"), ({"not": F("cold")}, "e2703a")): m.items.append(dict(pic="made/draught:" + c, x=32.4, y=13, w=2.2, dy=.05, when=on))
    A.thing("great", OL, 33, 13, "The great wheel", [iff({"flag": F("cold")}, A.lines(None, ["*It's turned as far as it will go. COLD, says the brass. The cold is staying."]), [mood("tender"), *A.lines(None, ["*The biggest wheel of all, with one word cut into the brass: COLD. Lee takes hold. Charlee takes hold of Lee.", "*It turns. Somewhere below, a door swings shut on the warm. The new cold air comes creeping down from the shaft, and settles.", "*The drop of water stops, half way down the ice. Then the frost comes. It spreads across the wall in ferns and feathers, and all round her it goes still.", "L:There. You can stay just as you are."]), sett(**{F("cold"): True}), toast("She's safe. The Old Ground is frozen hard again.")])], when={"flag": F("her")})
    A.person("nergui6", OL, 21, 14, "bd-nergui", "Nergui", [mood("tender"), *A.lines(N, ["*Nergui is standing in front of the ice. He's taken off his hat. He doesn't say anything for a long time."]), iff({"flag": F("told")}, A.lines(N, ["I think I'll stay with her a little while. Sarnai left something for you, round the corner."]), [*A.lines(N, ["So this is who she meant. Keep HER cold.", "L:Should we get her out?", "She's safe here. Out there she'd be gone in days. We can learn from her without moving her at all. A drawing. A measurement. One hair that's fallen out by itself.", "And next year I'll come back, and say good morning, and she'll still be here. Thank you, Lee.", "There's a chest round the corner with my great-grandmother's name on it. I think it's been waiting for you."]), sett(**{F("told"): True})])], when={"flag": F("cold"), "not": F("done")}, warm=True)
    for on, s_ in (({"flag": F("chest")}, "1"), ({"not": F("chest")}, "0")): m.items.append(dict(pic="made/oldchest:" + s_, x=35.7, y=20, w=1.6, dy=.05, when=on))
    m._cover(36, 20, 36, 20, "L"); A.thing("chest", OL, 36, 20, "Sarnai's chest", [iff({"flag": F("chest")}, A.lines(None, ["*Empty now, except for a smell of cheese."]), [iff({"flag": F("cold")}, [mood("triumph"), *A.lines(None, ["*A red chest, and a card in a neat round hand.", "*\"FOR WHOEVER KEPT HER COLD. It's a good coat. Wear it, don't frame it. Sarnai.\"", "*Under the card is a long blue coat, with fur inside as soft as a kitten. And under the coat, wrapped in a sock, is the rest of the expedition's money."]), sett(**{F("chest"): True}), *A.gives(["gl-bluecoat", 200])], A.lines(None, ["*A red chest with SARNAI painted on it. There's a card: \"Not yet. Is she cold enough?\""]))])], when={"flag": F("her")})
    m.prop("made/sledge", 37, 23, 1.8, solid=0); m._cover(37, 23, 38, 23, "L")
    out = [*A.lines(None, ["*Lee sits at the front. Charlee sits on Lee. The runners tip over the edge...", mood("heroic"), "*WHEEEEEEEEEEEE!", "*Left! Right! Round, and round, and up the wall, and through a waterfall, and past two very surprised beetles!", "*Charlee's ears stream out behind him like two flags."]), sett(**{F("done"): True, F("rode"): True}), goto(MO, 13, 10, "down"), G["run"]("bd.finale")]
    again = [*A.lines(None, ["*WHEEEEEEEEEEE!"]), goto(MO, 13, 10, "down")]
    A.thing("chute", OL, 37, 23, "Sarnai's other sledge", [iff({"flag": F("chest")}, [*A.lines(None, ["*A sledge, on the edge of a smooth round tunnel of ice. It goes down, and down, and there's a speck of daylight at the bottom. A label says: \"QUICK WAY OUT. HOLD ON TO YOUR HAT.\""]), choose("Ride it out?", opt("Hold on tight!", [iff({"flag": F("done")}, again, out)]), opt("Not yet", []))], A.lines(None, ["*A sledge, on the edge of a smooth round tunnel of ice. It goes all the way down to daylight.", "L:That's our way out. But we're not finished here."]))], when={"flag": F("her")})
    m.light(38, 23, 3, "d8f0ff"); A.aim(m, {"not": F("her")}, "It's very quiet. Go and see what Sarnai found.", (21, 13)); A.aim(m, {"not": F("cold")}, "Turn the great wheel to COLD, before she thaws.", (33, 14)); A.aim(m, {"not": F("chest")}, "She's safe. Open Sarnai's chest, round the corner.", (36, 21)); A.aim(m, None, "The sledge is the quick way out.", (37, 24))

    # ================================================================ the end
    S["bd.finale"] = [mood("funny"), *A.lines(N, ["*The sledge shoots out of the ice, over the pool, and stops in a snowdrift with a FLUMP. Two floppy ears stick out of the top.", "What kept you?", "*Nergui is sitting beside the hole with a fresh cup of tea.", "L:You were BEHIND us!", "I fell UP a hole. Don't ask me how. I'm writing a paper about it."]), mood("tender"),
        *A.lines(N, ["*He looks up at the great blue wall. It creaks, very softly.", "Hear that? No more dripping. No more snoring. That's the sound of a happy glacier.", "Not everyone who finds a treasure knows to leave it where it is. She'd have liked you, my great-grandmother."]), mood("triumph"), toast("The Bluedeep is finished! Go back whenever you like."), {"sfx": "ding"}]
    pages = [f"found.bluedeep.page{i}" for i in range(1, 5)]; cosy = [*A.lines(N, ["All four of her pages! You found all of them! Then you must have this. It's my second-best tea cosy. I'm told you know somebody who wears them.", "L:He'll never take it off."]), *A.gives("hat.teacosy")]
    chat = [*A.lines(N, ["I've been reading about mammoths. Do you know what the babies ate?", "L:Milk?", "Milk. And their mum's poo. Baby elephants do it too! It gives them the right sort of tiny bugs in the tummy, so they can digest grass.", "*Charlee looks, for once, a little bit shocked."])]
    A.recruit("nergui", "Nergui", "Glacier measurer", "back", ["r.frost", "r.orders"], "scout", "bd-nergui", ("scholar", ["wits", "grit"], ["finesse"]))
    tail = iff({"flag": "chair.nan"}, [choose("Ask Nergui to join the lighthouse?", opt("Come with us!", [*A.lines(N, ["A lighthouse? Does it move?", "L:No.", "Not even a LITTLE bit? ...I'd better come and check."]), sett(**{"met.nergui": True}), toast("Nergui joins the lighthouse! Menu > Party: choose who travels with Lee.")]), opt("Not just now", []))], A.lines(N, ["If you ever have a home with room for a man and a kettle, come and find me."]))
    A.person("nergui7", MO, 15, 10, "bd-nergui", "Nergui", [iff({"flag": pages, "not": "hat.teacosy"}, cosy, []), *chat, tail], when={"flag": F("done"), "not": ["met.nergui", "recruited.nergui"]}, warm=True)
    A.thing("cosy", MO, 11, 23, "A note for Lee", [iff({"flag": pages}, cosy, A.lines(None, ["*\"LEE. If you ever find all four of Sarnai's pages, there's a present in it for you. N. (No Name)\""]))], when={"flag": [F("done"), "met.nergui"], "not": "hat.teacosy"})
    A.quests.append(dict(id="bluedeep", name="The Bluedeep", giver=N, steps=["Slide across the frozen pool to the Blue Door, north of Frostmoor's camp.", "Bounce up through the Slide Halls.", "Use the draught wheels to get through the Drip Gallery.", "Find a way through the Feather Garden.", "Find out what's making the rumbling.", "Go down to the Old Ground, and keep it cold.", "Take the quick way out!"])); A.where = {"bluedeep": ("Nergui", MO)}
    A.goal(F("done"), quiet=[F("vented"), F("rode"), F("told"), F("moths"), "kith.gl-mossroller", "hat.teacosy", "met.nergui", "recruited.nergui"],
           starts=[["the day the hounds are lost", {"stage": "g64", "glStar": True, "glKind": True, "chair.nan": True, "glOyun": True}], ["years later", {"stage": "g110", "glStar": True, "glKind": True, "chair.nan": True}]])
