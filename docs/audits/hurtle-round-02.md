# Hurtlestone Mine, audit round 2 (build 17086454): FAIL

1 Blocker, 3 Majors, 11 Minors. The place is bright, funny and hard to break, but the ride home, which is the ending, can freeze the game.

## Blocker
1. **The ride home can freeze for good, so the quest can't finish.** `src/world/exploreScene.ts`, `roll()` and `rollOn()` (1477-1500). In 7 plain rides from the Summit, 5 froze (2 at
   Wheelwater, 2 at the Copper Falls, 1 somewhere before the Falls) with "TypeError: Cannot set properties of null (setting 'x')" in `rollOn`. Lee stands on the track, no button works, and the game must be closed. It reopens
   beside Winnie at the Summit with `hurtle.done` unset, and can freeze again. With the pictures slowed by 1.2 s it froze (1 of 1); with all six maps visited first it was fine (1 of 1).
   That is probably why the builder's own test passes: it has just come through those maps. *When Lee meets it:* he opens a saved game at the Summit, or rides after the browser has dropped the pictures. The Express down uses the same script.
   *Cause (read from the code):* `roll()` keeps the cart's sprite; when a new map's painting finishes loading, `refresh()` destroys every sprite and makes new ones; the next frame moves the dead one.
   *How to see it:* start a fresh browser at gl-hs-weigh 24,24 with `hurtle.beat` and `hurtle.prize`, and say "We're ready to go!".
   *Smallest fix:* keep `who` in `this.rail` and look the sprite up in `this.shown` every frame. Add a browser test that starts at the Summit with slowed pictures.

## Major
2. **The slide looks exactly like a bridge** (gl-hs-glitter, tiles 18-23,26; `made/slide`). A flat purple walkway with rails lies right across the river, near where Lee comes in, in a map whose whole
   puzzle is "there is no bridge". I walked into it from the west: he just stops, with no message. *Fix:* draw it as a wet, sloping chute (high on the east, blue, a splash at the bottom), and add something to
   look at on the west end: "Too slippery to climb. It only goes one way."
3. **The stone block and the plate it goes on are nearly the same picture** (gl-hs-wheel, block 34,24, plate 37,20). Both are flat grey squares with a "1"; only a thin yellow line differs. The goal says "push the stone block
   onto the square plate", and a seven-year-old can't tell which is which. *Fix:* give the block a front face and height (it should look like a stone cube), and take the number off the plate or sink it in the grass.
4. **Coming back half way gives the wrong goal in two maps.** Every map is put back when he walks in, but the goal line only knows the first visit.
   - gl-hs-glitter: free Magnus, slide back, leave by the west door, return. Goal: "Magnus is out! Talk to him by the haystack." But the bridge is gone and he must do the ledge, both points and the bell again. Nothing says so.
     The same for "On up to the Summit" once `hurtle.magnus` is set.
   - gl-hs-green: "The gate's open! Over the bridge and through it", with no bridge.
   *Fix:* put the "free/magnus" and "gate3" aims behind `far5`/`far3` or "the cart is a bridge", so the ordinary puzzle hints show first on the near side. Kinder still: once solved, let the cart start as the bridge.

## Minor
5. **Winnie in the Hollow is stuck in the past** (`winnie-glitter`): after the whole place is finished she still says "HE STOPPED! Go and talk to him, he's over by the haystack!", and he isn't there. *Fix:* a line for `magnus`, and one for `done`.
6. **Levers and cart rides aren't saved by themselves.** Pull a lever or ride to the high ledge, wait, close, reopen: he is back at the last place somebody spoke (seen twice in the Hollow). Never stuck, and a save from the menu keeps everything,
   but he loses steps. `update()` returns for a rail, glide or open box before it sets `sceneRan`. *Fix:* set `pendingAuto` when a ride or a choice ends.
7. **The last puzzle is the easiest.** It starts at six and four; one pull of the second lever makes eight, and there are only four answers. *Fix:* start both levers wrong (three and four), or add a third pair of chutes.
8. **The goal line solves the puzzles.** In the Falls and the Hollow it names each lever in turn, and at the Meadow it gives away the trick ("Turn the river back to the wheel, THEN ride") before he has tried. *Fix:* say the aim first, the lever only after a wrong try.
9. **Summit dressing** (gl-hs-weigh): a tiled floor with ruler-straight edges lies on the snow, with ghosts of flowers showing through; the strongroom's tiles run over the rock; bunting hangs across the first lever (9,20) and across Lee.
   *Fix:* no flowers under tiles, a snowy edge, move that bunting.
10. **The Express at the Summit stands on bare snow** (18,25), with no rails. Round 1 fixed this only at the Halt. *Fix:* a short siding.
11. **Cliff ends are cut dead straight** where a passage meets a wide floor: gl-hs-weigh 3,18; gl-hs-green 3,17 and 22-24,18; gl-hs-glitter 22,4. *Fix:* round those corners.
12. **Why did the carts start last week?** Winnie asks, "nobody knows", and after thirty years it is never answered. *Fix:* one line from Magnus or the Weighmaster: when Clanghammer's great engine woke up, the ropes began to pull again. It would tie the place to Lee's own story.
13. **Four fights have the same shape:** two small ones and a big one behind, on all four maps. *Fix:* one of them different, say a single beetle, or birds that leave one by one.
14. **Two facts to tighten.** "Most of the sand on a beach is quartz": true of most beaches, not all, so "on most beaches". "Copper's one of the only metals..." reads better as "one of the few metals".
15. **Not placed yet:** nobody met earlier sends Lee (Snooze's line is waiting in `docs/threads/hurtle.md`), so today only a signpost does.

## Round 1 faults, checked again
| Fault | Now |
|---|---|
| 1. Stranded after a save | Gone. Saved and reopened at the lamp store, the ponies' stop, the high ledge, below the lift, and on the far side of the Falls: always a way off |
| 2. Charlee beside the cart | Gone, seen in mid-ride |
| 3. Tartan cliffs | Gone |
| 4. Rivers stopping dead | Gone |
| 5. Strongroom | Matches its words, and the needle goes when he takes it. Its tiles are in fault 9 |
| 6. Wheel | It is drawn turned between two pictures taken a moment apart |
| 7, 8, 14 | Gone, apart from the new bunting in fault 9 |
| 9. Express on grass | Gone at the Halt, still there at the Summit (fault 10) |
| 10, 11. Words | Gone |
| 12. Hollow's points after a load | Right after a load |
| 13. Moths too easy | Won in about 23 s with automatic play and timing. Not judged by hand |

## What I did
- **Breakers.** The Hollow in odd orders: bell first, empty cart to the plate, full cart as the bridge, sliding off with the cart full, freeing Magnus and leaving without speaking to him. Never stuck. Block pushed into the corner at 40,26: he can still
  leave over the bridge, and it is back in its place when he returns. (A saved game keeps it where it was, as it should.)
  I closed the game in the middle of the ride home: he is back beside Winnie, safe. Lost the moths, beetles, sootwings and crabs: "Press Enter to try again", full health, then won. Unit proof passes. Took the treasure, closed, reopened: kept.
- **The way.** At g34 the stair is shut, and he stays in the city. From g35 it opens. Walked back from the Summit to the city by every map (in two stretches), and up to the Halt again.
- **Looks.** All six maps side by side: bright, open air, no two alike. No gloomy map. No halos seen. Every ground picture is 305 to 496 KB.
- **Words and story.** Read every line. British, short, funny, and gentle where it should be. Nothing hints at what comes later or at Kade. The family don't appear in it. Science checked: only fault 14.
- **The Weighmaster.** Automatic play with no timing help won the one time I ran it, with Lee on 22 of 50: neither unfair nor a pushover, by that one fight.
- **Privacy.** No private paths or personal details in the mine's own files. (The people sheet has only the painted cast.)

## Could not check
- The music by ear, a real pad, a real TV, smoothness on a real graphics card (this machine has none). Voices are missing by design.
- The harder "later" fights, and losing to the Weighmaster (it uses the same retry as the four I did lose).
- One unbroken play from the city to the end. I played in stretches, each started by script at the right place with the right flags, and didn't rerun the builder's six parts.
- Saving by the menu's own buttons: I called the same save function the menu uses, then reopened the page.
- How often the freeze comes on Lee's own computer: it depends on how fast the pictures load.

## Three changes that would make it most fun
1. **Let Lee do something on the ride home:** duck, ring the bell, or grab tickets as they fly past. It is the best moment in the place and he only watches.
2. **Make the Summit the real test:** three pairs of chutes and a new number each time he comes back, so the Weighmaster is always pleased to see him.
3. **A reason to ride again:** tickets hidden along the line to spot from the Express, with a small prize from Winnie for the full set.

---
## What the builder did about it (after round 2)
1. **Freeze on the ride home:** the cart is looked up afresh every frame, and boats and pushed blocks are guarded the same way, in every place. The browser test
   now rides home with every picture 1.2 s late.
2. The slide is a wet, sloping chute with a splash, and its foot says it only goes one way. 3. The block is tall red stone with an iron ring; the plate is sunk iron with arrows.
4. Once a map is solved, the cart waits as the bridge when he comes back, and the goals know which side he is on.
5. Winnie keeps up. 6. Levers and rides are saved. 7. The Summit starts on three and four (seven), so both levers matter. 8. The goal says what to do, and how only after a wrong
try or asking Winnie. 9, 10. Floors, bunting and the Express's siding put right. 12. The great engine waking up pulled the old ropes. 13. The crab fight is one shielded queen and a helper. 14. Both facts tightened.
A bell to ring on the ride home (fun idea 1).

**Left as they are:** 11 (straight ends on some cliffs) and 15 (Snooze's line, which is the story writer's to place: `docs/threads/hurtle.md`).
