# The Glitterway, audit round 3

**PASS.** No Blockers, no Majors, 12 Minors. Build audited: `e11668a5`.

All five Majors from round 2 are fixed; I looked at each one on screen. I found no way to get Lee stuck. The ending is now the best scene in the place.

## Minors, worst first
1. **The sledge ride is mostly told, not shown.** `gl-gw-old` 37,23 to `gl-gw-mouth` 14,10. Lee moves about eight tiles, the screen goes black with "Wheeeeeeeeee!", and he comes out at the bottom. The falls, flowers and surprised beetles are only in the words. The words also say Charlee sits on Lee, but he glides along beside the sledge, partly off the ice.
   *Smallest fix:* put Charlee on the sledge, or change the words to "Charlee gallops alongside".
2. **Shadows under people and animals have flat, cut-off tops and bottoms.** Everywhere, plainest on the pale snow: they look like soft grey boxes. This is shared code, not this builder's.
   *Fix:* `src/world/painted.ts` line 65 draws a circle of radius 30 on a picture only 32 high. Squash it to fit.
3. **The biggest waterfall is still cut off.** `gl-gw-drip`, scene at 41,6. Its foot now shows, but the top doesn't, and the words describe the top ("green as a bottle").
   *Fix:* slide the camera up to it once, as is now done for the island.
4. **Goal lines go out of date once the place is finished.** Going back down, `gl-gw-grumble` still says "The cold wind is back. Go north through the Windgate", and `gl-gw-drip` says "Got the paddle. Now the floe needs open water" or "go on up".
   *Fix:* add a line for `glitterway.done` on the four middle maps, as the Glacier's Foot has.
5. **Some cliffs still end in a straight cut.** `gl-gw-halls` near 31,14, and the smaller waterfall blocks in `gl-gw-drip`, which have square sides.
   *Fix:* round the ends.
6. **The Flower Field's path is rather bare.** `gl-gw-garden`, round 24,16 and 37,16. The words say the valley is full of flowers, but most stand outside the path.
   *Fix:* put six or so more beside the path.
7. **The little flags hang in mid-air.** `gl-gw-halls` 25,17: a string across open snow with no posts, passing in front of Charlee.
   *Fix:* add a pole at each end.
8. **Nergui's picture doesn't match three lines.** He is "waving a paddle" on the island (he holds a bag), has "taken off his hat" by the mammoth (it's on), and takes off his goggles at the Green Spring.
   *Fix:* change the words: "somebody is waving", "He's gone very quiet", "He wipes his eyes".
9. **After a second ride the sledge stays under Lee's feet** at 19,18 until he walks off. On the first ride it goes away properly.
   *Fix:* clear it at the end of the ride.
10. **The snowdrift joke isn't on screen.** `gl-gw-mouth` 19,18: "Two floppy ears stick out of the top", but Charlee is standing in plain view on flat snow.
    *Fix:* add a small snow heap in front of him, or cut the line.
11. **The grey brick wall by Tuya is still there.** `gl-frostmoor` 25 to 27, 3 to 4. The camp's, not this builder's.
    *Fix:* paint it or remove it.
12. **The camp's flat, identical trees are still behind the signpost.** Also the camp's.
    *Fix:* use the new snow pines.

## Round 2, checked by looking
| Finding | Now |
|---|---|
| 1 Lee under the floe | Fixed. He stands on its white top all the way, both directions |
| 2 Island vanishes | Fixed. It stays when the lake is warm, with Nergui and the page on it |
| 3 Ending | Fixed. Lee is in full view; Grumble walks out of the Blue Door, across the pool, and stops beside Nergui; then the aurora |
| 4 Hints after a loss | Fixed. I lost to the beetles and the moths: both came back wet or cold. I didn't repeat the loss to Grumble; he uses the same code |
| 5 Earth bank | Fixed. It is part of the wall, with an uneven foot |
| 6 Biggest waterfall | Partly (Minor 3) |
| 7 Smaller falls | Better, still square at the sides (Minor 5) |
| 8 Cave-shaped paths | Better (Minors 5 and 6) |
| 9 Tartan | Fixed |
| 10 Man on the island | Fixed. The camera slides to him |
| 11 Nergui in two places | Fixed in the content: each Nergui goes when the next appears |
| 12, 13 Words | Fixed |
| 14 Aurora only once | Fixed. It came back after a second sledge ride |
| 15, 16 Camp wall and trees | Still there (Minors 11 and 12) |
| 17 Old pixel tiles | Not seen, though my scripts reloaded and jumped between maps many times |

## What I did and saw
1. **Breakers.** All six parts passed, one unbroken run from camp to end and home passed, and 14 of 14 unit tests passed. No console errors. I also tried:
   - *Reloading* while Grumble was walking, and again under the aurora: Lee goes back to the top with his chest kept, and the ending plays properly. Reloading afterwards is fine.
   - *Leaving before Grumble settles:* going north and back, he is still beside Nergui.
   - *Nergui joining:* he goes, Grumble moves to his hollow by the ger, and the note for a missed page still gives the hat.
   - *A second sledge ride:* works, and the ending doesn't play twice.
   - *Losing* to the Rimewings, beetles and moths: a kind retry each time, and each could then be won.
   - *Going back down every map after finishing:* possible all the way to camp. Two rooms need a wheel turned first, and it can be reached from that side. If the floe is on the far shore, the lake can be frozen and crossed.
2. **The way.** The goal line, signpost and route stones lead on clearly the first time through. Afterwards see Minor 4.
3. **Looks.** I put about 130 pictures side by side. All six maps are in the open air and bright, each has its own colours, and no two look alike. The ending darkens gently and stays readable.
4. **People and words.** I read the lines in the content file. They are clear, British and funny, and quiet by the mammoth. I found no false fact, judging by what I know rather than by looking each one up.
5. **Story.** Nothing hints at what comes later, or about Kade. The story stage stayed at g64.
6. **Play.** Sliding, wheels, sledge and hatches each add something new. The fights took 14 to 31 seconds on automatic.
7. **Family rules.** Nobody from the family is here. Nothing is frightening, and I recognised nothing copied.
8. **Sound and speed.** All six maps choose `gl-glitterway`. The largest ground picture is 0.82 MB; the largest picture of any kind is the Glacier's Foot sheet at 1.46 MB, close to the limit. In a small window every map ran at about 60 frames a second.
9. **Privacy.** I found no private paths, email addresses or family details in this place's files.

## Not checked
- Music by ear, a real pad, and speed or text size on a real TV. I didn't use the `?tv` setting.
- Fights at Lee's true level for g64 with his real friends. I made him lose by cutting his health, so these runs say little about how hard the fights are.
- The later talk at g100 and g110, which round 2 checked.
- The main-story lines marked for the story writer.
- The painter's versions of the creatures, which haven't arrived.

## Three changes that would make it most fun
1. **Let Lee steer the sledge home:** 30 seconds past the falls, the flowers and the two surprised beetles, with coins to catch and no way to lose.
2. **A skating lap against Nergui on the pond.** He falls down a hole and still wins, and Lee can try again for a silly prize.
3. **Fill the Flower Field.** Let Lee weave between flowers taller than he is, with some that chime or puff glitter when he brushes past.
