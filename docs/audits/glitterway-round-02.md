# The Glitterway, audit round 2

**FAIL.** No Blockers, 5 Majors, 12 Minors. Build audited: `0320603b`.

It is safe to play: I found no way to get Lee stuck, and one unbroken run from the camp to the end and home passed. Most of round 1 is properly fixed. What fails now is mostly pictures that contradict the words, two of them in the best scenes.

## Majors
1. **On the floe, Lee looks trapped under the ice.** `gl-gw-drip`, ride either way between 31,5 and 9,5. Only his cap shows above the slab. His legs show faintly through the ice below it, for the whole ride. Round 1 found this with Charlee after the ride. That part is fixed, but the ride itself has the same fault with Lee. It could upset a small child.
   *Fix:* draw Lee in front of the floe while he rides, with his feet on its white top (`hop` and `glideOn` in `src/world/exploreScene.ts`).
2. **The island disappears when the lake is warm, so Nergui stands on open water.** `gl-gw-drip` 19 to 21, 3 to 4. With the lake frozen the island is there. With it warm, the water picture covers it: Nergui stands on the lake and the notebook page sparkles on the water. Every Lee rides past this, because the floe only moves when the lake is warm.
   *Fix:* leave the island tiles out of the warm water picture, or draw the island on top of it.
3. **The ending doesn't show what it says.** `gl-gw-mouth`, straight after the sledge ride.
   - Lee stops at 14,18, behind the ger. Only his head and shoulders show, through the whole scene and the first aurora.
   - The words say Old Grumble comes slowly round the glacier, stops in front of Nergui and rests his head on his shoulder. On screen he is already sitting at 9,19 when Lee arrives, on the far side of the ger, about eight tiles from Nergui, and never moves.

   *Fix:* land Lee on open snow, such as 19,18. Keep Grumble hidden until his line, then put him beside Nergui (17,18), and move him to his hollow when the scene ends.
4. **The fight hints are false again after a loss.** The hints now work on the first try: I saw Shock Chain, Thermal Crack and Flash Freeze go off. Then I lost to Old Grumble and tried again. The same words came up ("He's dripping wet from the thaw"), but he had no Wet mark, and Frost spray only made him cold. The child who has just lost is the one who needs the hint. The beetles and moths start the same way, so they should have the same fault. I only tested the retry on Grumble.
   *Cause and fix:* the copy made in `exploreScene.ts` (about line 1082) is made once per fight, and the retry (`reset()` in `src/battle/battleScene.ts`) uses it again after it has worn off. Copy each fighter's `states` inside `createBattle`. That file belongs to the battle session, so report it there.
5. **The bank of frozen earth is a cut-out floating over the wall.** `gl-gw-old`, stand at 9,22. It is a brown strip with a dead straight bottom edge. The blue ice wall sticks out above it, below it and at its right end, and its left end hangs over empty snow. It can't be missed on the way to the mammoth, and it is behind any fight started there.
   *Fix:* remove the blue wall behind the bank, fit the bank to the same gap, and give it an uneven foot sunk into the snow.

## Minors
6. **The biggest waterfall is off the screen when Lee is told about it.** `gl-gw-drip`: the scene starts at 40,8 and the fall is at 37,2. Only plain snow and a smaller fall to the south show. *Fix:* start the scene at y 6 and lift the camera (`m.lift`).
7. **The smaller frozen falls look stuck on.** `gl-gw-drip` 5,27 and 15,28: they hang past the edge of the wall, with a gap between the ice and the strip of snow beneath. *Fix:* fit each to its wall and join the snow to its foot.
8. **The paths are still cave-shaped.** The new snow banks, crevasses and peaks help a lot, and the edges now read as edges. But some walls still end in straight vertical cuts (`gl-gw-garden` near 26,13; `gl-gw-grumble` near 14,34), and large areas outside the paths are blank. *Fix:* round the cut ends and put a ridge or crevasse in the emptiest views.
9. **A tartan pattern shows on every cliff.** It is plainest on the purple and turquoise walls at TV size. *Fix:* smooth or enlarge the wall texture.
10. **The man on the island can't be seen from the shore.** From 32,3 the island is about 11 tiles away and the view reaches about 8, yet the goal and the floe's words both talk about him waving. *Fix:* slide the camera to him once.
11. **Nergui is still in two places at once.** Until Grumble is beaten he is in both the Flower Field and the Green Spring. *Fix:* hide `nergui4` when Lee reaches the Green Spring. His second line there ("It's gone quiet") can never be seen now, so cut it.
12. **Words left over from the cave version.** The ice door "slides up into the roof" and there is no roof. The Flower Field is called "the garden" twice. *Fix:* "slides down into the snow", and "in the field".
13. **Nergui is said to be sitting with a cup of tea at the end.** He is standing with a bag. *Fix:* "is waiting by the pool".
14. **The aurora can be seen only once.** It ends when Lee leaves for camp, and riding the sledge again doesn't bring it back. *Fix:* turn it on after every sledge ride.
15. **A plain grey brick wall stands in the snow by Tuya.** `gl-frostmoor` 25 to 27, 3 to 4, beside the way in. It is part of the camp, not this builder's work, but it looks like a missing picture. *Fix:* paint the pen or hut it stands for, or remove it.
16. **The trees behind the signpost are flat and identical**, with overlapping oval shadows (`gl-frostmoor`, top edge). Also the camp's. *Fix:* use the new snow pines.
17. **Old pixel tiles can appear instead of the painting.** This happened twice, when my script reloaded the game and jumped to the same map before its picture had loaded. Lee showed as the old pixel figure on dark tiles, and it didn't recover while I watched (up to a minute). I didn't see it in ordinary walking, reloading or riding. It belongs to the shared map code. *Fix:* in `setPainted`, don't restart a picture that is already loading, and try again if it fails.

## Round 1, checked by looking
| Finding | Now |
|---|---|
| 1 Clear Hall | Fixed: clear blue walls, snow, ice floor, soft sunbeams. The new earth bank is Major 5 |
| 2 Fight hints | Fixed on the first try, not on a retry (Major 4) |
| 3 Cave look | Much better, not finished (Minor 8) |
| 4 Pop-up messages | Fixed: they have a dark box |
| 5 Charlee under the floe | Fixed after the ride. Lee has the fault during it (Major 1) |
| 6 Grumble's place | Fixed: beside the ger, with cheese |
| 7 Ice cutter and Tuya | Fixed: work clothes and boots |
| 8 to 12 Words and facts | Fixed |
| 13 Nergui in several places | Partly fixed (Minor 11) |
| 14, 15 Old lines, two names | Fixed |
| 16 Beach look | Fixed: now pale cream snow and turquoise ice |
| 17 Biggest waterfall | Words changed to "as tall as a house", but it is off the screen (Minor 6) |
| 18 Same few shapes | Better |
| 19, 20 First view, signpost | Fixed: Nergui is in the first view, and a blue signpost marks the path |
| 21 Test failure | Didn't happen this time |

## What I did and saw
1. **Breakers.** All six parts passed, the unbroken run passed, and 14 of 14 unit tests passed. My own scripts tried these:
   - *Floe:* pressing Escape and reloading in the middle of the ride, riding there and back, and freezing the lake afterwards.
   - *Sledge:* reloading during the ride puts Lee back at the top with the chest kept, and the ending then plays properly. Reloading after the ending is fine too.
   - *Fights:* losing to Grumble gives a retry.

   No trap, no quest finishing twice, and no console errors.
2. **The way.** The goal line was right at each step I looked at, apart from Minor 10. The signpost, first view and route stones do their job.
3. **Looks.** I put 60 or so views of the six maps and the camp side by side. All six maps are in the open air and bright, and each has its own colours. No two look alike.
4. **People and words.** I read every line. Apart from Minors 11 to 13 they are clear, funny and British. The science is right.
5. **Story.** The later talk is right on screen at g100 and g110: Tuya before and after Nergui joins, the ice cutter, Nergui, Grumble and the ger. Nothing hints at what comes later, or about Kade.
6. **Play.** Sliding, wheels, sledge and hatches build on each other well. A level 14 Lee on his own, using only his first attack, beat the beetles but dropped to about a third of his health, so they are neither a pushover nor unfair.
7. **Family rules.** Nobody from the family is here. Nothing is frightening except Major 1. I recognised nothing copied from another game.
8. **Sound and speed.** The game asks for `gl-glitterway` on the five maps I checked (all but the Falls). Every ground picture is under 0.9 MB. In a small window the maps ran at about 19 to 35 thousandths of a second a frame with no graphics card.
9. **Privacy.** I found no private paths, email addresses or picture details in this place's files.

## Not checked
- Music and sound by ear, a real pad, and a real TV's speed.
- Text size on the TV: I didn't use the game's `?tv` setting, and the words looked small without it.
- Fights at Lee's true level for g64 with his real friends, the easier versions, and a real loss to the Rimewings.
- The retry fault in the beetle and moth fights, which I infer from the shared code.
- The middle of the sledge ride: I saw its start and its end, not the whole run in the real scene.
- The lines marked for the story writer, which are not the builder's job.

## Three changes that would make it most fun
1. **Play the ending out.** Let Grumble really plod in and lean on Nergui, with Lee in full view, then let the camera rise to the aurora.
2. **Let Lee steer the sledge home.** A 30 second run past the falls, the flowers and the two surprised beetles, with coins to catch and no way to lose.
3. **A skating lap against Nergui on the pond.** He falls down a hole and still wins, and Lee can try again for a silly prize.
