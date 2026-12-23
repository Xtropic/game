"""God Lee army battles. Imported by tools/army/gen.py (which writes data/army/battles.json), so they survive its reruns.
Same rules as The Lull's: our side holds the top, theirs comes up from the bottom; the first of "ours" is Lee's own company."""

from battlefields import power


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


def spire_field(g):
    """Before the Grey Spire: the realms' camp on a low ridge at the top, open grey plain, two slab outcrops, a dry
    channel with one crossing, and the Spire's wall and gate at the bottom."""
    W, H = len(g[0]), len(g)
    _fill(g, 1, 0, W - 2, 1, "y")                       # the realms' camp
    _fill(g, 2, 2, W - 3, 3, "^")                       # the low ridge
    _fill(g, 15, 2, 18, 3, ":")
    _fill(g, 4, 8, 8, 11, "^"); _fill(g, W - 9, 8, W - 5, 11, "^")   # slab outcrops
    _fill(g, 0, 14, W - 1, 14, "~"); _fill(g, 15, 14, 18, 14, "=")   # the dry channel (grey sludge) and its crossing
    _fill(g, 0, H - 2, W - 1, H - 2, "#"); _fill(g, 15, H - 2, 18, H - 2, "g")   # the Spire's wall and gate
    for y in range(4, H - 2):
        for x in (16, 17):
            if g[y][x] not in "=~": g[y][x] = ":"


def headland_field(g):
    """The lighthouse headland: the tower and Nan's cottage at the top, grass sloping down, a stone wall with one
    gap, the cliff path zig-zagging up from the beach at the bottom, cliffs and sea on both sides."""
    W, H = len(g[0]), len(g)
    _fill(g, 2, 0, W - 3, 2, "y")                       # round the lighthouse
    _fill(g, 0, 0, 1, H - 1, "~"); _fill(g, W - 2, 0, W - 1, H - 1, "~")   # sea either side
    _fill(g, 2, 3, 3, H - 1, "^"); _fill(g, W - 4, 3, W - 3, H - 1, "^")   # cliff edges
    _fill(g, 4, 7, W - 5, 7, "#"); _fill(g, 14, 7, 17, 7, "g")             # the old field wall and its gap
    _fill(g, 5, 10, 9, 13, "T")                         # gorse on the left
    _fill(g, 0, H - 2, W - 1, H - 1, "~")               # the beach and the ships' boats
    for y in range(3, H - 2):
        x = 15 + (1 if (y // 3) % 2 else 0)
        if g[y][x] not in "#g": g[y][x] = ":"
        if g[y][x + 1] not in "#g": g[y][x + 1] = ":"


def realm_field(g):
    """A realm under attack: its wall and gate at the top, open ground with a copse and a stream crossing below."""
    W, H = len(g[0]), len(g)
    _fill(g, 1, 0, W - 2, 2, "y")
    _fill(g, 0, 3, W - 1, 3, "#"); _fill(g, 15, 3, 16, 3, "g")
    _fill(g, 3, 8, 7, 12, "T"); _fill(g, W - 8, 6, W - 4, 9, "^")
    _fill(g, 0, 13, W - 1, 13, "~"); _fill(g, 14, 13, 17, 13, "=")
    for y in range(4, H):
        for x in (15, 16):
            if g[y][x] not in "=~": g[y][x] = ":"


def fort_field(g):
    """An Armada fort: Lee's camp at the top, open ground, a ditch with one crossing, and the fort's wall and gate below."""
    W, H = len(g[0]), len(g)
    _fill(g, 1, 0, W - 2, 1, "y")
    _fill(g, 4, 7, 8, 10, "^"); _fill(g, W - 9, 7, W - 5, 10, "T")
    _fill(g, 0, 12, W - 1, 12, "~"); _fill(g, 15, 12, 17, 12, "=")
    _fill(g, 0, H - 3, W - 1, H - 3, "#"); _fill(g, 15, H - 3, 17, H - 3, "g")
    for y in range(2, H - 3):
        for x in (16,):
            if g[y][x] not in "=~": g[y][x] = ":"


def lava_field(g):
    """Emberglen's lava field: the two clans come up from the valley at the top; a river of lava with two cooled crossings,
    left and right; and on the far side Sergeant Slag's diggers, dug in round the drill on its heap of black rock."""
    W, H = len(g[0]), len(g)
    _fill(g, 2, 0, W - 3, 1, "y")                       # where the clans gather
    _fill(g, 13, 4, 18, 6, "^")                         # a hump of old black rock in the middle
    _fill(g, 0, 9, W - 1, 10, "~")                      # the river of lava
    _fill(g, 6, 9, 8, 10, "="); _fill(g, 23, 9, 25, 10, "=")   # its two cooled crossings
    _fill(g, 11, 15, 20, 18, "^")                       # the heap the drill stands on
    _fill(g, 0, 14, 2, H - 1, "~"); _fill(g, W - 3, 14, W - 1, H - 1, "~")   # more lava, down the sides


def bridge_field(g):
    """The Gloam's grey bridges: Lee's friends on the near side at the top, a drop with no bottom, the wide bridge in the
    middle and a thin one far over on the right, and the keep's gate below."""
    W, H = len(g[0]), len(g)
    _fill(g, 1, 0, W - 2, 1, "y")
    _fill(g, 5, 4, 9, 6, "^")                           # a slab to stand the slingers on
    _fill(g, 0, 9, W - 1, 11, "~")                      # the drop
    _fill(g, 14, 9, 17, 11, "="); _fill(g, 27, 9, 28, 11, "=")   # the wide bridge and the thin one
    _fill(g, 0, H - 2, W - 1, H - 2, "#"); _fill(g, 14, H - 2, 17, H - 2, "g")   # the keep's wall and gate
    for y in range(2, H - 2):
        for x in (15, 16):
            if g[y][x] not in "=~#g": g[y][x] = ":"


# everyone who can lead a company in the kingdom's battles (the realm's own home guard always comes)
KINGDOM_OURS = [
    dict(id="hq", name="Lee and Charlee", kind="foot", at=[15.5, 1.5]),
    dict(id="guard", name="The home guard", kind="foot", at=[15.5, 4.8]),
    dict(id="c-brakk", officer="brakk", name="Brakk's guards", kind="foot", at=[12, 5], **{"if": "chair.brakk"}),
    dict(id="c-ami", officer="marisol", name="Captain Ami's crew", kind="pike", at=[19, 5], **{"if": "chair.marisol"}),
    dict(id="c-snooze", officer="snooze", name="Snooze's riveters", kind="foot", at=[22, 4.5], **{"if": "chair.snooze"}),
    dict(id="c-clatter", officer="clatter", name="Clatter's bell-ringers", kind="bow", at=[8, 2], **{"if": "chair.clatter"}),
    dict(id="r-hetty", officer="hetty", name="Hetty's tinkers", kind="bow", at=[18, 1.5], **{"if": "recruited.hetty"}),
    dict(id="r-grimma", officer="grimma", name="Grimma's fire-keepers", kind="foot", at=[6, 5], **{"if": "recruited.grimma"}),
    dict(id="r-azar", officer="azar", name="Azar's runners", kind="horse", at=[26, 4], **{"if": "recruited.azar"}),
    dict(id="r-archer", officer="tashi", name="Tashi's archers", kind="bow", at=[13, 1.5], **{"if": "recruited.tashi"}),
    dict(id="r-founder", officer="founder", name="Big Ada's foundry hands", kind="foot", at=[24, 5.5], **{"if": "recruited.founder"}),
]


ARMIES = {
    "gl-headland": dict(
        simple=True, foe="armada", hard=1.2, grow=0.13, quit="Carry on", tip="One gap in the wall. Hold it, and watch the rocks on the right.",
        name="The lighthouse headland", hold=140, look="coast",
        intro=["Armada troopers are climbing the cliff path to the lighthouse. Lee's family is still out on the grass.",
               "Pick a company, then send it somewhere or at an enemy. Hold the wall gap till dark, and be the side that's doing better!"],
        terrain=None,
        field=(32, 20, headland_field),
        commander=dict(name="Captain Hask", cast="warden", level=10),
        ours=[
            dict(id="hq", name="Lee and Charlee", kind="foot", at=[15.5, 2]),
            dict(id="c-brakk", officer="brakk", name="Brakk's guards", kind="foot", at=[15.5, 5], **{"if": "chair.brakk"}),
            dict(id="c-ami", officer="marisol", name="Captain Ami's crew", kind="pike", at=[11, 5], **{"if": "chair.marisol"}),
            dict(id="c-snooze", officer="snooze", name="Snooze's riveters", kind="foot", at=[20, 5], **{"if": "chair.snooze"}),
            dict(id="c-clatter", officer="clatter", name="Clatter's bell-ringers", kind="bow", at=[8, 2], **{"if": "chair.clatter"}),
            dict(id="c-mayor", officer="mayor", name="The Mayor's volunteers", kind="bow", at=[23, 2]),
            dict(id="r-hetty", officer="hetty", name="Hetty's tinkers", kind="bow", at=[18, 1.5], **{"if": "recruited.hetty"}),
            dict(id="r-grimma", officer="grimma", name="Grimma's fire-keepers", kind="foot", at=[6, 5], **{"if": "recruited.grimma"}),
            dict(id="r-azar", officer="azar", name="Azar's runners", kind="horse", at=[26, 4], **{"if": "recruited.azar"}),
            dict(id="r-archer", officer="tashi", name="Tashi's archers", kind="bow", at=[13, 1.5], **{"if": "recruited.tashi"}),
            dict(id="r-founder", officer="founder", name="Big Ada's foundry hands", kind="foot", at=[24, 5.5], **{"if": "recruited.founder"}),
        ],
        theirs=[
            dict(id="h-foot1", name="Armada troopers", kind="foot", at=[14, 15], officer="warden", level=9),
            dict(id="h-foot2", name="Armada troopers", kind="foot", at=[18, 15], officer="warden", level=9),
            dict(id="h-pikes", name="Grey pikes", kind="pike", at=[16, 16.5], officer="warden", level=10),
            dict(id="h-bows", name="Grey crossbows", kind="bow", at=[11, 16.5], officer="archer", level=9),
            dict(id="h-rocks", name="The rock squad", kind="foot", at=[24, 16], officer="warden", level=10),
        ],
        plan=[
            dict(at=3, note="The troopers climb the cliff path and make for the gap in the wall; the crossbows follow.", orders=[
                dict(company="h-foot1", via=[15, 10], to=[14.5, 8]), dict(company="h-foot2", via=[16, 10], to=[17, 8]),
                dict(company="h-pikes", via=[16, 10], to=[16, 9]), dict(company="h-bows", via=[15, 11], to=[12, 10])]),
            dict(at=18, note="The rock squad scrambles up the right-hand rocks to come at the wall from the side.", orders=[
                dict(company="h-rocks", via=[26, 10], to=[24, 6])]),
            dict(when="half", note="When the attack stalls, the pikes push through the gap for the lighthouse.", orders=[
                dict(company="h-pikes", to=[15.5, 3])]),
        ],
        stratagems=[
            dict(id="lamp", name="Swing the great lamp", text="Nan swings the lighthouse beam down across the cliff path. The troopers climb half-blinded.",
                 opinions={"hero": "\"The lens throws the light miles out to sea. Up close it's like staring at the sun.\""},
                 effect=power("blind")),
            dict(id="pans", name="Pots, pans and a frying pan", text="Everyone in the cottage bangs pots and pans. Nan leads with the frying pan. The troopers come on rattled.",
                 opinions={"hero": "\"Nan with a frying pan. I'd run.\""},
                 effect=power("scare")),
        ],
        won="The troopers fall back to their ships", lost="The troopers break through",
        wonNote="The cliff path holds.", lostNote="The troopers are through. Get to the pram!",
    ),

    # Part 5: the first story battle where Lee attacks. The clans have shaken hands an hour ago, and march together
    "gl-lavafield": dict(
        simple=True, foe="armada", hard=1.1, grow=0.04, quit="Carry on", attack=True, limit=240, tip="Two ways over the lava. Send somebody over each.",
        name="The lava field", look="ember",
        intro=["Sergeant Slag's diggers are lined up in front of the drill, across a river of lava. Ashfell and Steamrift have come to help, both at once.",
               "This time you're attacking! Pick a company, then send it at an enemy. Be the side that's doing better before the spring runs cold."],
        terrain=None, field=(32, 20, lava_field),
        commander=dict(name="Sergeant Slag", cast="warden", level=8),
        ours=[
            dict(id="hq", name="Lee and Charlee", kind="foot", at=[15.5, 2]),
            dict(id="ash", name="Ashfell fire-keepers", kind="foot", at=[5.5, 4.5]),
            dict(id="steam", name="Steamrift well-diggers", kind="pike", at=[25.5, 4.5]),
            dict(id="buns", name="Bolli's bun throwers", kind="bow", at=[21, 2]),
            dict(id="ponies", name="Emberglen pony riders", kind="horse", at=[10, 2]),
            dict(id="r-hetty", officer="hetty", name="Hetty's tinkers", kind="bow", at=[27, 2], **{"if": "recruited.hetty"}),
            dict(id="r-archer", officer="tashi", name="Tashi's archers", kind="bow", at=[4, 2], **{"if": "recruited.tashi"}),
            dict(id="r-founder", officer="founder", name="Big Ada's foundry hands", kind="foot", at=[27, 4], **{"if": "recruited.founder"}),
        ],
        theirs=[
            dict(id="l-foot1", name="Grey diggers", kind="foot", at=[7, 13], officer="warden", level=7),
            dict(id="l-pikes", name="Long-drill crew", kind="pike", at=[24, 13], officer="warden", level=7),
            dict(id="l-bows", name="Grey crossbows", kind="bow", at=[15.5, 15.5], officer="archer", level=7),
            dict(id="l-foot2", name="Slag's guards", kind="foot", at=[17, 17.5], officer="warden", level=8),
        ],
        plan=[
            dict(when="contact", note="They hold the crossings. When you close, Slag's guards come down off the heap to help.", orders=[
                dict(company="l-foot2", to=[16, 13.5])]),
        ],
        stratagems=[
            dict(id="shout", name="Both clans shout at once", text="Ashfell and Steamrift have had a month's practice at shouting. Now they do it in the same direction. The diggers fight rattled.",
                 opinions={"hero": "\"Two shouts together make a louder shout. The sound waves add up.\""}, effect=power("scare")),
            dict(id="vents", name="Open the old steam vents", text="Grimma's people know every vent in the valley. Steam rolls over the crossings, and anyone fighting in it fights slower.",
                 opinions={"hero": "\"Water boils where it touches the hot rock. Instant fog.\""}, effect=power("slow")),
        ],
        won="The diggers run for it", lost="The diggers hold the crossings",
        wonNote="The way to the drill is open.", lostNote="But nobody is watching the middle...",
    ),
    # Part 9: the council holds the bridge so that Lee can reach the keep. If Skye came home, her troopers fight beside them
    "gl-greybridge": dict(
        simple=True, foe="gloam", hard=1.05, grow=0.05, quit="Carry on", tip="Two bridges. The thin one on the right is easy to forget.",
        name="The grey bridges", hold=140, look="gloam",
        intro=["The keep's guards are coming for the bridges. Behind you is everyone who ever sat at Nan's round table.",
               "Hold on while Lee's way to the keep is cleared, and be the side that's doing better!"],
        terrain=None, field=(32, 20, bridge_field),
        commander=dict(name="The keep's captain", cast="warden", level=13),
        ours=[
            dict(id="hq", name="Lee and Charlee", kind="foot", at=[15.5, 2]),
            dict(id="skye", name="Skye's own troopers", kind="pike", at=[11, 6], **{"if": "glSkyeHome"}),  # near the front of the list: only the first few start on the field
            dict(id="c-snooze", officer="snooze", name="Snooze's riveters", kind="foot", at=[15.5, 6.5]),
            dict(id="c-ami", officer="marisol", name="Captain Ami's crew", kind="pike", at=[20, 6]),
            dict(id="c-clatter", officer="clatter", name="Clatter's bell-ringers", kind="bow", at=[7, 3]),  # always there: Part 4 can't be finished without Clatter
            dict(id="c-brakk", officer="brakk", name="Brakk's guards", kind="foot", at=[25, 5], **{"if": "chair.brakk"}),
            dict(id="r-hetty", officer="hetty", name="Hetty's tinkers", kind="bow", at=[18, 2], **{"if": "recruited.hetty"}),
            dict(id="r-grimma", officer="grimma", name="Grimma's fire-keepers", kind="foot", at=[4, 5], **{"if": "recruited.grimma"}),
            dict(id="r-azar", officer="azar", name="Azar's runners", kind="horse", at=[28, 3], **{"if": "recruited.azar"}),
            dict(id="r-archer", officer="tashi", name="Tashi's archers", kind="bow", at=[12, 2], **{"if": "recruited.tashi"}),
            dict(id="r-founder", officer="founder", name="Big Ada's foundry hands", kind="foot", at=[22, 3], **{"if": "recruited.founder"}),
        ],
        theirs=[
            dict(id="b-foot1", name="Keep guards", kind="foot", at=[13, 15], officer="warden", level=12),
            dict(id="b-pikes", name="Grey pikes", kind="pike", at=[17, 16], officer="warden", level=12),
            dict(id="b-bows", name="Needle crossbows", kind="bow", at=[10, 16], officer="archer", level=12),
            dict(id="b-horse", name="Slab riders", kind="horse", at=[26, 16], officer="warden", level=12),
            dict(id="b-foot2", name="Keep guards", kind="foot", at=[20, 15], officer="warden", level=12, unless="glSkyeHome"),
        ],
        plan=[
            dict(at=3, note="The guards march straight for the wide bridge, with the crossbows behind.", orders=[
                dict(company="b-foot1", via=[15, 11], to=[14, 6]), dict(company="b-foot2", via=[16, 11], to=[18, 6]),
                dict(company="b-pikes", via=[16, 11], to=[16, 7]), dict(company="b-bows", via=[15, 12], to=[13, 12.5])]),
            dict(at=16, note="The slab riders gallop for the thin bridge on the right.", orders=[
                dict(company="b-horse", via=[27.5, 11], to=[26, 5])]),
            dict(when="half", note="When the attack stalls, the pikes push for Nan's lantern.", orders=[
                dict(company="b-pikes", to=[15.5, 3])]),
        ],
        stratagems=[
            dict(id="lantern", name="Nan's lantern", text="Nan holds up one small lantern. In all that grey, it's the only colour there is, and everybody stands a bit taller.",
                 opinions={"hero": "\"One candle, and you can see it for miles when everything else is dark.\""}, effect=power("cheer")),
            dict(id="bells", name="Clatter rings everything", text="Every bell from Tidewhistle, all at once, bouncing off the slabs. The guards can't tell where anybody is.",
                 opinions={"hero": "\"Echoes! The sound comes back off every wall, a tiny bit late.\""}, effect=power("scare")),
        ],
        won="The keep's guards scatter", lost="Pushed back over the bridge",
        wonNote="The way to the keep is clear.", lostNote="But they've left the keep door wide open.",
    ),

    "gl-pass": dict(
        simple=True, foe="armada", hard=1.36, quit="Have a rest", tip="One bridge over the stream. Hit them while they're crossing.",
        name="The Clanghammer pass", hold=150, look="rock",
        intro=["Grey Armada troopers are marching up the pass to take Clanghammer's engine.",
               "Pick a company, then send it somewhere or at an enemy. Hold on till dark, and be the side that's doing better!"],
        terrain=None,  # filled in by gen.py
        field=(32, 20, pass_field),
        commander=dict(name="The Armada captain", cast="warden", level=6),
        ours=[
            dict(id="hq", name="Lee and Charlee", kind="foot", at=[15.5, 2]),
            dict(id="riveters", officer="snooze", name="Snooze's riveters", kind="foot", at=[15.5, 4.6]),
            dict(id="pipes", name="The pipe gang", kind="pike", at=[11, 4.8]),
            dict(id="bolts-w", name="Bolt throwers", kind="bow", at=[8, 1.5]),
            dict(id="bolts-e", name="Rivet slingers", kind="bow", at=[23, 1.5]),
            dict(id="tinkers", officer="hetty", name="Hetty's tinkers", kind="bow", at=[19, 2.2], **{"if": "recruited.hetty"}),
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
                 effect=power("slow")),
            dict(id="whistle", name="The great engine whistle", text="Every whistle in Clanghammer blows at once. The troopers come on rattled.",
                 opinions={"hero": "\"Loud noises make people jumpy. Even grey ones.\""},
                 effect=power("scare")),
        ],
        won="The Armada falls back down the pass", lost="Pushed back from the gate",
        wonNote="Clanghammer's gate holds.", lostNote="Snooze's riveters drag the gate shut just in time. Try again.",
    ),
    "gl-defend": dict(
        simple=True,
        name="Defend the region", hold=130,
        intro=["The Grey Armada has marched on the region. Its home guard is on the wall.",
               "Pick a company, then send it somewhere or at an enemy. Hold on till dark, and be the side that's doing better!"],
        terrain=None, field=(32, 20, realm_field),
        commander=dict(name="An Armada captain", cast="warden", level=8),
        ours=KINGDOM_OURS,
        theirs=[
            dict(id="k-foot1", name="Armada troopers", kind="foot", at=[13, 16], officer="warden", level=8),
            dict(id="k-foot2", name="Armada troopers", kind="foot", at=[18, 16], officer="warden", level=8),
            dict(id="k-pikes", name="Grey pikes", kind="pike", at=[15.5, 17.5], officer="warden", level=9),
            dict(id="k-bows", name="Grey crossbows", kind="bow", at=[10, 17.5], officer="archer", level=8),
        ],
        plan=[
            dict(at=3, note="The troopers cross the stream and come up the road for the gate; the crossbows follow.", orders=[
                dict(company="k-foot1", via=[15, 13], to=[14.5, 5]), dict(company="k-foot2", via=[16, 13], to=[17, 5]),
                dict(company="k-pikes", via=[15.5, 13], to=[15.5, 7]), dict(company="k-bows", via=[15, 13], to=[12, 9])]),
            dict(when="half", note="When the attack stalls, the pikes push for the gate.", orders=[dict(company="k-pikes", to=[15.5, 4.5])]),
        ],
        stratagems=[
            dict(id="bells", name="Ring every bell", text="Every bell for miles rings at once, and everyone on the wall stands up a bit straighter.",
                 opinions={"hero": "\"Sound is just air wobbling. Loud air wobbling.\""}, effect=power("cheer")),
        ],
        won="The Armada falls back", lost="The Armada is through the gate",
        wonNote="The region holds.", lostNote="The home guard falls back from the gate.",
    ),
    "gl-assault": dict(
        simple=True, limit=300,
        name="March on the fort", attack=True,
        intro=["Lee's companies are camped before the Armada's fort.",
               "This time you're attacking. Break every company they have."],
        terrain=None, field=(32, 22, fort_field),
        commander=dict(name="The fort's captain", cast="warden", level=8),
        ours=KINGDOM_OURS,
        theirs=[
            dict(id="f-bows1", name="Grey crossbows", kind="bow", at=[10, 17], officer="archer", level=8),
            dict(id="f-bows2", name="Grey crossbows", kind="bow", at=[23, 17], officer="archer", level=8),
            dict(id="f-pikes", name="Grey pikes", kind="pike", at=[16, 16.5], officer="warden", level=9),
            dict(id="f-foot", name="Fort troopers", kind="foot", at=[12, 20.5], officer="warden", level=8),
            dict(id="f-foot2", name="Fort troopers", kind="foot", at=[20, 20.5], officer="warden", level=8),
        ],
        plan=[
            dict(when="contact", note="They hold the ditch. When you close, the troopers come out of the gate behind their crossbows.", orders=[
                dict(company="f-foot", via=[16, 18], to=[13, 15]), dict(company="f-foot2", via=[16, 18], to=[19, 15])]),
        ],
        stratagems=[
            dict(id="howl", name="Charlee's big howl", text="Charlee sits down behind the army and howls. Then everybody howls. It helps more than you'd think.",
                 opinions={"hero": "\"Dogs howl to say 'I'm here, where are you?' And we're all here.\""}, effect=power("cheer")),
        ],
        won="The fort falls", lost="Driven back from the ditch",
        wonNote="The fort is Lee's.", lostNote="Everyone gets back to camp. Try again.",
    ),
    "gl-spire": dict(
        simple=True, foe="gloam", hard=0.76, grow=0.07, quit="Have a rest", most=6, tip="The ridge is high ground. Let them climb up to you.",
        name="The Grey Spire", hold=170, look="gloam",
        intro=["Lee's friends have come. Before the Grey Spire, the Gloam's last army is waiting.",
               "Break their army, or be the side that's doing better when night falls."],
        terrain=None,
        field=(34, 24, spire_field),
        commander=dict(name="The Spire's warden", cast="warden", level=14),
        ours=[
            dict(id="hq", name="God Lee and Charlee", kind="foot", at=[16.5, 1]),
            dict(id="clang", name="Clanghammer riveters", kind="foot", at=[12, 2.5]),
            dict(id="ember", name="Emberglen's two clans", kind="foot", at=[21, 2.5]),
            dict(id="tide", name="Tidewhistle sailors", kind="pike", at=[16.5, 3.5]),
            dict(id="frost", name="Frostmoor sled-hounds", kind="horse", at=[5, 1.5]),
            dict(id="sun", name="Sunmarch caravan riders", kind="horse", at=[28, 1.5]),
            dict(id="cloud", name="Cloudspire sky-slingers", kind="bow", at=[9, 1]),
            dict(id="root", name="Underroot seed-slingers", kind="bow", at=[24, 1]),
            # recruits bring their own companies (Menu > Party recruits; the war council picks who leads what)
            dict(id="r-archer", officer="tashi", name="Tashi's archers", kind="bow", at=[13, 1], **{"if": "recruited.tashi"}),
            dict(id="r-eagle", officer="eagler", name="Bolat's eagle riders", kind="horse", at=[31, 2.5], **{"if": "recruited.eagler"}),
            dict(id="r-founder", officer="founder", name="Big Ada's foundry hands", kind="foot", at=[8, 3], **{"if": "recruited.founder"}),
            dict(id="r-yak", officer="herder", name="Dorji's yak riders", kind="horse", at=[2, 2.5], **{"if": "recruited.herder"}),
            dict(id="r-reef", officer="reefkeeper", name="Kai's reef keepers", kind="pike", at=[25, 3.5], **{"if": "recruited.reefkeeper"}),
            dict(id="r-rope", officer="haldis", name="Haldis's rope team", kind="pike", at=[9.5, 3.8], **{"if": "recruited.haldis"}),
            dict(id="r-kite", officer="kiteboy", name="Pema's kite flyers", kind="bow", at=[20, 1], unless="glSkyeHome", **{"if": "recruited.kiteboy"}),
            dict(id="r-kites", officer="kiteboy", name="Pema and Skye's kite flyers", kind="bow", at=[20, 1], **{"if": ["recruited.kiteboy", "glSkyeHome"]}),
            # the Critter League: win its third ring and Wren brings the critters; win the last and the Crown's champions come too
            dict(id="r-critters", officer="wren", name="Wren's critters", kind="horse", at=[29, 3.7], level=8, **{"if": "won.tourney.hammer-bout"}),
            dict(id="r-crown", name="The Crown champions", kind="horse", at=[6.4, 3.5], level=10, **{"if": "won.tourney.frost-crown"}),
            dict(id="r-beach", officer="beachkid", name="Hekla's beachcombers", kind="bow", at=[4, 0.8], **{"if": "recruited.beachkid"}),
        ],
        theirs=[
            dict(id="g-foot1", name="Gloam guards", kind="foot", at=[13, 18], officer="warden", level=13),
            dict(id="g-foot2", name="Gloam guards", kind="foot", at=[20, 18], officer="warden", level=13),
            dict(id="g-pikes", name="Grey pikes", kind="pike", at=[16.5, 19.5], officer="warden", level=14),
            dict(id="g-bows", name="Needle crossbows", kind="bow", at=[10, 20], officer="archer", level=13),
            dict(id="g-bows2", name="Needle crossbows", kind="bow", at=[23, 20], officer="archer", level=13, unless="glSkyeHome"),
            dict(id="g-horse", name="Slab riders", kind="horse", at=[28, 19], officer="warden", level=14, unless="glSkyeHome"),
        ],
        plan=[
            dict(at=3, note="The guards cross the channel and climb for the ridge; the pikes follow up the road.", orders=[
                dict(company="g-foot1", via=[16, 14], to=[13, 5]), dict(company="g-foot2", via=[17, 14], to=[20, 5]),
                dict(company="g-pikes", via=[16.5, 14], to=[16.5, 6]), dict(company="g-bows", via=[16, 14], to=[11, 9])]),
            dict(at=18, note="The slab riders sweep round the right outcrop at the camp's flank.", orders=[
                dict(company="g-horse", via=[29, 12], to=[27, 3]), dict(company="g-bows2", via=[17, 14], to=[22, 9])]),
            dict(when="half", note="When the attack stalls, the pikes drive for God Lee himself.", orders=[
                dict(company="g-pikes", to=[16.5, 2])]),
        ],
        stratagems=[
            dict(id="lanterns", name="Seven lanterns", text="The Lantern Council lights seven lanterns along the ridge. Every company in their glow fights braver.",
                 opinions={"hero": "\"Light travels about three hundred thousand kilometres a second. They'll see it before they hear us.\""},
                 effect=power("cheer")),
            dict(id="steam", name="Snooze's steam carts", text="The steam carts roll out and fog the crossing. Anyone fighting at the channel fights slower.",
                 opinions={"hero": "\"Fog at the crossing. They'll have to come through it to reach us.\""},
                 effect=power("slow")),
        ],
        won="The Gloam's army breaks", lost="Pushed back off the ridge",
        wonNote="The way to the Spire is open.", lostNote="Everyone gathers again on the ridge. Try again.",
    ),
}

from tutorials import ARMY as _DRILL  # the drill before the first army battle (tools/godlee/tutorials.py)
ARMIES.update(_DRILL)

import battlefields  # the kingdom battles: a field of its own for every region
battlefields.write(KINGDOM_OURS)
