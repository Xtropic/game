# The Humdrums, audit round 2: FAIL

**0 Blockers, 3 Majors, 11 Minors.** Commit 503bcce, the ready-made build. Round 1's Blocker is fixed, and so are six of its seven Majors. The seventh, Thrum's size, is fixed too, but making him enormous caused two of the new Majors. All three are in the last room. I found no way to get stuck.

Content is in `tools/godlee/adv_humdrum.py` unless another file is named. Tiles are x,y. Pictures are in `test-results/` (not committed).

## Majors

**M1. Lee vanishes behind Thrum, on the very tile the goal line sends him to.** `gl-hd-hollow` 22,13.
- *See it:* beat Thrum, open both shutters, and follow "From the island, let them lift Lee to the Great Shutter". At 22,13 Lee can't be seen at all; only the top of Charlee shows, at the bottom of the screen. Picture: `adventure-humdrum-look-h6.jpg`.
- *Why:* Thrum (22,14) is now six tiles tall and covers everything just north of him. The take-off tiles are 22-23,12.
- *Fix:* move the take-off, its upward wind and the goal needle to the open side of the nest (about 18-19,12), or make Thrum see-through while Lee is behind him.

**M2. Thrum's big entrance happens off the screen.** `gl-hd-hollow`, the "met" scene, area 18-27,23-27.
- *See it:* walk in from the south. The scene starts at 22,27: "In the middle, on an island of rock, lies something as big as a barn. It lifts its head. It opens its mouth." The screen shows empty sand and no blankets. Pictures: `reveal-0.jpg` to `reveal-2.jpg`. On landing at 18,15 the top of his head is cut off too.
- *Why:* the view is nine tiles high, so it stops at row 22. Thrum's feet are at row 14.
- *Fix:* slide the view up to the island and back during the scene, if the shared code can take it. Otherwise, let the scene only be heard ("Something is roaring, up ahead"), and move the words that describe him to the landing on the island.

**M3. Thrum's picture is damaged, and at this size it shows.** `public-godlee/battle/hd-thrum.webp` and his map figure, both made by `hdthrum` in `advart_humdrum.py`.
- *See it:* start his fight. Blue blotches eat into both horns, and ragged tan patches are left in his fringe. In the fight, thin stray lines also show on his back and by his nose. Picture: `adventure-humdrum-28-fight.jpg`.
- *Why:* the recolouring to blue stops part-way across the horns and hair. The blotches are in the picture file. The stray lines are not, so they come from how the fight draws him.
- *Fix:* recolour everything except a clean mask of horns, hooves and eye. If the lines remain, report them to the battle session.

## Minors

1. **Fights float over cloud or stand in solid rock.** Hushwings: Lee hangs over a gap. Rattle beetles: Lee and both beetles stand on black rock. Choose a piece of open floor for each background; if that is only set in the battle code, report it there.
2. **Pardon is offered a new name.** After "Pardon the hushwing joins!" the game asks "What will Lee call the new hushwing?", with three random names first and `Keep "Pardon"` fourth. Pressing A quickly made mine "Sprout". Set `named.gl-pardon` in `keep`.
3. **Old goal lines during the ride home.** Over the Wool Meadow: "Whatever is roaring is up there". Over the Cup: "Up you go". Add a line for when `humdrum.out` is set, or show none.
4. **The ride looks like walking with a parachute.** Lee is at floor height, and Charlee runs along the ground and over cliffs. One picture between two maps was blank. Lift them both, and fade between maps.
5. **The new washing lines in the Hollow hang on nothing.** `gl-hd-hollow`, rows 11 and 21, over the gap. The left one also ends in a straight cut through a green cloth.
6. **The goal is out of date once the bars open.** `gl-hd-echo` 31,13: it still says "Shout from the stone" until he meets Hullo. Add "The bars are open. Who's in there?" for `call32` without `seen`.
7. **Floor and cliff top look the same.** `gl-hd-wool` and `gl-hd-green`: only a thin pale line shows where Lee can walk. Darken the cliff tops.
8. **Smudged edges are still there** (round 1, Minor 10): `gl-hd-pipes` 8,11, and both sides of the gap in `gl-hd-hollow`.
9. **Zimba's promise is out of date after the war.** At g110 she would still say "IF YOU EVER LIGHT THAT BIG LAMP OF YOURS FOR HELP". Read in the source. Add an after-the-war version.
10. **The unit test now counts 39,692 situations,** up from 25,232; round 1 gave the kit's advice as about 20,000. It passes in about 5 seconds, so this is only a warning.
11. **The builder's own Part 4 failed once and passed once.** `gl-hd-green`, by the wind hole at 11,11: the test stopped with "never got to 26,19". I pushed Lee every way from all four sides of the hole and he always walked free, so I think the fault is in how the test finds its way. I did not prove that.

## Round 1, checked again

| Round 1 | Now |
|---|---|
| B1 trapped in the east room | **Fixed.** I untied Pardon there, saved, loaded, and finished the puzzle |
| M1 the echo puzzle did nothing | **Fixed.** Side passages are dark, and the bars at 31,14 open only for the shout to the left |
| M2 "Not yet" was a trap | **Fixed.** The ladder at 26,18 works, and the island has its own goal, also after a load |
| M3 Zimba a giant | **Fixed.** She is about Lee's height |
| M4 blossom tree over the fire | **Fixed.** Fire, Zimba and painter are all clear of it |
| M5 kite over Norgay | **Fixed** |
| M6 grey ships after the war | **Fixed** for Zimba, Norgay and Pelzom, seen at g110. The painter's new lines are in the source |
| M7 Thrum too small | **Fixed in size,** but see M1 and M3 above |

Of its Minors, I saw these fixed: 1 (the first arrow), 3 (goal after walking out), 6 (crystals), 7 (moss), 11 (Charlee's landing), 12 (posts) and 14 (signpost). Minor 9 is better: there are many more blankets.

## The nine checks

1. **Breakers:** none found. I saved and loaded on the low step, both Peaks ledges, at the bars, in the dark passage, in the open gateway, with the boulder half way, after corking, on the tin ledge, with both Hollow shutters shut, on the island and after Thrum. All could go on. Reloading in the middle of the ride puts him back by the nest with his treasure, able to ride again. No page errors in the runs I read.
2. **The way:** clear, apart from M1 and Minors 3, 6 and 7.
3. **Looks:** I put all six maps side by side. They are bright and clearly different, and five of the six are outdoors. The cave is short, colourful and now a real puzzle.
4. **People and words:** I read the source. British English, short and funny, and serious in the right places. I found no false fact, from my own knowledge; I looked none up.
5. **Story:** no spoilers, and nothing about Kade. Lhamo's lines are still for the story writer.
6. **Play:** all four fights were won with auto battle and auto timing. I forced a loss to Thrum at g60 by cutting everyone's health: it says "Blown away" and starts again at full strength.
7. **Family rules:** kept. Nothing frightening, and nothing I recognised as copied.
8. **Sound and speed:** ground pictures are 0.39 to 0.69 MB. The place uses `gl-mystery`, the same tune as the Gurgles and the Muddlewood.
9. **Privacy:** nothing private in the place's source, thread notes or file names.

**The late game, g60:** Pardon joined, Thrum was beaten, the ride landed on the ledge, and Zimba joined the lighthouse and travelled with Lee. Going back in afterwards works, and he can take the ride again.

## What I could not check

- Music and sounds by ear, or speed on a real TV with a real Xbox pad. I used the keyboard.
- The islet after a load: my script turned an arrow twice and stopped. The builder's run used the islet normally.
- The whole place in one sitting. I ran the builder's six parts separately and started my own runs part-way with flags set. For some pictures I put Lee straight on a tile, including the one for M1.
- The end scene at g110, and the painter's lines there.
- The Kite Meadow has a large dark patch over its right side in my pictures. It is outside this place, so I didn't look into it.

My scripts are `tests/e2e/audit-*.mjs`, uncommitted. Some print FAIL because of mistakes in my own steps.

## The three changes that would make it most fun

1. **Show Thrum properly.** Slide the view up to him as he lifts his head and calls, with the blankets hanging all round. It is the best moment in the place, and at present Lee only reads about it.
2. **Make the ride home fly.** Lift Lee and Charlee well above the ground, with small shadows far below, and let Lee steer a little to catch bells or blankets.
3. **Use the shutters in Thrum's fight.** A gust from the side Lee opened could wobble him, so the puzzle helps win the fight.
