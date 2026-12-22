# Sound audit, round 2: PASS

Commit f7e74afe, 22 December 2026, by the same `godlee-polish-auditor`. No blockers, no majors, 5 minors. Shortened from
the auditor's report; the "Answer" lines are the builder's.

Two browser runs on GitHub's build with pad presses and the private voices. No page errors, no failed notes, highest peak 0.77.
All three majors and nine minors of round 1 were rechecked. Bertram's wail now fades before Jude's first line, the star
lands at about -22 LUFS (it was -43), and the place's tune is back on an army's result card and after a real press to leave.

## Minor

1. Ten Settings rows change in silence (Difficulty, Text speed and others). *Answer: fixed. Setting the volume was being
   counted as a sound.*
2. The guide closes in silence. *Fixed.*
3. A on the army result is silent. *Fixed.*
4. One 0.66 s gap in the music, once, just after a jump to the market on a very busy Mac. *Nothing changed. Listen for it on the Xbox.*
5. Not sound: with a save, New Game reloads the page and the Xbox controller card covers the first line of the story
   (`src/core/tv.ts`). *Left for whoever holds that file.*

Seen in passing: the army side panel runs to the edge of the screen and "Done" doesn't name the A button; "B to skip" in cut
scenes and the organ's top and bottom lines are inside the outer 5%.

## Not checked

The auditor cannot hear. No real Xbox: Edge may wait for a first press before any sound. Story scenes were played in slices.
Not played this round: Show drill, duel, tournament ring, derby, island and training screens, card pages, the ending from
start to finish, the Greyford needle, Dema's bell and the geysers. The three fixes above came after this audit and are
checked by the tests on GitHub, not by the auditor.
