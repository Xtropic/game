# Look of the older places, round 2 audit (commit ae1e4b65): FAIL

# Look of the older places, audit round 2 (22 December 2026)

**FAIL.** Code at ae1e4b65, using the ready build. No blockers, 7 majors.

Most of round 1 is properly fixed. What is left is Brookside (still painted by the old kit), one patch at the fish market, Greyford's rooms, and a few pictures that contradict the words on screen.

**How I checked**
- I ran the ready build in headless Chromium at 1920 x 1080, placing Lee by script with story flags set.
- With real arrow keys I walked 37 ways out and 20 house and room doors, in and back out. I also made 33 short walks into suspect spots.
- I finished every lighthouse building with Lee standing on or beside its spot.
- I looked at every map in the area, using GitHub's pictures from run 51140881185 (commit 18016a87) plus my own.
- I saw no page errors. The only messages were "Asset id painted/.../ground.webp was not found in the Cache" warnings when jumping quickly between maps. Every map still showed its picture.
- I changed nothing in the repository, and I hold no browser lock.

All pictures are in **A2** = `/private/tmp/claude-502/s/962014160763/scratchpad/look/audit2/`

---

## MAJOR

**M1. Brookside: a white patch on the mill.**
- **Where:** by the mill's left foot, about tile 16-17,5. There is a flat white wedge about 190 px long, and a white sliver under the left eave (16,2).
- **Pictures:** `A2/crops.jpg` (top middle and top right), `A2/views/brookside-a-12-7.jpg`, `A2/walk/mill-painted-1.jpg`
- **Why it matters:** it breaks "no white patches", on a map he reaches from his own street.
- **Fix:** Brookside is still painted by `tools/godlee/collage.py:44` and is not in `oldplaces.py`. Repaint it with the cleaned mill cut-out.

**M2. Three painted doors still don't open, and two of them matter a lot.**

| Map | House | Door tile | Painted door | Result |
|---|---|---|---|---|
| Brookside | Granny and Grandad's | 7,6 | about 8.6 | Lee stops at 8,7. The real way in is through a blank wall. |
| Brookside | Mill | 18,5 | about 20.3 | Lee stops at 20,6. The path leads to a wall with a small window. |
| Gloam | The grey keep, where he meets Umbrax | 30,10 | about 29.2 | Lee stops at 29,11. The real door is the corner between two arches. |

- **Pictures:** `A2/walk/gran-painted-1.jpg`, `A2/walk/mill-painted-1.jpg`, `A2/walk/gloam-keepdoor-1.jpg`
- **Checked how:** the keep was walked at g90, when its door is shut. At g95 I walked in from 30,12 and it opened, so the story isn't stuck.
- **Fix:** move the door tiles to 8,6 and 20,5 and to 29,10, with the arrival tiles to match.

**M3. Fish market: a dark grey square with half a brown wheel sits right below the door.**
- **Where:** harbour, about tile 25,4, roughly 100 x 45 px. It is on the step Lee uses. Round 1 reported this (its M6).
- **Pictures:** `A2/views/harbour-a-24-5.jpg` (about 1040,405), `A2/crops.jpg` (top left)
- **Fix:** erase that corner of `tools/godlee/props/puddlebrook/fishmarket.png`. `cityart.py:23` already lists patches for this picture. Higglebridge and Tidewhistle use it too, so check them.

**M4. Greyford's four rooms stay in full colour while the village is grey.**
- **Repeat:** stage g32 with light "ash", then go into any house. The woman wears bright red, with a red rug and coloured books.
- **What the game says there:** "Everything in here is grey: the curtains, the cups, the cat." and "The room is quiet and grey." (scripts `inGrey1` and `inGrey3`).
- **Pictures:** `A2/views/in-grey1-ash.jpg` to `in-grey4-ash.jpg`
- **Fix:** `src/world/grey.ts` only knows `gl-greyvillage` and `gl-gloam`. Add `gl-in-grey1` to `4`, land and people.

**M5. Eastern road: the "old mound" is a wooden box of potatoes.**
- **Repeat:** stage g82, "Follow the trail east. Something is buried by the old mound." At 30,4 there is a vegetable crate in the snow, with no mound and no huge pine. The story then says Charlee digs in it and finds a door into a pine root. It is also the way back into Underroot.
- **Picture:** `A2/views/eastroad-g82-28-7.jpg`
- **Not a trap:** walking past at 29-31,5 sets the scene off anyway.
- **Fix:** paint an earth mound under a big pine at 30,4 (`maps.py:381` puts a crate there).

**M6. The two biggest night scenes are the darkest in the game.**
- **Second Lantern Night (g108):** the objective says "Every lantern is lit!" but the lanterns give almost no light. The crowd, Jude, the pram and Orla are dim shapes.
- **Spire top (g103):** Umbrax, the great lamp and the pillar flames can hardly be seen.
- **Measured brightness, out of 255:** spire top 32, Lantern Night 52, spire camp 78.
- **Pictures:** `A2/views/st-puddlebrook-ln2lit-16-13.jpg`, `A2/views/st-puddlebrook-g108d-16-12.jpg`, `A2/views/st-puddlebrook-g108d-13-16.jpg` (Orla), `A2/views/spiretop-g103n-7-6.jpg`
- **Fix:** use the same `lights=[...]` that fixed the spire camp (`maps.py`). Put warm lights along the lantern strings, on Bertram, Orla and the stalls, and at the spire's lamp, braziers and pillars.
- This is my judgement from a Mac screen. Please check it on the real TV.

**M7. The lighthouse buildings he earns are still doll's houses (rest of round 1's M9).**
- The hall's door is about 115 px high beside a 182 px Lee. Doors on the older houses are about his height.
- The kennel is still a three-storey Greyford house with nothing about dogs.
- The painted doors on the kennel, hall, workshop and dock do nothing and say nothing.
- **Pictures:** `A2/views/build-hall-1.jpg`, `A2/views/bl2-kennel-6.jpg`, `A2/views/lighthouse-full-10-11.jpg`, `A2/walk/lh-kennelA-1.jpg`
- **Fix:** scale them up where there is room, give the kennel its own picture, and add one friendly line at each door.

---

## MINOR

**Words and pictures that disagree**
1. Gloam: pressing A on a lamp post is described as "A needle spire, humming". The small houses, which have doors, windows and flower pots, are "A smooth grey slab. No windows. No doors." `A2/views/gloam-g90ash-12-11.jpg`
2. Lamp room 10,2: the "stone basin of clear water" with a tiny island is a wooden barrel. `A2/views/lamproom-a-6-6.jpg`
3. Spring cave 5-8,1: the "red glow far below" is pale blue pools.
4. Hall of Doors: the "empty cage" is a crate of books.
5. Harbour 33,8: "A rope across the path, and a sign", but there is no rope, sign or path. That is the way to the Gurgles, so a painted path would help. `A2/exits/harbour-31-8-1.jpg`
6. Greyford: the story talks of a needle at the well, but only the well is drawn. It still has a tiny house on its rim.
7. Frozen lake: the reindeer pen still has no reindeer.

**Doors**
8. Skyreef rope hut: the red door is at 14.6 and the tile is 15. Lee walking straight at it stops at 14,7. `A2/walk/skyreef-reddoor-1.jpg`
9. Puddlebrook bakery: the same half-tile miss at 19,6.
10. Puddlebrook house at 5,17: a "Locked" line was added, but walls and cliff surround the door, so Lee can never reach it to read the line.

**Drawing**
11. Brookside is painted by a different hand: flat overlapping blob trees, blurred paths, rubble lying across fences, side fences like ladders, plain crates. `A2/views/brookside-a-23-15.jpg`, `A2/views/brookside-a-12-15.jpg`
12. Harbour and Underroot: the pool has a white "M" zigzag in it, like an icon. `A2/views/harbour-a-24-10.jpg`
13. Nan's cottage: a brown plank hangs in the air off the right eave, and a dark green wedge sits at its lower left. `A2/crops.jpg`, `A2/exits/lh-door-mid-1.jpg`
14. Lighthouse 18-19,16: a stray thin green rectangle outline on the cliff edge. `A2/crops.jpg`
15. At the new close view the lighthouse ground is noticeably soft beside the sharp people. `A2/views/lighthouse-g30-10-11.jpg`
16. Picture frames still overlap the curtain rails in the lamp room and all four Greyford rooms.
17. Sunken library: a black strip about 130 px high at the bottom by the way out, and no rope or door drawn there. `A2/exits/sunken-13-10-1.jpg`
18. Spire camp is still ringed with brick, though the text says "the grey plain and the Spire" lie beyond.
19. Paths still end at nothing: skyreef 16,10; blacksand 14,5; orchard 15,3 and 2,10; Greyford 12,14.
20. The gorge at icegorge and gloam still ends in a rounded slab above the bridge. The four small Gloam houses are still one picture.

**Solid things**
21. The camp flags aren't solid (Lee walked 5,7 to 5,1), and their shadows sit a tile to the right of the poles. The lighthouse watchtower's legs aren't solid.
22. Orchard pond: Lee's feet still touch the water at 20,16, though there is a bank of reeds now.

**People**
23. The brass shop woman still has no feet. She and the Blue Door man are still neon. `A2/figs.jpg`
24. Mrs Crumb's exact figure is also Deki the weaver, Granny Sigrun, a turf-house neighbour and three Greyford villagers. Lantern Night shows it four times on one screen with her there too. Mr Pottle's figure is also repeated.
25. Lantern Night: Bertram, whom Lee must find, stands half hidden behind the well roof.

---

## Round 1 findings

| Round 1 | Now |
|---|---|
| M1 Front door of home | **Fixed**, walked in and out |
| M2 Other doors | **Fixed** for Mrs Gully, Greyford (4), fish market, cider barn, reef hut and Nan's cottage (gives its line). The lake hut now has a line for when Lee presses A; I read it in the data but did not press it. New ones in M2 above. |
| M3 Greyford grey | **Outdoors fixed**, rooms not (M4 above) |
| M4 Barn drawn twice | **Fixed** |
| M5 Fish market signs | **Fixed**, now painted fish |
| M6 Pale edges | **Mostly fixed**; the fish market block remains (M3 above) |
| M7 Hidden exits | **Fixed**, both walked through |
| M8 Black round Umbrax's rooms | **Fixed**, dark masonry now |
| M9 Lighthouse sizes | **Tower door fixed**, buildings not (M7 above) |
| M10 Grey Wall | **Fixed**, a real glowing crack and proper bare trees |

**The two things you asked me to check**
- **Greyford's colour works.** Ground, houses and villagers are grey in ash light at g31, g32 and g33. Lee and Charlee keep their colour. When the light turns to day the colour seeps back over about five seconds, which looks lovely. Hetty stays grey until her own story is done. See `A2/v1.jpg` and `A2/views/seep-0.jpg` to `seep-3.jpg`. I started the needle scene by key press but did not fight the battle; I set the light by script.
- **Lee stays at the lighthouse** when the kennel, hall, tower, workshop, dock and garden are finished. Standing on the kennel or hall spot, he steps out to the front and can walk away.

---

## Good, and must not be lost
- Greyford's colour coming back.
- The spire camp: a warm pool of light on each friend, and the giant omelette.
- The Grey Wall's crack, the orchard with its ducks and beehives, and the mangroves.
- Clear ways out of Puddlebrook, Greyford and the orchard.
- The interiors, the bell hall and the sunken library.
- No white halos on any of the people in this area.
- All 37 ways out responded correctly: each led to the right place or gave a sensible line. All 20 doors I walked worked both ways.

## What I did not check
- **Xbox, TV and sound:** a Mac browser is not an Xbox. I can't judge brightness on his TV, and I can't hear.
- **Pad:** arrow keys and Enter only.
- **Natural play:** stages were set by script, and I did not play from save to save.
- **Fights and scenes:** I did not play the battles or full scenes on these maps.
- **Frozen lake hut:** I did not press A on it.
- **Rooms outside this area:** newer-city interiors were not judged.
- **Later commits:** 34b7e62a changes only a test, so I did not run it. In run 51149367300 at ae1e4b65 the "districts" test failed; that commit is meant to answer it.
