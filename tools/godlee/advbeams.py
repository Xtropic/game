"""Sunbeams and mirrors for an adventure place (part of the adventure kit; the game draws them with Beams in src/world/adventure.ts).

    B = advbeams.Light(A, m, "mm.a")                a puzzle on map m; its flags start "mm.a."
    B.sun(x, y, "right")                            a beam of sunshine comes in over that tile, going right (left, up, down); when: a flag, only once that is so
    B.mirror("one", x, y)                           Lee turns it with the button: it lies "/" or, turned, "\\". turned=True starts it the other way
    B.fixed(x, y, "/", when=None)                   something that turns the beam by itself; when: (flag, True or False), e.g. water lying still
    B.glass("pane", x, y, ["red", "blue"])          coloured glass in a frame: the button changes the pane
    B.prism(x, y, "/")                              splits a beam: one half goes straight on, the other turns
    B.block(x, y, ("mm.fountain", True))            in the way while that flag is so
    B.stop(x, y)                                    always in the way
    B.lock("door", x, y, then=[...], colour=None)   a sun-lock: lit once, it stays open for good (flag mm.a.door)
    B.both("gate", ["left", "right"], then=[...])   the locks named (then=None) must be lit at the same moment
    B.finish(done="mm.a.door", leave={"one": True})     works out where the light can go for every way the mirrors can stand. When `done`
                                                    is lit the mirrors are left as in `leave`, so a finished puzzle stays finished.

Everything is worked out from real reflection: a flat mirror at 45 degrees turns a beam through a right angle."""
from cities import LETTERS, WALK

DIR = {"right": (1, 0), "left": (-1, 0), "up": (0, -1), "down": (0, 1)}
COLOUR = {None: 0xffcf3c, "red": 0xff5a48, "blue": 0x58a0ff, "gold": 0xff9e18, "green": 0x58e080, "violet": 0xc080ff}
bounce = lambda d, k: (-d[1], -d[0]) if k == "/" else (d[1], d[0])


class Light:
    def __init__(B, A, m, key): B.A, B.m, B.key, B.suns, B.at, B.locks, B.pairs, B.first = A, m, key, [], {}, {}, [], []
    def f(B, k): return f"{B.key}.{k}"
    def _stand(B, x, y): B.m._cover(x, y, x, y, "L")
    def sun(B, x, y, way, pic="made/suneye", when=None):
        B.suns.append((x, y, DIR[way], {when: True} if when else {}))
        if pic: B.m.prop(f"{pic}:{way}", x - .1, y, 1.2, solid=0, dy=.1); B._stand(x, y)
    def mirror(B, id, x, y, turned=False, name="A sun mirror", when=None, pic="made/sunmirror", w=1.4):
        """when: the flag that says it is there at all (a mirror wheeled into place)."""
        kinds = ("\\", "/") if turned else ("/", "\\"); B.at[(x, y)] = ("mirror", B.f(id), kinds, when); there = {"flag": when} if when else {}
        for k, on in ((0, {"not": B.f(id)}), (1, {"flag": B.f(id)})): B.m.items.append(dict(pic=f"{pic}:{'a' if kinds[k] == '/' else 'b'}", x=x + .5 - w / 2, y=y, w=w, dy=.1, when={**there, **({"flag": [when, B.f(id)]} if when and k else on)}))
        if not when: B._stand(x, y)
        else: B.m.states.append(dict(when={"flag": when}, kind="stall", at=[[x, y, x, y]], late=True))
        B.at[(x, y)] += ((id, name),)
    def fixed(B, x, y, kind, when=None): B.at[(x, y)] = ("fixed", kind, when)
    def glass(B, id, x, y, colours, name="A pane of coloured glass", pic="made/glasspane", say="The {} pane clicks into place."): B.at[(x, y)] = ("glass", B.f(id), colours, (id, name, say)); B._stand(x, y); [B.m.items.append(dict(pic=f"{pic}:{c}", x=x - .2, y=y, w=1.4, dy=.1, when={"eq": {B.f(id): i}} if i else {"not": B.f(id)})) for i, c in enumerate(colours)]
    def prism(B, x, y, kind, pic="made/prism"): B.at[(x, y)] = ("prism", kind); B.m.prop(pic, x - .1, y, 1.2, solid=0, dy=.1); B._stand(x, y)
    def block(B, x, y, when): B.at[(x, y)] = ("block", when)
    def stop(B, x, y): B.at[(x, y)] = ("stop",)
    def lock(B, id, x, y, then=None, colour=None, pic="made/sunlock", name="A sun-lock", said=None, w=1.4):
        B.at[(x, y)] = ("lock", id); B.locks[id] = dict(then=then, colour=colour, lit=[], wrong=[], pic=f"{pic}:{colour or 'gold'}", w=w); tag = f":{colour or 'gold'}"; lit = B.f(id)
        B.m.items.append(dict(pic=pic + tag, x=x + .5 - w / 2, y=y, w=w, dy=.1, when={"not": lit})); B.m.items.append(dict(pic=pic + tag + "+", x=x + .5 - w / 2, y=y, w=w, dy=.1, when={"flag": lit})); B._stand(x, y)
        B.A.thing(f"{B.key.split('.')[-1]}-{id}", B.m.id, x, y, name, [B.A.iff({"flag": lit}, B.A.do("*The stone sun is shining, and warm to touch."), B.A.do(*(said or ["*A sun cut in the stone, with a dull glass middle. It's waiting for some light."])))])
    def both(B, id, names, then): B.pairs.append((id, names, then))

    # ---- where the light goes
    def _trace(B, x, y, d, when, colour, out, steps=0, seen=()):
        """Follows the beam. when: {flag: value} so far. out: every straight run, as (when, points, colour)."""
        g, m = B.m.g, B.m; pts = [(x, y)]
        while True:
            x, y = x + d[0], y + d[1]; steps += 1
            if steps > 400 or (x, y, d) in seen or not (0 <= x < m.w and 0 <= y < m.h): out.append((when, pts + [(x - d[0] * .5, y - d[1] * .5)], colour)); return
            it = B.at.get((x, y)); seen = (*seen, (x, y, d))
            go = lambda d2, w2, c2=colour: B._trace(x, y, d2, w2, c2, out, steps, seen)
            if not it:
                k = LETTERS[g[y][x]]
                if k in WALK or k == "water" or g[y][x] == "w": continue
                out.append((when, pts + [(x - d[0] * .45, y - d[1] * .45)], colour)); return
            here = lambda: out.append((when, pts + [(x, y)], colour))
            def split(flag, values):  # one way on for each thing the flag could be, unless the beam has already settled that
                return [when[flag]] if flag in when else values
            if it[0] == "mirror":
                _m, flag, kinds, there, _n = it; here()
                for t in (split(there, [True, False]) if there else [True]):
                    w = {**when, **({there: t} if there else {})}
                    if not t: go(d, w); continue
                    for v in split(flag, [False, True]): go(bounce(d, kinds[int(v)]), {**w, flag: v})
                return
            if it[0] == "fixed":
                here(); _f, kind, cond = it
                if not cond: go(bounce(d, kind), when); return
                for v in split(cond[0], [cond[1], not cond[1]]):
                    if v == cond[1]: go(bounce(d, kind), {**when, cond[0]: v})
                return
            if it[0] == "glass":
                here()
                for i in split(it[1], range(len(it[2]))): go(d, {**when, it[1]: i}, it[2][i])
                return
            if it[0] == "prism": here(); go(d, when); go(bounce(d, it[1]), when); return
            if it[0] == "block":
                here()
                for v in split(it[1][0], [True, False]):
                    if v != it[1][1]: go(d, {**when, it[1][0]: v})
                return
            if it[0] == "stop": here(); return
            here(); L = B.locks[it[1]]; (L["lit"] if L["colour"] in (None, colour) else L["wrong"]).append(when); return
    @staticmethod
    def cond(when):
        """{flag: value} as a story condition."""
        yes = [k for k, v in when.items() if v is True]; no = [k for k, v in when.items() if v is False or v == 0 and v is not False]; eq = {k: v for k, v in when.items() if v is not True and v}
        return {**({"flag": yes} if yes else {}), **({"not": no} if no else {}), **({"eq": eq} if eq else {})}

    def finish(B, done, leave, after="It's just right where it is. Leave it be."):
        A, m = B.A, B.m; out = []; done = done if "." in done else B.f(done)
        for x, y, d, w0 in B.suns: B._trace(x, y, d, w0, None, out)
        have = set()
        for w, p, c in out:
            k = (tuple(sorted(w.items(), key=str)), tuple(p), c)
            if k not in have: have.add(k); m.beams.append(dict(pts=[list(q) for q in p], color=COLOUR[c], **({"when": B.cond(w)} if w else {})))
        steps, ways = [], {}
        settle = [A.sett(**{B.f(k): v for k, v in leave.items()})]
        def lit(flag, conds, then):
            uniq = []; [uniq.append(c) for c in conds if c not in uniq]; assert uniq, (m.id, flag, "no way of turning the mirrors lights it"); ways[flag] = uniq
            for c in uniq: q = B.cond(c); steps.append(A.iff({**q, "not": [*q.get("not", []), flag]}, [A.sett(**{flag: True}), A.sfx("ding"), *(settle if flag == done else []), *A.lines(None, then)]))
        spots = {it[1]: xy for xy, it in B.at.items() if it[0] == "lock"}
        for id, L in B.locks.items():
            if L["then"] is None:  # one of two that must shine together: it glows while the light is on it, and dulls again when it isn't
                for w in L["lit"]: q = B.cond(w); m.items.append(dict(pic=L["pic"] + "+", x=spots[id][0] + .5 - L["w"] / 2, y=spots[id][1], w=L["w"], dy=.11, when={**q, "not": [*q.get("not", []), B.f(id)]}))
            if L["then"] is not None: lit(B.f(id), L["lit"], L["then"])
            for w in L["wrong"]: q = B.cond(w); steps.append(A.iff({**q, "not": [*q.get("not", []), B.f(id)]}, [A.toast(f"The sun-lock only answers to {L['colour']} light.")]))
        for id, names, then in B.pairs:
            conds = [{}]
            for n in names: conds = [{**a, **b} for a in conds for b in B.locks[n]["lit"] if all(a.get(k, v) == v for k, v in b.items())]
            lit(B.f(id), conds, [A.sett(**{B.f(n): True for n in names}), *then])
        name = f"light.{B.key}"; A.S[name] = steps; look = {"run": name}
        for (x, y), it in B.at.items():
            if it[0] == "mirror": flag, there, (id, nm) = it[1], it[3], it[4]; turn = [A.iff({"flag": flag}, [A.sett(**{flag: False})], [A.sett(**{flag: True})])]; when = {"flag": there} if there else None
            elif it[0] == "glass":
                flag, (id, nm, say), when = it[1], it[3], None; turn = [A.sett(**{flag: 0}), A.toast(say.format(it[2][0]))]
                for i in range(len(it[2]) - 2, 0, -1): turn = [A.iff({"eq": {flag: i}}, [A.sett(**{flag: i + 1}), A.toast(say.format(it[2][i + 1]))], turn)]
                turn = [A.iff({"not": flag}, [A.sett(**{flag: 1}), A.toast(say.format(it[2][1]))], turn)]
            else: continue
            go = [A.sfx("clank"), *turn, look]
            if B.first: go = [A.iff({"not": f"{A.pid}.mirror"}, A.lines(None, B.first) + [A.sett(**{f"{A.pid}.mirror": True})]), *go]
            A.thing(f"{B.key.split('.')[-1]}-{id}", m.id, x, y, nm, [A.iff({"flag": done}, A.do(f"L:{after}"), go)], when=when)
        return look, ways
