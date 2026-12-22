# Army battles and regions, polish round 1: FAIL

Commit c919239e, 22 December 2026, by a fresh `godlee-polish-auditor`. Played by pad at television size, with every battle also simulated.
1 blocker, 7 major, 10 minor. What was done about each is in the last column (all in the commits after c919239e).

| # | Fault | Done |
|---|---|---|
| 1 BLOCKER | The stronger Lee gets, the harder army battles become, until the pass and the Spire can't be won (0 of 6 at level 14 and at level 28) | Fixed: the evening-up counted soldiers once when they count twice. A test now plays every story battle at levels 3 to 44 and the regions at three levels |
| 2 MAJOR | Doing what Snooze says in the drill makes Lee's own company run (30 of 30) | Fixed, with a test |
| 3 MAJOR | A sideways push in a region's list spends coin and starts marches | Fixed: only the guard is chosen sideways |
| 4 MAJOR | "Really march on them?" could be passed by accident after moving away | Fixed: any move forgets the first press |
| 5 MAJOR | No way out of the war council | Fixed: "Not now" on marches, coin given back, nothing broken |
| 6 MAJOR | Losing a defence hid what going home costs | Fixed: the card says so before he chooses |
| 7 MAJOR | Friends marched on their own homes (Grimma on Emberglen) | Fixed: friends from that land stay out |
| 8 MAJOR | "SwordsSpears": the what-beats-what words touched | Fixed |
| 9 | The drill asked for the trick while it wasn't ready | Fixed |
| 10 | A lost region was easy to miss | Now also stays on the Kingdom page. Towns don't react to the Armada holding them: new content, not done |
| 11 | Badges, names and cursor words piled up in a scrum | Our badges rise above the scrum; the cursor's words go to the foot of the field |
| 12 | Small words in the ledger, no key to the map | Bigger on a television, with a key |
| 13 | "More emberglen home guard" | Fixed |
| 14 | Defending advice shown when attacking | Fixed: every ground has a line for attacking |
| 15 | "1 spears", "from The Grey Watch", "Every realm has come" | Fixed |
| 16 | Jude's crayon map changed nothing: another company took the flankers' place | Fixed, and for Skye's two companies |
| 17 | Sending a friend paid as well as fighting | Now half the coin |
| 18 | Victory card beside "Nearly done in!" | Fixed |
