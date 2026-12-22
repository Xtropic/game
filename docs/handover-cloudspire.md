# Handover: Cloudspire, the first city (22 December 2026)

Branch `cloud/cloudspire`. How to add a place is at the top of `tools/godlee/cities.py`; Cloudspire's own content is `tools/godlee/city_cloudspire.py`.

## Done
- Four districts of 48 x 34 tiles, drawn, painted and joined to the old square (new stair off the high street, and the sky-boat pier), the Terraces and the Kite Meadow. 60 buildings, 18 furnished rooms, 58 people, 26 finds, 6 quests, 3 hats, 2 recruits (Tsering and Dema), 4 shops, 4 notice boards, 3 wild critter spots.
- `tests/unit/cities.test.ts` passes for every place the kit builds: everything can be walked to, doors lead back, every find pays, every quest can be played to its end before and after the council. The whole suite passes (400), and `tsc` is clean.
- A browser walk with real key presses passed at 23:59 on 21 December: all four districts and home, five houses, two quests, the wheels puzzle.

## Left
1. **Play the final build.** The passing walk was on a build from before the rooms were furnished, the townsfolk moved to one sheet and the monastery garden was filled in. Since then only the start has been walked (into the market, in and out of the tea house). Run:
   `npx vite build --mode godlee --outDir /tmp/dist && DIST=/tmp/dist FULL=1 node tests/e2e/city.mjs`
   `FULL=1` has never finished: Lee got stuck part-way round the market. The likely cause (not proven) is Lee stopping a few pixels off a tile and catching on somebody; `walk()` in `city.mjs` now taps him back to the middle first, and that fix is untested.
2. **Two doors in the Weavers' Quarter are blocked** by lane walls, and the kit put a crate in each: the thread tower at 17,8 and the wool store at 10,15. In `weavers()`, change the lane walls `(17, 9)` to `(19, 9)` and `(10, 16)` to `(11, 16)`, run `part1.py`, then repaint `gl-cs-weavers`. Do both together: a moved wall without the repaint is an invisible wall. A check in `District.write` that every entry in `doors` is still a door tile would have caught it.
3. **Look at each district at TV size.** Only the market's gate and the old square's new stair have been looked at in the game at 1920 x 1080. The walk writes the rest to `test-results/city-*.jpg`. The whole-map paintings have all been looked at.
4. Two recruits are existing paintings in new clothes (Tsering from Shirin, Dema from Moss), and so are the townsfolk. New paintings were not made: the local painter was busy all evening.

## Traps
- **File count.** The build has 477 files without source maps, before the 8 voice files. The page is thought to hold 512. A city adds about 30 (two a district, one a room, one for its people, two a recruit), so two more cities and four towns will not fit unless something is packed. Putting rooms on one picture was tried and dropped: it is too big for an Xbox.
- `part1.py` rewrites the maps, story, shops, items and `city_art/*.json`. After merging branches, take either side of those files and run it again. `public-godlee/painted/index.json` is the one to merge by hand.
- `cities.py people cloudspire` reads the yak from `~/code/god-lee/public-godlee/painted/people/norbu.webp`. In the cloud, change that path in `FOLK` to the repo's own copy once it has one. Everything is already painted, so this only matters if the townsfolk are dressed again.
- `cities.py join cloudspire` works from an untouched copy of the old square's painting in `~/code/god-lee-private/art/city-backup`. In a cloud checkout there is no copy, so it would paint over the already joined picture. Don't run it there.
- City maps are painted at 72 pixels a tile with buildings on their own sheet at 96. `PaintedPlace.destroy` unloads both when Lee leaves, to spare the Xbox's memory; this has not been tried on a real Xbox.
