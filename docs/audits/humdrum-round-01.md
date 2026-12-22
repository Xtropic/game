# The Humdrums, audit round 1: FAIL

**1 Blocker, 7 Majors, 15 Minors.** Commit 01d8eb4, the ready-made build. The story, the jokes and the ending are good, and the fights are well judged. But one ordinary save and load shuts Lee in a room for good, the echo half of the puzzle can be ignored completely, and several pictures are wrong on a TV.

All content is in `tools/godlee/adv_humdrum.py` unless another file is named. Tiles are x,y.

## Blocker

**B1. Loading a save in the east room of the Wool Meadow traps Lee for ever.** `gl-hd-wool`, room 34-39,10-17.
- *See it:* turn the arrow at 20,14, go into the east room, play the long pipe, untie Pardon and choose "Let him stay there". The game autosaves. Close it and load. The blanket at 32-33,13-14 is down again. Holding left against it on both rows does nothing, no route leads out, and loading again gives the same result. The goal line says "Now the middle one", which is outside. Picture: `test-results/adventure-humdrum-trap-1.jpg`. Script: `tests/e2e/audit-trap.mjs`.
- *Why:* the map's `resets` clears `humdrum.wv` on every load, not only when he walks in, and the only arrow is outside. The unit test passes because it doesn't try loading a save where he stands.
- *Smallest fix:* take out `m.resets.append(WV)` for this map. Then add "save and load here" as a move in `tests/unit/adventures.test.ts`.

## Majors

**M1. The echo puzzle does nothing.** `gl-hd-echo`, stones at 8,24, 24,23 and 36,12.
- *See it:* I crossed the whole cave without shouting once, in 71 tiles. The passages are bright lilac and easy to see, while the words say "too dark to see far", "off into the dark" and "all of them black". Half of the place's puzzle idea can be skipped.
- *Fix:* put real dark over the side passages (`m.shroud`, lifted by each stone's `call` flag), and make at least the third stone necessary, for example with a gate that opens when Lee shouts left and is answered. Keep the crystals bright.

**M2. On Thrum's island "Not yet" is a trap, and the goal line is wrong.** `gl-hd-hollow`, 17-27,12-18.
- *See it:* fly over, talk to Thrum, choose "Not yet". The wind blocks the path at 22,19 and there is no way back, so he can't rest or leave until he wins. The goal still says "Stand on the left edge and let it carry him to the island". After a load it says "Shut one", and both shutters are across the gap.
- *Fix:* add a ladder from the island to the south path, as the other ledges have, and a first goal for when he is on the island ("Go and talk to him").

**M3. Zimba is a giant.** Every map she stands on, first seen at `gl-hd-step` 29,11.
- *See it:* she is about two and a half times as tall as Lee, and far taller than Norgay and Pelzom beside her.
- *Why:* `people/hd-zimba.webp` is 447x924, but its entry in `public-godlee/painted/people/rig.json` still says 204x422, so she is drawn about 2.2 times too big.
- *Fix:* save the map figure at 204x422, or redo its rig entry.

**M4. The blossom tree hides Zimba and half the camp fire.** `gl-hd-green`: tree at 23.4,23 (5.4 wide), fire at 24,19, Zimba at 26,19.
- *See it:* walk to the fire. Only Zimba's hat, face and one boot show. This is the rest spot and the talk that explains the puzzle.
- *Fix:* move the tree and its "look" tile about six tiles left, clear of the boulder's route.

**M5. A giant kite covers Norgay the kite-mender.** `gl-hd-step`: Norgay at 21,13, kite item at x 20.6, y 16.
- *See it:* stand at 21,12. The kite's face covers him from the waist down.
- *Fix:* move the kite to about x 15, y 17, away from anyone.

**M6. The grey ships are still flying after the war is won.** `gl-hd-step` and `gl-hd-green`, function `since(32)`.
- *See it:* at stage g110 Norgay says "The grey ships fly low now, in a line, always east", and Pelzom says the geese won't land. The painter's line and Zimba's "it's the Grey" use the same open-ended stages.
- *Fix:* add a fourth set of lines for after the war (g108 on), and a version of Zimba's request without the Grey.

**M7. Thrum is no bigger than Lee in his own fight.** `data/battle/gl-adv-humdrum-thrum.json` and `-late`; also `gl-hd-hollow` 22,14.
- *See it:* the words say "as big as a barn" and "ten times Lee's size". In the fight he is about Lee's height; on the map, a little over twice. The big moment looks like a boy and a calf.
- *Fix:* draw him much bigger in both places. If the battle size can only be set in the battle code, ask that session; until then, soften the words.

## Minors

1. **The Pipe Peaks need one pull.** `gl-hd-pipes`: the big arrow at 22,20 starts the right way, so only the arrow at 13,8 matters. Start the big arrow pointing right.
2. **Goal lines give away the answers.** `gl-hd-wool`: "low first. The long one is on the right." `gl-hd-hollow`: "Shut one." Give the aim first, and the answer only after a wrong try.
3. **Out-of-date goals if he walks out before the ride.** After the hum and the treasure, the Wool Meadow says "Whatever is roaring is up there", the Cup says "Up you go", and the ledge says "Through the archway!" Add a line for "treasure found, ride not taken".
4. **Zimba is in several places at once.** She is on the ledge (29,11) and by the fire (26,19), with the short cut between them; another stands in the Wool Meadow (18,19). In the Hollow and on the ledge too, until the ride. Hide each one once the next has been met.
5. **She says there's a short cut, but it is bolted from the inside.** If she used it, say she bolted it behind her.
6. **Crystals in solid rock.** `gl-hd-echo`: 39,21, 3,26, 17,24, 27,22 and others sit in or across walls; the one at 39,21 floats in black. Move them on to floor.
7. **The moss cave has no moss.** `gl-hd-echo` 36,28: the words say "thick with moss, floor to ceiling"; the picture is purple rock and two toadstools.
8. **Pardon doesn't match his words.** `gl-hd-wool` 38,15: "wound up so tightly in blue wool that only his ears stick out", but he is a small green flyer with no wool. The hushwings Lee fights are purple.
9. **"Two hundred blankets, all the way round" are five.** `gl-hd-hollow`, row 6. Hang more on the side walls, so their flying away is worth seeing.
10. **Smudged edges.** Floor colour spills over the clouds and cloud spills on to the floor: `gl-hd-step` 30-31,17; `gl-hd-pipes` 24,14 and 8,11; `gl-hd-green` 23,3; both sides of the gap in `gl-hd-hollow`.
11. **Charlee stands on the cliff face after a flight.** `gl-hd-pipes`, landing at 9,11. Put him beside Lee on floor.
12. **Washing lines hang on nothing.** `gl-hd-step` 25,10; `gl-hd-wool` 11,13 and 22,17, the last one over a rug. Add posts.
13. **The rattle beetles blame shouting that may not have happened.** `gl-hd-echo` 36,17-21: "All that shouting has fetched them", even if Lee never shouted. M1's fix may cure it.
14. **Nothing on the Kite Meadow points here.** `gl-kitemeadow` 0,7 is a bare bridge, and Lhamo's lines aren't in this build (the thread file leaves them to the story writer). Add a signpost.
15. **Small for its map.** The six maps cover 53 screens, but only about 17 screens' worth is floor; the way through is about 1,090 tiles, or 3 minutes at a run. The unit test counts 25,232 situations, over the kit's advice of about 20,000.

## The nine checks

1. **Breakers:** B1 and M2. These were fine: refusing Zimba; using the shutter before being asked; wrong arrows; leaving the Peaks half way; the boulder going back after leaving or loading; loading on the Peaks ledge, the Cup ledge, the island, after Thrum, after the hum and at the end; taking the treasure twice; walking out without the ride. No page errors in my runs.
2. **The way:** clear, sometimes too helpful. The size is adequate.
3. **Looks:** six maps side by side are bright and different. Five of the six are outdoors, about four fifths by area. The faults are M3-M5, M7 and the Minors.
4. **People and words:** I read every line in the source. British English, short and funny, and serious where it should be. I found no false fact, from my own knowledge; I didn't look any up. One to soften: bar-headed geese do cross the Himalaya, but mostly by the passes, not "right over" the peaks.
5. **Story:** no spoilers, and nothing about Kade. The link to the main story is good. M6 is the fault.
6. **Play:** the Cup and the Hollow are the best puzzles. The caves and the Peaks are too thin. Four fights.
7. **Family rules:** kept. Nothing frightening, and nothing I recognised as copied.
8. **Sound and speed:** ground pictures are 0.38 to 0.67 MB.
9. **Privacy:** nothing private in the place's own source file, thread notes or test.

**Fights.** I simulated 40 goes at each setting. On Normal, good timing wins all four early fights every time. Never timing a hit or a block wins 40 of 40 against the hushwings, 38 against the rattle beetles, 11 against the sock beetles and 1 against Thrum. That is a good rise. The late Thrum takes 12 to 16 rounds, which is long.

## What I could not check

- Music, sounds and voices, by ear; and speed on a real TV or with a real Xbox pad. I used the keyboard on a machine with no graphics card.
- Losing a fight on screen. I tried to force a loss against Thrum and the auto battle won, so the retry is read from the code only.
- The late ending. At g60 I beat Thrum, took the treasure and walked out, but didn't take the ride, so I haven't seen Zimba join the lighthouse. Nor did I see Pardon join as a critter; I only met him before Lee has a kennel.
- The painter's and Zimba's lines at g110 are from the source; Norgay's and Pelzom's I saw in the game.
- I moved Lee straight to places to photograph the maps, and started some runs part-way with flags set. The builder's own test, which I ran once from start to finish at g21, passed.

My scripts are `tests/e2e/audit-*.mjs`, uncommitted. Some stop with FAIL because of mistakes in my own steps, not faults in the game.

## The three changes that would make it most fun

1. **Make shouting matter.** Real dark that lights up along the passage as the echo travels, and a last stone where the wrong-sounding answer is the way on.
2. **Make gliding the star.** It is meant to be the main thing to do, but there are only a few short hops and the ride home is told in words. Add one long flight across the Peaks with two landings to choose between, and show the last ride over all six maps.
3. **Make Thrum enormous.** Fill half the screen, and let Lee use the shutters during or just before the fight to blow him off balance. Then hang the walls with blankets and let them all fly away at once.
