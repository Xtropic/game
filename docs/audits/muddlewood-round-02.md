# The Muddlewood, audit round 2: FAIL

**0 Blockers, 1 Major, 14 Minors.** Commit 23eb76f, the ready-made build. The wood itself is now lovely, and I found nowhere to get stuck. It fails on one cheap thing: the way in from the orchard is drawn as a solid wall of trees.

Content is in `tools/godlee/adv_muddlewood.py` unless another file is named. Tiles are x,y. Pictures are in `/home/user/audit4/test-results/` (not committed). `a2-`, `late-` and `wo-` with nothing in front are full file names. Where I write "AM-", read `adventure-muddlewood-`.

## Major

**M1. The way in doesn't look like a way in.** `gl-orchard` 28-31,10.
- *See it:* walk along the orchard lane at g33. The painted path stops about two tiles short of the exit. In front of it is an unbroken wall of dark green apple trees, with no gap and no autumn colour. The signpost points left. Lee says "But the wood's on the RIGHT. I can see it from here", and there is nothing to see. Pictures: `AM-or-30.jpg`, `AM-or-20.jpg`, `AM-a2-orchard.jpg`.
- *Why it matters:* the goal there is still the main story ("Look through the map room shelves"), and nobody sends him yet. The signpost and the gap are his only clues, and one is a joke that points the wrong way. If he walks on into the trees he does get in, but a seven-year-old may well stop, and miss the whole place.
- *Honest note:* round 1 marked "nobody sends him" as a Minor, and didn't notice the picture. I put it higher because the two together could cost him the wood.
- *Fix:* carry the painted path to the edge and open a gap at 30-31,10. Stand two or three of the wood's own red and gold trees either side, with leaves on the path. Wren's waiting lines would finish the job.

## Minors, worst first

1. **The spectacles aren't on Bramblebeard when Lee puts them on.** `gl-mw-oak`, `mw.friend`. Lee "hooks the spectacles over his ears", the badger blinks and says "Oh. It's still here", and for all of those lines he is bare-faced. The whisperlings "climb up his back", but none is there. Then he jumps about six tiles to the right, wearing them. This is the best moment in the wood. (`late-friend-03.jpg`, `-05`, `-08`, then `-10`.) *Fix:* set a flag at "Hold still" that swaps in `mwbadger:1` on the same spot, show the whisperlings, and move him only after the scene.
2. **There's no gap under the swinging bridge.** `gl-mw-ropes` 23-25,19-24. The space between the two lower decks is painted with the same floorboards, with a few bushes on top. So the sideways bridge still looks laid on the floor, which is left over from round 1's M1. (`AM-a2-ropes-21-21.jpg`, `AM-a2-ropes-bridge-h.jpg`; close up in `c14.jpg`.) The up-and-down bridge is fine. *Fix:* paint the drop there, in `advart_muddlewood.py` `decks`. The same boards show under the short slide at 26-27,9-15.
3. **Psst still loses his name (round 1, Minor 1: not fixed).** The game still asks "What will Lee call the new whisperling?". Pressing A quickly made mine "Clover", then "Pebble". (`AM-q-name-psst.jpg`.) *Why:* `named.gl-psst` is set after the `kith` step, and the question is queued during it. *Fix:* set the flag first. **Pardon in the Humdrums has the same fault:** mine became "Dynamo" (`AM-q-name-pardon.jpg`).
4. **Charlee hangs in the air after a bounce.** `gl-mw-ropes` 8,13; 30,14; 37,2. Lee lands on the edge of a deck and Charlee is left below it, over the drop. (`AM-a2-ropes-8-13.jpg`, `AM-a2-ropes-top.jpg`.) *Fix:* land one tile further in, or put Charlee beside Lee, as flying does.
5. **Lee is hidden behind Bramblebeard at the oak's little door (round 1, Minor 5: not fixed).** `gl-mw-oak` 21,11, with the badger by the oak: Lee can't be seen at all. (`AM-late-oak-door-badger.jpg`.)
6. **The last bounce is told while Lee stands in the trees.** `gl-mw-oak` 37,11. The words say "nothing over them but sky", but he and Charlee are standing among the trees above the toadstool. (`late-home-00.jpg`.) *Fix:* say the line after the fade.
7. **A ground picture is over the limit.** `mw-ropes/ground.webp` is 1.63 MB, and the rule is 1.5. The other five are 1.17 to 1.43 MB.
8. **Blank pale shapes on the ground.** Piles of stones in the shared meadow picture have been bleached by the recolouring, and look like empty white dolls. Worst in the Signpost Muddle, about 23-24,18, and dotted all over the Glade. Yellow ones in the Amber Gate, by the pond. (`AM-a2-signs-hedge.jpg`, `AM-q-name-psst.jpg`; close up in `c5.jpg`.) *Fix:* leave those stones out when a place recolours its grass.
9. **A tree stands in deep water.** `gl-mw-dell` 34,11 (`AM-a2-dell-far.jpg`, `c8.jpg`). *Fix:* delete it, or move it onto the island.
10. **Two goals are out of date.** On the high deck it still says "Wind the basket up to the high deck" (`AM-a2-ropes-high.jpg`). If he walks out after finding the treasure, every map says "Bramblebeard is waiting by the Grandfather Oak", and that hides "Barnaby Twig is waving a paintbrush". *Fix:* add `treasure` to the "not" list of the first inserted goal.
11. **Eyes stay in a leaf pile after everyone has come out.** `gl-mw-glade` 27,11, during `mw.found` (`late-found-01.jpg` to `-07.jpg`). *Fix:* hide `found*` from `popped`, not `specs`.
12. **Three things still aren't what the words say.** Nineteen frogs and "the biggest lily pad" aren't drawn, though they're the reward for that detour (`gl-mw-dell`, `AM-a2-dell-frogs.jpg`). The spectacles have clean blue glass, not "thick with fine grey dust" (`late-found-05.jpg`). The burr cubs have no burrs (`AM-a2-cubs.jpg`).
13. **The drop under the treetops is nearly black.** `gl-mw-ropes`: it covers about 9% of the picture and looks like tarmac. A warm, blurred forest floor would suit the wood better.
14. **Shadows have flat, cut-off tops and bottoms,** under Lee and Charlee and under Bramblebeard (round 1, Minor 13). It's shared code: in `src/world/painted.ts` line 65, a round gradient of radius 30 is drawn on a texture only 32 high. It affects the whole game. *Fix:* squash the gradient into an oval that fits.

## Round 1's list

| Round 1 | Now |
|---|---|
| M1 Treetops look like a floor | **Mostly fixed.** Leafy crowns, rope rails, a drop. See Minors 2 and 13 |
| M2 Badger and oak off the screen | **Fixed.** The view slides to the oak, then the badger, then back |
| M3 Words and pictures | **Fixed** for the girl, cubs, stove, hat, bench, plaque and pan. New ones in Minor 12 |
| M4 Little bouncing | **Fixed.** Extra toadstools on four more maps, three springy branches, several slides |
| M5 Sliced trees | **Fixed.** I saw none |
| Minor 1 Psst's name; Minor 5 hidden Lee | **Not fixed** |
| Minor 2 whisperlings unseen; 3 same figure as the loopers | **Fixed.** Three with leaf ears, and the spectacles |
| Minor 4 walking out | **Fixed.** Twig's ending starts at the gate once Lee moves |
| Minor 6 promise after the war; 8 woodpecker; 9 "all three" | **Fixed** |
| Minor 7 nobody sends him | Waiting for the story writer. See M1 |
| Minor 10 needle at the first log | **Fixed** |
| Minor 11 every pile sparkles | Better: far-off piles show no sparkle |
| Minor 12 Hazel | **Fixed.** She plays to the owls, and a sleeping owl is there |
| Minor 13 badger's shadow | **Not fixed.** Cause found, Minor 14 |
| Minor 14 music | **Partly.** All six maps now use the soft Greyford tune, not the caves' one |

## The nine checks

1. **Breakers: none.** I went in, left before asking Twig, came back, said "Not yet", then yes. I saved and loaded in 18 places, including both nooks, the far island, the bridge both ways, every deck, one whisperling found, the far side of the oak and after the badger. Same tile each time, and he could go on. No page errors. Losing is kind: I lost to the moths and to Bramblebeard, and each fight restarted straight away. After the ending I went back in and out, and it didn't run twice.
2. **The way:** clear once he's inside.
3. **Looks:** six bright maps, all in the open air and clearly different. The Glade is evening, not gloomy.
4. **Words:** I read every line. British English, short and funny. The facts are right, except that British frogs don't really say "ribbit". I'd leave that.
5. **Story:** no spoilers, and nothing about Kade.
6. **Play:** far better. The Dell and the Ropes are now playgrounds. Bramblebeard took 46 seconds on auto battle with Lee at level 3.
7. **Family rules:** kept.
8. **Sound and speed:** see Minor 7.
9. **Privacy:** nothing private found.

## What I could not check

- Music by ear, or speed on a real TV with a real pad. I used the keyboard.
- **The whole wood in one sitting.** My g33 run went from the orchard to the first whisperling, then stopped on a mistake in my script. A second g33 run did the Glade to the end, with flags set. In the first run I also moved Lee by hand from the gate back to the high deck. At g110 I played only the Glade and the oak.
- To lose the two fights I cut Lee's health. At g110 I gave him extra levels.
- Twig and Psst fighting beside Lee, and wild whisperlings.

## The three changes that would make it most fun

1. **Give the spectacles their moment.** They go on, he blinks, three whisperlings scramble up his back.
2. **Let Lee into the treehouse.** There's a door and a ladder, and he can't climb it. One small room with a hammock and a view would do.
3. **Show the frogs.** A row of them that ribbits and hops aside when Lee lands.
