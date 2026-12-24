# Opening, ending and minigames: polish audit, round 10

**PASS.** 0 blockers, 0 majors, 13 minors.

Commit 950c2fc0, branch cloud/polish-moments, 23 December 2026. A narrow re-check of round 9's one major (M1). Everything else is carried over from round 9 and was not looked at again.

Judged from about two and a half minutes of play on the Mac at 1920 x 1080 by simulated pad (two short runs, because the first run's script stopped short of the pram), the code change, and GitHub run 51305363225. On GitHub `godlee7` and `godlee8` passed. `moments-story` and `moments-choices` were still running at 10:48, so their results and pictures are **not** part of this verdict.

Pictures are in `/private/tmp/claude-502/s/962014160763/scratchpad/audit10/`: `r10` is the early walk into the tower, `r10b` the pram and lamp room. `a.jpg`, `b.jpg` and `c.jpg` are sheets of them.

## M1, checked again: fixed

| Check | What happened |
|---|---|
| Walk into the tower before the fight | Nobody is there but Lee and Charlee. The corner still says "The Armada! Get to Lochlann's pram." `r10/002`, `003` |
| Close and reopen the game in there | Same empty room, same words. `r10/004`, `005` |
| Walk out again | He comes out at the tower door. The pram and both troopers are still there. `r10/006` |
| Go to the pram and read on | The scene starts. After the fight the corner goes blank, with no empty box and no needle. `r10b/011`, `012` |
| The lamp room | Nan, Daddy, Jude, Orla and the pram are there from the first line. Kade and Skarra come up by the bookshelf on their line. `r10b/013`, `016` |
| The choice | "Go with Kade" or "Refuse", with nothing in the corner to answer it for him. `r10b/021` |
| Refuse | Skarra and Charlee go, then Kade. The family stay. `r10b/045` to `049` |
| Close the game at the choice | He is back outside the tower before the fight, told to get to the pram, and the scene plays again properly. `r10b/022` to `044` |
| Close the game after the scene | He is on the grey cliff, told "Set off east (the cliff path, east edge)." `r10b/076` to `078` |

No page errors in either run.

## MINOR

Round 9's minor 1 (the corner answering the big question) is **fixed** by the same change. Its minors 2 to 14 stand as written in `polish-moments-round-9.md`. Two were seen again:

- **2. The grey lighthouse isn't grey inside.** The lamp room keeps its colours until the fade to night (`r10b/049`).
- **14. Straight upright bands on the lamp room walls.** `r10b/021`.

No new faults found.

## Good, and must not be lost

Round 9's list stands. The choice itself is better with the corner empty: the whole family, Kade and Skarra are in one picture, and the question is Lee's to answer.

## Not checked

- "Go with Kade" at this commit. The change doesn't touch that branch, and round 9 saw it working. `moments-story` plays it: look at that job when it ends.
- The pram fight itself. It was won automatically, so losing it was not tried here.
- The army battle and picnic leading into this moment. I started at stage `g72`.
- The game's menu opened while the corner is blank.
- Sound, a real pad, an Xbox and a real television.
- Everything else listed as not checked in round 9.
