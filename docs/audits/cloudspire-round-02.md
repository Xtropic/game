# Cloudspire, round 02: full audit (cut short)

**FAIL.** 0 Blockers found, 3 Majors, 15 Minors.

This audit was stopped early, so it could not have given a PASS even without the Majors. The gaps are listed under "What I did not check".

Most of round 01 is fixed, and the place looks and reads much better. What fails it now is mainly the new story part. After the raid, Lhamo and Dema say the city is hiding indoors, but Lee walks through a full, cheerful market. When he rings the bell, almost nobody notices.

Each point is marked **[seen]** (I saw it in the built game), **[read]** (from the content or code, not played) or **[suspect]** (needs checking). Tiles are x,y. "City file" is `tools/godlee/city_cloudspire.py`; "kit" is `tools/godlee/cities.py`.

## Major

**M1. After the raid the city isn't hiding, though the quest says it is.** [seen at g30 with `glClashDone`; the g36 part is read]
- Dema (Heights 43,11): "All the curtains are shut... They won't come out." Lhamo (old square 16,11): "Nobody there has opened their curtains." But the streets are full. Warden Tobgay (Market 26,5) still says "Welcome to the Market Steps!" The stalls, jugglers and children carry on; only the four `C.tale` people change.
- Dema contradicts herself. Take her quest, talk again and pick "Just chat": "One ring, and every door in the city opens. It's the best feeling in the world." She says it again when the next job is to ring the bell.
- Tsomo (tea house) says she'd open the shop again, but won't be first. Speak to her again after the bell and it's "Sit, sit", with no sign that anything happened.
- From g36 it is worse on paper. Mother Yeshi's guests have "come up out of the cellar" and Phub has sewn new flags, while Dema still says no door has opened. Lhamo only appears once `chair.nan` is set, so she may well send Lee when those later lines are already showing.
- Smallest fix: between `glClashDone` and `cloudspire.done`, hide about two thirds of the outdoor people (a `when` on `C.person`), keep the quest people, and give the rest one short worried line. Give Dema a different "Just chat" while `quest.csbell.1` is set. Make the "later" lines in `C.tale` wait for `cloudspire.done` as well as the stage.

**M2. Ringing the bell changes nothing Lee can see, and nearly nobody mentions it.** [seen at g30]
- The bell scene is lovely: doors bang, a hundred kites go up, the sky-boats come in. Straight afterwards Phub still says "there'll be nothing up there at all", Mother Yeshi still has eleven people in her cellar, and the telescope lady still talks about the ships. Kuenga, who is now supposed to ring the bell, still only talks about leaves.
- This also misses the brief's fourth question, "who mentions it afterwards", inside the city itself.
- Smallest fix: one new line each, behind `cloudspire.done`, for Tsomo, Penjor, Nima, Phub, Yeshi, the telescope lady and Kuenga. Add a few kites over the market with the same flag, as the green flags already do. M1 and M2 can be one change.

**M3. Every small room now has wide black bars at the sides.** [seen]
- All 18 city rooms, and `gl-in-home`, `gl-in-grans` and `gl-in-bakery`. The Bell Tower is worst: at 1920x1080 more than half the screen is black. The Bell Tower, hat shop, Quiet Hut and cheese cellar look like a phone picture on a TV. Specks of drifting dust also float across the black. The lamp room has only thin strips; `gl-shed` and `gl-teashop` fill the screen and are fine.
- Why: `roomBox()` in `src/world/exploreScene.ts`, line 215. The comment two lines above it records Mathew's rule of 11 December: "never any dead space past a place's edges... a small room is zoomed until it fills the screen". This change breaks that rule. It did cure rooms being cut off, so don't simply undo it.
- Smallest fix: keep the whole room in view, but fill the sides with something: carry the wall and its painted band out to the screen edge, or draw timber and shadow there. Stop the dust at the room's walls. If the bars are wanted, Mathew should say so.

## Minor

1. **Nobody says where Dema is.** [read] Lhamo says "Start with Dema, who used to ring the bell", and "down the new stair". Dema is at the far top right of Monastery Heights, two maps away. Add "at the bell tower, up on Monastery Heights". (`tools/godlee/quests.py`, `STORY`, id `lhamo`)
2. **`docs/threads/cloudspire.md` says Lhamo asks "from g30".** [seen] At g30 with only `glClashDone` she isn't in the square; she also needs `chair.nan`. Lee can meet Dema first, which works. Correct the page.
3. **Dema's quest late in the game.** [read] At g104 to g110 it still opens as if the raid were days ago, and ends with "If you ever light it because you need somebody", after the last battle. Give it a second opening and ending for g104 on.
4. **Dema's waiting line doesn't follow.** [seen] Without `chair.nan` she says "That big lamp of yours... I'll ring this", then at once "If you ever live somewhere with a bell, I'd like to come". Change `join_later` to something like "When you've room for one more up there, come and find me."
5. **The needle disappears inside all 18 rooms.** [seen] The words at the top stay, but there's no gold needle until Lee is outside. Point it at the door in `C.guide`.
6. **Granny Wangmo looks like a child.** [seen] Tinker's room 4,1: a small round-faced figure with black hair and glasses. The grey hair in `FOLK` hasn't taken. Use an older figure, or fix the hair colour box.
7. **The hat thief is half hidden at the first stop.** [seen] Market 9,14: it stands behind the tea stall with the bunting across it, so mostly a bit of hat shows. Move it to open ground, such as 9,16. The other two stops are clear.
8. **The third prayer wheel is partly covered by a tree.** [seen] Heights 14,25, tree at 13,26. It is part of the puzzle. Remove that tree.
9. **Two finds can't be seen at all.** [found by the builder's `cities.py hidden` tool, not by eye] Market 5,5 (behind the tea house) and Heights 23,8 (behind the monastery). As secrets for Charlee's nose they may be meant. If so, have somebody hint at the second; Lhaden already hints at the first.
10. **Two styles of drawing still sit side by side.** [seen] Flat, outlined trees, pines, shrines, crates, barrels, chests and lanterns beside richly painted houses. Heights and the Undercliff show it most. Left over from round 01. (repaint)
11. **The Docks and Undercliff are dull.** [seen] Grey stone, dark brown cliff and muddy green, with shade on top, make the drabbest of the four districts. Halve the shade (`shade=` .12) and warm the grass colour. (repaint)
12. **The new path in the old square looks stuck on.** [seen] Around 17-27,18 it is a dead straight strip of different stones meeting the old curved path at a hard edge. Soften the join.
13. **The plank way to the Kite Meadow has no ropes at the Heights end.** [seen] Heights 0-2,20 is bare planks, while the meadow's end of the same bridge has rope rails.
14. **`cs-weavers/sheet.webp` is 1.69 MB.** [measured] It was 1.65 MB in round 01. The 1.5 MB limit is written for ground pictures and this is the buildings sheet, but it is still the heaviest. Save it a little smaller.
15. **`docs/handover-cloudspire.md` still names private folders** on somebody's own computer, in a public repository. [read] Take those paths out. The city file itself is now clean.

## Round 01, point by point

| Point | Now |
|---|---|
| B1 told to fetch what he has already brought | Fixed for the dyer [seen]. The map quest uses the same repaired code, but I did not finish it. |
| M1 givers repeat step 1 | Fixed [seen with Choden, Pem and Dema]. |
| M2 needle lost in the city | Fixed outdoors at g21 and g23, and the wording is right [seen]. Not indoors (Minor 5). |
| M3 Sherab, M4 cave chest, M5 Dema | All three can be seen now [seen]. |
| M6 one face per person | Much better: I noticed no twins side by side [seen]. |
| M7 dark rooms | Fixed: rooms are bright and full of things [seen]. The black sides are new (Major 3). |
| M8 flat walls in the Weavers' Quarter | Fixed: walls have faces, and washing hangs on poles [seen]. |
| M9 fights on rooftops | Changed in the code. I did not fight one. |
| Minors | Fixed: straight-line roof colours, turnips, horn, hat, sash and windsock, joined rewards, "two more to go", stars in speech, prizes on sale, the wheels riddle. Still there: the mix of styles, the heavy sheet. |

## What I did

- Photographed 12 spread spots in each of the four districts, all 18 city rooms and 6 rooms elsewhere at 1920x1080, and looked at every one.
- My own walk with real keys at g30 after the raid: declined Dema, accepted, chatted mid-quest, picked wrong answers, saved and reloaded half way, rang the bell, finished before Dema could join, then let her join. It all worked, and the reload came back to the same map with the quest intact.
- Part of a second walk: always taking the first answer in the dye quest and the hat thief (wrong answers are harmless), parcels in an odd order, the wheels in several wrong orders, the hermit.
- Ran the builder's tours of all four districts and both the builder's walks on my build. All passed with no page errors: every person and find reached, all 18 rooms in and out, four quests, the dye game and all the ways in and out of the three old maps. That is the builder's test, not my own play.
- Read every line in the city file. British English throughout. I found no false fact, no hint of what comes later, nothing about Kade lying, no family member fighting, and nothing frightening.

My two later walks broke off or went wrong part way. As far as I can tell that was my own script (I put Lee down in awkward spots, left a question open, and one run ended before it finished), not the game. One of them never reached Master Phuntsho a second time (Weavers 30,16). The builder's walk did reach him on the same build, so I suspect my script, but it is worth one more look.

## What I did not check

- The map quest from its first piece to Tsering joining, and the parcels quest to its end.
- My own play of the dye game: washing, re-dipping, leaving in the middle. Only the builder's walk covers it.
- The three shops: buying, being short of coin. The Hats and Favours pages.
- Critter fights: none fought, none lost, none calmed.
- What people say at g36, g100 and g110, and with `kd.broken.cloudspire`, in the game itself. I only read those lines.
- g27 with `glClashDone`.
- Music, sound, speed, a real pad and a real Xbox.

## The three changes that would make it most fun

1. **Let the city hide, then come out.** Quiet streets, shut stalls and one nervous goat after the raid; then the bell, and everybody pours out, with kites up and boats in. The scene is already written. Letting Lee see it would make it the best moment in Part 2, and it cures Majors 1 and 2.
2. **Make the hat chase a real chase.** The thief now has a very good hat and stripy tail, but it still waits in three places for Lee to press A. Let it hop away as he gets close, a few times in each district, before it stops.
3. **Fly what Lee dyes.** The green flags already go up in the market. Hang his orange, purple and yak-brown ones too, so the dye game leaves its mark on the city.
