# Handover: Sunmarch as a full city

Branch `cloud/sunmarch`. Content and art are in `tools/godlee/city_sunmarch.py`; the kit's notes are at the top of `tools/godlee/cities.py`.

## Done
- Four districts, ringed round the old square and the garden: Grand Bazaar (`gl-sm-bazaar`), Lanes of the Wind Towers (`gl-sm-lanes`), Observatory Quarter (`gl-sm-stars`), Caravan Gate (`gl-sm-gate`).
- Written and wired: 55 buildings with doors, 25 rooms, 75 people and animals, 28 finds, 5 quests, 2 recruits (Pouri, Darya), 2 hats, a shadow-stone puzzle, new shops and items.
- `part1.py`'s own checks pass. Before the last merge of mac/godlee, tsc passed and so did every unit test except "is painted" (see below). tsc passed again after that merge; vitest has not been run since.
- Painted in their final form: bazaar, lanes, stars. Only an earlier version of each was looked at; look at these again.
- mac/godlee is merged. The workflow on this branch runs only the `city` test, with `CITY: sunmarch`, and writes an empty voice index before the build.

## Half done
- NOT painted: `gl-sm-gate` and all 25 `gl-in-sunmarch-*` rooms. The "is painted" unit test fails until they are, and the workflow stops there, so the first run on this branch will be red.
- The new gates are not yet painted onto the old square and the garden (the `JOIN` list). They work, but can't be seen.
- `tests/e2e/city-sunmarch.mjs` (all four districts, all five quests) is written but has NEVER been run. Expect to fix it.

## Next
1. Bring in `tools/godlee/props/` from `cloud/towns-base`; the bazaar's stalls and the harvested textures need it (or set `GODLEE_PROPS`).
2. `python3 tools/godlee/part1.py`, then `python tools/godlee/cities.py people sunmarch` (mac/godlee repainted some of the figures Sunmarch's people are made from).
3. `python tools/godlee/collage.py gl-sm-gate <every gl-in-sunmarch-* map>`, then `python tools/godlee/cities.py join sunmarch`.
4. Look at every picture, rooms included: the rooms' rugs, copper and camels (`ROOMART`) have never been seen in place.
5. Push, read the run, look at the screenshots (`gh run download <run id> -n shots-city`), fix, repeat.

## Traps
- Run `cities.py join` once per finished painting. It keeps the untouched original in `~/code/god-lee-private/art/city-backup`, which a fresh cloud machine won't have: if that folder is lost after a join, take the originals of `painted/sunmarch` and `painted/garden` from mac/godlee.
- Don't repaint `gl-sunmarch` or `gl-garden` with collage.py: that loses the dunes surround.py painted.
- `collage.py` and `cities.py people` both rewrite `public-godlee/painted/index.json`; never run them at the same time.
- Merge conflicts in the two `index.json` files and `rig.json` need a key-by-key merge, not one side.
- Restore the workflow's full test list and drop `CITY: sunmarch` before this goes back to mac/godlee.

## Changes to the shared kit
- `cityart.py`: `own()` lets a city file bring its own drawings through `art(A)`; `edge="dunes"` paints rock that joins the map's edge as desert.
- `tests/unit/cities.test.ts`: the "is as big and as full" check also covers Sunmarch.
