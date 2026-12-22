# Polish brief (22 December 2026)

For the agents polishing the parts of God Lee that no city, town, adventure, critter or story session owns. Read
`docs/overnight-brief.md` first: its rules on privacy, people, family, jokes, British English and commits all apply here.

The test for everything: Lee, a boy, on Christmas Day, on a sofa, with an Xbox pad, three metres from a 1920 x 1080 television, with
nobody beside him who knows the game. He should always know what to do, enjoy doing it, and never lose anything he has earned.

## How each agent works
1. **Look before changing anything.** Play your area as it is, take pictures, and write down what is wrong, worst first.
2. **Fix the worst first.** Polish what is there. No new systems, and no rewrites of things that already work.
3. **Get audited by somebody else.** Start a fresh `godlee-polish-auditor` for each round (Agent tool), giving it your area and
   commit and none of your opinions. If you can't start one, finish your round and say so in your report. Fix what it finds and
   repeat with a new one until it says PASS. Save each report as `docs/audits/polish-<area>-round-N.md`.
4. **Report** what changed, what a player will notice, the last verdict, what was not checked, and the commit.

## Areas and files
| Area (branch) | Yours to change |
|---|---|
| Menus and the first hour (`cloud/polish-menus`) | `src/ui/gameMenu.ts`, `titleScene.ts`, `shopPanel.ts`, `scroll.ts`, `dialogueBox.ts`, `joinCard.ts`, `src/guide`, `src/gear`, `tools/godlee/tutorials.py`, styles |
| Sound (`cloud/polish-sound`) | `src/audio`, `docs/godlee-score.md`, and where sounds are triggered |
| Army battles and regions (`cloud/polish-army`) | `src/army`, `src/command`, `src/edition/kingdom.ts`, `src/ui/mapFog.ts`, `src/battle/duel*.ts`, `tools/army` |
| Xbox: speed, saving, pad (`cloud/polish-xbox`) | `src/core`, `src/main.ts` |
| Opening, ending and minigames (`cloud/polish-moments`) | `src/cutscene`, `src/three`, `src/edition/minis.ts`, `minigames.ts`, `src/ui/miniScenes.ts`, `derbyScene.ts`, `islandScene.ts` |
| Look of the older places (`cloud/polish-look`) | paintings and map sources of places nobody is rebuilding tonight, and the check for white patches on every picture |

- `src/battle/rules.ts`, `battleScene.ts`, `src/kith` and the critter panels belong to the critter session. Don't edit them: put faults in
  your report.
- `exploreScene.ts`, `story.ts`, `map.ts`, `painted.ts` and `notesPanel.ts` are being changed on many branches. Make only small edits
  there, each in its own commit. The same goes for any file in another agent's row.
- `cloud/pack` is changing how pictures are loaded. Don't touch loading code.

## On this Mac
- Work in your own worktree, on your own branch, cut from `origin/mac/godlee`. Push only there. Merge `origin/mac/godlee` in now and then.
- Full builds with voices aren't needed. One test browser at a time on the whole Mac, through a lock: `until mkdir
  /tmp/godlee-browser.lock 2>/dev/null; do sleep 15; done`, and `rmdir` it straight after, even on failure. Keep turns under 15 minutes.
  Longer or repeated tests go to GitHub, which runs on every push to your branch and keeps pictures as `shots-<test>`.
- Never `pkill` by name. Stop only your own processes, by pid. Use your own port and your own scratch subfolder.
- Stop everything by 10:00 on 22 December, with your work pushed: Mathew presents at 11:00 on this Mac.
