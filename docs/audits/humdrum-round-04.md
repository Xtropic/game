# The Humdrums, check of round 3's list: PASS

**0 Blockers, 0 Majors, 3 Minors.** I played the Great Hollow from the walk in to the finale, at g21 and again at g110. Files starting `h21-` and `h110-` are full names.

| Round 3 | Now |
|---|---|
| **M1** Zimba unseen in her finale | **Fixed at both stages.** She stands on the ledge from the first line. At g110 she's there until the "new friend" card (`h21-ride-07.jpg`, `h110-ride-07.jpg` to `-17.jpg`) |
| 1 Riding looks like standing | **Improved.** The shadow has left their feet and lies well below, but see Minor 1 |
| 2 Goal on the high shelf | **Fixed.** "Pull the Great Shutter open!" It survives a save and load, and goes back to the old goal if he climbs down |
| 3 Thrum's head cut off on landing | **Not fixed** (Minor 2) |
| 4 Text box covers Lee | **Fixed enough.** It only touches his boots (`h21-hum-03.jpg`) |
| 5 Loading opens both shutters | **Not fixed.** Harmless |

Nothing in the Great Hollow has been broken: the wind to the island, the fight, both shutters, the lift, climbing down and going up again, the hum, the treasure and the ride all work. The rope ladder now lands at 26,15, beside the nest, and Lee can walk on from there.

## Minors

1. **The new shadow is hard to see.** It is very faint, and on the long rides it falls almost at the bottom of the screen, so the eye doesn't join it to Lee (`adventure-humdrum-h21-air-island.jpg`, `h21-ride-05air.jpg`; close up in `c9.jpg`). *Fix:* in `src/world/exploreScene.ts` near line 1506, keep it a little darker and cap how far it drops, at about two tiles.
2. **Thrum's head is still cut off when Lee lands.** `gl-hd-hollow` 18,15: the screen stops at his eye (`adventure-humdrum-h21-island.jpg`).
3. **Pardon loses his name.** `gl-hd-wool` 38,15. The same cause and the same fix as Psst, Minor 3 above.

**Not checked:** music by ear, a real pad and TV, and the other five maps, apart from Pardon and the views on the ride home. At g110 I gave Lee extra levels.

My scripts are `/home/user/audit4/tests/e2e/audit-mw.mjs`, `audit-hd4.mjs`, `audit-or.mjs` and `audit-q.mjs`, all uncommitted. Some print FAIL because of mistakes in my own steps, not the game.
