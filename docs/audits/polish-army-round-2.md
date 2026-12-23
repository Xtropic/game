# Army battles and regions: polish audit, round 2 (commit bbfa37ab): FAIL

By a fresh `godlee-polish-auditor`. 0 blockers, 6 majors, 12 minors. No page errors. What was done about each is in *italics*.

## Major
1. What beats what barely matters once the trick is used: deliberately wrong match-ups won 97% of marches and 89% of defences. *Match-ups 2.3 / 0.35 (were 1.7 / 0.6), and a company mostly hurts the one it is fighting. Now, with the trick, one order every two seconds: right 95% and 93%, whoever is nearest 71% and 70%, wrong 57% and 17%. In `armyBalance.test.ts`.*
2. A friend's town won back from the Armada throws Lee out three days later. *It never rises up now. Bandit country, forts and invaded lands still can.*
3. The Sunmarch rift on visiting day sends Lee to a ledger that won't open. *The ledger and the Kingdom page open that day.*
4. "The Ash Fields" shows as "The Charlee Fields", and the ice trick "sings" as "whistles". *Fixed.*
5. In a scrum you can't see who is fighting whom. *Companies keep elbow room, the green and red arrows sit beside the enemy's own badge, and in a crowd the cursor means the enemy once a company is picked.*
6. Most tricks show nothing on the field. *Everyone a trick works on changes colour, says something, and has steam, mist or sparks over them for as long as it lasts.*

## Minor
1. Ignoring the ledger costs 3 to 5 regions, Puddlebrook nearly always. *Never Puddlebrook now, and never more than two at once. Tested.*
2. No "Not now" when defending. *Added: the march is still coming.*
3. Peace after the ending is promised but isn't there. *Nan and the ledger no longer promise it.*
4. Ledger text cut through the middle. *The page is laid out in two columns; nothing is cut.*
5. The victory card covers the cheering. *It waits 1.6 seconds.*
6. "A: To battle!" when A does something else. *The letter shows only when it does that.*
7. "Go through the gate, or round" where there is no gate. *Gone.*
8. "Here come more: More Armada troopers!" *Fixed.*
9. The drill's result contradicts itself. *Reworded.*
10. The regions map is a thumbnail. *About a quarter wider, with its key and the last news under it.*
11. Sitting still wins the pass at some levels. *Pass, headland and Spire retuned: sitting still nearly always loses.*
12. Wreck Reef's wrecks look like brick; the Spire is grey on grey. *Not done.*

## Not checked by the auditor
A real Xbox or pad, sound, frame rate, the headland and Spire in this build, three of the four rifts as played, amends chances 2 and 3, invading after the game, the keyboard, saving in the middle of a battle, and all 24 grounds in this build.
