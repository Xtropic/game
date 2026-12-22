# Army battles and regions: polish audit, round 3 (commit fdb0f4d6): FAIL

By a fresh `godlee-polish-auditor`. 1 blocker, 3 majors, 14 minors. No page errors. What was done about each is in *italics*.

## Blocker
1. Making amends is undone three days later: the region "rises up" and goes to bandits. *Fixed: a region given back needs no holding. `kingdom.test.ts` now mends each of the four lands from the real story steps and lets ten days pass.*

## Major
2. On the headland, the Armada's second wave stands in the sea and never arrives. *Off the field is sea now, and a late company comes on at the first row with dry land. Tested on every field.*
3. Pressing only the trick, with no orders, wins the pass, the headland and the Spire. *A company Lee has given no order for 45 seconds fights at 78%, and its card says "Needs an order!"; nobody wins on time without giving an order. Trick-only play now wins none of the story battles and under a tenth of the regions. Tested.*
4. The Clanghammer rift opens before Clanghammer is in the ledger. *It is there from g35. Tested for all four rifts.*

## Minor
1. Cloudspire always falls first, before the drill. *No marches till the drill is done (or g37); equally weak places are picked at random.*
2. Following the advice about the ground doesn't help. *Fords cost more and high ground protects more.*
3. Defences start too fast. *Six seconds' grace before the enemy moves.*
4. The news is a paragraph. *Two items at most a day.*
5. Old bad news after amends. *Replaced by "... and Lee are friends again."*
6. Places not on the map can be marched on. *Listed only once the map shows them.*
7. "Come in with the tide" when defending. *Reworded to fit both.*
8. Companies at the top hide under the winning bar's words. *Not done: the words last two seconds.*
9, 10. Words pile up; "Pick them" on empty grass. *The cursor says nothing over one of ours in a fight.*
11. "Emberglen's people have been Emberglen's". *Reworded.*
12. Companies stand on solid walls. *Not done: it is how the figures are drawn, not where they are.*
13. The ledger's key line is small on a television. *16 layout px, brighter.*
14. The Spire is grey on grey and the wrecks look like brick. *The Spire is violet dusk with a pale road; the wrecks have planks.*

## Not checked by the auditor
A real Xbox, pad or television, sound, true frame rate, walking up to the envoys, the Emberglen and Sunmarch rifts replayed, the drill in the browser (the `tutorials` test plays it), closing the tab in mid-battle, mouse and touch, travel locks, and an ending watched whole with broken friends.
