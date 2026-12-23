# Look of the older places, audit round 6: FAIL

**Commit:** 461b3438, branch `cloud/polish-look`. **No blockers, 1 major, 25 minors.**

Round 5's major is fixed: I played the raid on the Clash to its end and it now happens on screen. The new major is older than this commit and no round has reported it. Tidewhistle's old square is paved with ghostly lamp posts and signposts.

**Scope question for you:** your list says "Tidewhistle harbour". No map has that name. I took it as `gl-tidewhistle`, the town square on the sea, where the harbour quests start. If you meant only `gl-harbour`, whose real name is "Puddlebrook Harbour", then M1 belongs to the Tidewhistle and Higglebridge builder. In that case my area has no majors and would be a PASS. Somebody still has to fix M1 before Christmas.

**How I checked**
- **GitHub run 51237199589:** `oldlook`, `grey`, `lighthouse`, `hidden`, `everymap`, `travel`, `godlee9` and `godlee10` pass. I looked at the photographs from the first five. `everymap` ends "ok: nothing missing". `godlee2` and `godlee3` were still running when I finished.
- **Play 1 on the Mac (435 s, lock held, 1920 x 1080, real key presses):** the whole Clash with the family. That covers walking in, talking to Kade and Pip, both rounds, the raid, "Save the crowd", Nan's dome and the night scene, up to stage g29. I set the stage by script, cut foes to 1 health and used auto battle. No page errors and no missing files.
- **Play 2 (45 s) proved nothing.** It was meant to cover the trick on Brakk, "Chase Skarra" and the Clash without the family. My script let go of the key before Lee reached the sand. I had used my two plays, so I did not repeat it.
- **Paintings:** I viewed the ground painting of every outdoor and story-only place in the area. The house rooms and the tea shop I saw as in-game photographs, most rooms from the previous `everymap` run; their pictures have not changed since.
- The lock is released, nothing of mine is running, and I changed nothing in the repository.

Pictures are under **A6** = `/private/tmp/claude-502/s/962014160763/scratchpad/look/audit6/`

---

## MAJOR

**M1. Ghost lamp posts and signposts are printed all over Tidewhistle's paving** (`gl-tidewhistle`, everywhere on the stones; easy to see round the start, about 17,12)

- **What Lee sees:** pale lamp heads, some upside down, half lamp posts, blank arrow signs and white smears, repeated dozens of times across the ground. One lamp head sits on the foot of the red flag. The arrows look like real signs that point nowhere.
- **Pictures:** `A6/sheets/tide.jpg` (in the game), `A6/sheets/tideground.jpg` (the whole painting), `A6/sheets/new.jpg` bottom row (this commit).
- **The same fault is in three newer maps:** `gl-tw-ridge`, `gl-hg-wharf` and `gl-hg-haggle`. See `A6/sheets/ghost.jpg` and `A6/sheets/hg.jpg`. I saw none in the other older places.
- **Cause:** `harvest()` in `tools/godlee/collage.py:80` cuts paving patches out of finished paintings. Clanghammer's square later gained lamps and signposts. Line 88 uses a clean copy from `~/code/god-lee-private/art/city-backup/`, but falls back to the finished painting if that copy is missing. The commits that last painted these maps came from the cloud, which almost certainly had no copy. `A6/sheets/ch.jpg` shows the clean and finished versions side by side.
- **Smallest fix:** the clean copy is on this Mac, so repaint here: `python3 tools/godlee/collage.py gl-tidewhistle gl-tw-ridge gl-hg-wharf gl-hg-haggle`. Then look at all four pictures. Also make line 88 stop with an error when a joined map's clean copy is missing, or this will come back.
- **While there:** a plain brown brick rectangle sits in the sea by the east walkway of `gl-tidewhistle` (31-33,13-16). Make those `S` tiles water or rock. `A6/sheets/ghost.jpg`, middle left.

---

## MINOR, most worth fixing first

**The Clash (gl-arena)**
1. **Nan is never on screen in her biggest moment.** She "walks out into the middle of the arena", makes the dome and "sits down very suddenly on the sand". The sand is empty, and Lee shouts "Nan! Nan, are you all right?" at nobody. She is missing from the night scene too. Fix: add a `nan` figure at about 10,8, shown from a new flag set at "a very small old lady" until g29. `tools/godlee/part2.py`, `nanShield`. `A6/play/clash-055-clash.jpg`, `A6/sheets/p2.jpg`
2. **Kade is back too early.** He pops in beside Lee at "Nan! Nan...", four lines before "Kade comes running back across the empty arena". Fix: give `kade-alone` (`part2.py:527`) its own flag, set just before that line. `A6/play/clash-055-clash.jpg`
3. **Pip is not on Kade's shoulders.** She stands on the step behind him, with her boots level with his chest. Fix: move her about a third of a tile left and up in `oldplaces.py` `arena()`. `A6/sheets/clashcrop.jpg`
4. **A gold star covers Kade's legs.** It stays bright over a grey Kade all through the raid. Fix: use a figure with no star. `A6/sheets/clashcrop.jpg`
5. **Lee can stand on Kade's head** at 15,12, because the crowd is painted as part of the floor. Fix: block 15,12 on the Clash day. `A6/play/clash-002-pip.jpg`
6. **Pip can be in two places.** On Clash day the data puts her in Cloudspire at 28,13 as well as in the stands. `jude-clash` (15,9) does the same for Jude. Fix: drop g27 from `part2.py:525`, and hide Jude in the arena until his camera scene is done. Read from the data, not seen.
7. **"People scream and run", but nobody moves**, and there are no troopers or ships. The grey carries the moment, so this is only polish. `A6/play/clash-037-clash.jpg`
8. **"The ruins of the arena" are spotless.** There is no fire and no broken mirror, although Lee uses both. Fix: show the campfire picture at night, plus a few flat scraps. `A6/play/clash-062-clash.jpg`
9. **The goal still says "Go to the arena"** throughout, even that night. `A6/sheets/p2.jpg`

**Tea shop and Greyford**

10. Nan stands beside the counter, not behind it (gl-teashop, 5,3). `A6/oldlook/oldlook/tea-shop.jpg`
11. The six mugs are all the same red and in a dead straight row. Two colours would help. Same picture.
12. The needle fight's "Thornpups, grey all over" were brown in round 5, and nothing in this commit changes that. Not replayed.
13. Well-digger Clem pops into view as the needle cracks. Unchanged, not replayed.
14. Hetty stands in front of the swing seat, not on it. `A6/grey/grey-mended.png`

**Still there from earlier rounds**

15. Spire camp's north-east corner is a hard right angle (23-25,6). `A6/sheets/g2.jpg`
16. The Gloam's edges have a ruler-straight line in places, and the gorge ends in a rounded slab at the south. `A6/oldlook/oldlook/gloam-south.jpg`
17. Charlee stands on the gorge if Lee stops at its edge (gl-gloam, 20,15). `A6/oldlook/oldlook/gloam-gorge.jpg`
18. Reindeer at the frozen lake are stiff and flat. The ice bridge is thick, not "thin as a plank". `A6/sheets/g2.jpg`
19. Harbour arch: flat-cut legs on dry sand (gl-harbour, 31,6). `A6/oldlook/oldlook/harbour-east.jpg`
20. Brass shop woman and Blue Door man are still neon. `A6/sheets/e3.jpg`
21. Paths that stop at nothing: Skyreef, black sands, and the ice gorge's east side. `A6/sheets/g2.jpg`, `g3.jpg`
22. Brookside: a square step in the brook, and a mill wheel that does not touch the water. `A6/sheets/g1.jpg`
23. Greyford's four rooms, and the three turf houses, are nearly the same room. `A6/sheets/e3.jpg`
24. The miller stands over her own table. `A6/oldlook/oldlook/mill-room.jpg`
25. The message box covers the needle if Lee stops at 12,9; the bakery door is half a tile off. Neither map changed; not replayed.

---

## Round 5's findings

| Round 5 | Now |
|---|---|
| **M1** The raid doesn't happen on screen | **Fixed.** Sand, wall, coats and the troopers' fight turn grey on the right line. The family goes when Daddy runs. The crowd and Pip are gone at dusk and at night. Leftovers are minors 1, 2, 7 and 8. |
| 1 Skye's picture in the crowd | **Fixed** in the Clash crowd. I did not check Cloudspire. |
| 2 Arrow points back to the broken needle | **Fixed.** New goal: "There's a little girl by the swing, south of the well." |
| 3 Pip and Kade apart | **Better**, see 3 and 4 |
| 4 Lamp post with no lamp | **Fixed.** The bunting is still cut by the steps. |
| 5 Same person side by side | **Fixed** in the frames I saw |
| 6 "Go to the arena" while in it | Still there (9) |
| 7 Nan beside the counter | Still there (10) |
| 8 Two cups, text says six | **Fixed** |
| 9 Brown thornpups | Not replayed, unchanged (12) |
| 10 Clem pops into view | Not replayed, unchanged (13) |
| 11, 12, 13 Camp corner, ash edges, Charlee on the gorge | Still there (15, 16, 17) |
| 14 to 25 | Still there (14, 16, 18 to 25) |
| `hidden` test failing | **Passes.** It proves the Skyreef bridge, the bird stack and the way into the Sunken Library. |

## Good, and must not be lost
- **The raid turning grey.** Lee and Charlee are left as the only colour, and it carries into the fight. Then the empty stands at dusk, with the colour seeping back. This is now a strong scene.
- The night scene's pool of warm light round Lee.
- The packed Clash on the way in, with the family at the front.
- The tea shop's teapots, and Greyford's colour coming back.
- No white patches or halos on anything I looked at in the area.

## Outside this area
- **Brakk looks very like Ken from the Street Fighter games:** long blond hair, a red sleeveless fighting tunic with a dark belt, and red wristbands. The rules say never to recreate another game's look. Recolouring the tunic (green or blue, say) would fix it with no new painting. `A6/play/clash-027-clash-battle.jpg`
- **`tests/e2e/hidden.mjs`:** in the "a bowline" line, `await read();` has ended up inside the comment, so it never runs. The test passes anyway; put it on its own line.

## What I did not check
- **Xbox, television and sound.** A Mac browser is not an Xbox, and I can't hear. I used keyboard keys, not a pad.
- **The Clash without the family, the trick on Brakk, and "Chase Skarra".** I read the script and found nothing wrong, but did not see them.
- **Greyford's needle fight and Hetty's scene** in play this round; I used GitHub's photographs only.
- **`godlee2` and `godlee3` results** on this commit; still running.
- **Natural play from save to save**, losing a fight on purpose, old saves, and doors walked one by one.
- Whether the repaint command in M1 gives a clean result; I did not run it.
