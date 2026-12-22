# The Rainbow Kettle: audit round 2 (worktree at d9afe592)

**FAIL.** No Blockers, 3 Majors, 12 Minors. The place plays from end to end, and most of round 1 is fixed. It fails on one optional puzzle that can be walked round, and on pictures added or newly shown by the fixes that look like flat stickers.

## Round 1's Majors, checked again

| Round 1 | Now |
|---|---|
| 1. Hrefna joins at once and is contradicted | **Fixed.** She hands the bell to Ketil on screen, and his later lines agree. The grey-ship lines moved to Orri, Unn and Ketil. I heard the ending at g51 with and without `chair.nan`, and the g110 version of her promise. One stale Ketil line is left (Minor 2). |
| 2. Nobody sends Lee | **Fixed in this place.** There is a notice, and a greeting for each case. The notice is only a sparkle (Minor 1). The chiefs' own lines are the story writer's. |
| 3. Arrow sends Lee backwards after the geyser | **Mostly fixed.** It is still wrong until he takes one step (Minor 3). |
| 4. Results happen off screen | **Mostly fixed.** The camera now goes to look. The change has already happened when it arrives (Minor 4), and in the Heart it shows an ugly picture (Major 3). |
| 5. Hard to tell where Lee can walk | **Fixed.** Floors are clearly brighter than cliff tops on the open-air maps. |
| 6. Nothing real round the maps | **Not properly fixed.** See Major 2. |
| 7. Cut edges in the scenery | **Mostly fixed.** Pools and cold water are much better. A few cuts remain (Minor 5). |
| 8. No music of its own | **Fixed in the code.** `gl-kettle` outside, `gl-kettle-heart` inside. I didn't listen to them. |

## Majors, worst first

1. **The warm-stone puzzle on the Glacier's Toe does nothing: Lee can walk round the ice.** `gl-uk-frost`, ice wall at 28,4; hat at 30,2.
   - The nook is open to the big room along row 3. The ice is a slab standing in open snow.
   - *See it:* get past the first ice wall, don't touch the warm stone, and walk 34,3 then 32,3 then 31,2. I did this with real keys and got the hat with `set.kettle-hotstone` unset.
   - A child who does push the stone ten tiles gets a "little room" he could already walk into. This spoils a secret and one of the brief's smaller interactions.
   - *Smallest fix:* make 30,3 to 32,3 cliff, so the ice is the only way in. Add a test that the hat can't be reached until the stone is in place.

2. **What lies round three maps is now flat stickers, not a landscape.** `adv_kettle.py`, the block "what is really round each map".
   - **Glacier's Toe:** grey-blue triangles with ruler-straight bottoms lie on the ice (`made/snowpeak`). Two are in view as Lee walks in, one of them behind the goal line.
   - **Painted Hills:** twelve near-identical striped triangles (`made/farhill`), in rows along the top and bottom and two at the left. They look like party hats, and one overlaps a pool at the bottom right.
   - **Geyser Field:** houses about as tall as Lee stand on the meadow just below the clinkerbacks' hollow (`emberglen/turfhouse`, row 31). They read as dolls' houses, not a valley far below.
   - *See it:* the way in to maps 4 and 5, and 12,28 on map 2.
   - *Smallest fix:* take these three sets out. If there is time, use one wide band along the edge for each: a ridge with a soft foot fading into the ground. Plain ground is better than what is there. The sea by the Rainbow Steps and the extra columns are fine.

3. **The big moment in the Heart shows a blue rectangle hanging on a wall.** `gl-uk-heart`, `made/icefall` at 43.2,12, seen when the red wheel at 12,21 is turned.
   - The words say half the wall lets go and a river drops into the tank on the east island. The camera shows a flat blue box with a straight top, sticking up above the cliff. It stops short of the lava, and no tank is in view.
   - The Glacier's Toe waterfall (10.6,16) uses the same picture and has the same straight top edge.
   - This was there before, off screen. The new camera move puts it in the middle of the TV.
   - *Smallest fix:* give the fall a ragged top set into the cliff and a soft foot, and keep it inside the cliff face. In the Heart, aim the camera about halfway between the fall and the tank (near 42,16) so both are seen.

## Minors

1. **The notice has no picture.** `gl-emberglen` 31,10 is a bare sparkle by a house corner. Draw a board with paper on it. After he reads it, only a passing message remembers it; no goal line does.
2. **Ketil in the Heart is out of date after the bell.** At 29,9 he still says "You PATTED him... Go on! Over his back! I'll come round when I've stopped shaking", though he has just been given the bell. He also speaks at the bell while his figure is across the lake. Move him beside the bell once `kettle.done` is set, with a new line.
3. **The arrow points back over the pool until Lee takes a step.** `gl-uk-throat`, landing at 45,23, if any geyser has already been explained. It stayed wrong for 2.5 seconds while he stood still, and one step put it right. Set `kettle.thrown` in the geyser's own step. The builder's picture `10-thrown` shows it.
4. **The camera arrives after the lava has set, and "HISSSSS!" comes after it has gone home.** The flag is set before `gaze`. Move the camera, then set the flag, then hiss, then come back.
5. **Cliff pieces with cut edges.** A strip at the top left of the Rainbow Steps ends in a dead-straight line beside the way in. Another starts from nothing at the right edge of the Geyser Field, by 47,20. The cliff right of the snow stair (35,14) is sliced square.
6. **Rainbow colours are painted over the cliff faces** on the Rainbow Steps, so rock looks like tinted glass. Keep the rings to level ground.
7. **Geysers still look like flat blue flowers.** There is faint steam now, but nothing says "this will throw you".
8. **Steam is made of hard-edged see-through discs.** It looks like bubbles, most of all over Grumblecrust's back. This may be shared code.
9. **"The way Old Salt showed him" refers to something I couldn't find.** I searched the story file for the phrase and for "knot", and found no such lesson. Change it to "the way sailors do".
10. **Goal lines still give answers away** ("Push the stone drum into the gap in the channel").
11. **Grumblecrust changes animal.** Two horns standing, a tortoise as a bridge. The standing pictures are known stand-ins; check they match when the new ones arrive.
12. **The pressure plate for the warm stone has a moon on it** (`gl-uk-frost` 28,6), which means nothing here. Use a flame or a drip. The same plate marks the drum's gap on the Organ Cliffs.

## What I did and saw

1. **Breakers.** All six parts passed with real keys, one part at a time.
   - g50: the rope and sign stop him. g110: opens and starts properly.
   - "Not yet", leaving half way and coming back, and shutting the water off again all behave.
   - Save and reload worked on the cooled crust, on the thin crust, and on Grumblecrust's island.
   - I forced the boss fight to a loss: it offers a retry with full health.
   - The lift works both ways, and the story stage didn't move.
   - The "never trapped" unit test passes at both stages. It doesn't catch Major 1, because that is a way through, not a trap.
2. **The way.** Apart from Minor 3, the goal lines I saw were right.
3. **Looks.** I put all six ground pictures and about 60 screenshots side by side. Five of six maps are bright and open, each with its own colour. The Heart is short and glowing. No halos on people.
4. **People and words.** I read every line in the content file. Clear, British and funny, with no two people alike. The facts agree with what I know, and the obsidian line is now right.
5. **Story.** Nothing hints at Kade or later events. The cooling spring isn't explained early.
6. **Play.** Taught, twisted, combined. Four fights, each won first time on auto in 21 to 41 seconds. Lee was at 76% health after the boss.
7. **Family rules.** Kept. Nothing frightening.
8. **Sound and speed.** All six ground pictures are under 1.5 MB; the largest is 1,132,242 bytes.
9. **Privacy.** A search of the content, art and thread files for names, addresses and private paths found nothing.

## What I could not check

- The whole place in one unbroken run, or arriving from the real story. I started each part from set-up flags.
- How the music sounds, and smoothness on a real TV. This machine has no graphics card.
- An Xbox pad. I didn't repeat round 1's short pad test.
- Whether careless play loses. My fights were on auto and the loss was forced.
- Facts against outside sources, and the final Grumblecrust pictures.
- My extra ending script twice stopped at the Party page after Hrefna joined. The builder's test and the earlier auditor's script both get through it, so I read it as my script's fault.

## Three changes that would make it most fun

1. **Let Lee see the lava turn.** Camera first, then the water arriving, a burst of steam, and the rock going black in front of him.
2. **Make geysers a toy.** A rumble, a swelling bubble, a high launch with Charlee's ears flapping, and one hidden ledge that needs two in a row.
3. **Use the idea in the boss fight.** Grumblecrust heats up and glows every few turns, and Squirt bottle or Frost spray makes him stiff again.
