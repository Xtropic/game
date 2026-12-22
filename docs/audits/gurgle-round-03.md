# PASS: The Gurgles, round 3 (0 Blockers, 0 Majors, 9 Minors)

Built from 3f50c807. I played it in one unbroken go with real key presses, from Old Salt on the harbour to the treasure and home again. Nothing trapped Lee and nothing broke. Round 2's three Majors are fixed, and the new scenes are the best thing in the place. What is left is polish. Do Minor 1 first, because it muddles the tide idea the whole place is built on.

Pictures are in `audit3-notes/`: `a1` to `a5` (every map), `b1` to `b3` (the full play), `c1` and `c2` (the new scenes), `c3` (the wave), `c5` (rowing).

## Minor, worst first

1. **The sunken wreck is never under water.** `gl-gg-lake`, wreck at 24,23; `adv_gurgle.py`, `m.prop("made/wreck", ...)`.
   - What: at high tide it sits on top of the lake, dry and in full colour, while the goal line says "The wreck is under water". It looks like a second boat he could row to. The big corals (17,23 and 35,12) do the same. The shells and stepping stones on the bottom do show through the water properly.
   - See: `c5.jpg`, rowing across. The wheel's camera looks at 24,17, so the wreck's top should be in that shot too.
   - Fix: at tide 1 and 2, draw a faded, bluish wreck, or only the mast sticking out, using two `when` pictures. Do the same for the corals, or show them only at low tide.
2. **The reunion is told but not shown.** `gl-gg-shore`, script `gg.finale`. The camera now goes to the right place, but "She just goes to him, as fast as she can go" plays while the mum stays still at 32,15, with Button already beside her. Fix: start Button out in the sea and use the new floating move to bring him in, then move her to him.
3. **Pearl shouts "LEE!" from behind the speech box.** Same script: Pearl is at 39,11 and Lee at 41,8, so the box covers her for the first two lines (`c2.jpg`, end-26 and end-27). Fix: stand her at 38,9 or 40,9 and the Professor one tile further off, or move the camera first.
4. **After one ducking, a boy who runs well doesn't see the wave again.** `gl-gg-clock`, the second `A.chase` (`secs=.22, wait=3.5, heel=0`). It was 12 to 21 tiles behind a brisk run. That is kind, and I would keep it kind. Fix: `heel=10`, which keeps it just off the screen, or `heel=8`, which lets him glimpse it. Time it again afterwards.
5. **One science line needs a word more.** The game says the water "takes nearly all the weight of that bell". Water alone takes only about a ninth of the weight of solid bronze. Trapped air is what would do it. `gurgle-clonk`, "He's snug in the water", and `gurgle-prof5`, "the water's holding it up for him". Fix: "There's air trapped in that bell, and the water's holding it up."
6. **Blue slivers along a flat floor.** `gl-gg-lake`, both sides of the quay, x 40 to 43, y 11 to 19. They look like torn paper, and the right-hand row has no drop beside it (`a3.jpg`, lake-2-45-15). Fix: no cliff edge where the ledge meets ordinary floor.
7. **A plain green slab beside the beach.** `gl-gg-shore`, x 44 and beyond, y 5 to 16. It looks like a lawn he could walk on, but nothing lets him, and it fills a third of the ending's picture. Fix: a rock edge down that side and a few bushes or tufts.
8. **Things touching or overlapping.**
   - `gl-gg-shore`: the seal at 40,14 sits against the rock pool at 38,14. On Button's second swim he passes over the rock and seal at 33 to 34, 20 (`c2.jpg`, rail-49).
   - `gl-gg-gullet`: the Professor at 30,27 stands behind the net's post at 30,28.
   - `gl-gg-clock`: the barrels at 40,11 hang over the rock's edge.
   - `gl-gg-grotto`: the glow-worm threads at 12,15 hang across the dots on the Moon picture, which are the clue. Fix that one first: make the threads about 2 tiles wide so they stop before the picture.
9. **Two seal lines don't match the picture.** `gurgle-sealmum`: "Button's chin on her back" (he is a tile away), and from g72 "All the seals are lying in a ring" (they are where they always were). Fix: "with Button beside her", and "All the seals have shuffled in close".

## Round 2's 16 items

| # | Now | How I checked |
|---|---|---|
| 1 big moments off screen | Fixed (small leftovers: 2 and 3 above) | Photographed every line of all three scenes |
| 2 the wave unseen | Fixed on the first try | Timed, see below |
| 3 boxes round shells | Fixed | Looked at every shell in the Grotto, Gullet and Lake |
| 4 side gates | Fixed: stone posts, rock to rock | Looked |
| 5 nineteen seals | Fixed | Read; saw the g72 line in the game |
| 6 test skipped the ending | Fixed: those checks run and pass | Ran it |
| 7 twin cave mouths | Fixed: open door with its moon | Looked |
| 8 red boat by the blue one | Fixed: gone from the lake | Looked |
| 9 props on props | Fixed as listed; others in 8 above | Looked |
| 10 on the rock's edge | Fixed | Looked |
| 11 threads cut off flat | Fixed | Looked close up |
| 12 ghostly Lee in sunbeams | Fixed; he only brightens slightly | Looked |
| 13 floating line | Fixed | Read in the game |
| 14 chase music | Fixed: the game switches to `skirmish` while the wave is running | Read from the running game, not heard |
| 15 Plunge's joining line | Fixed ("took") | Read in the file |
| 16 size | Left alone, as agreed | - |

## What I did and saw

**1. Breakers.** The full play passed every step; its only complaint was the expected missing voice file. The unit tests passed (6 of 6). I saved and reloaded in these places, and each time he came back to the same tile with everything as he left it, and could carry on:

| Where | Result |
|---|---|
| On the stepping stones at half tide | Walked on and got the oars |
| Boat on the far side, at high and then low tide | Boat still there; rowed back |
| Third rotten plank, then past the last one | Fallen planks stayed down; still walked out |
| Crate part way, twice, and on its slab | Finished the puzzle |
| Crate stuck against the bottom wall, dry and flooded | Leaving and coming back reset it |
| Before the pot scene | Same spot, same tide |
| During the wave: at the start, and past the stones | Wave starts again; he got out |
| After the ending | Nothing repeats; the stone door works |

I also lost the Clonk fight on purpose. It says "Bonked by a bell", then starts again with full health.

**2. The way.** The goal line gave a sensible next step throughout. The needle and "RUN!" are clear.

**3. Looks.** Side by side, all six maps are different: gold beach, pink Gullet, blue lake, purple Grotto, wooden Store, teal clock cave. Only the Grotto is dark, and that is its lamp puzzle. The new rock looks like rock, with no checks. The new crabs and seals are charming, and the four kinds of crab are easy to tell apart. I saw no halos.

**4 and 5. Words and story.** I read every line in the content file. British English, funny in the right places, quiet in the right places. Nothing hints at Kade or later events. Facts hold apart from item 5.

**6. Play.** The first try at the wave, timed with an in-page pilot:

| How he runs | Result | Wave behind him |
|---|---|---|
| At once, no stops | Out in 6.1 seconds | 7 to 13 tiles |
| 0.5 seconds late, brief stop at each turn | Out in 7.8 | 6 to 9 |
| 1 second late, 0.15 seconds at each turn | Out in 9.0 | 4 to 11 |
| 1.5 seconds late, 0.25 at each turn | Caught by the stones | under 1 at the end |
| Second try: 2.5 seconds late, 0.4 at each turn | Out in 12.7 | under 1 to 16 |

That is well judged: exciting, fair and forgiving. The game's auto battle won the four fights first time (21 to 26 seconds).

**7. Family rules.** Only Lee and Charlee fight. Nothing is frightening.

**8. Speed.** Ground pictures are 270 to 480 KB.

**9. Privacy.** I searched this round's changed text files for home folders, email addresses and passwords and found none. The two new paintings carry no camera or location details.

## What I couldn't check

- **One freeze I can't explain.** In one run the browser stopped drawing part way through a crate push, just after a reload, with a second browser running. Three more runs of the same push were fine and no error was recorded. Even my test's own frame counter seemed to stop, which points at the overloaded test browser, not the game. If a freeze is ever seen on the TV, start there.
- After a reload the picture took about three seconds to appear on this machine, and the wave's clock was already running. In the real game the title screen comes first and should hide this. I didn't test that.
- I can't hear anything, had no Xbox pad and no graphics card. Stutter on the TV is unknown.
- I didn't play the harder late-story fights, or fight by hand with poor timing.
- I read the other grey-ship lines and Plunge's joining in the file only.

## Three changes that would make it most fun

1. **Let the lake swallow the wreck.** Watching the mast sink out of sight, and come back dripping, is the tide idea at its best (Minor 1).
2. **Show the reunion.** Button swims in, his mum flops down the sand, nose to nose. The moving pictures already exist (Minor 2).
3. **Make Button's game a game.** He brings a present once and then only swims. Let him fetch something three times, a sillier thing each time, or have Lee throw a ball of seaweed for him.
