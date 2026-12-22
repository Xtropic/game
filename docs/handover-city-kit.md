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
