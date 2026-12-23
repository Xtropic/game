# Look of the older places, audit round 8: PASS

**Commit:** 6204eac4, `cloud/polish-look`. **0 blockers, 0 majors, 32 minors** (8 of them new).

Round 7's major is fixed, and I watched it in play. Nothing I found traps, cheats or loses anything. The best remaining fixes are minors 1 to 3.

**A8** = `/private/tmp/claude-502/s/962014160763/scratchpad/look/audit8/`

## BLOCKER
None.

## MAJOR
None.

## MINOR, new this round, best first

**1. People tear into steps when they strike.**
- **What Lee sees:** Skarra's coat and Grisle's cape break into stair-steps as they hit. Lee has thin see-through slits in his chest. The enemies show it only briefly. Lee holds the pose while the timing ring closes.
- **Pictures:** `A8/sheets/shear.jpg` (enlarged), `A8/sheets/lunge.jpg` (actual size), `A8/play/fights-009-skarra.jpg`.
- **Cause:** `src/battle/painted.ts` draws the striking figure as a 12 x 18 grid and leans it. It is older code, but long coats now make it obvious.
- **Why not a major:** it is brief, and mild on Lee's dark clothes.
- **Smallest fix (not tried):** use the finer 24 x 48 grid when `o.lunge` is set, in the `cols` and `rows` line near the end of `drawPainted`. If steps still show, use more rows.

**2. Grisle stands to attention after he is beaten** (gl-bellhall, 8,4).
- He stays beside the bell while Lee pulls out the needle and the bell rings, for five lines.
- **Cause:** he shows for all of stage g43, and g44 is only set at the end of `bellFreed`.
- **Fix:** set a new flag as the first step of `bellFreed` (`part4.py`) and add it as `not` on the `grisle` actor.
- `A8/sheets/tide1.jpg`, frames 006 to 010.

**3. The grey ship is hard to see, and goes too soon** (gl-tidewhistle).
- It is now on screen, but dark on dark in the bottom right corner, half behind the words.
- If Lee goes back for the crew, it vanishes before the hatch opens and before the line that says it slides under. The other choice is right: it goes as the sailors bob up.
- **Fix:** move Lee to about 29,13, and set `glSavedCrew` after the "slides under" line in `crewSaved`.
- `A8/play/tide-015-saved.jpg`, `tide-025-saved.jpg`, `A8/sheets/tide4.jpg`.

**4. "A new friend: Harbourmistress Doldrum" covers the start of the midnight scene.**
- It joins on `glBellRung`, so the card lands on the first tense line.
- **Fix:** trigger her joining at dawn, in `tideAfter`.
- `A8/play/tide-012-saved.jpg`.

**5. Nobody else is in the spring tide scene.** Kade, Ami, the sailors and the town all speak or act, but only Lee and Charlee show. The crab fight is in bright daylight at midnight. Fix: show `kade-tw` near 26,13 at g44. `A8/sheets/tide2.jpg`

**6. Lantern light bleaches Lee.** His black clothes turn pale tan in Puddlebrook's square at night and at the Spire top. Fix: lower the strength of those lights on people. `A8/oldlook/oldlook/night2-lit.jpg`, `spiretop.jpg`

**7. Lantern Night people overlap.** Loughlan's pram sits on a girl's head, and Kade's head is in Big Bertram's boots. Fix: move the pram and Kade one tile sideways. `A8/oldlook/oldlook/night2-lit.jpg`

**8. Doubled speech marks.** Lee's line shows as `""He has my eyes. He has his father's laugh.""`. Fix: single quotes inside it (`part4.py`, `tideAfter`). `A8/play/tide-036-saved.jpg`

## MINOR, still there from earlier rounds

**The Clash (gl-arena)**

9. The text says Kade "sits with his knees up and his face hidden". He is now across the fire, but standing and smiling. Fix: change the words. `A8/oldlook/oldlook/clash-night.jpg`
10. The mirror pieces now sit in the firelight and are clearer, but look like blue gems.
11. A gold star covers Kade's legs at 15,13. `A8/oldlook/oldlook/clash-raid.jpg`
12. The goal says "Go to the arena" while Lee is in the arena, until stage g29.
13. "People scream and run", but nobody moves. The stands are undamaged in the "ruins".
14. Jude can be in the city (15,9) and in the stands. Nan can also be at the fire and in the tea shop during g29. Read from the data.

**Tidewhistle and the bell hall**

15. The bell has no needle in it and is not grey.
16. The text says half the stalls went down with the ship, but a stall still stands beside Lee at dawn, and the painting shows all four.
17. The grey ship is flatter than the houses, and the Guide and Ledger buttons cover part of it by day.

**Greyford and the tea shop**

18. The "grey" thornpups are still brown. `A8/sheets/nd.jpg`
19. Nan stands beside the counter (5,3). `A8/oldlook/oldlook/tea-shop.jpg`
20. Six identical mugs stand in a row. Same picture.
21. Hetty stands in front of the swing seat. `A8/sheets/grey.jpg`
22. Clem pops into view as the needle cracks. Not replayed.

**Elsewhere**

23. Spire camp has a hard right-angle corner (23-25,6). `A8/oldlook/oldlook/camp-edge.jpg`
24. The Gloam has a straight edge line, and its gorge ends in a rounded slab.
25. Charlee stands on the gorge (gl-gloam, 20,15), now photographed. `A8/oldlook/oldlook/gloam-gorge.jpg`
26. The ice bridge is thick, and the lake's reindeer are stiff. `A8/sheets/pA.jpg`
27. The harbour arch has flat-cut legs on dry sand (31,6). `A8/oldlook/oldlook/harbour-east.jpg`
28. The Brass shop woman and Blue Door man are neon. Not looked at this round.
29. Paths stop at nothing on Skyreef and the black sands.
30. Brookside has a square step in the brook, and the mill wheels are clear of the water.
31. The four Greyford rooms and three turf houses are nearly the same room, and the miller stands over her table.
32. The gulls (`gl-gulls`) have no battle painting. They are the only foes left without one in any God Lee fight file.

## Round 7's findings

| Round 7 | Now |
|---|---|
| **M1** Villains are flat stick drawings | **Fixed.** Troopers, Skarra, Grisle and Kade seen in fights, no halos. Skarra, Grisle and the troopers watched striking and falling. Grit is fixed in the data, and I viewed his picture but not his fight |
| 1 Nan headless at the dome | **Fixed in the data** (now 10,9, two tiles above Lee). Not replayed |
| 2 Fire goes out, Nan and Kade vanish | **Fixed.** The run's own `godlee2` play shows all three still there at "Rest at the tea shop". `A8/godlee2/godlee2-spark.png` |
| 3 Kade not across the fire | **Partly** (9) |
| 4 Mirror pieces | **Better** (10) |
| 5, 6, 7 Star, goal, nobody runs | Still there (11 to 13) |
| 8 Jude in two places | Still there (14) |
| 9 Ship never seen sinking | **Partly** (3) |
| 10, 12 Bell, stalls | Still there (15, 16) |
| 11 Flat ship | Still there (17) |
| 13 to 16 Thornpups, Nan, mugs, Hetty | Still there (18 to 21) |
| 17 Clem | Not replayed (22) |
| 18 to 26 | Still there (23 to 31) |
| Round 7 could not start Greyford's needle | **It starts:** walk up from the south to 11,8. `A8/play/fights-120-well-end.jpg` |

## What I ran
- **GitHub run 51247143818:** every browser test passed. I found no missing painting or game error in the `oldlook` and `everymap` logs.
- **Photographs viewed:** `oldlook`, `grey`, `everymap` (exteriors and special places), `godlee2` and `godlee4`. I also viewed the ground paintings of the interiors and of most places in the area on sheets.
- **Play 1 (513 s, real keys, 1920 x 1080):** bell hall fight, spring tide with both choices, dawn, home. No page errors or missing files. I set the stage by script, finished the fights with foes cut to 1 health and auto battle, and started the second choice by script.
- **Play 2 (569 s):** Skarra, Grisle and Greyford's guards at full strength for about 25 presses each, then finished the same way. Pressing Enter carelessly lost the Greyford fight. Charlee saved Lee once, then "Driven out of Greyford" gave a straight retry.
- I released the browser lock after each play. The one there now belongs to somebody else. Nothing of mine is running, and the repository is unchanged.

## Good, and must not be lost
- The night fire, now with Kade across it and Nan with her cup. It stays lit after the scene ends.
- The painted villains. Grisle's moustache and Skarra's coat make those fights feel real.
- Colour draining from the Clash while Lee and Charlee stay bright.
- Lantern Night, Greyford's greys, the teapots, and Tidewhistle's clean paving.
- No white patches or halos on anything I viewed, no Christmas theme, and no new hint about Kade, Umbrax, Nan or Skye in this commit's text.

## Outside this area
- **Brakk still looks very like Ken from Street Fighter.** The rules say never to recreate another game's look. Recolour the red tunic. `A8/sheets/bat.jpg`
- In fights, "Clean bandages (7 left)" touches the story text beside it. `A8/oldlook/oldlook/fight-grisle.jpg`
- The "Skarra flees" banner covers Lee, after she has fallen flat. `A8/sheets/sk.jpg`

## What I did not check
- Xbox, television, pad and sound.
- The dome scene, Hetty's scene, Clem, or the needle cracking, in play on this commit.
- Photographs from `towns` (none available) and `godlee6` (finished as I was writing). I have only their passes.
- Photographs from `lighthouse`, `hidden` and `godlee3`. I downloaded them but did not go through them.
- Grit's fight, and Kade's beyond one still.
- Old saves, natural play from save to save, and doors walked one by one.
- Whether my suggested fixes look right. I did not try any.
