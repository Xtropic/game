# The House of a Thousand Mornings: audit, round 2

**FAIL.** No Blockers, 2 Majors, 14 Minors. (Commit 7b067977, played in Chromium with real keys, 1920x1080 pictures.)

This is a much better place than round 1 describes, and close to passing. All six maps are bright, open-air and different, the Simurgh is lovely, the ending is shown, and mashing mirrors no longer works in most rooms. Seven of the eight old Majors are fixed. The eighth (easy fights) is no worse here than in the Kettle, so I mark it Minor. What fails it is a solved puzzle that doesn't open, and the Simurgh's entrance. Both are small fixes.

SEEN = in the running game. READ = only in the source.

## Majors, worst first

**1. The Court of Oranges can be solved and stay shut. SEEN, twice.**
- Where: `gl-mm-oranges`, the cart, plate (41,26). `adv_morning.py` line 105.
- How to see it: turn the far corner mirror and the bottom-left mirror, turn the tap, and push the cart into place **last**. The beam runs all the way round and lands on the stone sun. The sun stays dull and the door stays shut. Touching the sun does nothing, and leaving and coming back doesn't help.
- Why it matters: this is a natural order, because the cart is the last thing he works out. The goal line then says "Follow the beam, and see what stops it", but nothing is stopping it. Hodhod only repeats the steps he has already done. He can escape only by turning a correct mirror away and back, which I tried and which works. The builder's run misses it because it turns the bottom-left mirror after the cart is in. The unit test passes because the room can still be finished.
- Cause: the mirrors and the tap run `light.morning.o` when used. The cart's own script doesn't.
- Fix: add `{"run": "light.morning.o"}` to the end of the cart's `then` list, and play the browser test once with the cart last. Better still, also run each room's light check when he walks in.

**2. The Simurgh's entrance is told, and the picture contradicts it. SEEN, a picture at every line.**
- Where: `gl-mm-dawn`, zone (18,5)-(33,8), and the actor `simurghlit` at (25,17).
- What: the words say thousands of broken pieces are "lying in a heap". The camera then moves to the round stone, and she is already there, whole and glowing. It goes back to Lee, and only then do the words say the pieces rise and become a bird. It is the biggest moment before the fight, and the same fault as the old ending.
- How sure: this is the closer call of the two. Nothing breaks, but it is the sight the whole place builds to.
- Fix: hide her until `morning.met` is set and draw a glittering heap instead. Set the flag while the camera is on the stone, after "They rise", with a sound and a flash. Hold the camera there for "Oh, WOW". Her beam should start then too.

## Minors, worst first

1. **Careless play still wins every fight. SEEN.** Figures are in the table below. It is no softer than the Kettle, so it isn't a reason to fail this place. Two things are worth fixing:
   - The Simurgh's words say "Plain blows slide off her mirrors", but Wrench combo alone beats her, so the boss doesn't need the thinking the brief asks for. *Fix:* make her shield come back every few turns until he makes a reaction.
   - The small fights end when the first foe falls, because the others lose their nerve. That is a shared battle rule. One decision for the whole game is better than a change here.
2. **The goal line goes backwards during the ending. SEEN.** As the light goes up, it changes from "Go and meet the Simurgh" to "She's too bright to look at. Could her own light be turned round...". *Fix:* add `"not": morning.dawn` to that line (line 229), or give the hall its own "The second sunrise!".
3. **Pressing the Mirror Hall's mirrors in reading order still opens it. SEEN.** Top row left to right, then the middle one: four presses, no thought. Other orders mostly fail (72 of 720 work), so the puzzle is sound. *Fix:* make one top-row mirror start right.
4. **"One stone sun is lit already", but it looks unlit. SEEN.** The beam reaches the north sun (35,11), but its picture stays dull. *Fix:* show the lit picture while the beam is on it.
5. **Mahin's words are wrong straight after the ending. READ.** She says "Four caravans came in last night" a minute after the light came back. *Fix:* "Listen to those bells. There'll be caravans in by teatime", then the present line once he has been away.
6. **After Azar's note, nothing keeps pointing to the palace. SEEN.** The message fades and the goal still says "Go down the qanat". That is right for the main story, but the palace isn't in any goal line until he is on its roof. Azar's own line isn't in Sunmarch yet either (READ). *Fix:* put her line in, and start the quest in the Ledger when he reads the note.
7. **A tower crowds the east gate. SEEN.** Coming out at (28,11), Lee stands against the top of the tower. The dome that should draw him on is mostly off the top of the screen, and the paving ends in a grey smudge. *Fix:* move the dome down beside the track, and end the paving cleanly.
8. **The water-lift pops up out of nothing during the ending. SEEN.** It appears behind Golnar and Lee as Mahin gives the prize. *Fix:* have it there from the start, not working.
9. **Lee is hard to see when he meets the Simurgh. SEEN.** From below, he is behind her feet and inside her beam for the whole conversation. *Fix:* stop drawing the lower beam once `morning.d.back` is set, or stand him to one side.
10. **The steps in the Court of Oranges look like a metal grille. SEEN.** Plain grey stripes at (27 to 43, 25) and (27, 26 to 30). *Fix:* sandstone or tiled steps.
11. **The white roses look like copyright signs. SEEN.** Each flower is a "C" in a circle, clearest in the Still Pools. *Fix:* a spiral or petals.
12. **The Rooftops' sand is lime yellow. SEEN.** It looks slightly sickly next to the gold dunes, and side walls on slopes still have squashed arches. *Fix:* warm the colour, and leave arches off slopes.
13. **Domes still sit on a square-cut strip of sand. SEEN,** though none lie across a wall now. *Fix:* soften the edge.
14. **Passing messages are hard to read over tiles. SEEN.** Black-edged white text has no panel behind it, and it covers patterned walls and floors. This is shared code. *Fix:* the same dark panel the goal line has.

## The fights, played carelessly

First move every time, no timing, auto off, at level 11 (the Kettle's at its own test's 1,200 experience). I won every one at the first try. "Lowest" is Lee's lowest health, usually out of 57.

| Fight | Presses | Lowest |
|---|---|---|
| Glint cats | 12 | 18 |
| Mirrorbacks | 12 | 22 |
| Cats on beetles | 14 | 21 |
| The other Lees | 20 | 22 |
| The Simurgh (3 tries) | 34, 38, 34 | 20, 19, 21 |
| Kettle's Grumblecrust (2 tries) | 26, 28 | 19, 17 |

The Simurgh takes about a third longer than Grumblecrust and is about as dangerous. In several of these fights Lee began already a little hurt from the one before.

## The earlier Majors

| Round 1 | Now |
|---|---|
| 1. Never find it | **Fixed. SEEN.** The post is beside the path, just inside the gate. From the town end of the garden to the roof is 36 tiles. Minors 6 and 7 remain |
| 2. Puzzles solve themselves | **Fixed. SEEN,** apart from Minor 3. Random pressing averages about 49 presses in the Mirror Hall and 20 in the Oranges and the last hall (worked out from the game's own data). Goal lines give the aim |
| 3. Ending told, not shown | **Fixed. SEEN.** The beam goes up, then right across the Rooftops, with Mahin, Golnar, Farid and Parvaneh all there |
| 4. Mahin looks broken | **Fixed. SEEN.** A whole, clean figure with a teapot, and a spade beside her |
| 5. Mahin and Golnar are people he has just met | **Fixed. SEEN.** Neither matches anybody in the garden. Mahin uses Lhamo's figure in teal, which your rules allow |
| 6. Torn walls and pillars | **Fixed. SEEN.** Straight walls, whole tiled pillars. Traces in Minor 12 |
| 7. Six colours of one room | **Fixed. SEEN side by side.** Six floors, six colours, and mirrored panels in the Mirror Hall |
| 8. Careless play can't lose | **Not fixed, but on a par with the Kettle.** Now Minor 1 |

## The earlier Minors

| Round 1 | Now |
|---|---|
| 1. Beam through a fountain | Fixed. SEEN: the left jet stops it |
| 2. Pocketing old things | Fixed. READ: labelled gifts |
| 3. Her light stops short | Fixed. SEEN: it reaches her wing |
| 4. Way in looks pasted on | Fixed. SEEN: soft-edged track |
| 5. Door message before Mahin | Fixed. SEEN: the mirror has a label asking him to say hello first |
| 6. Mahin's stale hint | Fixed. READ |
| 7. Windows goal line misleads | Fixed. SEEN |
| 8. Half hidden behind the lift | Fixed for riding the lift. SEEN |
| 9. Moon on the plate | Fixed. SEEN: a sun |
| 10. Parvaneh "upside down" | Fixed. READ. She still "looks at the ladder", and there is no ladder |
| 11. Second tea urn | Fixed: removed. SEEN |
| 12. Domes on square strips | Partly: see Minor 13 |
| 13. Two facts | Fixed. READ |
| 14. Stand-in Simurgh | Fixed. SEEN: the best picture in the place |

## What I did for each heading

1. **Breakers.** Apart from Major 1, good, all SEEN:
   - Said "Not yet" to Mahin and to the Simurgh, left, and came back.
   - Left the Rooftops and the last hall half way: progress was kept.
   - Jammed the cart in a corner: it goes back when he leaves the map, and the cart's own words say so.
   - Reloaded the page half way through the Pools: same tile, same mirrors.
   - Turned a solved mirror: it stays put.
   - Lost to the Simurgh (health forced down): the retry starts at full health.
   - No page errors in any run. The unit test passes (1,143 situations in the rooms, 16,594 in all).
2. **The way.** Clear inside, and Hodhod is a good helper.
3. **Looks.** Every map seen whole and close up. All open air, none gloomy, none alike. The surroundings are dunes, with no clouds.
4. **Words.** I read every line. British English, short, warm and funny. I found no false fact, checking from what I know and not from sources.
5. **Story.** Nothing hints at Kade or at anything later. It leaves the town's well alone. I played the ending at g61 and g108, and Parvaneh's promise changes correctly.
6. **Play.** Straight, turned, reflected in water, coloured, split, then all together: a proper teach, twist and test. Walking is only about five minutes in all.
7. **Family rules.** No family member fights. Nothing frightening, and nothing I recognised as copied.
8. **Sound and speed.** `gl-mornings` plays. The ground pictures are 0.61 to 0.86 MB.
9. **Privacy.** I found nothing private in this place's source, test or thread files.

## What I could not check

- The sound by ear, real speed on a TV, and an Xbox pad.
- Lee's true level and party when he gets here. The story tests start this part with more experience than the 1,500 used here. I tried the Simurgh with 2,600 and the result was much the same. A bigger party would make it easier.
- The whole place in one unbroken run from the real story: parts began from set-up flags.
- Late versions of the four smaller fights, and the grey-ship lines other than in the source.
- The wild critters appear and can be fought (SEEN). I didn't win one over.

## Three changes that would make it most fun

1. **Let him see her rise.** A heap of glitter that swirls up into a bird, with the camera on her. It would be the best moment in the place.
2. **Use the mirrors in the fight.** Every few turns she flares and her shield returns. He picks which way to turn a mirror to send it back and crack it.
3. **Let the glint cats chase his beam.** When he turns a mirror, a cat races after the spot of light. One hidden treasure could need him to lead a cat to it.

Pictures and scripts are in `/tmp/claude-0/s/959416518963/scratchpad/audit-morning2/`: `m.jpg` (all six maps), `c.jpg` (top right: the beam on the dull sun), `e1.jpg` and `e2.jpg` (her entrance and the ending), `w.jpg` (the way in), `f.jpg` (fights), `cart.mjs` (shows Major 1), `fights.mjs` (careless fights).
