"""God Lee army battles. Imported by tools/army/gen.py (which writes data/army/battles.json), so they survive its reruns.
Same rules as The Lull's: our side holds the top, theirs comes up from the bottom; the first of "ours" is Lee's own company."""


def _fill(g, x0, y0, x1, y1, ch):
    for y in range(y0, y1 + 1):
        for x in range(x0, x1 + 1):
            if 0 <= y < len(g) and 0 <= x < len(g[0]): g[y][x] = ch


def pass_field(g):
    """The Clanghammer pass: the town wall and gate at the top, a road winding down between scree slopes, a cold stream,
    one narrow side gully (where a lost column ends up), pine woods low on the left."""
    W, H = len(g[0]), len(g)
    _fill(g, 1, 0, W - 2, 2, "y")                       # Clanghammer's yard
    _fill(g, 0, 3, W - 1, 3, "#"); _fill(g, 15, 3, 16, 3, "g")   # the town wall and its gate
    _fill(g, 0, 4, 6, 12, "^"); _fill(g, W - 7, 4, W - 1, 12, "^")  # scree slopes either side
    _fill(g, 0, 14, 7, H - 1, "T")                      # pines low on the left
    _fill(g, W - 5, 13, W - 1, H - 1, "^")              # the side gully's rocky lip
    _fill(g, 0, 11, W - 1, 11, "~"); _fill(g, 14, 11, 17, 11, "=")  # the meltwater stream and the road bridge
    for y in range(4, H):
        if g[y][15] not in "=~": g[y][15] = ":"
        if g[y][16] not in "=~": g[y][16] = ":"


ARMIES = {
    "gl-pass": dict(
        name="The Clanghammer pass", hold=150,
        intro=["Grey Armada troopers are marching up the pass to take Clanghammer's engine.",
               "Pick a company, then send it somewhere or at an enemy. Hold the gate till they give up, or break them."],
        terrain=None,  # filled in by gen.py
        field=(32, 20, pass_field),
        commander=dict(name="The Armada captain", cast="warden", level=6),
        ours=[
            dict(id="hq", name="Lee and Charlee", kind="foot", at=[15.5, 2]),
            dict(id="riveters", name="Snooze's riveters", kind="foot", at=[15.5, 4.6]),
            dict(id="pipes", name="The pipe gang", kind="pike", at=[11, 4.8]),
            dict(id="bolts-w", name="Bolt throwers", kind="bow", at=[8, 1.5]),
            dict(id="bolts-e", name="Rivet slingers", kind="bow", at=[23, 1.5]),
        ],
        theirs=[
            dict(id="a-foot1", name="Armada troopers", kind="foot", at=[13, 16], officer="warden", level=4),
            dict(id="a-foot2", name="Armada troopers", kind="foot", at=[18, 16], officer="warden", level=4),
            dict(id="a-pikes", name="Grey pikes", kind="pike", at=[15.5, 17.5], officer="warden", level=5),
            dict(id="a-bows", name="Grey crossbows", kind="bow", at=[11, 18], officer="archer", level=4),
            dict(id="a-flank", name="The flanking column", kind="foot", at=[24, 18], officer="warden", level=5, unless="glCrayonTrick"),
        ],
        plan=[
            dict(at=3, note="The troopers cross the bridge and come up the road for the gate; the crossbows follow.", orders=[
                dict(company="a-foot1", via=[15, 11], to=[14.5, 5]), dict(company="a-foot2", via=[16, 11], to=[17, 5]),
                dict(company="a-pikes", via=[15.5, 11], to=[15.5, 7]), dict(company="a-bows", via=[15, 11], to=[12, 8])]),
            dict(at=20, note="The flanking column swings over the bridge and up the right of the road to hit the gate from the side.", orders=[
                dict(company="a-flank", via=[17, 11], to=[21, 5])]),
            dict(when="half", note="When the attack stalls, the pikes push for the gate.", orders=[
                dict(company="a-pikes", to=[15.5, 4.5])]),
        ],
        stratagems=[
            dict(id="steam", name="Steam from the engine vents", text="Snooze opens the engine's vents over the road. Anyone fighting in the hot, wet fog before the gate fights slower.",
                 opinions={"hero": "\"Water turns into about seventeen hundred times as much steam. That's a LOT of fog.\""},
                 effect=dict(stakes=[12, 5, 19, 8])),
            dict(id="whistle", name="The great engine whistle", text="Every whistle in Clanghammer blows at once. The troopers come on rattled.",
                 opinions={"hero": "\"Loud noises make people jumpy. Even grey ones.\""},
                 effect=dict(enemyMorale=12)),
        ],
        won="The Armada falls back down the pass", lost="Pushed back from the gate",
        wonNote="Clanghammer's gate holds.", lostNote="Snooze's riveters drag the gate shut just in time. Try again.",
    ),
}
