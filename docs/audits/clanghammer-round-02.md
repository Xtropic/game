# Clanghammer, audit round 02 (full audit): FAIL

No Blockers. Five Majors, all small to mend. The place itself is good: it is a real city now, and the crane, the trolley chase and Old Bess are fun.

**What was audited.** Started on the build of 91e47a1 and finished on the build of e1c5c63 (closer camera, smaller people, lighter cloud shadows).
Every outdoor map was photographed again on the new build and looked at. The two long walks, the 20 rooms, the shops, the refusals, the grey-ship lines, the crane
and Nell's and Ada's favours were played on the first build; the changes since then are to the camera, shadows, house heights and Old Bess's handles only.

## Majors

- **M1. Snooze's errand contradicts itself, and can be lost.** `snoozeTalk` in `tools/godlee/part3.py`.
  (a) If Lee opens the red valve (`gl-ch-old` 25, 7) before she asks, she still says the Old Workings are "STILL cold" and sends him. Talk again and she says a letter
  came: WARM. This is likely: the lamp girl points him to the valve, and it works as soon as the engine runs.
  (b) After she has asked, she never mentions it again ("Stores are full, bolts are counted"), and the notebook's Favours page doesn't list it. If Lee misses the one short message, it's gone.
  See it: set `glEngine`, open the valve, then talk to her twice. For (b), set `ch.sent` without `ch.warm`.
  Fix: test `ch.warm` first and give her one line for "you've already done it"; while `ch.sent` is set and `ch.warm` isn't, repeat the directions; list the errand in Favours.
- **M2. Paint still stops in a straight line across roofs (round 1's M3, not gone).** The towers are mended, but `roof=` still tints a flat band on the brick house, the farmhouse
  and the cottage: orange tiles above, bare cream tiles below, cut dead level. The closer camera makes it plainer. Worst: the school (`gl-ch-terraces` 22, 5) and Tick and Daughter (`gl-ch-market` 12, 8).
  Also Yards (19, 27), Terraces (32, 5), and Old Workings (34, 14) and (42, 16). Fix: carry the tint down to the eaves in the roof's own shape, or drop `roof=` on those three houses.
- **M3. Fizz has no feet (round 1's M5, half done).** `gl-lowerworks` (24, 11). The clock girl and lamp girl are mended, but Fizz, a recruit, is still cut off flat at the shins on bare stone
  beside the canal. Fix: use her whole figure if there is one, or stand her behind the workbench or some crates so the cut is hidden.
- **M4. The first screen Lee sees has white edges and square patches.** `gl-clanghammer`. Every house has a white rim, worst round the chimneys and balconies (6, 8) and the engine hall's foot. At both
  new tunnels (x 0 to 2 and 29 to 31, rows 14 and 15) a square of smaller paving is laid over the old, with dead straight edges through the cobbles and rock. Next to the clean new districts it looks unfinished.
  Fix: trim the white rim in the top town's painting; feather the joined paving and match its stone size (`JOIN`).
- **M5. The cold lines are skipped by everyone who matters.** With `kd.broken.clanghammer` set, ordinary people say "You ate at our table", but quest-givers and helpers joke as if nothing had happened: Crisp's
  "PEEEEEEEP!", Wick's ghost, Barnaby's free pulley, Ma Suds's rope. Dolly still offers her shop first. It is a rare path, but a serious one. Cause: `C.quest` and `C.shop` wrap round the cold line.
  Fix: put the cold test outermost, after quests and shops are added (`tools/godlee/cities.py`).

## Minors

1. If Lee loses the pass battle, the goal still says "Get Clanghammer's great engine going again" and the needle points at the hall, where he reads that Clanghammer is "warm again". It should say "Talk to Snooze when you're ready".
2. Washing hangs across front doors at chest height with both ends in mid-air: Terraces (13, 28), (24, 21), (36, 28), (39, 7). Hang it between two houses, above the doors.
3. The sign SHOP in the Lower Works floats about three tiles above its little stall, over bare stone (24, 8).
4. The hall at the Warm Pools, the forge and the museum keeps a pale-blue sliver along its left foot.
5. Pipes that stand behind towers look as if they sit on the roof: Yards (41, 8) and (27, 23).
6. The right-hand lift on the bottom ledge of the Terraces (42, 26) hides the foot of the stair at (40, 22), and Lee with it.
7. The Old Workings and Lower Works are mostly plain brown floor until lamps are lit. Coloured lanterns, or more glow-worms near the entrance stair, would help. After Old Bess and the valve it is much better.
8. The grass strips at the ends of the ledges are flat green slabs, and single crates used to block a tile are flat brown squares: Terraces (44, 6), Yards (43, 11).
9. The glow over hot carts and ingots is cut off square at the top.
10. Mr Leek's Glasshouse shows only a thin strip of glass. The school's blackboard and the shelves in small rooms are cut by the top of the screen.
11. The first hint names a keyboard key (Q), with no backing behind the words. Not tried with a pad.
12. The three grey-ship watchers have nothing new to say at g71, g84 and g104 to g107. They fall back to their usual lines, so nothing breaks.
13. The browser asks for `vo/packs.json`, which isn't there: one 404 in the console, harmless.

## Round 1's Majors, checked again

| | Now |
|---|---|
| M1 the way back | Gone. The needle works in every district and there is a signpost at each gate. |
| M2 pipes over doors | Gone. Pipes now run from house to house. |
| M3 paint lines | **Not gone** on three kinds of house (M2 above). |
| M4 white scraps on two houses | Gone in the districts. The top town has its own (M4 above). |
| M5 no feet | Gone for two, **not for Fizz** (M3 above). |
| M6 picture against words | Gone. |
| M7 Hob and Sal alike | Gone. |
| M8 heat before the engine | Gone. Uplift explains the Terraces' own boiler. |
| M9 one kind of play | Gone. A chase, a crane, a delivery, a mystery and a nest hunt now feel different, though the questions still cost nothing to get wrong. |

## What was done, point by point

1. **Breakers.** The second walk passed: three quests and both recruits. In the first, both its quests finished, and it failed only because Old Bess didn't start: her handles were too close together. On the new build every tile in
   front of her was tried, each handle answers from the right place, and she starts. Refusing each of the five quests leaves no trace, and it can be taken later. The crane can be left at the start or half way, and Hob waits. Saving and
   reloading in mid-quest kept Lee's place and the quest; the crane then finished, Hob joined once and was gone from the Yards. No script errors.
2. **The way.** With the closer view the signposts, quest-givers, doors and gates were still found, and the needle always shows. The gates in the top town each have a signpost in view. See M1 and Minor 1.
3. **Looks.** All six outdoor maps, on both builds, and all 20 rooms. Rock and gorge lie round the city, never clouds. The rooms are now properly different. The lighter shadows are right.
4. **Words.** Every line was read. British spelling, and the jokes land. The science was checked from general knowledge, not looked up; no wrong fact was found. Nobody shares a line except the four cold ones.
5. **Story.** The grey-ship lines were heard at nine stages and fit each one. Nothing hints at what comes later, or at Kade. The valve scene is the best moment in the city. See M1 and M5.
6. **Play.** Shops: every item was bought from all three, the coin came off correctly, and with too little coin nothing was sold. Nell, Ada and Fizz all finish and join.
7. **Family.** None of them is in the new places. Nothing frightening. Nothing copied was noticed.
8. **Speed.** The largest ground picture is 1.06 MB.
9. **Privacy.** A search of the tools, notes, tests and data found no private home-folder paths, email addresses or phone numbers. `public-godlee/vo/` has no recordings.

## Not checked

- An Xbox pad, real sound (which tune plays could not be read either) and smoothness on a real TV.
- Fights played well. Fizz's beetles were beaten on automatic. The Yards' critter fight ended early for a reason not traced, the Old Workings' one was only started, and the Market's and Terraces' weren't tried.
- The two long walks were not run again on the new build; the coordinator was running one beside this audit.
- Tock and Bodge, a real loss in the pass battle (Minor 1 comes from setting the flags and reading the story), and the lamp line that pays off Hob's promise, which belongs to the story writer.

## Three changes that would make it most fun

1. **Let Lee ride something.** Cobb's one-finger push could send Lee and Charlee down the Yards' rails in a coal cart, for a coin or two along the track.
2. **Let Lee play the steam organ.** Long pipes low, short pipes high: copy Maestro Bombardo's four notes, then make up your own. The hat catches fire either way.
3. **Give the slide a race.** Time the trip down the slide and back up the ladder against Wilf, who is certain he'll win and is always wearing the umbrella.
