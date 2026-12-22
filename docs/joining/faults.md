# Faults found when the parts were joined (cloud/all)

22 December 2026. Each heading is the branch that should put it right. "Mended here" means cloud/all already has the fix: take it from there.

## cloud/playthroughs
- `tests/e2e/godlee-whole.mjs` starts Part 3 with Lee still at the arena (g29), not at the lighthouse. Its commit 7f4cef4 should end this; the joined run will show it.
- "Esc didn't leave the Derby" fails on branches that don't have 4ff5a0f yet (cloud/sea-caves, cloud/adv-mine-ship): merge it.

## claude/brave-hypatia (Higglebridge, Tidewhistle)
- `tools/godlee/city_higglebridge.py`: a planter at (25,31) stood in the doorway of gl-hg-haggle (25,30). Taken out here; the painting still shows it and needs doing again.
- `city_higglebridge.py` line 5 and `townart.py` line 4 import numpy as they load, so `part1.py` can't run without it. Import it inside the functions that draw.
- `repaint()` in `townart.py` does the same job as Clanghammer's `dress()` in `cityart.py`.
- `tests/e2e/towns.mjs`: Lee catches on people in both towns ("never got to"). The walker is better here; check with the joined run.

## claude/sweet-tesla (Emberglen, Frostmoor)
- `tools/godlee/city_frostmoor.py`: the id `frostmoor-goat` is used twice (gl-fm-market 12,21 and gl-fm-ring 42,19). Give one another name.
- `gl-frostmoor` is changed by this branch and by cloud/adv-ice. Paint it only from the joined map.
- Its one-job-at-a-time words for g51 and g52 replace those from cloud/playthroughs (`part5.py`); the spring cave's needle from playthroughs is kept.

## cloud/clanghammer
- `C.errand("chcold", ..., "The lighthouse")`: no map has that name, it is "The old lighthouse". Mended here.
- Snooze now has two jobs to offer at g35: the Hurtlestone mine (`gathering.py`) and the cold Old Workings (`part3.py`). She gives the mine first. Is that the right order, on the same visit?

## cloud/cloudspire and cloud/sunmarch
- `cities.py`: Cloudspire's chase loop used the name `when`, which is now one of `quest()`'s arguments, so "The thief of hats" never started. Mended here.
- `city_sunmarch.py` line 866 reached inside the "land gone cold" wrapper, which is now put on at the very end. Mended here.
- Kite Meadow is painted by Cloudspire and by cloud/adv-mountain-forest: paint it only from the joined map.

## claude/keen-ride (Rainbow Kettle, House of a Thousand Mornings)
- `adventure-kettle` fails: in gl-uk-organ Lee stops at (26,9) and never reaches (29,6).
- `src/kith/compat.ts` had no critter that Parvaneh loves. Mended here (mistwing).
- The camera's `gaze` step and cloud/sea-caves' `look` step do the same thing. So do `tracks` here and `tunes` there. Agree on one of each.

## cloud/adv-mountain-forest (Humdrums, Muddlewood)
- `adv_humdrum.py` line 198 took the first thing a rope ladder says to be its question, but things now remember being looked at first. Mended here.

## cloud/adv-mine-ship (Hurtlestone Mine)
- `adv-hurtle` fails in gl-hs-glitter: the Weighmaster (`weighm`) isn't there when the test looks for it, with Lee at (13,14). The same on its own branch at 1708645.
- Its test pretends that loading a saved game puts the carts back. The game no longer does that (this branch's own change), so the test found a trap that isn't there. Mended here in `tests/unit/adventures.test.ts`.

## cloud/sea-caves (the Gurgles)
- `adventure-gurgle` fails on its own branch: 404 for `/vo/packs.json`. cloud/pack c44538f ends that; merge it.
- `src/world/adventure.ts` and the `ride` step now differ from cloud/adv-mine-ship's: `float` here, `jump` there. Both are wanted.

## cloud/story
- `gathering.py` said `mornings`, but the place is `morning`, so nobody sent Lee there and nobody remembered it afterwards. Mended here. `countess` has lines, but no place has been built.

## polish branches
- polish-xbox and critters each built a screen for typing a name, and polish-xbox and polish-menus each built a safe edge for a television. One of each is kept.
- `src/ui/quests.ts` must learn each new place's two letters. Missing were mm, mw, gw, fm; and uk was put in Frostmoor but is Emberglen's.

## Everybody: names used for two different people
Old Karma / Karma the juggler; Barnaby Nut / Barnaby Twig; Finn at the rift / Finn Reedy; Wilf / Old Wilf; Nettie / Nettie Plank; Dorji the herder / Dorji of the copper pots; Pip / Pip-Pip.
"Something enormous" is both Old Grumble (Glitterway) and Grumhot (Kettle).

## Everybody: money
Gifts of coins written into the story add up to about 8,400 (a little less in one game, where some are either/or), against 485 before the cities and adventures came. One of every single thing in all 28 God Lee shops costs about 2,900. Fights pay on top. So once two or three cities are done, money stops mattering. Either halve the gifts or give Lee something big to save for.
