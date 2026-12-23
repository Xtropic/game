# Step 1 recheck: PASS (no Blockers, no Majors, 4 Minors)
# Step 2, under the lighthouse: FAIL (no Blockers, 1 Major, 8 Minors)

The Major is a small fix. Nothing I found traps Lee, breaks the story or stops an existing scene.

## Step 2: ranked faults

1. **MAJOR. Lee and Charlee vanish behind the sea arch.** `gl-hq-cove`, bottom right of the beach.
   - At (21,11) only Lee's head and shoulders show, and Charlee is completely hidden. At (20,11) Lee shows but Charlee is gone.
   - See it: from the top of the jetty walk right along the bottom of the sand, towards the arch.
   - Fix: in `under()`, `tools/godlee/hqrooms.py`, move `made/seaarch` further out to sea (for example x 22.5), or put a solid rock on (20,11) and (21,11). Repaint and look from both tiles. These were the only cove tiles where a picture covered much of Lee.

2. **Minor (fix first). The trapdoor looks like an upright treasure chest.** `gl-lamproom` (10,8).
   - It is drawn as a standing figure, so it covers Lee's leg from beside it. Each time he comes back up the ladder, Charlee stands behind it with only his head and tail showing.
   - The Guide badge also touches it at the bottom of the screen.
   - Fix: draw it flat on the floor, beneath people, and squash its height to about half a tile.

3. **Minor. The grass tufts are invisible but their shadows aren't.** `gl-hq-cove`: four dark smudges on two smooth green blobs under the cliff.
   - The code asks for `made/tuft:1`, `:2` and `:3`, but the picture takes a word. All four came out as empty pictures.
   - Fix: line 113, use `grass`, `fern` or `daisies`.

4. **Minor. The cliff is one rubble picture repeated like wallpaper.** It fills nearly the top half of the first view. The headland above has tidy pale blocks, so the two don't look like the same rock. The puffins sit on identical green shelves that float on it.
   - Fix: a calmer, larger-scale pattern like the headland's edge, or break it up with grass and ledges.

5. **Minor. The cellar doesn't show what its words say.** `gl-in-hq-cellar` (8,1): "ropes", "daylight at the far end" and "somebody has left a lamp burning". I saw no rope, daylight or lamp, only plain brown blocks either side of the passage. Its star rug and planks make it look like the other rooms.
   - Fix: draw a lantern and a bright patch at the way out, and swap the rug for ropes. Or cut the line.

6. **Minor. The trapdoor muddles the raid's secret stair.** At g72 "a panel in the floor creaks... winding down into the rock. Nobody knew it was there." By then Lee may have used another hole in the same floor for forty stages, and it has just disappeared without a word.
   - The old lines must stay. Fix: make the trapdoor plainly ordinary (for example "The keeper's old way down to the beach. Everyone uses it."), without hinting at the stair.

7. **Minor. The ladder goes from the top of the tower straight into a cellar.** The g36 goal calls this room "top of the tower". Fix: one joke in the trapdoor's line about how long the ladder is.

8. **Minor. The beach can look dingy when Lee arrives.** The game's three drifting cloud shadows are each nearly as big as this small map. In 7 arrivals the screen was at 69 to 100% of its cloudless brightness, and 4 of the 7 were at 82% or below. The headland does the same (60 to 90%), so this is not new.
   - Fix: turn clouds off for this map (`clouds: False`).

9. **Minor. Small muddles.** The right-hand lamp post stands in the fishing net; the rock at (21,8) hangs over the water; from g30 until Saran or Hekla joins, a fire burns on an empty beach.

## Step 1: were the faults fixed?

| Old fault | Now |
|---|---|
| Major: enemy flags in the hall | Fixed. Coloured bunting. |
| Major: Lee hidden behind the clock | Fixed. The row behind it is solid, and Lee is clear from the rows above and below. |
| Major: cottage door beside its painted door | Fixed. Holding Up from column 12 or 13 opens it at g37, g100 and g110. At g70, g72 and g79 both only say the old line. |
| Day refused indoors | Fixed in the hall and the cove, with the pad. |
| Glasshouse, plants, kettle, green smear, note about Nan | Fixed. |
| Critters in the kennel | Added, but see 1 below. |
| Swing over barrel and log | Still there. |
| Rooms share a layout | Better: the kennel and glasshouse have no rug now. |

Left, all Minor:

1. **The "sleeping" critters are standing up, wide awake.** `gl-in-hq-kennel` (1,6) and (9,6). The words say "opens one eye... goes back to its dream. Its feet are running." Both say the same line. Fix: change the words to match two critters that are awake, one line each.
2. **Lee is half hidden behind the forge** at `gl-in-hq-workshop` (8,1), levels 2 and 3. His head shows. Fix: `deep=2`, as for the clock.
3. **The swing still overlaps the barrel and the log**, level 3 kennel.
4. **Green tiled wall still shows either side of the new glass** in the glasshouse.

## What I did and saw

- **Build and tests:** build and type check clean; 656 unit tests passed, 17 skipped. In the browser `hqrooms`, `lighthouse`, `minis`, `godlee3` (first lamp to the council) and `godlee7` (visiting day, raid, last scene) all passed.
- **Full trip, fake Xbox pad, 1920x1080:** headland, tower door, trapdoor, cellar, cove, end of the jetty and back to the headland. Pushing off the jetty's end does nothing.
- **Reach:** walked to all 109 open sand and jetty tiles with the pad; none blocked. No open tile is cut off in the cellar, the five rooms, or the lamp room at g30, g36 and g110, and every person and sparkle can be reached.
- **Lamp room:** at g36 I went down to the cove, came back, walked to the table, and the whole council played through to the ship. Both minigames open and finish. At g110 Ami still talks and offers the trip home.
- **Stages:** trapdoor there at g30, g36, g69, g100 and g110; gone at g23, g29, g70 to g73, g79, g80, g90, g99 and g111. Forced into the cove at g70, Lee could still walk out.
- **Friends:** Charlee, Fizz and Mo followed down, along the jetty and up again.
- **Saving:** saved and reloaded in the cellar and at the jetty's end, and walked out both times.
- **Music:** headland tune in the cove, soft version in the cellar, lamp room and hall.
- **Words:** read every new line. British, short, no spoilers, none about Kade, none spoken by the family. The tide and glasshouse facts are right.
- **Size, errors, privacy:** the cove's ground is 435 KB. No page errors in any state the game can reach that I tried. Nothing private in the change.
- **Worth going to?** A pretty beach when the sun is out, with two good jokes, but only things to read. The planned hunt is not marked against it.

One false alarm, so nobody chases it: setting `hq.hall3` by hand stops the ledger drawing. The hall only has two levels, so the game never sets it, and with that flag left out there was no error. `hqrooms.mjs` also sets it, so I would take it out there.

## Not checked

- A real save from the older build; I read no change to the save code.
- A captured critter (rather than friends and Charlee) following Lee down.
- The rest of Parts 4 to 6 and 8 to 10 played through; the watchtower and dock markers.
- The last scene of the raid ran in the automatic test; I didn't look at pictures of it.
- Sound by ear, a real Xbox or TV, and speed on one.

## Three changes that would make it most fun

1. Give the cove one thing to do straight away: skim stones off the jetty, or fish beside Saran.
2. Let Charlee do something there: dig in the sand, or bark so the puffins take off and settle again.
3. Make the kennel critters react when Lee presses A: a hop, a yawn, a different line each.
