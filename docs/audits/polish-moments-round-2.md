# Opening, ending and minigames: polish audit, round 2

**FAIL.** 0 blockers, 2 majors, 14 minors.

Commit 5f4ed980, branch cloud/polish-moments, played on the ready-made copy of that commit (the uncommitted derby edits in the worktree are not in it). Real browser with graphics on, 1920 x 1080, television view, stand-in Xbox pad, 23 December 2026. Pictures named below are in `/private/tmp/claude-502/s/962014160763/scratchpad/audit2/`.

Round 1's blocker is cured and nothing traps Lee or loses progress. Two things still let down the biggest moments, and both are small to fix.

## MAJOR

### M1. The Starwing is still an ordinary bird once it is Lee's
- **Repeat:** play the end from the top of the Spire. A dragon with golden wings hatches, and the "A NEW CRITTER!" card now shows it too. As soon as the card closes, a small blue and white Puffwing stands beside Lee instead. It is there for the slap, after the credits, and after closing and reopening. The Party page shows the dragon at the same time.
- **Pictures:** `finc/048`, `051`, `052`, `083`, `084`; close up in `owl.jpg`; Party page `sw/003-tab0-down.jpg`, map `sw/000-map.jpg`.
- **When:** whenever the Starwing is the critter at Lee's side. The game puts it there by itself if he has no other critter with him. If he has one, he sees the bird when he picks the Starwing.
- **Cause:** `src/edition/company.ts:89`, `critterLook()`, has a special case for the glass crab but none for the Starwing, so it gets the picture of its hidden kind, `mistwing`. Fights, the training ring and the League use the same function, so they should be wrong too. I read that in the code and did not see it in a fight.
- **Why it matters:** it is the answer to the mystery of the whole game, and his last present. It turns into the commonest bird in the game in front of him.
- **Smallest fix:** `if (id === "gl-starwing") return "starwing";` as the first line of `critterLook()`. Add a check that map, card and Party page agree.

### M2. Lord Umbrax and Commander Skarra are not there when Lee meets them
- **Repeat:** play `umbrax` from the Gloam. "By a grey pool, sits Lord Umbrax." The room is empty except for Lee and a small basin. For 11 lines Umbrax speaks, touches Charlee's paw and turns him grey, and none of it is shown. The next picture is Lee already becoming God Lee. Pictures `t2/016` to `t2/027`.
- **Also:** `bridge9`. "Across the grey bridge stands Commander Skarra." Nobody is on the bridge, and Mr Pottle isn't either. If Lee chooses to fight, no picture ever comes. Pictures `t2/000` to `t2/014`.
- **Cause:** `gl-keep` has no people in the story file at all, and `gl-gloam` has only two grey townspeople. `src/cutscene/hooks.ts:56-57` hooks only the moment after each.
- **Why it matters:** these are the two face-to-face meetings the whole story leads to, and the "last great choice" is made in an empty room.
- **Smallest fix:** two held pictures from figures already painted. One of Umbrax, Lee and Charlee, hooked on "At the end of a long grey hall" (the `gl-spire` picture without the lanterns is nearly it), with Charlee greying if easy. One of Skarra facing Lee and Mr Pottle, hooked on "Across the grey bridge".

## MINOR, worst first

1. **The well breaks, then is whole, then is broken** (worse since round 1's fix). `gl-burst` holds the broken well through four lines about Lee blazing gold and the ship. Then, on the line "And the old stone well... cracking straight down the middle", it lets go and shows the square with the well undamaged. `t1/016` to `t1/021`. `src/cutscene/moments.ts:167`. Fix: hook the golden picture on "For a few seconds", the ship on "Then light", and the well on its own line. If time is short, `hold: 5` at least covers the right line.
2. **After the choice, Umbrax is still standing there.** Lee seals him on an island, or turns away and leaves him, and he stays in the room while Nan gets her light back. Nan and her kettle are not there. `finb/020` to `025`, `finc/019` to `023`. Fix: a held picture of Nan with a spark in her palm, hooked on "Nan. Hold out your hand."
3. **White patches on the house behind Mr Pottle.** The roof hoops are filled with white, a larger one on the right and a smaller one on the left, and the sign has made-up letters. `pot.jpg`, `mi-pottle/003`. It is the harbour painting, so probably the look session's to fix.
4. **Bertram's hat.** The story says a woolly hat he never takes off. In `gl-lanterns` it is now a flat brown bowler that doesn't match the painting, and the figure used everywhere else in the game is still bald, so the joke is spoilt long before the end. `finb/034`. Fix: draw a knitted bobble hat, and the same on his map figure until the hatch.
5. **Small notices print across the big pictures.** "New field note: The spectrum", then a tiny second "GOD LEE!", sit in the top left of the God Lee picture with no plate. Blaze has the same. `zy.jpg`, `t2/030`, `033`, `050`. Fix: keep notices back until the picture lets go.
6. **The derby start card has no plate** at this commit, so ants, moss and planks run behind the words, and Gerald starts about 4% from the left edge. `mi-derby/000`. The uncommitted edits look aimed at both. I didn't test them.
7. **Light Bender's start card** has the light beam and board running through "Press A to start". `mi-pottle/061`. Same plate as the crane and organ. Mr Pottle Says and Shadow Cave lack one too, and the Island Maker's words run over the bright island.
8. **Mr Pottle's moves.** Tip still shows a second hat above the one on his head. Spin still squashes him to about a third of his width. `mi-pottle/003`, `014`. Clear enough to play, but odd.
9. **Glows leave a dirty ring on bright skies.** Round the sun in the race the sky goes darker and greyer than the rest. `race-crop.jpg`, `t1/038`. `src/cutscene/kit.ts:31` and `:153` fade to black see-through instead of the glow's own colour. Fade to the same colour at 0 and it goes everywhere at once.
10. **Mo's racer has two names.** Before the race Lee says "Mo's lent us Zoom", and in the race it is "Speedy". Mo talks about Zoom elsewhere too. Rename it in `src/ui/derbyScene.ts:33`.
11. **Words that no longer match pictures.** Daddy cries that the egg "had turned into a bird" while a dragon is on the screen. "Nan sits down very suddenly on the sand", but she stands holding her cup. The memory "The water came back" (Sunmarch) shows no water, only a dark smudge with nothing above it. `finb/055`, `t1/051`, `gh/endings/enda-006`. A one-word change ("something with wings") mends the first.
12. **Captions overlap for about a second** as one memory melts into the next. The worst is the long "And don't forget" list, ghosting over "And every single time, you came home." `fina/094`. Fade the old words out before the new picture comes in.
13. **Leaf Catch:** one boot dangles below the basket, so Lee looks as if he is sitting in it. `mi-derby/042`. Flat shapes beside painted people, as in round 1, also in the crane, organ and lighthouse.
14. **Crane, last lift:** the button words lie half across the dark shaft and are covered by the wheel as it goes down, and they stay up after he has won. `mi-crane/009`, `010`.

## Round 1's list, checked again

| Fault | Now |
|---|---|
| B1 crane and organ slow down | **Fixed.** Crane left running over 2 minutes: 60 frames a second in all 12 readings, slowest frame 27 thousandths of a second, 2 shapes on the plate layer throughout. Organ the same |
| M1 broken last card on reopening | **Fixed** in all three endings: black behind, God Lee there, "PRESS A" |
| M2 Starwing changes creature | **Card fixed, map not.** See M1 above |
| M3 Nan cut off | **Fixed.** She is whole, though standing |
| M4 "GOD LEE" in the edge | **Fixed.** Starts about 10% in |
| M5 Island Maker edges and small words | **Fixed** |
| M6 derby start at the edge | **Mostly fixed.** Names are inside the safe area, Gerald's body only just at the start |
| Difficulty words, light all round, slap picture, title plates on crane and organ, derby buttons, Island Maker goal and B to leave, "Three friends", chiefs out of the water, cloud edges, Menu label on the last card, skip words | Fixed |
| Hat, Pottle's moves, burst picture, no picture for fighting Skye, two styles | Still open, above |
| Quarry scene over the square | **Not a fault.** It was the tester's starting place. From the real start it plays in the quarry |

## What was played

- **Opening:** title, New Game, difficulty, B back, morning, six lines, walking free about 40 seconds after starting. All words large enough and inside the edge. B skips it cleanly.
- **All three endings from the top of the Spire,** with the last fight won for me: choice, colours coming back, Lantern Night, walking to Bertram and Orla by pad, the quarry, egg, slap, memories, credits, last card, reload, Continue, carrying on, second reload. Menu does nothing on the last card. The Grey ending's credits were skipped with B. Memories matched the choices made.
- **Moments from their right maps:** grey ship, burst, race, dome, ordinary, Spark, lamp, God Lee, march, blaze, reunion, and Skye by the "fight" choice. The rest (dock, grey face, lamp dies, Skye by talking) from GitHub's pictures of the same commit.
- **Every minigame won, lost and left at the start and part way:** derby (2nd and 3rd), Mr Pottle, Why Chain, Light Bender, Shadow Cave, Leaf Catch (25 and 6 leaves), crane, organ, Island Maker. Light Bender and the Island Maker can't be lost. The crane's "lost" was only an overbalanced load, set aside after a few seconds. All held 60 frames a second, and every measured word was at least 24 px and inside the edge.
- **GitHub's minigame run is marked failed** for "no won.crane". There each step of the crane took nearly a second on a machine with no graphics, and the test gave up on the last lift. Here the crane was won in 15 seconds, so I count it as the test's fault, not the game's. It will keep failing until the test allows for it.
- No page errors in any run.

## Good, and must not be lost

- The slap. One picture, one word, and it lands.
- Bertram, Orla's note, the egg and the slap in one short walk. It is warm, funny and quick.
- Colour sweeping back over each land as a rainbow.
- The memories are really his, and honest about broken friendships.
- The family cards and "Made for Lee, with love from Uncle Mathew."
- Kind losing: "A new tune. But not THIS tune", "The rest blew off the mountain".
- The opening: funny, and he is walking within a minute.

## Not checked

- An Xbox, a real pad, a real television. A Mac holding 60 frames a second does not prove an Xbox will.
- Sound. I can't hear, and the copy was not checked for how voices fit the pictures.
- The Starwing in a fight, the training ring or the League (M1 is from the map, the card and the Party page).
- The whole story played through. I started each moment on its right map at its right stage, with fights won for me.
- Walking to the person who offers each minigame. They were opened directly.
- The crane's tipped load being set down, and a derby finish in 4th.
- The pad unplugged or asleep mid-scene.
- The uncommitted derby changes in the worktree.
