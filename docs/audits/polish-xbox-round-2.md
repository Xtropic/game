# Xbox: speed, saving, pad. Round 2, a narrow recheck of saving: FAIL, then PASS

By a fresh `godlee-polish-auditor`, 22 December 2026. Only round 1's three large faults, and trying hard to lose a save.
Shortened by the builder.

**On 11684e9c: FAIL, 3 majors.** Round 1's blocker and its stick fault were fixed. Still lost: (A) a third game, while the screen
said it was kept; (B) a newer game, saved over by an old tab; (C) every fight won in a long scene, such as the Grand Clash, if the
page closed before the scene ended.

**On d85cd9e6: PASS, 0 blockers, 0 majors, 4 minors.** The same steps lose nothing now. Lee never walks before a painting is drawn
and isn't left stuck. Minors: 1. The "no room" warning could name the game being loaded. 2. Opening the game in a second tab makes
the first start again, which costs the fight or scene in progress there. 3. The treat for a calmed critter could be missed for one
visit. 4. A game moved to slot 1 by itself isn't labelled.

Minors 1 and 3 were fixed afterwards and not audited; 2 and 4 are left.

**Not checked.** A real Xbox. Duels, army battles and minigames closed part-way (only ordinary fights are kept). Two tabs with
storage full. Story scenes with fights other than the Grand Clash.
