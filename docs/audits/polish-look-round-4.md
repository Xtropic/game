# Look of the older places, audit round 4: FAIL

**Commit:** ac9b482b, branch `cloud/polish-look`. **No blockers, 4 majors, 17 minors.**

Round 3's one major is fixed: the needle, the broken needle and the swing are all painted. This time I played Greyford's needle scene from start to finish and looked at two story rooms earlier rounds had not reported on. All four majors are places where the picture contradicts the words on screen.

**How I checked**
- **GitHub photographs, run 51213899235:** I looked at `oldlook`, `lighthouse`, and the `everymap` pictures for this area.
- **Your dist4 build:** four short runs at 1920 x 1080 with real key presses. I set the story stages by script.
    - 20 house and room doors. 19 opened and led back out. The lighthouse door gave its story line at the stage I used.
    - 14 ways out, all sensible.
    - About 45 short walks into suspect spots.
    - The whole needle scene, then Hetty's scene. I set the foes to 1 health and used auto battle to win.
- **Errors:** no page errors and no missing files.
- I changed nothing in the repository, and I hold no browser lock.

All pictures are under **A4** = `/private/tmp/claude-502/s/962014160763/scratchpad/look/audit4/`. The first three majors are together in `A4/sheets/majors.jpg`.

---

## MAJOR

**M1. Nan Tilly's tea shop has no tea in it, and its tables look like beds** (gl-teashop, all of it)
- **What the game says:** "The tea shop is tiny and crowded with teapots. Behind the counter is a very small, very old lady." The chores are "Fill every cup on that table" and the big teapot.
- **What the picture shows:** a big, bare, flat brown room.
    - The two tables (3-4,3 and 6-7,4) are low frames with a crumpled white sheet, like camp beds.
    - There is no counter and no cup. The teapot at 8,3 is only a sparkle on bare floor.
    - The "teapots" are a row of coloured skittle shapes along the top edge, without handles or spouts.
- It still has its first painting, so it looks like a different hand from every other room.
- **Pictures:** `A4/views/teashop-g21-5-4.jpg`, `A4/walk/tea-pot-1.jpg`, `A4/views/teashop-g29n-5-4.jpg`, `A4/gh-everymap/maps/gl-teashop.png`
- **Why it matters:** Lee meets Nan here and comes back from stage g21 to g29. It is one of the most important rooms in the story.
- **Smallest fix:** paint it with the same room kit as the other interiors (`tools/godlee/interiors.py`). It needs shelves of teapots, a counter in front of Nan, two tables with cups, a big teapot at 8,3, and his bed at 1,5.
- **Whose job:** if the Cloudspire builder owns this room, pass it on. Earlier rounds did not report it.

**M2. The fight at Greyford's needle is in bright green sunshine** (gl-greyvillage, press A at the well, stage g32)
- The village is grey. The battle then opens on vivid green grass and yellow paths. When it ends, the village is grey again, and only then do the words say the colour comes back.
- **Pictures:** `A4/views/g1-1.jpg` (just before), `A4/views/g1-2.jpg` and `A4/views/r-b2.jpg` (the fight), `A4/views/r-01.jpg` (straight after)
- **Why it matters:** it gives away the best moment in the village a minute early.
- **Cause:** `src/world/exploreScene.ts:1173` passes the raw ground painting to the battle. `src/world/grey.ts` only filters the map.
- **Smallest fix:** in `startBattle`, when the place is grey, pass the battle a desaturated copy of the ground. A copy is already made there for cities. Fights in the Gloam take the same route, but I did not play one.

**M3. The needle "cracks right down the middle", but stays whole and glowing. Then Hetty joins before Lee has met her.** (gl-greyvillage)
- **Needle:** after the crack line, the needle stands unbroken with a purple glow through six more text boxes, while the village turns green round it. It swaps to the broken one behind Hetty's card.
- **Hetty:** the card "A NEW FRIEND: Hetty, Tinkerer. Joins the lighthouse!" covers the start of the line "By the swing, a little girl is still sitting, grey from head to toe." It shows her rosy and smiling. She joins even if Lee later chooses to keep his light and leaves her grey.
- **Pictures:** `A4/views/r-02.jpg` to `r-08.jpg` (needle), `A4/views/r-09.jpg` (card), `A4/views/r-10.jpg` (broken needle)
- **Why it matters:** the thing he came to break doesn't break when he breaks it. The surprise of Hetty's scene, one of the kindest in the game, is spoiled.
- **Smallest fix, both needed together:**
    - `tools/godlee/part3.py:271`: set `glNeedle` straight after the crack line.
    - `tools/godlee/company.py:29`: have Hetty join on `glGaveHetty`, with a later way in for players who kept their light. That is a story choice, so check it with the story owner.

**M4. The Grand Clash has no crowd** (gl-arena, stage g27)
- **What the game says:** "The arena is packed. Flags snap in the wind." Then either "Thousands of faces" in the stands, or Orla, Loughlan, Daddy and Jude in the front row, and Pip waving from Kade's shoulders.
- **What the picture shows:** a sand oval on grey paving with two empty benches, and only Kade there. There are no stands. The edges I walked showed blank wall, with two flags and some bunting at the north end.
- **Pictures:** `A4/walk/arena-in-1.jpg`, `A4/walk/arena-n-1.jpg`, `A4/walk/arena-e-1.jpg`, `A4/walk/arena-w-1.jpg`
- **Why it matters:** this is the big contest he has trained for, and it looks deserted.
- **Smallest fix:** paint rows of simple spectators and bunting round the wall. Stand the family by the front bench when `glFamilyCome` is set, and put Pip beside Kade. Repeated townspeople are allowed.
- This one is my judgement. Earlier rounds saw the arena and did not object to it.

---

## MINOR, most worth fixing first

**New this round**
1. **Hetty's colour comes back late** (15,12). She stays grey through "rosy cheeks, a yellow dress" and "Push me?", because `glHettyDone` is only set at the end. If Lee talks to her from 15,13 he also hides her completely. `A4/views/h-09.jpg`, `A4/views/h-10.jpg`. Fix: set the flag at the colour line.
2. **Hetty stands beside the swing**, though the text says she sits on it. `A4/walk/swing-l-1.jpg`
3. **Lee walks straight through the swing** (14,12), because its tile is a `flag`, which isn't solid. `A4/walk/swing-l-1.jpg`
4. **Reindeer** (frozen lake pen): stiff boxes with plank legs, flatter than anything near them. They are recognisable, and far better than an empty pen. `A4/walk/pen-0.jpg`
5. **Ice bridge:** it reads as blue ice now, but it is wide and thick, not "thin as a plank". It sits about half a tile below the path. `A4/walk/ice-cross-1.jpg`
6. **Message boxes hide the needle** if Lee stops at 12,9. It clears when he steps up to the well. `A4/gh-oldlook/oldlook/greyford-needle.jpg`

**Still there from round 3**

7. Harbour arch: flat-cut legs on dry sand, though the text says waves boom underneath.
8. Puddlebrook bakery: walking up from 19,7 stops Lee at 19,6, half a tile left of the door. `A4/walk/bakery-1.jpg`
9. Skyreef: Haldis (15,8) still stands in front of the rope hut door. `A4/walk/haldis-1.jpg`
10. Brass shop woman has no feet. She and the Blue Door man are still neon. `A4/sheets/r2.jpg`
11. Spire camp is still ringed by brick, though the text says a grey plain lies beyond. The camp fire scene also has a pool of light on the bare wall near 16,11. `A4/walk/fire-1.jpg`
12. Gloam: green tufts along the outer edge of the wall, and bluish and pinkish bricks. `A4/walk/slab-1.jpg`
13. Paths that stop at nothing: skyreef 16,10; black sands 14,5.
14. The Gloam's gorge still ends in a rounded slab.
15. Brookside: the bend in the brook at 13,13 is still a square step, two trees grow out of the brook at the top, and the mill wheel doesn't touch the water.
16. Greyford's four rooms are nearly the same room, and so are the turf houses.

**For the test owner, not a game fault**

17. GitHub's `rooms` test was cancelled after 45 minutes. All 35 rooms it reached in this area passed. The failures I read were in Clanghammer, which I did not check.

---

## Round 3's findings

| Round 3 | Now |
|---|---|
| **M1** No needle, broken needle or swing | **Fixed**: all are painted. How the scene plays is M3 above |
| 1 Lee bleached at Lantern Night and the camp fire | **Fixed** |
| 2 Workshop door patch | **Fixed** |
| 3 Daddy on the lamp post | **Fixed** |
| 4 Rope into empty air | **Fixed** at the workshop, Granny's and the net loft |
| 5 Cut bush and dark line at the lighthouse | **Not confirmed**: I saw neither, but did not look at those exact spots close up |
| 6 Floating SHOP sign | **Fixed** |
| 7 Bertram behind a roof after the ending | **Fixed** where I looked: he stands in the open in the square |
| 8 Mrs Dunn drawn as a man | **Fixed** |
| 9 Gloam girl on the slab | **Fixed** |
| 11, 12 Ice bridge and reindeer | **Fixed**, with minors 4 and 5 above |
| 13 Heron at Brookside | Not checked |
| 21 Camp flags not solid | Not retested; still not solid in the code |
| 22 "The ami's dock" | **Fixed** in the code; I did not see it on screen |

Round 3's minors 10 and 14 to 20 are carried in my list above.

## Good, and must not be lost
- The needle standing in the well: tall, clear and sinister. The broken one with the flower in the bucket is lovely.
- The colour seeping back over Greyford.
- Lantern Night, with Lee's face now clear in the warm light.
- The lighthouse with its kennel, greenhouse, watchtower and workshop.
- The orchard pond with its ducks (Lee no longer stands in it), the buried mound, the glowing crack in the Grey Wall, the ship and the sunken library.
- I saw no white halos on people or buildings in this area. The white tables in the tea shop are the only white patches.

## What I did not check
- **Xbox, television and sound:** a Mac browser is not an Xbox. I can't judge brightness on his TV, and I can't hear.
- **Pad:** I used keyboard keys only.
- **Natural play:** I did not play from save to save. The needle fight was won with weakened foes. I chose only "Give her some of his light" at Hetty's choice.
- **The Clash itself:** I saw its opening line but did not play the rounds. The later lines are quoted from the script.
- **Other fights** on these maps, including the Gloam.
- **Lighthouse:** going in by the tower door, and buildings going up round Lee. Round 3 passed both.
- **Ways out on maps that did not change** this round. Round 3 walked them.
- **Old saves,** the big cities, the adventure places and critter pictures.
