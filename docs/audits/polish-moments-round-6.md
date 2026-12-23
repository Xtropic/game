# Opening, ending and minigames: polish audit, round 6

**FAIL.** 0 blockers, 1 major, 11 minors. One test also needs mending before anybody can pass the last hour.

Commit 7646aade, branch cloud/polish-moments, 23 December 2026. Judged from GitHub run 51266377473 on this commit, and one 50-second play on the Mac at 1920 x 1080: the opening in real time, from the title to walking free.

Round 5's major is fixed. The new major is an old fault that no round of this audit has listed. It is a small job, because the figures are already painted.

Pictures are in `/private/tmp/claude-502/s/962014160763/scratchpad/audit6/`: `open` is the Mac play, `gh/<job>` is GitHub's, `s` holds the sheets.

## MAJOR

### M1. The Grey Armada and Commander Skarra arrive in an empty square
- **Repeat:** stage `g9`, walk to the well in Puddlebrook, and read on once the grey ship's picture has gone.
- **Picture:** `gh/moments-story/tour-007` and `tour-009`, both full size.
- **What Lee sees:** Lee alone beside the well on clean, coloured cobbles. The words say three soldiers drop in on ropes, the colour runs out of the stones, a little girl's coat goes grey and she cries, and one scout walks towards Charlee. None of them is there. About 13 lines go by before the first fight shows a scout. After it, Skarra drops in and speaks, over the same map, for about seven more lines.
- **It is worse than an empty stage:** the townspeople who stand in the square up to that moment, the little girl among them, all vanish when the scene starts. Neither the scouts nor Skarra has a face beside the words either.
- **Why it matters:** this is the villain's entrance and the end of the opening, in his first hour. Round 2 called the same thing a major when Skarra was missing from the bridge. (Charlee is missing from these pictures only because of how the test starts.)
- **Cause:** in `tools/godlee/part1.py`, line 670 sets stage `g10` before running `greyShip`. The townspeople's lists stop at `g9`, and nobody is listed for `g10`. `greyPlace` in `src/world/grey.ts` doesn't include Puddlebrook, so its colour stays too.
- **Smallest fix:** add `g10` to the little girl, Old Salt, Mrs Crumb and Mo. Add three `scout` figures and a `skarra` figure for `g10`, with Skarra behind a flag set as she lands. Both are already in `public-godlee/painted/people/`. Or make one held picture of the scouts and one of Skarra facing Lee and Charlee. Draining the square's colour would be a bonus.

## A test to mend before the next round (not the game's fault)

`moments-enda`, `endb` and `endc` all **failed**, for the same reason. The merge moved Big Bertram from (16, 10) to (18, 13), but the test in `tests/e2e/moments-story.mjs` line 68 still walks to where he used to be. It never lights his lantern, so Orla sends Lee back and the last card is never reached.

The game itself still works. In `godlee10`, on this commit, real keys go from the second Lantern Night to THE END and on into Puddlebrook, and Bertram is in plain sight two steps from Lee.

But the lantern picture in its place, the quarry, the hatch, the slap, the memories, the credits and carrying on **were not pictured line by line in any ending at this commit**. Walk to about (17, 13) and face right, as `godlee10` does.

## MINOR, worst first

1. **The same empty stage, twice more, but shorter.**
   - At the pram: "A trooper reaches the pram first" and six more lines, with no trooper. `tour-083` to `089`.
   - At the cages: no Charlee in a cage and no Kade before the hug, then no Kade or Pip after it. Kade and Pip do have faces beside their words. `tour-103` to `110`.
2. **Mr Pottle over sleeping Skarra** is clean now, but he stares straight out with his hands in his pockets while the words say he picks her up. `gh/moments-choices/fight-016`, `017`. Tilting him to look down would help.
3. **A choice with only one answer.** If Lee didn't go back for Skarra's sailors, the bridge asks "What does Lee do?" and offers only "She'll never listen. Fight." It looks broken, and nothing tells him why. `fight-013`. Drop the question and go straight on, or give one line of reason.
4. **Umbrax kneeling still looks like a shorter man standing up.** `gh/moments-enda/fina-009`.
5. **One empty screen at Lantern Night**, this time in ending B, and not in A or C. The first line is over plain dark blue. `gh/moments-endb/finb-029`. It has now been seen in three rounds, in different endings, so it is chance on a slow machine. Fix: hold the first line until the map has drawn.
6. **Bertram is still bald in the square** before the joke that needs his hat. He is now right beside Lee, so it shows more. `gh/godlee10/godlee10-lanterns.png`. He wears a woolly hat in the lantern picture that follows.
7. **The quarry after the hatch** doesn't change, and Bertram "comes puffing down the path" unseen. Nothing in the script has changed since round 5. Read, not pictured.
8. **Words that don't match pictures.** Nan "sits down very suddenly" but stands. Mr Pottle "takes off his hat" and keeps it on. Skye and her father "hold on" but stand apart. "He goes grey, and still" plays over Lee in colour. In the shed, "Charlee slowly backs away... until he is behind Lee", and he doesn't move. Sunmarch's "The water came back" still has a dark smudge and no water. `tour-055`, `fight-008`, `talk-019`, `told-014`, `open/016-say.jpg`, `gh/moments/cut-108`.
9. **Nan isn't in the grey hall** for her line "The Spire. That's where he'll make his last stand", straight after the scene with her son. `told-030`.
10. **Orla's head behind the objective box** when Lee carries on after the ending. Nothing has moved since round 5. Read, not pictured.
11. **The Lantern Launcher is the plainest drawing in the opening**, and its puff of smoke sits on the T of "THE". `open/012-cut-gl-morning-4.jpg`.

## The opening, timed

| From pressing A on the difficulty | Seconds |
|---|---|
| The opening picture show, not hurried | about 12.5 |
| Six lines in the shed, at a boy's reading speed | 25 |
| Walking free | about 38 |

It is short, funny, clear, and makes you want to know what the Launcher does. Every prompt named the pad's buttons, the text is large, the walking hint stays up long enough to read, and the aim is on the screen throughout. There were no page errors.

## Round 5's list, checked again

| Fault | Now |
|---|---|
| M1 Skarra "asleep" wide awake and cut off | **Fixed**; leftover in minor 2 |
| 1 Three pictures let go a line early | **Fixed**, all three. `talk-020`, `told-022`, and `006` in each ending |
| 2 The fireside with nobody at it | **Fixed** by the merge: a fire, the broken mirror, Kade and Nan. Nan is hidden by the words in GitHub's pictures, but that is where the test puts Lee. By the script he should be two steps lower, with her clear of the box |
| 3 Nan's spark beside her | **Fixed**, it is in her hands |
| 4 Umbrax kneeling | Open (4) |
| 5 Empty screen at Lantern Night | Open (5) |
| 6 The quarry | Open, not pictured (7) |
| 7 Bertram bald and behind the well | Half fixed: in plain sight, still bald (6) |
| 8 Umbrax still on the Spire | **Fixed**. Gone in endings A and B, and still there in C, as the words say. It can't trap Lee: the game doesn't save in the middle of a scene |
| 9 Words that don't match | Open (8) |
| 10 White patch on the house behind Mr Pottle | **Fixed** |
| 11 Orla behind the objective box | Open, not pictured (10) |
| 12 One flash of the map on the first press of A | Not seen, and not looked for frame by frame |

"...Mum?" has now been seen (`told-028`). The picture holds through it, and lets go on "he is gone", as it should.

## What the merge changed here

- **Better:** the fireside, the arena and its crowd, the lit Lantern Night, the ruined well, the house behind Mr Pottle, and Tidewhistle without ghost lamp posts in "Colour comes back".
- **No harm found** to the held pictures, the minigames, the title or the keep.
- "Colour comes back" now starts on a crooked house in the Gloam instead of a brick wall. It is all one pale green, as before.

## GitHub's jobs

Nine passed. The three endings failed because of the test, as above. The "A NEW FRIEND: Brakk" cards over big moments come from how the tests start, not from the game.

Every minigame opened, played and closed. Derby, Mr Pottle, Why, Shadow Cave and Leaf Catch were also lost or played badly, and each ends kindly. Light Bender, the crane, the organ and the Island Maker can't be lost, so "bad" there means leaving part-way.

## Good, and must not be lost

- The opening, from "A quiet little town" to BANG! and "Eats washing lines."
- The grey hall as one unbroken scene, with "Even Lee's big wrench is glowing" now over the best picture in the game, and "...Mum?" with Nan beside her son.
- The bridge by talking, now held until the Armada crosses.
- The seven lanterns staying up to the last word before the final fight.
- Nan with her own light in her hands.
- The fireside in the arena.
- Three endings, none a telling-off, and Umbrax gone when the words say so.

## Not checked

- Everything from Bertram's lantern to carrying on, line by line, in any ending (see the test above). `godlee10` shows only that it can be played through, and its last card is good.
- An Xbox, a real pad, a real television, and speed. GitHub has no graphics card.
- Sound, and how the voices fit the pictures.
- The two big fights as fights. The tests skip them.
- The bridge when Lee refused to go with Kade (the star-stone lines).
- Skarra's lines after the first fight, as pictures. I judged them from the script and the empty square before it.
- Text size in the crane, organ and island pictures, taken in a small window. The Island Maker as a whole game.
- Skipping the opening with B, a pad unplugged or asleep mid-scene, and leaving the shed.
- The story walked through from start to finish: scenes were started at their right stage.
