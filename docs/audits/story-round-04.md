# Story audit, round 4 (a recheck)

23 December 2026. Read and played at `f46338f1` (`cloud/story-fixes`), on the build GitHub made of it. This round is narrow: the eight mends from round 3, and anything the mends or the merge (sound, final critters) broke. The spine and the table of every part are unchanged from `story-round-03.md`, except that its one failing cell, "towns the Armada takes: nobody mentions it", no longer applies.

## Verdict: ONE GAME

Nothing breaks the story and nothing on the main path feels bolted on. Raids are a better answer than the one I suggested. I found one small thing worth mending before Christmas (fault 1 below) and two that can be left.

## The raid rule

**Is it fair?** Yes. I ran the game's own rule 4,000 times for each kind of player, with nobody on guard.

| Walls on every town | Raids before the raid on the lighthouse | Coin lost to them | Coin left over from the realms |
|---|---|---|---|
| none | about 5 | about 290 | about 2,250 |
| one | about 4 | about 240 | about 2,300 |
| two | about 1 | about 75 | about 2,470 |

So a boy who never opens the Kingdom page loses roughly one coin in nine of what the realms send, and walls plainly help. No town fell in any of them.

**Is it plainly told?** Yes. On screen: "Cloudspire was raided! The Armada broke in and carried off 17 coin before everyone drove them off. Build a wall, or put a stronger friend on guard." The ledger shows the march coming too: "The Armada from The Grey Watch arrives in 2 days (strength 13)", beside "Defence 4".

**Can it leave him stuck?** No.
- *No coin:* I led a defence with an empty purse, and the game was told I had lost. It said "found no coin to take". Coin stayed at 0, the town stayed his, and the story carried on.
- When a raid lands by itself the day's income comes first, so he still went up, from 0 to 52.
- Every place in the story that asks for coin has another way on when he can't pay.

**An older save?** Mended. I saved a game with Puddlebrook, Cloudspire and Gull Point captured and an attack on the road from Cloudspire, then loaded it. Both towns came back, Gull Point stayed lost as it should, and the code cancels the attack on the next day because its town isn't the Armada's any more. Loading an old slot from the menu goes through the same start-up, so it is covered. I read those two points rather than playing them.

**Does it read as part of the story?** Yes. Everyone drove them off, so nobody has to mention it and nothing on screen disagrees. With no walls the raids all land on Cloudspire, right below the Grey Watch. That repeats, but it makes sense, and it points him at the fort to take.

**Around serious scenes?** Mostly quiet. Nothing showed when I moved the story through the Gloam or to the camp. The one gap is fault 1.

## Round 3's faults, checked

| # | Fault | Now | How I know |
|---|---|---|---|
| 1 | The Armada captures Puddlebrook | mended | played, and 36,000 simulated games |
| 2 | A march on the night before the Spire | mended | played: only "The realms send 137 coin", and the attack on the road was cancelled |
| 3 | The daily report in the Gloam | mended | played at two steps: nothing shows |
| 4 | Bibi Touran and Bibi Touba | mended | code: Bibi Zohreh |
| 5 | Thank-yous nobody finds | mended | played: "Something new is pinned to the notice board." came up as Lee walked, and Nan's note was there. Wren's and Lhamo's read too |
| 6 | "your kith win it" | mended | code: "your critters win it" |
| 7 | Level-ups inside the raid | mended | played: one corner line, and the pram scene runs straight on |
| 8 | Snooze's line before the family | mended | played: it comes after the hellos and before the tour |

## Faults left

BREAKS THE STORY: none. FEELS BOLTED ON: none.

### SMALL

1. **Raids can land in the sad scenes at Frostmoor, just before Nan says all is quiet.** `src/edition/kingdom.ts:165` (`kingdomDay`).
   - At the camp, while Oyun binds Kade's leg and Charlee limps, "Cloudspire was raided!" sat in the corner for five lines of talk.
   - The next step home, Nan says "the sky's been empty for days. So let's have your family here, while it's quiet" (`tools/godlee/part6.py:317`). A raid that day contradicts her. He won't see it either: the new cap message covers it at once, so 60 coin go with no word.
   - Each of the two steps gets a raid in about one game in five if he has built no walls.
   - *Fix:* from g67 to g69, treat it like the camp: clear the march and start none. It is one more condition on the `warOver` line in `kingdomDay`. Then Nan is telling the truth. Not voiced.
2. **"kith" is still on the League ring's page** in a few places (`src/ui/tourneyPanel.ts:59`, `:91`, `:96`, `:117`), though the page I saw in round 3 showed "critters", so God Lee's word swap seems to catch it. Leave it unless someone sees it on screen.
3. **Two soft bells ring at every new goal, sad ones too**, such as the camp after Kade's fall (`src/world/exploreScene.ts:499`, new in the sound merge). Read, not heard. They are quiet, so leave it unless it jars when played aloud.

## Did the fixes or the merge break anything?

I found nothing. The League's last-chance message now comes before the ice gorge, which is right, because Kade is hurt after it. Posy no longer gives her news before she has said who she is. The new sounds in the script fit their lines (a crack for the needles, the kettle, the great bell). GitHub had passed every test job except the whole-game run, which was still going when I wrote this.

## On screen

Real browser, one at a time. Pictures are in this worktree's `test-results/` (not in git): `r4-r4-1-oldsave-ledger.png`, `r4-r4-2-nocoin.png`, `r4-r4-3-march-ledger.png`, `r4-r4-5-lost-news.png`, `r4-r4-6-bridge.png` (fault 1), `r4-r5-2-home.png`, `r4-r5-4-pram.png`, `r4-r6-pinned.png`.

Each run jumped to its starting point. Moving the story on a step was done by the test, not by playing the scenes between. The two army battles were opened, then given their result. My three runs say "failed" in their logs: one of my own checks broke after I reloaded the page, and twice I sent Lee to stand on the bench below the notice board. The game was fine each time.

## Not checked

- The whole game in one sitting. The whole-game test on GitHub had not finished.
- How raids go with friends on guard.
- Anything by ear, and an Xbox pad.
- The League bout after the merge, the Hard level, and the new critter pages, beyond reading the changes.
- The two waiting army battles, which are not joined yet.
