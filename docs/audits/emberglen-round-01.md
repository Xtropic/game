# Emberglen audit, round 1: **FAIL**

1 Blocker, 9 Majors, 13 Minors. The town is large, warm and often very funny, and I found nowhere that Lee gets trapped. It fails on four things:
- one quest that looks broken half way through
- pools that turn into lava at night
- unfinished-looking art
- townspeople who don't know the story is happening

## What is there, counted by me
- **Places:** 2 districts of 48 x 34 tiles, 35 buildings, 10 of them with rooms.
- **People and things:** 36 people entries (one is a goat, and Granny Runa has two), 14 things to find including 2 hats, 2 shops, 2 wild critter spots.
- **Quests:** 2 quests and 1 recruit, Una.

## What I did
- **Quests:** I played both with pressed keys, overlapping each other and at stage g50. I tried a wrong answer and talking twice. My script's first try at "Not now" didn't register, so I did not test refusing a quest properly.
- **Saving:** I reloaded half way through Una's quest. The quest flags and the map were kept.
- **Old story:** g50 to g54 on foot in one run, with a trip through both districts. Separately, the drill fight opens at g54, and the last page works at g55 and leads on to g60.
- **Townsfolk lines:** checked before the debate, at g54, and at g62 with the land's friendship broken.
- **Pictures:** 40 photos cover both districts, plus every room, dusk and night, the notebook, a shop, a critter fight and Una joining. Nearly all were at 1280x720, with one at 1920x1080. For photos I placed Lee by script.
- **Builder's test:** it passes, and so do the unit tests. It gets past the Blocker only because it is written to choose "Just chat".

---

## Blocker

**B1. Una's quest looks stuck when Lee comes back with the answer.**
- **Where:** `tools/godlee/cities.py`, `City.quest`, the `busy` loop. Seen with Una at Steamrift 39,6.
- **How to see it:** Get all three times. The game says "Tell Una the three times". Talk to Una. She says "Ask who heard Old Grumbler today: Leif... Thora... Big Helga", with "I'm on it" highlighted and "Just chat" below. "I'm on it" closes the box and nothing happens. The quest only carries on if Lee picks "Just chat". A seven-year-old will think it is broken.
- **Cause 1:** the loop runs from the last step to the first, so step 1 ends up on the outside. The quest giver always repeats step 1. I saw it at Una's steps 2 and 3. From the code, Granny Ylva does the same, and so does every city quest with more than one step.
- **Cause 2:** when the giver is also the person a step needs, that talk is buried under "Just chat".
- **Smallest fix:** loop with `range(1, len(steps) + 1)`, so the newest step wins. When a step's `who` is the giver, run that step's talk straight away instead of the reminder. Then make `town.mjs` fail if a quest needs "Just chat".

## Majors

**M1. After dark, every hot pool glows like molten lava.**
- **Where:** `src/world/atmosphere.ts`, `LAMPS.boiler`. All of Steamrift's pools.
- **How to see it:** Visit Steamrift at g55 with night light. The pools are white-hot with orange halos, and the bather and Embla stand beside them. The story sets dusk at the debate and night at the feast, so anyone exploring after the debate sees this. It is also untrue: hot springs don't glow.
- **Fix:** no lamp for `boiler` tiles on this map, or a faint pale blue one.

**M2. At night a bright strip shows along the edge of the map.**
- **Where:** both districts, for example Ashfell 12,30. The old valley's east edge does it too. The darkness covers only the map (`atmosphere.ts`, `W` and `H`), not the 3 extra tiles of land painted round it.
- **How to see it:** Stand in the Backs at night. The bottom of the screen is daylight grey with a hard straight line.
- **Fix:** make the darkness cover the extra land too. This is shared code, so Cloudspire probably has it as well.

**M3. The town's showpieces look unfinished.**
- **Pools:** flat turquoise ovals with thick grey rims. The steam is a stack of see-through ovals, and floorboards show through it. Each pool sits on a square mat of grass in the middle of the boardwalk. At 1080p this is very plain.
- **The Long Fire (Ashfell 22 to 25, 15):** four separate daisies in a row, not one long fire.
- **Hay in the sheepfold:** plain yellow rounded squares.
- **Embla's line:** she says "See the orange round the edge? And the green?" There is no orange or green on any pool.
- **Fix:** repaint `hotpool` with an orange and green rim, soft steam and rock or planks round it. Paint one long hearth. This would lift the whole town.

**M4. White patches on two building pictures.** Mathew's rule is none on any picture.
- **Where:** the tall thin house (`clanghammer/millhouse`, used 3 times) and the big hall (`clanghammer/enginehall`, used for the forge and the baths). See Steamrift 28,11 and 31,11, on the left edges by the balcony, lamp brackets and side porch.
- **Fix:** cut those holes clear in the two source pictures and repaint. Run `whitecheck.py` on them.

**M5. Una is Moss.**
- **Where:** `FOLK["eg_una"]`, which is `rc-moss` with a colour change.
- **How to see it:** Put the two side by side. Hair, face, jacket and pose are the same. Only the boots and rope change colour. Moss is a recruit too, so Lee can own both. Cloudspire's Dema is made from the same figure. The rule is that a recruit keeps one face.
- **Fix:** use a painted figure that isn't another recruit's, or change the hair and coat strongly.

**M6. The feud is a month old in the story and forty years old here.**
- **Where:** Granny Ylva and Granny Runa.
- **The clash:** Nan and both chiefs say the trouble began a month ago. Uncle Thorbjorn agrees ("for a month"). The valley child has one parent from each clan. But Ylva says "We're not supposed to visit. So we send our moves", and Runa hasn't seen her face in forty years.
- **Fix:** give the forty years another reason. For example: "We fell out over who cheated. Neither of us would go first. And now the clans aren't speaking either." This also makes the ending stronger.

**M7. The new districts don't know the story is happening.**
- **Sneezing:** Nan says the whole town is sneezing grey, and Dr Tansy says "Everyone's got them". Nobody in either district sneezes or mentions it.
- **Hot water:** Bolli says Steamrift's water is going cold. Leif boasts of "Hot water for nothing, day and night!" beside six steaming pools.
- **After the debate:** at g54 the spring has just gone stone cold and it is an emergency. Thorbjorn is already back from a Steamrift birthday party "on Tuesday", and nobody is worried.
- **Fix:** use `sw()` on about five people. Before the cure, a sneeze and a worry that the baths are cooler than last month. At g54, one frightened line each. Save the party lines for after `glVent`.

**M8. The main path disappears inside the districts.**
- **How to see it:** At g53, stand in Ashfell. The goal says "the Speaking Rock (north)", but it isn't north of there. The gold needle only works in the old valley. At g51 the goal is "the spring cave, north-west", and Ashfell has one big cave mouth, the lava tube, which is the wrong one.
- **Signposts:** the two in the old valley (2,12 and 31,14) are only sparkles. No sign is drawn, so nothing shows that two districts lie that way.
- **Fix:** the game already supports `"g53@gl-eg-ashfell"` goals. Add "Go back to the old valley (east), then...". Give the needle a goal at each gate. Draw two real signposts.

**M9. People's pictures contradict their words.** Repeated townspeople are fine. These don't fit what is said:
- "Someone hiding behind a hood" is called "he", but the picture is a woman in a headscarf (Shirin). Calling a headscarf a "disguise" could also be unkind. This is the most important one to change.
- The bather is "wrapped in a towel" but wears a full robe and carries a teapot.
- Grandpa Ketill, at the baths with his floating stone, is a monk reading a book.
- Snorri is Pasang, a named story character, in blue.
- Leif, who washes everything, holds a coal shovel.
- **Fix:** swap the figures, or change the words to suit.

## Minors

1. **"The lava tube is quickest" is false.** From Ylva's door to Runa's it is 65 steps by the tube and 61 through the valley. Say "The lava tube is more fun", or move the tube mouth.
2. **A find nobody can see.** The egg in a sock (Steamrift 29,8) is completely hidden behind the tall thin house, and so is Lee. It also says "Behind the bath house", which is the building next door. Move it a tile or two left. Lee also vanishes at Steamrift 18,10 and 7,21, and Ashfell 11,10.
3. **A joke that can't be reached.** Una leaves as soon as she joins, so "I've put out chairs. EVERYONE'S coming. Even Biscuit" never shows. Give it to somebody else.
4. **A rainbow at night.** Old Grumbler's rainbow needs sunshine, but the quest can be done at dusk or night, and it is always "half past five". Change that line when the light isn't day.
5. **The shawl isn't on the washing line.** The sparkle is at 35,32. The line hangs over the street above, three rows up.
6. **Hard edges on the new paths in the old valley** (30,12 to 33,15). They look like pasted rectangles beside the soft old path. Repaint the join.
7. **14 of the 35 buildings aren't turf.** They include two tropical stilt huts with thatch. The house at Ashfell 37,8 says "It's a TURF house. It's MADE of mud", but it is stone with a slate roof.
8. **"That's one."** The game says this after the first and the second witness, and always lists all three. Say who is left.
9. **Favours page:** it says "Granny Ylva (Granny Ylva's house)". It should say Ashfell Ledges.
10. **Una has no portrait until she joins.** Recruits should have one. The join card shows she has a picture to use.
11. **When the land's friendship is broken,** most people turn cold, but Ylva, Una and Thora still chat happily and hand out quests. Ylva even says the clans are friends.
12. **Rooms go very dark in the daytime.** Drifting cloud shadows are drawn indoors as well (`painted.ts`), and three can overlap on one small room. Turn them off for rooms. The old rooms do it too.
13. **Going to the same district map twice loses the painting,** and old pixel tiles appear (`painted.ts` `destroy`, where the unload races the load). I found no way for Lee to trigger this in normal play, but a future story step could.

## What is good
- **Facts:** geysers, basalt, lava tubes, obsidian, pumice, moss, two-coated sheep, mud pots and pool colours are all sound, checked from my own knowledge. The mud pots line "lovely for your skin" is the weakest, because real ones can be acidic.
- **Story safety:** I found no hint of later events and nothing about Kade. No family member fights.
- **Setting:** black rock all round and no clouds. The land's own theme is selected in all the maps, softer in rooms.
- **Files:** ground pictures are 0.59 MB and 0.68 MB. I saw no private details in this town's source.
- **Text:** the box grows to fit, and nothing ran off in the screens I saw.

## What I could not check
- An Xbox pad, real speed or stutter (this machine draws in software), or how the music sounds.
- Most screens at 1920x1080.
- Any fight to its end. The critter fight and the drill fight both open, but I didn't see a win or a loss.
- Buying something. I opened the forge's shop only, with no coin.
- Refusing a quest, as explained above.
- Arriving by boat in the later story. I set the stage by hand instead.
- The tide road at the south edge, because my script ran out of time.

## The three changes that would make it most fun
1. **Let Lee see Old Grumbler blow.** At the moment the best thing in the town is only words. Shake the screen, send a white tower up past the top, roar, and soak Charlee. Then let him go off by himself every few minutes, so Lee can count and shout "NOW!"
2. **Make the lava tube a real place.** The two mouths join directly, with nothing between. A short dark tunnel with an echo, glittering walls, one side passage and a treasure would be the thing Lee remembers.
3. **Make the king's game a real little puzzle.** The words give the answer away. Show the board and let Lee slide the king out: one easy, one with a trick, one proper test. Also put some sheep in the empty sheepfold, and let them all follow Biscuit.
