# The House of a Thousand Mornings: audit, round 3

**PASS.** No Blockers, no Majors, 13 Minors. (Commit a841e2df, played in Chromium with real keys. The main pictures are 1920x1080; the picture-per-line sets are 1280x720.)

Both of round 2's Majors are fixed, and I saw both working. I played from the town, through the garden, to the ending in one unbroken game. Minors 1 to 3 are each about a one-line fix and worth doing before Christmas: they sit at the way in, the ending and the kitten.

SEEN = in the running game. READ = only in the source.

## Round 2's two Majors

**1. The Court of Oranges with the cart last: FIXED. SEEN.** I solved it in six different orders, two with the cart last and two with the tap last. The sun lit and the door opened every time, and I walked through it.

I also tried other orders everywhere else. Every correct arrangement opened its door:

| Room | Orders tried | Last thing changed |
|---|---|---|
| Still Pools | 6 | the fountain wheel in 3, a mirror in 3 |
| Hall of Windows | 3, plus the unbroken game | the glass pane in 2 |
| Mirror Hall | 4 | only mirrors here |
| Hall of Mornings | 3 | the tap in 1 |

One of my Windows orders stayed shut, but that was my mistake: it never sent gold light to the gold sun. The goal line correctly said "Only the gold stone sun left".

**2. The Simurgh's entrance: FIXED. SEEN, with a picture at every step.** The camera goes to a glittering heap. It stirs, the pieces swirl up, and she appears, with the camera on her through "Oh, WOW". Reloading the page in the middle puts Lee back at the door, and the scene plays again properly.

## Minors, worst first

1. **The garden's "east gate" now looks like a solid wall. SEEN.**
   - Where: `gl-garden` (27,11).
   - What: Azar's note says "out by the east gate", but no gate is drawn. The latest redraw shortened the paving, so it fades out about two thirds of the way across the brick wall. Lee then stands on top of the bricks. In round 2 it reached the far side.
   - Why only Minor: the path leads straight to it, the blue dome shows beyond, and he can walk through. It is the closest call in this report.
   - Fix: carry the paving right across (`JOIN` in `adv_morning.py`, first box, 27.75 to about 28.2) with a clean edge, like the south gate. Two gateposts would be better still.
2. **The second sunrise stops in mid-air. SEEN.**
   - Where: the Rooftops, left end.
   - What: the words say the light goes "away down the caravan road, as far as anyone can see". The camera then shows the beam ending in a blunt stump, short of the edge of the screen. It stays like that on every later visit.
   - Fix: in the `roof.beams` line, carry the left end on along the same slope, from x -2 to about -12.
3. **The kitten is named twice. SEEN.**
   - What: Lee says "Shisheh... It suits you", and a card announces Shisheh. Then the game asks "What will Lee call the new glint cat?" with three other names first. Pressing the button straight through made her Biscuit. "Keep Shisheh" is only the fourth answer (READ).
   - The Kettle's pup and the Gurgles' crab are named in the same way (READ), so one shared fix would do.
   - Fix: put "Keep..." first when a critter already has a name.
4. **The mirror on wheels is drawn twice once it is in place. SEEN.** The words say it "stands up by itself", but the folded cart is still there in front of the standing mirror, so there are two mirrors and four wheels. *Fix:* hide the cart's own picture once `set.morning-cart` is set.
5. **A glowing sun says it is dull. SEEN; a side effect of the new glow.** Touch the lit north sun in the Mirror Hall and it says "a dull glass middle. It's waiting for some light." *Fix:* give paired suns their own line, such as "It's glowing. But its twin isn't."
6. **Her dimming is told after it has happened. SEEN.** When her light comes back, the camera shows her already dim. It returns to Lee, and only then do the words say "The blaze sinks, and sinks". *Fix:* hold the camera on her through both lines, and change her picture between them.
7. **Careless play still wins, and the Simurgh doesn't need the thinking she asks for.** Carried over from round 2 and not measured again, as you asked. Her opening words still say "Plain blows slide off her mirrors". *A question for Mathew about the whole game.*
8. **Nothing points to the palace once Azar's message fades. SEEN.** The goal still says "Go down the qanat". That is right for the main story, but the palace isn't in a goal line until Lee is on its roof. Azar's own spoken line isn't in Sunmarch yet (READ). *Fix:* add her line, and start the Ledger quest when he reads the note.
9. **The water-lift crowds Mahin, and has no shaft. SEEN.** It now stands right beside her, and the words say it goes "down into the dark", but it sits on flat tiles. *Fix:* draw a dark square under the cage. Move it two tiles right if there is room.
10. **One line of narration has speech marks. SEEN.** "The kitten climbs up Lee's leg..." appears as if somebody said it. *Fix:* use `n(...)`, not `say("", ...)`, at the start of `kit`. The Kettle and Gurgle do the same (READ).
11. **"Beetles haven't got ears" isn't strictly true.** Some do: certain scarabs and tiger beetles can hear. That is from my own knowledge, not looked up. *Fix:* "This beetle hasn't got ears."
12. **Lee fades inside a beam. SEEN.** Beams are drawn over people, so standing in one nearly hides him. It is worst in the wide one at the Rooftops' entrance after the ending. *Fix:* draw beams under people, or fainter over them.
13. **Passing messages still have no panel behind them. SEEN.** White text over patterned walls is hard to read. This is shared code, carried over from round 2.

## The other changes, checked for side effects

| Change | Result |
|---|---|
| Mirror Hall starting position | Good. Pressing the mirrors in reading order, or three other simple orders, no longer opens it (worked out from the game's data). Random pressing averages about 45 presses |
| Paired suns glow | Good. SEEN: on with the light, off without it. See Minor 5 |
| Her outgoing beam stops | Good. SEEN: Lee is now clear to see in front of her |
| Water-lift there from the start | Works both ways after the ending. SEEN. See Minor 9 |
| Goal lines in the last hall | Good. SEEN: "The second sunrise!" through the ending |
| Mahin's first words afterwards | Good. SEEN: bells first, caravans on a later visit |
| Steps, roses, domes, sand | Better. SEEN: the steps look like stone, the roses like flowers, and the sand is warm |
| Garden gate | The dome is better placed. The paving is worse: Minor 1 |
| Parvaneh's ladder | There. SEEN: by the window, a few steps from her |

## What I did for each heading

1. **Breakers: good. SEEN.**
   - Reloaded as she rose, after her light came back, and in the middle of the ending. That last one puts him back before the fight, and he can finish and get the prize once.
   - Jammed the cart in the corner: it was back in its place when he returned.
   - Lost to the Simurgh (health forced down): the retry starts at full health.
   - At g60 the way in is shut and there is no note. At g61 it opens.
   - No errors from the game in any run. The unit test passes: 7 of 7, 16,592 situations.
   - Two of my own scripts stopped early. One asked for somebody who had already left with Lee. The other lost its place when Lee stood close behind Mahin; I tried that spot by hand, and he walks away freely.
2. **The way.** Clear inside, with a goal line at every step. Minors 1 and 8 are about getting there.
3. **Looks.** I put all six maps side by side. All are open air and bright, none is gloomy, and no two look alike. Dunes lie all round, with no clouds.
4. **Words.** I read every line, most of them in the game. British English, short, warm and funny. The only fact I'd change is Minor 11. I checked the rest from what I know, not from sources.
5. **Story.** Nothing hints at Kade or at anything later. The grey-ship lines change correctly at g64 and g108 (SEEN).
6. **Play.** Straight, turned, reflected, coloured, split, then all together: it teaches, twists and tests. The full game was about 1,080 tiles, or 3 to 5 minutes of walking plus puzzles, talk and five fights.
7. **Family rules.** No family member fights, nothing is frightening, and nothing I recognised is copied.
8. **Sound and speed.** `gl-mornings` plays. The ground pictures are 0.48 to 0.88 MB.
9. **Privacy.** I found nothing private in this place's source, test, thread or audit files.

## What I could not check

- The sound by ear, real speed on a TV, and an Xbox pad.
- Lee's true level and party when he gets here. I used round 2's 1,500 experience and won all five fights with auto battle and auto timing on.
- Winning over the wild critters. The prompt comes up; I didn't go further.
- The unbroken game began in the town from set-up flags, not from the real story. It stopped just after the ending, so I checked the lift, the last hall and the walk out in a separate run.

## Three changes that would make it most fun

1. **Use the mirrors in the fight.** Every few turns she flares and her shield returns. Lee picks which way to turn a mirror to send it back and crack it. This also answers Minor 7.
2. **Make the second sunrise as big as its words.** Let the beam sweep out to the edge of the world, and end on a caravan's lamps turning towards it.
3. **Let the glint cats chase his beam.** When he turns a mirror, a cat races after the spot of light. One hidden treasure could need him to lead a cat to it.

Everything is in `/tmp/claude-0/s/959416518963/scratchpad/audit-morning3/`:
- **Pictures:** `m.jpg` (all six maps), `rise.jpg` (her entrance), `back.jpg` (her light returning), `end1.jpg` and `s/test-results/r68.jpg` (the ending, and the beam's stump), `gate.jpg` and `gate2.jpg` (the garden wall), `cart.jpg` (the doubled mirror).
- **Scripts:** `orders.mjs` (every order), `w/whole.mjs` (the unbroken game), `s/half.mjs` (reloads), `x/misc.mjs` (jammed cart, lost fight), `y/touch.mjs` and `z/late.mjs` (stages, afterwards).
