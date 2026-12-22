# City kit: changes made while finishing Clanghammer (22 December 2026)

For the session that owns the kit (Cloudspire). Each is on `cloud/clanghammer` in a commit starting `CITY KIT:`.

## Faults fixed that affected every city
- **Quest reminders** (`cities.py`, `C.quest`): a giver always repeated the first step's reminder. Now it's the step Lee is on. If the last step is
  with the giver, the quest ends there and then. `tests/unit/cities.test.ts` checks the reminders.
- **Asides** (`C.lines`): `"Hmm. *He tries it.* Worse!"` showed its asterisks. Now it's said, told, said.
- **Lifts, loaded saves** (`exploreScene.ts`, `painted.ts`): showing the same map twice running threw its painting away while it was loading again.
- **Cloud shadows** (`painted.ts`): never in rooms. Under the ground, give the district `sky=False`.

## Added, all optional
- `C.room(..., tables=["mug", "pie"])`: drawn tables and counters with things on them, in place of plain boxes (`cityart.ontop` lists the things).
- `C.dress(map, things, cover=...)`: dresses a map drawn in `maps.py` with a city's buildings and things. Safe to run again.
- `drop="cliff"` paints a real gorge with a river; `river=[(x, y), ...]` lays its bends.
- `WALK=<name>` plays `tests/e2e/city-<name>.mjs`, for a place with more than one walk. `clanghammer.mjs` and `clanghammer2.mjs` show how to run
  a city's walk on GitHub.

After merging: run `python3 tools/godlee/part1.py`. Only rooms given `tables` need repainting.

## Added after the first audit, all optional
- `flee=(x0, y0, x1, y1)` on a quest step: a person or thing that runs away from Lee and has to be caught (`Actor.flee`, `runAway` in `exploreScene.ts`). `chase(id)` in
  `tests/e2e/city.mjs` plays it.
- `play="crane"`, `lost=[...]` on a quest step: a game to win before the step is done.
- `m.swap(flag, x, y, w, before=, after=)` and `C.room(swaps=...)`: a picture that changes for good once Lee has done something. `m.block()` for the tiles it stands on.
- `m.sign(x, y, lines)`: a signpost. `C.toward(top, landing, ways)`: the goal needle works in the districts and leads back to the old town.
- `C.room(walls=("plaster", "e6d4a4"), floor="plank")`: plaster, wood, tile, stone, plate, glass or brick. With `tables=`, beds, bales and crates are drawn properly too.
- `made/rug:<colour>-1`, `-2`, `-3`: stripes, a round one, little squares.
- Buildings in `gloam/` ignore `roof=` (they're grey all over, so the colour stopped in a line across the windows). White and blue scraps are cleaned off `lighthouse/keeper_cottage` and `gloam/house`:
  repaint any map that uses them.
- **Still open, not ours:** `rc-fizz` and `rc-nasrin` are cut off above the feet in the paintings themselves.

## Added after the second audit
- The cold lines (after Lee marches on a land) now come before shops and quests, for everybody but the warm ones.
- `C.errand(...)`: lists a job given by somebody outside the city on the Favours page.
- `cityart.join(rims=True)` trims the white rims off an old town's houses; joined paving keeps its own stone size and has a natural edge. Cloudspire's top town may want it: put the original back first.
- `roof=` is ignored on `clanghammer/brickhouse`, `greyford/farmhouse` and `lighthouse/keeper_cottage` too. Repaint maps that use it on those.
- Odd corners get a drawn box, not a flat square.
- **Rc-fizz now has boots** (people and battle pictures). `rc-nasrin` is still cut off.
- `cityart.join(patch=[boxes], swaps=[...])`: covers pale scraps of an older painting with its own cobbles; pictures that appear on an old town once a flag is set.
- Keep `hue=` small (under about 30) on `clanghammer/brickhouse` and `millhouse`: a big turn catches only the redder bricks and leaves the house two colours.
