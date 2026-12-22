# The Rainbow Kettle: audit round 1 (build 9021fa12)

**FAIL.** No Blockers, 8 Majors, 12 Minors. It is solid underneath: I could not get stuck, break a save or lose the way out. It fails on how the story joins up, one misleading arrow, puzzle results Lee can't see, and how the ground looks.

## Majors, worst first

1. **Hrefna joins the lighthouse at once, and three things then contradict it.** `adv_kettle.py`: `prize`, `joins`, `S["uk.bell"]`, `ketil(ST...)`, person `hrefna`.
   - Seconds after "If the day ever comes when it's lit for the likes of us... I'll come", she says "A lighthouse?... When do we start?" and joins.
   - Ketil on the Rainbow Steps then says "Gran's back on the bell". I had her recruited, and she was not in the hut.
   - Her "I ring her every morning" and all three of her grey-ship lines can't be heard once she joins. In normal play `chair.nan` is already set, so nobody hears them. One of the three grey-ship witnesses is lost.
   - The planned pay-off, "one deep bell begins to ring... It's Hrefna", no longer makes sense either.
   - *See it:* finish with `chair.nan` set, take the lift up, talk to Ketil at 11,9, then go back to the hut.
   - *Smallest fix:* let her stay at the bell and join on a later visit, or say on screen that Ketil now keeps the bell. Then change his line, move her ship lines to someone who stays, and drop or reword the promise.

2. **Nobody sends Lee, but both of them say somebody did.** Ketil: "The chiefs sent you?... BOTH?" Lee: "They were shouting."
   - The Grimma and Bolli lines are only in `docs/threads/kettle.md`; they are not in `story.json`. No goal or signpost mentions the place. A child finds it only by walking into the stair.
   - Even when the lines are added, Grimma and Bolli stand in Emberglen only from g50 to g53, and the Kettle stays open to g110. A late visitor still can't have been sent.
   - *Smallest fix:* set a flag when the chiefs ask, and give Ketil a second opening for a Lee who wasn't sent. The story writer adds the lines, plus something for g54 onwards.

3. **After the geyser, the arrow sends Lee backwards.** `gl-uk-throat`, aim `s2` pointing at 45,17.
   - Once thrown south to 45,21, the screen still says "Let the geyser throw you over the pool, and go on", with the arrow pointing back up. The return geyser is one step away at 44,22, so a child who obeys is thrown back again.
   - *See it:* cross the great stream and ride the geyser at 45,17. I checked the text and landing tile in play, and the arrow in the picture.
   - *Smallest fix:* set a flag on landing, then aim at the way out (44,30) with "Down the path, to the cliffs."

4. **The best moment of the puzzle often happens off screen.** Turning a wheel makes the text say HISSSSS, but the lava is out of view and nothing pans to it.
   - Rainbow Steps, first wheel (29,8): the lava is at rows 17 to 19.
   - Glacier's Toe, second red wheel (30,18): the frozen waterfall is about 18 tiles to the left. The description is lovely, and Lee sees none of it.
   - Kettle's Heart, red wheel (12,21): the ice plug and the tank are on the far side of the lake. The plug itself is never drawn.
   - *Smallest fix:* pan the camera to the change for about 2 seconds, then back. If there is no pan in the kit, move the wheels to within about 7 tiles of what they change.

5. **It is hard to tell where Lee can walk.** On all five open-air maps the floor and the cliff tops use the same ground picture. On lower and side edges the only clue is a thin line.
   - Worst places: the Organ Cliffs just south of 23,10; the right side of the Geyser Field; the lower half of the Rainbow Steps; the Painted Hills around 38,30.
   - *Smallest fix:* make everything Lee can't reach clearly different (darker, paler, or rougher), and give lower edges a visible drop.

6. **Nothing real lies round the maps.** Every open-air map is surrounded by its own floor pattern, repeated to the edge. There is no sea or black beach beside the Rainbow Steps, no valley, no summit, no glacier above its "toe". Seen whole, the first five are tunnels with coloured roofs, not the side of a mountain.
   - *Smallest fix:* one true border each: sea and black sand below map 1, the valley beyond map 2, more columns round map 3, the glacier rising behind map 4, distant striped hills round map 5.

7. **Visible cut edges in the scenery.** These are easy to see at TV size.
   - Cliffs end in dead-straight vertical slices on every open-air map (Rainbow Steps left of 5,5; Geyser Field round the first pool).
   - Rainbow rings are chopped off square by cliffs, and the dry channel cuts straight through the ring at 37,6.
   - The Geyser Field pools have square-cornered orange patches in the water. The Glacier's Toe pools have a muddy orange glow round blue ice water.
   - The Organ Cliffs pool (6 to 12, 16 to 17) shows a second, see-through pool shape laid over the first.
   - *Smallest fix:* round off the cliff ends, draw the rings after the cliffs, and take the warm glow off cold pools.

8. **No music of its own.** All six maps play the shared track `gl-mystery`, a mystery tune over the sunniest place in the game. Mathew's decision is that places have their own music.
   - *Smallest fix:* one bright theme for the place, a warmer version for the Heart, and set `A.music`.

## Minors

1. **At g110 the promise is out of date.** The last Lantern Night is over, but Hrefna still says "If the day ever comes when it's lit". Add a late version.
2. **Grumblecrust changes animal.** Standing, he is a two-horned, scaly beast, and the "asleep" picture has open eyes. As a bridge he is a hornless tortoise. The standing pictures are the known stand-ins, so this should clear when `uk-grum` and `uk-grumhot` arrive. Check that they match `made/grumbridge`.
3. **The boss fight has no lava.** Its background is the unfilled ground picture, so the lake is flat brown-black. Bake a version with lava.
4. **The steps at 32,14 on the Glacier's Toe look like a closed metal shutter.** So does the stair on the beach. Use stone or snow steps.
5. **Geysers look like flat blue flowers.** Nothing says "this will throw you", and buttercups are painted over the one at 44,22. Add steam, a bubble before it goes, and a clear space.
6. **Flowers and grass clash with other things.** Water runs over a lupin on the channel at 10,19, and Lee stands on a lupin at the Organ Cliffs entrance. See-through tufts are drawn over lupins.
7. **The Painted Hills ground picture is 1,514,992 bytes.** That is just over 1.5 MB, if a megabyte is a million bytes.
8. **Obsidian is explained too simply** (charm, and the black glass at 23,9). Fast cooling is only part of it: the lava is also very thick and full of silica, so crystals can't easily grow. Add "thick, sticky lava".
9. **The goal line often gives the answer away** ("Try the red wheel", "Shut the water off, then push the stone drum into the gap"). Give the aim first, and the answer only after a minute or a wrong try.
10. **The use prompt can vanish beside a wheel** if Lee is a little off centre and facing up or down. Turning to face it brings it back.
11. **Small pale dashes drift over sand, cliffs and lava.** They look like specks on the screen. Keep water glints on the water. This may be shared code.
12. **The builder's full test failed for me once.** At the Organ Cliffs wheel its key taps never turned Lee ("no way from 14,18 to 18,27"). The same part passed when run alone, so I read it as a fault in the test's short key press, not the game. Hold the key until Lee has turned.

## What I did and saw

1. **Breakers.** Parts 1 to 6 all played with real keys: 1, 2 and the start of 3 in one run, then 3, 4, 5 and 6 one at a time.
   - **g50:** the rope and sign stop him. **g110:** opens and starts properly, and the first puzzle works.
   - **Half way:** I saved and reloaded standing on the cooled crust, on the thin crust with rock sunk behind him, and on Grumblecrust's island. All were fine. Leaving to the beach and coming back kept the wheel.
   - **Other orders:** using the wheel before meeting Ketil starts his scene. "Not yet", shutting the water off again, and trying the bell before the rope all behave.
   - **Losing:** I forced the boss fight to a loss. It offers "try again" and restarts with full health.
   - The "never stuck" unit test passes at g51 and g110. No page errors in any run.
2. **The way.** Goal line and arrow are always there and right, apart from Major 3. See also Major 5.
3. **Looks.** All six maps compared side by side. Five of six are bright and open, and each has its own colour. The Heart is short and glowing, not gloomy. No halos on people. Majors 5 to 7 are the problem.
4. **People and words.** I read every line. Funny, clear, British, no repeats. Ketil's tea is a good running joke, and Hrefna is excellent. The Heimaey, geyser, column, ringing stone, sulphur, steam, thermocouple and hot spring facts agree with what I know.
5. **Story.** Nothing hints at Kade or anything later. The spring's trouble isn't explained early.
6. **Play.** The idea is taught, twisted (let the lava in) and combined. Four fights. On auto battle and auto timing I won all four first time; the boss left Lee at about 60% health, the clinkerbacks and moths at about 86%.
7. **Family rules.** Kept. Nothing frightening; Grumblecrust's ending is the best scene here.
8. **Sound and speed.** Music: Major 8. The other five ground pictures are under 1.5 MB.
9. **Privacy.** Nothing private in the place's text or its thread notes.

## What I could not check

- The whole place in one unbroken run, or a playthrough on the way from the real story: I started from set-up flags.
- Smoothness on a real TV or Xbox. This machine has no graphics card.
- A pad all the way through. With a pretend Xbox pad, walking and talking with A worked; pushing, menus and fights were not tried.
- Whether careless play loses. I only fought on auto, and my one loss was forced.
- How the music and sounds actually sound. I read which track plays; I didn't listen.
- Science facts against outside sources; I used my own knowledge.
- The final Grumblecrust pictures.

## Three changes that would make it most fun

1. **Show the magic.** Follow the water with the camera from wheel to lava, with a big burst of steam as the rock turns black, then the waterfall crashing down.
2. **Make geysers a toy.** Steam, a rumble, a proper launch high over the map with Charlee's ears flapping, and one hidden ledge that needs two in a row.
3. **Let Lee use the idea in the boss fight.** Grumblecrust heats up and glows every few turns; Squirt bottle or Frost spray makes him stiff again. Then he is beaten by the thing the whole place has taught.
