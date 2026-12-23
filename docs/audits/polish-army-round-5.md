# Army battles and regions: polish audit, round 5 (commit 4edb04da): PASS

By a fresh `godlee-polish-auditor`. 0 blockers, 0 majors, 10 minors. No page errors from the game. Eight battles were played in a real browser on seven grounds (seven with a pretend Xbox pad, one with keyboard and mouse), and several thousand were simulated with 17 ways of playing. All round 4 majors are confirmed fixed.

None of the minors below has been fixed yet: the audited commit went forward as it was, so the join could start.

## Minor, worst first
1. If the ledger is never opened, two friends' towns fall to the Armada, but nothing changes in the towns and their companies still march. *The join turns a lost defence at a story town into a raid, which should remove this.*
2. After the headland, eight level-up boxes, one press each, come straight after a serious scene (`exploreScene.ts`, `army()`).
3. At one order every 7 seconds, defences at Sunmarch, Emberglen, Greyford and the Lower Works are won on the first try only 3 to 11 times in 36. At 4 seconds, 81 to 97%. Ease `hard` by about 0.05 on defence and add defences to the pace test (`src/army/fields.ts`).
4. The Kingdom page doesn't say that a leader waiting for an apology is standing at the lighthouse, and the ending's "We'll start saying sorry tomorrow" leads to nothing.
5. In the drill, "PAUSED" shows dimly through Snooze's box (`src/army/leeScene.ts:410`: don't draw it when `def.coach` is set).
6. Badges and names stack where three or more companies meet.
7. After the ending no more days pass, so "sends coin a day" and "it may rise up" never come true.
8. Marches on bandits or a former friend play the Armada's drums (`src/army/armyScene.ts:29`).
9. Beating a former friend gets confetti, "Hooray!" and joke shouts.
10. Wording: "The Red Dunes is won", "More hook gang run for it!", the Mayor's volunteers "need a leader" in the council, and the tip after a loss doesn't mention an unused trick.

## Wins in simulated regional battles
Doing nothing 0%, only the trick 0%, digging in 1%, wrong match-ups 7%, everybody on one enemy 40%, whoever is nearest 58%, green arrows with an order every 2 to 4 seconds 92 to 94%.

## Not checked by the auditor
A real Xbox, pad or television; sound; true frame rate; a long session; the "How it works" card before a first battle without the drill; touch; all 24 grounds by hand; travel locks on screen; the Clanghammer and Cloudspire rifts as they open; the second chance to make amends; the Lord Umbrax fight and the scenes between the Spire and the egg; closing the tab in mid-battle in this build.
