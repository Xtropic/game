# Lighthouse incidents: place audit 7

Builds: aud12 (challenges) and aud13 (gentle); aud14 and aud15 for the new figures. Played at 1920x1080 with a faked Xbox pad.

| Part | Challenge | Gentle |
|---|---|---|
| Perrin and the patrol | **FAIL** (aud12): 1 Major | **PASS** (aud13) |
| Kennel escape | **PASS** (aud12, and once more in aud14) | **PASS** (aud13; figures glanced at in aud15) |
| Larder thief | **PASS** (aud12) | **PASS** (aud13) |
| The spoon | **FAIL** (aud14): 1 Major, a picture | **PASS** (aud13) |

Ami's lift from Sunmarch, no dock: **PASS** (aud12). No Blockers, nobody stranded, no page errors.
Both Majors are small fixes, and both are my judgement of looks: nothing stops Lee finishing.

## Ranked faults
1. **MAJOR, patrol: if Lee reaches the tunnel on its right-hand tile, Perrin runs straight through him.** `gl-hq-cove`, (13,6), both plans (played on "stay"; "sent" shares the scene).
   - See it: after the jetty, walk to (13,6), not (12,6). Perrin runs (12,7), (13,6), (13,5): through Lee, then stands half hidden behind him for all three closing lines. `au12/shots/endD-04.jpg`, `endD-08.jpg`.
   - From (12,6) it is right: he brushes past below Lee and stands beside him. The trigger covers both tiles, and both are natural ways in.
   - Why Major: "nobody running through Lee" was the test set, and it is the happy ending. (The last audit called a similar crossing by the log Minor.)
   - Fix, `hqchallenges.py`, `z([12, 5, 13, 6] ...)`: split it in two. Lee on column 12: as now. Lee on column 13: Perrin's path ends (9,7), (11,7), (12,6), (12,5), and he is shown at (12,5).
2. **MAJOR, spoon, aud14: Mr Peck is Stoker Tock in a hat.** (13,7).
   - He is drawn from `rc-tock`: same wink, blush, overalls and raised shovel, plus a bowler and moustache. Tock is a recruit who lives in the lighthouse workshop. `au12/o15.jpg` has them side by side.
   - Fix: draw him from a figure no recruit uses, or go back to aud12's `riveter` with the bowler and moustache (but Hobday now uses `riveter`, so change its colours well).
3. **Minor, patrol: two troopers don't run, they blink.** At "RUN!" only the corporal runs. The tall and tired ones stand still in full view, then are suddenly at the jetty. `jet-04.jpg`, `jet-05.jpg`. Fix: give each a `walk` too.
4. **Minor, patrol: the crab lines are said almost off screen.** The troopers are cut off in the bottom right corner, behind the buttons. Fix: `look` at (20,10) for the two lines, then back to Perrin.
5. **Minor, aud14 and aud15: Mrs Reddaway's raised wrist and ankles are purple**, and she has Mrs Crumb's pose, apron and two fruit baskets (Mrs Crumb lives in the hall). Her hat, hair and colours do tell them apart. Fix: keep the skin out of the colour change; better, use another figure.
6. **Minor, aud14 and aud15: Marnie is Wick the lamplighter** (a Clanghammer recruit) with red hair and a hat: same face, coat and pole. Wick has no home at the lighthouse, but could come with Lee. Fix: change the coat's colour.
7. **Minor, escape: Marnie says "They're OUT! Five of my lodgers!" straight after "You've caught one already?"** Fix: skip that line if the pot is sitting.
8. **Minor, looks:** Lee covers the person he talks to from below; the bag menu covers the tide newt when Lee stands above it; the SHOP label crosses Lee's chest at (8,12); in Sunmarch, Ami's boots are behind a boy's head; Perrin still hides in front of the rock and log, not behind them.
9. **Not repeated: one broken frame.** Just after loading a save in the cove, one screenshot showed the picture tiled six times (`endS-00.jpg`). Later loads did not do it. Probably this machine's software drawing; worth one load on the real Xbox.

## What was asked
**1. Patrol (aud12)**
- Rocks to log, both plans: Perrin goes round Lee and the log. Nobody doubled, missing or stuck.
- Log to tunnel and ending: "stay" from both tiles, "sent" from (12,6). The old jump back to the log is fixed. Dusk holds, the troopers stay for the crab lines, then daylight and the right ending.
- Trooper places are right: (16,10) after the seal, no longer piled up; then (19,10), (20,11), (21,10).
- Caught at the rocks: sent back to the rocks. My try at being caught by the tunnel missed the light, so that is unchecked.
- Slipped away from the rocks and from the log: friends return, daylight, and he creeps back to the right place in the dusk.
- Menu saves loaded: slipped away (twice), after the seal, at the log, after the jetty. All right. My save before the first sound didn't take (my menu script), so that state is unchecked.
- Two friends: away during the patrol, back after slipping away and at the ending.
- Left until g70, slipped away and after the jetty (both set with flags): Perrin gone home, daylight, all patrol flags cleared. At g110 the cove has only the chalk writing.

**2. Escape (aud12, aud14)**
- The caught pot sits at (7,14) beside Marnie, clear to see, and can be reached from above, left and below.
- It ran only in rows 13 to 15, always in front of the hall and in sight. Caught in 10, 10, 7 and 9 seconds, and 29 in aud13. Two runs timed out because my simple walker wedged on the hall's corner; the pot was in plain view each time.
- aud14's new line reads well. "Five out of five" and "It was me" both played.

**3. Larder (aud12)**
- Joss (7,12) and Elsie (8,11) are in place. Out of the hall at g55 with Gale waiting at (15,15): Lee walked away left at once.
- At nine stages from g49 to g69, with small and full buildings, a route check always found the way to the path. No pen.
- Stores: shut with the notice, still shut after a reload, open again after sorry.

**4. New figures**
- All five are the right size, feet on the ground, not hidden. Hobday (an old sailor) and Gilda pass. Peck fails (2). Reddaway and Marnie are Minor (5, 6).
- aud15 has the same Hobday, Mrs Reddaway and Marnie. The spoon's signs and new spoon picture are clear.

**Spoon challenge (aud14):** signs up to the chalk line, reload, signs down, both reasons, the board. All right.
**Gentle (aud13):** Perrin stays; Minnow owns up; Joss finds work; the spoon goes back. All finished, no challenge left in them.
**Lift (aud12):** gull's note, Ami, home, save and reload; talked to her on the jetty; back to Sunmarch unfinished; home again; finished Perrin; talked to her again; back. Then she and the notebook entries were gone.

## Not checked
- Stage, buildings and friends were set with flags, not played from the start.
- A real pad, a TV, sound, music, or smoothness (software drawing here, about 8 frames a second).
- "Sent" ending from (13,6); caught by the tunnel; a save before the first sound; Peck beside Tock in the game itself (compared as pictures).
- Gentle: Perrin sent home, "It was me", Joss's job, the other spoon endings. Lifts from Emberglen and Frostmoor.
- No fresh story, fact, privacy or file-size audit.

## Three changes for the most fun
1. Let all three troopers run for the jetty, bumping into each other.
2. Cut to the troopers staring at a real crab for its two lines.
3. Draw the gull pecking at the chalk line.
