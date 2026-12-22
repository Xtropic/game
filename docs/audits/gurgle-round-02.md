# FAIL: The Gurgles, round 2 (0 Blockers, 3 Majors, 13 Minors)

Built from afcbfeb. The place can be finished, nothing trapped Lee, and 14 of round 1's 20 items are fixed outright. It is much better than round 1 describes. It fails on three things a child would see, and all three look like small fixes.
Line numbers are avoided because the lines in `tools/godlee/adv_gurgle.py` are very long; search for the quoted text. Pictures are in `audit2-notes/` (contact sheets `s1.jpg` to `s7.jpg`, close-ups `z1.jpg` to `z4.jpg`, `grounds.jpg` with all six maps, single shots in `test-results/`).

## Major

1. **The three best moments happen off the screen.** The words describe things Lee can't see. All in `adv_gurgle.py`; pictures in `s5.jpg`.
   - **Meeting Old Clonk**, `gl-gg-clock`. The talk starts at 21,27, while Lee is still in the entrance passage. "A great brass clock fills the far wall", "The bell opens one eye" and "BUTTON! He's in there!" play over solid rock, two cogs and some soap. The clock (y 8), Clonk (y 17) and Button (x 7) are all out of view.
   - **Clonk's new home**, script `gg.house`. It plays with Lee at the brass wheel, 14,15. Half of Clonk shows at the screen's edge, still in his old bell. The pot never drifts, he never changes over, and Button never swims past.
   - **The ending**, script `gg.finale`. Lee stands at 41,8. Pearl is at 6,12, and Button and his mum are at about 32 to 34, 15 to 16, all out of view. So "puts her nose against his nose" plays over an empty beach. "The old stone door bursts open" plays over a door that is still drawn shut, and the goal line still says "Walk across the bottom and into the cave".
   - Fix: use the new camera step (`{"look": ...}`), which I saw work well at the wheels.
     - Clonk: look at the clock, then Clonk, then Button. Or start the zone higher, at about y 22.
     - Housing: set `housed` before the "CLINK!" line and look at 24,14.
     - Ending: set `done` at the start of the script, stand Pearl near the door for it, and look at 33,15 when Button pops up.
     - `look` returns to Lee after each use, so check that the words come while the camera is still away. It may need a "stay" option.

2. **Anyone who runs never sees the wave.** `gl-gg-clock`, `A.chase(... secs=.2, wait=3)`. This is round 1's item 5, half fixed.
   - Fixed: running wins and walking loses (timings below).
   - Still wrong: when the wave starts, a boy who ran at once is already 16 tiles ahead, and the gap grows to about 20. The screen shows about 8 tiles each side of him. Even if he dithers for 1.5 seconds, it stays out of sight. The soap and socks are only seen by a boy who stands still.
   - Fix: start it sooner and a shade faster, about `wait=1.2, secs=.19`. By my sums a perfect run then wins by about 1.8 seconds instead of 4. Keep `wait=3` for a retry, so it gets kinder. Or show the wave bursting out behind him for a second before he can move. The unit test's "wait more than 2" would need changing. Try it with a pad.

3. **The glowing shells have square boxes of light round them.** This is the same fault as round 1's lanterns, and against the "no halos" rule.
   - See: `z4.jpg` (bottom) and `z2.jpg` (top right). Plainest in `gl-gg-grotto` at 8,15 and 34,11; fainter in the Gullet and the Lake.
   - Fix: take the `_glow` call out of `glowshell()` in `tools/godlee/advart.py`, as was done for the lamp crab. The Grotto's shells already have a map light each.

## Minor

4. **The clock cave's gates look like bits of garden fence standing in open sand.** `gl-gg-clock` 34,12 and 10,12. They read as bars now, but there is clear floor above and below them, so he will try to walk round and hit nothing he can see. See `z4.jpg`. Fix: make the picture fill the gap from rock to rock, or put a stone post at each end. First of the Minors to fix.
5. **Pearl's seals don't add up.** At g72, before the quest is done, she says "Nineteen. All here." and then that Button is missing. Fix: a "Eighteen. There should be nineteen." version until `gurgle.done`.
6. **The browser test no longer checks the ending.** In `tests/e2e/adventure.mjs`, part 6, two `//` comments were put in the middle of lines, so the checks after them never run: the `done` flag, the ending picture, the walk home and "the story hasn't moved". I ran them in my own copy and they pass. Fix: move the comments to the ends of the lines.
7. **Two identical cave mouths side by side once he has finished.** `gl-gg-shore` 36,6 and 41,6. Fix: an open version of the stone door, with its little moon.
8. **There is a red rowing boat beside the blue one the puzzle needs.** `gl-gg-lake` 7,21 and 14,19. The red one does nothing when he tries it. Fix: take it out, or give it a joke.
9. **Props on top of each other.** `gl-gg-gullet`: a stalagmite inside the fishing nets (33 to 35, 27 to 28), coral growing out of the crystals (5,14) and out of a lamp crab (11,16). See `z4.jpg` and `s7.jpg`. Fix: move each two tiles.
10. **Still on the rock's edge.** `gl-gg-grotto`: the yellow shell at 34,11 and the blue crystals at 37,10. Fix: move each up or left one tile.
11. **The glow-worm threads are cut off flat along the top.** `gl-gg-grotto` 2,16; see `z1.jpg`. Fix: a little more room at the top of the `glowthreads` picture.
12. **Lee turns pale and ghostly in the shafts of daylight.** Clearest at `gl-gg-gullet` 8,14 and `gl-gg-store` 16,9; see `z3.jpg`. Fix: draw the shaft fainter, or behind people.
13. **One science line is muddled.** "The water pushes up as hard as the water it's shoved out of the way." Fix: "The water pushes up as hard as the weight of the water it shoves out of the way."
14. **The chase has no music of its own.** Every map plays the slow `gl-mystery` tune, including the sunny beach. I found nothing faster set for the wave. Fix: a faster mood while `rush` is on.
15. **Professor Plunge's joining line at g110** says the ships "take the light out of places", on the beach where Pearl has just said there are none. Read in the file, not played. Fix: "took".
16. **Size.** Unchanged: the maps come to 54 screens, but much of the caves is solid rock. I wouldn't hold it back for this.

## Round 1's 20 items

| # | Now | # | Now |
|---|---|---|---|
| 1 low tide looks like water | Fixed on all six maps | 11 flat coral | Fixed |
| 2 lower clock gate | Fixed; walked through it after finishing | 12 things in rock | Mostly (item 10) |
| 3 wrong girl | Fixed | 13 side gates | Half (item 4) |
| 4 lantern grid | Fixed on crabs, but shells have it (item 3) | 14 keyhole gates | Fixed |
| 5 the wave | Half (item 2) | 15 dull lake shore | Better; still the plainest stretch |
| 6 same crab fights | Fixed: key hat, Barnacle Bill, pink soapy crabs, each with its own moves | 16 thin beach | Fixed: camp and ten seals |
| 7 stone door | Fixed while shut (item 7 for after) | 17 "sleep at home" | Fixed; mentions the camp fire |
| 8 Wick | Fixed: small, dark, then lit | 18 Clonk's bell | Better; still sits high |
| 9 late lines | Fixed for g12, g32 and g110; new slip at g72 (item 5) | 19 starfish on Pearl | Fixed |
| 10 "Knock him up" | Fixed | 20 size | Unchanged (item 16) |

## What I did and saw

| Check | Result |
|---|---|
| Breakers | Played all six parts with real key presses: all passed, with no page errors. Reloaded the page in the middle of the wave: he came back in the same spot and could still finish. The unit tests passed (6 of 6). |
| The wave | Timed in game seconds. Running at once: out after 7.2, when the wave needs about 11.2. Starting 1.5 seconds late: out after about 8.5. Walking: caught just before the last turn. Standing still: caught, washed back, kind words, tries again. The hop over the stones works, and the wave waits during it. |
| Camera at the wheels | Filmed at the first beach wheel. It slides over, the water fades away in view, and it comes back after about two seconds. It doesn't repeat the second time. |
| Fights | Key crabs, wreck, soapy crabs and Clonk were each won first time by the game's auto battle with auto timing (19 to 34 seconds). |
| The way | The goal line gave a sensible next step everywhere except during the ending (item 1). |
| Looks | All six maps look different side by side. The Grotto is the darkest, and that is its lamp puzzle. |
| Words, story, family | Read every line in the content file. No hint about Kade or later events. Only Lee and Charlee fight. Facts are sound apart from item 13. |
| Speed and privacy | Ground pictures are 314 to 497 KB. I found no private paths or email addresses in the Gurgles files I searched. I did not go through the whole branch. |

## What I couldn't check

- I can't hear sound or music. No Xbox pad was used, and there is no graphics card, so stutter on the TV is unknown.
- I didn't play it in one unbroken go: parts 2 to 6 start from set flags.
- I didn't lose a fight on purpose this round, fight with bad timing, or play the harder late-story versions.
- I filmed the camera at the first beach wheel only. The other wheels worked, but I didn't watch their camera moves.
- I didn't hear Old Salt's late lines in the game; I read them in the file.

## Three changes that would make it most fun

1. **Show the big moments.** Let him watch the pot bob across, Clonk pop out pink and climb in, and Button shoot off to his mum.
2. **Put the wave on his heels.** Have it burst through the wall behind him, stay just at the edge of the screen, and give it fast music.
3. **Let him play with Button at the end.** For example, Button follows him along the beach, or noses a fish out of a rock pool as a present.
