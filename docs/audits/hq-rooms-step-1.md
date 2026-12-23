# FAIL: no Blockers, 3 Majors, 9 Minors

Nothing found traps Lee, breaks the story or changes an old line. The three Majors are each a small fix.

## Ranked faults

1. **MAJOR. The enemy's flags hang in Lee's council hall.** At level 2 the hall (`gl-in-hq-hall`, back wall, either side of the hearth) gets two purple crescent-moon flags.
   - `tools/godlee/oldart.py` calls this picture "the Armada's long flags". The only other places that use it are `gl-keep` and `gl-spiretop`, the enemy's rooms at the end of the story. Side by side, the hall and keep flags are the same picture.
   - See it: set `hq.hall2`, enter the hall.
   - Fix: `tools/godlee/hqrooms.py` line 48, use the friendly `made/pennant` (it has a lantern on it) or bunting, then rebuild the hall's picture. Look at it afterwards.

2. **MAJOR. Lee vanishes completely behind the big clock.** `gl-in-hq-workshop`, level 3, tiles (1,4) and (2,4). Lee and Charlee both disappear; at (1,3) only Lee's top half shows.
   - See it: walk left along the row under the workbench, one row down, using only the pad. He isn't stuck, but a child can't see where he went.
   - Fix: give the clockwork `deep=2` in its `grow(...)` call, so the row behind it is solid (`(1,4)`, `(2,4)`). Check that the bench sparkle is still reachable from (3,3): `(1,3)` and `(2,3)` stay open, so it should be. A shorter clock would also cure the half-hidden row.

3. **MAJOR. The cottage opens beside its painted door, not at it.** `gl-lighthouse`: the door tile is (13,5), but the painted door's middle is at about column 12.3 and the garden path leads to column 12, which is wall.
   - See it: walk straight up the path, or stand dead centre under the painted door, and hold Up. Nothing happens, and nothing is said. It opens only from about half a tile further right, under the window. There is no marker to help.
   - The tile was already there, but it used to give one line; now it is the only way into the one room open from the start. The brief says doors must sit on the painted doors.
   - Fix: make (12,5) a door as well, with the same step, and keep (13,5).

4. **Minor. "Let a day pass" is refused inside Lee's own home.** In any new room: RB, Buildings, Let a day pass. It says "Days only pass while you wait at the lighthouse." Fix: in `waitDay` (`src/world/exploreScene.ts`, about line 828) also accept `gl-in-hq-` maps. By the same check the lamp room must already do this.

5. **Minor. The glasshouse doesn't look like glass.** Its wall reads as green bathroom tiles, with no sky or view, over a brown plank floor. Outside it is a bright glass house. It is the weakest-looking room. Fix: sky and sea behind clear panes, and a stone or earth floor.

6. **Minor. "Rows of pots ... smells of mint" has no plants in it.** The pots are bare vases. Roya's "Don't pull that one up! ... It's a carrot" has only flower beds beside it. Fix: put green tops in the pots, and a veg crate or carrot bed by Roya.

7. **Minor. The critter kennel has no critters.** Mo and Wren both talk about sleeping animals, but there are only hay, veg crates and, later, cushions, a log and a swing. Fix: one or two critters already drawn, asleep on the hay.

8. **Minor. Nan's kettle isn't there.** The sparkle sits in the flames; the hearth shows a jar, a clock and a mug, and the teapot is on the table. Fix: draw a kettle on the hearth, or move the sparkle to the teapot and say "teapot" (this line is new, so it may change).

9. **Minor. A green smear on the workshop floor**, top left, against the back wall above the bench, at every level. It is in `in-hq-workshop/ground.webp`. Fix: clear it and repaint.

10. **Minor. The kennel swing (level 3) is drawn over the barrel and the end of the log**, so that corner looks muddled. Fix: move the barrel, or use a smaller swing.

11. **Minor. The rooms share one layout.** Four of the five are the same size, all have the same star rug except the glasshouse, and wide plain dark-brown side walls. The wall colours do tell them apart. Fix, if there is time: a different rug or none in one or two.

12. **Minor. Nan is never in Nan's cottage**, and nothing says where she is. Fix: one narrator line, such as a note on the armchair.

## What I did and saw

- **Build and tests:** build and type check clean; 656 unit tests passed, 17 skipped. In the browser, `hqrooms`, `lighthouse`, `godlee3` (council, to the end of Part 3) and `godlee7` (visiting day, army battle, raid, end of Part 7) passed. `godlee7` ran out of my first 135-second limit and passed with longer.
- **In and out with a fake Xbox pad at 1920x1080:** all five rooms. The four markers sit on their painted doors, say their old line, then ask. "Not now" works. The way out puts Lee just below the marker or door.
- **Trapped or unreachable:** I checked every tile of every room at levels 1, 2 and 3 with all friends at home, using the game's own walls. No tile is cut off, and every person and sparkle can be reached. The floor is the same at every level, so finishing a building can't wall Lee in.
- **Friends:** absent when travelling (Fizz, Mo) and when guarding a realm (Lhamo); back when they stay home. I set these flags directly.
- **Herbs:** paid once at g51, "Nothing ready yet" the second time and after a trip indoors, and paid again at g52.
- **Ledger:** opens from Nan's marker and with RB in a room, and closes back to the room.
- **Stages g30, g36, g37, g60, g69, g100, g110:** cottage opens and lets Lee out; markers show. **g70, g72, g79, g80:** no markers, and the cottage only says its old line. Forced to be in the hall at g70 and g72, Lee could still walk out.
- **Goal arrow:** still shows inside the hall at every stage tried.
- **Saving:** saved in the hall, reloaded the page, was back in the hall with everybody there, and walked out.
- **Music:** the soft lighthouse tune plays indoors.
- **Words:** compared every line with the old story. None removed or reworded; four markers gained only the question. All 14 new lines read: British, short, kind, none about Kade, none spoken by the family. The glasshouse fact is right.
- **Size, errors, privacy:** pictures are 43 to 70 KB each. No page errors. Nothing private in the change.

## Not checked

- A real save made by the older build. The save code is unchanged and the rooms appeared from ordinary flags, but I didn't load an old file.
- Changing the party through the menu with the pad from inside a room: my attempt only selected Lee.
- The full walk of the headland at g100 and g110 beyond the cottage; the watchtower and dock markers.
- `rooms.mjs` ran out of time after 32 rooms, all fine, before reaching these. `ledger.mjs` is for the other game and doesn't apply.
- Sound by ear, a real Xbox or TV, and speed on one.

## Three changes that would make it most fun

1. Put sleeping critters in the kennel, ideally the ones Lee has befriended, that wake and hop when he presses A.
2. Give each room one thing to do, not only read: ring the forge, pour Nan's tea, push the swing.
3. Hide one small find in each room when it reaches its top level, so finishing a building is worth a visit.
