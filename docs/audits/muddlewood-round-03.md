# The Muddlewood, audit round 3 (verification): PASS

**0 Blockers, 0 Majors, 7 Minors.** Commit f20a50f9, the ready-made build in /home/user/audit5. I wrote my own scripts and played with real key presses. No page errors in any run. Round 2's Major is fixed, and nothing I found is likely to spoil the wood for Lee.

Pictures are in `/home/user/audit5/test-results/`; put `adventure-` in front of the names below. My scripts are `/home/user/audit5/tests/e2e/audit-1.mjs` to `audit-6.mjs`.

## Round 2's list

| Round 2 | Now | What I saw |
|---|---|---|
| **M1 The way in** | **Fixed** | At g33 with glNeedle, the path runs through a gap to the edge, with red, gold and orange trees either side. They and the signpost show from about tile 24. Holding Right from 28,10 goes in, holding Left comes back to 30,10, and he can walk off again. (`a5y-or-24`, `a5y-or-29`, `a5y-or-back`) |
| 1 Spectacles | **Fixed** | They're on his nose from "Bramblebeard blinks", on the same spot. The three whisperlings appear, and he moves only at the end. (`a5oak-friend-04` to `-14`) See new Minor 3 |
| 2 Gap under the sideways bridge | **Fixed** | Treetops and a drop show under it and under the short slide. (`a5ropes-bridge-h`) |
| 3 Psst's name | **Fixed** | He joined as "Psst" and the game never asked. (`a5glade-psst-join`) |
| 4 Charlee after a bounce | **Fixed for bounces** | He landed beside Lee on solid ground after all three springy branches and all eight Dell bounces I tried. Slides: see new Minor 2 |
| 5 Lee hidden at the oak door | **Fixed** | Clear at 21,11 with the badger at 22,16. (`a5oak-door-behind`) See new Minor 4 |
| 6 Last bounce | **Fixed** | The "nothing over them but sky" line now comes on the dark screen. Only Charlee's "AROOOOO!" is still said among the trees. (`a5oak-home-01`, `-03`) |
| 7 Ground picture size | **Fixed** | Ropes is 1.39 MB. The biggest is the oak, 1.42 MB |
| 8 Blank pale shapes | **Fixed in the wood** | They no longer glare in the Signpost Muddle or the Glade; only faint outlines remain. See new Minor 7 for the orchard |
| 9 Tree in deep water | **Fixed** | Gone. (`a5dell-b3far`) |
| 10 Two old goals | **Half fixed** | Walking out after the treasure now gives the right goal on every map I crossed, and Twig's at the gate. The high deck is not fixed: new Minor 1 |
| 11 Eyes in the leaf pile | **Fixed** | Plain piles during the scene. (`a5glade-found0-01` to `-09`) |
| 12 Words and pictures | **Two of three** | I counted 19 frogs on four lily pads, and they look lovely. The spectacles are dusty. The burr cubs still have no burrs: new Minor 5 |
| 13 Nearly black drop | **Mostly fixed** | Now a warm, blurred russet. A thin, very dark strip is left under the front edge of the decks. I'd leave it |
| 14 Cut-off shadows | **Fixed** | Soft whole ovals under Lee, Charlee and Bramblebeard. They stay on the ground during a bounce |

**Pardon in the Humdrums (`gl-hd-wool` 38,15): keeps his name,** with no naming question. (`a5pardon-after`)

## What the fixes could have broken

- **Orchard without glNeedle (g32):** no signpost and no coloured trees. The path shows, and at 31,10 he doesn't go through. (`a5n-or-28`, `a5n-or-31`)
- **The oak in one run:** first meeting, all three badger spots, talking to him before the spectacles were clean, spring, "Not yet", fight, spectacles, door, treasure, out to the Glade and back, golden toadstool, Twig's ending, home to the orchard. It all worked, and the story stayed at g33. The fight took 60 seconds on auto at level 3: won, with Lee on 38 of 50.
- **Bramblebeard at 22,16** doesn't block anything. Lee can walk all round him and still reach the door.
- **Save and load straight after the spectacles scene:** I saved to slot 1 from the menu, walked off, and loaded it. Same tile, same goal, and the treasure still worked. A plain page reload was fine too.
- **Walking out after the treasure:** on foot to the Glade and the Treetops, then down the leaf slide to the gate. Twig's ending ran and finished.

## Findings, worst first (all Minor)

1. **The high-deck goal is still out of date.** `gl-mw-ropes`, around 37,9.
   - *See it:* ride the basket up. The goal still says "Wind the basket up to the high deck, and go right." (`a5ropes-high`, `a5ropes-exit`)
   - *Why it matters:* he has just done that, so he may think it didn't work. "Go right" does still help him.
   - *Fix:* a separate goal once he's up: "You're up! Go right, to the Lantern Glade." Or shorten it for both: "Take the basket up, then go right."
2. **Charlee stands on the slide after a slide.** `gl-mw-ropes`, landing at 25,13 (Charlee at 26,13) or 6,20 (Charlee at 6,19).
   - *See it:* take the short slide to the treehouse. Charlee is left on the end of it, over the drop. (`a5ropes-slide-h`, `a5ropes-rope-end`)
   - *Why it matters:* it only looks odd, and he runs over when Lee moves.
   - *Fix:* call `beside()` after slides as well as bounces.
3. **The whisperlings don't "sit down round his feet".** `gl-mw-oak` 19,15; 25,14; 26,15.
   - *See it:* in the spectacles scene they stand two to four tiles away, two of them behind his tail. When he ambles off, two of the three vanish. (`a5oak-friend-10`, `a5oak-friend-after`)
   - *Why it matters:* it's the sweetest line in the wood, and the picture doesn't quite match.
   - *Fix:* move them to about 20,17; 24,17 and 25,17, checking they don't overlap Lee at 22,17. Keep all three near him afterwards.
4. **Lee can still be hidden behind Bramblebeard.** `gl-mw-oak` 20,14.
   - *See it:* knock on the log by the oak, then walk behind the badger. Only a sliver of Lee shows. (`a5oak-near-20-14`)
   - *Why it matters:* little. One step brings him out, and he needn't go there.
   - *Fix:* leave it, or block the tiles just behind the badger.
5. **The burr cubs still have no burrs.** `gl-mw-signs` 35,20.
   - *See it:* the words say "balls of leaves and burrs", and the fight shows three clean fox cubs. (`a5hogs-fight`)
   - *Why it matters:* the joke is that they're covered in them.
   - *Fix:* add a few brown burr dots to the figure, or say they shake their burrs off as they uncurl.
6. **The new trees hide Lee on one tile.** `gl-orchard` 30,11.
   - *See it:* step down from the path beside Bramble. Only Lee's cap shows above the orange tree. (`a5y-or-30-11`)
   - *Why it matters:* a wobbly thumb could put him there on the way in. One press up brings him back.
   - *Fix:* make 30,11 solid, or move the tree from 30,13 to 30,14.
7. **Blank pale stones remain in the orchard.** `gl-orchard`, for example about 20,12, and near Farmer Pike.
   - *See it:* they look like little empty dolls. (`a5y-or-20`, `a5y-or-24`)
   - *Why it matters:* it's a little ugly on the way to the wood. This is the shared meadow picture, not something the wood added.
   - *Fix:* use the same stone fix there.

## What I could not check

- Music by ear, or speed on a real TV with a real pad. I used the keyboard.
- The whole wood in one sitting. I played the orchard, Dell, Ropes, Glade and oak as separate runs with flags set. In the Signpost Muddle I only looked round and started the cubs' fight.
- Losing to Bramblebeard, and the oak scene's different line at g108 to g110. Round 2 covered losing, and neither was changed.
- Pardon was tested from a tile beside him, with flags set, not by playing the Humdrums up to him.

## The three changes that would make it most fun

1. **Bring the whisperlings close.** Put them at Bramblebeard's feet and leave all three there, so Lee can talk to each one.
2. **Let Lee into the treehouse.** There's a door and a ladder. One small room with a hammock and a view would do.
3. **Make the frogs answer.** They look great now. A plop or a hop when Lee lands would make that detour a favourite.
