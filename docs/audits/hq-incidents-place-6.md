# Lighthouse incidents: place audit 8 (patrol and spoon)

Build: aud16 (2595a042), all four challenges, 1920x1080, faked Xbox pad.

| Part | Result |
|---|---|
| Perrin and the patrol, challenge | **PASS** |
| The spoon, challenge | **PASS** |
| Escape: Marnie's lines (one look) | in order |

No Blockers, no Majors, no page errors. Both of the last audit's Majors are fixed. Pictures: ``.

## Ranked faults (all Minor)
1. **Patrol: from straight below on column 12, Perrin squeezes between Lee and Charlee.** `gl-hq-cove`, Lee at (12,6), Charlee at (12,7).
   - He runs along (12,7), over Charlee, and his head covers Lee's boots for a moment. Then he stands clear at (13,5). `sB-02`, `sB-03`.
   - Not Major: he passes below Lee, not through him, it is over in under a second, and nothing is hidden during the lines. From the left it is clean.
   - Fix, `hqchallenges.py`, the column 12 route only: `(11, 9), (12, 9), (13, 7), (13, 5)`, round the right-hand end of the log and up the empty column. Those tiles are clear on the map, but I have not seen it run.
2. **Patrol: the corporal brushes the tall trooper as he sets off**, between (14,8) and (19,10). `jet-02`. It looks like a scramble; I would leave it.
3. **Patrol: "They've all gone. Come on!" is said with Perrin off screen.** The camera is still on the troopers, then returns to Lee. `jet-09`. Fix: look back at (10,8) before the line, as the ending now does.
4. **Patrol: in the cottage Charlee stands inside Perrin**, Lee at (2,4), Perrin at (3,4). `L-12`, `U-11`. Fix: put Perrin at (4,4), if it is clear of the table.
5. **Spoon: Mr Peck looks about fifteen**, a barefoot Tidewhistler lad in a straw hat holding up a big shell. The name and "it was giving me a headache" sound older. `sp0`. Fix, only if wanted: a grey moustache.
6. **Spoon: he covers part of whoever is above or below him**, and Lee covers him from below. `sp-peck`, `sp-peck2`. Known, and the same all over the headland.
7. **Escape: spoken to a second time, Marnie says "They're OUT! Five of my lodgers!" and hands over the bag again.** Fix: once she has given the bag, only the "Two on the headland" and "Watch" lines.
8. **Known, still there:** Perrin shares Bjarki's drawing (Bjarki is an Emberglen recruit with no place at the lighthouse; Perrin is grey here); Mrs Reddaway's ankles are still purple; Perrin hides in front of the rock and the log.

## What I did
**Patrol**
- Jetty sound: the corporal, the tall one and the tired one run in turn to (19,10), (20,11), (21,10). Nobody blinks, doubles or goes missing; the lanterns go out.
- Six endings, all from play or a menu save made after the jetty sound:

| Lee comes in | Plan | Perrin ends at |
|---|---|---|
| (12,6) from the left | stay, sent | (13,5) |
| (12,6) from below | sent | (13,5), see fault 1 |
| (13,6) from below | stay, sent | (11,6) |
| (13,6) from the right | stay | (11,6) |

- "From the right" means along row 7 and then up: the net fills (14,6).
- Every time: he never went through Lee, he stayed for his line, the camera showed all three troopers for both crab lines and came back, then daylight and the right ending (Nan's fire, or the empty beach and glove).
- Caught at the rocks, twice: back to (6,8), with the second, shorter line. Caught by the tunnel: back to the log.
- Slipped away from the rocks and from the log: daylight in the cellar, dusk again on return, right place, and it could be carried on.
- After the jetty sound: a menu save loaded, and the page reloaded. Both kept the troopers, Perrin and the dusk. The screen is plain dark for a second or so while the picture loads.
- Left until g70: daylight, Perrin gone home, patrol flags cleared. At g110 the beach is bright and empty, with only the chalk writing, which reads properly.

**Spoon**
- Mr Peck is the right size, feet on the ground. I put him beside all 43 recruit figures and three more lighthouse people: he matches none.
- Took sides up to three signs: Snooze and the Mayor would not talk, Mr Peck would not go first, all three signs could be read, and a fourth try made it no worse.
- Mended it: Gilda's sign, then Mr Peck's and the chalk line. Heard Gilda and Snooze, then Mr Peck and the Mayor. The third choice only came after both. The board went up at (17,8) and reads properly; signs, Gilda and Mr Peck gone.

**Escape**
- Pot caught first, then Marnie: "They're OUT!", "You've caught one already? Good lad!", where the rest are, the bag, "Watch what they're doing". Sensible.

## Not checked
- Stage, buildings and earlier incidents were set with flags, and g70 and g110 were jumped to.
- (12,6) from below on "stay", and (13,6) from the right on "sent" (each played on the other plan; the scene is shared).
- After g70 I did not look at the beach before g110. The patrol with other friends in the party.
- Real pad, TV, sound, voices, smoothness (software drawing here, about a second a frame while taking pictures).
- The rest of the escape, the larder, the other spoon endings, the gentle versions, and any fresh story, fact, privacy or file-size check.

## Three changes for the most fun
1. Draw the crab: a real one on the sand in front of the troopers for their two lines.
2. Let the troopers bump into each other when they stop, with a clank.
3. A gull pecking at the chalk line.
