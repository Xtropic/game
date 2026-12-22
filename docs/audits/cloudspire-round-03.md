# Cloudspire, round 03: full audit

**FAIL.** 0 Blockers, 1 Major, 10 Minors.

It is close. The Major is one small fix to the wording. Nothing I tried trapped Lee, lost a quest or broke the chase, and the raid does not strand anything he started before it.

Each point is marked **[seen]** (in the built game), **[read]** (from the content or code only). Tiles are x,y. "City file" is `tools/godlee/city_cloudspire.py`; "kit" is `tools/godlee/cities.py`.

## Major

**M1. Halfway through the hat chase, all the written directions are wrong.** [seen]
- The thief starts at Market 9,16, then goes to 17,14, 26,16, 33,17, down the steps to 36,24, 29,24 and 20,26. The last three are on the bottom street.
- Through all of that, Choden and the Favours page both say "Catch the hat thief. It's by the tea stalls on the middle step of the market." Choden told me this while the thief was at 29,24.
- Each hop is 7 to 9 tiles and one view is about 13 wide, so the thief leaves the screen every time. The hop shows which way it went, and a short faint message appears ("Down the steps!"). If Lee looks away, goes into a house, or loads a save, that is gone. The gold needle follows the main story, so the only help left sends him to the wrong street.
- How to see it: take the quest, chase to the fifth spot, go into the Folded Map and out again, then ask Choden or open Notes > Favours.
- Smallest fix: change the wording to stay true all the way, such as "Catch the hat thief. It's hopping about the market: look along the stalls, then down on the bottom street." Better: let the reminder follow the `run` flags. The first Weavers step ("Look among the washing lines") is loose enough to be fine. (City file, `csthief`; kit, `quest`.)

## Minor

1. **"After you" goes out of date if Lee starts it and leaves it until g100.** [seen] The streets fill again by themselves, but the quest carries on as if everyone were hiding. Dema still asks what they are waiting for, and Tsomo and Penjor would still say they won't be first [read]. It finishes properly. The special late speech only covers a quest that was never started. Fix: a second version of those lines when `cloudspire.hush` is off, or clear the hush at g100 only if `quest.csbell.1` isn't set.
2. **After the bell the change is thin.** [seen] Everyone comes back and kites fly at three places in the Market, but the crowd is only as big as before the raid, and I saw nothing new in the Weavers' Quarter, Heights or Docks. The scene promises a hundred kites and boats sailing in. Fix: put `cs-kites` in the other three districts, and a few extra townspeople behind `cloudspire.done`.
3. **The thanks and kites wait for Dema, not the bell.** [seen] If Lee rings it and goes straight down to the Market, there are no kites and Tsomo only says "Sit, sit". Dema stands right outside the tower, so few will miss her. Fix: hang the kites on `quest.csbell.4`.
4. **Frightened people say their cheerful lines straight after.** [seen with the Warden and the goat; read for Chimi and others] Warden Tobgay: "There's nobody here... I don't like it", then at once "Welcome to the Market Steps!" The Deputy Mayor is "the only one left on the street", with Chimi, Choden and the Warden outside too. Fix: during the hush, let the worried line replace the usual chat, but not quest lines. Change the goat's line to "one of the last". (Kit, `hush`.)
5. **The stalls stay open while the city hides.** [seen, Market 28-35,15-19] Full stalls with goods out and nobody there look forgotten, not shut. Fix: a cloth over a few of them behind `cloudspire.hush`.
6. **Rooms: the carried-on wall is uneven.** [seen] In the Cloudspire rooms the red wall posts repeat closely on the right side and don't appear on the left, and the red skirting stops dead at the room's edge. Best seen in the hat shop, tinker's and toy shop. Fix: take the right-hand piece from a tile without a post. (`src/world/painted.ts`, `carryWalls`.)
7. **Small rooms are still mostly brown sides.** [seen] The black bars are gone, and it reads as a wall in shadow, which is a real improvement. In the Bell Tower and the Cheese Cellar over half the screen is still plain dark planks. A window or a hanging on the side walls would help.
8. **Two styles of drawing sit side by side.** [seen] Flat outlined trees, crates, barrels, lanterns and shrines beside richly painted houses. Left over from rounds 01 and 02.
9. **The message text is hard to read over busy ground.** [seen] "It's seen Lee! It's off along the stalls!" is pale text with no panel, over bright awnings. This is game-wide, but the chase depends on it. Fix: the same dark panel the goal has.
10. **The new path in the old square is still a straight strip.** [seen, old square about 17-27,18] Softer than before, but it still looks laid on top.

## Round 02, point by point

| Point | Now |
|---|---|
| M1 city not hiding | Fixed [seen in all four districts]. Small leftovers: Minors 4 and 5. |
| M2 bell changes nothing | Fixed enough: people come out, kites fly, and the telescope lady has a new line [seen]. Other thank-you lines [read]. See Minors 2 and 3. |
| M3 black bars | Fixed [seen in 18 city rooms and 17 elsewhere]. |
| Where Dema is | Fixed in Lhamo's lines [read]. |
| Thread page | Corrected [read]. |
| Dema late in the game | Fixed when the quest was never started: at g104 she has her own speech and joins [seen]. Started but unfinished: Minor 1. |
| Dema's waiting line | Fixed [read]. |
| Needle in rooms | Shows now [seen]; I did not check each one points at its door. |
| Granny Wangmo | Now looks grown up, with grey hair [seen]. |
| Thief half hidden at the first stop | Fixed, clear at 9,16 [seen]. |
| Third prayer wheel | Clear of the tree [seen]. |
| Rope rails, Heights 0-2,20 | Fixed [seen]. |
| Docks and Undercliff dull | Better: warmer stone, brighter grass [seen]. |
| Heavy Weavers' sheet | Now 1.41 MB. Every city ground picture is under 1.1 MB [measured]. |
| Private folders in the handover page | Gone. A search of the repository for such paths found none. |

## What round 02 did not check

- **Map quest:** played from Tsering's request to the end. All three pieces, a wrong answer, the right one, and the dig work. Without the council she says she'll wait; once Nan has her chair she joins.
- **Parcels:** all three delivered and paid. **Yak:** finished and paid.
- **Dye game:** same pot twice, a muddle, washing, showing a white cloth. I left halfway with a red cloth, had the raid happen, came back, reloaded, and finished orange. I did not replay purple and brown.
- **Shops:** played the Dumpling Kitchen only. Buying works, and being short says "Not enough coin: it costs 15, you have 1." The other two use the same screen; I did not open them.
- **Favours and Hats pages:** both open and can be read. Only the stale chase line is wrong.
- **Critter fights:** one won as normal in 5 turns, with Lee down to 20 of 50. One lost, after I set the health low on purpose: "Defeat. Press Enter to try again", then a fresh fight at full health. The critter is still there afterwards. With auto timing on, Lee won another from 1 health by pressing one button, so these are gentle.
- **g27 with the raid, g36, g100, g110:** the telescope lady's words were right each time; Phub's at g27 were too. **`kd.broken.cloudspire`:** adults turn cold, quests still open, small children don't change.

## Raid, chase and saves

- Quests started before the raid (thief, map, parcels, green flags): all carry on while people are indoors. Everyone needed stays outside or is in a room.
- Left the chase for a house, two other districts and back; the thief waits where it was.
- Reloaded in the Market and in the Weavers' Quarter. The game saves when Lee changes map, so a reload can put the thief back a hop or two. It never vanishes.
- Before the first Market chase is done, nothing turns up early in the Weavers' Quarter.

## The other rules

- **Way:** signs, givers and ways out can be found in the closer view, apart from Major 1.
- **Words:** I read the city file. British English, short and funny, and the hiding scenes are serious where they should be. I found no false fact.
- **Story and family:** no hint of what comes later, nothing about Kade, no family member fighting, nothing frightening.
- **Music:** the code gives the districts Cloudspire's own theme and the rooms a soft version. The game reported the right track on the Heights. I could not listen.
- **Page errors:** none on the walks I finished.

## What I could not check

- Real sound, a real pad, a real Xbox, and speed or stutter: my browser draws too slowly to judge.
- Calming a critter with the Soft whistle, and the Heights critters.
- Loading from the menu's three save slots; I reloaded the page instead.
- The raid scene itself: I set its flags by hand.
- Several of my walks stopped early because of my own script (questions left open, Lee put down inside something solid). I replayed those parts from set-up points, so it was not one unbroken playthrough.

## The three changes that would make it most fun

1. **Make the thief look back.** Shorter hops that stay on the screen, with a pause to wave the hat before it goes. That cures most of Major 1 and makes it a proper game of tag.
2. **Let the whole city celebrate.** After the bell: kites in all four districts, sky-boats moving at the piers, and Tsomo, Penjor and Nima together in the street, still saying "after you".
3. **Shut the city properly first.** Covered stalls, a curtain that twitches, a door that opens a crack and closes as Lee walks by. The quieter it is, the better the bell feels.
