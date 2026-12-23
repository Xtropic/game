# Opening, ending and minigames: polish audit, round 1

**FAIL.** 1 blocker, 6 majors, 15 minors.

Commit 513f4508, branch cloud/polish-moments. Played on the finished build in a headless browser at 1920 x 1080 with a stand-in Xbox pad, 22 and 23 December 2026. Pictures named below are in `/private/tmp/claude-502/s/962014160763/scratchpad/audit1/aud/`.

The story, the pacing and the ending are good, and nothing in the cut scenes or endings trapped me. It fails on one slow-down that gets worse every second in two minigames, a broken last card when the finished game is reopened, and a handful of pictures and words that are wrong at the moments that matter most.

## BLOCKER

### B1. Big Marigold (crane) and the steam organ get slower every second, without limit
- **Repeat:** open the crane or the organ, press A to start, and leave it. No input needed.
- **Measured on the same Mac, minutes apart, three readings of 4 seconds each:**

| Game | As built | With one line added |
|---|---|---|
| Crane, frames a second | 2.2, 1.7, 1.3 | 5.6, 5.8, 5.6 |
| Crane, shapes on the dark layer | 144, 228, 300 | 2, 2, 2 |
| Organ, frames a second | 2.9, 1.7, 1.4 | 4.9, 5.0, 5.8 |
| Organ, shapes on the dark layer | 180, 264, 336 | 2, 2, 2 |

  The low numbers overall are this busy Mac with no graphics card in use. The steady fall is the game's. The other minigames I timed (Why Chain, Leaf Catch) held steady at about 6 to 7. Twice the browser froze solid during the crane's second lift.
- **Cause:** `src/ui/miniScenes.ts:56` `place()` draws two dark plates on `veil` every frame. The other games clear `veil` first by calling `dimAll(0)`. `src/ui/craneScene.ts:88` and `src/ui/organScene.ts:53` never do, so two more see-through plates are added every frame and all of them are redrawn. At 60 frames a second that is about 7,200 extra shapes a minute. It also turns the plates solid black.
- **Why it matters:** both games last about a minute. On an Xbox this is a likely stutter, then a crawl, and possibly a closed tab. I could not test an Xbox, so how soon it bites there is unknown, but it has no ceiling.
- **Smallest fix:** `this.dimAll(0);` as the first line of `draw()` in `craneScene.ts` and `organScene.ts`. I tried the same thing from outside the game and it cured both. Add a check that the plate layer has no more than a few shapes after 100 frames.

## MAJOR

### M1. Reopening a finished game shows a broken last card, with the wrong button
- **Repeat:** finish the game, stop on the last card, close or reload, then Continue. Picture `endc/030-continue.jpg` (compare `endc/027-card.jpg`).
- **Seen:** no black behind the words, so they lie across the town and its people and the credits are hard to read. God Lee himself is missing. The words are off centre. It says "PRESS ENTER TO KEEP EXPLORING HALORIA" with the pad in his hands. A does still work, and nothing is lost.
- **Cause:** `src/world/exploreScene.ts:344` builds the card while the world is being made, behind the title screen: before the TV zoom is set (so 0.36 and 0.8 of the wrong width), before the first pad press, and before the opening fade clears `cover`. The card is built at `exploreScene.ts:1132`.
- **Why it matters:** this is exactly what happens when he finishes at bedtime and shows somebody the next morning.
- **Smallest fix:** at line 344 only note that the card is due, and call `end()` on the first update after the title has closed. That mends all four at once.

### M2. The Starwing turns into a different creature two lines after it hatches
- **Repeat:** play the `hatch` scene in any ending. Pictures `enda/036-hatch-gl-hatch_0.jpg`, then `enda/037-hatch-gl-hatch_-1.jpg`.
- **Seen:** out of the egg comes a painted dragon with golden wings. Then the big "A NEW CRITTER! Starwing" card shows a flat cartoon white owl with a rainbow fan. The ending and the credits go back to the dragon.
- **Cause:** `src/ui/joinCard.ts:30` still uses the old `critters/starwing.webp`; everything else uses `battle/starwing.webp`.
- **Why it matters:** it is the mystery of the whole game, answered twice with two different animals. The words say "wings like stained glass", which fits the old one better, so the new painting would ideally have more colour in its wings.
- **Smallest fix:** point the card at `battle/starwing.webp`.

### M3. Nan is cut off at the waist in the saddest moment
- **Repeat:** `gl-ordinary`, where Nan gives away her light. Picture `st1/058-gl-ordinary-0.jpg`.
- **Seen:** Nan's legs are missing and she looks sunk into the sand. Her cup is a small plain white square sitting on Lee's boot.
- **Where:** `src/cutscene/moments.ts:227-233` (the ground is painted over her at line 233, and the cup is a filled square).
- **Why it matters:** it should be the quietest, saddest picture in the game, and it looks like a mistake.
- **Smallest fix:** draw all of her, smaller, leaning on a rock or on Lee. Take the cup out or draw a proper one beside her.

### M4. The first words "GOD LEE" sit in the edge a television can cut off
- **Repeat:** `gl-godlee`, the moment he becomes God Lee. Pictures `st2/033` and `st2/035`. The words start about 2% from the left.
- **Where:** `src/cutscene/moments.ts:320`, `words(..., 84, 76, 32)`.
- **Smallest fix:** move the middle from 84 to about 98, or drop the size from 32 to 28.

### M5. Island Maker's title and instructions sit in the edge, and the instructions are too small
- **Repeat:** open the Island Maker. Measured: title from 1.4% down; help from 94% to 98.9% down; help at 22.5 px, under the 24 px rule. Pictures `mj/016-island-intro.jpg`, `mj/018-island-power0.jpg`.
- **Why it matters:** the help line is the only place the buttons are named. On a television that trims the picture he could lose it all.
- **Where:** `src/ui/islandScene.ts:268` (size 15), `:402` (`top.y = 10`), `:404` (`H - height - 8`).
- **Smallest fix:** keep both inside 5% and 95%, make the help 16 or more on plates like the other games, and make the sea a little shorter to fit.

### M6. The Isopod Derby starts with the racers and names against the left edge, and one is hidden behind Bap
- **Repeat:** start a race and look at the countdown. Picture `mi-derby/008-derby-run.jpg`. Measured: "Crumpet" starts at -0.1%, "Speedy" 0.5%, "Gerald" 0.6%, "Bap" 1.4%.
- **Seen:** Bap and Gerald start on top of each other in the middle lane, so it reads as one woodlouse with two names. On a trimmed picture Lee may not see his own racer.
- **Where:** `src/ui/derbyScene.ts:124`, `sx = 40 + (x - camX) * unit`, and the starting lanes. With four racers in three lanes, two must share.
- **Smallest fix:** change 40 to about 12% of the width, and start Gerald a body length behind or in another lane from Bap.

## MINOR

1. **Difficulty choice:** "You can change this any time: Menu > Settings > Difficulty." runs over Charlee and is jammed under "A real challenge!", and "Never get stuck." touches his tail. It is the second screen he ever sees. `src/ui/titleScene.ts:107` and `:127` (nine line breaks used as spacing). Picture `open/001-level.jpg`. Give the hint its own text lower down on the left, clear of the dog.
2. **Light only shines to one side:** `rays()` in `src/cutscene/kit.ts:90` fans to the left half only, so the egg, the Starwing, the golden burst, the reunion and the credits title have beams on one side. Pictures `enda/033-gl-hatch-0.jpg`, `endb/035-gl-credits-0.jpg`. Let it take a full circle for those.
3. **Big Bertram's hat:** the story says he never, ever takes off his woolly hat, and the last joke of the game is that he is bald underneath. He is drawn bald all through the game, and close up in `gl-lanterns` moments before the joke (`moments.ts:366`; picture `enda/029-gl-lanterns-0.jpg`). Draw a hat on him at least there. Best of all would be hat on until that line.
4. **The slap, the best joke in the ending, has no picture.** It plays over the dark, empty town square while the words describe the quarry. One held picture of Daddy and a bald Bertram would do it.
5. **The place behind the words can be wrong.** The quarry scene plays over the square (`enda/038-hatch-plain.jpg`).
6. **Fighting Skye has no big picture at all,** while talking to her has a lovely one. `src/cutscene/hooks.ts` hooks the talking branch only.
7. **Two held pictures go stale:** `gl-burst` (`moments.ts:167`) keeps the broken well up for five lines about Lee rising in gold. `gl-race` (`:188`) shows Kade level or ahead while the words say Lee wins.
8. **Crane and organ title words sit straight on the machinery,** with the arm, cab and pipes running through them. `mi-crane/000-crane-intro.jpg`, `mj/000-organ-intro.jpg`. Put a plate behind them.
9. **The derby never names its buttons:** it says "Steer him up and down". Use the button words, as Pottle and Light Bender do. Its words also have no plate.
10. **Island Maker is not explained enough.** The first card names A only, and B starts the game instead of leaving (every other game's first card leaves on B). It gives no goal or list of things to find. Looking mode (Y) hides every button name, so there is no word on how to get out. `mj/025-island-look.jpg`.
11. **Mr Pottle's moves:** Tip shows a second hat floating above the one still on his head. Spin squashes him to a thin line, like a turning card (`mi-derby/024-pottle-show.jpg`).
12. **Two styles side by side:** crane, organ, Leaf Catch, the lighthouse pictures and the Lantern Launcher card are flat shapes next to painted people and places. They are clear and playable but look like a different hand. The bottom plate in Leaf Catch also covers Lee's legs and the basket.
13. **Last card and credits:** a faint "Menu" label shows on the last card, though Menu does nothing there. The skip words in the credits half fall over the edge of the picture and are very faint. Jude's and the other name cards are fine.
14. **The memory pictures:** the two Emberglen chiefs stand in the water (`endc/018-gl-remember-5.jpg`). "3 friends came to stay" should be "Three", to match "One friend".
15. **Clouds at the dock** (`gl-dock`) have visible straight edges.

## What was played, and what happened

- **Opening.** Title, New Game, difficulty, first morning, six lines, then walking free in the shed about 80 seconds in, reading slowly on a very slow Mac. B goes back from the difficulty choice. B also skips the opening cleanly: he is free after 15 seconds with the goal and the pad words on screen. No page errors.
- **Every big moment** played in its place in the story, held behind its lines, and let go properly: morning, greyship, burst, race, dock, dome, ordinary, spark, lamp, blaze, greyface, lampdies, reunion, godlee, Skye, march, spire, colours, lanterns, hatch.
- **All three endings.** Spark: from the last choice to the fifth memory picture, when my time ran out. Seal: whole, through credits, last card, A, walking about and the menu. Grey: whole, with credits skipped by B, then the last card, reload, Continue, carrying on and a second reload. The Starwing and the ending were still there each time. The memory pictures were right for each set of choices, including broken friendships and Umbrax's fate.
- **After the end** he is back in a bright Puddlebrook with "Haloria is yours. Visit friends, finish your collections and play the minigames."

| Minigame | Won | Lost | Left at the start | Left part way |
|---|---|---|---|---|
| Isopod Derby | 2nd, Expert, prize | Lost only in the builder's pictures; my run was stopped while 4th | Yes | Yes |
| Mr Pottle Says | Master, prize, cap | Rookie, told the right move | Yes | Yes |
| Why Chain | 5 of 5, Legend | 0 of 5, still funny | Yes | Yes |
| Light Bender | All 8, Legend | Cannot be lost | Yes | Yes |
| Shadow Cave | 8 of 8, Legend | 0 of 8, says why | Yes | Yes |
| Leaf Catch | 17 leaves | 2 leaves, kind words | Yes | Yes |
| Big Marigold | All three lifts* | A tipped load, builder's pictures only | Builder's pictures only | Yes |
| Steam organ | All three tunes* | Wrong notes, he plays it again* | Yes* | Yes* |
| Island Maker | Two discoveries | Cannot be lost | B starts it, then B leaves | Yes |

\* Played with the B1 fix put in from outside, because the crane as built froze my browser twice.

- **Fairness, worked out by playing thousands of rounds in code.** Derby: doing nothing wins 6 in 100, mashing 8, sensible steering 74, and there is never a wall he cannot pass. Why Chain: the longest answer is right only 13 times in 30, so it cannot be cheated. Light Bender grows gently from one mirror to five. Shadow Cave needs the second lamp in 44 rounds of 100, and now and then (11 in 100) shows the same thing twice running.

## Good, and must not be lost

- The opening is quick, funny and finishes with him walking. The BANG and the name cards are a joy.
- Pictures that stay behind the words. The grey face in the round window, the reunion, and God Lee himself.
- Colour coming back to each land in turn. It is the best thing in the ending.
- The memories are really his: which friendships he mended, what he did with Skye, Kade and Umbrax, who came to stay. "There's a friendship there still to mend" is honest without being cruel.
- The family credits and "Made for Lee, with love from Uncle Mathew."
- Kind failure everywhere: the crane sets the load down gently, Mr Pottle shows him once more, Jude calls it "utter tosh".
- Nothing is wiped at the end, and he can carry on.

## Not checked, or checked only in part

- **An Xbox, a real pad and a real television.** Frame rates here are a busy Mac's and mean nothing except when compared with each other (B1).
- **Sound.** I cannot hear. No voice file was reported missing in my runs. Timing of voices against pictures was not judged.
- **The story moments were started from inside the game at the right stage,** with fights won for me, not reached by playing the whole story. The minigames were opened the same way, not by walking to the person who offers them, so the way in to each was not checked here.
- **The last two thirds of the Spark ending's memories** I saw in the builder's pictures of the same code, not in my own run.
- **Pad unplugged or asleep** in the middle of a scene or a minigame.
- **Sizes and edges were measured for minigames.** For cut scenes they were judged from the pictures.
