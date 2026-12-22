**FAIL**: no Blockers, 2 Majors. Both should be quick to fix. Everything else now works, and it is far better than round 1.

I played the frozen build (445f1bc) with real key presses and looked at every map and room. Photos are in `audit-tw2/test-results/`. My scratch scripts are `aud.mjs` and `s-*.mjs` in `tests/e2e/` there.

## Majors

**1. Captain Nod is Chief Bolli, and other townspeople wear recruits' faces.**
- **Where:** `tools/godlee/city_tidewhistle.py`, `FOLK`. `captain=dict(of="bolli", hue=0)`, Stilt Rows (42,19), g50 onwards.
- **What Lee sees:** the same jumper, bread and face as Bolli, with no colour change. At g50 the goal on screen reads "Hear both chiefs: Grimma (west) and Bolli (east)". A child will think he has found Bolli.
- **See it:** `S-bolli.jpg` and `z-bolli.jpg` (Bolli in Emberglen), `q-captain.jpg` (Captain Nod).
- **More in the same list, also `hue=0`.** I compared only Bolli side by side; these come from the data:
  - Spinning girl (Ridge 26,28) is Hetty.
  - Mr Driftwood (Ridge 34,13) is Farmer Pike.
  - Cook Dollop is Bramble.
  - Joiner Tarn is Well-digger Clem.
  - The net girl (Stilts 11,9) is Moss, only slightly lighter.
- **Tinted versions of named people:** Bellamy (Kaveh), Ma Ladle (Lhamo), Finn (Gale), Coral (Nell), Clay (Big Ada), Mrs Purl (Saran), Dr Whelk (Bjarki), Pia (Yangchen), Little Sprat (Flick), the sandy-boots man (Dorji) and Old Samphire (Oyun).
- **Rule broken:** repeated generic townspeople are fine, but a named character or recruit must keep one face.
- **Fix:** use the generic figures (`fisher`, `riveter`, `tidewhistler1`, `tidewhistler2`, `kid`, other townsfolk), tinted. Captain Nod and the other five `hue=0` ones must change. The tinted ones matter less, because their clothes do look different.

**2. Every washing line and string of flags floats about 1.5 tiles above its poles.**
- **Where:** all 15 lines: 4 in the square, 7 in the Stilt Rows, 4 on the Ridge.
- **What Lee sees:** in the square the rope's ends are at y=518 and the pole tops at y=668. It is on the arrival screen, right across Lee's legs. The market's flags do the same behind Limpet.
- **See it:** `g-gl-tidewhistle-00.jpg`, `g-gl-tw-stilts-08.jpg`, `q-dryfeet.jpg`, `q-slide.jpg`.
- **Likely cause:** `up` sets the bottom of the cloth picture, but the rope is at its top. So the picture's own height gets added on.
- **Fix:** subtract the picture's height in `strung()` in `tools/godlee/townart.py`, and in `hung()` inside `ways()`. Then look at one picture from each map. Round 1 listed the unsupported lines as a Minor. Now that poles stand below them, the gap is obvious.

## Round 1's Majors

| # | Round 1 fault | Now |
|---|---|---|
| 1 | Stairs to nowhere | **Fixed.** All four can be climbed. The Tip is about 36 steps from the way in, not 87 |
| 2 | Crab Garden south bridge | **Fixed.** It reaches the sand |
| 3 | Green and blue skin | **Fixed** |
| 4 | Half-painted roofs | **Fixed** |
| 5 | White patches on buildings | **Fixed.** I saw none |
| 6 | Nearly black rooms | **Fixed** here. They are readable, though still brown in a black surround |
| 7 | Rooms that don't match the words | **Fixed.** Bells, pots, boat ribs, pool, telescope and fiddle are all there |
| 8 | No boats | **Fixed** |
| 9 | Faces used twice | **Not fixed.** Now Major 1 |
| 10 | Empty square, no signs | **Fixed.** Three people, two signposts, plank walkways |
| 11 | Both quests alike | **Fixed.** One ends in a real bell puzzle, the other in matching parcels |

## Minors, worst first

1. **The shortcut's foot is hidden.** At Ridge (24,24)–(24,25) the tree at (25,26) covers the bottom step, and the wild critter at (24,26) stands in front of it. Lee has to go round. This is the way to the Tip. Move both two tiles away. (`z-wild.jpg`)
2. **The Stilt Rows signpost (22,9) leaves out the market.** It says "SOUTH: Low Row, then the sea". But both quest-givers are in the market, and every quest direction is given from it. Change it to "SOUTH: the market, then Low Row".
3. **"Ask for Bellamy Brine" doesn't say where.** Add "in the market, by the notice board". From (24,17) only the top of his head shows (`z-near-bellamy.jpg`).
4. **"By the pink steps" fits four places on the Ridge.** The first steps Lee meets are not Clay's. Say "the grey stone house with a pot stall outside, on the west side".
5. **A thank-you boat is parked on the jetty.** `homeboat0` at Stilts (10,29) lies across half the planks beside Marlow (`z-homeboat.jpg`). Move it a tile east and check Lee can still read it.
6. **The bells don't hang.** The text says "Up they go", but the rack disappears and three bells sit at floor level (`z-tip-step3.jpg`). Keep the rack behind them.
7. **"Words on the wall" is a board standing on the floor** beside the door, with Charlee over it (`r-tip.jpg`). Put it on the back wall.
8. **The slide looks like an ordinary signpost.** At Ridge (29,17) the words describe a polished pink groove, but nothing is drawn.
9. **The slide is only text and a jump to another spot.** Lee sees no sliding. It works, and lands safely at (44,22).
10. **The stairs look like striped mats,** above all the sideways ones at (8–10,17) and (41–43,12). (`S-tw-ridge.jpg`)
11. **Limpet is easy to miss.** She is the smallest person in the market, half behind a stall, with flags across her feet. Move her to about (23,17), clear of the flags.
12. **Halfway through a quest the reminder still lists every stop,** including the ones already done. (Kit; same as round 1.)

## Faults that belong to others
- **Quest messages:** white text with no backing, up to three lines. Unreadable over the planks and stalls (`p-03-tuner.jpg`).
- **Room framing:** on going in, people's heads are cut off, and in the Bell Room the hooks are out of sight. Lee sees only two bare posts. The bottom third of the screen is black (`S-rooms.jpg`).
- **Cloud shadows:** some screens, such as the north of the Ridge, look like dusk (`g-gl-tw-ridge-06.jpg`, `-07.jpg`).
- **Battle at 640x360:** "Lee", "Pop-bang" and the health number overlap (`o-netmaker-g41.jpg`). I didn't check it at TV size.
- **An old event:** the crab fight at the net-maker's door (square, 24–27 by 17–19) can start in the middle of the sinking story. It was there before this work.

## What I did and saw
- **Walking:** all 17 people and things in the Stilt Rows, all 14 on the Ridge, and in and out of all 12 rooms.
- **Both quests at once:** both finished once, and talking to Bellamy again did not pay twice.
- **Wrong answers** to the octopus, Finn, the hooks, Cook Dollop and the last parcel are harmless.
- **Bells:** I tried six wrong or mixed-up runs, left with the tune half rung, then finished it. Ringing them again afterwards changes nothing.
- **Shut:** at g41, g43, g49, g103, g108 and g109 neither way out opens. The "under water" line shows only at g41 and g43.
- **Open:** I went there, round both districts and home at g50, g60, g100 and g110. The grey-ship lines of three of the four people change correctly (I did not trigger the tourist's), and the story stage never moved.
- **Old story:** `godlee4.mjs` plays from the ship through the ballast, tide clock, Clatter, bell tower and flood to Emberglen. It then exits as a failure because of two missing files (404). I did not trace which ones.
- **Reload:** in Mrs Purl's house it put Lee back in the same spot.
- **Tests:** the walk, rooms and `twpost` runs pass, and so do the 31 town unit tests.
- **Words:** I read every line. British English, funny, facts sound, and nothing about Kade or later events. No family fighting, and nothing private in the files I read.
- **Ground pictures:** 0.67, 1.11 and 1.21 MB.

## What I could not check
- **Speed:** this machine has no graphics card and ran every map at 5 to 10 frames a second, old Puddlebrook included. The new maps were no slower than it.
- **Not tried:** an Xbox pad, how the music and bells sound, and fight balance or losing a fight.
- **Limpet joining:** my test game lacked Nan's chair, so she correctly said her "join later" line. I did not see her join.
- **"You marched on us" lines:** I only read them.

## What is good
The Tip now feels like a prize. The song that tells you which bells to ring is a proper little puzzle. The octopus, Gerald the cabbage and Mr Mittens in the post are very funny. The Stilt Rows and the Ridge look nothing alike, and boats coming home with "THANK YOU, LEE" is lovely.

## Three changes that would make it most fun
1. **Make the slide a real slide.** Draw the pink groove, and move Lee and Charlee along it, round the spiral and into the sand at the Thin End.
2. **Show the boats coming home.** When the tune is right, show the sea for three seconds, with little lights turning round one by one while the porch bells answer.
3. **Let Lee feel each bell.** Make a bell swing when he rings it, and light up its line of the song when he gets it right.
