# Handover: Sunmarch as a full city

Branch `cloud/sunmarch`. Content and art are in `tools/godlee/city_sunmarch.py`; the kit's notes are at the top of `tools/godlee/cities.py`.

Updated 22 December by the cloud session that finished it. Audits are in `docs/audits/sunmarch-round-NN.md`.

## How it is made now
- `city_sunmarch.py`: districts, people, finds, quests, houses. `sunmarch_rooms.py`: each room's wall, floor, shelves and furniture, and the well, qanat, ice house and pigeon tower of the old square and the garden.
- The old square and the garden (`oldtown()`) are painted by collage.py too, dunes and all, in the city's style. No tile of theirs has moved. There is no `join` step any more.
- To repaint: `python3 tools/godlee/part1.py`, `cities.py people sunmarch` (only if FOLK changed), `collage.py <map ids>`, then **always** `cities.py rooms sunmarch` last (it packs the 25 rooms onto four pictures; the page may hold only 512 files).
- `collage.py`, `cities.py people` and `cities.py rooms` all rewrite `painted/index.json`: never run two at once. If `index.json` or `rig.json` conflicts in a merge, merge key by key, or take one side and repaint.

## Changes to the shared kit
- `quest()`: a last step with the giver goes straight on to the thank-you (it used to hide behind "Just chat"); a reminder names the step Lee is really on (it always named the first).
- `cities.py rooms <id>`, and `piece` in `src/world/painted.ts`; `stair=` gives a district its own colour of steps; a place's own trees and boulders replace the plain ones.
- `cityart.py`: `own()` lets a city file bring its own drawings through `art(A)`; `edge="dunes"` paints rock that joins the map's edge as desert.
- `tests/e2e/city.mjs` holds the key until Lee has turned round. The workflow plays `city-<id>` for each city.
