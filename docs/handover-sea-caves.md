# Handover: the Gurgles (sea caves) and the adventure kit

Branch `cloud/sea-caves`, 22 December 2026. Hard stop for the whole game: 5pm, 24 December. The brief is one big adventure
place per land (rules for all cloud sessions: `docs/overnight-brief.md`); this is the first, plus the kit the others are made from. **Unfinished: it has never been painted or played.**

## Done
- Game side, `src/world/adventure.ts` with hooks in `exploreScene.ts`, `map.ts`, `story.ts`, `painted.ts`, `atmosphere.ts`:
  tiles that change with flags (water, dark, lava, sand, gates, rafts), hop and boat rides, pushed blocks, lamps in the dark,
  a chasing flood, a goal line and needle per map, and a "button: name" prompt over anything Lee can use. It type-checks.
- Kit, `tools/godlee/adventures.py` (read the note at the top first), on top of `cities.py`. Painter and props, `advart.py`:
  the props were looked at on a sheet and are good; `campfire`, `stepstone` and `gateside` were added later and not looked at.
- Content, `tools/godlee/adv_gurgle.py`: six maps (54 screens in all, about 20 of them floor), story, hints, four fights,
  recruit (Professor Plunge), critter (Wick the lamp crab), two hats, charm, chase and ending. `part1.py` builds it.
- `tests/unit/adventures.test.ts`: tries every order of doing things. The fight and chase-speed tests passed.

## Half done
- **The "can never trap him" test has not passed.** It got as far as the Gullet and found a real bug (a find lying on the raft
  route, since moved). The next run was still going after two minutes when it was stopped, so whether the place can be finished
  is unknown. First make it faster: each situation cost roughly 40 ms, and the soap crate, the planks and the three tide levels
  multiply. Ideas: cache `scene()` by map, states and actors; add more `quiet` flags; test the crate map by itself.
- "Is painted" fails until the six maps are painted, so the GitHub build stops at the unit tests until then.
- `FOLK` in `adv_gurgle.py` points at paintings that **do not exist** (lampcrab, clonk, clonk2, pup, sealmum, bat, prof): the
  jobs never got a turn on the Mac. Prompts are in `god-lee-private/art/adventures/gurgle/gen.sh`, which only the Mac has.
  In the cloud, use `of=` an existing figure with a new hue, `src="public-godlee/battle/<file>.webp"`, or draw them in `advart.py`.
  Ideas: gl-reef-crab for the lamp crabs, glcrab under a drawn bell for Clonk, gl-tide-newt in pale grey for the seals,
  rc-clem with another hue for the Professor.
- Battles use the looks `gl-lampcrab` and `gg-clonk`: add both to `public-godlee/battle/index.json` with a picture.
- `cityart.people()` ignores `crop=` (wanted for the Professor's head sticking out of his hole): add it.
- `made/wreck` is used on the lake and is not drawn yet: `collage.py` will stop there.

## Next
1. Speed up and pass the unit test; fix what it finds. 2. Figures, the wreck, `cities.py people gurgle`.
3. Paint: `python3 tools/godlee/collage.py gl-gg-shore gl-gg-gullet gl-gg-lake gl-gg-grotto gl-gg-store gl-gg-clock` (numpy,
   scipy, Pillow; `QC=<folder>` for small pictures). Each ground under 1.5 MB. Look at every one.
4. Write `tests/e2e/adventure.mjs` (not started; copy the helpers in `city.mjs`): entrance to treasure with real key presses.
5. Put the full browser test list back in `.github/workflows/godlee.yml` when merging.

## Traps
- Rebuild with `python3 tools/godlee/part1.py`; never hand-edit `data/`. Generated files conflict on merge: rebuild them.
- Lee can go from stage g8 (flag `glStar`), not at night (g7). The way in is the harbour's east edge, (33, 8).
- The tide is the flag `gg.tide` (0 low, 1 half, 2 high), set to 2 the first time he reaches the shore.
- `below` is a new story condition ("less than"); an unset number counts as 0.
- `collage.py` changed for `cave`, `when` and `flat` pictures. Cloudspire was not repainted to check it is unchanged.
- The merge of mac/godlee also changed `gl-cs-heights.json` and the Cloudspire art list when rebuilt. I did not look into why.
- Not touched, on purpose: `src/battle/rules.ts` and `battleScene.ts` (the critter session's). Family never fight.
- The page may hold 512 files. `public-godlee` had 467 before the merge; each map adds two.
- Public repo: nothing from god-lee-private, no photos, no voices.
