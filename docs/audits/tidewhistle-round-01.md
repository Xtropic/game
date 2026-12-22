**FAIL**: no Blockers, 11 Majors.

Nothing traps Lee, and both quests finish. But there are broken shortcuts, a bridge that stops short of its island, green-skinned people, half-painted roofs, nearly black rooms and repeated faces.

Paths are relative to audit-tw1. Photos and scripts are in audit-tw1-work. "Kit" means a shared file, so other places are affected too.

## Majors, worst first

**1. Two of the Ridge's four stairs lead nowhere.**
- Where: `tools/godlee/city_tidewhistle.py`, `ridge()`, `m.stairs(8, 17, 9, 17)` and `m.stairs(24, 25, 24, 25)`.
- Tile (10,17) beyond the first and (24,24) above the second are still cliff. With or without the stairs, the Tip is 87 steps away.
- The board at (19,30) advertises "STAIRS: for cheats and people with shopping". The stair at (24,25) is the one Lee meets just inside the way in.
- See it: walk to (9,17) and press right, or to (24,25) and press up.
- Fix: run the first stair to x=10, and the second up to y=24 so it meets the sand at (24,23). Then check that the walk to the Tip really gets shorter. `check()` should fail any stair with fewer than two ways off it.

**2. The south bridge to the Crab Garden stops one tile short.**
- Where: `gl-tw-stilts`, bridge (6,21)–(6,25).
- Tile (6,20) is sea, because `m.land(2,13,9,21,…)` wobbled away from it. So the intended loop is a visible dead end that hides nothing.
- `tidy()` also left a lone crate standing in the sea at (3,20).
- See it: `p-s15.jpg`, `z0.jpg`.
- Fix: start the bridge at y=20, and put water at (3,20).

**3. People have green or blue skin.**
- Where: `FOLK` hue shifts, `public-godlee/painted/people/tidewhistle-folk.webp`.
- Tolly has green hands, forearms and feet. Granny Kelp and Old Samphire have a green arm and leg.
- Bellamy has turquoise feet. Pia has a green leg and a blotchy dress. Cook Dollop has a green neck. Mr Driftwood's beard is half ginger, half bright blue.
- Ma Ladle has a dotted white halo all round her.
- See it: `f0.png`, `f1.png`, `f2.png`, `p-s12.jpg`.
- Fix: keep skin and hair out of the hue shift, or choose gentler hues for these, and clean Ma Ladle's edge.

**4. Recoloured roofs stop at a ruler-straight line.**
- Where: every `HUT|roof=…` and `HC|roof=…`. Clearest on the Post Office (16,7), the Sponge House (4,7), the swimming school (27,16), the parrot house (26,7), the fiddler's (18,25) and the shell-polisher's (Ridge 4,13).
- The top is the new colour and the bottom keeps the old one.
- See it: `c1.jpg`, `p-s1.jpg`. It is the first thing on screen on arrival.
- Fix: mask the roof by shape rather than by height, or drop `roof=`.

**5. White patches on buildings.**
- Ma Ladle's (15,16): white inside both hoops on the roof.
- The `house_b` houses: a pale patch behind the right-hand ladder.
- The `house_c` houses: white behind the hanging cloths.
- The Tip tower (23,15): a white blob under the bell.
- The cottages (Ridge 31,25 and 12,14): white by the right-hand post, and a slab of blue ground at the foot.
- See it: `c1.jpg`.
- Fix: cut these out in `tools/godlee/props/` and repaint. `whitecheck.py` looks like the tool for finding them, but I did not run it.

**6. Every room is nearly black.** (Shared engine fault, game-wide.)
- Where: `src/world/painted.ts`. `load()` always adds three outdoor cloud shadows. A room is so small that all three cover it completely.
- I hid them in the running game and the room became bright and readable (`c-a.jpg` before, `c-b.jpg` after).
- `gl-in-home`, `gl-in-stilt1` and `gl-in-cloudspire-teahouse` are just as dark. All 12 new rooms are affected.
- Fix: add no cloud shadows on `gl-in-*` maps.

**7. The rooms do not show what the words describe.**
- The Bell Room at the Tip is where the bell quest reaches its climax. It holds two bookshelves and a sparkle: no bells, no ropes, no hooks, no painted words.
- Clay's has no pots, the Boat Shed has no boat, and Pia's has no hole in the roof.
- All 12 are the same brown box with shelves and a table (`rooms.jpg`). The style is the kit's.
- Fix: at the very least, three bells that appear once Lee hangs them, pots at Clay's, and a half-built boat in the shed.

**8. There is not one boat in the Stilt Rows.**
- Captain Nod (40,18) says "Built this boat myself" and "looks at the boat", but nothing is there (`p-s9.jpg`). The joke does not work.
- Fix: put a boat prop at (42..43,19), or moored at the yard, plus one or two along the jetties.

**9. Faces are used twice.** This breaks "one face per person".
- Captain Nod and the man with a map are both `th-captain`. It is made from the Grey Armada's sailor picture, `greysailor`, and still has the uniform and shoulder badge.
- Granny Kelp and Old Samphire are both `th-granny`. Little Sprat and the spinning girl are both `th-twin`.
- Isla is Oona recoloured, and Oona stands in the square next door.
- Limpet, Peg and Higglebridge's Tuppence are one picture in three colours, and all three are recruits who can be in the party list together.
- "Mrs" Purl, who knits, is a young girl holding a mixing bowl.
- Fix: give each of these a different base picture. Limpet and Captain Nod matter most.

**10. The old square is almost empty, and nothing points to the new districts.**
- At g50 the only person in `gl-tidewhistle` is Oona. Doldrum, Clatter and both townsfolk exist only at g41 and g43.
- The ways out are bare sand stubs running into the sea at (16,22) and (21,1) (`p-t1.jpg`, `p-t2.jpg`). There is no sign, no planks and nobody to ask. A seven-year-old would think the town is still one screen.
- Fix: paint planks at both exits and put a signpost in the square. Add two or three people from g50, one saying "Have you seen the Stilt Rows? The walkways are dry!"

**11. The two quests play the same way** (a judgement against the brief's "different kinds").
- Both are three errands in any order, then a sparkle in a room, then "pick the right line". Wrong answers cost nothing.
- The tune puzzle is a menu, not ringing bells.
- Fix: make the tune three ropes that Lee pulls in order (see fun change 1).

## Minors

1. **Fact.** Joiner Tarn says "Wood floats because it's lighter than the water it pushes out of the way." A floating thing pushes aside exactly its own weight, as Lee himself says in `part4.py`. Use: "Wood floats because it's lighter than the same amount of water."
2. **Missing critters.** `C.wild(ST, …)` does nothing. `critters.py` `spot_on()` finds no spot and skips it silently, so the Stilt Rows have no wild critters. Fix: allow a spot on the sand, and stop the build if none is found.
3. **Stairs look like grey drain covers** (`p-r3.jpg`, `p-r5.jpg`, `p-r7.jpg`). Paint them as steps cut in pink shell. (Kit)
4. **Signpost.** The one at (22,10) is only a sparkle floating on the sea. Draw a post.
5. **Crab.** The "very small crab" (4,18) appears to sit in the leaves of the tree at (4,19) (`p-s6.jpg`). Move the tree.
6. **Floating decorations.**
   - Bunting at Stilts (21,18) and (21,21), and Ridge (21,30), hangs from nothing.
   - Washing at Stilts (29.4,5) and (20.6,14) hangs over open water.
   - The bunting at Ridge (33.4,15) runs across Mr Driftwood's tummy.
7. **Finn.** After Lee brings his new strings, his chat still ends "That's where the string broke." Give him an after-quest line.
8. **Grass-roofed houses.** The two at Ridge (3,20) and (13,20) are the same picture and share one screen (`p-r3.jpg`). Change one.
9. **Round house** (Ridge 18,8). The text says "round door, round windows", but the picture has square ones.
10. **Not on stilts.** Several Stilt Rows houses are stone with their corners over open water, such as (10,7), (8,25) and (32,25). Put posts under them.
11. **Honey salve** at Ridge (34,4). It sits in the middle of the outer street and blocks it until picked up. Move it to the edge.
12. **Rope sign.** At g108 and g109 it says "SLIPPERY! COME BACK WHEN IT'S DRY", though Lee has been in before. Use another line for those stages.
13. **Quest reminder.** Halfway through, it still lists all three people and does not say who is done. (Kit)
14. **Granny Kelp** talks about her front step while standing by the ice house. Move her to a house.
15. **Charlee** stands on the water beside one-tile bridges (`p-s14.jpg`, `p-s15.jpg`). (Engine)
16. **Engine note.** Loading the same map twice in a row loses the painting and shows old pixel tiles with holes (`k-crab.jpg`). I reached this only through test commands. The menu's Load restarts the page, and that was fine.

## What I checked and found working

- **Walking:** with real keys, I reached all 16 people and things in the Stilt Rows and all 13 on the Ridge, and went in and out of all 12 rooms.
- **Counts:** 28 buildings, 12 rooms, 23 people, 12 finds and a hat, 2 quests, 1 recruit.
- **Ways in:** both shut at g41, g43, g49, g108 and g109. Both open at g50, g60, g70, g103 and g110. The story stage did not move.
- **Quests:** both played to the end. Wrong answers and leaving halfway are safe, a page reload keeps progress, and the giver cannot pay twice. Limpet joins and shows in the party.
- **Shop:** opens and takes the right money. The chowder, crisps and Listening shell are sold nowhere else.
- **Wild fight:** I forced a loss, and it offers a retry. A win on auto battle returns Lee to the same spot.
- **Edges and size:** sea all round. The ground pictures are 1.1 and 1.2 MB.
- **Tests and errors:** the 26 city unit tests pass, and the walk, rooms and post-quest runs showed no page errors.
- **Words:** I read every line. British English, nothing about Kade, no family fighting, nothing private.

## What I could not check

- Smoothness on a real TV, an Xbox pad, and how the music sounds. The unit test only confirms the right tracks are set.
- Fight fairness with a normal party. I tested Lee at level 3 with auto battle.
- The colder lines people say after Lee marches on this land, in the running game. I only read them.
- Sailing here from the lighthouse. From the code, a return visit seems to need Ami's dock built first.
- The full "Three missing bells" run at TV size. It finished at small size, then its photo step timed out.

## Three changes that would make it most fun

1. **Let Lee ring the bells.** Three real bells in the Tip room that he can bump in any order, each with its own note. When the tune is right, porch bells answer all down the Ridge and little boats turn for home on screen.
2. **Make the spiral a playground.** Working stairs, plus the slide the Mayor's children boast about: one long whoosh from the Tip down to the beach at the Thin End, Charlee's ears flying.
3. **Bring the harbour to life.** Bobbing boats, Captain Nod's boat with two fronts, a real wild-crab spot in the Crab Garden, and a few people in the old square celebrating their dry doorsteps and pointing the way.
