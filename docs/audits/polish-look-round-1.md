# Look of the older places, audit round 1 (22 December 2026)

**FAIL.** Look of the older places, commit 2950e685, branch `cloud/polish-look`, round 1.

There are no blockers and 10 majors. The interiors are close to done. The faults are mostly outdoors: painted doors that don't open, cut-out edges, one building drawn twice, and Greyford staying bright green when the story says it has gone grey.

**How I checked**
- I used your ready build in headless Chromium at 1920 x 1080. I placed Lee on each map by script with story flags set, then took pictures.
- I tested 17 of the 18 house doors with real arrow keys, going in and back out. All 17 work both ways. The 18th, the lighthouse tower, opened Nan's talk first because of my flags, so I did not get inside by that door.
- I also ran 23 short key-press walks into suspect spots.
- I logged no page errors, no missing pictures and no missing-painting warnings.
- I changed nothing in the repository, and the browser lock is free.

Every picture below is in this folder, called **A1**:
`/private/tmp/claude-502/s/962014160763/scratchpad/look/audit1/`

---

## MAJOR

**M1. The painted front door of Lee's own home does not open. The way in is through a blank wall.**
- **Repeat:** Puddlebrook, stage g3. Walk up the stepping stones to the arched door at tile 7,7 and hold Up for 1.5 seconds. Lee stops at 7,6. The real door is tile 5,5, under a window about 2.4 tiles to the left.
- **Pictures:** `A1/walk/puddle-frontdoor.jpg`, `A1/doors/puddlebrook-in-home-0.jpg`, `A1/comp/puddlebrook-grid.jpg`
- **Why it matters:** it is the first house in the game and it looks broken.
- **Smallest fix:** add door steps on the tiles under the painted door, and move the arrival tile to match.

**M2. Other doors aren't where the door is.** The door tile and the painted door, in tiles:

| Map | House | Door tile | Painted door | Note |
|---|---|---|---|---|
| Puddlebrook | Mrs Gully | 5,13 | none | Only windows on that wall. You walk through the wall to go in. |
| Puddlebrook | Bottom-left house | none | about 5.3 (tile 6,17) | Clear front door, no way in. |
| Greyford | All four houses | 5,4; 17,4; 5,12; 17,12 | about 1 tile right | Lee enters through a corner or plant pot. |
| Harbour | Fish market | 23,4 | about 25.1 | 1.6 tiles out. |
| Orchard | Cider barn | 22,3 | about 24 | At the painted door (23,4) Lee is stopped. |
| Mangroves | Reef hut | 27,9 | about 28.7 | At the painted door (28,10) Lee is stopped. |
| Lighthouse | Nan's cottage | 12,5 | about 13 | Lee is stopped at 13,7, behind a lamp post. |
| Frozen lake | Hut | none | about 28.5,4 | Door painted, no way in. |

- **Pictures:** `A1/dr1.jpg` (sheet), `A1/walk/orchard-house.jpg`, `A1/walk/mangrove-hut.jpg`, `A1/walk/lh-cottage.jpg`, and `A1/comp/<map>-grid.jpg` (yellow marks the door tile).
- **Smallest fix:** `tools/godlee/city_higglebridge.py:11` already holds a `DOOR` table of where the door sits in each house picture. Use it in `tools/godlee/oldplaces.py` for the `p.put(...)` calls at lines 110 (orchard) and 157 (harbour). For the older paintings (Puddlebrook, Greyford, lighthouse), move the door tile instead. For a house you can't enter, add a "locked" line or paint the door out.

**M3. Greyford has not gone grey.**
- **Repeat:** stage g32 with the story's own `light: "ash"`, which the `greyArrive` script sets. The objective reads "Greyford has gone grey. Find out why." The grass is green, the flowers yellow and the villagers' clothes red and blue.
- **Pictures:** `A1/walk/v-greyvillage-g32ash-6-6.jpg`, `A1/walk/v-greyvillage-g32ash-12-8.jpg`
- **Why it matters:** the picture contradicts the mystery he is told to solve.
- **Smallest fix:** desaturate the ground, houses and villagers while the stage is g32, and bring the colour back at `greyNeedle`. Gloam already has a grey ground to copy.

**M4. The cider barn is drawn twice, slightly offset.**
- **Where:** orchard, around tile 22,3. The stone base, plant pots and paving are all doubled.
- **Pictures:** `A1/views/orchard-a-20-7.jpg` (x 870-1620, y 0-180), close-up top left in `A1/crops.jpg`
- **Likely cause (not confirmed):** the barn is in both the ground painting and the fronts sheet, placed a few pixels apart.
- **Smallest fix:** paint it once.

**M5. Fish market signs are covered with beige ruled patches, with Japanese-looking writing showing round the edges.**
- **Pictures:** `A1/views/harbour-a-24-5.jpg` (about 785,320; 955,325; 1130,285), close-up in `A1/crops.jpg`
- **Why it matters:** these are stray symbols and obvious patches on a shop he visits early.
- **Smallest fix:** repaint the three signs as plain boards or a painted fish. The same picture is used in Higglebridge.

**M6. Pale cut-out edges round buildings.** This breaks the "no white patches or halos" decision.
- **Greyford:** all four houses and the well have a pale rim. It is still there in ash light.
- **Orchard barn:** the same rim.
- **Nan's cottage:** a light-blue sliver along the lower left.
- **Harbour:** flat dark-grey blocks under the front edges of Old Salt's hut, the net loft and the fish market.
- **Pictures:** `A1/crops.jpg`, `A1/views/greyvillage-g32-14-5.jpg`, `A1/views/lighthouse-g30-12-7.jpg` (720-890, 300-365), `A1/views/harbour-a-10-5.jpg`
- **Smallest fix:** trim 2-3 px off those cut-outs and soften the foot into the ground.

**M7. Two exits are hidden in solid trees.**
- **Puddlebrook 0,8**, to Brookside: no gap and no path.
- **Greyford 11-12,0**, to the orchard: the same. Greyford's painted path instead leads south to 12,14 and stops dead at trees.
- **Pictures:** `A1/walk/puddle-west-exit.jpg`, `A1/walk/grey-north.jpg`, `A1/walk/grey-south.jpg`
- **Checked how:** exits read from the map data. I walked near them, not through them.
- **Smallest fix:** paint a gap and a path or signpost at each exit, and end Greyford's south path at a gate or stones.

**M8. Black empty space round the final rooms.**
- **Keep and spire top:** Lee arrives with about the bottom third of the screen plain black.
- **Hall of Doors:** a black strip about 360 px wide down the left, and another along the bottom.
- **Pictures:** `A1/w5.jpg`, `A1/rooms/keep-g103.jpg`, `A1/rooms/doors-g110.jpg`, `A1/rooms/spiretop-g103n.jpg`
- **Why it matters:** this is the last boss, and the edge of the picture shows. Every other room fills the screen.
- **Smallest fix:** give these three the same painted surround as the house interiors.

**M9. The lighthouse buildings are the wrong size, and the lighthouse door is tiny.**
- The tower's green door is about 55 px high beside a 185 px Lee, and is cut off flat at the ground. At g30 he is told to go there.
- The buildings he puts up are doll's houses. The orange-roofed one at about 25,7 is roughly Lee's height, with a door at his knee. The kennel and hall are the Greyford house shrunk.
- **Pictures:** `A1/views/lighthouse-g30-12-7.jpg` (235,465), `A1/walk/lh-door.jpg`, `A1/walk/lh-tower.jpg`, `A1/walk/lh-kennel.jpg`
- **Why it matters:** this is his home, and the buildings are his reward.
- **Smallest fix:** repaint the foot of the tower with a Lee-sized door, scale up the building fronts where there is room, and give the kennel its own picture.

**M10. The Grey Wall looks crude, and its "crack" is a tower with a door.**
- The trees are straight sticks in stone wedges, with branch tips sliced off in a vertical line.
- Walking to the way through says "A hairline crack in the wall", but the picture is an ordinary stone tower with a doorway.
- **Pictures:** `A1/walk/greywall-door.jpg`, `A1/views/greywall-g85-12-6.jpg`, tree close-up in `A1/crops.jpg`
- **Smallest fix:** use the painted tree art without leaves, and paint a glowing crack in place of the tower.

---

## MINOR

**People and lighting**
1. Spire camp at night (g100) is very dark away from the fire. Friends he should talk to are hard to make out. `A1/walk/v-spirecamp-g100n-12-7.jpg`. I would treat this as a major if it looks as dark on the TV. Fix: a small light on each person.
2. Gloam's two townspeople (6,10 and 15,12) and the fountain (26,13) stay in full colour in the grey land. `A1/walk/v-gloam-g90ash-11-9.jpg`, `A1/walk/v-gloam-g90ash-28-11.jpg`
3. The Brass shop woman is cut off flat at the hem with no feet, in neon turquoise. The Blue Door man is neon green. The Seedhouse woman has a loose scrap by her foot. `A1/r3.jpg`, `A1/zoom1.jpg`
4. The Windtower man stands on top of a water bowl. `A1/rooms/in-windtower-a.jpg`
5. Harbour: Mr Pottle (7,15) is behind the lamp post at 7,16, which runs down his body. `A1/walk/v-harbour-a-15-14.jpg`. Move him one tile.

**Things Lee walks through, or can't**
6. Arena benches, lamps and flags are not solid. Lee walked straight through a bench. `A1/walk/arena-bench.jpg`. Camp flagpoles are not solid either. `oldplaces.py --check` lists more, including a skyreef storehouse at 19,6 and several houseplants.
7. Greyford 14,13 is painted as path but is an invisible wall. `A1/walk/grey-stones.jpg`
8. Orchard pond: Lee's feet stand on the water at 20,16. The pond is a near-square, with bushes growing in it and none of the ducks its text mentions. `A1/walk/orchard-pond.jpg`

**Drawing faults**
9. Net loft: a lantern floats in mid-air to the right of the roof. `A1/crops.jpg`
10. Blacksand: the lift basket is drawn over a lamp and boulder, with a loose red dot beside it. The path stops in grass at 14,5. `A1/crops.jpg`
11. Greyford's well has a tiny house and ladder on its rim. `A1/crops.jpg`
12. Skyreef: two identical mirrored huts side by side, which breaks "no two houses alike". The path at 16,10 ends at boulders. `A1/views/skyreef-g65-18-7.jpg`
13. Gloam: the four small houses are one picture, and too small beside the hall.
14. Icegorge and gloam: the gorge ends in a rounded edge above the bridge, and its rock looks like hanging fur. `A1/views/icegorge-a-16-7.jpg`, `A1/views/gloam-g90-22-8.jpg`
15. Spire camp is ringed by flat brick, though the text says grey plain and the Spire lie beyond.
16. Lighthouse: bits of path lead nowhere behind the cottage and tower. The boats, jetty and boulder look flatter than the painted ground.
17. The frozen lake's reindeer pen has no reindeer. The harbour rock pools (28,10) are only boulders. There is a square blue notch in the sand at harbour 29,10. `A1/walk/v-harbour-a-30-9.jpg`
18. Rooms: picture frames overlap the curtain rails in Lee's home and the cider barn. In the shed, rail ends stick up above the shelves. `A1/doors/puddlebrook-in-home-1.jpg`, `A1/doors/puddlebrook-shed-1.jpg`. Greyford's four rooms, and the three turf houses, are nearly the same room.
19. House name labels touch or sit under the message boxes at the top left: Gully's, the reef hut and the cider barn. `A1/dr1.jpg`

**Shared with the newer cities, so not counted here:** small pale squares drifting over maps, white rectangles on water, and soft smudges round building feet.

---

## Good, and must not be lost
- Puddlebrook's painted square, houses, sea wall and orange tree, and its lantern-light evenings.
- The lighthouse visibly growing with buildings, washing line, bunting and visitors, and the ground becoming solid to match.
- The interiors: warm, clear, full-screen, with their own walls and windows by region. The bell hall and lamp room are the best.
- The mangroves, the frozen lake, the ship's deck, skyreef's cloud sea, the sunken library, and the east road turning from summer to snow.
- No white halos on the people on dark sheets.

## What I did not check
- **Xbox, television and sound:** a Mac browser is not an Xbox. I can't judge brightness or reading distance on his TV, and I can't hear.
- **Pad:** I used keyboard arrows only.
- **Natural play:** I set stages by script, so some flag mixes may differ slightly from a real save.
- **Lighthouse half-built:** I saw the early, armada and full states, not every step between.
- **Exits:** I did not walk through the two hidden ones in M7, or every map-to-map exit.
- **Doors by key press:** the newer-city interiors in this area (Cloudspire, Clanghammer, Tidewhistle, Frostmoor and Sunmarch rooms) were seen from inside only.
- **Critter pictures:** left to the other branch, as asked.
