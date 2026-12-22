# Handover: Clanghammer as a full city (22 December 2026)

Branch `cloud/clanghammer`. It holds mac/godlee, the city kit with Cloudspire (up to 84c8708), and Clanghammer.
Content: `tools/godlee/city_clanghammer.py` (districts, rooms, people, finds, quests, and its own drawings in `art()`).

## Done
- Written and passing the kit's own layout checks: 4 districts (`gl-ch-yards`, `gl-ch-market`, `gl-ch-terraces`, `gl-ch-old`), about 50 buildings
  (the kit's count of 54 includes the lift doors only if they are kit houses; recount before quoting), 20 furnished rooms, 64 people, 31 finds,
  3 hats, 4 wild critter spots, 3 shops, 5 quests, 2 recruits (Hob the crane driver, Wick the lamplighter), and the Old Bess handles puzzle.
- Joined to the top town (left and right tunnels at rows 14 and 15, a little stair at the bottom left) and to both ends of the Lower Works.
  A stone walk over the lock gate means the south bank can be reached; the foundry cap there (`lw-hat`) could not be reached before.
- Townsfolk dressed (`clanghammer-folk.webp`), top-town painting joined (`cities.py join`).
- Kit additions, all small: rock-town ground (`drop`, `rise`), `District.flat`, a city's own drawings (`art(A)`), `tint` for grey clothes,
  `slate` for roofs, the boiler letter `O`, steam off boiler tiles on `gl-ch-` maps (`src/world/atmosphere.ts`), and collage.py harvesting from the
  untouched original of a joined painting.
- `tests/unit/cities.test.ts` has a Clanghammer block. `tests/e2e/city-clanghammer.mjs` is the browser walk.

## Half done
- PAINTING. The four district pictures in the repo are the first pass. They were painted BEFORE the last fixes, so they are out of date:
  stray lamps in the cobbles, a gorge that looks like whirlpools, square edges on the lamplight, and a few people and props moved since.
- NOT painted at all: the 20 rooms (`gl-in-clanghammer-*`) and the changed `gl-lowerworks`. The unit test "is painted" fails until they are, so
  the GitHub build stops at vitest.
- NOT verified: the browser walk has never been run. No quest has been played in a browser. The new gorge code has never been looked at.
- The full unit run has not been repeated since the last merge and the room furniture. Before that, only the "is painted" checks failed.

## Next
1. Merge `cloud/towns-base` for the building artwork (`tools/godlee/props/`) and point `GODLEE_PROPS` there if the kit doesn't already.
2. Put back the original top-town painting for the harvest and the join (see Traps).
3. `python3 tools/godlee/part1.py`, then
   `python tools/godlee/collage.py gl-ch-terraces gl-ch-yards gl-ch-market gl-ch-old gl-lowerworks $(ls data/maps | grep gl-in-clanghammer | sed 's/.json//')`
   with `QC=<folder>` for small pictures. Look at every one. Check the gorge first (`cityart.under`, the `drop == "cliff"` part).
   Keep each ground picture under 1.5 MB (the first pass was 432 to 819 KB).
4. `npx tsc --noEmit`, `npx vitest run`, push, and read the `city` run and its screenshots. Fix what they show.
5. Report counts, sizes and the best screenshots.

## Traps
- `cityart.join` and collage.py's harvest use an untouched original at `~/code/god-lee-private/art/city-backup/gl-clanghammer.webp`, which is only
  on the Mac. Elsewhere, make it first: `git show 59ab5f7:public-godlee/painted/clanghammer/ground.webp > <that path>`. Without it a second join
  paints over the first, and lamps and signposts get into every cobbled street. Cloudspire's top town needs the same.
- In this file's quests, a person who gives one quest and helps in another must have their own quest defined first (Mr Crumble: pies before the
  hen), or their own "Help?" question hides the other quest's step.
- `spot_on` places story helpers on any cobble or bridge. The lock walk is `steps` so that nobody is put on it.
- Merging `painted/index.json` and `people/rig.json` needs a merge by key. Don't take one side.
- The workflow on this branch only plays `city` with `CITY: clanghammer`. Put the full list back before merging to mac/godlee.
- Nothing may hint at what comes later in the story, and Clanghammer stays optional: the story's own steps there are unchanged.
