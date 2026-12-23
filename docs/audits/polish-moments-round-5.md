# Opening, ending and minigames: polish audit, round 5

**FAIL.** 0 blockers, 1 major, 12 minors.

Commit a7c39509, branch cloud/polish-moments, 23 December 2026. Judged from GitHub run 51259302698 on this commit (all 12 browser jobs passed) and one 66-second play on the Mac at 1920 x 1080. Round 4's major is fixed: people now stay in the picture through both big choices. The one major is in a picture made for that fix. It is a borderline major, on one path only, and a small job.

Pictures are in `/private/tmp/claude-502/s/962014160763/scratchpad/audit5/`: `fight` is the Mac play, `gh/<job>` is GitHub's, `s` holds the sheets.

## MAJOR

### M1. Skarra "asleep" is wide awake, and cut off at the shins
- **Repeat:** play `bridge9`, choose "She'll never listen. Fight.", and win.
- **Picture:** `fight/007-say.jpg` (full size), `gh/moments-choices/fight-015` to `017`.
- **What Lee sees:** the words say she sinks to her knees, her eyes close and she's asleep. The picture is her usual standing figure moved down: eyes open, glaring, hand on hip, baton in hand. Her legs and coat end in a hard straight line on top of the bridge, with floor showing below it. Next to Mr Pottle she looks like half a person stuck in the bridge. It stays for two or three lines, through "Mr Pottle picks her up".
- **Why it matters:** this is the payoff for everybody who chooses to fight, at a sad and tender moment, and it looks like a mistake.
- **Cause:** `kneel()` and `asleep` in `src/cutscene/moments.ts`. It cuts the figure at y = 146, but the bridge runs from 142 to 156.
- **Smallest fix:** lay the whole figure down (turned about 80 degrees, not cut) at Mr Pottle's feet. Or leave her out and show Mr Pottle alone in the warm light, with the words doing the rest. Look at it full size before calling it done.

## MINOR, worst first

1. **Three pictures still let go one line early.** Each is a change of one number in `src/cutscene/moments.ts`.
   - `gl-skye`, hold 1: "Half the Armada steps across the bridge after her" plays over a bridge with no Skye, no Mr Pottle and no troopers. If Lee refused to go with Kade earlier (`glRefusedKade`), "Skye turns back... holds it out to Charlee" is empty too (read in the script, not pictured). Make it 3. `gh/moments-choices/talk-020`.
   - `gl-godlee`, hold 4: "Even Lee's big wrench is glowing" drops from the best picture in the game to ordinary Lee in an empty grey room, then back to a picture. Make it 5. `told-022`.
   - `gl-spire`, hold 4: "Seven beams of light swing round, and meet", the last line before the final fight, plays over the plain map with no lanterns or beams. Make it 5. `gh/moments-enda/fina-006`, and the same in endings B and C.
2. **The fireside in the arena has nobody at it.** After the dome falls, Nan sits down beside Lee, talks him through it, and Kade lies about Pip. That is about 16 lines over a dark arena with only Lee in it: no fire, no Nan, no Kade. Before the dome, "a very small old lady... walks out" is empty too. The faces beside the words help, which is why this isn't a major. `gh/moments-story/tour-040` to `042`, `054` to `058`, `062` to `064`. No earlier round listed it. Charlee is missing only because of how the test starts. Fix: Nan, Kade and a fire as map figures for that stage, or one held fireside picture.
3. **Nan's spark now floats beside her** instead of being in her palm. It is no longer hidden and she is no longer washed out, so this is better than round 4. `gh/moments/cut-122`. Fix: move it about 6 to the right and down, over the saucer hand.
4. **Umbrax kneeling looks like a shorter man standing up.** His coat hides the cut far better than Skarra's does, and the choice reads well over him, but his face and arms haven't changed. `fight/016-say.jpg`. Turning his head down or tilting him further would help.
5. **One empty screen at Lantern Night, again in ending C.** The first line came up over plain dark blue, and the square was there by the next. `gh/moments-endc/finc-027`. It happened in ending C in round 4 too, and not in A or B either time. It may be only the slow machine. Fix: hold the first line until the map has drawn.
6. **The quarry doesn't change after the hatch.** The glowing stone is still in the crater, Daddy stands where he was, and Bertram "comes puffing down the path" but never appears until the slap. `fina-071` to `075`, `079` to `082`.
7. **Bertram is still bald on the map and behind the well** before the joke that needs his hat. `fina-048`.
8. **Umbrax is still standing on the Spire** after he has been given a spark, sealed away or left, for the one or two lines before Nan's picture. `fina-024`, `025`, `finb-022`, `023`, `finc-021`.
9. **Words that don't match pictures.** Nan "sits down very suddenly" but stands. Mr Pottle "takes off his hat" and keeps it on. Skye and her father "hold on" but stand apart. "He turns away from Umbrax, to the window... He goes grey, and still" plays over Lee facing Umbrax, in colour. Sunmarch's "The water came back" still has a dark smudge and no water. `cut-040`, `talk-019`, `told-012` to `014`, `fina-089`.
10. **White patch on the house behind Mr Pottle**, by the gable. `gh/moments-games/mini-012`. The look session's to fix.
11. **Orla's head is behind the objective box** when Lee carries on after the ending. The pram is now clear. `fina-118`.
12. **One flash of the map through the bridge picture**, for a single frame, at the first press of A on the pad. Seen once. `fight/z/028`. I think it is the game switching from keyboard to pad and resizing the picture, so Lee, who starts with the pad, is unlikely to meet it. `asStill`/`resize` in `cutsceneScene.ts`: draw straight after a resize.

## What I was asked to check

| Question | Answer |
|---|---|
| Does a real fight open cleanly over the bridge picture? | **Yes.** Pictured about 15 times a second on the Mac: straight from the picture to the fight, with nothing left behind. Skarra beaten, then the next picture fades in from black with no empty bridge between. The same for Umbrax at the Spire |
| Can choices be read over the pictures? | **Yes**, all three: the bridge, the grey hall and Umbrax's ending. The chosen answer is clear, and faces stay above the box |
| Does `gl-bridge` let go in the right place? | Yes. It now covers the council's footsteps, though nobody but Lee, Charlee and Skarra is in it |
| `gl-bridge-dad` | Yes, on both paths |
| `gl-drained` | Yes, for both answers |
| `gl-mother` | The picture and its first line are right. By its count it lets go on "he is gone", which is right, but GitHub's test ran out of time before that, so I haven't seen it |
| `gl-doorway` | Yes. It lets go on "he is gone, up through the roof" |
| `gl-asleep` | Lets go in the right place, but see M1 |
| `gl-beaten` | Yes, in all three endings |
| `gl-burst-well` | Yes, now covers both lines |

## Round 4's list, checked again

| Fault | Now |
|---|---|
| M1 People vanish at the keep and on the bridge | **Fixed** for both choices, Nan and Umbrax. Leftovers in minor 1 |
| 1 Nan washed out by her light | Fixed; the spark has drifted (minor 3) |
| 2 Bertram bald and behind the well | Open (7) |
| 3 Empty screen at Lantern Night | Open (5) |
| 4 The burst falls back to the map | Fixed |
| 5 The council's footsteps on an empty map | Fixed: the picture stays, though the council isn't in it |
| 6 Words that don't match | Open (9) |
| 7 Quarry after the hatch | Open (6) |
| 8 Umbrax stays after sealing | Better: he kneels through the choice. Open for the last lines (8) |
| 9 White patch | Open (10) |
| 10 Objective box over the pram | Fixed; now Orla (11) |
| 11 Slips between pictures | The orange along the top of the hall is gone in GitHub's pictures. The Guide button flash wasn't looked at closely |
| 12 Small thanks on the last card | Brighter, same size, and readable |

## GitHub's jobs

All passed, with no page errors reported. One gap in the test, not the game: the `told` part of moments-choices stops itself after 400 seconds, so it ends on Nan's first line and still passes. "...Mum?" has never been photographed at this commit. Give that scene longer.

Every minigame was won and left without trouble. Derby, Mr Pottle, Why, Shadow Cave and Leaf Catch were also lost or played badly, and each ends kindly. Light Bender, the crane, the organ and the Island Maker can't be lost, so "bad" there means leaving part-way.

## Good, and must not be lost

- The grey hall from Umbrax to God Lee is now one unbroken scene, and the choice is made with Charlee grey in front of you.
- Nan beside her son, and Nan small in the lit doorway if Lee never told her. Two pictures that show what his choice did.
- The bridge by talking: Mr Pottle walking out, then her colour coming back.
- The opening: Puddlebrook, BANG!, Lee, Charlee, the Lantern Launcher.
- The three endings, each with its own title and none a telling-off. The memories are really his.
- The hatch, the slap, the family cards, and "Made for Lee, with love from Uncle Mathew."

## Not checked

- An Xbox, a real pad, a real television, and speed.
- Sound, and how the voices fit the pictures.
- Nan and Umbrax from her hand on his face to "...Mum?" (see above), and the star-stone lines after talking to Skye.
- The opening in real time at this commit. I saw it only in stills.
- The two fights as fights: I left each foe on 1 health to reach the end. Losing them wasn't played; the code restarts a lost fight on the spot, without going back to the picture. On the Mac the Spire fight was started from the wrong map, so its background there means nothing.
- Text size in the crane, organ and island pictures, taken in a small window. The Island Maker as a whole game.
- The story walked through from start to finish: scenes were started at their right stage. Kade slumped by the keep door. A pad unplugged or asleep mid-scene.
