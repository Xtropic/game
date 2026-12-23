# Final overnight audit, part 3 of 3: the game's systems and first hour

**Verdict: SHIP.** The last look by a fresh auditor was a PASS with four small points, all safe to leave. No blockers were found at any stage.

The systems-only version is **`48cf4957`** on `claude/kind-volta-dtjl93`. It starts from `mac/godlee` at `66a03337` and includes `20f9efe3` (the
narrator's voice). The brief asked for `cloud/final-systems`; this session may only push to the branch it was given, so the work is there instead.
Anything after this report on that branch is the join rehearsal, not systems work.

## How it was checked

Six audits, each by somebody who built none of it, on the packed build with a faked Xbox pad, mostly at 1920x1080:

| Audit | Verdict | Then |
|---|---|---|
| First hour, every menu page, saving, after the story | FAIL: 1 Major | fixed |
| Critters: finding, raising, breeding, League | NO-SHIP: 6 Majors | fixed |
| Fights, army battles, regions, headquarters, shops | SHIP: 2 Majors | fixed |
| Critters again | ROUND PASS, 4 Minors | two mended |
| Systems and first hour again | SHIP, 2 older Majors | fixed |
| The last fixes, and the first 20 minutes from a new game | PASS, 4 Minors | left |

Type check clean; all unit tests pass in both modes. On GitHub, all 56 jobs passed on `48cf4957`: the build,
every browser test, and the whole story played from start to end. (The map walk runs only on `mac/godlee`, so it was skipped here.)

## Fixed

**Lost progress and lost things**
- A region Lee had won could be lost without a word, because the day's news was cut to two lines. Every loss, march and finished building is now named.
- A critter kind that went off to the meadows after breeding vanished from the Critter Book. It is remembered now.
- The breeding warning, once seen, stayed agreed to: a later single press could send two critters away. It is asked afresh each time.
- The Equip page could take Lee's own critter without saying so. It only offers critters nobody has.
- A critter whose friend was resting at home was in neither the kennel nor the fight. It is back in the kennel.
- Closing the game while naming a critter lost the chance to name it; closing it during a League contest lost the entry fee. Neither is lost now.

**Unfair or unclear**
- The first trick the game teaches (Squirt, then Zap) did nothing until much later in the story. It works from the first fight.
- "Gentler fights (Story)", offered after two losses, could make foes tougher than on Normal when Lee was alone or had only his critter. It never can now:
  a new test checks every fight.
- Only one friend could ever be chosen to guard a region by pressing A. Everybody at home is offered.
- Two Frostmoor favours (Solongo, Old Saran) were far harder than anything near them, with no way to run. They match the land around them.
- With a pad, ordinary words were swapped for button names ("Welcome, point with the right stick and press A on beetle!"). Only instructions are swapped.
- Jobs that do nothing until their building is up say so. Shops refuse a second gadget part, charm or outfit.

**Hard to see on a TV**
- The last two critter drills were never drawn on the Training page. Drill screens now use TV-sized words, clear of the edges, and name the pad's buttons.
  B leaves a drill before it starts, with nothing used up.
- The "Wounded: sleep in a bed" note was drawn under its own backing. Long ledger lists show an arrow when there is more.

## Changed spoken lines

**None.** `data/godlee/story.json` was not changed, so no recording is lost. Words changed on screen only: the scouts fight's opening hint (a sentence about
move groups, which don't exist yet, is gone), Foal song's note, and a few menu and ledger notes.

The save format is unchanged. A few small new flags are kept in saves (naming, the contest fee); old saves open as before.

## Left, on purpose

- Closing the game on the "Victory" screen before pressing A, or in the talk just after an army battle, means playing that battle again.
- After the story, with dozens of friends at home, going round them all to choose a guard takes a great many presses.
- On the guard row the bottom hint says Left and Right change page; there they change the guard.
- B during a drill still uses up that day's training. The day's news doesn't list every bit of income.
- B does nothing on a talking choice; Lee moves to "Not yet" instead.
- The lighthouse raid is the hardest main fight for its place. The automatic timing help after two losses gets a struggling child through.
- On Hard, a child with poor timing will lose the first fights more often than not until that help arrives.
- The last boss barely hurts Lee, which may be meant.

## Not checked

- A real Xbox, a real television, sound, voices or true speed.
- Late stages were mostly set up directly, not reached by playing to them.
- League rings two to five; winning an army battle by hand on every field; every Guide topic on screen.
