# Opening, ending and minigames: polish audit, round 3

**FAIL.** 0 blockers, 1 major, 14 minors.

Commit 2a3f04a6, branch cloud/polish-moments, 23 December 2026. Judged mostly from GitHub run 51238064600 (all eight jobs), plus two short plays on the Mac with graphics on, 1920 x 1080, television view, stand-in Xbox pad. Both of round 2's majors are fixed. The one major left is a drawing slip in the ending that nobody had photographed before, and it is a one-line fix.

Pictures are in `/private/tmp/claude-502/s/962014160763/scratchpad/audit3/`: `p1` and `p2` are the Mac plays, `gh/<job>` is GitHub's.

## MAJOR

### M1. Coloured blocks flash in the corner between Lee's memories
- **Repeat:** play the ending to "It started with a bang" and watch the top left corner as each memory melts into the next. A solid block sits there and fades over about a second. It happened at 14 of the 15 changes in the ending I played. The blocks are dark blue, brown, purple, cream or green, and the biggest covers over a quarter of the width and about a third of the picture's height. One covers the start of the list "Somebody went back for them".
- **Pictures:** `blk.jpg` (four together); `p2/061`, `067`, `075`; all changes in `p2r.jpg`.
- **Cause:** `src/cutscene/cutsceneScene.ts`, `ready()`. To fetch the next picture early, it draws it "where nobody sees it", but it uses `this.prev`, the canvas holding the old picture that is melting away on screen. So the picture after next appears small in the corner. No other God Lee moment melts between pictures, so only the memories suffer.
- **Why it matters:** this is the gift part of the ending, and it looks broken again and again.
- **Smallest fix:** give `ready()` its own small spare canvas instead of `this.prev`. Check it by taking a picture 0.1 to 0.3 seconds into each change. The present tests take theirs later, which is why they missed it.

## MINOR, worst first

1. **Umbrax, Lee and Charlee vanish as he touches Charlee's paw.** When the words arrive, the hall is empty except for the pool, then all three come back by the next line. `gh/story/tour-131`, `132`, `133`. It lasted at least half a second on GitHub's slow machine. It should be shorter on a faster one, but I did not time it. Cause: `src/world/exploreScene.ts`, `cutscene()`: `dropHeld()` throws away every loaded picture just before the new held picture needs them. The same code runs for the broken well. Fix: keep the pictures when another held picture follows.
2. **The rebuilt well is still broken when the story says it is back.** At Lantern Night, "the old well is back in the middle of the square, rebuilt stone by stone" plays over the smashed well. It mends itself one line later. `gh/endc/finc-027`, also in endings A and B. Fix: in `tools/godlee/part10.py`, `lanternNight2`, move `sett(glWellBroken=False)` to the top.
3. **Bertram is still bald on the map.** The picture now gives him a good blue bobble hat, but straight after it he stands behind the well with his bald head showing. The well's roof hides most of him. `crop.jpg`, `p2/016`. Fix: the same hat on his map figure until the hatch, and stand him beside the well.
4. **Lee's golden burst is described over an ordinary Lee.** The picture lets go after one line, so "blazing gold, lifted right off his feet" plays over the plain square. `gh/story/tour-013`, `014`, `032`. Fix: `hold: 3` on `gl-burst` in `src/cutscene/moments.ts`.
5. **Nan's light looks like the setting sun.** The words say God Lee puts it in her palm. A plain white ball hangs halfway between them, low in a sunset, while she holds her teacup. `gh/moments/cut-110`. Fix: move it to her free hand and make it warmer.
6. **The memory lists still show through each other.** The single captions are cured. "Somebody went back for them" still ghosts over "And don't forget". `p2/075`. Fix: fade the list words out as the captions now do.
7. **The Starwing and Charlee walk in the same spot.** When Lee walks left or right the dragon is drawn over the dog, so both are a muddle. `p1/019`, `020`, `p2/108`. Fix: put the pet further back in `placePet()`.
8. **The grey ship's shadow has a straight edge.** A grey block with a hard upright side crosses the square behind the soft shadow. `gh/story/tour-000`, `gh/moments/cut-012`. Fix: soften that edge.
9. **White patches on the house behind Mr Pottle.** Still there. `gh/games/mini-012`. Probably the look session's to fix.
10. **Mr Pottle on the bridge is badly framed.** His hat touches the top edge and Charlee is cut in half on the left, for five lines. `gh/moments/cut-068`. Fix: pull the camera back a little.
11. **Words that don't match pictures.** Nan "sits down very suddenly" but stands. Umbrax "sits" and later "kneels" but stands. The Sunmarch memory says "The water came back" over a dark smudge with no water.
12. **The quarry doesn't change after the hatch.** The glowing stone is still in the crater, and Bertram is never seen there until the slap. `p2/037`, `039`.
13. **Umbrax stays standing in the room after Lee seals him away on an island.** Nan's picture now covers the lines after it, so this lasts only a few lines. `gh/endb/finb-011` to `022`.
14. **Edges.** On the difficulty page, "A: choose  B: go back" ends about 97% of the way down. On the derby start card, Gerald starts about 2% from the left. `p1/001`, `gh/games/mini-000`.

## Round 2's list, checked again

| Fault | Now |
|---|---|
| M1 Starwing turns into a common bird | **Fixed.** A dragon on the map, in a fight, on the card, in the memories, and after closing and reopening |
| M2 Umbrax and Skarra missing | **Fixed**, whether Lee talks or fights, apart from minors 1 and 10 |
| Well broken, whole, broken | Fixed. Minor 4 is what is left |
| Umbrax after the choice, no Nan | Nan fixed; Umbrax is minor 13 |
| White patches on the house | Open |
| Bertram's hat | Picture fixed, map open |
| Notices over big pictures | Fixed |
| Derby start card, other start cards | Plates fixed. The Island Maker still has none, but its words read well |
| Mr Pottle's moves | Changed in the code. I have no picture of a move, so not checked |
| Dirty rings on bright skies | Fixed in the race |
| Zoom and Speedy | Fixed, Zoom everywhere I saw |
| Words that don't match | Egg fixed, the rest open |
| Captions overlapping | Fixed except between the lists |
| Leaf Catch boot | Fixed |
| Crane's last lift, words over the shaft | Not seen this time |

## GitHub's failed jobs: the tests, not the game

- **moments-enda, endb, endc** all fail with "never reached the last card". The test stopped about a tile short of the well and pressed A, and nobody was near enough. On the Mac I walked up to the well with the pad, pressed A, and Bertram answered across it. That play then ran to the last card. Fix the test: keep walking until he answers.
- **moments-games2** fails with "no won.crane". GitHub draws one or two frames a second, so each press moves the weight right past the green. Round 2 won the crane here in 15 seconds, and the crane's rules have not changed since.
- **moments-story** passed, but it never offers "Talk to her" on the bridge, because it doesn't set `glSavedCrew`. Both its bridge plays are the fight.
- **moments, moments-games and godlee10** passed.

## What was played

- **Opening, in real time on the Mac:** title, difficulty, morning, six lines. Lee was walking 36 seconds after the start, at 60 frames a second.
- **Lantern Night to carrying on, on the Mac:** the kind ending (a spark for Umbrax), through Bertram, Orla, egg, slap, 16 memories, 12 credits, last card, reopening and walking on. No page errors.
- **GitHub:** every big moment at two points and held behind words; the big scenes line by line; all three endings from the top of the Spire to Lantern Night; every minigame opened, lost or played badly, and left. Every one with a win was won except the crane.

## Good, and must not be lost

- The God Lee picture, the hatch and the slap.
- Umbrax and Skarra now have the big meetings they deserve, and Charlee going grey is properly sad.
- The memories are really his, down to Bap, Mr Pottle's "Hmm!" and the hat for Loughlan. "And every single time, you came home."
- The family cards and "Made for Lee, with love from Uncle Mathew."
- The opening: funny, clear, and quickly over.
- Start cards on the minigames are now easy to read, and losing is always kind.

## Not checked

- An Xbox, a real pad or a real television. GitHub can't show speed.
- Sound, and how the voices fit the pictures.
- The Grey and Sealed endings after Lantern Night at this commit. Round 2 played them through.
- The Starwing in the training ring and the League. They use the same code as the map and the fight.
- "Talk to her" on the bridge line by line, though its picture was seen.
- The crane won at this commit, and Mr Pottle's moves as he makes them.
- godlee10's pictures: I read only its log.
- The whole story played through. Fights were won for me and scenes started at their right stage.
- Walking to the person who offers each minigame, and a pad unplugged or asleep mid-scene.
