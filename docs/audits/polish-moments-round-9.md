# Opening, ending and minigames: polish audit, round 9

**FAIL.** 0 blockers, 1 major, 14 minors.

Commit f3daf8e2, branch cloud/polish-moments, 23 December 2026. Judged from GitHub run 51296842101 on this commit (all 13 play jobs passed), the smaller games' pictures from run 51266377473, and one play of about half a minute on the Mac at 1920 x 1080, by pad.

Round 8's major is fixed. Kade's betrayal is now one of the best scenes in the game. The fix brought one new fault with it: the family stand in the lamp room too early, so Lee can walk in on them before he has saved the baby. It is a two-line change.

Pictures are in `/private/tmp/claude-502/s/962014160763/scratchpad/audit9/`: `early` is the Mac play, `gh/<job>` is GitHub's, `s` holds the sheets.

## MAJOR

### M1. Lee can walk into the tower first, find the baby already safe, and be told to stay there
- **Repeat:** stage `g72`, just after the picnic and the army battle. Nan shouts "Everyone into the tower! NOW!" Follow the painted path round to the tower door. It passes below the pram without setting off the scene. Go in. I walked it by pad.
- **Pictures:** `early/000` to `008`, all together in `early.jpg`. Clearest: `early/005-talk-nan.jpg`.
- **What Lee sees:** outside, two troopers stand over Lochlann's pram. Inside, Lochlann is in his pram beside Orla, with Daddy, Jude and Nan all calm. The corner changes from "Get to Lochlann's pram" to **"Stay with the family."**
- **What happens then:** nothing. I pressed A beside Daddy and beside Nan, and neither said a word. I waited six seconds. I closed and reopened the game, and it put him back in the same room with the same words.
- **Why it matters:** the game tells him to stay in a room where nothing will ever happen, at the most exciting point of the story. The only clue is the small needle, which points out of the door and so argues with the words. He isn't locked in: he can walk out, and outside the goal is right again. Many players will go straight to the pram, two steps away, and never see this. But Nan has just ordered everyone inside.
- **Cause:** the five family figures and the new corner line depend only on the stage, which is `g72` both before and after the fight. Before this commit the room was empty and the corner still said to get to the pram.
- **Smallest fix:** in `tools/godlee/part7.py`, add `"flag": "glRaidOver"` to the `when` of the five `lamp-` family figures (line 235), and change the objective key `g72@gl-lamproom` to `g72?glRaidOver`. The game already reads keys of that kind. Then check that walking in early shows an empty room and "Get to Lochlann's pram."

## MINOR, worst first

New this round:

1. **The corner answers the big question for him.** While Kade holds out his hand and the choice is "Go with Kade" or "Refuse", the corner says "Stay with the family." That reads as an instruction to refuse. Picture taken one line later: `gh/moments-choices/refuse-011`. Fix: leave the corner blank in that scene (`"g72?glRaidOver": ""`), which also covers the second half of M1.
2. **The grey lighthouse isn't grey inside.** The words say grey creeps up the walls, over the floor and over the round table. The next picture is the lamp room at night with its blue rug, red curtains and coloured books. `refuse-018`, `gh/moments-story/tour-112`. Outside, next morning, it is properly grey. Fix: add `gl-lamproom` to `greyPlace` in `src/world/grey.ts` for that evening, on a flag set when the lamp goes out.

Still open from round 8:

3. **Two blue flags and a girl in a green dress** stay bright in the grey square, on or near "A little girl's yellow coat goes grey". `tour-009`, `012`.
4. **Nobody is in a cage.** The caged friend stands on open floor. `gh/moments-choices/dog-001` to `004`.
5. **Brakk vanishes from the reunion.** He is there before the hug and gone after it. `tour-123` to `131`.
6. **The quarry.** Bertram "comes puffing down the quarry path", unseen until the slap picture. Daddy "sits down on a rock" and stands. All three endings: `finc-056` to `060`.
7. **A choice with only one answer** on the bridge: `fight-013` offers only "She'll never listen. Fight."
8. **Mr Pottle over sleeping Skarra** stares straight out, hands in pockets, while the words say he picks her up. `fight-016`, `017`.
9. **Umbrax kneeling** looks like a shorter man standing. `finc-007`, `008`.
10. **Words that don't match pictures**, smaller ones. Bertram is bald in the square before the joke that needs his hat. Nan is missing from the grey hall for her line (`told-030`), and from the cliff the next morning while she "takes both his hands" (`refuse-019` to `022`). Pip is "in a yellow coat" and "grey from head to toe", and the picture shows only grey (`refuse-013`). In the memories, Sunmarch's "The water came back" shows a dark smudge.
11. **"Gold moth" is a cross blue ball of fluff.** It belongs to the critter session. Not looked at again this round.
12. **Mr Pottle several times over on Lantern Night.** Men in his coat and green cap stand about the square on the night he gets his daughter back. `finc-031`.
13. **Orla behind the objective box** when Lee carries on after the ending (`fina-118`, `finb-112`, `finc-098`), and the pram behind it on the next load.
14. **Straight cuts of light on the lamp room walls.** Pale upright bands run down both sides of the picture, outside the room. They look like a fault, not a wall. `refuse-011`. They are in older pictures too. It belongs to the look session: pass it on.

## Round 8's list, checked again

| Fault | Now |
|---|---|
| M1 Kade's betrayal in an empty room | **Fixed** both ways, but see M1 above. Nan, Orla, Daddy, Jude and the pram are there; Kade and Skarra come up by the bookshelf |
| Lee still there after he leaves | **Fixed.** Only Charlee is on the rug that night, and he sets off with Brakk in the morning |
| Charlee still there after Skarra takes him | **Fixed** by that night, in pictures. The moment itself was read, not pictured |
| Lee hidden by the box | **Fixed.** He stands clear of it |
| 1 Skarra's old cartoon face | **Fixed.** The new portrait matches her figure and has no halo. It is a little soft close up, which won't show from a sofa |
| 3 The pram stays on the grass | **Fixed.** Gone on the first line after the fight (`tour-104`) |
| 2, 4 to 13 | Open: numbers 3 to 13 above, in the same order |

## Minigames

The larger games opened, played and closed at this commit, and could be won, lost and left part-way. The losing words are kind. Nobody is trapped in one. The crane, the organ and the Island Maker were judged from the earlier run.

## Good, and must not be lost

- **The betrayal.** Skarra tall by the bookshelf, Kade small in front of her, the family across the room, Lee and Charlee between them. Then Charlee alone on the rug in the dark.
- "Lee, NO!" and "Clause one: come home."
- The square draining to grey, and Skarra's entrance, now with a face to match.
- All three endings, start to finish: Bertram's lantern, Orla's small print, the egg, the slap, the memories that change with what he did, the credits and "Made for Lee". The gentle ending's memories, with 25 friends and nine named critters, feel like a gift.
- Carrying on in sunny Puddlebrook, after a reload as well.
- The opening: "A quiet little town", BANG!, "Eats washing lines."

## Not checked

- Lines in the lamp room between Kade's arrival and the choice, and the lines straight after Skarra grabs Charlee, as pictures. GitHub kept only a few from that room. In the "go with Kade" pictures the room is at night only because of how the test starts.
- The lamp room scene on the Mac: my one play went on M1.
- The army battle and picnic leading into `g72`. I started at the stage, where the story puts Lee. Whether other friends are with him doesn't change M1.
- An Xbox, a real pad, a real television, and speed. GitHub has no graphics card.
- Sound, and how the voices fit the pictures.
- A pad unplugged or asleep mid-scene, and a page closed mid-scene. By the code nothing is saved until a scene ends.
- The bridge when Lee refused Kade, and skipping the opening with B.
- The crane, organ and Island Maker at this commit, a win on the crane, and the Island Maker as a whole game.
- The story walked from start to finish. The "A NEW FRIEND" cards mid-scene come from how the tests start.
