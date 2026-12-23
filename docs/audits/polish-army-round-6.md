# Army battles and regions: polish audit, round 6, a short re-check (commit 493ad194): PASS

By a fresh `godlee-polish-auditor`, judging only the round 5 minors 3, 5, 7, 9 and 10, the level-ups after the headland, and the two new story battles at a slow pace. 0 blockers, 0 majors, 8 minors. No browser ran on the Mac: pictures came from GitHub run 51233342682, and win rates were simulated.

## What was asked for
| Round 5 minor | Verdict |
|---|---|
| 3. Slow defences | Fixed, just about: Greyford 91%, the Lower Works 62%, Sunmarch 55%, Emberglen 51% with the days gone by counted. Retuned afterwards, see below |
| 5. "PAUSED" through Snooze's box | Fixed (seen) |
| 7. The Kingdom page after the ending | Fixed. Round 5 was half right: no day passes by itself, but "Let a day pass" works without limit, pays coin and can bring an uprising. The page now says so |
| 9. Beating a former friend | Fixed (seen) |
| 10. Wording | Mostly fixed; the rest mended afterwards |
| 2. Level-ups after the headland | One corner message, from the code only |

## New minors
1. The Mayor's volunteers could still say "needs a leader". *Mended in 6566fb8b.*
2. Three plural names missed. *Mended in 6566fb8b.*
3. In the lava field battle Brakk leads the Ashfell company, and straight afterwards the story says he has just followed Lee up the slope. Ashfell and Steamrift also show only as "Brakk" and "Ami". **Open.**
4. Emberglen and Sunmarch were nearer half than two thirds with no wall. *Retuned in 6566fb8b.*
5. The 12-second start didn't help the very slowest player everywhere. *Now 9 seconds.*
6. The going-home warning left out the wall a raid pulls down. *Mended in 6566fb8b.*
7. "Break them all!" and a rising bell against former friends. *Mended in 6566fb8b, and the written briefing after it.*
8. Digging in with "Seven lanterns" wins the last battle with few friends, and slow wrong match-ups win the lava field 68% of the time with few friends and the shout. **Open.**

## The retune, checked by the same auditor (commit 6566fb8b): PASS
0 blockers, 0 majors, 5 minors. Simulated win rates over eight towns, with the days gone by counted. Walls stop at two; "everything built" is two walls and a level 3 watchtower.

| Way of playing | No walls | 1 wall | 2 walls | Everything built |
|---|---|---|---|---|
| Slow (an order every 5 to 10 s) | 81% | 85% | 90% | 99% |
| Very slow (8 to 14 s) | 58% | 65% | 72% | 95% |
| Quick (2 to 3 s) | 96% | 98% | 98% | 100% |
| Wrong match-ups, slow | 13% | 20% | 28% | 69% |
| Wrong match-ups, quick | 11% | 20% | 23% | 61% |
| No orders, or only the trick | 0% | 0% | 0% | 0% |

Slow, no walls: Greyford 94%, the Lower Works 78%, Sunmarch 81%, Emberglen 55%.

1. With everything built, wrong match-ups win about two in three, as they nearly did before (55 to 57% at 493ad194). Halving the watchtower's 0.03 a level in `exploreScene.ts`, `army()`, would mend it. **Open.**
2. Emberglen was the hardest, at 55%. *Eased afterwards: 66% in the builder's own run of the auditor's simulator, wrong match-ups 4%. Not re-checked by an auditor.*
3. A wall now adds only 4 or 5 points when Lee leads the defence himself. **Open.**
4. The slow-defence unit test is close to its limit for wrong match-ups at Clanghammer (33% against 34%). **Open.**
5. "Break every company they have" before fighting a former friend. *Mended afterwards.*
