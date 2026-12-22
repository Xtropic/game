# Handover: the ten story playthroughs (22 December 2026)

Goal: `tests/e2e/godlee.mjs` and `godlee2.mjs` to `godlee10.mjs` all pass on GitHub, twice in a row, so a player can get
from the first scene to THE END. Real faults in the game get fixed at the cause, with a unit test. Branch:
`cloud/playthroughs`, cut from `origin/mac/godlee` (b8d0b8b). Hard cut-off: 5pm on 24 December 2026.

## State when this was written

- All ten tests are rewritten on shared helpers, `tests/e2e/lib/godlee.mjs`. **None of the rewritten tests has a result
  yet.** Their first run is https://github.com/Xtropic/game/actions/runs/50937968372 (build, types and unit tests passed;
  the ten browser jobs were still running). Read that first.
- No game code has been changed. No fault in the game has been confirmed. That is not proof there are none.
- The commit that adds this file says `[skip ci]`, because a push cancels the run in progress on the same branch.

## What was wrong (old run 50935851962)

Likely cause, from the logs and the code, not yet proved by a passing run: the tests were too quick for a slow machine,
more than out of date.

- `walk()` held a key for 200 to 400 ms. GitHub draws few frames a second, and after arriving somewhere the game ignores
  movement until it has seen a frame with no keys held (`settle` in `src/world/exploreScene.ts`), so Lee often never moved.
- Two quick presses of one key within a frame count as one (`Input.queued` is a set), so menus and answers went wrong.
- Some new content really did step in: the pillow fight (Part 1), naming the first critter (Part 2), Nan's ledger lesson
  and Snooze's drill (Part 3).
- Every test also failed on a 404 the browser didn't name. The new helpers print the missing file's path.

| Test | Old run stopped at | Test or game? | Next |
|---|---|---|---|
| godlee | After Orla's talk: the pillow fight was up and the test tried to walk | Test out of date | Now fights `gl-tut-pillow`; check the run |
| godlee2 | Race with Kade (g24), just after choosing the critter | Probably the test: the new naming question, or a missed key | Now answers the naming question; check |
| godlee3 | Map room (g33): never got into the lamp room | Probably the test: short walk | Now also plays the ledger lesson, the drill and Foreman Bodge |
| godlee4 | Floating house in Tidewhistle (g41): no choice came up | Probably the test: short walk | Check |
| godlee5 | The vent fight (g54) never started | Probably the test: short walk | Check |
| godlee6 | Lighthouse to Sunmarch (g60): the walk did nothing | Probably the test: short walk | Now also talks to Chief Grimma |
| godlee7 | Played to the end; failed only on the 404s | Unknown file missing | Now also talks to Caravan Boss Farrokh; find the 404 |
| godlee8 | Played to the end; failed only on the 404s | Unknown file missing | Find the 404 |
| godlee9 | Gloam to the Hall of Doors (g90): the walk did nothing | Probably the test: short walk | Check |
| godlee10 | Top of the Spire (g103): the Umbrax fight never started | Probably the test: short walk | Now also checks the end card and carrying on after it |

In the same old run, `lighthouse` failed only on a 404, and `tutorials` failed on Snooze's drill (no pause prompt after
the order); that looks like the same slow-machine cause but was not looked into.

## What's next

1. Read the run: `gh run view 50937968372 -R Xtropic/game`, then for a failed job
   `gh api --allow-escape-sequences repos/Xtropic/game/actions/jobs/<job id>/logs`, and pictures with
   `gh run download 50937968372 -R Xtropic/game -n shots-<test>`.
2. For each failure decide: test or game. A failed "Lee can't walk from A to B" may be a real blocker for a child; it may
   also be a tile the old test used that was never standable. Check the map before changing either.
3. Before finishing, put the full list back in `.github/workflows/godlee.yml` (`usual`). It is trimmed to the ten. The
   original: kingdom, travel, tutorials, lighthouse, league, critters, city, adventure, godlee, godlee2 to godlee10.
4. Get two full passes in a row, then report each of the ten, every real fault, the final run's link and what was skipped.

## How the helpers work

- `go(x, y, facing)` walks into something and reads what follows; `talk(x, y, facing)` presses Enter on whoever is there.
  Both fail with a picture if nothing happens.
- `put()` moves Lee straight to a tile to save time, after checking there is a way to walk there.
- `read()` stops at a choice, a fight or a free Lee, and plays the ledger and Party page lessons itself.
- `fight(id)` turns on auto battle and auto timing with their keys, and tries again up to six times if it loses, so the
  harder fights coming from another session shouldn't break it.
- `army(id)` goes through the opening and the war council with keys, then forces the win, as the old tests did.
- `LESSONS` marks lessons done for tests that start after Part 3.

## Skipped, and why

- Mrs Haddock's stall: off the story's path, and `tutorials.mjs` plays it.
- Fighting out the army battles on the field: the win is forced.
- Parts 2 to 10 each start from flags set to match the end of the part before, not from one continuous save.

## Limits that came with the job

- Don't edit `src/battle/rules.ts` or `src/battle/battleScene.ts` (another session has them); report faults there instead.
- The repo is public: no private files, family photos or voices, and leave `public-godlee/vo/index.json` as `{}`.
- Push only to `cloud/playthroughs`; no pull request.
- The family (Daddy, Orla, Granny, Grandad) never fight.
- Never loosen or delete a check just to get a pass.
