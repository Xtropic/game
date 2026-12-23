# Look of the older places, audit round 3 (commit 70ca5486): FAIL

**FAIL: no blockers, 1 major, 22 minors.** It is very close. Six of round 2's seven majors are fixed. M7 (lighthouse buildings) is fixed too, apart from a repair patch round the workshop door (minor 2). The one major left was a minor in round 2, and I have raised it. The story's grey needle is still not drawn anywhere in Greyford.

**How I checked**
- **GitHub run 51200063862:** I looked at the photographs from `oldlook`, `lighthouse` and `everymap`. I did not open the `rooms` photographs; I used the `everymap` pictures of the same rooms.
- **Your ready build (dist3):** three short runs at 1920 x 1080 with real arrow keys. Stages were set by script.
    - 20 house and room doors. 19 opened and led back out. The lighthouse door gave its story line at that stage, and opened at a later one.
    - 37 ways out. Each led somewhere sensible or gave a line. At the Gloam keep I tried one tile beside the door, where Lee rightly stops; the door itself opened in a separate walk.
    - 38 short walks into suspect spots and behind buildings.
    - 8 lighthouse builds, with Lee standing on or near the spot in most of them.
- **Errors:** no page errors and no missing pictures. The console still shows "ground.webp was not found in the Cache" warnings when jumping between maps, but every map displayed.
- I changed nothing in the repository, and I hold no browser lock.

All pictures are under **A3** = `/private/tmp/claude-502/s/962014160763/scratchpad/look/audit3/`

---

## MAJOR

**M1. Greyford: the needle Lee is sent to break isn't there** (map gl-greyvillage, the well at about 11,7)
- **What the game says at stage g32:** "In the middle of the village, something stands in the well: a long grey needle, humming." After the fight Lee "puts both hands on the cold grey needle" and it "cracks right down the middle". Later: "The broken needle lies in two pieces in the well. Someone has already planted a flower in the bucket."
- **What the picture shows:** an ordinary well with a doll's house and ladder on its rim. There is no needle before, no broken needle after, and no flower. I checked the picture data too: this map has no needle picture for any stage.
- **Also missing:** the swing at 14,12, where Hetty sits "by the swing". It is only a solid tile with nothing painted on it.
- **Pictures:** `A3/views/greyvillage-g32ash-10-5.jpg`, `A3/views/greyvillage-g32ash-14-5.jpg`, `A3/sheets/c3.png` (well close up), `A3/sheets/g-greyvillage.jpg`
- **Why it matters:** the goal is "Greyford has gone grey. Find out why." The answer is the one thing he can't see. The village is now beautifully grey, so the well is the only gap in this scene. Round 2 rated the buried mound on the eastern road as major for the same reason.
- **Smallest fix:** `needle` already exists in `tools/godlee/oldart.py`, made for the Gloam this round. Stand it in the well until `glNeedle` is set, then show two pieces. Paint out the doll's house, and put a simple swing at 14,12.

---

## MINOR, most worth fixing first

**Lee's home and the big scenes**
1. **Second Lantern Night, after Bertram's lantern is lit** (Puddlebrook 16,13): Lee is bleached to pale gold and his face almost disappears, because several lights add up on him. Charlee does the same beside the camp fire (spire camp 12,7). Turn down the 6.5-tile light in `maps.py`. `A3/sheets/c1.png`, `A3/views/spirecamp-g100n-12-7.jpg`
2. **Lighthouse workshop:** the enlarged door sits in a paler rectangle that cuts the window above it in half. The cause is `bigdoor` in `headland.py`. `A3/sheets/c4.png` (bottom right), `A3/walk/shop-door-1.jpg`
3. **Visiting day (g70):** Daddy at 17,12 looks as if he is standing on top of the lamp post at 17,14. Move him one tile. `A3/sheets/c4.png` (top right)
4. **A thin rope or wire goes up from the chimney into empty air** on the workshop, Granny's cottage and the harbour net loft, which all use the `salthut` picture. At the lighthouse it runs up over the watchtower's ladder. `A3/walk/tower-in-1.jpg`, `A3/walk/gran-left-1.jpg`
5. **Lighthouse ground:** a flower bush at about 23,5 is cut off square with a dark edge. There is a stray dark vertical line right of Nan's cottage at about 15,3. `A3/sheets/c2.png`, `A3/views/lighthouse-full-10-5.jpg`
6. **Floating "SHOP" sign** over grass at the lighthouse (8,12). There is no person there, and it hangs nearly two tiles above its sparkle. `A3/sheets/c5.png` (bottom right)
7. **After the ending (g110):** Bertram at 26,7 is hidden from the knees down behind a roof, and he can be recruited there. `A3/views/puddlebrook-g110-22-6.jpg`

**People**
8. **Mill:** Mrs Dunn, who says "My husband says I'm fussy", is drawn as a young man in overalls (figure `riveter`). Swap in one of the women. `A3/sheets/c3.png`
9. **Gloam:** the grey girl at 15,12 now looks as if she is standing on the roof of the new, taller slab at 14,14. Move her two tiles. `A3/sheets/c5.png` (bottom left)
10. **Sunmarch rooms:** the brass shop woman still has no feet. She and the Blue Door man are still neon. `A3/sheets/e5.jpg`

**Words and pictures that disagree**
11. **Ice gorge:** "a bridge of blue ice, thin as a plank" is an ordinary brown wooden bridge. `A3/gh-everymap/maps/gl-icegorge.png`
12. **Frozen lake (9,6):** the pen still has no reindeer.
13. **Brookside (16,15):** "a grey heron stands in the shallows", but there is only a sparkle by a rock.
14. **Harbour arch:** the text says waves boom underneath, but it stands on dry sand with its legs cut off flat. `A3/walk/arch-b-0.jpg`

**Drawing**
15. **Brookside:** two trees grow out of the brook at the top, and the bend at 13,13 is a square step. The mill's wheel doesn't touch the brook. `A3/walk/mill-behind-1.jpg`, `A3/walk/brook-bend-1.jpg`
16. **Gloam and spire camp walls:** bright green grass tufts and pinkish and bluish bricks, in the land with no colour. `A3/walk/slab-behind-1.jpg`
17. **Spire camp** is still ringed by brick, though the text says a grey plain and the Spire lie beyond.
18. **Paths that stop at nothing:** skyreef 16,10; black sands 14,5; orchard 15,3 and 2,10; Greyford 12,14. The gorge ends in the ice gorge and the Gloam are still rounded slabs.

**Doors and solid things**
19. **Puddlebrook bakery:** walking up at 19,6 still stops Lee half a tile left of the door. 20,6 works. `A3/walk/bakery-1.jpg`
20. **Skyreef rope hut:** Haldis stands at 15,8, right in front of the door. Lee can step round her. `A3/walk/rope-door-0.jpg`
21. **Spire camp flags** still aren't solid. Lee walked from 5,7 to 5,1.

**Text seen on the way, not my area**
22. The build message reads "The ami's dock is finished." The cause is the `toLowerCase()` in `src/base/base.ts:114`. `A3/views/bl2-dock-26.jpg`

---

## GitHub's `rooms` test is red
- It says many doors "didn't lead into" their rooms, including Lee's home, the bakery and the mill.
- **In my area I believe the test is wrong, not the game.** It lists 14 doors here, and all 14 opened and led back out for me. The test holds Up for only half a second, which is probably too short on GitHub's slow machines. I haven't proved that.
- **I did not walk the city doors it lists** (Tidewhistle, Sunmarch and others). Someone should confirm those before calling it only a test fault.
- The other five tests passed.

---

## Round 2's majors

| Round 2 | Now |
|---|---|
| M1 White patch on the mill | **Fixed**, and Brookside is repainted to match its neighbours |
| M2 Granny's, mill and Gloam keep doors | **Fixed**, all three walked. The keep also opened at g95 |
| M3 Grey square at the fish market | **Fixed** |
| M4 Greyford's rooms in full colour | **Fixed**, and the colour returns afterwards. I saw rooms 1, 3 and 4 grey, but not room 2 |
| M5 Mound was a box of potatoes | **Fixed**, a real mound under a big pine |
| M6 Dark night scenes | **Fixed**. Average brightness out of 255 went from 32 to 61 at the spire top, and from 52 to 151 on lit Lantern Night, which is now slightly too bright (minor 1) |
| M7 Doll's-house buildings | **Fixed**. Doors are Lee's size, there is a real kennel and greenhouse, and each building has a line to read |

**Also fixed from round 2's minors:** Gloam's needles and slabs, the lamp room basin, the red glow in the spring cave, the cages, the harbour signpost and path, the "M" in the pool, the rope hut door, Nan's loose plank, the library's ladder, picture frames over curtain rails, the watchtower's legs, and Bertram in plain sight.

## Good, and must not be lost
- The new kennel, greenhouse and watchtower. Lee always steps clear when a building goes up.
- Lantern Night's warm square, and Umbrax standing in front of the great lamp.
- Greyford's grey, indoors and out.
- The spire camp, with a pool of light on each friend, and the giant omelette.
- Brookside's cottage, allotment and clearing.
- The interiors, the sunken library, the glowing crack in the Grey Wall and the mangroves.
- I saw no white halos on people or buildings in this area.

## What I did not check
- **Xbox, TV and sound:** a Mac browser is not an Xbox. I can't judge brightness on his TV, and I can't hear.
- **Pad:** I used arrow keys and Enter only.
- **Natural play:** I did not play from save to save, or play the battles and full scenes on these maps. That includes Greyford's needle fight and the colour seeping back, which round 2 saw working.
- **Old saves:** I did not load a save where Lee stands on ground that is now a building.
- **Lines at the lighthouse buildings:** I read them in the data but did not press A on them.
- **The "Locked" house at Puddlebrook 5,17:** not retested. Round 2 found Lee can't reach its door.
- **Other areas:** the big cities, adventure places and critter pictures.
