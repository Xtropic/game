# Emberglen audit, round 2: **FAIL**

**0 Blockers, 2 Majors, 18 Minors.** This is close. The round 1 Blocker is fixed, and so are most of the Majors. Both quests work from start to end, nothing trapped Lee, and the grannies' ending is lovely. The two Majors left are both small jobs.

## What is there, counted by me
- **Places:** 2 districts, a real lava tube map between them, 35 buildings and 10 rooms.
- **People and finds:** 37 people entries (one is a goat, and Granny Runa has two). 17 finds including 2 hats, 2 shops, 2 wild critter spots.
- **Quests:** 2 quests and 1 recruit, Una.

## What I did
- **Quests:** I played both with key presses, moving Lee by script between some legs. I tried saying no, wrong answers and talking twice, and reloaded half way through Una's quest.
- **Old story:** I played g50 to g53 on foot. The story test `godlee5.mjs` then ran through both fights to g60.
- **Later and side states:** return at g62, broken friendship, g54, night, and opening a shop.
- **Builder's test:** `town.mjs emberglen` passes, and so do the unit tests.
- **Errors:** none in my runs. `godlee5.mjs` reaches g60 but marks itself failed over two missing files. My own runs logged every missing file except voices and found none, so these are probably the voice recordings that aren't in this copy.

## Round 1's Blocker and Majors

| Was | Now |
|---|---|
| B1 Una looks stuck | **Fixed.** She goes straight to the question. |
| M1 pools glow like lava | **Fixed.** |
| M2 bright strip at night | **Fixed** in both districts and by the old valley's east gate. |
| M3 unfinished art | **Mostly fixed.** The pools, long fire, hay and sheep are far better. The ground beside the pools is now the problem (Major 2). |
| M4 white patches | Those two pictures are gone. **A different one has a patch** (Minor 1). |
| M5 Una is Moss | **Partly fixed.** She has new hair colour and a hat, but the same face, coat and pose (Minor 2). |
| M6 forty years against a month | **Fixed**, and the story is better for it. |
| M7 nobody knows the story | **Fixed**, except two people at g54 (Minor 3). |
| M8 main path lost in the districts | **Fixed there.** The goal and needle point to the gate, and the signposts are drawn. The old valley has its own gap (Major 1). |
| M9 pictures against words | **Fixed.** The basket on the head is very funny. |

---

## Majors

**1. The main story never says where to "call a debate".**
- **Where:** `tools/godlee/part5.py`, `objectives` and `goals` for g51 and g52, in `gl-emberglen`.
- **How to see it:** Hear both chiefs, then help Dr Tansy and do the cave. The goal still lists all three jobs, including the two just finished, and ends "and call a debate".
    - Nobody says that means blowing the horn at the Speaking Rock.
    - The needle disappears at g51 and g52 in the old valley, though it works at g50, g53, g54 and g55.
    - The dye scene leaves Lee south of the great spring. The horn is 16 steps away, round the water and off the top of the screen.
- **Why now:** the closer camera hides the rock, so a seven-year-old can only wander until he finds it.
- **Fix:** show only the jobs still to do. Write the last one as "Blow the horn at the Speaking Rock (north)". Point the needle at the next unfinished job: cave 6,3, Tansy 12,17, horn 17,4.

**2. Slabs like TV static lie between the hot pools.**
- **Where:** Steamrift's main square, `city_emberglen.py`, the line `m.rect(26, 12, 44, 22, "%")`. Look at 28,18 (the biggest), either side of the pools at 14 to 15 and 18 to 19, and the bottom edge at 28,22 and 42,22.
- **How to see it:** Walk out of the bath house. Grey and white speckled blocks sit on the boardwalk beside almost every pool, by day and by night. They look like a graphics fault in the best place in town.
- **Cause:** the sand tile, bleached almost white by the map's `sand` colour setting.
- **Fix:** make those tiles boardwalk (`_`) and keep `%` only under the pools. Or give them a smooth, warm stone.

## Minors

**Worth doing first**
1. **White patch on the small stone house** (`greyford/barn`). A pale strip sticks out at its bottom left. It is clearest at Ashfell 41,14, the first house inside the gate. It breaks Mathew's "no white patches" rule, so fix it even though it is small. Cut it clear in `props/greyford/barn.png`. Greyford and Frostmoor use the same picture.
2. **Una's hat looks stuck on.** On her "A new friend" card it is a flat blue cap covering half her head, with two square flaps on her cheeks. The face, sailor coat and pose are still Moss's. Recolour the coat strongly, and redraw the hat or leave it off.
3. **Two people still feud after the handshake.** At g54 Orm says "Halt! Are you a Steamrift?" and Thorbjorn hasn't spoken to his cousin. Use `glDebateDone` for their `sw()`, not `glVent`.
4. **The forge, the clan hall and the bath house share one picture**, and nothing outside says which is which. Lee needs the forge for Una's quest and both shops are indoors. The directions are good enough, but hang a sign on each: an anvil, a shield, a towel. A sign on Ylva's door would help too.
5. **Old Grumbler is cut off.** He now really goes off, which is great, but the top of the screen hides all but the bottom two or three tiles of a "forty metre" spout. Slide the camera up while he blows.
6. **The nine chairs aren't there.** The text says "nine chairs" and "a goat in the best one". The screen shows one sparkle, half hidden by the Geyser Hut's roof (34,5), and the roof covers Lee as he sits. Draw the chairs, one tile further up.

**Smaller things**

7. **"That's one."** The game still says this after the first and the second witness, and lists all three again. Say who is left.
8. **Favours page:** it still says "Granny Ylva (Granny Ylva's house)". It should say Ashfell Ledges.
9. **Una has no portrait when she talks**, though recruits should have one.
10. **Broken friendship:** Ylva and Una still chat happily and hand out quests, while Leif next door says "I've nothing to say to you today."
11. **The chiefs repeat themselves.** Talk to Grimma, then Bolli, and the same five lines play twice, with the far-off chief answering from across the valley. Shorten the second one.
12. **A line that can't be reached:** Una's "Next one in an hour and a half. EVERYONE'S coming." She has already left.
13. **Double speech marks.** Runa's first line appears as `""Old turnip"?`. Use single marks inside speech.
14. **Words without pictures.** Asa is "stirring the pot" but stands on a rug with no pot. Freydis's "tomatoes" are plain green bushes. Una's wall of drawings is a bookcase. The mud pots are stone tubs with wooden spoons.
15. **The egg in a sock** (Steamrift 28,8) is still half behind the small steamy house, not "round the back of the baths".
16. **Steam is still hard-edged see-through circles.** Blur them.
17. **The old valley now looks plainer than its districts.** The big pool by the lava field is a flat turquoise oval with a grey rim. The new path at 30,12 to 33,15 still has ruler-straight edges.
18. **Hot pink doors** at Ashfell 37,8, and a magenta stall by the Long Fire, spoil the clan's dark, sooty look. Use dark red.

## What is good
- **Words:** short, clear and often very funny. The best are the basket disguise, the cat on the jug, "I'm holding a poker" and "It just said FROWN".
- **Facts:** I checked each one from my own knowledge and found nothing false. That covers geysers, pool colours, basalt, lava drips, pumice, obsidian, two-coated sheep, moss, the board game and the rift's speed.
- **Story safety:** nothing hints at what comes later and nothing suggests anything about Kade. No family member fights.
- **Links to the main story:** the chiefs send Lee, he says his plain line, the grannies promise to come, and `emberglen.done` is set.
- **Places:** Ashfell and Steamrift feel different, no two houses side by side are alike, and black rock lies all round with no clouds.
- **Lava tube:** a proper little place now, with an echo, a hollow wall and a side tunnel. It is dark but short, with lamps and crystals.
- **Files:** ground pictures are 0.59 MB, 0.71 MB and 0.09 MB. I found no private details in this town's source or notes.

## What I could not check
- An Xbox pad, real speed or stutter, and how the music sounds.
- Losing a fight. The two story fights were won by the game's own auto-play, so I can't judge how hard they feel. I didn't fight the wild critters.
- Buying an item. The shop opens with the right stock and prices, but I didn't confirm a purchase.
- Arriving by boat. I set the later stages by hand.
- Screens at 1920x1080. Everything was viewed at 1280x720.

## The three changes that would make it most fun
1. **Make Old Grumbler huge.** Slide the camera up, shake the screen, roar and soak Charlee. Then let him go off by himself every few minutes, so Lee can count down and shout "NOW!"
2. **Make the king's game a real puzzle.** The words still give the answer away. Show the board and let Lee slide the king: one easy, one with a trick, one proper test.
3. **Let Biscuit lead the sheep.** Open the pen and have the sheep follow the goat through the lanes to the bakery, with Lee trying to turn them round. It would bring Ashfell to life and give the town something to do that isn't talking.
