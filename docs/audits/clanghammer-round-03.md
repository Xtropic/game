# Clanghammer, audit round 03 (full audit, fresh eyes): FAIL

No Blockers. Three Majors, all quick to mend. Everything that was played works: every quest finishes once, both recruits join, and the story carries on where it was left.
What fails is the top town (nobody in it for most of the game, and a torn patch in its floor) and a painting fault on seven houses.

Audited on a finished build of f4a21c0, in Chromium: walked with real key presses at 640 x 360, photographed at 1920 x 1080 (89 views on a grid over all six outdoor maps, 22 chosen spots, all 20 rooms).

## Majors

- **M1. The top town has nobody in it from g37 on.** `gl-clanghammer`. Snooze and both riveters only stand there at g34 to g36. After that the square before the great engine holds a signpost and a critter spot.
  Tock is there only until he joins, and Bodge only if the coal quarrel has happened. Lee comes back through this square all game long, to a town that is meant to be saved, warm and busy.
  See it: set stage g66 with `glEngine`, `chair.snooze` and `met.tock`. The list of who is there is `clanghammer-sign, wild-clanghammer`. The story data gives the same for g40 (without Tock and Bodge).
  Fix: four or five generic townspeople with no stage limit, using figures already painted, with one line for before the engine runs and one for after. Keep the two riveters as they are for g34 to g36.
- **M2. Seven houses are painted half one colour and half another.** The new colour catches only some of the orange bricks, so one wall is bright blue or teal and the next is orange, with ragged speckles between.
  Chimneys are blue on one side and orange on the other. It reads as a fault, not as paint. Plainest: Lower Works foundry (22, 5), Terraces (14, 19) and (17, 5), Market (31, 29).
  Also Yards office (10, 7), Terraces (17, 12), Old Workings (42, 16). Market (8, 14) is milder.
  Cause: the hard cut `(g - b < (r - b) * .30)` in `cut()`, `tools/godlee/cityart.py`. It leaves the more orange bricks alone, which only shows with a big turn of colour (`hue=` 130 to 200).
  Fix: drop `hue=` on those houses, or keep it under about 40, or make the cut catch all the brick.
- **M3. A torn piece of the old painting shows beside the stair to the Steam Market (what is left of round 2's M4).** `gl-clanghammer`, about (6 to 8, 19 to 20): a pale, broken, sketchy patch of square slabs lies in the dark cobbles,
  right beside a stair every player uses, with a smaller one on the stair's right. More pale scraps and a green one lie along the cliff foot at (6, 2) and behind the engine hall (18 to 21, 1).
  Fix: paint the same cobbles over those places, as was done at the two side gates.

## Minors

1. **"The tunnel" isn't a tunnel.** Signs, Snooze and the Favours page all say "the tunnel on the right" or "on the left". At `gl-clanghammer` (31, 14) and (0, 14) there is only a gap in the rocks. The signposts and needle save it. Draw an arch, or say "the gap in the rocks".
2. **Washing in mid-air (round 2's Minor 2, still there).** It crosses front doors at chest height, tied to nothing, and hides Lee and Charlee: the `made/washing` lines hung at Terraces (5, 14), (16, 7), (12, 21), (30, 14), (35, 21) and Market (7, 11), (12, 23). Hang it above the doors, between two houses.
3. **Tock contradicts everybody.** "That engine hadn't turned in a month" (`story.tock.2`). Snooze, Ferris and Digger Lode all say the ships came yesterday and it stopped then. Say "That engine had stopped dead."
4. **One fact can be read backwards.** Bryn, on woodlice: "They breathe with a sort of gill, so they can't ever dry out." It sounds as if drying out can't happen to them. Say "so they must never dry out".
5. **Two lines that don't change.** The cottage at `gl-clanghammer` (5, 17) still has "a family huddled round a stove" after the heat is back. The pass road (31, 11) is still "Armada country" at g108 to g110, when Ferris's grey ship wants to be painted yellow.
6. **The mill race looks cut out.** Yards (44, 17): the fall is a flat slab with a hard square corner and a white stripe, stuck on top of the river. Blend its top edge into the water.
7. **The Old Workings are the dullest map**: plain brown floor, much of it empty, especially (5 to 20, 15 to 28). It was asked for as an undercity and it is lit, so it isn't failed for gloom. More glow-worms and coloured lanterns would lift it.
8. The Lower Works' SHOP sign still floats well above its workbench (24, 8), and the glow over the hot cart and ingots is still cut off square.
9. A lamp-post stands inside Big Marigold's legs, Yards (41, 24). Move it two tiles.
10. The first hint ("New: press Q and Charlee sniffs out...") has no backing and can't be read over pale houses and stairs. It is the whole game's, not this city's.
11. The school's blackboard and the shelves in several rooms are still cut by the top of the screen.
12. One 404 in the console, `vo/packs.json`: harmless.

## Round 2's Majors, checked again

| | Now |
|---|---|
| M1 Snooze's errand | **Gone.** Played three ways: valve first, asked first, asked then done. She thanks him once, repeats the way while it's undone, and the errand is in the Favours list. |
| M2 straight paint lines | **Gone** on the houses looked at. But see M2 above, a different painting fault. |
| M3 Fizz has no feet | **Gone.** She has boots. |
| M4 top town's white edges and squares | **Mostly gone.** The houses are clean, bar a few white specks between railings, and the side gates blend. The patch by the market stair is left (M3 above). |
| M5 cold lines skipped | **Gone.** Crisp, Dot, Hob and Dolly all answer coldly, and Dolly doesn't open her shop. The rest have the same order in the story data. |

Round 2's Minor 1 is gone too: with the engine running and the pass not won, the goal reads "Talk to Forewoman Snooze when you're ready to hold the gate."

## Point by point

1. **Breakers.** The recruit walk passed from end to end: pies, crane, knocking pipe, organ, valve, Hob and Wick. The first walk did the trolley, the hen, the slide, every gate and the lift, reached every person and find on the four districts, and found the engine still waiting.
   It reported one failure, "Old Bess didn't start". Tried by hand straight after, all three handles answered from below and from the sides, and she started three times out of three. So this was put down to a key press lost while two browsers ran, not to the game. No script errors.
2. **The way.** The needle shows on every outdoor map and points to a way out. Signposts stand by the gates. It feels like a real city.
3. **Looks.** All outdoor maps and all 20 rooms seen. Rock and gorge lie round the city, never clouds. The rooms are varied. See M2, M3 and the Minors.
4. **People and words.** Every line was read from the story data: 66 townspeople, 30 things to find. The jokes land and the British English is right. The facts were checked from knowledge, not looked up. See Minors 3, 4 and 5.
5. **Story.** Nothing hints at what comes later or at Kade. The valve is still the best moment in the city, and Snooze's thanks finish it well.
6. **Play.** The steam organ is a real addition: pipe lengths match the notes, a wrong note costs nothing, and the last joke is good. The crane teaches, twists, then tests.
   All four critter fights were won using only the first move, with timing done for him, in 4 or 5 rounds, with Lee ending on 15 to 35 of his 50. Fair.
7. **Family.** None of them is here. Nothing frightening, nothing copied that was noticed.
8. **Sound and speed.** Every outdoor map asks for Clanghammer's own tune, and the pie shop for the soft one. The largest ground picture is 1.05 MB.
9. **Privacy.** A search of the notes, tools, tests and story data found no private paths, email addresses or phone numbers. `public-godlee/vo/` holds only an index.

## Not checked

- An Xbox pad, real sound, and smoothness on a real TV.
- The pass battle to its end, won or lost: it was started, but the script couldn't finish it. The goal and Snooze's line after a loss were checked by setting the flags and reading the story.
- Saving and loading in mid-quest, the shops, refusing quests, Nell, Ada and Fizz's favours, and the Clanghammer Bout. Round 2 played the first four; they weren't repeated.
- What Ferris, Granny Vane and Digger Lode say was read for every stage, not heard.

## Three changes that would make it most fun

1. **Make the top town celebrate.** Once the engine runs, fill the square: steam from the boilers, a stall handing out hot buns, children copying BOOM-hiss. It mends M1 and shows Lee what he did.
2. **Let Lee ride a coal cart** down the Yards' rails with Charlee, picking up coins on the way. Cobb's one-finger push already sets it up.
3. **Race Wilf down the slide** and back up the ladder, against the clock, with him and his umbrella always certain he'll win.

## Builder's answer (not checked by an auditor)
Major 1: five townspeople live in the top town, with lines before and after the engine runs; steam and bunting go up once it does. Major 2: no brick house is turned by more than 26 degrees of hue now, so none
is two colours. Major 3: the pale scraps are covered with the same cobbles. Minors done: 1 (words changed), 2 (washing hung high), 3, 4, 5, 6, 9. Not done: 7, 8, 10, 11, 12.
