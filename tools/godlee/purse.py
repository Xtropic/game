"""The new places' gifts of coin, cut to about a third in one go (22 December 2026): each place was generous by itself,
and together they gave eight times what everything in the shops costs. The places go on writing the amounts they like;
part1.py lightens them all here, after every city and adventure place is in. The first story's gifts are not touched.
A gift whose amount somebody says aloud ("...and thirty coins") is left alone, so that the words stay true and no voice
has to be recorded again. tests/unit/purse.test.ts checks the total."""
import re

SHARE = .3
ALOUD = re.compile(r"\b(ten|twelve|fifteen|twenty|thirty|forty|fifty|sixty|\d+) coins?\b", re.I)


def less(n): return max(5, 5 * round(n * SHARE / 5))


def lighten(*parts):
    seen = set()
    def walk(o):
        if isinstance(o, dict): [walk(v) for v in o.values()]
        elif isinstance(o, (list, tuple)):
            if id(o) in seen: return
            seen.add(id(o)); aloud = any(isinstance(st, dict) and any(isinstance(v, str) and ALOUD.search(v) for k, v in st.items() if k != "toast") for st in o)
            for i, st in enumerate(o):
                if isinstance(st, dict) and isinstance(st.get("pay"), int) and st["pay"] < 0 and not aloud and id(st) not in seen:
                    seen.add(id(st)); was, now = -st["pay"], less(-st["pay"]); st["pay"] = -now
                    for t in o[i:]:  # the message that says how much
                        if isinstance(t, dict) and re.search(rf"\b{was} coin", str(t.get("toast", ""))) and id(t) not in seen: seen.add(id(t)); t["toast"] = re.sub(rf"\b{was} coin", f"{now} coin", t["toast"]); break
            [walk(v) for v in o]
    for p in parts: walk(p)
