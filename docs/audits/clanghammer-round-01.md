# Clanghammer, audit round 01 (full audit): FAIL

No Blockers. Nine Majors still open (M1 to M9), and one more that is already mended in the newer code (M0).

**What was audited.** The supplied build was made at 0ebcf39, two commits behind the branch at the time. Both browser walks were run, every map was
photographed on it and Hob's fault was found there. A private build of f7b9af4 was then used for the second walk again, the close-up of every person
and find, saving and reloading, the lifts, the slide and the fights. f7b9af4 to aec5769 changed only notes and the workflow.
Repeated townspeople are not counted as faults, as the brief now says.

**Counted, not taken on trust.** 4 districts of 48 x 34; 54 buildings with doors (yards 11, market 15, terraces 22, old 6); 20 rooms;
about 64 people; 31 finds (Old Bess's prize included); 5 quests; 2 recruits; 3 shops with 5 things sold nowhere else; 4 new critter spots.
Every number in the order is met.

## Majors

- **M0. Hob's quest seemed stuck (supplied build only; mended in 5e5df39).** With all three crane parts, Hob repeated "Find three things...", and "I'm on it" did
  nothing. Only "Just chat" led on. On f7b9af4 the same walk goes straight to the question and Hob joins. Fix: none; keep the new unit test.
- **M1. The way back to the story disappears in the new districts.** `gl-ch-yards`, `-market`, `-terraces`, `-old`. The goal box still says "Fly to Clanghammer
  and get the great engine going" when Lee is already there, and the compass needle shown in the top town is missing. `goals.g34` in `story.json` names no
  `gl-ch-*` map or `gl-lowerworks`. The notice boards in the Yards, Market and Terraces are all jokes; only the Old Workings' board gives directions.
  Fix: add each district's exit towards the top town to `goals` (g34, and later stages where the goal is elsewhere), and put a signpost at each gate.
- **M2. Pipe Alley's pipes float and hide things.** `gl-ch-market`. The pipes stop in mid-air, joined to no wall. The bundle at (6-11, 17) covers the front door
  at (10, 14) and hides Lee's top half as he walks the main lane at row 15. The pipe at (17-22, 12) covers Tamsin the pipe-fitter (20, 10), and the one at
  (24-29, 7) covers Lee by the entrance. Fix: hang them higher, across gaps between two roofs, with a bracket or bend at each end; move Tamsin clear.
- **M3. Paint stops in a straight line across buildings.** The `roof=` tint fills a flat band, so the top of a tower is red-brown and the rest grey, cut straight
  through its windows; on the stone houses the lower part of the roof stays grey. Yards (33, 9); Market (3, 20), (35, 29); Terraces (36, 5); Old Workings (27, 8), (31, 8).
  Fix: tint only the roof's own shape, or drop `roof=` on `gloam/tower_a`, `gloam/tower_b` and `gloam/house`.
- **M4. White and pale-blue scraps round pictures.** `lighthouse/keeper_cottage` has a white patch under its right eave and a pale-blue sliver along its left foot:
  Market (3, 14), Terraces (32, 5), (28, 12), (23, 19). `gloam/house` has white patches under its right eave: Market (35, 29), Terraces (4, 19).
  Fix: clean the two source pictures in `tools/godlee/props/`, then repaint.
- **M5. A girl with no feet.** `ch-clockgirl` is cut off flat at the thighs: And Daughter (`in-clanghammer-clocks`) and the lamp girl (`gl-ch-old` 31, 10). It comes from
  `rc-fizz`, who has the same fault in the Lower Works. Fix: use another whole figure for `ch-clockgirl`, and report Fizz's picture.
- **M6. The picture contradicts the words.** Millrace Mags ("She holds it for a while", a quest person, `gl-ch-old` 36, 18) and Big Maud (`gl-ch-yards` 25, 22) are a bearded
  man with a garden fork. "A man who sings while he does the steps" (`gl-ch-terraces` 17, 27) is a grey-haired woman in an apron. The sleeper "in a very big cog"
  (`gl-ch-old` 24, 30) is standing up, awake, beside one. Fix: change three looks; lay the sleeper down or reword the name.
- **M7. Hob and Sal look the same, side by side.** `gl-ch-yards` (38, 24) and (35, 24): the same striped figure with different trousers. Hob is a recruit, and the figure is
  also the recruit Gale. Fix: give Sal another townsperson's look now; give Hob a painted figure no other recruit uses if there is one.
- **M8. The city runs as if the great engine had never stopped.** At g34 the story says the boiler is empty, a family is huddled round a stove, and mending it makes Clanghammer
  "warm again". But the Terraces' heating comes on every morning, the laundry's floor pipes are hot "all day long" and the lift's words mention "the engine".
  Gateman Ferris explains only the forges. Fix: one line from Uplift or Bubbles ("the Terraces have their own little boiler, thank goodness"), and the same on a board.
- **M9. Five quests, one kind of play.** Each is: walk to someone, then pick one of three answers. The wrong ones are silly, cost nothing and can be tried again at once. Trundle's
  "chase" is a trolley standing still in three places. The order was for quests of different kinds. Old Bess is the one hands-on puzzle, and the board nearby gives its answer.
  Fix: make at least two hands-on (see the end).

## Minors

1. **Rooms are too alike and don't match their names.** Nearly all 20 are the same red-brick box and paved floor, and 11 have the same rug in another colour. The Big Kettle is square brick inside;
   Mr Leek's "Glasshouse" has no glass; the Warm Pools are two washtubs. No whistle or rope in the Whistle House. The museum shows no teapot or square wheel. This is close to a Major: do those five first.
2. **Rewards can't be seen.** After her quest Brenda stands on bare stone: no basket, no chicks (`in-clanghammer-laundry` 1, 3), though the words describe both. Big Marigold and Old Bess look the same before and after.
3. The mill race stops in a round blue end at the cliff (Yards 45, 15), but the words say it pours over the edge. Paint a waterfall.
4. The deck where Trundle is about to jump has the trolley at its top edge (Terraces 31, 28), with planks in front of it, not sky.
5. Millrace Mags's feet are in the river (Old Workings 36, 18). Move her up a row.
6. Beds, crates and hay bales are flat little squares beside detailed people and houses; the inn's beds are half Lee's length.
7. Mushrooms overlap the right wall in the Mushroom House.
8. "Every clock is right twice a day" (Tick and Daughter's shop note) is true only of a stopped clock. Say "Every stopped clock".
9. Old Tapper is a lost miner "still tapping to be let out", and "nobody's sleeping". A little dark for a small child. Try "a miner who's late for his tea".
10. Two Marigolds: Hob's crane and Skipper Bram's barge. Rename the barge.
11. The top town's side tunnels at (0, 5-6) and (31, 5-6) let Lee walk to the edge and then nothing happens. Older than this work. Block them or add a line.
12. The first hint ("press Q and Charlee sniffs out treasure") names a keyboard key, with no backing behind the words. Not tested with a pad connected.
13. Cloud shadows are strong enough to make the Yards and Terraces look like night for a few seconds.

## What was done, point by point

1. **Breakers.** Both walks pass on key presses: all five quests finish, both recruits join, and the engine hall still starts the story at g34. The slide, both lifts in both
   directions and the ladder back work. Reloading half way through the trolley quest kept Lee's place and the quest. No script errors; one missing file (404) in the console, not traced.
2. **The way.** See M1. The size feels like a real city, and the four districts are easy to tell apart.
3. **Looks.** Every outdoor map, room, person and find was looked at. Rock and gorge lie round the city, never clouds. See M2 to M7.
4. **Words.** The content file was read right through. The spelling is British and the jokes land. The science was checked from general knowledge, not looked up; only Minor 8 is wrong.
5. **Story.** Nothing hints at what comes later or that Kade lies. See M8.
6. **Play.** See M9. The best bits are the slide, Old Bess, the hen, and the doors that answer back.
7. **Family.** None of the family appear in the new places. Nothing copied was noticed.
8. **Sound and speed.** The code gives districts Clanghammer's music and rooms the soft version; it was not listened to. The biggest ground picture is about 1 MB.
9. **Privacy.** A search of the tools, notes, tests and source found no private home-folder paths. `public-godlee/vo/` holds no recordings.

## Not checked

- An Xbox pad, real sound, and smoothness on a real TV: the test browser has no graphics card.
- Fights played well. Pressing only Enter lost every try at the Old Workings' critters, with a retry each time, which suits careless play. No critter fight was won, and the
  other three were opened or seen but not played through.
- Buying from the three shops, the "cold" lines after Lee marches on Clanghammer, saves from later stages, and refusing quests.
- Whether the older favours (Nell, Ada, Fizz, Tock) still finish. Nell, Ada and Fizz are in place; Tock and Bodge appear later and weren't seen.

## Three changes that would make it most fun

1. **Make Trundle a real chase.** It trundles off when Lee gets close, and he has to corner it round the hammer, then between the stalls, before each question.
2. **Let Lee drive Big Marigold.** Left, right, down, lift: put the weight on the back, then swing the great wheel across, and leave it standing in the Old Workings for good.
3. **Show what Lee changed.** Old Bess rocks and her lamps come on along the tunnels, Brenda sits in her basket with nine chicks, and one chick follows Charlee round the laundry.
