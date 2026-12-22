# FAIL: The Gurgles, round 1 (0 Blockers, 6 Majors, 14 Minors)

Built from baafc41. Nothing I did trapped Lee, and the whole place can be finished. The six maps look properly different and bright. It fails on six things a child would notice, and most are small fixes.
Line references are to `tools/godlee/adv_gurgle.py` unless another file is named. Pictures are in `audit1-notes/` (`pics/`, `test-results/`).

## Major

1. **Low tide still looks like water.** The whole place depends on seeing whether the tide is in or out, but the drained floors are painted blue or teal.
   - Worst: `gl-gg-clock`, pool round 22,17. The game says Clonk's bell has dropped "onto the stone", and the fight says "Out of the water", while he sits on bright turquoise. Also `gl-gg-grotto` basin 15,23 (dark blue, Lee seems to stand in deep water), `gl-gg-gullet` low tunnel 7,20 to 15,27, and `gl-gg-lake`.
   - See: `test-results/adventure-gurgle-low.jpg`, `test-results/fight-clonk.jpg`, `pics/GR-2-15_23.jpg`, `pics/GU-5-13_31.jpg`. The Shore and the Soap Store get it right (grey-green mud).
   - Fix: change `bed=` in the four `A.cave(...)` calls (Clock 4fb0b8, Grotto 5a78c0, Gullet 5fb4ac, Lake 74c8bc) to wet sand or mud in each map's own tint, then repaint. Small puddles would help.

2. **The clock cave's lower gate is shut for ever once he has taken the treasure.** `gl-gg-clock` 21,31 and 22,31. After the place is finished it still says "Water is boiling up through the lower gate. Not that way!", with no water there. So the "quick way back in" leads only to the clock cave; to reach anything he missed in the Store or Grotto he must walk in the long way through the Gullet.
   - See: finish, go in at `gl-gg-shore` 41,6, walk down to 21,31. I did this at g8 and at g110.
   - Fix: the door uses `when={"not": F("rush")}`. Open it again once `gurgle.done` is set. The unit test misses this, because he can still get out another way.

3. **The first goal line describes the wrong girl.** "Talk to the girl in the yellow jumper." Pearl wears a green jumper and a grey hat. `gl-gg-shore` 6,12, line 80. See `test-results` picture 01-shore in the worktree.
   - Fix: "the girl in the green jumper", or recolour Pearl.

4. **Lamp crabs have a square yellow grid round their lanterns.** It is plain at TV size in the fights, against the "no halos" rule.
   - See: `pics/crab-zoom.jpg`, `test-results/fight-keycrabs.jpg`. Picture `gl-lampcrab`, drawn by `lampcrab()` in `tools/godlee/advart.py` (line 318).
   - Fix: take out the `_glow` call there and let the map's own light do it. I didn't trace exactly what makes the grid, so check the picture again afterwards.

5. **The narrow escape isn't narrow.** The way out is 40 tiles. Running takes about 6 seconds and walking about 11, but the wave needs about 20 to reach the door. He can stroll out and never see it. Only standing still gets him caught (that works, and it is kind).
   - Where: `A.chase(... secs=.36, wait=5)`, `gl-gg-clock`. Worked out from the map and the game's speeds; my own run took under 9 seconds and was never threatened.
   - Fix: try about `secs=.19, wait=2.5`, so a run wins by about 4 seconds and a walk just loses. Test with a pad.

6. **Three of the four fights are the same fight.** The key crabs, the wreck and the soapy crabs all use one picture and the same two moves (`nip`, `c.pinch`).
   - The words promise things that aren't drawn: a crab wearing an iron key as a hat, crabs skidding on pink soap, a "Very clean crab", a "Big lamp crab" the same size as the rest.
   - Fix: draw the key on one; tint the soapy ones pink with bubbles and give them a slippery move; make the wreck's big crab bigger, with a move of its own.

## Minor

7. **The shut stone door looks like an open cave.** `gl-gg-shore` 41,6 has the same black arch as the real cave mouth beside it (36,6), but the words say "shut tight" with a little moon carved over it. Fix: a shut-door picture until `gurgle.done`. First of the Minors to fix.
8. **"A very small lamp crab" is the same size as the others and already lit,** though the words say its light has gone out and it climbs onto his boot. `gl-gg-grotto` 35,9. Fix: a figure about half the size, unlit until he helps.
9. **Late in the story, Pearl's first talk contradicts itself.** At g110 she says there have been no ships for nine nights, then "You're Lee! You're the one with the rocket!", then that Button, three weeks old, went after the star, which fell long before. Old Salt's lines have the same star trouble. Fix: a late version of both.
10. **"Knock him up, soak him, zap him!"** (Clonk's fight). "Knock up" has a rude meaning in British English. Fix: "Bounce him up".
11. **All the coral is cut off flat at both sides.** `coral()` in `advart.py`, line 439; clear in `pics/GU-2-9_17.jpg`. Fix: a wider canvas or shorter branches.
12. **Things standing in rock.** The glow-worm star at `gl-gg-grotto` 5,17 is in solid rock below the path while the threads hang above it. Glow shells at 8,16 and 23,25 and coral at `gl-gg-gullet` 12,18 sit on the wall's edge. Fix: move each a tile.
13. **Side-on gates look like a black pole,** and run up over the cliff. `gl-gg-clock` 10,12, 34,12 and 36,18. "Iron bars" doesn't read as bars. Fix: a wider barred picture that stops at the opening.
14. **The Soap Store gate shows a big keyhole,** and a child will look for a key. The words say it has no handle and needs a weight. `gl-gg-store` 16,6. The Grotto's "gate with no keyhole" (28,14) uses the same gate picture. Fix: a gate picture without a lock.
15. **The sleeping lake's near shore is a big plain grey floor.** `gl-gg-lake`, x 3 to 13, y 12 to 28: the dullest stretch in the place. Fix: warmer sand, some coral and shells.
16. **The beach is thin in the middle,** with props dotted about singly. `gl-gg-shore`, x 2 to 22. Fix: group them into a wreckers' camp and add a few seals: Pearl counts nineteen and only one is there.
17. **After a fight the screen says to sleep in a bed at home,** though a healing fire is here. Fix: mention the fire while in an adventure place.
18. **Clonk's bell sits on his head like a hat,** with a dead straight bottom edge, so "jammed in it" doesn't show. Already on the pictures-wanted list.
19. **A starfish is stuck behind Pearl's leg,** `gl-gg-shore` 6.4,12.2. Fix: move it.
20. **Size.** The maps come to 54 screens, but only about 22 are open floor or water, against a brief of at least 25. Much of the caves is solid rock. I wouldn't hold it back for this.

## What I did and saw

| Check | Result |
|---|---|
| Breakers | Played every map, in parts, with real key presses. Also: left half way and came back, dropped down ledges, jammed the crate and saw it reset, crossed the planks and tried to go back, tried the wheel before the clock ran, tried half tide on Clonk, reloaded with the clock running, during the wave and after the end. No traps, nothing lost, no page errors in the runs that finished. The unit tests passed (6 of 6), covering 2,566 situations. |
| Losing | Mashing one button lost to the key crabs and to Clonk. Against the crabs, "try again" worked and he won next time. |
| Late game, g110 | Opening talk, first fight, Clonk, the wave, the ending and Professor Plunge joining all worked. |
| The way | The goal line and needle always gave a next step. Only the first one is wrong (3). |
| Puzzles | They teach, twist and combine well. The half-tide lake and the copper pot are the best ideas here. |
| Words and facts | Read every line in the content file. Found no false facts: tides, limpets, glow-worms, hermit crabs, seals and the soap tax are sound. The bats "sleep all winter", so keep the season wintry. |
| Story and family | All four thread answers are there. No hint about Kade or what comes later. No family member fights except Lee. |
| Speed and privacy | Ground pictures are 317 to 477 KB. I saw nothing private in the Gurgles files; I did not go through the whole branch. |

## What I couldn't check

- Sound and music: I can't hear them. No Xbox pad, and no real TV-speed drawing (no graphics card), so stutter is unknown.
- I didn't play it in one unbroken go. Parts 2 to 6 started from set flags, as the builder's own test does.
- Late fights were not balanced against a real save. Two were tried: the key crabs at level 3 (won with the game's auto battle and timing) and Clonk at level 23 (won by mashing). The late wreck and soap fights weren't played.
- I didn't look at the wreck fight itself at full size; it uses the same crab picture.

## Three changes that would make it most fun

1. **Make the wave a real chase:** close behind him, roaring, with soap, trousers and the Professor's hat tumbling in it, and one quick hop on the way.
2. **Make each crab fight its own joke:** the key-hat crab hides behind its friends, the wreck crab ducks into its lantern, and the soapy ones slide about and swap places.
3. **Let him see the tide work:** a two-second look across the cave as the water drains or floods, with rafts lifting, crates bobbing and little crabs running for it.
