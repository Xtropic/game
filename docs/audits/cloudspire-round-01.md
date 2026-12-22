# Cloudspire, round 01: full audit

**FAIL.** 1 Blocker, 9 Majors, 18 Minors.

The bones are good. Every way in and out works, all 18 rooms open and close, and most of the writing is funny and true. But two of the six quests leave Lee with no goal, the main story loses its pointer inside the city, and one boy and one chest can't be seen.

Tile positions are x,y. "City file" is `tools/godlee/city_cloudspire.py`; "kit" is `tools/godlee/cities.py`. All fixes need `part1.py` run again; ones marked (repaint) also need `collage.py`.

## Blocker

**B1. Lee brings back what was asked for and is told to go and fetch it.**
- Where: Master Phuntsho (Weavers 30,16, "The missing green") and Tsering (the Folded Map, "The map in three pieces").
- See it: take the dye quest, get the petals from Sister Choki, talk to Phuntsho. He says "Fetch bright petals from the garden on Monastery Heights", with the answers "I'm on it" and "Just chat". "I'm on it" closes the box, every time. The quest only goes on if Lee picks "Just chat". Tsering does the same with all three map pieces in Lee's hands. One of the two recruits is behind this.
- Why: kit `quest()` puts the "busy" box in front of the giver's own step.
- Fix: when the current step's `who` is the giver, play that step instead of the busy box. Add a test that always takes the FIRST answer; `cities.test.ts` passes today.

## Major

**M1. Every quest giver repeats step 1 for the whole quest.** After the monkey has gone to the Weavers' Quarter, Choden still says "It's by the tea stalls on the middle step of the market". Pem still says to ask Chimi after Chimi has answered. Tsering still says to find the pieces when it's time to dig. Lee is sent back to an empty spot. (The Favours page is right.) Cause: in kit `quest()`, the `busy` loop ends with step 1 outermost, and step 1's flag is always set. Fix: loop `range(1, len(steps) + 1)`, so the latest step is checked first.

**M2. The main story's path is lost inside the city.** The line at the top still shows, but its gold needle is gone in all four districts, because `goals` in `story.json` has no city maps. The words are also wrong there: "far west" (g23), "west of the square" (g21) and "north" (g27) are directions in the old square. Worst is g24, "Someone's racing sky-boats at the docks (east)": the real goal is the old pier (`gl-cloudspire` 30,12), and there is now a whole district called the Cloud Docks, with sky-boats and a pilot. Fix: add goals for the four districts pointing at the way back to the old square, and reword g24 to "the old pier, east of the square".

**M3. Sherab can't be seen at all.** Docks 24,22 is inside the hut at 21-25,22-24. Lee talks to a roof. Fix: move him to open ground, such as 27,21, and make kit `check()` refuse a person on a solid tile.

**M4. The chest in the cave can't be seen.** Docks 25,17. The cave picture's foot is on row 18, so it covers the chest. It is the best find in the city (60 coin). Fix: put the chest at the cave mouth, 25,19, or sort the cave behind it.

**M5. Dema is hidden behind the Great Hall's roof.** Heights 40,10: only her head and shoulders show. She gives a quest and is a recruit. Fix: stand her on the path by the tower door, such as 43,11. Also half hidden: stable girl Zam (Market 7,25, only her head) and the X-marks-the-spot glint (Docks 43,24, on the hut's own tiles, partly behind its wall).

**M6. One face per person is broken.** 58 people and animals share 25 pictures. The same old man is Wangdi, the man on the balcony, Penjor, the hermit and Kinley. Auntie Pelden, Master Phuntsho and Big Lobsang are one picture. Pem and Ugyen are the same woman in the same market. The Abbot and the horn player match, and so do Brother Jamyang and Brother Rinchen, next door to each other. Fix: first separate those who share a district or are in a quest (Pem, Phuntsho, the monks, the old men), with new pictures, not only new colours. Fewer people is better than twins.

**M7. Rooms are too dark, some nearly black.** Outdoor cloud shadows also drift indoors (`src/world/painted.ts` line 270: three at once, 60% strong). In a small room all three pile up. The tinker's, the hat shop, the cheese cellar and the library were the worst, and it changes at random each visit. With the shadows switched off the same rooms look warm and clear. Outdoors, two overlapping make the lookout deck and the far Undercliff look like night. Fix: none indoors, and about half the strength outdoors. This is shared code, so older rooms have it too.

**M8. The walls in the Weavers' Quarter don't look like walls.** Drawn flat, with no top, face or shadow, they read as patches of grey paving. The single ones between houses (13,15; 8,29; 13,29; 39,29) look like loose slabs, so the maze feels like invisible walls. Washing lines also hang from nothing, across the fronts and doors of houses. Fix (repaint): give the walls height and a shadow, and give each line two posts or hooks. The dye yard's walls need it most.

**M9. Critter fights happen on rooftops.** The battle picture is a crop of the map around the critter. In the Market, Lee stands as tall as a house, one critter is on a roof and another is over the cliff edge. The Weavers' is as bad; the Heights is passable. Fix: move the spots to open ground, or give these fights a painted street or terrace.

## Minor

1. Roof colours stop at a dead straight line half-way down the roof: Undercliff huts, longhouses and tile-roofed houses that use `roof=`. Clearest at Docks 21-25,24 and Weavers 3-7,29. Close to Major on a big TV. (repaint)
2. Two art styles side by side: flat, cartoon-outlined trees, pines, shrines, ponds, crates, carpets and lanterns beside richly painted houses. The Heights suffers most.
3. The new paths off the Terraces (7,0) and the Kite Meadow (30-33,10) run across open cloud with nothing under them. The new stair in the old square hangs in the air too.
4. Two finds float over the cliff edge: Market 45,17 ("a loose stone in the wall", with no wall there) and Heights 45,6.
5. The back lane chest (Market 27,24) is drawn on top of a spice stall.
6. The words don't match the pictures: the Deputy Mayor has no sash; the thief has no hat, and is a lemur-like creature though everyone says monkey (a lemur isn't one); Dumpling "sits with her eyes shut" but stands, eyes open; the "hanging" chest is on the grass; the wind-watcher's "long sock on the pole" isn't there; the rope bridges are plank decks with no ropes; Karma has no turnips; the horn player has no horn.
7. Quest prizes are for sale. The map-maker's loupe is 60 coin at the Dumpling Kitchen, and Dema's bronze bell is 55 at the Monks' Kitchen. Take both off the shelves.
8. "A string of beads, dyed every colour there is" (Weavers 36,13) gives a Woolly pom-pom.
9. Stars show on screen in speech: "\*She rips it open.\*" (Mother Yeshi) and "\*It is as tall as Lee.\*" (Brother Cook). Make them narration.
10. Coin rewards are never seen: the item's message replaces "Found: 70 coin" at once. Join them in one message.
11. After any part of a three-part job the message says "That's one", then lists all three again. Say "Two down, one to go", and name only what's left.
12. After the dye puzzle the message says "Go back to Master Phuntsho" while Lee is standing in front of him. Finish the quest there.
13. If Lee has marched on Cloudspire (`kd.broken.cloudspire`), most people turn cold, but all six quest givers and all three shopkeepers stay as jolly as ever.
14. Facts and sense: "a hundred knots in every thumb's width" should be "thumb's square". Dolkar waits for red thread "from the dyers down the valley" with a red vat in the same quarter. The Abbot says "my pupils", then "their teacher", as if that weren't him.
15. Repeated jokes: Gerald is both a cushion and a wind; a crow takes Lee's shiny button twice on the Heights; two people fall or drop things in the soup.
16. The wheels puzzle is solved by the notice board, which gives the exact order. Make it a riddle, and add a harder twist.
17. Notice boards, the fountain and the wheels glint for ever, just like treasure, so Lee can't tell what he has already found.
18. Small things: `cs-weavers/sheet.webp` is 1.65 MB (the ground pictures are all under 1.1 MB); `FOLK` in the city file names a private folder path; Choden and Norzom keep shops that sell nothing; most market stalls have nobody at them.

## What I did, point by point

- **Breakers:** walked every join both ways with real keys, including at g21. Ran the district tours: all people and finds reached, all 18 rooms in and out. Played all six quests to the end, jumping between places. Tried wrong answers in four quests and "Not now" in one: nothing breaks, and he asks again. Reloaded in the library: Lee came back to the same spot and the door worked. Lost a fight: a retry is offered. No page errors.
- **The way:** running round everybody and everything in a district takes about a minute, on top of talking. It feels like a real place. See M1, M2 and M8.
- **Looks:** looked at 12 spread photographs of each district, all 18 rooms, the four joins and the quest spots at 1920x1080. Clouds suit a sky city.
- **People and words:** read every line in the city file. British English throughout. The facts I checked are right apart from those in Minor 6 and 14.
- **Story and family:** no hints about later, nothing about Kade, no family member fights, nothing frightening. Both recruits wait properly until after the council, and join then.
- **Play:** I bought from all three shops and the coin was right; the Dumpling Kitchen refuses politely when Lee is short. Favours and Hats pages are right. Three critter fights on auto battle were won in 4 or 5 rounds, with Lee left at 26 to 34 of 50, which feels fair. Quests are charming but mostly "go there and press A".
- **Counts:** 4 districts, 18 rooms, 58 people and animals who live there, 26 finds, 6 quests, 2 recruits, 3 hats and 3 critter spots. New shops: 3, not 4.

## What I could not check

- Music and sound by ear, and voices (none here).
- Real speed on an Xbox; this browser draws in software.
- A real pad. All play was by keyboard.
- Befriending a critter with the whistle and a treat. My fights were won without calming one on purpose.
- Every quest walked in one unbroken playthrough: I jumped Lee between districts inside quests.
- Stages after the council beyond the two recruits joining.

## The three changes that would make it most fun

1. **Make the hat chase a real chase.** Let Lee see the thief, in the hat, hop from roof to roof and run after it through the lanes, with Charlee sniffing the way.
2. **Let what Lee does show.** Dumpling back beside Pem, green flags over the market, the hermit counting from one again, a big "BONG" from Dema's bell.
3. **Give the city one thing to do with your hands.** Work the dockside crane, mix colours in the six vats, or ring a tune on the wheels: teach it, twist it, then test it.
