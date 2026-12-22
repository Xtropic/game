# Xbox: speed, saving, pad. Round 1: FAIL (1 blocker, 2 majors)

By a fresh `godlee-polish-auditor`, 22 December 2026, on commit 15d84849. Headless Chromium at 1920 x 1080, an Xbox browser
name, a faked pad. Shortened from the auditor's report by the builder; nothing left out that was a fault.

**Blocker 1.** Loading "the game from before New Game" destroys the game being played (a 5-hour one was replaced by a 10-minute
one, spare copy included). The warning said only "Anything since your last save is lost". Slots 1-3 the same, by reading.
**Major 1.** A second New Game loses the shorter game while the screen says "Your old game is kept".
**Major 2.** The left stick held still at 0.55 to 0.64 for 2.5 seconds is taken for a worn one: Lee stops, then walks backwards
when it's let go. How likely with a real thumb: unknown.

**Minor.** 1. Words on the map 4% in from the edges, not 5%. 2. Words in fights about 30 px from the edges (`battleScene.ts`).
3. Menu sub-lines 18 to 20 px high against 24. 4. Blank screen while loading, about 6 seconds on a slow line. 5. A held during
loading carries past the title. 6. Settings have no second copy. 7. File backup and restore shown on an Xbox.

**Good.** Saves came back whole with localStorage wiped, with the store full, after reloads in a fight and in talk, and after the
graphics were lost for good. Pad asleep stops time while walking, in the menu and in a fight. Twelve Backs never left the page.

**Not checked.** The 20-minute sitting (Mac overloaded; stopped at 14). Pad asleep and saves in cut scenes, minigames, duels
and army battles. Real older save files. Power off at the wall. Anything on a real Xbox. Sound.

## What was done about it (the builder; not audited again)
Blocker 1, majors 1 and 2, and minors 1, 4, 5, 6 and 7 fixed, with checks in `tests/e2e/xbox.mjs` and `tests/unit/vault.test.ts`.
Minor 2 belongs to the critter session and minor 3 to the menus. The 22-minute sitting ran on GitHub and passed.
