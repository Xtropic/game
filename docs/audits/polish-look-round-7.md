# Look of the older places, audit round 7: FAIL

**Commit:** 298cbbb7, `cloud/polish-look`. **0 blockers, 1 major, 26 minors.**

Round 6's major is fixed. The four repainted places are clean. The new major is an old fault that no earlier round reported. The Armada troopers, Skarra, Grisle and Kade turn into flat paper-doll drawings in fights, although all of them are already painted.

**Scope question for you:** the fault is in the battle pictures, not in a place painting. I count it because Lee meets it at the Clash, Greyford and the bell tower, and those are in this area. If you rule it belongs to the battle or critter session, this area has no majors and would be a PASS. Somebody should still fix it before Christmas, and it needs no new painting.

**A7** = `/private/tmp/claude-502/s/962014160763/scratchpad/look/audit7/`

## MAJOR

**M1. The villains are flat stick drawings in every fight**
- **What Lee sees:** a painted Lee faces grey dolls with sausage arms and button faces. Skarra, the main enemy commander, gets the same treatment. On the maps the same people are finely painted, so it looks as if the art is missing.
- **Where, seen:**
  - the raid on the Clash (`gl-armada`)
  - "Chase Skarra" (`gl-skarra-chase`)
  - Greyford's needle (`gl-greyford`, seen in round 5's picture; battle pictures and code have not changed since)
  - the bell hall (`gl-bell`), where Lieutenant Grisle in his officer's cap and cape becomes a plain trooper as the fight starts
- **Where, from the data:** the `scout` figure is used 36 times across the fights, including Corporal Grit. Skarra is in 3 fights and Kade in 2 (`gl-umbrax-k`, `gl-cages-k`).
- **Pictures:** `A7/sheets/flat.jpg` (four fights), `A7/sheets/havepaint.jpg` (the paintings that already exist), `A7/sheets/skarra.jpg` (side by side).
- **Cause:** `public-godlee/battle/index.json` has no entry for `scout`, `skarra` or `kade`, so `src/battle/painted.ts` falls back to the drawn figure.
- **Smallest fix:**
  1. Copy `scout.webp`, `skarra.webp`, `kade.webp`, `grisle.webp` and `grit.webp` from `public-godlee/painted/people/` to `public-godlee/battle/`.
  2. Add an index entry for each, `rig: "person"`. Height about 54 for Kade and a little more for the others. Check whether each needs `left`.
  3. Change Grisle's look in `tools/godlee/part4.py:294` from `scout` to `grisle`, and Grit's likewise.
  4. Rebuild the packs and look at one fight of each.
- The paintings are 420 px tall and Brakk's battle picture is 640, so they will be slightly softer. That is still far better than now.
- The gull (`gl-gulls`, `gl-adv-countess-gulls`) has no battle picture either, and I found no painting for it.

## MINOR, most worth fixing first

**The Clash (gl-arena)**
1. **Nan has no head in her biggest scene.** She stands at 10,7 and Lee is stopped at 10,11, so the top of the screen cuts her off at the chest from the dome to dusk. It happens to anyone walking in from the south door. Fix: `nan-dome` to 10,9 in `tools/godlee/part2.py:528`. One number, please do it. `A7/play/alone-047-alone.jpg`
2. **The fire goes out and Nan and Kade vanish** the instant Kade says "Yeah. Brilliant." Lee is left alone in the dark. Fix: also show `nan-fire`, `kade-alone`, the fire picture and its light at g29 while `light` is `night`. `A7/sheets/p4.jpg`
3. **"Across the fire, Kade sits with his knees up and his face hidden."** He is standing, smiling, on the paving behind Lee, away from the fire. Fix: move him to about 7,9 that night and change the line to "Kade stands with his back half turned". `A7/play/alone-066-alone.jpg`
4. **The mirror pieces look like small arrows.** They are thin dark-outlined triangles outside the firelight. Fix: drop the dark outline, make them bigger, and move them nearer the fire (`oldplaces.py`, `night`). `A7/sheets/shards.jpg`
5. **A gold star covers Kade's legs** at 15,13, and stays bright over grey Kade in the raid. `A7/sheets/kade.jpg`
6. **The goal still says "Go to the arena"** in the arena, even at the night fire. `A7/sheets/p3.jpg`
7. **"People scream and run", but nobody moves**, and no ships or troopers show. `A7/sheets/p2.jpg`
8. **Jude can be in two places** (`jude-clash` 15,9 in the city, and the stands). Read from the data.

**Tidewhistle and the bell hall**

9. **Lee never sees the grey ship sink.** The view stays at 16,8 while the ship is at 31. The ship's picture also stops at g43, and the scene runs at g44. Fix: add `g44` to its stages (`city_tidewhistle.py:58`) and place Lee near 27,12 for the scene. From the source; I did not play that far.
10. **The bell has no needle in it and is not grey**, though the words say both. `A7/sheets/two.jpg`, `A7/play/two-010-tide-battle.jpg`
11. The new grey ship is flatter than the painted houses beside it. The Guide and Ledger buttons cover it at 30,12. Acceptable. `A7/oldlook/oldlook/shell-ship.jpg`
12. Text says the ship took half the market stalls with it, but all four stand there afterwards. Read from the script and the painting.

**Greyford and the tea shop**

13. "Grey" thornpups are brown. The grey tint is only partly applied. `A7/sheets/flat.jpg`
14. Nan stands beside the counter, not behind it (gl-teashop, 5,3). `A7/sheets/o1.jpg`
15. Six identical red mugs in a straight row. Same picture.
16. Hetty stands in front of the swing seat. `A7/sheets/h.jpg`
17. Clem pops into view as the needle cracks. Not replayed.

**Still there from earlier rounds**

18. Spire camp's north-east corner is a hard right angle (23-25,6). `A7/oldlook/oldlook/camp-edge.jpg`
19. The Gloam has a straight edge line, and the gorge ends in a rounded slab. `A7/oldlook/oldlook/gloam-south.jpg`
20. Charlee can stand on the gorge (gl-gloam, 20,15). Not re-shown, because these photographs have no Charlee.
21. The ice bridge is thick, not "thin as a plank"; the lake's reindeer are stiff. `A7/sheets/e2.jpg`
22. Harbour arch has flat-cut legs on dry sand (gl-harbour, 31,6). `A7/oldlook/oldlook/harbour-east.jpg`
23. The Brass shop woman and Blue Door man are neon. `A7/sheets/e3.jpg`
24. Paths stop at nothing on Skyreef and the black sands. `A7/sheets/e2.jpg`, `A7/sheets/o4.jpg`
25. Brookside has a square step in the brook, and the mill wheel is clear of the water. `A7/sheets/o4.jpg`
26. The four Greyford rooms and three turf houses are nearly one room; the miller stands over her own table. `A7/sheets/e3.jpg`

## Round 6's findings

| Round 6 | Now |
|---|---|
| **M1** Ghost lamp posts and signs in the paving | **Fixed** in `gl-tidewhistle`, `gl-tw-ridge`, `gl-hg-wharf` and `gl-hg-haggle`. I viewed all four whole, plus one full-size crop of each. `A7/sheets/crops.jpg`, `A7/sheets/g-*.jpg` |
| M1's cause | **Fixed for the two cities named** (Clanghammer, Cloudspire): with no clean copy they are now skipped, with a message |
| Brown brick block in the sea | **Fixed**, now the grey ship |
| 1 Nan never on screen | **Partly:** good at the fire, headless at the dome (1) |
| 2 Kade back too early | **Fixed**, he appears on his line |
| 3 Pip not on Kade's shoulders | **Better:** now directly above him, legs hidden behind his head |
| 4 Star over Kade | Still there (5) |
| 5 Lee on Kade's head | **Fixed** in the map data (15,12 blocked); not walked |
| 6 Pip or Jude in two places | Pip **fixed**; Jude still there (8) |
| 7 Nobody runs | Still there (7) |
| 8 Spotless ruins | **Partly:** a good fire and mirror pieces (4). Stands still undamaged |
| 9 "Go to the arena" | Still there (6) |
| 10, 11 Nan at the counter, mugs | Still there (14, 15) |
| 12 Brown thornpups | Still there (13), from round 5's picture |
| 13 Clem | Not replayed (17) |
| 14 to 24 | Still there (16, 18 to 26) |
| 25 Box over the needle, bakery door | Not replayed; neither map changed |
| `hidden.mjs` line swallowed by a comment | **Fixed**; test passes |

## What I ran
- **GitHub run 51242909046:** `oldlook`, `everymap`, `grey`, `lighthouse`, `hidden`, `travel`, `towns`, `godlee4`, `godlee9` and `godlee10` pass. `everymap` ends "ok: nothing missing". `godlee2` and `godlee3` were still running when I finished.
- **Play 1 (380 s, real keys, 1920 x 1080):** the whole Clash without the family. Fen, Kade's trick on Brakk, "Chase Skarra", the dome, the night scene to g29, and out to the city. The story ran in the right order, with no family lines and no page errors or missing files. I set the stage by script, cut foes to 1 health and used auto battle.
- **Play 2 (155 s):** Tidewhistle's square and the bell hall fight worked. Two parts did not. Greyford's needle fight never started, because Lee stopped short of the well. The spring tide scene was cut off at its first line, because my script ended there.
- The lock is released, nothing of mine is running, and the repository is unchanged.

## Good, and must not be lost
- The night fire with Nan and her cup beside Lee: the best picture in the area.
- The raid turning everything grey except Lee and Charlee.
- Tidewhistle's clean pale paving, with the flag, stalls and washing.
- The packed Clash, the tea shop's teapots, Greyford's colour returning, and Lantern Night.
- No white patches or halos on anything I saw, no Christmas theme, and no new hint about Kade, Umbrax, Nan or Skye in this commit's text.

## Outside this area
- **Brakk still looks very like Ken from Street Fighter.** The rules say never to recreate another game's look. Recolour the red tunic. `A7/sheets/havepaint.jpg`

## What I did not check
- Xbox, television, pad and sound.
- The spring tide choice and the ship sinking, in play.
- Greyford's needle fight and Hetty's scene in play this round.
- The Clash with the family on this commit. Round 6 played it; I saw this commit's photographs only.
- `godlee2` and `godlee3` results. For `towns` I have the pass only: its photographs were not available when I last tried.
- Losing fights, old saves, natural play from save to save, and doors walked one by one.
- Whether M1's fix looks right in the game. I did not try it.

