"""The Hurtlestone Mine, in the hills an hour above Clanghammer (Part 3 on: open from g35, never before). A copper mine with no
roof: a mountain railway in the sunshine, where the carts run by themselves, and one of them has a man in it who can't get off.
Mathew, 22 December: "different vibrant places", so every map is in the open and none looks like another. One puzzle idea, points:
throw a lever and a cart, or Lee himself, goes the other way.
  1 Hurtlestone Halt      a painted station on a heather moor. One lever, one fork: left to the hay, right to the mine
  2 The Red Canyon        trestles over a turquoise river, and a jump. The lever for the second fork is at the end of the first
  3 The Copper Falls      mint-green terraces, a track through a waterfall. A cart sent off by itself: empty a bridge, full a weight
  4 Wheelwater Meadow     buttercups and a great wheel. Points for water: the river can turn the wheel or fill the lift, not both
  5 The Crystal Hollow    a bowl of giant crystals with the sun pouring in. All of it together, to send the runaway into the hay
  6 The Summit            snow, sky, and the Weighmaster: make a cart weigh exactly eight. Then ride the whole line home, downhill
The bell always brings a cart home empty, every map is set back as Lee leaves it, and from anywhere there is a way back.
True things: flanged wheels; copper goes green in damp air; a litre of water weighs a kilogram, which is how water-balance lifts
work; fireflies are beetles; amethyst is quartz coloured by a little iron; sand is mostly quartz; a balance; frost splits rock
because ice takes up more room than water; a rainbow is always on the side of the sky away from the sun."""
import math, os, sys
import critters
from rifts import after

HA, LA, GR, WH, GL, WE, CH = "gl-hs-halt", "gl-hs-lamps", "gl-hs-green", "gl-hs-wheel", "gl-hs-glitter", "gl-hs-weigh", "gl-clanghammer"
F = lambda k: f"hurtle.{k}"
Q = lambda k: f"quest.hurtle.{k}"
FOLK = {"hs-winnie": dict(of="rc-moss", hue=185, light=.8, h=1.45, head=.27, skin=228, wear=("stationcap", .47, .045, .5)), "hs-magnus": dict(of="rc-pike", hue=265, light=.85, head=.29, wear=("lamphat", .43, .035, .56), grey=(.1, .29), battle=True),
        "hs-magcart": dict(made="magcart", h=1.9), "hs-cart": dict(made="hcart", h=1.25), "hs-cartfull": dict(made="hcart:stone", h=1.4), "hs-lift": dict(made="liftcar", h=1.7),
        "hs-moth": dict(src="public-godlee/battle/gl-lampmoth.webp", h=.9, still=True), "hs-express": dict(made="hcart:express", h=1.3), "hs-block": dict(made="chock", h=1.45), "hs-weigh": dict(src="tools/godlee/props/hurtle/gl-weighmaster.webp", h=4.6, still=True), "hs-weigh2": dict(src="tools/godlee/props/hurtle/gl-weighmaster-happy.webp", h=4.6, still=True)}
SIDE = {(0, -1): "n", (0, 1): "s", (-1, 0): "w", (1, 0): "e"}


class Rails:
    """The track of one map. Nobody walks on it: rule one of the railway."""
    def __init__(s, A, m): s.A, s.m, s.links, s.forks, s.gaps = A, m, {}, {}, set()
    def lay(s, *pts, ground="o", gap=()):
        t = [pts[0]]
        for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
            assert x0 == x1 or y0 == y1, (s.m.id, "track runs straight", x0, y0, x1, y1)
            while (x0, y0) != (x1, y1): x0 += (x1 > x0) - (x1 < x0); y0 += (y1 > y0) - (y1 < y0); t.append((x0, y0))
        s.gaps |= set(gap)
        for i, (x, y) in enumerate(t):
            if (x, y) not in s.links:
                s.links[(x, y)] = set()
                if s.m.g[y][x] != "-": s.m.put(x, y, ground); s.m._cover(x, y, x, y, "L")
            for j in (i - 1, i + 1):
                if 0 <= j < len(t): s.links[(x, y)].add(SIDE[(t[j][0] - x, t[j][1] - y)])
        return t
    def fork(s, at, flag, came, off, on): s.forks[at] = (flag, came, off, on)  # points: from side `came` to side `off`, or to `on` while the flag is set
    def buffer(s, x, y): s.m.items.append(dict(pic="made/buffer", x=x, y=y, w=1, dy=.1))
    def draw(s):
        for (x, y), sides in sorted(s.links.items()):
            if (x, y) in s.gaps: continue
            if s.m.g[y][x] == "-": s.m.decal("made/trestle", x - .1, y - .05, 1.2)
            if (x, y) in s.forks:
                f, c, off, on = s.forks[(x, y)]
                for pic, w in ((f"{c}{off}-{c}{on}", {"not": f}), (f"{c}{on}-{c}{off}", {"flag": f})): s.m.items.append(dict(pic="made/switch:" + pic, x=x, y=y, w=1, dy=0, when=w, flat=True))
                continue
            o = sorted(sides); pairs = {1: [o * 2], 2: [o]}.get(len(o)) or [[a, b] for a, b in (("n", "e"), ("s", "e"), ("n", "w"), ("s", "w"), ("w", "e")) if a in sides and b in sides]
            for a, b in pairs: s.m.decal("made/rail:" + (a + b if a != b else {"w": "we", "e": "we", "n": "ns", "s": "ns"}[a]), x, y, 1)


def dress(A, m, spots, seed, *pics, on="o,%*"):
    """Scatters small painted things over bare floor, so no stretch of it is empty and nothing repeats in rows. pics: (picture, width, how many times as likely)."""
    import random
    r = random.Random(seed); busy = {(a["x"], a["y"]) for a in A.actors if a["map"] == m.id} | {(x, y) for x0, y0, x1, y1 in m.look.get("paved", []) for y in range(y0, y1 + 1) for x in range(x0, x1 + 1)} | {tuple(c) for c in m.covered}; bag = [p for p in pics for _ in range(p[2])]
    floor = [(x, y) for y in range(1, m.h - 1) for x in range(1, m.w - 1) if m.g[y][x] in on and (on != "R" or all(m.g[min(m.h - 1, y + j)][x + i] == "R" for i in (0, 1) for j in range(5))) and all((x + i, y + j) not in busy and m.g[y + j][x + i] in on for i in (-1, 0, 1) for j in (0, 1))]; r.shuffle(floor); put = []
    for x, y in floor:
        if len(put) >= spots: break
        if any(abs(x - a) + abs(y - b) < 3 for a, b in put): continue
        pic, w, _ = r.choice(bag); put.append((x, y)); m.look["decals"].insert(0, [pic, round(x + r.uniform(-.3, .3), 2), round(y + r.uniform(-.2, .3), 2), round(w * r.uniform(.8, 1.2), 2)])


def sky(m, letter, cap, tint=None, shells=False):
    """The floor of an open-air map: what the ground is, and what grows on top of the cliffs."""
    m.look["turf"] = cap; m.look["crag"] = True; m.look["shells"] = shells
    if tint: m.look["turfgrade"] = tint
    for row in m.g:
        for x, c in enumerate(row):
            if c == "o": row[x] = letter


def build(A):
    G = A.G; S, sett, toast, iff, choose, opt, say, fade, goto = (G[k] for k in ("S", "sett", "toast", "iff", "choose", "opt", "say", "fade", "goto")); L = lambda *t: A.lines(None, list(t))
    A.place("hurtle", "The Hurtlestone Mine", land="clanghammer", region="clang", music="gl-hurtle"); A.opens = "g35"; A.first = {"stage": "g35", "glStar": True, "glEngine": True, "glKind": True, "chair.nan": True}
    W, M, K = "hurtle-winnie", "hurtle-magnus", "hurtle-weigh"; G["cast"].update({W: "Winnie Wagstaff", M: "Magnus Plum", K: "The Weighmaster"})
    A.hat("stationcap", "A station-master's cap, size: baby", "The Hurtlestone Mine, in the hay at the Halt"); A.hat("lamphelmet", "A miner's helmet with a (switched off) lamp", "The Hurtlestone Mine, down the wrong track in the Red Canyon")
    A.charm("gl-goldneedle", slot="charm", name="The Weighmaster's needle", mods={"might": 2, "wits": 2}, note="The gold needle from a very old weighing machine. It always knows when things are in balance.")
    mood = lambda s: {"mood": s}; hop = lambda p: {"hop": dict(x=p[0], y=p[1])}; both = lambda *cs: {k: v for c in cs for k, v in c.items()}
    is_ = lambda f, i, top: both(*([{"atLeast": {f: i}}] if i else []), *([{"below": {f: i + 1}}] if i < top else []))
    def by(f, opts):  # what to do for each value of a number: 0, 1, 2...
        out = opts[0]
        for i, o in enumerate(opts[1:], 1): out = [iff({"atLeast": {f: i}}, o, out)]
        return out
    LATER = {"stage": after(60)}
    # each map's own levers and carts are put back as they were whenever he comes in (m.resets), so no map can be left in a muddle
    LEVERS = {HA: ["ha.p", "ha.c"], LA: ["la.p", "la.q", "la.c"], GR: ["gr.p", "gr.c", "gr.l", "far3"], WH: ["wh.s", "wh.t", "wh.c", "far4"], GL: ["gl.p", "gl.q", "gl.c", "gl.l", "isle5", "far5"], WE: ["we.a", "we.b"]}
    START = {GR: {"gr.p": True}, GL: {"gl.q": True}, WE: {"we.a": True}}
    SOLVED = {GR: ("gate3", {"gr.p": 0, "gr.c": 1}), GL: ("free", {"gl.q": 0, "gl.p": True, "gl.c": 2})}  # and once it is done, the cart waits as the bridge
    def way(m, at, to, face, leave=(), more=(), **k):
        """A way out of m; `more`: how the next map stands when he comes in from this side."""
        n = len(A.steps); A.door(m, at, to, face, do=list(leave), **k); how = {F(a): b for a, b in {**START.get(to[0], {}), **dict(more)}.items()}
        again = SOLVED.get(to[0]); after_ = ([sett(**how)] if how else []) + ([iff({"flag": F(again[0])}, [sett(**{F(a): b for a, b in again[1].items()})])] if again else [])
        for st in A.steps[n:] if after_ else []: (st["do"][0]["then"] if k.get("when") else st["do"]).extend(after_)
    def lever(m, id, x, y, flag, off, on, name="A points lever", first=()):
        for way_, w in (("l", {"not": F(flag)}), ("r", {"flag": F(flag)})): m.prop("made/hlever:" + way_, x - .1, y, 1.2, solid=0, when=w)
        m._cover(x, y, x, y, "L"); m.light(x, y, 1.8, "ffd9a0"); go = [iff({"flag": F(flag)}, [sett(**{F(flag): 0}), A.sfx("clank"), toast(off)], [sett(**{F(flag): True}), A.sfx("clank"), toast(on)])]
        return A.thing(id, m.id, x, y, name, (L(iff({"not": F("threw")}, L(*first) + [sett(**{F("threw"): True})])) if first else []) + go)
    def rope(m, id, x, y, name, do): m.prop("made/callbell", x, y, 1, solid=0); m._cover(x, y, x, y, "L"); m.light(x, y, 1.8, "ffd9a0"); return A.thing(id, m.id, x, y, name, do)
    def cart(m, id, flag, stops, talk, load=None, look="hs-cart", name="A mine cart"):
        """A cart that stands at one of its stops. talk: what happens when Lee uses it, for each stop."""
        for i, at in enumerate(stops):
            if at is None: continue
            for full in ([0, 1] if load else [0]):
                w = is_(F(flag), i, len(stops) - 1); w = {**w, **({"flag": F(load)} if full else {"not": F(load)})} if load else w
                t = talk[i][full] if isinstance(talk[i], tuple) else talk[i]; a = A.thing(f"{id}-{i}{'f' if full else ''}", m.id, *at, name, L(*(t or [])), look="hs-cartfull" if full else look, when=w or None)
                if not t: a.pop("talk")  # out of reach
    leap = lambda path: {"jump": sorted((path.index((28, 14)), path.index((33, 14))))} if (30, 14) in path and (28, 14) in path and (33, 14) in path else {}
    aboard = lambda who, frm, path, flag, i, off, after=(): [hop(frm), {"ride": dict(who=f"hurtle-{who}", path=[list(p) for p in path], **leap(path))}, sett(**{F(flag): i}), *after, hop(off)]
    alone = lambda who, path, flag, i: [{"ride": dict(who=f"hurtle-{who}", path=[list(p) for p in path], solo=True)}, sett(**{F(flag): i})]
    def lamp(m, *at):
        for x, y in at: m.prop("made/pitprop", x, y, 3, solid=0); m._cover(int(x), y, int(x), y, "L"); m._cover(int(x) + 2, y, int(x) + 2, y, "L"); m.light(x + 1, y, 3.6, "ffc878")
    def zoom(m, id, path, lines):  # Magnus goes by, and gets a few more words out
        a = A.thing(f"zoom-{id}", m.id, *path[0], "Somebody in a cart", [], look="hs-magcart", when={"flag": F("zoom")}); a.pop("talk")
        return [mood("funny"), sett(**{F("zoom"): True}), *alone(f"zoom-{id}", path, "zoom", 0), *A.lines(M, lines), mood("")]
    MID = {"stage": [x for x in after(50) if int(x[1:]) < 100]}
    news = lambda who, first, later: iff(MID, A.lines(who, later), [iff({"stage": after(100)}, [], A.lines(who, first))])  # the grey ships, from here
    def winnie(m, x, y, talk): return A.person("winnie-" + m.id[6:], m.id, x, y, "hs-winnie", "Winnie Wagstaff", talk, warm=True)
    
    RIDE = {}  # each map's stretch of the long ride home

    # ================================================================ 1. Hurtlestone Halt
    m = A.cave(HA, "Hurtlestone Halt", 42, 28, (1, 20), dark=None, open=True, px=68, face="8d7a70", top="6e6a5c", tall=2.6, grade={"rock": [[128, 116, 108], .5, .95], "grass": [[164, 172, 88], .45, 1.14]})
    m.room(11, 18, 10, 6, ","); m.room(28, 20, 12, 4.4, ","); m.fill(0, 19, 40, 23, ","); m.room(32, 7, 7.5, 3.6, ","); m.fill(3, 13, 22, 18, ","); m.fill(0, 20, 34, 21, "."); m.fill(4, 13, 18, 14, "_"); m.fill(10, 15, 11, 20, ".")
    r = Rails(A, m); a = r.lay((4, 16), (22, 16), ground=","); hay = r.lay((22, 16), (30, 16), (30, 18), ground=","); up = r.lay((22, 16), (22, 7), (26, 7), ground=","); r.fork((22, 16), F("ha.p"), "w", "e", "n")
    m.fill(10, 16, 11, 16, "_"); [r.links.pop((x, 16)) for x in (10, 11)]; [m.decal("made/crossing", x, 16, 1) for x in (10, 11)]; [m.covered.remove([x, 16]) for x in (10, 11)]; r.buffer(4, 16); r.draw()
    r2 = Rails(A, m); r2.lay((17, 18), (21, 18), ground=","); r2.buffer(17, 18); r2.buffer(21, 18); r2.draw()
    P, HAY, MOUTH = (14, 16), (30, 18), (26, 7); RIDE[HA] = ([p for p in a if p[0] >= 14] + up[1:])[::-1]; poff, hoff, moff = (14, 15), (30, 20), (27, 8); line = [p for p in a if p[0] >= 14]
    lever(m, "lever", 16, 14, "ha.p", "The points swing. Next stop: straight on.", "The points swing. Next stop: up the hill, to the mine!", first=["*A long iron lever with a round knob on the end. Lee pulls it. Down the line, two thin rails slide sideways with a clunk.", "L:Points! They push the wheels over onto the other track. Pull this, and the cart goes the other way.", "*The gold arrow on the track shows which way is set."])
    cart(m, "cart", "ha.c", [P, HAY, MOUTH], [
        [iff({"flag": Q(1)}, [choose("Climb in?", opt("Off we go!", [iff({"flag": F("ha.p")}, aboard("cart-0", P, line + up[1:], "ha.c", 2, moff, [iff({"not": F("rode")}, [sett(**{F("rode"): True}), *L("*Up the cutting, round the bend, and the wind blows both of Charlee's ears inside out."), ])]),
             aboard("cart-0", P, line + hay[1:], "ha.c", 1, hoff, [*L(iff({"not": F("hayed")}, [sett(**{F("hayed"): True}), {"sfx": "squeal"}, *L("*Straight on, faster and faster, and... FLUMP. Head first into a haystack.", "*Charlee comes up wearing most of it.", "L:Wrong way. The points were set for the hay. I need to pull the lever on the platform first!")], [toast("Flump! The hay again. The lever is on the platform.")]))]))]), opt("Not yet", []))],
             L("*A little red cart, polished till it shines. A sign on it says: PASSENGERS MUST SEE THE STATION MASTER."))],
        [choose("Ride back to the platform?", opt("Climb in", aboard("cart-1", HAY, (line + hay[1:])[::-1], "ha.c", 0, poff)), opt("Leave it", []))],
        [choose("Ride back down to the platform?", opt("Climb in", aboard("cart-2", MOUTH, (line + up[1:])[::-1], "ha.c", 0, poff)), opt("Leave it", []))]])
    rope(m, "bell", 12, 14, "The cart bell", by(F("ha.c"), [L("*Ding! The cart is already here. It looks pleased to be asked."), L("*Ding ding! A rope goes tight, and home it comes.") + alone("cart-1", (line + hay[1:])[::-1], "ha.c", 0), L("*Ding ding! A rope goes tight, and home it comes.") + alone("cart-2", (line + up[1:])[::-1], "ha.c", 0)]))
    m.prop("made/haltsign", 6, 13, 3, solid=0); m._cover(6, 13, 6, 13, "L"); m._cover(8, 13, 8, 13, "L"); m.prop("made/haystack", 31, 19, 3, solid=2); m.prop("made/haystack", 28, 19, 2.2, solid=1); m.prop("made/minemouth", 30, 4, 5, solid=0, dy=.6)
    for x, y, w in ((3, 23, 2.2), (17, 23, 2), (36, 18, 2.4), (24, 22, 2), (36, 8, 2)): m.prop("made/heather", x, y, w, solid=1)
    for x, y in ((6, 18.6), (18, 18.4), (26, 22.8), (33, 21.6), (28, 9.4), (35, 6)): m.decal("made/heather", x, y, 1.4)
    m.prop("made/crates", 19, 13, 2, solid=2); m.prop("made/hcart:ore", 34, 21, 2, solid=2)
    m.fill(11, 10, 20, 12, ","); m.prop("lighthouse/keeper_cottage|roof=d85a4a,wall=ffe9b8", 12, 12, 5, deep=2); m.prop("made/flowerbed:e0508a", 9, 12, 2.4, solid=2); m.prop("made/flowerbed:f2a82c", 17, 12, 2.4, solid=2); m.hang("made/polebunting", 9, 14, 6, 2.6); m.hang("made/polebunting", 15, 14, 5, 2.6)
    A.thing("station", HA, 14, 12, "The station house", ["*A painted station with a red roof and flowers in every window. The clock over the door has stopped at tea time.", "*A list of prices is pinned to the door. SINGLE: ONE COIN. RETURN: ONE COIN. DOGS: ONE SAUSAGE, PAYABLE TO THE DOG."])
    A.thing("sign", HA, 8, 13, "The station sign", ["*HURTLESTONE HALT. Under it, in chalk: TRAINS TODAY: NONE. TRAINS TOMORROW: ALSO NONE. CARTS: TOO MANY.", "*THE HURTLESTONE MINE. BEST COPPER IN THE HILLS. CLOSED THIRTY YEARS AGO, WHEN WE HAD ENOUGH."])
    A.thing("orecart", HA, 34, 21, "An old ore cart", ["*Green stones. One of them has a scratch on it, and in the scratch it's as pink and bright as a new penny.", "L:It's copper! It goes green on the outside when it's been out in damp air for years. Underneath it's still shiny.", "L:Look at the wheels, Charlee. See the lip round the inside edge? That's what keeps them on the rails."])
    A.find("haycap", HA, 28, 19, ["*Something is stuck in the small haystack. It's a cap. A very, very small one, with a badge that says STATION MASTER.", "L:Loughlan's going to be in charge of everything."], "hat.stationcap", name="Something in the hay")
    A.find("ledgecoins", HA, 37, 6, ["*Right at the end of the ledge, somebody has built a tiny house out of slates. Inside: a lot of small change, and a note. \"SNAIL RENT.\"", "*Lee leaves one coin for the snail."], 40)
    ask = ["*A girl in an enormous cap marches up. She blows a whistle, although Lee is standing right next to her.", "Bing bong! Welcome to Hurtlestone Halt. The cart now standing at platform one is... a cart.", "L:Hello. Are you the station master?",
           "Winnie Wagstaff. Station master, guard, ticket inspector and buffet. The mine's been shut for thirty years. But last week the carts started going round by themselves!", "L:By themselves? Who's sending them?",
           "Nobody knows! And my uncle Magnus climbed into one to have a look, and it set off with him in it. That was on Tuesday.", "L:Is he all right?", "He's having a lovely time. He just can't get OFF. He comes past every few minutes and I hold a sandwich out on a stick.",
           "My aunt Bea's at the other end of this speaking pipe, so there's always a grown-up listening. SAY HELLO, AUNT BEA!", "*A brass pipe sticking out of the grass says: \"Mind your heads, wear the helmets, and Winnie, stop shouting.\"", "Rule one of the railway: nobody ever walks on the rails. That's what the carts are for. Rule two: hold on to your dog."]
    start = [iff({"flag": F("asked")}, A.lines(W, ["Bing bong! This is a repeat announcement. Uncle Magnus is still going round. Will you help?"]), A.lines(W, ask) + [sett(**{F("asked"): True})]), choose("Help Uncle Magnus get off?", opt("We'll stop that cart", [news(W, ["And watch the sky. Two grey ships went over on Monday. They didn't stop and they didn't wave. Clanghammer wants copper for its gate now, and all the copper's up THERE."], ["And watch the sky. The grey ships go over every day now. Aunt Bea counts them, and she's stopped telling me the number."]), *A.lines(W, ["Aunt Bea thinks it began when Clanghammer's great engine woke up again. The old ropes run all the way up here from the engine hall, and they started to pull.", "L:Ah. Um. That might have been me.", "Bing bong! All aboard! The mine is up the hill. The first cart's by the platform."]), sett(**{Q(1): True}), toast("New: carts. Stand by the cart and climb in. The lever changes which way it goes.")]), opt("Not yet", A.lines(W, ["The next cart is the same cart. It'll wait."])))]
    m.prop("made/speakpipe", 9, 18, 1, solid=1); winnie(m, 12, 18, [iff({"flag": F("done")}, A.lines(W, ["Bing bong! We've had eleven passengers this week! Nine of them were Uncle Magnus.", "The Express is on the siding, just there. All the way up, no changes, and then all the way back DOWN. Hold on to your dog."]), [iff({"flag": Q(1)}, A.lines(W, ["Hop in the cart! And if you keep landing in the hay, look at the gold arrow on the track, and pull the lever."]), start)])])
    way(m, [(0, 19), (0, 20), (0, 21), (0, 22), (0, 23)], (CH, 8, 2), "down"); m.fill(31, 4, 32, 5, "."); m.fill(29, 6, 34, 7, ".")
    way(m, [(31, 3), (32, 3)], (LA, 5, 27), "up", leave=[iff({"not": Q(2)}, [sett(**{Q(2): True})])])
    A.aim(m, {"not": Q(1)}, "Somebody in a very big cap is waving. Talk to her.", (12, 18)); A.aim(m, {"flag": Q(1), "not": F("done"), "atLeast": {F("ha.c"): 2}}, "Up the hill! Go into the mine.", (31, 4))
    A.aim(m, {"flag": [Q(1), F("ha.p")], "not": F("done")}, "The points are set for the mine. Climb into the cart by the platform.", P); A.aim(m, {"flag": [Q(1), F("hayed")], "not": F("done")}, "Pull the points lever on the platform, then ride the cart.", (16, 14)); A.aim(m, {"flag": Q(1), "not": F("done")}, "Climb into the red cart by the platform.", P)

    m.prop("made/bench", 5, 18, 2, solid=2); m.prop("made/signal", 21, 14, 1.1, solid=1); m.prop("made/barrels", 21, 22, 1.8, solid=1); m.prop("made/oldcart", 28, 24, 2, solid=2); m.prop("made/toolrack", 27, 5, 2, solid=2); sky(m, ",", "grass")
    dress(A, m, 40, 1, ("made/pebbles:a09484", 1, 3), ("made/tuft", .9, 5), ("made/heather", 1.2, 4), ("made/puddle", 1.3, 1)); dress(A, m, 90, 7, ("made/heather", 1.7, 6), ("made/tuft", 1, 3), ("made/pebbles:a09484", 1.2, 1), on="R")

    # ================================================================ 2. The Lamp Galleries
    m = A.cave(LA, "The Red Canyon", 46, 30, (5, 27), dark=None, open=True, face="cc6a42", top="a8502e", tall=2.4, grade={"sand": [[240, 178, 122], .8, 1.02], "path": [[214, 118, 74], .85, .95]})
    m.fill(15, 8, 34, 21, "-"); m.fill(34, 0, 36, 9, "-"); m.fill(13, 20, 18, 29, "-")
    m.room(8, 10, 6.5, 6.5); m.room(6, 22, 5, 4.5); m.tunnel([(5, 14), (5, 28)], 2); m.room(26, 6, 6.5, 3.6); m.room(26, 25, 7, 3); m.room(40, 15, 4.4, 7.5); m.tunnel([(39, 1), (39, 9)], 2)
    r = Rails(A, m); a = r.lay((14, 14), (18, 14)); e = r.lay((18, 14), (18, 7), (20, 7)); b = r.lay((18, 14), (25, 14)); f = r.lay((25, 14), (25, 21)); g = r.lay((25, 14), (35, 14), gap=[(x, 14) for x in range(29, 33)]); z = r.lay((3, 6), (13, 6))
    r.fork((18, 14), F("la.p"), "w", "n", "e"); r.fork((25, 14), F("la.q"), "w", "s", "e"); r.draw(); D, E_, F_, G_ = (14, 14), (20, 7), (25, 21), (35, 14); doff, eoff, foff, goff = (13, 13), (21, 8), (25, 23), (37, 14); m.fill(11, 12, 13, 14, "o"); m.fill(35, 15, 38, 16, "o"); m.fill(36, 13, 38, 14, "o"); m.fill(20, 8, 22, 9, "o"); m.fill(24, 22, 27, 24, "o")
    RIDE[LA] = (a + b[1:] + g[1:])[::-1]; lamp(m, (7, 9), (24, 5), (23, 26)); [m.items.append(dict(pic="made/tunnel", x=x, y=6, w=2, dy=.25)) for x in (1.9, 12.1)]
    lever(m, "lever1", 12, 11, "la.p", "The first points swing: up to the lamp store.", "The first points swing: straight on down the line."); lever(m, "lever2", 23, 8, "la.q", "The far points swing: down to the ponies' stop.", "The far points swing: straight on, over the river, and hold on!")
    zoom1 = zoom(m, "lamps", z, ["HELLOOOO! I'm MAGNUS! Pleased to MEET y—", "*...and he's gone. The canyon says \"eet y, eet y, eet y\" for quite a long time.", "L:Hello! Um. Goodbye!"])
    A.zone(m, (4, 7, 11, 14), {"not": F("zoom1")}, [sett(**{F("zoom1"): True}), *zoom1])
    cart(m, "lcart", "la.c", [D, E_, F_, G_], [
        [choose("Climb in?", opt("Off we go!", [iff({"flag": F("la.p")}, [iff({"flag": F("la.q")}, aboard("lcart-0", D, a + b[1:] + g[1:], "la.c", 3, goff), aboard("lcart-0", D, a + b[1:] + f[1:], "la.c", 2, foff))], aboard("lcart-0", D, a + e[1:], "la.c", 1, eoff))]), opt("Not yet", []))],
        *[[choose("Ride back to the start of the line?", opt("Climb in", aboard(f"lcart-{i}", st, path[::-1], "la.c", 0, doff)), opt("Leave it", []))] for i, st, path in ((1, E_, a + e[1:]), (2, F_, a + b[1:] + f[1:]), (3, G_, a + b[1:] + g[1:]))]])
    beetle = lambda nm, hp, lv, **k: dict(name=nm, look="gl-copperbeetle", skills=["nip", "c.sting"], hp=hp, level=lv, **k); moth = lambda nm, hp, lv, **k: dict(name=nm, look="gl-lampmoth", skills=["c.foxfire", "c.glim"], hp=hp, level=lv, **k)
    fight1 = A.fight("moths", "The lamp store", [moth("Lantern moth", 34, 7), moth("Lantern moth", 34, 7), moth("Big lantern moth", 58, 8, back=True)], ["Lantern moths! They live in the old lamps, and they don't like visitors.", "They dazzle. Wait for the ring to close before you block."], "The moths flutter back to their lamps", "Dazzled in the lamp store", backdrop="lamproom", kit="gl-spar6", grown=LATER, late=5)
    A.zone(m, (20, 3, 33, 10), {"not": F("moths")}, [mood("mystery"), "*Shelves and shelves of old miners' lamps. They haven't been lit for thirty years. So why is every single one of them glowing?", "*One of the lamps blinks.", "L:They're not lamps. There's something living IN them!", fight1(["*The biggest moth folds its wings, looks Lee up and down, and goes back to bed in a lantern.", "L:They make their own light, like fireflies do. It hardly gives off any heat at all. That's why the glass is cold!", sett(**{F("moths"): True})]), mood("")])
    for i, (x, y) in enumerate(((22, 4), (29, 4), (31, 7))): m.prop("made/lampshelf", x - .5, y, 2, solid=1); m.light(x, y, 2.4, "ffcf70")
    A.thing("shelf", LA, 29, 4, "A shelf of lamps", ["*Rows of little brass lamps, each with a name on it. BIG JOAN. LITTLE JOAN. NORMAL JOAN.", "*Every miner hung their lamp back up when they came out. If there was a gap on the shelf, everybody went to look."])
    for x, y, w in ((10, 5, 1), (3, 24, 1), (43, 12, 1)): m.prop("made/crates", x, y, 1.8, solid=1)
    m.prop("made/hopper", 42, 20, 2.2, solid=2); m.prop("made/barrels", 3, 11, 1.8, solid=1); m.prop("made/haystack", 29, 26, 2.4, solid=2); m.prop("made/trough", 21, 26, 2, solid=2)
    A.thing("arch", LA, 40, 18, "A great red arch", ["*A bridge of red rock, taller than a house, with nothing at all underneath it but sky.", "L:Nobody built that! Rain gets into the cracks and freezes. Ice takes up more room than water does, so it pushes, and a bit falls off.", "L:Do that every winter for thousands and thousands of years, and you get an arch.", "*Charlee walks under it very fast, just in case today is the day."])
    A.thing("trough", LA, 21, 26, "A pony's trough", ["*Three name plates: DUMPLING. LADY SPARKLE. KEITH.", "L:Ponies used to pull the carts, before they put the ropes in.", "*There's a painting of all three of them, very fat, in a sunny field. RETIRED, it says. WELL DONE, KEITH."])
    A.find("helmet", LA, 28, 23, ["*A row of pegs by the pony stalls. On the lowest one, a tiny helmet with a lamp on the front. It must have been for a doll. Or a very responsible baby.", "L:I know one of those."], "hat.lamphelmet", name="Something on a peg")
    A.loose(m, 2, 12, 1, "joan", ["*Charlee pushes his nose between the stones and sneezes out a cloud of dust.", "L:There's a hole behind here!"]); m.fill(1, 12, 1, 12, "o"); A.find("joanbox", LA, 1, 12, ["*A lunch tin. LITTLE JOAN, HANDS OFF. In it: a very old jam tart that nobody should ever eat, and thirty coins for the summer fair.", "*Charlee is quite sure that somebody should eat it."], 30)
    m.prop("made/staffdoor", 9, 22, 1.1, solid=1); winnie(m, 8, 23, A.lines(W, [iff({"not": F("w2")}, A.lines(W, ["Bing bong! This is the Red Canyon. Change here for the Red Canyon.", "L:How did you get here before us?", "*Winnie taps a tiny door marked STAFF ONLY. It's standing in the sand all by itself. She says nothing.", sett(**{F("w2"): True})])), "There are TWO sets of points on this line. The near lever's up there. The far one's in the lamp store, at the end of the first track.", "So you'll have to go the wrong way first. I like that about railways."]))
    way(m, [(5, 28), (6, 28)], (HA, 31, 5), "down", more={"ha.c": 2}); m.fill(5, 27, 6, 27, "o"); way(m, [(39, 0), (40, 0)], (GR, 3, 15), "right", leave=[iff({"not": Q(3)}, [sett(**{Q(3): True})])])
    A.aim(m, {"flag": Q(1), "not": F("done"), "atLeast": {F("la.c"): 3}}, "You're across! Follow the path up.", (39, 1)); A.aim(m, {"flag": Q(1), "not": F("done"), "atLeast": {F("la.c"): 2}}, "The old ponies' stop. Have a look round, then ride back.", F_)
    A.aim(m, {"flag": [Q(1), F("la.q")], "not": F("done"), "atLeast": {F("la.c"): 1}}, "The far points are set. Ride back to the start.", E_); A.aim(m, {"flag": Q(1), "not": F("done"), "atLeast": {F("la.c"): 1}}, "The far points lever is in here. Pull it!", (23, 8))
    A.aim(m, {"flag": [Q(1), F("la.p"), F("la.q")], "not": F("done")}, "Both points are set for straight on. Ride the cart!", D); A.aim(m, {"flag": [Q(1), F("la.q")], "not": F("done")}, "Now pull the near lever too, so the cart goes straight on.", (12, 11)); A.aim(m, {"flag": Q(1), "not": F("done")}, "Ride the cart, and see where the track goes.", D)

    m.prop("made/toolrack", 8, 15, 2, solid=2); m.prop("made/ropecoil", 9, 26, 1.2, solid=1); m.prop("made/oldcart", 37, 20, 2, solid=2); m.prop("made/bench", 28, 8, 2, solid=2); m.prop("made/ropecoil", 42, 9, 1.2, solid=1); m.prop("made/barrels", 2, 21, 1.8, solid=1)
    m.prop("made/redarch", 37, 18, 6, solid=0); m._cover(37, 18, 38, 18, "L"); m._cover(41, 18, 42, 18, "L"); m.prop("made/pine", 10, 24, 1.7, solid=1); m.prop("made/pine", 3, 9, 1.7, solid=1); m.prop("made/pine", 31, 25, 1.6, solid=1); m.prop("made/pine", 43, 14, 1.7, solid=1)
    sky(m, "%", "sand", [[222, 124, 80], .88, .96]); dress(A, m, 44, 2, ("made/pebbles:c8794e", 1.1, 4), ("made/flowers:f4c83a", 1.2, 5), ("made/tuft", .9, 3), ("made/oldrail", 1.8, 1)); dress(A, m, 50, 12, ("made/flowers:f4c83a", 1.2, 3), ("made/pebbles:a8502e", 1.3, 3), ("made/tuft", 1, 3), on="R")

    # ================================================================ 3. The Green Deep
    m = A.cave(GR, "The Copper Falls", 48, 32, (3, 15), dark=None, open=True, face="4fae92", top="3a8a70", tall=2.6, vein="e8935c", bed="4e8474", grade={"cavefloor": [[172, 220, 198], .85, 1.04], "grass": [[112, 176, 96], .5, 1.1]})
    m.room(9, 16, 7.5, 8.5); m.room(34, 18, 9, 8.5); m.fill(0, 15, 3, 16, "o"); m.fill(19, 2, 21, 29, "-"); m.fill(13, 16, 18, 17, "o"); m.fill(22, 16, 27, 17, "o"); m.room(20, 27, 5, 2.4, "-"); m.fill(18, 27, 21, 31, "-"); m.fill(42, 18, 47, 19, "o"); z_ = 9
    r = Rails(A, m); n0 = r.lay((20, 4), (20, 10)); n1 = r.lay((20, 10), (20, 15)); n2 = r.lay((20, 10), (36, 10)); z = r.lay((4, 11), (14, 11)); r.fork((20, 10), F("gr.p"), "n", "s", "e"); r.draw(); N, T = (20, 4), (36, 10); [m.items.append(dict(pic="made/tunnel", x=x, y=11, w=2, dy=.25)) for x in (2.9, 13.1)]
    m.states.append(dict(when=is_(F("gr.c"), 1, 2), kind="plank", at=[[19, 16, 21, 17]], late=True)); m.items.append(dict(pic="made/cartbridge", x=18.8, y=17, w=3.4, dy=.05, when=is_(F("gr.c"), 1, 2), flat=True)); m.decal("made/bigplate", 35.2, 9.8, 1.8); m.prop("made/hopper", 19, 4, 2.2, solid=0, dy=.4)
    RIDE[GR] = n2[::-1] + n1[1:]; toB, toT = n0 + n1[1:], n0 + n2[1:]; full = {"flag": F("gr.l")}
    def send(tail): # the cart sets off from the hopper, wherever the points say
        c = f"gcart-0{tail}"; land = [iff({"not": F("gate3")}, [sett(**{F("gate3"): True}), A.sfx("clank"), *L("*CLUNK. The iron plate sinks under the weight, a chain rattles, and across the terrace a gate goes up. A latch snaps shut to hold it there.", "L:Heavy enough! Stone's worth its weight in stone.")])] if tail else [*L("*The cart rolls onto the big iron plate. The plate goes down a tiny bit, thinks about it, and comes back up.", "L:Not heavy enough. It needs something IN it."), sett(**{F("hint3"): True})]
        return [iff({"flag": F("gr.p")}, alone(c, toT, "gr.c", 2) + land, alone(c, toB, "gr.c", 1) + [toast("The cart stops in the gap. It makes a bridge!")])]
    go = by(F("gr.c"), [[iff(full, send("f"), send(""))], [iff(full, alone("gcart-1f", toB[::-1], "gr.c", 0), alone("gcart-1", toB[::-1], "gr.c", 0)), sett(**{F("gr.l"): 0}), toast("Ding ding! The cart rolls home to the hopper, and tips itself out.")], [iff(full, alone("gcart-2f", toT[::-1], "gr.c", 0), alone("gcart-2", toT[::-1], "gr.c", 0)), sett(**{F("gr.l"): 0}), toast("Ding ding! The cart rolls home to the hopper, and tips itself out.")]])
    cart(m, "gcart", "gr.c", [N, None, T], [None, None, None], load="gr.l")
    for full_ in (0, 1): A.thing("gcart-1" + ("f" if full_ else ""), GR, 20, 15, "The cart", ["*The cart, filling the gap in the bridge. It hardly wobbles at all."], look="hs-cartfull" if full_ else "hs-cart", when={**is_(F("gr.c"), 1, 2), **({"flag": F("gr.l")} if full_ else {"not": F("gr.l")})})
    teach = ["*A bell rope. A sign says: ONE PULL, AWAY SHE GOES. ANOTHER PULL, HOME SHE COMES.", "L:So I can send a cart off by itself. With nobody in it!"]
    m.fill(24, 13, 30, 16, "o")
    rope(m, "bell-w", 15, 14, "The cart bell", L(iff({"not": F("bell3")}, L(*teach) + [sett(**{F("bell3"): True})])) + go); lever(m, "lever-w", 13, 13, "gr.p", "The points swing: straight down, into the gap.", "The points swing: along the wall, to the iron plate.")
    rope(m, "bell-e", 25, 14, "The cart bell", go); lever(m, "lever-e", 27, 13, "gr.p", "The points swing: straight down, into the gap.", "The points swing: along the wall, to the iron plate.")
    m.prop("made/chainpull", 29, 13, 1, solid=0); m._cover(29, 13, 29, 13, "L"); m.light(29, 13, 1.8, "ffd9a0")
    A.thing("chain", GR, 29, 13, "The hopper chain", by(F("gr.c"), [[iff(full, L("*The cart is as full as it'll go."), [sett(**{F("gr.l"): True}), A.sfx("clank"), *L("*Lee pulls the chain. Across the water: rumble, rumble, CRASH. The cart under the hopper is full of stone.")])], L("*Lee pulls the chain. A few stones drop into the water. Plop. Plop.", "L:The cart needs to be under the hopper first. I'll ring the bell."), L("*Lee pulls the chain. A few stones drop into the water. Plop. Plop.", "L:The cart needs to be under the hopper first. I'll ring the bell.")]))
    A.gate(m, 42, 19, 1, "green", shut={"not": F("gate3")}, pic="made/gateside", deep=2); A.thing("gatelook", GR, 42, 18, "An iron gate", ["*A heavy gate, hung on a chain. The chain runs up the wall, over a wheel, and down to a big iron plate on the track.", "L:Put enough weight on that plate, and the gate goes up."], when={"not": F("gate3")})
    fight2 = A.fight("beetles", "The green beetles", [beetle("Copper beetle", 40, 7), beetle("Copper beetle", 40, 7), beetle("Old green beetle", 54, 8, back=True, shield=True)], ["Copper beetles. They polish themselves on the rocks, and they've gone green, like the copper has.", "The big one's shell soaks up blows. Mix two gadgets to crack it."], "The beetles trundle off", "Rolled over by beetles", backdrop="scree", kit="gl-spar6", grown=LATER, late=5)
    A.zone(m, (25, 17, 36, 26), {"not": F("beetles")}, [mood("tension"), "*A pile of green stones unfolds its legs, and turns round.", "L:Those aren't stones.", fight2(["*The old green beetle bows, very stiffly, and trundles off to be a stone somewhere else.", sett(**{F("beetles"): True})]), mood("")])
    zoom2 = zoom(m, "green", z, ["—OU! It keeps sending me ROUND! It says I'm not HEAVY en—", "*Zoom. Clickety-clack, clickety-clack, clickety...", "L:Not heavy enough? WHO says?", "C:Wuff?"])
    A.zone(m, (5, 12, 13, 20), {"not": F("zoom2")}, [sett(**{F("zoom2"): True}), *zoom2])
    for x, y in ((5, 20), (31, 22), (39, 13)): m.prop("made/copper", x, y, 2, solid=2)
    for x, y, c in ((8, 24, "5fd0a4"), (38, 25, "5fd0a4"), (28, 24, "e0905c")): m.prop("made/crystal:" + c, x, y, 1.8, solid=1); m.light(x, y, 3.2, c)
    m.light(20, 26, 3, "8ff0d0"); m.light(36, 10, 3, "ffd9a0"); m.light(20, 5, 3, "ffd9a0")
    A.thing("lump", GR, 39, 13, "A lump of copper", ["*As big as Lee, and the colour of a duck pond. Where a cart has bumped it, it shines pink and gold.", "L:Copper's one of the few metals you can just find, lying about in the ground, already metal. People were hammering it into beads thousands and thousands of years ago."])
    A.find("greenpool", GR, 11, 23, ["*A bottle stuck in a crack, with a cork in it. The label says EMERGENCY HONEY. It's a salve, and it's still good."], "salve"); A.find("greenback", GR, 40, 24, ["*Behind the crystals there's a heap of old copper coins, all gone green. Charlee's nose finds one more."], 45)
    m.fill(34, 27, 35, 29, "o")
    A.loose(m, 34, 27, 2, "wirehole", ["*Charlee scrabbles at the stones. A little one rolls away, and behind it something gleams."]); m.fill(34, 28, 35, 29, "o"); A.find("wire", GR, 35, 29, ["*A whole reel of bright new copper wire, wrapped in oily cloth so the damp couldn't turn it green. Somebody knew what they were doing."], "gl-copper")
    winnie(m, 6, 14, [iff({"flag": F("gate3")}, A.lines(W, ["Bing bong! The gate at the far side is OPEN. Mind the gap. The gap is full of cart."]), A.lines(W, [iff({"not": F("w3")}, A.lines(W, ["Bing bong! This is the Copper Falls. The bridge is out. We are sorry for any splashing.", sett(**{F("w3"): True})])), "Nobody can ride that cart, but you can SEND it. Pull the bell and off it goes, all on its own.", "I wonder what happens if it stops right in the middle of that gap?", sett(**{F("hint3"): True}), toast("Winnie has put the next step up on the goal line.")]))])
    way(m, [(0, 15), (0, 16)], (LA, 39, 2), "down", more={"la.c": 3}); way(m, [(47, 18), (47, 19)], (WH, 3, 7), "right", leave=[iff({"not": Q(4)}, [sett(**{Q(4): True})])])
    g3, east = {"flag": Q(1), "not": [F("done"), F("gate3")]}, None; far = F("far3"); A.zone(m, (22, 13, 41, 27), {"not": far}, [sett(**{far: True})]); A.zone(m, (1, 8, 18, 25), {"flag": far}, [sett(**{far: 0})])
    A.aim(m, {"flag": [Q(1), F("gate3"), far], "not": F("done")}, "The gate's open! Go on through.", (45, 18)); A.aim(m, {"flag": [Q(1), F("gate3")], "not": F("done"), **is_(F("gr.c"), 1, 2)}, "The gate's open! Over the bridge and through it.", (20, 16)); A.aim(m, {"flag": [Q(1), F("gate3")], "not": F("done")}, "The gate's open, but the bridge has gone. Points straight down, then ring the bell till the cart fills the gap.", (13, 13))
    A.aim(m, {"flag": [Q(1), far], "not": [F("done"), F("gate3"), F("hint3")]}, "Open the gate! That iron plate wants something HEAVY on it.", (36, 12)); A.aim(m, {"flag": Q(1), "not": [F("done"), F("gate3"), F("hint3"), far], "below": {F("gr.c"): 1}}, "Get across the gap. What could you put in it?", (18, 16))
    for w, t, at in (({"flag": [Q(1), far, F("gr.l"), F("gr.p")]}, "It's full, and the points are set for the plate. Ring the bell!", (25, 14)), ({"flag": [Q(1), far, F("gr.l")]}, "The cart's full. Now set the points for the iron plate.", (27, 13)),
                     ({"flag": [Q(1), far], "atLeast": {F("gr.c"): 1}}, "The gate needs a heavy cart on the iron plate. Ring the cart back to the hopper.", (25, 14)), ({"flag": [Q(1), far]}, "The cart's under the hopper. Pull the hopper chain to fill it.", (29, 13)),
                     ({"flag": Q(1), **is_(F("gr.c"), 1, 2)}, "The cart fills the gap. Walk across it!", (20, 16)), ({"flag": Q(1), "atLeast": {F("gr.c"): 2}}, "It went to the plate, but it's empty. Ring it back, and try the other points.", (15, 14)), ({"flag": [Q(1), F("gr.p")]}, "There's a gap in the bridge. Pull the lever so the points go straight down.", (13, 13)), ({"flag": Q(1)}, "The points go to the gap. Ring the bell to send the cart.", (15, 14))): A.aim(m, {**w, "not": [F("done"), F("gate3")]}, t, at)

    m.prop("made/oldcart", 11, 19, 2, solid=2); m.prop("made/crates", 28, 19, 2, solid=2); m.prop("made/stalagmite:5a9a84", 4, 13, 1.1, solid=1); m.prop("made/stalagmite:5a9a84", 40, 21, 1.2, solid=1); m.prop("made/stalagmite:5a9a84", 36, 14, 1.1, solid=1); m.prop("made/copper", 28, 21, 1.8, solid=2); m.prop("made/ropecoil", 14, 21, 1.2, solid=1)
    m.fill(31, 11, 34, 12, "-"); m.items.append(dict(pic="made/waterfall", x=30.8, y=12, w=4.4, dy=.1)); m.items.append(dict(pic="made/lowfall", x=18.5, y=3, w=4.2, dy=0)); m.items.append(dict(pic="made/rainbow", x=27, y=15, w=11, dy=0, hang=True))
    A.thing("rainbow", GR, 33, 13, "The falls", ["*The river jumps off the green cliff, straight over the railway line, and into a pool. There's a rainbow standing in the spray.", "L:Sunlight's all the colours mixed up. Every drop of water bends it and splits them out again.", "L:And you only ever see one with the sun BEHIND you. Try it with a hosepipe.", "*Charlee tries to eat the rainbow. It keeps moving."]); m.put(33, 13, "-")
    sky(m, "o", "grass"); dress(A, m, 60, 13, ("made/fern", 1.4, 5), ("made/flowers:f08a5c", 1.2, 4), ("made/flowers:ffffff", 1.1, 2), on="R"); dress(A, m, 40, 3, ("made/fern", 1.1, 4), ("made/flowers:f08a5c", 1, 3), ("made/pebbles:6fae96", 1.1, 3), ("made/moss", 1.5, 4), ("made/puddle:7fd8c0", 1.4, 2), ("made/cracks", 1.4, 2), ("made/nuggets", .8, 2))

    # ================================================================ 4. The Wheel Hall
    m = A.cave(WH, "Wheelwater Meadow", 46, 34, (3, 7), dark=None, open=True, face="e6dfcc", top="c8c0aa", tall=2.3, grade={"grass": [[196, 206, 92], .7, 1.18]})
    m.room(10, 7, 8, 4); m.fill(0, 7, 3, 8, "o"); m.room(10, 25, 8, 5); m.fill(20, 0, 25, 33, "-"); m.room(35, 22, 8.5, 7.5); m.fill(16, 24, 19, 25, "o"); m.fill(26, 24, 28, 25, "o"); m.tunnel([(37, 2), (37, 16)], 2); m.fill(15, 7, 19, 9, "o")
    r = Rails(A, m); sh = r.lay((9, 12), (9, 20)); r.draw(); TOP, BOT = (9, 12), (9, 20); toff, boff = (9, 10), (9, 22); RIDE[WH] = sh; m.fill(8, 10, 11, 11, "o"); m.fill(8, 21, 11, 22, "o")
    run = {"not": F("wh.s")}; m.states.append(dict(when=run, kind="plank", at=[[20, 24, 25, 25]], late=True)); m.items.append(dict(pic="made/longbridge", x=19.8, y=25, w=6.4, dy=.05, when=run, flat=True)); m.items.append(dict(pic="made/bridgeup", x=19.2, y=25, w=1.6, dy=.1, when={"flag": F("wh.s")}))
    m.items.append(dict(pic="made/bigwheel", x=19.6, y=19, w=6.4, dy=.2, when={"not": F("wh.s")}, spin=26)); m.items.append(dict(pic="made/bigwheel", x=19.6, y=19, w=6.4, dy=.2, when={"flag": F("wh.s")})); m.prop("made/watertank", 6, 6, 2.6, solid=2, when={"not": F("wh.t")}); m.prop("made/watertank:full", 6, 6, 2.6, solid=2, when={"flag": F("wh.t")})
    lever(m, "sluice", 17, 8, "wh.s", "The river swings back to the wheel. Creak... splash... round it goes, and down comes the bridge!", "The river swings into the pipe. Glug, glug: the lift's tank fills to the top. The wheel stops, and the bridge swings up.", name="The river lever"); S_ = next(a for a in A.actors if a["id"] == "hurtle-sluice")
    fill = lambda st: [iff({"flag": F("wh.s")}, [sett(**{F("wh.t"): True}), {"sfx": "splash"}])]; S_["talk"] = L(iff({"not": F("river")}, L("*An iron lever, and beside it the river, roaring down out of the rock into a wooden gate.", "L:It's points again. But for WATER! One way goes to the big wheel, the other way goes to the lift.") + [sett(**{F("river"): True})])) + S_["talk"] + fill(0)
    cart(m, "lift", "wh.c", [TOP, BOT], [
        [iff({"flag": F("wh.t")}, [choose("Ride the lift down?", opt("Going down!", aboard("lift-0", TOP, sh, "wh.c", 1, boff, [sett(**{F("wh.t"): 0}), toast("At the bottom the tank empties itself: glug, glug, gone.")])), opt("Not yet", []))], L("*A little lift on a very steep track. It's joined by a rope, over a wheel on the clifftop, to a block of stone just a bit heavier than it is.", "L:So it stays at the top until something makes it heavier. There's an empty water tank in the floor. Water!", "L:A bucket of water weighs about as much as Charlee's back end. A whole tank of it is heavier than a horse."))],
        [choose("Ring to go back up?", opt("Going up!", aboard("lift-1", BOT, sh[::-1], "wh.c", 0, toff)), opt("Stay here", []))]], look="hs-lift", name="The water lift")
    fight3 = A.fight("sootwings", "The birds in the wheel", [dict(name="Sootwing", look="gl-sootwing", skills=["peck", "c.gust"], hp=42, level=8), dict(name="Sootwing", look="gl-sootwing", skills=["peck", "c.gust"], hp=42, level=8), dict(name="Mother sootwing", look="gl-sootwing", skills=["peck", "c.gust"], hp=56, level=8, back=True)], ["Sootwings! They've got a nest up in the wheel, and Mum is NOT pleased."], "The sootwings settle on the beams", "Flapped off the ledge", backdrop="scree", kit="gl-spar6", grown=LATER, late=5)
    A.zone(m, (4, 21, 16, 29), {"not": F("birds")}, [mood("tension"), "*Something black and feathery drops off the big wheel. Then another. Then a very big one.", "L:It's all right! We're only passing!", fight3(["*The mother bird shakes out her feathers and hops back to a nest made entirely of string and tickets.", "L:We didn't touch your eggs. We didn't even know you HAD eggs. We'll go round.", sett(**{F("birds"): True})]), mood("")])
    # over the river: a kettle, a sit-down, and a door that wants a weight
    A.rest(m, 32, 20, "*The miners' old tea garden, with a kettle on the fire. Lee and Charlee warm their toes and their paws, and Winnie sells them both a biscuit.")
    m.prop("made/teatable", 34, 19, 2.6, solid=2); m.prop("made/crates", 40, 24, 2, solid=2); m.prop("made/barrels", 29, 27, 1.8, solid=1); [m.prop("made/crystal:8fb8f0", x, y, 1.7, solid=1) or m.light(x, y, 3, "8fb8f0") for x, y in ((4, 28), (41, 19), (5, 5))]
    A.shoved("block", m, 34, 24, "hs-block", (37, 20), ["*The stone block drops onto the plate. Under the grass something heavy rolls over, and the gate on the path slides up.", "L:Every gate up here is worked by weight. Whoever built this place really, REALLY liked weighing things."], name="A stone block", hint="Push it onto the square plate: walk into it, and keep walking.")
    m.decal("made/weightplate", 36.85, 19.92, 1.3); A.gate(m, 37, 12, 2, "wheel", shut={"not": "set.hurtle-block"}); A.thing("stonedoor", WH, 37, 12, "A heavy gate", ["*No handle and no lock. A chain runs down the wall and under the floor, towards a square plate."], when={"not": "set.hurtle-block"})
    A.thing("wheel", WH, 19, 22, "The great wheel", [iff({"flag": F("wh.s")}, L("*It's taller than a house, and it isn't moving at all. One bucket goes drip.", "L:No river, no push. All the water's gone up the pipe to the lift."), L("*It's taller than a house, and it's been turning since before Granny was born.", "L:The water falls into the buckets on one side, and that side gets heavier, so down it goes. Then the next bucket fills. Round and round and round.", "*Charlee watches it for a while, and has to sit down."))]); m.fill(16, 22, 19, 23, "o"); m._cover(19, 22, 19, 22, "L")
    A.find("nest", WH, 5, 23, ["*A few tickets have dropped out of the nest. ADMIT ONE. ADMIT ONE. ADMIT ONE. And a handful of coins, still warm."], 35); A.find("lifttop", WH, 14, 4, ["*A biscuit tin on a high ledge. No biscuits. Two honey salves, and a note: \"BISCUITS MOVED, BECAUSE OF KEITH.\""], ["salve", "salve"])
    A.loose(m, 43, 22, 1, "tea", ["*Loose stones. Behind them, something smells wonderful.", "L:Good nose, Charlee."]); m.fill(44, 22, 44, 23, "o"); A.find("teatin", WH, 44, 23, ["*The secret biscuits! They're thirty years old. They're harder than the cliff. But the tin is full of wages."], 60)
    winnie(m, 34, 21, [iff({"flag": "set.hurtle-block"}, A.lines(W, ["Bing bong! That door hasn't opened since I was minus twenty. Off you go. Up the path!"]), A.lines(W, [iff({"not": F("w4")}, A.lines(W, ["Bing bong! Tea, coffee, sandwiches. Pickle or no pickle. This one's for Uncle Magnus. He'll be along in a minute.", "L:You keep getting everywhere first!", "I'm STAFF.", sett(**{F("w4"): True})])), news(W, ["I put the big parasols up so the grey ships can't see the sandwiches."], ["I used to wave at every ship that went over. Now I just hold on to my hat until they've gone."]), "See the square plate in the grass, by the path? Something heavy goes on that. There's a stone block just there."]))])
    A.thing("sign4", WH, 13, 9, "A painted sign", ["*THE RIVER CAN ONLY BE IN ONE PLACE AT A TIME.", "*RIVER ON THE WHEEL: BRIDGE DOWN. RIVER IN THE TANK: LIFT READY. A FULL TANK STAYS FULL TILL YOU RIDE IT.", "L:A full tank STAYS full. That's the important bit."]); m.prop("made/noticepost", 12.9, 9, 1.2, solid=0); m._cover(13, 9, 13, 9, "L")
    way(m, [(0, 7), (0, 8)], (GR, 45, 18), "left", more={"far3": True}); way(m, [(37, 1), (38, 1)], (GL, 4, 16), "right", leave=[iff({"not": Q(5)}, [sett(**{Q(5): True})])]); m.fill(37, 2, 38, 2, "o")
    down = {"atLeast": {F("wh.c"): 1}}; over = F("far4"); A.zone(m, (27, 14, 45, 30), {"not": over}, [sett(**{over: True})]); A.zone(m, (2, 20, 18, 31), {"flag": over}, [sett(**{over: 0})])
    for w, t, at in (({"flag": [Q(1), over, "set.hurtle-block"]}, "The gate's open. Up the path!", (37, 5)), ({"flag": [Q(1), over]}, "Push the stone block onto the square plate.", (34, 24)), ({"flag": [Q(1), F("wh.s")], **down}, "The bridge is up, because the river's in the pipe. Ride back up.", BOT), ({"flag": Q(1), **down}, "The bridge is down! Cross the river.", (26, 24)),
                     ({"flag": [Q(1), F("wh.t"), F("wh.s")]}, "The tank's full. But the bridge has gone up! How will you get over the river?", (17, 8)), ({"flag": [Q(1), F("wh.t")]}, "The tank's full AND the bridge is down. Ride the lift!", TOP), ({"flag": Q(1)}, "The lift needs water to make it heavy. Pull the river lever.", (17, 8))): A.aim(m, {**w, "not": F("done")}, t, at)

    m.prop("made/barrels", 5, 10, 1.8, solid=1); m.prop("made/ropecoil", 15, 5, 1.2, solid=1); m.prop("made/crates", 6, 28, 2, solid=2); m.prop("made/oldcart", 14, 28, 2, solid=2); m.prop("made/toolrack", 31, 17, 2, solid=2); m.prop("made/bench", 29, 22, 2, solid=2); m.prop("made/stalagmite:8094b4", 40, 28, 1.2, solid=1); m.prop("made/stalagmite:8094b4", 4, 24, 1.2, solid=1)
    for x, y, c in ((29, 24, "e8564e"), (40, 27, "4a90d8"), (12, 26, "f0b83c")): m.prop("made/parasol:" + c, x, y, 2.2, solid=1)
    sky(m, ",", "grass"); dress(A, m, 90, 4, ("made/flowers:ffd84a", 1.2, 6), ("made/flowers:e8504a", 1.2, 4), ("made/flowers:ffffff", 1.1, 3), ("made/flowers:5a8ae0", 1.1, 2)); dress(A, m, 90, 14, ("made/flowers:ffd84a", 1.3, 5), ("made/flowers:e8504a", 1.2, 2), ("made/flowers:ffffff", 1.2, 2), on="R")

    # ================================================================ 5. The Glitter Sidings
    m = A.cave(GL, "The Crystal Hollow", 50, 32, (4, 16), dark=None, open=True, face="b48ae0", top="8a68b8", tall=2.5, vein="fff0ff", grade={"cavefloor": [[232, 198, 238], .85, 1.02], "path": [[166, 128, 206], .9, .95]})
    m.room(9, 18, 7.5, 7); m.fill(0, 16, 3, 17, "o"); m.room(27, 5, 6.5, 2.8); m.room(36, 23, 11, 5.5); m.fill(19, 17, 23, 31, "-"); m.fill(14, 22, 18, 23, "o"); m.fill(24, 22, 27, 23, "o"); m.fill(46, 22, 49, 23, "o"); m.fill(9, 24, 18, 27, "o"); m.fill(24, 26, 27, 27, "o")
    r = Rails(A, m); h0 = r.lay((13, 13), (17, 13)); j = r.lay((17, 13), (17, 6), (20, 6)); k0 = r.lay((17, 13), (21, 13)); br = r.lay((21, 13), (21, 21)); t0 = r.lay((21, 13), (32, 13)); lp = r.lay((48, 9), (38, 9)); on = r.lay((38, 9), (38, 4), (48, 4)); sd = r.lay((38, 9), (38, 16))
    r.fork((17, 13), F("gl.p"), "w", "n", "e"); r.fork((21, 13), F("gl.q"), "w", "s", "e"); r.fork((38, 9), F("free"), "e", "n", "s"); r.draw(); H, J, T = (13, 13), (20, 6), (32, 13); hoff, joff = (12, 14), (21, 7); m.fill(8, 13, 12, 15, "o"); m.fill(21, 6, 23, 7, "o"); m.decal("made/bigplate", 31.2, 12.8, 1.8); [m.items.append(dict(pic="made/tunnel", x=47.6, y=y, w=2, dy=.25)) for y in (4, 9)]
    m.states.append(dict(when=is_(F("gl.c"), 2, 3), kind="plank", at=[[19, 22, 23, 23]], late=True)); m.items.append(dict(pic="made/cartbridge", x=18.8, y=23, w=5.4, dy=.05, when=is_(F("gl.c"), 2, 3), flat=True)); m.prop("made/hopper", 13, 12, 2.2, solid=0, dy=-.2)
    RIDE[GL] = on[::-1] + lp[::-1][1:]; toJ, toB, toT = h0 + j[1:], h0 + k0[1:] + br[1:], h0 + k0[1:] + t0[1:]; full = {"flag": F("gl.l")}
    caught = [sett(**{F("free"): True, F("zoom"): True}), A.sfx("clank"), *L("*CLUNK. The iron plate sinks. Far away along the wall, the loop line's points swing over."), mood("funny"), *A.lines(M, ["...ello again! Has anybody got any PICK—"]), {"ride": dict(who="hurtle-zoom-glitter", path=[list(p) for p in lp + sd[1:]], solo=True)}, sett(**{F("zoom"): 0}), {"sfx": "squeal"},
              *A.lines(M, ["*FLUMP. A great cloud of hay goes up. Very slowly, it all comes down again.", "...I've stopped.", "I've STOPPED! Oh, that's PECULIAR. The whole world's going round without me!", "L:We did it! Stay there, Mr Plum! We're coming!"]), toast("Magnus is off! Go and talk to him."), mood("")]
    a = A.thing("zoom-glitter", GL, 48, 9, "Somebody in a cart", [], look="hs-magcart", when={"flag": F("zoom")}); a.pop("talk")
    def off(tail):
        c = f"xcart-0{tail}"; plate = [iff({"not": F("free")}, caught)] if tail else [sett(**{F("hint5"): True}), toast("The plate only sinks a little. The cart's too light.")]
        return [iff({"flag": F("gl.p")}, [iff({"flag": F("gl.q")}, alone(c, toT, "gl.c", 3) + plate, alone(c, toB, "gl.c", 2) + [toast("The cart stops in the gap: a bridge!")])], alone(c, toJ, "gl.c", 1) + [toast("The cart goes up to the high ledge. By itself.")])]
    home = lambda i, p: [iff(full, alone(f"xcart-{i}f", p[::-1], "gl.c", 0), alone(f"xcart-{i}", p[::-1], "gl.c", 0)), sett(**{F("gl.l"): 0}), toast("Ding ding! The cart rolls home and tips itself out.")]
    go = by(F("gl.c"), [[iff(full, off("f"), off(""))], home(1, toJ), home(2, toB), home(3, toT)])
    cart(m, "xcart", "gl.c", [H, J, None, T], [
        [iff(full, [choose("It's full of stone. No room for Lee.", opt("Tip it out", [sett(**{F("gl.l"): 0}), A.sfx("clank")]), opt("Leave it", []))], [iff({"flag": F("gl.p")}, L("*This way goes out over the water. Nobody should ride that bit.", "L:But I could SEND it. Or set the points for the high ledge, and ride up there."), [choose("Ride up to the high ledge?", opt("Off we go!", aboard("xcart-0", H, toJ, "gl.c", 1, joff)), opt("Not yet", []))])])],
        ([choose("Ride back down?", opt("Climb in", aboard("xcart-1", J, toJ[::-1], "gl.c", 0, hoff)), opt("Leave it", []))], None), None, None], load="gl.l")
    for full_ in (0, 1): A.thing("xcart-2" + ("f" if full_ else ""), GL, 21, 21, "The cart", ["*The cart, being a bridge. It's getting quite good at it."], look="hs-cartfull" if full_ else "hs-cart", when={**is_(F("gl.c"), 2, 3), **({"flag": F("gl.l")} if full_ else {"not": F("gl.l")})})
    m.fill(26, 19, 33, 21, "o")
    n1, n2 = ("The near points swing: up to the high ledge.", "The near points swing: out over the water."), ("The far points swing: down, into the gap.", "The far points swing: along the wall, to the iron plate.")
    lever(m, "lx1", 10, 13, "gl.p", *n1); rope(m, "bx1", 8, 13, "The cart bell", go); lever(m, "lx2", 24, 6, "gl.q", *n2, name="The far points lever"); lever(m, "lx3", 29, 20, "gl.q", *n2, name="The far points lever"); rope(m, "bx2", 27, 20, "The cart bell", go)
    m.prop("made/chainpull", 31, 20, 1, solid=0); m._cover(31, 20, 31, 20, "L"); m.light(31, 20, 1.8, "ffd9a0"); A.thing("chain5", GL, 31, 20, "The hopper chain", [iff({"below": {F("gl.c"): 1}}, [iff(full, L("*It's already full to the brim."), [sett(**{F("gl.l"): True}), A.sfx("clank"), *L("*Rumble, rumble, CRASH. Across the water, the cart fills up with stone.")])], L("*Stones rattle down the chute, and there's no cart there. Winnie's voice, far off: \"WHO is going to sweep that UP?\"", "L:Ring the cart home first."))])
    A.thing("slidefoot", GL, 18, 26, "The bottom of a slide", ["*Water comes sheeting down the smooth rock and splashes at the bottom. Lee tries to climb it. He gets one step up, and slides back. So does Charlee, on his tummy.", "L:Too slippery to climb. It only goes one way: down, from over there."]); A.thing("zip", GL, 26, 27, "A slide", L("*A long, smooth, wet slope of rock, going back across to where they came in. A sign says WHEEEE, with an arrow.") + [choose("Slide back to the start?", opt("Wheeee!", [sett(**{F("far5"): 0}), {"sfx": "squeal"}, hop((17, 26))]), opt("Not now", []))]); m.prop("made/slidesign", 25.9, 27, 1.2, solid=0); m._cover(26, 27, 26, 27, "L"); m.decal("made/slide", 18.7, 25.1, 5.6)
    m.prop("made/haystack", 37, 18, 3, solid=3)
    crab = lambda nm, hp, lv, **k: dict(name=nm, look="gl-crystalcrab", skills=["nip", "c.pinch"], hp=hp, level=lv, **k)
    fight4 = A.fight("crabs", "The crystal garden", [crab("Queen crystal crab", 72, 8, shield=True), crab("Crystal crab", 34, 7, back=True)], ["Crystal crabs! Hard as glass, and just as easy to crack, if you get two gadgets to meet.", "They're guarding something shiny."], "The crabs click their claws and let him by", "Chased through the crystals", backdrop="lamproom", kit="gl-spar6", grown=LATER, late=5)
    A.zone(m, (32, 20, 46, 28), {"not": F("crabs")}, [mood("mystery"), "*The biggest crystal in the garden stands up. It has claws.", "L:Why does EVERYTHING up here turn out to have legs?", fight4(["*The queen crab picks a small purple crystal, puts it down in front of Charlee, and pats it. Twice.", "L:I think that's a thank you for going. Come on.", sett(**{F("crabs"): True})]), mood("")])
    for x, y, c, w in ((4, 22, "b07cdc", 2.2), (10, 24, "e08ac0", 1.8), (29, 4, "8a9cf0", 1.8), (33, 26, "e08ac0", 2), (41, 27, "b07cdc", 2.4), (44, 20, "8a9cf0", 2), (6, 12, "b07cdc", 1.7)): m.prop("made/crystal:" + c, x, y, w, solid=1); m.light(x, y, 3.4, c)
    m.light(32, 13, 3, "ffd9a0"); m.light(38, 17, 3.6, "ffe0a0"); m.light(13, 13, 2.8, "ffd9a0"); m.light(44, 5, 3, "ffd9a0")
    A.thing("amethyst", GL, 41, 27, "A purple crystal", ["*Taller than Lee, purple at the tips and clear at the bottom, like a lolly somebody has sucked.", "L:Amethyst. It's quartz with a tiny bit of iron in it. On most beaches, a lot of the sand is quartz too, all worn down small.", "*Charlee looks at the crystal, thinks about beaches, and wags."])
    A.find("ledge5", GL, 32, 5, ["*At the far end of the high ledge, a pickaxe leans on the wall with a pouch hung on it. WELL DONE FOR LOOKING, says a label."], 50); A.find("queen", GL, 45, 25, ["*A nest of tiny crystals, and in the middle of it, a coil of good copper wire. The crabs must have thought it was jewellery."], "gl-copper")
    free = {"flag": F("free")}; S["hurtle.caught"] = A.lines(M, ["*A large man is sitting in a haystack with his helmet on sideways, waving at a wall.", "You must be Lee! I've been trying to say hello to you since the lamps! HELLO! ...There. What a relief.", "L:Are you all right, Mr Plum?", "Never better! Best week of my life. But my legs think they're still going round. Watch this.",
                         "*He stands up, walks in a neat circle, and sits down again exactly where he started.", "L:Who keeps sending the carts round?", "The WEIGHMASTER! It's a machine, the size of a house, right at the very top. Its job is to weigh every cart. Full ones go home. Light ones get sent back to be filled.", "And I'm not a full cart of copper, am I? So it says \"TOO LIGHT\" and off I go again! It isn't being nasty. It just thinks I'm EMPTY.",
                         "L:Nobody told it the mine had shut. It's been waiting thirty years for a full cart.", "Well, somebody ought to tell it. This was a rope across the way on: DANGER, MAGNUS. I don't think we need that any more, do we?", news(M, ["You get a good view from a runaway cart. There's a grey ship been hanging about over the ridge. It's not after copper. It just... looks at the lamps."], ["You see a lot from a runaway cart. There's a whole line of grey ships beyond the ridge now, and the hills under them have gone the colour of dishwater."]), sett(**{F("magnus"): True, Q(6): True}), toast("The way up to the Summit is open.")])
    A.person("magnus5", GL, 36, 19, "hs-magnus", "Magnus Plum", [iff({"flag": F("magnus")}, A.lines(M, ["You go on ahead. I'll catch you up when the floor stops.", "It wants a cart that weighs exactly right. Not a bit over, not a bit under. It's ever so fussy."]), [G["run"]("hurtle.caught")])], when={"flag": F("free"), "not": F("done")}, warm=True)
    A.gate(m, 46, 23, 1, "glitter", shut={"not": F("magnus")}, pic="made/ropeside", deep=2); A.thing("roped", GL, 46, 22, "A rope across the way", ["*A rope, and a sign in Winnie's handwriting. DANGER: MAGNUS. LINE CLOSED UNTIL HE STOPS."], when={"not": F("magnus")})
    keep = [say("", "The little moth lands on the end of Lee's nose, and folds its wings as if it has always lived there."), {"kith": dict(species="mine-gloamer", level=8, id="gl-flicker", name="Flicker", temperament="curious")}, sett(**{F("flicker"): True}), toast("Flicker the lantern moth joins! Menu > Party: choose a critter to travel with Lee.")]
    A.person("flicker", GL, 24, 4, "hs-moth", "A very small lantern moth", L("*A tiny moth is walking up and down inside a glass jar. The lid has slipped shut, and it can't get out.", "L:Oh, you poor thing. Hold still.", "*He lifts the lid. The moth climbs out onto his finger. Its light flickers, and then burns bright gold.") + [iff({"flag": "glKind"}, [choose("It doesn't seem to want to leave.", opt("\"Come home with us?\"", keep), opt("\"Off you go, then.\"", L("*It flies one loop round his head, and sits back down on the jar. It can wait.")))], L("L:Off you go. You're free.", "*It sits on the lid of the jar, glowing, and watches him go."))], when={"not": F("flicker")}, warm=True)
    winnie(m, 6, 19, [iff({"flag": F("done")}, A.lines(W, ["Bing bong! This is the Crystal Hollow. There is hay on the line. There will always be hay on the line."]), [iff({"flag": F("magnus")}, A.lines(W, ["He's off! Up to the Summit with you. The way out's at the far end, past the haystack."]), [iff(free, A.lines(W, ["HE STOPPED! Bing BONG! Did you see the HAY? Go and talk to him, he's over by the haystack!"]), A.lines(W, [iff({"not": F("w5")}, A.lines(W, ["Bing bong! This is the Crystal Hollow, the prettiest station on the line. Please don't lick the crystals.", "*Charlee stops licking a crystal.", sett(**{F("w5"): True})])), "Uncle Magnus comes round that top corner. If the loop points swung the other way, he'd go straight into the hay!", "A heavy cart on the iron plate would do it. But the cart has to be a bridge first, so you can reach the hopper chain. And the lever for THAT is up on the high ledge.", sett(**{F("hint5"): True}), toast("Winnie has put the next step up on the goal line.")]))])])])
    way(m, [(0, 16), (0, 17)], (WH, 37, 3), "down", more={"wh.c": 1}); way(m, [(49, 22), (49, 23)], (WE, 3, 20), "right")
    isle, east = F("isle5"), F("far5"); A.zone(m, (21, 2, 34, 8), {"not": isle}, [sett(**{isle: True})]); A.zone(m, (2, 12, 18, 28), {"flag": isle}, [sett(**{isle: 0})]); A.zone(m, (24, 17, 47, 29), {"not": east}, [sett(**{east: True})]); A.zone(m, (2, 12, 18, 28), {"flag": east}, [sett(**{east: 0})])
    A.aim(m, {"flag": [Q(1), F("free")], "not": [F("done"), east], "below": {F("gl.c"): 2}}, "The bridge has gone! Send the cart back into the gap.", (8, 13)); A.aim(m, {"flag": [Q(1), F("free")], "not": [F("done"), east], "atLeast": {F("gl.c"): 3}}, "The bridge has gone. Ring the cart home, and set the points for the gap.", (8, 13)); A.aim(m, {"flag": [Q(1), F("free")], "not": [F("done"), east]}, "The cart is a bridge. Walk across!", (21, 22))
    A.aim(m, {"flag": [Q(1), east], "not": [F("done"), F("free"), F("hint5")]}, "Swing Magnus into the hay! That iron plate wants something heavy.", (32, 15)); A.aim(m, {"flag": Q(1), "not": [F("done"), F("free"), F("hint5"), east], "below": {F("gl.c"): 1}}, "Send Magnus into the hay. First, get over the water! (Winnie knows this line, if you're stuck.)", (6, 19))
    for w, t, at in (({"flag": [Q(1), F("magnus")]}, "On up to the Summit, at the far end.", (47, 22)), ({"flag": [Q(1), F("free")]}, "Magnus is out! Talk to him by the haystack.", (36, 19)), ({"flag": [Q(1), east, F("gl.l"), F("gl.q")]}, "Full, and set for the plate. Ring the bell!", (27, 20)), ({"flag": [Q(1), east, F("gl.l")]}, "Now set the far points for the iron plate.", (29, 20)),
                     ({"flag": [Q(1), east], "atLeast": {F("gl.c"): 1}}, "Ring the cart home, so it's under the hopper.", (27, 20)), ({"flag": [Q(1), east]}, "Pull the hopper chain to fill the cart.", (31, 20)), ({"flag": [Q(1), isle, F("gl.q")]}, "Pull the lever up here, so the cart will stop in the gap.", (24, 6)), ({"flag": [Q(1), isle]}, "The far points are set for the gap. Ride back down.", J), ({"flag": Q(1), **is_(F("gl.c"), 2, 3)}, "The cart is a bridge. Walk across!", (21, 22)),
                     ({"flag": [Q(1), F("gl.q")], "atLeast": {F("gl.c"): 1}}, "Ring the bell to bring the cart home.", (8, 13)), ({"flag": [Q(1), F("gl.q"), F("gl.p")]}, "Set the near points for the high ledge.", (10, 13)), ({"flag": [Q(1), F("gl.q")]}, "Ride the cart up to the high ledge.", H), ({"flag": Q(1), "atLeast": {F("gl.c"): 1}}, "Ring the bell to bring the cart home.", (8, 13)), ({"flag": [Q(1), F("gl.p")]}, "Both points are set for the gap. Ring the bell to send the cart.", (8, 13)), ({"flag": Q(1)}, "Now set the near points to go out over the water.", (10, 13))): A.aim(m, {**w, "not": F("done")}, t, at)

    m.prop("made/oldcart", 11, 19, 2, solid=2); m.prop("made/crystal:b07cdc", 13, 17, 1.5, solid=1); m.prop("made/crystal:8a9cf0", 28, 26, 1.7, solid=1); m.prop("made/crystal:e08ac0", 38, 24, 1.6, solid=1)
    m.items.append(dict(pic="made/lowfall", x=18.8, y=17, w=4.4, dy=.55)); m.prop("made/giantcrystal", 9, 27, 4, solid=2); m.prop("made/giantcrystal:f090c8", 41, 25, 3.6, solid=2); [m.items.append(dict(pic="made/lightshaft", x=x, y=y, w=4, dy=0, hang=True)) for x, y in ((4, 20), (28, 26), (40, 24), (25, 7))]
    sky(m, "o", "sand", [[176, 136, 216], .92, .95]); dress(A, m, 60, 15, ("made/shards:e8c8ff", 1.6, 3), ("made/shards:f0a0d8", 1.5, 3), ("made/shards:a0b4ff", 1.4, 3), on="R"); dress(A, m, 46, 5, ("made/pebbles:c8a0e0", 1.1, 3), ("made/shards", 1, 5), ("made/shards:e08ac0", .9, 3), ("made/cracks", 1.4, 2), ("made/puddle:c4a8f0", 1.3, 1))

    # ================================================================ 6. The Weighhouse
    m = A.cave(WE, "The Summit", 44, 30, (3, 20), dark=None, open=True, face="86a4cc", top="6a86b0", tall=1.6)
    m.fill(3, 8, 39, 26, "o"); m.room(21, 17, 18.5, 10); m.fill(0, 20, 3, 21, "o"); [m.fill(x, y, x, y, "R") for x in (3, 39) for y in (8, 9, 25, 26)]; m.tunnel([(20, 2), (20, 8)], 3)
    r = Rails(A, m); s0 = r.lay((8, 17), (12, 17)); a0 = r.lay((12, 17), (12, 14), (18, 14), (18, 17)); a1 = r.lay((12, 17), (12, 20), (18, 20), (18, 17)); mid = r.lay((18, 17), (21, 17)); b0 = r.lay((21, 17), (21, 14), (27, 14), (27, 17)); b1 = r.lay((21, 17), (21, 20), (27, 20), (27, 17)); end = r.lay((27, 17), (32, 17)); r.fork((12, 17), F("we.a"), "w", "n", "s"); r.fork((21, 17), F("we.b"), "w", "n", "s"); r.draw()
    RIDE[WE] = (s0 + a1[1:] + mid[1:] + b1[1:] + end[1:])[::-1]; m.decal("made/bigplate", 31.2, 16.8, 1.8)
    for x, y, t, c in ((14, 15, "6", "stone"), (14, 19, "3", "stone"), (23, 15, "4", "gem"), (23, 19, "2", "gem")): m.items.append(dict(pic=f"made/chute:{t}", x=x, y=y, w=2.2, dy=-.1)); m.light(x + 1, y, 2.6, "ffc878")
    lever(m, "la6", 9, 20, "we.a", "First points: up, under the SIX chute.", "First points: down, under the THREE chute.", name="The first lever"); lever(m, "lb6", 11, 23, "we.b", "Second points: up, under the FOUR chute.", "Second points: down, under the TWO chute.", name="The second lever")
    a = A.thing("wcart", WE, 8, 17, "The weighing cart", ["*An empty cart, waiting to be sent."], look="hs-cart")
    weigh = lambda w: {10: ["TEN. TOO HEAVY. BACK YOU GO.", "L:Six and four is ten. Two too many."], 7: ["SEVEN. TOO LIGHT. BACK YOU GO.", "L:Three and four is seven. Ooh, so close!"], 5: ["FIVE. TOO LIGHT. BACK YOU GO.", "L:Three and two is only five."]}[w]
    def trip(p, q, w):
        path = s0 + p[1:] + mid[1:] + q[1:] + end[1:]; out = [{"ride": dict(who="hurtle-wcart", path=[list(t) for t in path], solo=True)}]
        if w != 8: return out + A.lines(K, weigh(w)) + [{"ride": dict(who="hurtle-wcart", path=[list(t) for t in path[::-1]], solo=True)}, sett(**{F("tried"): True})]
        return out + [G["run"]("hurtle.eight")]
    S["hurtle.send"] = [iff({"flag": F("we.a")}, [iff({"flag": F("we.b")}, trip(a1, b1, 5), trip(a1, b0, 7))], [iff({"flag": F("we.b")}, trip(a0, b1, 8), trip(a0, b0, 10))])]
    guard = A.fight("weighmaster", "The Weighmaster", [dict(name="The Weighmaster", look="gl-weighmaster", skills=["c.plates", "c.boom"], hp=190, level=9)], ["The Weighmaster! It wants to weigh EVERYTHING: Lee, Charlee, the snow.", "It's all iron and brass. What do Squirt and Zap do together?"], "The Weighmaster sits down with a clank", "TOO LIGHT. BACK YOU GO.", boss=True, backdrop="lamproom", kit="gl-spar6", grown=LATER, late=5)
    S["hurtle.eight"] = [mood("mystery"), *A.lines(K, ["EIGHT.", "*The needle stops, dead in the middle. Every cog on the mountain goes quiet.", "...EIGHT. A FULL CART. THIRTY YEARS. A FULL CART!", "I HAVE WAITED SO LONG! I MUST CHECK IT! I MUST CHECK EVERYTHING! NOBODY MOVE!", "L:Oh no. It's TOO happy.", "*Two enormous iron arms unfold. One picks up a barrel. One reaches for Charlee."]), mood("armada"),
                         guard([mood("tender"), *A.lines(K, ["*The arms droop. The big brass face looks down at Lee, and its needle trembles.", "DID I DO IT WRONG?", "L:No. You did it exactly right. You did your job for thirty years, all on your own, and nobody came to tell you that you'd finished.", "...FINISHED?", "L:Somebody should have walked up here years ago and said thank you. So. Thank you.", "*For a long time the Weighmaster doesn't say anything at all. A small drip of oil runs down its dial.", "L:The mine's shut. There aren't any more full carts. But there's lots of people who'd love a ride.", "PEOPLE ARE TOO LIGHT.",
                                "*Lee climbs up and looks at the brass card in the slot. FULL CART: 8. He pulls it out, and turns it over. There's writing on the back, in very small letters, from whoever built it.", "*PASSENGERS. ANY WEIGHT WILL DO.", "*He slides it back in, that way round. The Weighmaster looks at him. The needle swings, wobbles, and settles right in the middle.", "LEE. EXACTLY RIGHT.", "DOG. EXACTLY RIGHT.", "C:Wuff!", "L:We live in a lighthouse. If you ever see the big lamp lit for you, will you come?", "I WILL COME. I WILL COUNT EVERYBODY IN. I AM VERY GOOD AT COUNTING."]), sett(**{F("beat"): True}), A.sfx("ding"), *L("*Behind it, a door that has been shut for thirty years rolls open."), toast("The strongroom is open."), mood("")])]
    rope(m, "bx6", 6, 19, "The cart bell", [iff({"flag": F("beat")}, L("*Ding! The Weighmaster waves at him."), [G["run"]("hurtle.send")])])
    A.person("weighm", WE, 34, 14, "hs-weigh", "The Weighmaster", [iff({"flag": F("met6")}, A.lines(K, ["ONE BOY. STILL TOO LIGHT. BACK YOU GO."]) + [{"hop": {"x": 5, "y": 18}}, toast("It won't listen to anything but a cart that weighs exactly eight.")], [mood("mystery"), sett(**{F("met6"): True}), *A.lines(K, ["NEXT CART. FULL CARTS WEIGH EIGHT. NOT NINE. NOT SEVEN AND A HALF. EIGHT.", "L:Excuse me. The mine's closed.", "IS THAT A CART?", "L:No, it's...", "*An iron claw picks Lee up very gently by the back of the coat, and puts him on the scale.", "ONE BOY. TOO LIGHT. ONE DOG. TOO WAGGY. BACK YOU GO."]), {"hop": {"x": 5, "y": 18}}, *L("L:Right. It won't listen to anything but a cart that weighs exactly eight."), mood("")])], when={"not": F("beat")}, warm=True)
    A.person("weighm2", WE, 34, 14, "hs-weigh2", "The Weighmaster", A.lines(K, ["LEE. EXACTLY RIGHT.", "WINNIE. EXACTLY RIGHT. MAGNUS. EXACTLY RIGHT, AND FULL OF SANDWICHES.", news(K, ["GREY SHIP, NOON. I WEIGHED ITS SHADOW. IT WEIGHS NOTHING. I DO NOT LIKE IT."], ["GREY SHIPS: ELEVEN. LAMPS STILL LIT IN THE VALLEY: ALL OF THEM. I COUNT THEM EVERY NIGHT NOW."])]), when={"flag": F("beat")}, warm=True)
    m._cover(33, 13, 35, 14, "L"); m.light(34, 11, 5, "ffd080"); m.items.append(dict(pic="made/pipes6", x=26, y=9, w=4, dy=.1)); m._cover(26, 9, 29, 9, "L")
    m.prop("made/bigscale", 5, 25, 3.4, solid=3); m.prop("made/crates", 36, 23, 2, solid=2); m.prop("made/hcart:ore", 28, 25, 2, solid=2); [m.light(x, y, 3.4, "ffb870") for x, y in ((8, 11), (14, 11), (28, 11), (10, 25), (30, 24), (20, 24), (37, 19))]
    A.thing("scale", WE, 6, 25, "A brass balance", ["*A great pair of scales: a beam on a post, with a pan at each end. In one pan is a stone with 8 painted on it.", "L:When both sides weigh the same, it sits level. If you add it up right, that is.", "*Charlee puts one paw in the empty pan. It goes DOWN. He takes the paw out, fast."])
    A.thing("board6", WE, 14, 23, "A chalk board", ["*TODAY'S FULL CART: EIGHT. Somebody has written it out thirty years' worth of times.", "*Under it: a map of the line. First points: SIX or THREE. Second points: FOUR or TWO.", "L:The cart goes under one chute from each pair. So I need two numbers that make eight."]); m.prop("made/slate", 13.3, 23, 2.2, solid=0); m._cover(13, 23, 14, 23, "L")
    m.fill(16, 1, 26, 4, "o"); A.gate(m, 20, 6, 3, "strong", shut={"not": F("beat")}, pic="made/vaultdoor"); A.thing("vaultlook", WE, 21, 6, "The strongroom door", ["*A round brass door in the rock, as thick as Lee is tall. A label says: OPENS WHEN THE WORK IS DONE."], when={"not": F("beat")})
    prize = [mood("wonder"), "*The strongroom isn't full of gold. It's full of lunch tins, polished boots, birthday cards and a hundred little brass lamps: everything the miners ever left behind, weighed, labelled, and kept safe.", "*On a cushion in the middle is a gold needle, just like the one on the Weighmaster's face. The label says: SPARE. FOR WHOEVER GETS IT RIGHT.", sett(**{F("prize"): True}), {"add": {"have.gl-goldneedle": 1}}, toast("Found: The Weighmaster's needle. Menu > Party: give it to someone to wear."), {"pay": -120, "then": []}, toast("Found: 120 coin"), mood("")]
    A.thing("prize", WE, 21, 2, "A cushion with something gold on it", prize, when={"not": F("prize")}); m.look["decals"].insert(0, ["made/roomtiles", 16.9, 1.3, 9.2]); m.prop("made/cushion", 20.4, 2, 2.2, solid=0, when={"not": F("prize")}); m.prop("made/cushion:empty", 20.4, 2, 2.2, solid=0, when={"flag": F("prize")}); [m.prop("made/lampshelf", x, 2, 2, solid=2) for x in (16, 18, 23, 25)]; m.prop("made/lostthings", 16, 4, 2.6, solid=2); m.prop("made/lostthings:2", 24, 4, 2.6, solid=2)
    A.thing("lost", WE, 17, 4, "Things people left behind", ["*Lunch tins. Polished boots. A birthday card: TO BIG JOAN, FROM LITTLE JOAN AND NORMAL JOAN. Every one has a neat label with its weight on it.", "L:It kept everything. In case anybody came back.", "*There's one tin labelled BISCUITS, KEITH'S. It's very light indeed."]); m._cover(21, 2, 21, 2, "L"); m.light(21, 2, 3.6, "ffe08a")
    S["hurtle.finale"] = [mood("triumph"), *A.lines(M, ["*A cart rolls in all by itself, very smoothly, and stops exactly at the platform. Magnus gets out of it. Then he gets back in, and out again, just because he can.", "It let me OFF! It said \"MAGNUS, EXACTLY RIGHT!\" Nobody's ever said that to me before!"]), *A.lines(W, ["Bing bong! This is a special announcement! The Hurtlestone Mine is OPEN! For RIDES!", "And Aunt Bea says well done, and it's teatime. ALL ABOARD!"]), G["run"]("hurtle.home"), sett(**{F("done"): True, Q("end"): True}),
                          *L("*The cart rolls into the Halt and stops, exactly at the platform. It's a while before anybody can speak. Charlee's ears are inside out.", "L:...AGAIN!"), toast("The Hurtlestone Mine is finished! The Express at the Halt goes all the way up and back."), mood("")]
    A.person("winnie6", WE, 24, 23, "hs-winnie", "Winnie Wagstaff", [iff({"flag": F("done")}, A.lines(W, ["Bing bong! This is the Summit. Change here for down."]), [iff({"flag": F("prize")}, [choose("Winnie has a flag in each hand.", opt("\"We're ready to go!\"", [G["run"]("hurtle.finale")]), opt("\"Just a minute.\"", A.lines(W, ["The next cart leaves when you say so. I'm very flexible."])))],
             [iff({"flag": F("beat")}, A.lines(W, ["You FIXED it! It said I was EXACTLY RIGHT!", "The strongroom's open, at the top. Go and look! Then come and tell me when you're ready to go home."]), A.lines(W, ["Bing bong. This is the Summit. Please don't shout, it can hear us.", "It only cares about one thing: a cart that weighs EIGHT. The points choose which chutes it goes under. The bell sends it."]))])])], warm=True)
    hall = [iff({"flag": F("done")}, [choose("Ride the whole line, all the way down to the Halt?", opt("All aboard!", [G["run"]("hurtle.home")]), opt("Not yet", []))], L("*A smart green cart with a sign on it: EXPRESS. OUT OF ORDER UNTIL SOMEBODY CHEERS UP THE WEIGHMASTER."))]
    A.thing("express2", WE, 18, 25, "The Express", hall, look="hs-express"); A.thing("express", HA, 19, 18, "The Express", [choose("The Express: all the way up to the Summit?", opt("All aboard!", [fade("Clickety-clack, clickety-clack, all the way up."), goto(WE, 18, 23, "up")]), opt("Not now", []))], look="hs-express", when={"flag": F("done")})
    way(m, [(0, 20), (0, 21)], (GL, 47, 22), "left", more={"far5": True})
    for w, t, at in (({"flag": [Q(1), F("prize")]}, "Tell Winnie you're ready to go home.", (24, 23)), ({"flag": [Q(1), F("beat")]}, "The strongroom is open, at the top!", (21, 4)), ({"flag": [Q(1), F("we.b"), F("tried")], "not": [F("done"), F("we.a"), F("beat")]}, "Six and two... that's eight! Ring the bell.", (6, 19)), ({"flag": [Q(1), F("tried")]}, "Two numbers that make EIGHT: six or three, and four or two. Pull the levers, then ring.", (9, 20)), ({"flag": Q(1)}, "Make a cart that weighs EIGHT. The levers choose the chutes, the bell sends it.", (6, 19))): A.aim(m, {**w, "not": w.get("not", F("done"))}, t, at)

    m.prop("made/barrels", 4, 12, 1.8, solid=1); m.prop("made/crates", 17, 12, 2, solid=2); m.prop("made/bench", 25, 12, 2, solid=2); m.prop("made/oldcart", 36, 12, 2, solid=2); m.prop("made/ropecoil", 24, 26, 1.2, solid=1); m.prop("made/stamps", 33, 25, 2, solid=2)
    m.look["paved"] = [[28, 14, 39, 20], [16, 1, 26, 5]]; r3 = Rails(A, m); r3.lay((16, 25), (20, 25)); r3.buffer(16, 25); r3.buffer(20, 25); r3.draw(); m.look["decals"].insert(0, ["made/tiles", 29.6, 15.6, 9]); sky(m, "*", "snow"); [m.items.append(dict(pic="made/polebunting", x=x, y=y, w=6, dy=-1.6, hang=True)) for x, y in ((4, 12), (12, 12), (24, 12))]
    for x, y in ((5, 11), (12, 10), (31, 10), (38, 15), (37, 21), (20, 11), (9, 26), (16, 27), (27, 27)): m.prop("made/pine:snow", x, y, 1.8, solid=1) if m.g[y][x] == "*" else None
    dress(A, m, 30, 6, ("made/tickets", 1.1, 3), ("made/flowers:6a8af0", 1, 3), ("made/pebbles:8a9cb8", 1, 3)); dress(A, m, 50, 16, ("made/pebbles:8a9cb8", 1.4, 3), ("made/pine:snow", 1.8, 3), on="R")

    # home again: the whole line, downhill, without stopping
    CRY = {WE: "\"NEXT STOP: EVERYWHERE!\"", GL: "Round the top of the Crystal Hollow, with rainbows on everybody's faces...", WH: "...straight DOWN the cliff at Wheelwater...", GR: "...SPLASH, through the waterfall...", LA: "...and here comes the JUMP...", HA: "...and down through the heather to the Halt!"}
    home = [sett(**{F("grand"): True})]
    for i, mid_ in enumerate((WE, GL, WH, GR, LA, HA)):
        w = RIDE[mid_]; ex = A.thing(f"ride{i}", mid_, *w[0], "The Express", [], look="hs-express", when={"flag": F("grand")}); ex.pop("talk")
        home += ([goto(mid_, *w[0], "down")] if i else []) + [toast(CRY[mid_]), hop(w[0]), {"ride": dict(who=f"hurtle-ride{i}", path=[list(p) for p in w], **leap(w))}] + ([{"sfx": "splash"}] if mid_ == GR else [])
    for mid_ in RIDE: A.maps[mid_].aims.insert(0, dict(when={"flag": F("grand")}, text="Hold on to your hat! Press {confirm} to ring the bell!"))
    S["hurtle.home"] = home + [sett(**{F("grand"): 0}), goto(HA, 20, 19, "down")]

    # the way in: a stair beside the great engine hall, up into the hills
    G["steps"] += [{"map": CH, "at": [x, 0], "do": [iff({"stage": after(35)}, [iff({"stage": "g34"}, L("*A stair goes up into the hills beside the engine hall. Not now, though. Clanghammer needs him here."), [iff({"not": F("been")}, L("*A steep little stair, up beside the engine hall. After an hour's climb there's nothing but heather, wind, and a very faint clickety-clack.") + [sett(**{F("been"): True})]), goto(HA, 2, 20, "right")])], L("*A stair goes up into the hills beside the engine hall. Not now, though. Clanghammer needs him here."))]} for x in (8, 9)]
    A.patch(CH, {(8, 0): "exit", (9, 0): "exit", (8, 1): "steps", (9, 1): "steps"})
    A.thing("chsign", CH, 7, 3, "A signpost", ["*TO THE HILLS, AN HOUR ON FOOT. Under it, in chalk: HURTLESTONE HALT. MIND THE CARTS. NOBODY KNOWS WHO'S SENDING THEM."])
    A.recruit("magnus", "Magnus Plum", "Cart rider", "front", ["r.dash", "r.lift"], "build", "hs-magnus", ("vanguard", ["might", "grit"], ["finesse"]), short="Magnus")
    A.person("magnus1", HA, 17, 19, "hs-magnus", "Magnus Plum", [iff({"flag": "chair.nan"}, A.lines(M, ["Lee! I've been thinking. I've been round that mine four hundred and six times, and the best bit was when somebody came to get me.", "The biggest lamp in the world, and you go out and fetch people home to it? I'd like to be on the fetching side for a change. I'm strong as a cart and nearly as fast."]) + [choose("Ask Magnus to join the lighthouse?", opt("\"Come with us!\"", [say(M, "HELLOOOO, LIGHTHOUSE!"), sett(**{"met.magnus": True}), toast("Magnus Plum joins the lighthouse! Menu > Party: choose who travels with Lee.")]), opt("\"Not just yet.\"", A.lines(M, ["I'll be here. I'm not going ANYWHERE. It's lovely."])))], A.lines(M, ["I'm standing still! Look at me! I could do this all day!"]))], when={"flag": F("done"), "not": ["met.magnus", "recruited.magnus"]}, warm=True)
    for sp, fam, nm, tem, look in (("mine-gloamer", "gloamer", "Lantern moth", "curious", "gl-lampmoth"), ("coin-delver", "delver", "Copper beetle", "stubborn", "gl-copperbeetle"), ("crystal-brineback", "brineback", "Crystal crab", "proud", "gl-crystalcrab")): critters.KINDS[sp] = critters.K(sp, fam, nm, "", tem); critters.OWN[sp] = look
    A.quests.append(dict(id="hurtle", name="The man who can't get off", giver=W, steps=["Ride the cart up to the Hurtlestone Mine.", "Get past the two sets of points in the Red Canyon.", "Cross the gap at the Copper Falls, and open the gate.", "Share out the river in Wheelwater Meadow.", "Send Magnus into the hay at the Crystal Hollow.", "Make a cart that weighs exactly eight, and see to the Weighmaster."])); A.where = {"hurtle": ("Winnie Wagstaff", HA)}
    for mid_, fs in LEVERS.items(): A.maps[mid_].resets += [F(k) for k in fs]
    A.goal(F("done"), quiet=[F(k) for k in ("flicker", "hint3", "hint5", "threw", "asked", "hayed", "rode", "river", "bell3", "w2", "w3", "w4", "w5", "met6", "tried", "been", "zoom", "grand")])


# how the way in is joined to Clanghammer's finished painting: python3 tools/godlee/cities.py join hurtle
JOIN = [dict(mid=CH, ways=[], stairs=[(8.05, 0, 9.95, 2.35)], things=[("made/noticepost", 6.95, 3.9, 1.1), ("made/heather", 7.1, 1.3, 1.1)])]


def art(A):
    """The mine's pictures, painted with cityart's brushes. k: pixels to a tile."""
    import numpy as np
    from PIL import Image, ImageDraw, ImageFilter, ImageFont
    thing, shade, INK = A.thing, A.shade, A.INK
    IRON, RUST, WOOD, BRASS, RED, CREAM = (112, 116, 128), (150, 84, 56), (146, 100, 60), (222, 172, 70), (182, 54, 44), (240, 228, 200)
    def bar(im, a, b, w, col, k):  # a thick rod between two points
        (x0, y0), (x1, y1) = a, b; n = math.hypot(x1 - x0, y1 - y0) or 1; dx, dy = -(y1 - y0) / n * w / 2, (x1 - x0) / n * w / 2
        p = [((x0 + dx) * k, (y0 + dy) * k), ((x1 + dx) * k, (y1 + dy) * k), ((x1 - dx) * k, (y1 - dy) * k), ((x0 - dx) * k, (y0 - dy) * k)]
        xs, ys = [q[0] for q in p], [q[1] for q in p]; shade(im, (min(xs) - 8, min(ys) - 8, max(xs) + 8, max(ys) + 8), col, lambda m: m.polygon(p, fill=255), .7, 1.2, 3)
    def disc(im, x, y, r, col, k, lo=.6, hi=1.3): shade(im, ((x - r) * k - 8, (y - r) * k - 8, (x + r) * k + 8, (y + r) * k + 8), col, lambda m: m.ellipse(((x - r) * k, (y - r) * k, (x + r) * k, (y + r) * k), fill=255), lo, hi, 3)
    def box(im, x0, y0, x1, y1, col, k, r=.06, lo=.6, hi=1.2): shade(im, (x0 * k - 8, y0 * k - 8, x1 * k + 8, y1 * k + 8), col, lambda m: m.rounded_rectangle((x0 * k, y0 * k, x1 * k, y1 * k), int(r * k), fill=255), lo, hi, 4)
    def glow(im, x, y, r, col, k, a=110):
        g = Image.new("RGBA", im.size, (*col, 0)); ImageDraw.Draw(g).ellipse(((x - r) * k, (y - r) * k, (x + r) * k, (y + r) * k), fill=(*col, a)); im.alpha_composite(g.filter(ImageFilter.GaussianBlur(k * r * .35)))

    @thing(2, 1.9)
    def hcart(im, d, k, load=""):  # a tub on wheels: red paint, brass corners. load: stone, ore, water, hay, gem, or a colour of nothing
        full = {"stone": (138, 132, 128), "ore": (72, 158, 128), "gem": (178, 128, 214), "hay": (224, 186, 96)}
        paint, strap = ((58, 122, 84), (38, 86, 60)) if load == "express" else (RED, (132, 40, 34))
        for x in (.5, 1.5): disc(im, x, 1.62, .22, IRON, k); disc(im, x, 1.62, .08, BRASS, k)
        if load in full:
            r = np.random.default_rng(4)
            for row, n in ((2, 2), (1, 4), (0, 6)):
                for i in range(n): disc(im, 1 + (i - (n - 1) / 2) * .27 + r.uniform(-.03, .03), .62 - row * .17 + r.uniform(-.03, .03), r.uniform(.15, .2), full[load], k)
        if load == "water": shade(im, (.2 * k, .5 * k, 1.8 * k, .9 * k), (92, 178, 206), lambda m: m.ellipse((.24 * k, .56 * k, 1.76 * k, .86 * k), fill=255), .9, 1.25)
        p = [(.12, .68), (1.88, .68), (1.68, 1.5), (.32, 1.5)]
        shade(im, (.05 * k, .6 * k, 1.95 * k, 1.56 * k), paint, lambda m: m.polygon([(x * k, y * k) for x, y in p], fill=255), .55, 1.25, 5)
        box(im, .04, .6, 1.96, .78, IRON, k); q = ImageDraw.Draw(im)
        for a, b in (((.62, .8), (.68, 1.48)), ((1.38, .8), (1.32, 1.48))): bar(im, a, b, .1, strap, k)
        for x, y in ((.3, .92), (1.7, .92), (.42, 1.36), (1.58, 1.36)): disc(im, x, y, .05, BRASS, k)
        box(im, .3, 1.46, 1.7, 1.58, (86, 82, 88), k)

    def sleepers(im, k, pts, wide=.78):  # sleepers and two rails along a smooth path (points in tiles)
        P = np.array(pts, float); seg = np.hypot(*np.diff(P, axis=0).T); L = np.concatenate([[0], np.cumsum(seg)]); n = max(2, round(L[-1] / .25))
        at = lambda t: np.array([np.interp(t, L, P[:, 0]), np.interp(t, L, P[:, 1])])
        for i in range(n):
            t = (i + .5) * L[-1] / n; c = at(t); v = at(min(L[-1], t + .05)) - at(max(0, t - .05)); v /= np.hypot(*v) or 1; o = np.array([-v[1], v[0]]) * wide / 2
            bar(im, c - o, c + o, .11, (112, 78, 50), k)
        d = ImageDraw.Draw(im); T = np.linspace(0, L[-1], max(3, int(L[-1] * 12)))
        for s in (-1, 1):
            line = []
            for t in T: c = at(t); v = at(min(L[-1], t + .05)) - at(max(0, t - .05)); v /= np.hypot(*v) or 1; line.append(tuple((c + np.array([-v[1], v[0]]) * .25 * s) * k))
            d.line(line, fill=INK, width=int(.095 * k), joint="curve"); d.line(line, fill=(176, 182, 194), width=int(.055 * k), joint="curve"); d.line([(x - 2, y - 3) for x, y in line], fill=(232, 236, 242), width=int(.016 * k), joint="curve")
    def bend(a, b, c, n=14): return [((1 - t) ** 2 * a[0] + 2 * t * (1 - t) * b[0] + t * t * c[0], (1 - t) ** 2 * a[1] + 2 * t * (1 - t) * b[1] + t * t * c[1]) for t in np.linspace(0, 1, n)]
    SIDE = {"n": (.5, 0), "s": (.5, 1), "w": (0, .5), "e": (1, .5)}
    @thing(1, 1)
    def rail(im, d, k, ends="we"): a, b = SIDE[ends[0]], SIDE[ends[1]]; sleepers(im, k, bend(a, (.5, .5), b) if {*ends} not in ({"w", "e"}, {"n", "s"}) else [a, b])
    @thing(1, 1)
    def switch(im, d, k, spec="we-wn"):  # points: the way that is shut lies dull underneath, the way that is set shines on top, with a gold arrow
        on, off = spec.split("-"); rail(im, d, k, off); a = np.asarray(im).copy(); a[..., :3] = a[..., :3] * .45; a[..., 3] = a[..., 3] * .75; im.paste(Image.fromarray(a.astype(np.uint8)), (0, 0)); rail(im, ImageDraw.Draw(im), k, on)
        x, y = SIDE[on[1]]; cx, cy = .5 + (x - .5) * .5, .5 + (y - .5) * .5; vx, vy = (x - .5) * 2, (y - .5) * 2; t = [(cx + vx * .26, cy + vy * .26), (cx - vx * .1 - vy * .22, cy - vy * .1 + vx * .22), (cx - vx * .1 + vy * .22, cy - vy * .1 - vx * .22)]
        shade(im, (0, 0, k, k), (250, 206, 74), lambda m: m.polygon([(p[0] * k, p[1] * k) for p in t], fill=255), .85, 1.15, 4)
    @thing(1, 1)
    def buffer(im, d, k, _="1"):
        for x in (.2, .8): bar(im, (x, .95), (x, .3), .13, WOOD, k)
        box(im, .06, .34, .94, .62, RED, k); q = ImageDraw.Draw(im); [q.rectangle((x * k, .36 * k, (x + .14) * k, .6 * k), fill=CREAM) for x in (.26, .6)]
        for x in (.24, .76): disc(im, x, .72, .1, IRON, k)

    @thing(1.2, 1.7)
    def hlever(im, d, k, way="l"):  # a points lever, leaning left or right, with a flag of colour so it reads from across a cave
        box(im, .22, 1.2, .98, 1.58, IRON, k); q = ImageDraw.Draw(im); q.pieslice((.3 * k, .92 * k, .9 * k, 1.52 * k), 180, 360, fill=(92, 94, 104), outline=INK, width=5)
        t = (.18, .3) if way == "l" else (1.02, .3); bar(im, (.6, 1.25), t, .11, (196, 200, 208), k); disc(im, *t, .15, (64, 132, 190) if way == "l" else (236, 152, 46), k); disc(im, .6, 1.24, .1, BRASS, k)
    @thing(1, 1.9)
    def callbell(im, d, k, _="1"):  # the bell that calls a cart back
        bar(im, (.3, 1.85), (.3, .2), .12, WOOD, k); bar(im, (.26, .26), (.82, .26), .1, WOOD, k)
        shade(im, (.44 * k, .3 * k, .98 * k, .95 * k), BRASS, lambda m: m.polygon([(.62 * k, .38 * k), (.8 * k, .38 * k), (.86 * k, .7 * k), (.95 * k, .84 * k), (.47 * k, .84 * k), (.56 * k, .7 * k)], fill=255), .6, 1.35); disc(im, .71, .9, .06, (120, 84, 40), k); ImageDraw.Draw(im).line((.71 * k, .94 * k, .71 * k, 1.35 * k), fill=(206, 60, 48), width=9)
    @thing(2.2, 3)
    def hopper(im, d, k, load="stone"):  # stone waits in the bin; pull the chain and it drops
        for x in (.25, 1.95): bar(im, (x, 2.95), (x, 1.0), .16, WOOD, k)
        r = np.random.default_rng(2)
        for row, n in ((1, 4), (0, 7)):
            for i in range(n): disc(im, 1.1 + (i - (n - 1) / 2) * .25, .36 - row * .15 + r.uniform(-.03, .03), .17, (138, 132, 128) if load == "stone" else (178, 128, 214), k)
        shade(im, (.05 * k, .3 * k, 2.15 * k, 1.75 * k), WOOD, lambda m: m.polygon([(.1 * k, .36 * k), (2.1 * k, .36 * k), (1.45 * k, 1.6 * k), (.75 * k, 1.6 * k)], fill=255), .55, 1.2, 5); q = ImageDraw.Draw(im); [q.line(((.1 + t * .52) * k, (.36 + t) * k, (2.1 - t * .52) * k, (.36 + t) * k), fill=(94, 60, 34), width=7) for t in (.32, .64, .96)]
        box(im, .7, 1.56, 1.5, 1.78, IRON, k); q.line((1.75 * k, 1.1 * k, 1.75 * k, 2.2 * k), fill=(90, 92, 100), width=8); disc(im, 1.75, 2.24, .1, RED, k)
    @thing(3, 2.6)
    def prop(im, d, k, _="1"):  # a timber frame holding the roof up, with a lamp on it
        for x in (.22, 2.78): bar(im, (x, 2.55), (x, .4), .3, WOOD, k)
        bar(im, (0, .34), (3, .34), .34, (164, 114, 68), k)
        for a, b in (((.3, 1.0), (.85, .46)), ((2.7, 1.0), (2.15, .46))): bar(im, a, b, .17, WOOD, k)
        glow(im, 1.5, .95, .5, (255, 200, 96), k); ImageDraw.Draw(im).line((1.5 * k, .5 * k, 1.5 * k, .72 * k), fill=INK, width=8); box(im, 1.34, .72, 1.66, 1.14, (255, 214, 120), k, .05, .95, 1.1); box(im, 1.28, .66, 1.72, .78, IRON, k)
    @thing(2.4, 2.4)
    def crystal(im, d, k, col="b07cdc"):
        c = np.array(A.rgbof(col)); glow(im, 1.2, 1.5, .85, tuple(int(v) for v in c), k, 70)
        for x, h, w, lean, b in ((.5, 1.0, .3, -.28, .85), (1.9, 1.15, .32, .26, .9), (.85, 1.6, .36, -.12, 1.0), (1.55, 1.75, .38, .12, 1.05), (1.2, 2.05, .44, 0, 1.15)):
            base, top = 2.25, 2.25 - h; pts = [(x - w / 2, base), (x - w / 2 + lean, top + w * .8), (x + lean, top), (x + w / 2 + lean, top + w * .8), (x + w / 2, base)]; col2 = tuple(int(min(255, v * b)) for v in c)
            shade(im, (0, 0, 2.4 * k, 2.4 * k), col2, lambda m: m.polygon([(p[0] * k, p[1] * k) for p in pts], fill=255), .6, 1.35, 4)
            q = ImageDraw.Draw(im); q.polygon([(pts[1][0] * k, pts[1][1] * k), (pts[2][0] * k, pts[2][1] * k), ((x + lean) * k, (top + w * .95) * k), (x * k, base * k), (pts[0][0] * k, base * k)], fill=tuple(int(min(255, v * 1.22)) for v in col2)); q.line((pts[2][0] * k, pts[2][1] * k, (x + lean) * k, (top + w * .95) * k), fill=(255, 255, 255), width=5)
    @thing(2, 1.3)
    def copper(im, d, k, _="1"):  # native copper gone green outside, bright where it is chipped
        r = np.random.default_rng(9)
        for i in range(13): x, y, z = .3 + r.uniform(0, 1.4), .95 - r.uniform(0, .6) * (1 - abs(i - 6) / 9), r.uniform(.16, .27); disc(im, x, y, z, (70, 160, 132) if i % 4 else (206, 116, 70), k)
    @thing(6, 6)
    def bigwheel(im, d, k, _="1"):  # the Wheel Hall's own wheel: iron-red, bucketed, taller than a house
        c = 3; q = ImageDraw.Draw(im)
        for i in range(20): a = i * math.pi / 10; bar(im, (c + 2.35 * math.cos(a), c + 2.35 * math.sin(a)), (c + 2.9 * math.cos(a + .1), c + 2.9 * math.sin(a + .1)), .2, (132, 88, 56), k)
        for r0, col in ((2.55, RUST), (2.0, RUST)): q = ImageDraw.Draw(im); q.ellipse(((c - r0) * k, (c - r0) * k, (c + r0) * k, (c + r0) * k), outline=INK, width=int(.24 * k)); q.ellipse(((c - r0 + .03) * k, (c - r0 + .03) * k, (c + r0 - .03) * k, (c + r0 - .03) * k), outline=col, width=int(.17 * k))
        for i in range(8): a = i * math.pi / 4 + .2; bar(im, (c, c), (c + 2.45 * math.cos(a), c + 2.45 * math.sin(a)), .17, (176, 104, 70), k)
        disc(im, c, c, .5, IRON, k); disc(im, c, c, .22, BRASS, k)
    @thing(3, 3.2)
    def haltsign(im, d, k, _="1"):  # HURTLESTONE HALT, in proud home-made lettering
        for x in (.4, 2.6): bar(im, (x, 3.15), (x, .6), .16, WOOD, k)
        box(im, .1, .5, 2.9, 1.55, CREAM, k, .1, .85, 1.05); ImageDraw.Draw(im).rounded_rectangle((.2 * k, .6 * k, 2.8 * k, 1.45 * k), 20, outline=RED, width=10)
        from PIL import ImageFont
        f = ImageFont.load_default(int(.34 * k)); q = ImageDraw.Draw(im)
        for t, y in (("HURTLESTONE", .66), ("HALT", 1.03)): w = q.textlength(t, font=f); q.text((1.5 * k - w / 2, y * k), t, fill=(70, 34, 26), font=f)
    @thing(5, 5)
    def weighmaster(im, d, k, mood="busy"):  # the great cart-weighing machine: a brass face for a dial, two loader arms, and a very firm opinion
        for s in (-1, 1):
            x = 2.5 + s * 1.35; bar(im, (x, 2.3), (x + s * .75, 1.4), .3, IRON, k); bar(im, (x + s * .75, 1.4), (x + s * .85, 2.9), .26, IRON, k); disc(im, x + s * .75, 1.4, .24, BRASS, k)
            for t in (-.28, .28): bar(im, (x + s * .85, 2.85), (x + s * .85 + t, 3.4), .16, RUST, k)
        box(im, .7, 4.2, 4.3, 4.85, (92, 88, 96), k); box(im, 1.1, 2.2, 3.9, 4.35, RED, k, .16)
        for x in (1.3, 3.7):
            for y in (2.45, 3.2, 3.95): disc(im, x, y, .07, BRASS, k)
        box(im, 1.6, 3.35, 3.4, 4.1, (52, 44, 46), k); q = ImageDraw.Draw(im); [q.line(((1.72 + i * .2) * k, 3.45 * k, (1.72 + i * .2) * k, 4.0 * k), fill=(206, 160, 70), width=9) for i in range(9)]
        disc(im, 2.5, 1.75, 1.32, BRASS, k); disc(im, 2.5, 1.75, 1.1, CREAM, k, .88, 1.05); q = ImageDraw.Draw(im)
        for i in range(11): a = math.pi * (1 + i / 10); q.line(((2.5 + .92 * math.cos(a)) * k, (1.75 + .92 * math.sin(a)) * k, (2.5 + 1.05 * math.cos(a)) * k, (1.75 + 1.05 * math.sin(a)) * k), fill=INK, width=9)
        for x in (2.08, 2.92): disc(im, x, 1.72, .2, (255, 255, 250), k, .95, 1.05); disc(im, x + (.04 if mood == "busy" else 0), 1.74, .09, (40, 30, 34), k)
        if mood == "busy": bar(im, (1.82, 1.36), (2.3, 1.5), .09, (70, 40, 30), k); bar(im, (3.18, 1.36), (2.7, 1.5), .09, (70, 40, 30), k); ImageDraw.Draw(im).arc((2.1 * k, 2.12 * k, 2.9 * k, 2.6 * k), 200, 340, fill=INK, width=14)
        else: ImageDraw.Draw(im).arc((2.0 * k, 1.8 * k, 3.0 * k, 2.45 * k), 20, 160, fill=INK, width=14)
        bar(im, (2.5, 1.2), (3.1 if mood == "busy" else 2.5, .82 if mood == "busy" else .66), .07, RED, k); box(im, 2.1, .1, 2.9, .5, IRON, k)

    def words(im, k, t, x, y, size, col=(70, 34, 26)): f = ImageFont.load_default(int(size * k)); q = ImageDraw.Draw(im); q.text((x * k - q.textlength(t, font=f) / 2, y * k), t, fill=col, font=f)
    @thing(1, 1)
    def crossing(im, d, k, _="1"):  # boards laid over the rails: the one place to walk across
        for i in range(3): box(im, 0, .04 + i * .32, 1, .32 + i * .32, (170 - i * 8, 122, 76), k, .02)
        q = ImageDraw.Draw(im); [q.line((0, y * k, k, y * k), fill=(196, 202, 212), width=int(.06 * k)) for y in (.25, .75)]
    @thing(1.2, 1.2)
    def trestle(im, d, k, _="1"):  # timber legs standing in the water, under the track
        for a, b in (((.1, .1), (.1, 1.15)), ((1.1, .1), (1.1, 1.15)), ((.1, .2), (1.1, 1.05)), ((1.1, .2), (.1, 1.05))): bar(im, a, b, .12, (112, 78, 50), k)
    @thing(3, 3)
    def pitprop(im, d, k, _="1"):  # two posts and a beam, and a lamp hung from it
        for x in (.45, 2.55): bar(im, (x, 2.95), (x, .45), .3, WOOD, k)
        bar(im, (.1, .4), (2.9, .4), .34, (164, 114, 68), k); [bar(im, a, b, .17, WOOD, k) for a, b in (((.52, 1.1), (1.05, .5)), ((2.48, 1.1), (1.95, .5)))]
        glow(im, 1.5, 1.0, .42, (255, 200, 96), k); ImageDraw.Draw(im).line((1.5 * k, .5 * k, 1.5 * k, .78 * k), fill=INK, width=8); box(im, 1.34, .78, 1.66, 1.2, (255, 214, 120), k, .05, .95, 1.1); box(im, 1.28, .72, 1.72, .84, IRON, k)
    @thing(2, 2)
    def tunnel(im, d, k, _="1"):  # a hole in the wall, with stones round it
        shade(im, (0, 0, 2 * k, 2 * k), (124, 104, 88), lambda m: m.pieslice((.05 * k, .1 * k, 1.95 * k, 3.7 * k), 180, 360, fill=255), .6, 1.2, 4); q = ImageDraw.Draw(im); q.pieslice((.3 * k, .38 * k, 1.7 * k, 3.4 * k), 180, 360, fill=(26, 20, 22)); q.rectangle((.3 * k, 1.85 * k, 1.7 * k, 2 * k), fill=(26, 20, 22))
        for i in range(9): a = math.pi * (1 + i / 8); disc(im, 1 + .82 * math.cos(a), 1.86 + 1.58 * math.sin(a), .15, (150, 128, 108), k)
    @thing(5, 4)
    def minemouth(im, d, k, _="1"):  # the way in: great square timbers, and a painted board
        q = ImageDraw.Draw(im); q.rectangle((1.1 * k, 1.2 * k, 3.9 * k, 4 * k), fill=(24, 18, 20)); glow(im, 2.5, 2.7, .7, (255, 190, 96), k, 90)
        for x in (.95, 4.05): bar(im, (x, 4), (x, .9), .42, WOOD, k)
        bar(im, (.4, .95), (4.6, .95), .5, (164, 114, 68), k); box(im, 1.0, .1, 4.0, .72, CREAM, k, .08, .88, 1.04); words(im, k, "HURTLESTONE MINE", 2.5, .24, .32)
    @thing(3, 2.2)
    def haystack(im, d, k, _="1"):
        r = np.random.default_rng(3); shade(im, (0, 0, 3 * k, 2.2 * k), (224, 184, 92), lambda m: (m.polygon([((1.5 - 1.4 * math.cos(a) * (1 + .05 * math.sin(a * 9) + .04 * math.sin(a * 17 + 1))) * k, (2.08 - 1.62 * math.sin(a) ** .72 * (1 + .06 * math.sin(a * 11 + 2) + .04 * math.sin(a * 23))) * k) for a in np.linspace(0, math.pi, 70)], fill=255),), .62, 1.25, 4); q = ImageDraw.Draw(im); a = np.asarray(im)[..., 3]
        for i in range(260):
            x, y = r.uniform(.1, 2.9), r.uniform(.5, 2.08)
            if a[int(y * k), int(x * k)] > 200: l = r.uniform(.1, .28); t = r.uniform(-.7, .7); q.line((x * k, y * k, (x + l * math.cos(t)) * k, (y + l * math.sin(t)) * k), fill=((250, 220, 136), (190, 146, 62), (236, 200, 108))[i % 3], width=7)
    @thing(2, 1)
    def heather(im, d, k, _="1"):  # a clump of heather in flower
        r = np.random.default_rng(6); q = ImageDraw.Draw(im)
        for i in range(120): x, y = r.uniform(.15, 1.85), .9 - r.uniform(0, .5) * (1 - abs(r.uniform(-1, 1)) * .4); q.line((x * k, .95 * k, x * k + r.uniform(-14, 14), y * k), fill=(84 + int(r.integers(30)), 106, 62), width=6)
        for i in range(210): x = r.uniform(.12, 1.88); y = .72 - r.uniform(0, .56) * math.sin(x / 2 * math.pi) ** .6; z = r.uniform(.022, .042); q.ellipse(((x - z) * k, (y - z) * k, (x + z) * k, (y + z) * k), fill=((178, 98, 176), (206, 136, 204), (148, 78, 156))[i % 3])
    @thing(2, 2)
    def lampshelf(im, d, k, _="1"):
        box(im, .06, .1, 1.94, 1.92, (112, 76, 48), k, .04)
        for y in (.72, 1.3, 1.86):
            ImageDraw.Draw(im).rectangle((.14 * k, (y - .5) * k, 1.86 * k, y * k), fill=(58, 38, 28)); bar(im, (.1, y), (1.9, y), .08, WOOD, k)
            for i, x in enumerate((.4, .82, 1.24, 1.64)):
                on = (i + int(y * 10)) % 3 != 0
                if on: glow(im, x, y - .2, .2, (255, 206, 110), k, 150)
                box(im, x - .1, y - .34, x + .1, y - .06, (255, 220, 128) if on else (120, 112, 100), k, .04, .9, 1.1); box(im, x - .13, y - .4, x + .13, y - .32, BRASS, k, .02)
    @thing(2, 1.2)
    def trough(im, d, k, _="1"): box(im, .08, .35, 1.92, 1.12, WOOD, k); ImageDraw.Draw(im).ellipse((.16 * k, .2 * k, 1.84 * k, .62 * k), fill=(96, 164, 190), outline=INK, width=7); [bar(im, (x, .3), (x, 1.16), .1, IRON, k) for x in (.45, 1.55)]
    @thing(3.4, 2.1)
    def cartbridge(im, d, k, _="1"):  # gangplanks either side of a parked cart
        for i in range(6): box(im, .02, .06 + i * .34, 3.38, .38 + i * .34, (170 - i % 2 * 14, 122 - i % 2 * 8, 76), k, .03, .8, 1.15)
        for x in (.3, 3.1): bar(im, (x, .04), (x, 2.08), .14, IRON, k)
    @thing(1.8, 1.2)
    def bigplate(im, d, k, _="1"): box(im, .02, .04, 1.78, 1.16, (122, 118, 126), k, .08, .75, 1.15); q = ImageDraw.Draw(im); [q.line((x * k, .14 * k, (x + .16) * k, 1.06 * k), fill=(232, 178, 62), width=13) for x in (.2, .55, .9, 1.25, 1.5)]
    @thing(6, 3.4)
    def polebunting(im, d, k, _="1"):  # flags strung between two poles
        for x in (.12, 5.88): bar(im, (x, 3.35), (x, .12), .12, WOOD, k); disc(im, x, .12, .1, BRASS, k)
        q = A.made("bunting:1").resize((int(5.7 * k), int(1.14 * k)), Image.LANCZOS); im.alpha_composite(q, (int(.15 * k), int(.1 * k)))
    @thing(1, 1.7)
    def speakpipe(im, d, k, _="1"): bar(im, (.5, 1.65), (.5, .6), .2, BRASS, k); shade(im, (0, 0, k, .8 * k), BRASS, lambda m: m.polygon([(.4 * k, .7 * k), (.6 * k, .7 * k), (.92 * k, .16 * k), (.08 * k, .16 * k)], fill=255), .6, 1.3); ImageDraw.Draw(im).ellipse((.12 * k, .06 * k, .88 * k, .28 * k), fill=(70, 46, 30), outline=INK, width=6)
    @thing(1.1, 1.6)
    def staffdoor(im, d, k, _="1"): box(im, .05, .05, 1.05, 1.56, WOOD, k, .06); box(im, .17, .17, .93, 1.56, (64, 112, 158), k, .04); box(im, .24, .3, .86, .66, CREAM, k, .02, .9, 1.04); words(im, k, "STAFF", .55, .32, .17); words(im, k, "ONLY", .55, .47, .17); disc(im, .8, .98, .06, BRASS, k)
    @thing(2.6, 1.6)
    def lostthings(im, d, k, n="1"):  # what the miners left behind, each with its label
        r = np.random.default_rng(int(n) + 3)
        for i, (x, y) in enumerate(((.45, 1.3), (1.2, 1.32), (1.95, 1.28), (.8, .82), (1.6, .8))):
            c = ((196, 74, 62), (74, 128, 176), (222, 178, 78), (96, 158, 112), (150, 104, 170))[(i + int(n)) % 5]
            if (i + int(n)) % 3 == 0: [(box(im, x - .26 + u, y - .42, x - .06 + u, y + .1, (72, 52, 44), k, .06), box(im, x - .26 + u, y - .04, x + .1 + u, y + .14, (52, 38, 34), k, .06)) for u in (0, .28)]
            else: box(im, x - .32, y - .24, x + .32, y + .16, c, k, .06); box(im, x - .1, y - .34, x + .1, y - .22, IRON, k, .03)
            box(im, x - .02, y + .02, x + .2, y + .14, CREAM, k, .01, .92, 1.02)
    @thing(1.3, 1.2)
    def weightplate(im, d, k, _="1"):  # an iron plate sunk in the ground, with arrows pointing in
        q = ImageDraw.Draw(im); q.rounded_rectangle((.02 * k, .02 * k, 1.28 * k, 1.18 * k), 20, fill=(64, 52, 50)); q.rounded_rectangle((.09 * k, .09 * k, 1.21 * k, 1.11 * k), 16, outline=(240, 190, 66), width=20); q.rounded_rectangle((.24 * k, .26 * k, 1.06 * k, 1.0 * k), 12, fill=(96, 98, 110), outline=INK, width=6)
        for p in ([(.65, .5), (.52, .32), (.78, .32)], [(.65, .74), (.52, .92), (.78, .92)], [(.5, .62), (.32, .5), (.32, .74)], [(.8, .62), (.98, .5), (.98, .74)]): q.polygon([(x * k, y * k) for x, y in p], fill=(240, 190, 66))
    @thing(1, 2)
    def chainpull(im, d, k, _="1"):
        bar(im, (.2, 1.95), (.2, .1), .12, WOOD, k); bar(im, (.16, .16), (.8, .16), .12, WOOD, k); q = ImageDraw.Draw(im); [q.ellipse((.64 * k, (.24 + i * .13) * k, .74 * k, (.39 + i * .13) * k), outline=(96, 100, 112), width=8) for i in range(8)]; disc(im, .69, 1.4, .12, RED, k)
    @thing(6.4, 2.2)
    def longbridge(im, d, k, _="1"):
        for i in range(18): box(im, .04 + i * .352, .16, .37 + i * .352, 2.02, (168 - i % 3 * 12, 120 - i % 2 * 8, 74), k, .02, .8, 1.15)
        for y in (.12, 2.08): bar(im, (0, y), (6.4, y), .14, (112, 78, 50), k)
    @thing(1.6, 4)
    def bridgeup(im, d, k, _="1"):  # the drawbridge standing on its end, on chains
        for i in range(9): box(im, .2, .1 + i * .4, 1.3, .48 + i * .4, (168 - i % 3 * 12, 120 - i % 2 * 8, 74), k, .02, .7, 1.1)
        for x in (.2, 1.3): bar(im, (x, .05), (x, 3.8), .12, (112, 78, 50), k)
    @thing(2.6, 2.4)
    def watertank(im, d, k, on=""):
        for x in (.35, 2.25): bar(im, (x, 2.35), (x, 1.5), .18, IRON, k)
        box(im, .1, .3, 2.5, 1.75, (150, 104, 64), k, .1); [bar(im, (.1, y), (2.5, y), .1, IRON, k) for y in (.55, 1.5)]; q = ImageDraw.Draw(im); q.rounded_rectangle((1.1 * k, .68 * k, 1.5 * k, 1.42 * k), 12, fill=(52, 42, 40), outline=BRASS, width=8)
        if on: q.rectangle((1.15 * k, .76 * k, 1.45 * k, 1.37 * k), fill=(96, 196, 226)); [q.ellipse(((x - .05) * k, (y - .08) * k, (x + .05) * k, (y + .06) * k), fill=(150, 220, 240)) for x, y in ((.6, 1.9), (1.3, 2.05), (2.0, 1.86))]
    @thing(1.8, 2)
    def liftcar(im, d, k, _="1"):
        bar(im, (.9, .02), (.9, .35), .07, (90, 92, 100), k); box(im, .15, .3, 1.65, 1.75, (72, 118, 164), k, .1); ImageDraw.Draw(im).rounded_rectangle((.35 * k, .5 * k, 1.45 * k, 1.12 * k), 20, fill=(38, 44, 62), outline=BRASS, width=9); box(im, .08, 1.2, 1.72, 1.8, (84, 134, 182), k, .06); [disc(im, x, 1.82, .14, IRON, k) for x in (.45, 1.35)]; words(im, k, "LIFT", .9, 1.32, .3, CREAM)
    @thing(2.6, 1.9)
    def teatable(im, d, k, _="1"):
        for x in (.4, 2.2): bar(im, (x, 1.85), (x, 1.0), .14, WOOD, k)
        shade(im, (0, .6 * k, 2.6 * k, 1.5 * k), (206, 74, 62), lambda m: m.polygon([(.15 * k, .75 * k), (2.45 * k, .75 * k), (2.55 * k, 1.42 * k), (.05 * k, 1.42 * k)], fill=255), .75, 1.15); q = ImageDraw.Draw(im)
        for i in range(8):
            for j in range(3):
                if (i + j) % 2: q.rectangle(((.12 + i * .3) * k, (.78 + j * .21) * k, (.4 + i * .3) * k, (.98 + j * .21) * k), fill=(244, 236, 220))
        shade(im, (.3 * k, .1 * k, 1.1 * k, .9 * k), (92, 138, 176), lambda m: (m.ellipse((.42 * k, .3 * k, .95 * k, .82 * k), fill=255), m.polygon([(.9 * k, .5 * k), (1.12 * k, .32 * k), (1.08 * k, .5 * k), (.92 * k, .68 * k)], fill=255)), .6, 1.3); disc(im, .68, .28, .06, BRASS, k)
        for x in (1.45, 1.95): box(im, x, .55, x + .26, .82, CREAM, k, .05)
    @thing(1.2, 1.7)
    def noticepost(im, d, k, _="1"): bar(im, (.6, 1.65), (.6, .8), .14, WOOD, k); box(im, .06, .1, 1.14, .98, CREAM, k, .05, .88, 1.04); q = ImageDraw.Draw(im); [q.line((.2 * k, y * k, (1.0 - (i % 2) * .16) * k, y * k), fill=(110, 80, 62), width=8) for i, y in enumerate((.3, .46, .62, .78))]
    @thing(1.2, 1.7)
    def slidesign(im, d, k, _="1"): bar(im, (.6, 1.65), (.6, .8), .14, WOOD, k); shade(im, (0, .1 * k, 1.2 * k, 1.1 * k), CREAM, lambda m: m.polygon([(1.14 * k, .2 * k), (.36 * k, .2 * k), (.04 * k, .56 * k), (.36 * k, .92 * k), (1.14 * k, .92 * k)], fill=255), .88, 1.04); words(im, k, "WHEEEE", .7, .44, .22)
    @thing(5.4, 2.6)
    def slide(im, d, k, _="1"):  # a wet rock slide: high on the right, a splash at the bottom on the left
        top = [(5.4, .1), (4.3, .3), (3.0, .95), (1.7, 1.45), (.5, 1.62)]; low = [(.5, 2.12), (1.8, 2.05), (3.2, 1.65), (4.5, 1.05), (5.4, .85)]; P = lambda q, dy=0.: [(x * k, (y + dy) * k) for x, y in q]
        shade(im, (0, 0, 5.4 * k, 2.6 * k), (138, 104, 178), lambda m: m.polygon(P(low) + [(5.4 * k, 2.3 * k), (3.2 * k, 2.45 * k), (.6 * k, 2.4 * k)], fill=255), .6, 1.0, 5); shade(im, (0, 0, 5.4 * k, 2.6 * k), (120, 206, 232), lambda m: m.polygon(P(top) + P(low), fill=255), .85, 1.2, 5); q = ImageDraw.Draw(im)
        for t in (.2, .42, .64, .84): q.line([((a[0] * (1 - t) + b[0] * t) * k, (a[1] * (1 - t) + b[1] * t) * k) for a, b in zip(top, low[::-1])], fill=(236, 250, 255), width=11, joint="curve")
        for e_ in (P(top), P(low)): q.line(e_, fill=(206, 176, 240), width=24, joint="curve")
        f = Image.new("RGBA", im.size, (255, 255, 255, 0)); g = ImageDraw.Draw(f); r = np.random.default_rng(5)
        for i in range(26): x, y, z = .45 + r.normal(0, .2), 1.95 + r.normal(0, .17), r.uniform(.07, .2); g.ellipse(((x - z) * k, (y - z * .7) * k, (x + z) * k, (y + z * .7) * k), fill=(255, 255, 255, 205))
        im.alpha_composite(f.filter(ImageFilter.GaussianBlur(k * .02)))
    @thing(2.2, 2.2)
    def chute(im, d, k, n="6"):
        shade(im, (0, 0, 2.2 * k, 2.2 * k), (134, 124, 130), lambda m: m.polygon([(.08 * k, .1 * k), (2.12 * k, .1 * k), (1.55 * k, 1.75 * k), (.65 * k, 1.75 * k)], fill=255), .6, 1.25, 5); box(im, .6, 1.7, 1.6, 1.98, IRON, k); [disc(im, x, .28, .07, BRASS, k) for x in (.35, 1.85)]; disc(im, 1.1, .92, .46, CREAM, k, .9, 1.04); words(im, k, n, 1.1, .5, .74, RED)
    @thing(4, 1.6)
    def pipes6(im, d, k, _="1"):
        for y, c in ((.4, (206, 122, 70)), (.85, (92, 138, 122)), (1.28, BRASS)): bar(im, (0, y), (4, y), .26, c, k); [box(im, x, y - .19, x + .2, y + .19, c, k, .04) for x in (.6, 1.9, 3.2)]
        disc(im, 2.6, .62, .36, BRASS, k); disc(im, 2.6, .62, .27, CREAM, k, .9, 1.05); bar(im, (2.6, .62), (2.76, .46), .05, RED, k)
    @thing(3.4, 3)
    def bigscale(im, d, k, _="1"):  # a balance, a little down on the side with the stone
        box(im, .9, 2.65, 2.5, 2.95, IRON, k); bar(im, (1.7, 2.7), (1.7, .45), .2, BRASS, k); bar(im, (.45, .85), (2.95, .5), .13, BRASS, k); disc(im, 1.7, .66, .16, BRASS, k); q = ImageDraw.Draw(im)
        for x, y in ((.45, .85), (2.95, .5)): q = ImageDraw.Draw(im); [q.line((x * k, y * k, (x + s * .38) * k, (y + 1.1) * k), fill=(120, 92, 44), width=7) for s in (-1, 1)]; shade(im, ((x - .5) * k, (y + 1.0) * k, (x + .5) * k, (y + 1.5) * k), BRASS, lambda m: m.pieslice(((x - .44) * k, (y + .75) * k, (x + .44) * k, (y + 1.42) * k), 0, 180, fill=255), .6, 1.3)
        disc(im, .45, 1.78, .25, (138, 132, 128), k); words(im, k, "8", .45, 1.6, .32, CREAM)
    @thing(2.2, 1.9)
    def slate(im, d, k, _="1"):
        for x in (.3, 1.9): bar(im, (x, 1.85), (x, .3), .12, WOOD, k)
        box(im, .06, .1, 2.14, 1.4, WOOD, k); box(im, .16, .2, 2.04, 1.3, (48, 62, 58), k, .02, .95, 1.05); words(im, k, "FULL = 8", 1.1, .3, .3, (240, 238, 226)); words(im, k, "6 or 3", .65, .72, .24, (250, 214, 130)); words(im, k, "4 or 2", 1.55, .72, .24, (206, 170, 236)); words(im, k, "+", 1.1, .7, .28, (240, 238, 226))
    @thing(3, 3)
    def vaultdoor(im, d, k, _="1"): disc(im, 1.5, 1.5, 1.45, IRON, k); disc(im, 1.5, 1.5, 1.2, BRASS, k); disc(im, 1.5, 1.5, .85, (196, 144, 58), k); [bar(im, (1.5 - .62 * math.cos(a), 1.5 - .62 * math.sin(a)), (1.5 + .62 * math.cos(a), 1.5 + .62 * math.sin(a)), .12, IRON, k) for a in (0, 1.05, 2.1)]; disc(im, 1.5, 1.5, .2, IRON, k); [disc(im, 1.5 + 1.32 * math.cos(i * .785), 1.5 + 1.32 * math.sin(i * .785), .07, BRASS, k) for i in range(8)]
    @thing(2.2, 1.6)
    def cushion(im, d, k, full="1"): box(im, .3, .9, 1.9, 1.55, (112, 76, 48), k); shade(im, (.1 * k, .5 * k, 2.1 * k, 1.1 * k), (176, 52, 72), lambda m: m.rounded_rectangle((.2 * k, .58 * k, 2.0 * k, 1.04 * k), 60, fill=255), .65, 1.25); (glow(im, 1.1, .45, .32, (255, 224, 130), k), bar(im, (.75, .62), (1.45, .3), .1, (250, 206, 84), k)) if full == "1" else None
    @thing(.8, 2.4)
    def ropeside(im, d, k, _="1"):  # a rope across a passage, seen end on, with a sign on it
        for y in (.5, 2.3): bar(im, (.4, y), (.4, y - .45), .16, WOOD, k)
        q = ImageDraw.Draw(im); [q.line((.4 * k, (.4 + i * .28) * k, .4 * k, (.68 + i * .28) * k), fill=RED if i % 2 else CREAM, width=22) for i in range(6)]
    @thing(1.05, 1.5)
    def chock(im, d, k, _="1"):  # a block of red stone with an iron ring in it, as tall as Charlee
        shade(im, (0, 0, 1.05 * k, 1.5 * k), (196, 104, 78), lambda m: m.rectangle((.06 * k, .5 * k, .99 * k, 1.46 * k), fill=255), .55, 1.0, 5); shade(im, (0, 0, 1.05 * k, .6 * k), (232, 148, 112), lambda m: m.polygon([(.06 * k, .52 * k), (.2 * k, .1 * k), (.86 * k, .1 * k), (.99 * k, .52 * k)], fill=255), .9, 1.12, 5)
        q = ImageDraw.Draw(im); q.ellipse((.34 * k, .78 * k, .71 * k, 1.16 * k), outline=INK, width=26); q.ellipse((.36 * k, .8 * k, .69 * k, 1.14 * k), outline=(176, 180, 190), width=16); disc(im, .52, .78, .07, IRON, k)
    @thing(1.4, 1)
    def pebbles(im, d, k, col="9a8a78"):
        r = np.random.default_rng(7); c = A.rgbof(col)
        for i in range(13): x, y, z = r.uniform(.15, 1.25), r.uniform(.2, .85), r.uniform(.035, .11); v = r.uniform(.8, 1.15); shade(im, ((x - z) * k - 5, (y - z) * k - 5, (x + z) * k + 5, (y + z) * k + 5), tuple(int(min(255, q * v)) for q in c), lambda m: m.ellipse(((x - z) * k, (y - z * .72) * k, (x + z) * k, (y + z * .72) * k), fill=255), .6, 1.25, 2)
    @thing(1.6, 1.1)
    def cracks(im, d, k, _="1"):
        r = np.random.default_rng(3)
        for i in range(4):
            a = r.uniform(0, 6.28); p = [(.8, .55)]
            for j in range(5): a += r.uniform(-.7, .7); p.append((p[-1][0] + .15 * math.cos(a), p[-1][1] + .1 * math.sin(a)))
            for q, w in zip(zip(p, p[1:]), (13, 11, 9, 6, 4)): d.line([(x * k, y * k) for x, y in q], fill=(38, 28, 30, 130), width=w)
    @thing(1.8, 1.2)
    def boards(im, d, k, _="1"): bar(im, (.15, .4), (1.6, .62), .16, (132, 94, 62), k); bar(im, (.35, .95), (1.5, .72), .15, (116, 82, 54), k)
    @thing(2, 1)
    def oldrail(im, d, k, _="1"): bar(im, (.1, .3), (1.85, .55), .09, RUST, k); bar(im, (.2, .8), (1.7, .7), .09, (132, 76, 54), k)
    @thing(1.6, 1)
    def puddle(im, d, k, col="9cc4dc"):
        c = A.rgbof(col); g = Image.new("RGBA", im.size, (0, 0, 0, 0)); q = ImageDraw.Draw(g); q.ellipse((.12 * k, .2 * k, 1.2 * k, .8 * k), fill=(*c, 120)); q.ellipse((.6 * k, .32 * k, 1.5 * k, .86 * k), fill=(*c, 120)); im.alpha_composite(g.filter(ImageFilter.GaussianBlur(k * .02))); q = ImageDraw.Draw(im); q.arc((.3 * k, .3 * k, 1.05 * k, .66 * k), 190, 300, fill=(255, 255, 255, 170), width=8)
    @thing(1.6, 1.1)
    def moss(im, d, k, _="1"):
        r = np.random.default_rng(5); g = Image.new("RGBA", im.size, (0, 0, 0, 0)); q = ImageDraw.Draw(g)
        for i in range(90): x, y = .8 + r.normal(0, .28), .55 + r.normal(0, .17); z = r.uniform(.03, .08); q.ellipse(((x - z) * k, (y - z * .7) * k, (x + z) * k, (y + z * .7) * k), fill=((92, 176, 126), (120, 204, 148), (70, 148, 108))[i % 3] + (190,))
        im.alpha_composite(g)
    @thing(1, .7)
    def nuggets(im, d, k, _="1"): [disc(im, x, y, z, c, k) for x, y, z, c in ((.25, .45, .11, (74, 164, 134)), (.5, .38, .13, (212, 122, 76)), (.74, .5, .1, (74, 164, 134)))]
    @thing(1.2, .9)
    def shards(im, d, k, col="b07cdc"):
        c = A.rgbof(col)
        for x, y, h, l in ((.25, .75, .4, -.08), (.5, .8, .6, .02), (.75, .72, .34, .1), (.95, .82, .26, .06)): shade(im, ((x - .2) * k, (y - h) * k - 4, (x + .3) * k, y * k + 4), c, lambda m: m.polygon([((x - .07) * k, y * k), ((x - .05 + l) * k, (y - h * .75) * k), ((x + l) * k, (y - h) * k), ((x + .06 + l) * k, (y - h * .7) * k), ((x + .07) * k, y * k)], fill=255), .65, 1.4, 3)
    @thing(1, .9)
    def tuft(im, d, k, _="1"):
        r = np.random.default_rng(8)
        for i in range(26): x = r.uniform(.25, .75); d.line((x * k, .85 * k, (x + r.uniform(-.22, .22)) * k, r.uniform(.15, .5) * k), fill=((150, 146, 84), (118, 128, 66), (176, 164, 100))[i % 3], width=8)
    @thing(1.4, 1)
    def tickets(im, d, k, _="1"):
        r = np.random.default_rng(4)
        for i in range(6): x, y, a = r.uniform(.25, 1.1), r.uniform(.25, .75), r.uniform(-.6, .6); bar(im, (x - .12 * math.cos(a), y - .12 * math.sin(a)), (x + .12 * math.cos(a), y + .12 * math.sin(a)), .13, ((240, 226, 196), (236, 188, 150), (206, 220, 190))[i % 3], k)
    def paving(im, d, k, w, h):  # chequered stone, with snow blown over its edges
        for i in range(w):
            for j in range(h): c = (212, 170, 128) if (i + j) % 2 else (156, 98, 84); d.rectangle((i * k + 4, j * k + 4, (i + 1) * k - 4, (j + 1) * k - 4), fill=c + (215,))
        a = np.asarray(im).copy(); y, x = np.mgrid[0:a.shape[0], 0:a.shape[1]] / k; e = np.minimum(np.minimum(x, w - x), np.minimum(y, h - y)); n = .18 * np.sin(x * 3.1 + y * 1.7) + .14 * np.sin(x * 7.3 - y * 4.9 + 1) + .1 * np.sin(y * 9.1 + x * 2.3); a[..., 3] = (a[..., 3] * np.clip((e + n - .22) * 5, 0, 1)).astype(np.uint8); im.paste(Image.fromarray(a), (0, 0))
    @thing(9, 5)
    def tiles(im, d, k, _="1"): paving(im, d, k, 9, 5)
    @thing(9, 4)
    def roomtiles(im, d, k, _="1"): paving(im, d, k, 9, 4)
    @thing(2, 2.1)
    def toolrack(im, d, k, _="1"):
        for x in (.15, 1.85): bar(im, (x, 2.05), (x, .3), .13, WOOD, k)
        for y in (.55, 1.4): bar(im, (.1, y), (1.9, y), .13, WOOD, k)
        for x in (.5, 1.45): bar(im, (x, 1.95), (x, .4), .09, (176, 128, 80), k); q = ImageDraw.Draw(im); shade(im, ((x - .4) * k, .15 * k, (x + .4) * k, .6 * k), IRON, lambda m: m.polygon([((x - .36) * k, .5 * k), ((x - .1) * k, .26 * k), ((x + .1) * k, .26 * k), ((x + .36) * k, .5 * k), ((x + .06) * k, .42 * k), ((x - .06) * k, .42 * k)], fill=255), .6, 1.3)
        bar(im, (.98, 1.95), (.98, .8), .09, (176, 128, 80), k); box(im, .8, .35, 1.16, .9, IRON, k, .1)
    @thing(1.3, 1)
    def ropecoil(im, d, k, _="1"):
        for i in range(4): y = .72 - i * .13; shade(im, (.05 * k, (y - .25) * k, 1.25 * k, (y + .26) * k), (206, 168, 108), lambda m: m.ellipse((.1 * k, (y - .2) * k, 1.2 * k, (y + .2) * k), fill=255), .65, 1.2, 3)
        ImageDraw.Draw(im).ellipse((.38 * k, .22 * k, .92 * k, .44 * k), fill=(84, 60, 40), outline=INK, width=4)
    @thing(2, 1.6)
    def oldcart(im, d, k, _="1"):  # a cart on its side, with a wheel gone
        shade(im, (0, .1 * k, 2 * k, 1.5 * k), (136, 92, 76), lambda m: m.polygon([(.2 * k, .35 * k), (1.35 * k, .15 * k), (1.8 * k, 1.1 * k), (.55 * k, 1.42 * k)], fill=255), .5, 1.2, 5); shade(im, (.1 * k, .2 * k, .8 * k, 1.5 * k), (60, 44, 42), lambda m: m.polygon([(.2 * k, .35 * k), (.42 * k, .32 * k), (.75 * k, 1.36 * k), (.55 * k, 1.42 * k)], fill=255), .8, 1.1); disc(im, 1.72, .5, .2, IRON, k); disc(im, 1.72, .5, .07, RUST, k); [disc(im, x, y, .11, (138, 132, 128), k) for x, y in ((.2, 1.38), (.42, 1.46), (.1, 1.5))]
    @thing(2, 1.2)
    def bench(im, d, k, _="1"): [bar(im, (x, 1.15), (x, .6), .14, WOOD, k) for x in (.3, 1.7)]; box(im, .05, .42, 1.95, .7, (170, 122, 76), k, .04); box(im, .35, .16, .75, .46, (196, 62, 52), k, .05); disc(im, 1.3, .33, .13, BRASS, k)
    @thing(1.1, 3)
    def signal(im, d, k, _="1"): bar(im, (.55, 2.95), (.55, .2), .14, CREAM, k); bar(im, (.55, .45), (1.05, .28), .2, RED, k); disc(im, .55, .45, .13, (90, 190, 120), k); box(im, .3, 2.7, .8, 2.97, IRON, k)
    @thing(2, 1.7)
    def stamps(im, d, k, _="1"): box(im, .05, .8, 1.95, 1.65, WOOD, k); [(bar(im, (x, .82), (x, .4), .12, (176, 128, 80), k), disc(im, x, .3, .14, c, k)) for x, c in ((.4, RED), (.85, (64, 132, 190)), (1.3, (90, 170, 110)))]; words(im, k, "TOO LIGHT", 1, 1.05, .26, CREAM)
    @thing(1.4, 1)
    def flowers(im, d, k, col="f4c83a"):  # a patch of flowers in the grass
        r = np.random.default_rng(sum(A.rgbof(col))); c = A.rgbof(col)
        for i in range(34): x = r.uniform(.15, 1.25); y = r.uniform(.45, .92); d.line((x * k, y * k, (x + r.uniform(-.06, .06)) * k, (y - .2) * k), fill=((86, 138, 62), (112, 164, 74))[i % 2], width=8)
        for i in range(20):
            x, y, z = r.uniform(.15, 1.25), r.uniform(.2, .78), r.uniform(.05, .075)
            for a in range(5): u, v = x + math.cos(a * 1.257) * z * .8, y + math.sin(a * 1.257) * z * .7; d.ellipse(((u - z * .6) * k, (v - z * .55) * k, (u + z * .6) * k, (v + z * .55) * k), fill=c, outline=tuple(int(q * .72) for q in c), width=2)
            d.ellipse(((x - z * .42) * k, (y - z * .4) * k, (x + z * .42) * k, (y + z * .4) * k), fill=(250, 214, 90) if min(c) > 200 or c[2] > 150 else (120, 72, 40))
    @thing(1.6, 1.2)
    def fern(im, d, k, _="1"):
        for i, a in enumerate((-1.2, -.8, -.4, 0, .4, .8, 1.2)):
            for j in range(12): t = j / 11; x, y = .8 + math.sin(a) * t * .7, 1.1 - math.cos(a) * t * .85 + t * t * .3 * abs(a); w = .15 * (1 - t) + .03; d.line(((x - w) * k, (y + .05) * k, x * k, y * k, (x + w) * k, (y + .05) * k), fill=((58, 142, 84), (86, 176, 104))[i % 2], width=9)
    @thing(1.8, 2.8)
    def pine(im, d, k, snow=""):
        bar(im, (.9, 2.75), (.9, 2.0), .22, (120, 82, 54), k)
        for i, (w, y0, y1) in enumerate(((.85, 2.35, 1.3), (.68, 1.75, .75), (.48, 1.15, .1))):
            shade(im, (0, y1 * k, 1.8 * k, (y0 + .1) * k), (60, 128, 88), lambda m: m.polygon([((.9 - w) * k, y0 * k), (.9 * k, y1 * k), ((.9 + w) * k, y0 * k), ((.9 + w * .4) * k, (y0 - .08) * k), (.9 * k, (y0 + .08) * k), ((.9 - w * .4) * k, (y0 - .08) * k)], fill=255), .55, 1.35, 4)
            if snow: ImageDraw.Draw(im).polygon([((.9 - w * .5) * k, ((y0 + y1) / 2 + .1) * k), (.9 * k, y1 * k), ((.9 + w * .5) * k, ((y0 + y1) / 2 + .1) * k), ((.9 + w * .2) * k, ((y0 + y1) / 2) * k), (.9 * k, ((y0 + y1) / 2 + .16) * k), ((.9 - w * .22) * k, ((y0 + y1) / 2) * k)], fill=(246, 250, 255))
    @thing(4.4, 5)
    def waterfall(im, d, k, _="1"):  # white water down a cliff, with spray at its foot
        r = np.random.default_rng(3); g = Image.new("RGBA", im.size, (0, 0, 0, 0)); q = ImageDraw.Draw(g); q.polygon([(.5 * k, .15 * k), (3.9 * k, .15 * k), (4.1 * k, 4.6 * k), (.3 * k, 4.6 * k)], fill=(122, 206, 226, 225))
        for i in range(60): x = r.uniform(.45, 3.95); y = r.uniform(.1, 3); q.line((x * k, y * k, (x + r.uniform(-.05, .05)) * k, (y + r.uniform(.8, 2)) * k), fill=((240, 252, 255, 220), (186, 234, 244, 220), (90, 180, 210, 200))[i % 3], width=int(r.integers(7, 20)))
        im.alpha_composite(g.filter(ImageFilter.GaussianBlur(k * .012))); f = Image.new("RGBA", im.size, (255, 255, 255, 0)); q = ImageDraw.Draw(f)
        for i in range(46): x, y, z = r.uniform(.3, 4.1), 4.5 + r.normal(0, .14), r.uniform(.1, .3); q.ellipse(((x - z) * k, (y - z * .7) * k, (x + z) * k, (y + z * .7) * k), fill=(255, 255, 255, 170))
        im.alpha_composite(f.filter(ImageFilter.GaussianBlur(k * .05))); box(im, .3, 0, 4.1, .22, (112, 196, 168), k, .1)
    @thing(4.4, 2.8)
    def lowfall(im, d, k, _="1"): q = A.made("waterfall").resize((int(4.4 * k), int(5 * k)), Image.LANCZOS); im.alpha_composite(q.crop((0, int(2.2 * k), q.width, q.height)))
    @thing(11, 6)
    def rainbow(im, d, k, _="1"):
        g = Image.new("RGBA", im.size, (0, 0, 0, 0)); q = ImageDraw.Draw(g)
        for i, c in enumerate(((232, 84, 84), (244, 158, 66), (250, 226, 92), (112, 206, 118), (92, 170, 240), (150, 112, 220))): o = .2 + i * .2; q.arc((o * k, o * k, (11 - o) * k, (12 - o) * k), 180, 360, fill=(*c, 105), width=int(.22 * k))
        g = g.filter(ImageFilter.GaussianBlur(k * .07)); a = np.asarray(g).copy(); a[..., 3] = (a[..., 3] * np.clip((1 - np.linspace(0, 1, a.shape[0])) * 2.2, 0, 1)[:, None]).astype(np.uint8); im.alpha_composite(Image.fromarray(a))
    @thing(6, 5)
    def redarch(im, d, k, _="1"):  # an arch the frost has carved
        P = [(.1, 4.95), (.3, 2.6), (.9, 1.0), (2.2, .2), (3.9, .15), (5.2, .9), (5.8, 2.4), (5.95, 4.95), (4.35, 4.95), (4.3, 3.0), (3.8, 2.0), (3.0, 1.65), (2.2, 2.0), (1.75, 3.0), (1.75, 4.95)]
        n = len(P); C = [P[0]]
        for i in range(n - 1):  # a smooth line through the points
            p0, p1, p2, p3 = P[max(0, i - 1)], P[i], P[i + 1], P[min(n - 1, i + 2)]
            sharp = 4.9 < p1[1] and 4.9 < p2[1]; C += [p2] if sharp else [tuple(.5 * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - d_) * t * t + (3 * b - a - 3 * c + d_) * t ** 3) for a, b, c, d_ in zip(p0, p1, p2, p3)) for t in np.linspace(.1, 1, 10)]
        shade(im, (0, 0, 6 * k, 5 * k), (214, 112, 70), lambda m: m.polygon([(x * k, y * k) for x, y in C], fill=255), .6, 1.25, 6); a = np.array(im).astype(np.float32); y = np.arange(a.shape[0])[:, None] / k + .12 * np.sin(np.arange(a.shape[1])[None] / k * 1.7); b = 1 + .13 * np.sin(y * 7.5) + .05 * np.sin(y * 19); a[..., :3] = np.clip(a[..., :3] * b[..., None], 0, 255); im.paste(Image.fromarray(a.astype(np.uint8), "RGBA"), (0, 0))
    @thing(2.2, 2.8)
    def parasol(im, d, k, col="e8564e"):  # a tea table under a striped parasol
        c = A.rgbof(col); bar(im, (1.1, 2.7), (1.1, .4), .09, CREAM, k); shade(im, (.2 * k, 1.8 * k, 2 * k, 2.4 * k), CREAM, lambda m: m.ellipse((.35 * k, 1.85 * k, 1.85 * k, 2.3 * k), fill=255), .85, 1.05); [box(im, x, 1.82, x + .2, 2.02, c, k, .04) for x in (.65, 1.3)]
        for i in range(6): shade(im, (0, .05 * k, 2.2 * k, 1.25 * k), c if i % 2 == 0 else (250, 244, 230), lambda m: m.polygon([(1.1 * k, .12 * k), ((.06 + i * .347) * k, 1.0 * k), ((.23 + i * .347) * k, 1.16 * k), ((.407 + i * .347) * k, 1.0 * k)], fill=255), .8, 1.15, 3)
        disc(im, 1.1, .1, .07, BRASS, k)
    @thing(4, 5)
    def giantcrystal(im, d, k, col="b88af0"):
        c = np.array(A.rgbof(col))
        for x, h, w, l, b in ((.8, 2.4, .7, -.45, .85), (3.2, 2.8, .75, .4, .9), (1.4, 3.7, .85, -.2, 1.0), (2.65, 4.0, .9, .22, 1.05), (2.0, 4.75, 1.05, 0, 1.12)):
            t = 4.9 - h; q0 = [(x - w / 2, 4.9), (x - w / 2 + l, t + w * .8), (x + l, t), (x + w / 2 + l, t + w * .8), (x + w / 2, 4.9)]; c2 = tuple(int(min(255, v * b)) for v in c); shade(im, (0, 0, 4 * k, 5 * k), c2, lambda m: m.polygon([(u * k, v * k) for u, v in q0], fill=255), .7, 1.35, 5)
            q = ImageDraw.Draw(im); q.polygon([(q0[1][0] * k, q0[1][1] * k), (q0[2][0] * k, q0[2][1] * k), ((x + l) * k, (t + w) * k), (x * k, 4.9 * k), (q0[0][0] * k, 4.9 * k)], fill=tuple(int(min(255, v * .75 + 74)) for v in c2)); q.line((q0[2][0] * k, q0[2][1] * k, (x + l) * k, (t + w) * k, x * k, 4.9 * k), fill=(255, 255, 255), width=7)
    @thing(2, 2.9)
    def magcart(im, d, k, _="1"):  # Magnus, going past
        pe = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "public-godlee", "battle", "hs-magnus.webp")
        if os.path.exists(pe): q = Image.open(pe).convert("RGBA"); q = q.crop(q.getchannel("A").getbbox()); h = int(3.1 * k); q = q.resize((int(q.width * h / q.height), h), Image.LANCZOS); q = q.crop((0, 0, q.width, int(h * .56))); im.alpha_composite(q, (int(k - q.width / 2), 0))
        c = A.made("hcart").resize((int(2 * k), int(1.9 * k)), Image.LANCZOS); im.alpha_composite(c, (0, int(k)))
    @thing(1.6, .9)
    def stationcap(im, d, k, _="1"): shade(im, (0, 0, 1.6 * k, .9 * k), (44, 62, 112), lambda m: (m.ellipse((.08 * k, .06 * k, 1.52 * k, .6 * k), fill=255), m.rectangle((.24 * k, .34 * k, 1.36 * k, .66 * k), fill=255)), .6, 1.35); box(im, .22, .5, 1.38, .66, RED, k, .02); shade(im, (.2 * k, .6 * k, 1.4 * k, .88 * k), (34, 34, 42), lambda m: m.pieslice((.22 * k, .4 * k, 1.38 * k, .86 * k), 0, 180, fill=255)); disc(im, .8, .4, .13, BRASS, k)
    @thing(1.6, 1)
    def lamphat(im, d, k, _="1"): shade(im, (0, 0, 1.6 * k, k), (226, 172, 62), lambda m: (m.pieslice((.22 * k, .12 * k, 1.38 * k, 1.5 * k), 180, 360, fill=255), m.ellipse((.06 * k, .66 * k, 1.54 * k, .92 * k), fill=255)), .6, 1.25); glow(im, .8, .45, .3, (255, 240, 170), k); disc(im, .8, .46, .18, IRON, k); disc(im, .8, .46, .12, (255, 246, 196), k, .95, 1.05)


def paint():
    """The mine's own critters and its guardian, for the battle line: python3 tools/godlee/adv_hurtle.py"""
    import json
    import numpy as np
    from PIL import Image, ImageDraw, ImageFilter
    import cityart
    B = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "public-godlee", "battle"); idx = json.load(open(f"{B}/index.json"))
    def dye(src, hue, sat=1., light=1., only=None):
        im = Image.open(f"{B}/{src}.webp").convert("RGBA"); a = np.asarray(im).astype(np.float32).copy(); rgb = a[..., :3]; out = cityart._hue(rgb, hue); m = out.mean(-1, keepdims=True); out = np.clip((m + (out - m) * sat) * light, 0, 255)
        if only is not None: w = only(rgb)[..., None]; out = rgb * (1 - w) + out * w
        a[..., :3] = out; return Image.fromarray(a.astype(np.uint8), "RGBA")
    purple = lambda c: np.clip((c[..., 2] - c[..., 1] - 12) / 30, 0, 1)
    moth = dye("gl-gloamer", 122, 1.25, 1.12, purple); g = Image.new("RGBA", moth.size, (0, 0, 0, 0)); w, h = moth.size; ImageDraw.Draw(g).ellipse((w * .5, h * .52, w * .98, h * .92), fill=(255, 206, 92, 190)); g = g.filter(ImageFilter.GaussianBlur(26)); g.putalpha(Image.fromarray(np.minimum(np.asarray(g)[..., 3], np.asarray(moth)[..., 3]))); moth.alpha_composite(g)
    green = dye("gl-clay-beetle", 142, .72, .92); a = np.asarray(green).copy(); src = np.asarray(Image.open(f"{B}/gl-clay-beetle.webp").convert("RGBA")); r = np.random.default_rng(5); n = np.asarray(Image.fromarray(r.standard_normal((a.shape[0] // 22 + 2, a.shape[1] // 22 + 2)).astype(np.float32)).resize((a.shape[1], a.shape[0]), Image.BICUBIC)); m = np.clip((n - .75) * 5, 0, 1)[..., None]; a[..., :3] = a[..., :3] * (1 - m) + src[..., :3] * m
    crab = dye("gl-reef-crab", 268, .8, 1.08)
    out = {"gl-lampmoth": (moth, "gl-gloamer"), "gl-copperbeetle": (Image.fromarray(a), "gl-clay-beetle"), "gl-crystalcrab": (crab, "gl-reef-crab"), "gl-weighmaster": (Image.open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "props", "hurtle", "gl-weighmaster.webp")), None)}
    for k, (im, like) in out.items(): im.save(f"{B}/{k}.webp", quality=88, method=4); idx[k] = {**(idx[like] if like else dict(rig="beast", h=84, left=True)), "file": k + ".webp"}
    json.dump(idx, open(f"{B}/index.json", "w"), indent=1)


if __name__ == "__main__": import cityart; art(cityart); paint()
elif "cityart" in sys.modules and hasattr(sys.modules["cityart"], "MADE"): art(sys.modules["cityart"])
