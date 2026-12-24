# Opening, ending and minigames: polish audit, round 4

**FAIL.** 0 blockers, 1 major, 12 minors.

Commit 3cdf0c0c, branch cloud/polish-moments, 23 December 2026. Judged mostly from GitHub run 51244737391 (commit 3a723309, one small picture change earlier), where every job passed, plus two short plays of the tip on the Mac at 1920 x 1080. Round 3's major is fixed, and so are most of the minors that were worked on. The major below is the unfinished half of round 2's M2. Round 3 counted that as fixed because the first half of each scene now has a picture. I don't, because the most important half still doesn't.

Pictures are in `/private/tmp/claude-502/s/962014160763/scratchpad/audit4/`: `mem` and `umb` are the Mac plays, `gh/<job>` is GitHub's, `s` holds the sheets.

## MAJOR

### M1. The people vanish for the biggest moments: Nan and her son, and the choice on the bridge
- **Repeat, the grey keep:** play `umbrax` with Nan already told the truth. The picture of Umbrax lets go when "The last great choice" appears. Lee then stands alone in an empty grey room. After the God Lee picture it is empty again for the scene the whole story has been building to: "Nan Tilly walks past Lee... right up to the grey man by the pool", "She puts her old hand on his grey face", "...Mum?", "he is gone, up through the roof". Neither Nan nor Umbrax is in the room. That is six lines, plus the choice and two lines before the God Lee picture. If Nan wasn't told, "Nan Tilly stands in the doorway. Umbrax looks at her" is just as empty.
- **Repeat, the bridge:** play `bridge9`. The picture lets go when "Skarra is shaking. What does Lee do?" appears. There is nobody on the bridge, and no Mr Pottle. If Lee talks, she tips her hat and hops unseen for four lines until her colour comes back. If he fights, "Skarra sinks to her knees" and "Mr Pottle picks her up" have nobody in them, and no picture ever comes.
- **Pictures:** `s/ub.jpg`; `umb/021` to `025` and `038` to `049`; `gh/story` `tour-132`, `133`, `141`, `142`, `talk-013`, `talk-014`, `fight-013` to `015`.
- **Why it matters:** Lee is told to look at people who aren't there, at the two most emotional moments in the game, and is asked to choose what happens to someone he can't see.
- **Cause:** `src/cutscene/moments.ts`. `gl-drained` has `hold: 4` and `gl-bridge-dad` has `hold: 5`, so both end just before the choice (a choice counts as a line). Nothing in `src/cutscene/hooks.ts` covers Nan and Umbrax, and neither map has figures for them.
- **Smallest fix:**
  1. Raise `gl-drained` to 7 and `gl-bridge-dad` to at least 6, so each stays up through its choice. Going up to 10 also covers the talking. Check that the fight still opens cleanly over a held picture.
  2. Add one held picture of Nan with her hand up to Umbrax, Lee and Charlee behind, using the hall and figures already there. Hook it on "Nan Tilly walks past Lee" and on "Nan Tilly stands in the doorway".
  3. If there is time, add one for the fight, hooked on "Skarra sinks to her knees": Mr Pottle with her.

## MINOR, worst first

1. **Nan is washed out by her own light.** At the tip the spark has moved onto her, and its orange glow is drawn over her, so her face and clothes fade into the sunset. The spark also hides her teacup instead of sitting in an open palm. `umb/054`, `s/nan.jpg`. This is new in the last two commits. Fix, in `gl-nanlight`: draw the wide glow behind her before `fig(g, "nan"...)`, and only the small spark in front.
2. **Bertram is still bald on the map before the reveal, and hidden behind the well.** The picture gives him a bobble hat, then the joke in the quarry depends on him taking it off. `gh/moments-enda/fina-047`. Fix: a hat on his map figure until the hatch, and stand him beside the well.
3. **One empty screen at Lantern Night.** In the third ending, the first line, "Puddlebrook holds a second Lantern Night", came up over a plain dark screen, with the square there by the next line. `gh/endc/finc-026`. It happened once in three, on a very slow machine, so I expect it to be short or unseen on an Xbox, but I couldn't check. Fix: hold the first line until the map has drawn.
4. **The burst's words and picture now agree, but the next line falls back to the map.** "The colour comes creeping back... a dog is licking Lee's face. Then nothing" plays with Lee standing upright by the well. `gh/story/tour-019`, `033`. Fix: `hold: 2` on `gl-burst-well`.
5. **"Footsteps. Lots of them. The Lantern Council" and nobody comes.** One line between the two bridge pictures, on an empty map. `gh/story/talk-006`. Fix: move the `gl-bridge-dad` hook up to that line and give it one more line of hold.
6. **Words that don't match pictures.** Nan "sits down very suddenly" but stands. Umbrax "sits" and "kneels" but stands. Mr Pottle "takes off his hat" and keeps it on. The Sunmarch memory says "The water came back" over a dark smudge with no water. `gh/story/tour-049`, `gh/moments/cut-068`, `mem/013`.
7. **The quarry doesn't change after the hatch.** The glowing stone is still in the crater, and Bertram is never there on the map until the slap. `gh/moments-enda/fina-070` to `074`.
8. **Umbrax stays in the room after Lee seals him away**, for the four lines before Nan's picture. `gh/moments-endb/finb-011`, `012`, `021`, `022`.
9. **White patch on the house behind Mr Pottle**, by the right-hand gable. `gh/games/mini-012`, played at 2a3f04a6. The look session's to fix.
10. **Objective box covers Lochlann's pram** when Lee carries on after the ending. `gh/moments-enda/fina-119`. Fix: start Lee, or the pram, a couple of tiles over.
11. **Small slips between pictures.** For the first third of a second, before the black bars close, orange furniture shows along the top of the grey hall. The Guide button also flashes over the held picture for a frame before the words. `s/uz.jpg`, first and second rows.
12. **The last card's thank-you lines are small.** The voices and baby-sound credits are about 24 px, grey on black. They are readable, but they are the smallest thing on a card meant to be a gift. The same names are large in the credits just before it. `gh/moments-enda/fina-113`.

## Round 3's list, checked again

| Fault | Now |
|---|---|
| M1 Coloured blocks between memories | **Fixed.** All 14 changes on the Mac, each pictured at about 0.13, 0.23 and 0.35 seconds: no block in any. `s/mem.jpg`, `s/memin.jpg` |
| 1 Umbrax, Lee and Charlee vanish at the paw | **Fixed.** Pictured about 15 times a second across the change on the Mac: all three stay. The change itself is a cut through one black frame. `s/uz.jpg` |
| 2 Well broken when it is back | Fixed in all three endings |
| 3 Bertram bald on the map | Open (minor 2) |
| 4 Golden burst over an ordinary Lee | Fixed: gold for all three lines |
| 5 Nan's light like the sun | Moved and warmer, but now washes her out (minor 1) |
| 6 Lists showing through each other | Fixed |
| 7 Starwing and Charlee in one spot | Fixed walking right: they walk in a line, `fina-119`. Left not seen |
| 8 Grey ship's shadow has a straight edge | Fixed |
| 9 White patches on the house | Open |
| 10 Mr Pottle badly framed on the bridge | Fixed: his hat and all of Charlee are in the picture |
| 11 Words that don't match | Open |
| 12 Quarry after the hatch | Open |
| 13 Umbrax after sealing | Open |
| 14 Edges | Changed in the code for the difficulty page and the derby. The difficulty page's bottom line now looks inside the safe area; the derby has not been photographed since |

## GitHub's jobs

All passed. All three endings now go from the top of the Spire to the last card, reload, carry on, and reload again, and the Starwing is still there. The crane, last round's odd one out, was won in 16 seconds. A long wait before the colours in ending A, and 40 seconds before the memories on the Mac, were the "A new friend" cards showing one after another, because the tests give Lee 25 friends at once. That is the tests, not the game.

## Good, and must not be lost

- The memories now melt cleanly into one another, and they are really his: the friendship he mended, the ones still to mend in grey, Bap, Mr Pottle's "Hmm!".
- The three endings feel different and none is a telling-off.
- Charlee going grey, then the God Lee picture. The best few seconds in the game.
- The hatch and the slap. The family cards, and "Made for Lee, with love from Uncle Mathew."
- The opening: Puddlebrook, BANG!, Lee, Charlee, the Lantern Launcher. Quick, funny and clear.
- Minigame start cards say what to do in a few words, and losing is kind.

## Not checked

- An Xbox, a real pad, a real television, and speed. GitHub can't show speed and the Mac was busy.
- Sound, and how the voices fit the pictures.
- The opening in real time at this commit. I saw it only in GitHub's stills. Round 3 timed it at 36 seconds to walking, and nothing in it has changed.
- Derby, Mr Pottle, Why, Light Bender, Shadow Cave and Leaf Catch at this commit. Their pictures are from 2a3f04a6, and only the derby's start position has changed since.
- Mr Pottle's moves as he makes them. The Island Maker as a whole game: the test only opens it, plays a few seconds and leaves.
- Text size in the crane, organ and island pictures, which were taken in a small window.
- The choice to give the light to all the grey people, line by line. Kade slumped by the keep door.
- The story played through: fights were won for me and scenes were started at their right stage, not walked to. A pad unplugged or asleep mid-scene.
