"""Rooms of ice to slide across, for adv_bluedeep.py: each drawn as text, laid on a map, solved, and proved kind.

  #  wall        i  ice          .  rough snow: Lee can stop on it       R  a boulder on the ice: it stops him
  E  the way in  X  the way out  S  a snowy nook with something in it (all rough)
  w  a pool: ice in the cold, open water in the warm      P  a pillar: solid ice in the cold, gone in the warm      1  the wheel that says which
  v  Q  2  the same, for a second wheel
  a  b  c  hatches, opened once for good                  H  J  K  pillars that melt away when hatch a / b / c is open
  B  a sledge on a patch of snow, to push     T  the slab it has to reach     G  a gate that opens when it does
solve() plays a room every way there is. check() stops the build if Lee could ever be stuck in it. route() is the answer in words,
worked out from the room itself, for the route stones: so it is always right.
"""
from collections import deque

WAYS = {"U": (0, -1), "D": (0, 1), "L": (-1, 0), "R": (1, 0)}
WORD = {"U": "up", "D": "down", "L": "left", "R": "right"}


def find(g, c): return [(x, y) for y, r in enumerate(g) for x, k in enumerate(r) if k == c]


def _kind(c, st, home):  # 0 solid, 1 rough, 2 ice
    if c in "#R12abc": return 0
    if c in ".EXSTB": return 1
    if c == "i": return 2
    if c == "G": return 1 if home else 0
    if c in "wvPQ": cold = not st >> (0 if c in "wP" else 1) & 1; return (2 if cold else 0) if c in "wv" else (0 if cold else 2)
    return 2 if st >> (2 + "HJK".index(c)) & 1 else 0


def solve(g, st0=0, at="E", home=False):
    """Every situation Lee can get into from the way in: {situation: (the one before, what he did)}, and who leads to whom.
    st0: bit 0/1 on: the air is warm at wheel 1/2; bits 2 to 4: hatch a/b/c open. home: the sledge is already on its slab."""
    H, W = len(g), max(map(len, g)); g = [r.ljust(W, "#") for r in g]; T = (find(g, "T") + [None])[0]; B = T if home else (find(g, "B") + [None])[0]
    s0 = (*find(g, at)[0], st0, B); seen = {s0: None}; todo = deque([s0]); back = {}
    def K(x, y, st, b): return 0 if not (0 <= x < W and 0 <= y < H) or (x, y) == b else _kind(g[y][x], st, b is not None and b == T)
    while todo:
        s = todo.popleft(); x, y, st, b = s; outs = []
        for d, (dx, dy) in WAYS.items():
            u, v = x, y
            while K(u + dx, v + dy, st, b):
                u += dx; v += dy
                if K(u, v, st, b) == 1: break
            if (u, v) != (x, y): outs.append((d, (u, v, st, b)))
            elif b and b != T and (x + dx, y + dy) == b:
                p, q = b; can = lambda i, j: K(i, j, st, None) and g[j][i] not in "EXG"
                if can(p + dx, q + dy):
                    first = K(p + dx, q + dy, st, None)
                    while True:
                        p += dx; q += dy
                        if K(p, q, st, None) == 1 or not can(p + dx, q + dy): break
                    outs.append((d.lower(), ((x, y) if first == 2 else (x + dx, y + dy)) + (st, (p, q))))
        if K(x, y, st, b) == 1:
            for dx, dy in WAYS.values():
                c = g[y + dy][x + dx] if 0 <= x + dx < W and 0 <= y + dy < H else "#"
                if c in "12": outs.append((c, (x, y, st ^ 1 << int(c) - 1, b)))
                if c in "abc" and not st >> (2 + "abc".index(c)) & 1: outs.append((c, (x, y, st | 1 << 2 + "abc".index(c), b)))
        for d, t in outs:
            back.setdefault(t, []).append(s)
            if t not in seen: seen[t] = (s, d); todo.append(t)
    return seen, back


def _to(seen, back, good):
    ok = {s for s in seen if good(s)}; todo = list(ok)
    while todo:
        for s in back.get(todo.pop(), []):
            if s not in ok: ok.add(s); todo.append(s)
    return ok


def check(name, g, st0=0):
    """He can always walk back out, and (unless there's a sledge, which goes back when he leaves) always still get through."""
    seen, back = solve(g, st0); X, E = find(g, "X")[0], find(g, "E")[0]; out, on = _to(seen, back, lambda s: s[:2] == E), _to(seen, back, lambda s: s[:2] == X)
    assert on, (name, "can't be crossed"); assert len(out) == len(seen), (name, "he could be stuck", set(seen) - out)
    assert find(g, "B") or len(on) == len(seen), (name, "he could be shut out", set(seen) - on)
    for s in find(g, "S"): assert any(t[:2] == s for t in seen), (name, "the nook can't be reached", s)


def route(g, st0=0, to="X", home=False, need=0):
    """The shortest way from the way in, as [moves], or None. need: hatch bits that must be open at the end."""
    seen, _ = solve(g, st0, home=home); X = find(g, to)[0]; best = None
    for s in seen:
        if s[:2] != X or s[2] & need != need: continue
        p, t = [], s
        while seen[t]: t, d = seen[t]; p.append(d)
        if best is None or len(p) < len(best): best = p[::-1]
    return best


def words(moves):
    out = [WORD[m] if m in WORD else "push the sledge " + WORD[m.upper()] if m.upper() in WORD else "turn the wheel" if m in "12" else "open the hatch" for m in moves]
    return ", ".join(out)
