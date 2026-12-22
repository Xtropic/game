# The Humdrums, audit round 3: FAIL

**0 Blockers, 1 Major, 5 Minors.** Commit 07e6fbd, the ready-made build. All three of round 2's Majors are fixed. The one new Major was there before and round 2 missed it: Zimba can't be seen in her own finale. It needs a one-word change. I found no way to get stuck.

Content is in `tools/godlee/adv_humdrum.py`. Tiles are x,y. Pictures are in `test-results/` (not committed).

## Round 2's Majors

| Round 2 | Now |
|---|---|
| M1 Lee hidden behind Thrum at take-off | **Fixed.** The wind is now at 18-19,12, left of the nest. Lee and Charlee are in full view at 18,13 and 19,13, and the lift lands them at 18,3 (`adventure-humdrum-aug110-under-18.jpg`, `-under-19.jpg`) |
| M2 Thrum's entrance off the screen | **Fixed.** The view slides up as the scene starts, and all of Thrum is in the picture while he lifts his head and calls. It comes back to Lee for his last line (`adventure-humdrum-au-reveal-00.jpg` to `-06.jpg`) |
| M3 Thrum's picture damaged | **Fixed.** Clean cream horns and an even blue coat, on the map and in the fight. The stray lines have gone (`adventure-humdrum-au-fight.jpg`) |

## Major

**M1. Zimba isn't there in her own finale.** `gl-hd-step`, script `hd.finale`.
- *See it:* finish the place and ride home. "Zimba is there already. She's puffing. She holds up one finger. Listen." Nobody is on the ledge. She speaks, blows her nose and hands over her savings sock, all unseen. Then she pops into place at 31,11 near the end. Pictures: `adventure-humdrum-au-home-00.jpg`, `-03`, `-06` (nobody), `-09` (there she is).
- *Late in the game it is worse:* at g110 she joins the lighthouse in that same scene, so she is never seen in it at all (`adventure-humdrum-aug110-home-00.jpg`, `-06`).
- *Why:* `zimba5` appears only when `humdrum.done` is set, and the scene sets that near its end. The first Zimba has long gone.
- *Fix:* show `zimba5` from `humdrum.out` instead of `humdrum.done`. The Muddlewood already does this with Barnaby Twig.

## Minors

1. **Riding home still looks like standing on the ground.** Charlee now flies beside Lee, which is much better. But both have a shadow right under their feet, and they pass over the paths at walking height. Lift them, and put small shadows well below. (`adventure-humdrum-au-ride-0.jpg` to `-2.jpg`)
2. **The goal is out of date on the high shelf.** `gl-hd-hollow` 18,3: Lee is standing next to the Great Shutter, and it still says "From the island, let them lift Lee to the Great Shutter". Add "Pull the Great Shutter open!" for when he is up there.
3. **When he lands on the island, the top of Thrum's head is still cut off.** At 18,15 the screen stops at his eye. It comes right as soon as Lee talks to him.
4. **The text box covers Lee** while the mountain hums, because the view is held on Thrum. Look one or two tiles lower.
5. **Saving and loading opens both shutters.** After Thrum sits down they are shut, and Lee is told to open them. Loading a save there skips that job. It can't trap him.

## What I played

- **The Great Hollow, start to finish, at g21 and again at g110:** the walk in, the reveal, the two winds, the island, "Not yet", the fight, both shutters, the lift, the Great Shutter, the hum, the treasure, the ride and the finale. After "Not yet" and after the fight the view goes back to Lee.
- **Save and load** on the island before the fight, on the island after it, with both shutters open, on the shelf, and after the hum. Each time he came back to the same tile and could go on.
- **The Pipe Peaks:** all four flights (33,17 to 33,11; 9,17 to 9,11; 18,9 to 26,9; 26,11 to 23,13). Charlee flies beside Lee on each, and both land properly.
- The builder's own parts 2 and 6 passed, with real fights.

## What I could not check

- Music by ear, or speed on a real TV with a real pad.
- In my own runs I cut Thrum's health to save time. The builder's part 6 won the full fight in about 30 seconds on auto.
- The other rooms, which I was told not to redo. I read the new code for the goals, Pardon's name and Zimba's lines after the war, but didn't play them.
- My script `tests/e2e/audit-hd.mjs` prints FAIL. That is a mistake in it: it looks for the ladder on the shelf after Lee has already come down.
