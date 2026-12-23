# Look of the older places, audit round 5: FAIL

**Commit:** 5eba6ce5, branch `cloud/polish-look`. **No blockers, 1 major, 25 minors.**

All four of round 4's majors are fixed as they were reported. The new crowd at the Clash then causes one new major. When the Armada raids the arena, the words say everything goes grey, people run and Pip is lost. The picture stays golden, and the crowd, the family and Pip stand there throughout.

**How I checked**
- **GitHub run 51232625375 (this commit):** I looked at the photographs from `oldlook`, `godlee2`, `godlee3`, `godlee9` and `godlee10`. `grey` and `lighthouse` pass here; I viewed those two sets of photographs from earlier runs. `hidden` fails because of the test, not the game (see the last section).
- **`everymap` had not finished.** I used its photographs from 385aea44. Since then only the Gloam and Spire camp paintings have changed, and I looked at both of those directly.
- **Two plays on the Mac**, one at a time and with the lock held, on dist5 at 1920 x 1080 with real key presses.
    - Greyford took 233 s: the needle scene from the well, both of Hetty's choices, and walking into the swing from in front and behind.
    - The tea shop and Clash took 549 s: Nan's first meeting, two chores, the Clash's opening, both rounds, the raid and "Save the crowd". It ran out of time as Nan walked out on to the sand.
    - I set the story stages by script, set foes to 1 health and used auto battle.
- **Errors:** no page errors and no missing files. I changed nothing in the repository, and the lock is released.

Pictures are under **A5** = `/private/tmp/claude-502/s/962014160763/scratchpad/look/audit5/`

---

## MAJOR

**M1. The raid on the Clash doesn't happen on screen** (gl-arena, stage g27, from "The cheering stops" to the end of the night scene)

| The words | The picture |
|---|---|
| "the flags go grey, the crowd's coats go grey, the sand goes grey" | Golden sand, bright coats, red, blue and yellow wall. The light only dims slightly. |
| "People scream and run" | Nobody moves. |
| Jude marches into the middle; Daddy scoops him up "and runs" | Jude, Daddy, Orla and the pram stay by the entrance. |
| Kade comes back "across the **empty** arena" and says "I can't find Pip" | Pip still stands at about 15,13 in her yellow coat, and the crowd is still there. |
| That night, "the ruins of the arena". "We'll find Pip. I promise." | The same crowd and Pip. |

- **What I saw and what I read from the data:** I photographed everything up to Nan walking out. The last two rows come from the data. The crowd and Pip are drawn whenever the stage is g27 or g28, and the stage only becomes g29 on the last line of the night scene.
- **Pictures:** `A5/sheets/raid.jpg` (four moments together), `A5/play/tea-064-clash.jpg` to `tea-077-clash.jpg`. The fight on golden sand is `A5/play/tea-073-clash-battle.jpg`.
- **Why it matters:** this is the biggest scene of Part 2, and losing Pip drives Kade's story. Lee will think "she's right there". The empty arena in round 4 did not contradict these lines; the new crowd does.
- **Smallest fix:**
    1. **Turn it grey.** Add `arena` to `DRAINED` in `src/world/grey.ts`. That alone leaves the crowd coloured, because `fadeGrey` in `src/world/painted.ts:407` only copies ground-level pictures cut from the ground painting, and the crowd comes from its own sheet. Include those as well. The two fights should then turn grey too.
    2. **Clear the family** with a new flag set at "Daddy vaults the barrier".
    3. **Clear the crowd and Pip** with a new flag set where `nanShield` changes the light to dusk. They must stay until then, because Nan's dome protects people "still packed in".
    4. Add those flags as `not` conditions on the two `fronts` written at `tools/godlee/oldplaces.py:384`. The script lines are in `tools/godlee/part2.py`, `raid` (line 411) and `nanShield` (line 444).
    5. Add one test photograph at the "I can't find Pip" line.

---

## MINOR, most worth fixing first

**New this round**
1. **Skye's painting is in the crowd, three times** (gl-arena). `cs-choden`, Cloudspire's hat-maker, is Skye's picture with a purple coat: same face, hat and scarf. One stands beside Lee's family in almost every Clash frame. Skye's face should be a surprise much later. Fix: delete `cs-choden` from the `folk` list, `tools/godlee/oldplaces.py:377`. Tell the Cloudspire builder too, because she has the same face there. `A5/sheets/skye.jpg`, `A5/play/tea-034-arena-in.jpg`
2. **The guide arrow points back to the broken needle** (gl-greyvillage). After the needle breaks, the goal still says "Greyford has gone grey. Find out why." and the arrow leads to the well. Lee can't leave until he has seen Hetty; the edge only says "Not yet. Something's wrong with this village." Fix: once `glNeedle` is set, aim at 13,12 and say "See the girl on the swing". `tools/godlee/part3.py:24` and `:36`. `A5/play/grey-017-walk1.jpg`
3. **Pip and Kade.** The words say "Up in the stands, Pip is sitting on Kade's shoulders". Kade stands alone on the paving at 12,13, and Pip stands alone three tiles away. Fix: put Pip beside Kade and reword to "By the way in, Pip is standing next to Kade". `A5/play/tea-038-clash.jpg`
4. **A lamp post with no lamp** (gl-arena, 2,14), in view as Lee walks in. The new steps cover its top. The top two lamps and the bunting are also cut by the steps. Fix: drop the third `made/lamppost` in `arena()`. `A5/gh-oldlook/oldlook/clash-after.jpg`
5. **The same person side by side in the crowd:** a rope girl three times at the bottom right, a farmer three times down the left. Fix: don't pick the same figure as a neighbour. `A5/sheets/arena-sheet.jpg`
6. **The goal still says "Go to the arena"** while Lee is standing in it. `A5/play/tea-034-arena-in.jpg`
7. **Nan is beside the counter, not behind it** (gl-teashop, 5,3). Talking to her from below also hides her almost completely through the whole first meeting. Fix: stand her at 4,2, behind the counter, and check Lee can still reach her. `A5/play/tea-005-nan.jpg`
8. **Two cups on the table, but the text says "Six cups of tea".** Fix: paint more mugs, or change the number. `A5/play/tea-024-pour.jpg`
9. **"Thornpups, grey all over"** are brown in the needle fight, now that everything else there is grey. `A5/play/grey-002-needle-battle.jpg`
10. **Well-digger Clem pops into view** at 13,5 the instant the needle cracks. Fix: have him appear on `glHettyDone`. `A5/play/grey-006-needle.jpg`
11. **Spire camp's north-east corner** is a hard right angle at 23-25,6, with green tufts on the ash. It hardly shows at night, which is when Lee sees it. `A5/sheets/camp-crops.jpg`
12. **Ash edges in the Gloam:** a few green specks along the north edge, and a ruler-straight line in places along the south. `A5/sheets/gloam-crops.jpg`
13. **Charlee stands on the gorge** if Lee stops at its edge (gl-gloam, 20,15). `A5/gh-oldlook/oldlook/gloam-gorge.jpg`

**Still there from round 4**

14. Hetty is on the swing's tile now, but she stands in front of the seat, not sitting. If Lee talks from 14,13 he hides her completely. `A5/play/grey-036-keep.jpg`
15. Reindeer are stiff boxes, flatter than their surroundings.
16. The ice bridge is wide and thick, not "thin as a plank", and sits a little below the path.
17. The message box covers the needle if Lee stops at 12,9.
18. Harbour arch: flat-cut legs on dry sand.
19. Puddlebrook bakery: Lee stops half a tile left of the door.
20. The brass shop woman has no feet. She and the Blue Door man are still neon. `A5/sheets/m7.jpg`
21. Paths that stop at nothing: Skyreef and black sands.
22. The Gloam's gorge still ends in a rounded slab at the south.
23. Brookside: the square step in the brook, and a mill wheel that doesn't touch the water.
24. Greyford's four rooms, and the turf houses, are nearly the same room.
25. In the mill, the miller stands over her table. `A5/gh-oldlook/oldlook/mill-room.jpg`

---

## Round 4's findings

| Round 4 | Now |
|---|---|
| **M1** Tea shop has no tea | **Fixed.** Shelves of teapots, a counter, a table with mugs, the big teapot on a stove, a proper bed. Minors 7 and 8 remain. |
| **M2** Needle fight in green sunshine | **Fixed.** The fight is grey. |
| **M3** Needle stays whole; Hetty joins too early | **Fixed.** It breaks on the crack line, then the colour seeps back under the next line. Hetty's card comes after "Give her some of his light". Players who keep their light don't get the card; the script has her join at the second Lantern Night. |
| **M4** The Clash has no crowd | **Fixed for the contest.** Stands, a painted wall, a full crowd and the family. It causes the new M1. |
| 1 Hetty's colour comes back late | **Fixed** |
| 2 Hetty beside the swing | **Better**, see 14 |
| 3 Lee walks through the swing | **Fixed**, from in front and behind |
| 4, 5, 6 Reindeer, ice bridge, message box | Still there (15, 16, 17) |
| 7, 8 Harbour arch, bakery door | Arch still there (18). Bakery not retested; that map has not changed (19) |
| 9 Haldis in front of the rope hut door | **Fixed**, she stands at 17,8 |
| 10 Brass shop and Blue Door | Still there (20) |
| 11 Spire camp ringed by brick, stray pool of light | **Fixed.** It is ash now; the corner is minor 11. |
| 12 Gloam's green tufts and coloured bricks | Bricks **fixed**, a few green specks left (12) |
| 13, 14, 15, 16 Paths, gorge end, brook, alike rooms | Still there (21 to 24) |
| 17 `rooms` test cancelled | It did not run in this build |

## Good, and must not be lost
- **Greyford's needle, start to finish:** the grey fight, the crack, the flower in the bucket, the colour coming up through the grass, then one small girl still grey. It is now one of the best scenes in the game.
- Hetty turning yellow and rosy on the exact line that says so.
- The tea shop: warm, clear, and like the other rooms.
- The Clash's first view, with Jude in his red jumper at the front.
- Ash drifts round the Gloam and the camp, and firelight at the camp.
- I saw no white patches or halos on any of these pictures.

## For the test owner
`hidden` still fails on this commit, and it is the test, not the game. Haldis asks no yes-or-no question first. The test picks "A reef knot" twice, and the right answer, "A bowline", is third. Use `choose(2)`, and remove the extra `choose(0)` added in f4d701dc. Until then, no test proves the Skyreef bridge, the bird stack or the way into the sunken library.

## What I did not check
- **Xbox, television and sound:** a Mac browser is not an Xbox, and I can't hear or judge brightness on his TV. I used keyboard keys only, not a pad.
- **The end of the raid:** Nan's dome, "I can't find Pip" and the night scene were read from the data, not seen on screen.
- **Not played:** "Chase Skarra", the trick on Brakk, the Clash without the family, and the second Lantern Night for players who kept their light.
- **Natural play:** I did not play from save to save, and the fights were won with weakened foes.
- **Doors and ways out:** not walked again. Round 4 walked them; the only maps changed since are the arena, tea shop, Greyford and the Spire camp.
- **Every map on this exact commit:** `everymap` was still running when I finished.
- Fights in the Gloam, old saves, the big cities, the adventure places and critter pictures.
