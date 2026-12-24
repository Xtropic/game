# Opening, ending and minigames: polish audit, round 8

**FAIL.** 0 blockers, 1 major, 13 minors.

Commit f8fe2823, branch cloud/polish-moments, 23 December 2026. Judged from GitHub run 51288596647 on this commit (all 13 play jobs passed), the smaller games' pictures from run 51266377473, and one play of about three minutes on the Mac at 1920 x 1080, by pad.

Both of round 7's majors are fixed, and so are four of its minors. The new wait does not hang or feel stuck. What fails this round is a scene no earlier round had pictured: Kade's betrayal, the biggest shock in the story, plays in an empty room.

Pictures are in `/private/tmp/claude-502/s/962014160763/scratchpad/audit8/`: `real` is the Mac play, `gh/<job>` is GitHub's, `s` holds the sheets.

## MAJOR

### M1. Kade gives Lee up in an empty, sunny room, and Lee is still standing there after he has left
- **Repeat:** stage `g72`. Walk to the pram, win the fight, and read on into the lamp room.
- **Pictures:** `real/118` to `133`, all together in `s/fire.jpg`.
- **What the words say:** the family, Nan and the council are packed into the room, Daddy with a deckchair, Jude under the table. A panel lifts. Up comes Kade with a wet face, and behind him Commander Skarra. He admits he lied about Pip and holds out his hand.
- **What Lee sees:** Lee, Charlee and his critter alone in a tidy, sunlit room, for all 15 lines I played, including the choice. No Kade, Skarra, Nan, Orla, Daddy or Jude. Skarra never speaks, so she has no face beside the words either. The box covers most of Lee whenever somebody with a face speaks. The corner still says "Get to Lochlann's pram."
- **If he goes with Kade:** "Then Lee follows Kade down the secret stair", and Lee is still standing on the rug (`real/133`). By the script he stays there until the next morning, while the words say he has gone and Charlee won't eat. That last part is read, not played.
- **If he refuses:** by the script Charlee stays at his side while Skarra grabs him and runs. He goes only after his barking has stopped. Read, not played.
- **Why no earlier round found it:** GitHub's test stops one line into this room, then starts the next scene outdoors.
- **Why major:** this is the same fault as the empty square in round 6, in a bigger scene, with a big choice in it. Round 5 called the empty fireside a minor because the faces beside the words helped. They help here too, but not with Skarra, and they can't explain a Lee who has left and hasn't.
- **Smallest fix:** in `tools/godlee/part7.py`, stand Nan, Orla, Daddy and Jude in `gl-lamproom` at `g72`, and add Kade and Skarra on a flag set at "Up the stair, slowly, comes Kade". Clear those two as they leave. Put Lee a row or two higher (`goto(LAMP, 6, 7)`), clear of the box. In "Go with Kade", make Charlee the hero with nobody following, straight after "Charlee howls". In "Refuse", move `alone` up to the line where Skarra grabs Charlee. Then have the test read this room to the end, both ways.

## MINOR, worst first

1. **Skarra's face is an old cartoon.** Beside her words is a flat drawing with a white plait and a brown stick. Her finely painted self stands a few steps away. `real/023`, side by side in `s/sk.jpg`. She has no painted portrait, so the game falls back to the old drawing. Nobody else in the scenes I saw does this. Fix: crop her painted figure into `public-godlee/portraits/skarra.jpg` and list it in `index.json`, or take `skarra` out of `GL_NOTE` in `src/art/portraits.ts`, so she shows a name only, as Bertram does.
2. **Not everything in the square goes grey.** The cobbles, stalls and well do, and it looks superb. Two big blue flags stay bright, and so does the little girl, in a green dress, on the line "A little girl's yellow coat goes grey". `real/010`. Fix: use the grey figure for her at `g10` in `greyPerson` (`src/world/grey.ts`), drop "yellow", and cover the flags too.
3. **The pram stays behind.** The troopers now leave on time, but "Lee scoops up Lochlann, pram and all, and carries him into the tower" plays with the pram still on the grass, for two lines. `real/116`, `117`. Fix: give `pram-raid` the same `glRaidOver` rule as the troopers.
4. **Nobody is in a cage.** The caged Charlee or Lee stands on open floor between three small cages. The words have him curled up asleep, or banging his head on the bars. `real/061`, `085`. It reads well enough. Bars drawn in front of him would finish it.
5. **Brakk vanishes from the reunion** in the version played as Charlee. He is there before the hug and gone after it, and no line I saw says why. `real/088`, `092`. Fix: keep him following, or give him half a line.
6. **The quarry.** Bertram "comes puffing down the quarry path", unseen until the slap picture. Daddy "sits down on a rock" and stands. All three endings: `finc-057` to `061`.
7. **A choice with only one answer** on the bridge. `gh/moments-choices/fight-013`.
8. **Mr Pottle over sleeping Skarra** stares straight out, hands in pockets, while the words say he picks her up. `fight-016`, `017`.
9. **Umbrax kneeling** looks like a shorter man standing. `finc-008`.
10. **Words that don't match pictures**, smaller ones. Bertram is bald in the square before the joke that needs his hat (`finc-031`). Nan is missing from the grey hall for her line, and Umbrax for his exit (`told-029`, `030`). In the memories, Sunmarch's "The water came back" shows a dark smudge.
11. **"Gold moth" is a cross blue ball of fluff.** `real/072`. It is the critter session's picture: pass it on.
12. **Mr Pottle three times over on Lantern Night.** Three men in the square have his coat and green cap, on the night he gets his daughter back. `finc-031`. Repeated townspeople are allowed, but he is a named character. Fix: use another figure for those three.
13. **Orla behind the objective box** when Lee carries on after the ending (`finc-099`), and the pram behind it on the next load (`finc-100`).

## Round 7's list, checked again

| Fault | Now |
|---|---|
| M1 Cages empty, wrong Charlee | **Fixed**, seen in the real game both ways. The right painted figures, clear of each other |
| M2 Two Charlees and no Lee | **Fixed.** One of each from the moment they swap to the end. The morning after the raid shows Charlee and Brakk, and no Lee |
| 1 Empty screen at Lantern Night | **Fixed.** The square is there on the first line in all three endings |
| 2 The square keeps its colour | **Mostly fixed** (2) |
| 3 Troopers stay by the pram | **Fixed.** The pram stays (3) |
| 4 Kade at Bertram's feet | **Fixed.** He stands clear, though the box hides his boots |
| 5 The quarry | Open (6) |
| 6 A choice with one answer | Open (7) |
| 7 Mr Pottle over Skarra | Open (8) |
| 8 Umbrax kneeling | Open (9) |
| 9 Words that don't match | Open (10) |
| 10 The gold moth | Open (11) |
| 11 Orla behind the objective box | Open (13) |
| Not checked: Skarra in the square | **Checked.** Every line pictured. She stands two steps from Lee and covers nobody |

## Does the new wait hang?

No. On the Mac, under heavy load, the gap from the last words in one place to the first in the next was 1.7 seconds, both times I timed it, with the caption fading in between. That feels like a page turning. By the code it gives up after about 3 seconds and carries on, and it doesn't wait at all where the picture is already up. All 13 play jobs got through every change of place they met. I didn't see it with a picture that never arrives.

I found nothing the playthroughs merge upset in this area. The softer lanterns are better: Lee's black clothes stay black on Lantern Night.

## Minigames

The six larger games opened, played and closed at this commit, and could be left part-way. Those that can be lost end kindly. The crane, the organ and the Island Maker were judged from the earlier run. The code changes since then don't touch them.

## Good, and must not be lost

- The square draining to grey, with three tall scouts in it and the town still watching. Skarra's entrance is now a proper villain's entrance.
- The cages: Kade limping in, Pip in her yellow coat in all that grey, and the hug.
- The endings, start to finish, all three: Bertram's lantern, Orla's small print, the egg, the slap, the memories that change with what he did, the credits, "Made for Lee", and Puddlebrook in sunshine with the Starwing beside him.
- The grey hall as one unbroken scene, and the bridge by talking.
- The opening: "A quiet little town", BANG!, "Eats washing lines."

## Not checked

- The rest of the lamp room after "Charlee howls", the evening that follows it there, and the whole "Refuse" side, as pictures. Read in the script only.
- The fights inside the scenes I played on the Mac: I skipped them. GitHub's Part tests played the scouts, Skarra, the raid and the cages fights with real keys and passed, but keep few pictures.
- An Xbox, a real pad, a real television, and speed. GitHub has no graphics card.
- Sound, and how the voices fit the pictures.
- A pad unplugged or asleep mid-scene, and a page closed during the new wait. By the code nothing is saved until a scene ends, so nothing half-done is kept.
- The bridge when Lee refused Kade, and skipping the opening with B.
- The crane, organ and Island Maker at this commit, and the Island Maker as a whole game. The crane has no picture of a win.
- The story walked from start to finish: scenes were started at their stage. The "A NEW FRIEND" cards, the critter-naming questions on Lantern Night, and Charlee missing from some of GitHub's pictures come from how the tests start.
