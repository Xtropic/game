# The House of a Thousand Mornings: audit, round 1

**FAIL.** No Blockers, 8 Majors, 14 Minors. (Commit 4c0fab13, played in Chromium with real keys, pictures at 1920x1080.)

It is sound underneath. I could not get stuck, no page errors appeared in any run, and the writing is warm and funny. It fails on how hard it is to find, how little thinking the puzzles need, an ending that is only told, and some broken-looking art.

SEEN = I saw it in the running game. READ = I only read it in the source.

## Majors, worst first

**1. Lee will probably never find it. SEEN.**
- Where: `gl-garden`, note at (29,10), way in at (31,8)/(31,9).
- What: The garden is walled. From its gate (14,20), the way to the note is 69 tiles, out round the west and north sides of the wall and down the far side. Nothing at the gate or half way round points there. The only thing that sends him is the note, which is at the far end, next to the entrance.
- Also: the note shows only as a sparkle on sand. There is no post and no cloth. The goal line still says "Go down the qanat", even after he has read the note. The builder's test starts at (28,9), beside the way in, so it never shows any of this.
- Fix: open a gap in the east wall at the end of the garden's own path, about (26,11), and put a visible post and note on that path, inside the garden. Add Azar's line in Sunmarch (already written in `docs/threads/palace.md`). `cities.py join morning` owns this patch.

**2. The puzzles solve themselves. SEEN.**
- Where: five of the six maps.
- What: I pressed every mirror once, mostly in backwards order, without looking at a beam. With the cart placed, the fountains off and the fights done, everything opened: Rooftops 1 and 2 presses, Oranges 2, Pools 3 (one is the wheel), Mirror Hall 4, Hall of Mornings 3. Every mirror starts wrong, has two settings, and never affects another. "Both at the same moment" is never a problem, because the two halves share nothing.
- Also: the goal line names the next mirror from the start ("Turn the mirror in the top right corner"). Only the Hall of Windows asks for thought.
- Fix: start some mirrors right, so pressing them all fails. Add one decoy mirror, and in the Mirror Hall one mirror that both halves need. Make the first goal line in each room name the aim ("Light the stone sun"), and give the exact mirror only after a few wrong turns.

**3. The ending is told, not shown. SEEN, a picture at every line.**
- Where: `gl-mm-dawn`, script `mm.dawn`.
- What: The text says the Simurgh opens her wings, the beam goes out over the dunes, camels stop, and Mahin comes down the stairs. On screen nothing moves or changes. Mahin and Parvaneh both speak, but neither is there. Lee is hidden behind the words. This is the reward for the whole place.
- Fix: stand Mahin and Parvaneh beside the medallion for the scene. Draw a new wide beam going up and out of the hall when `morning.dawn` is set. Then cut to the Rooftops with the beam running off along the road.

**4. Mahin looks broken. SEEN.**
- Where: Rooftops (6,17). `FOLK`, `mm-mahin`, hue 170.
- What: She is the first person he meets. Her robe is covered in square blue and yellow blotches, like a damaged picture. She is cut off flat at the thighs with no feet. She holds a compass, though every line says she has a spade.
- Fix: use a whole figure with feet and clean cloth. `rc-roya` already carries a spade, but see 5. Recolour by cloth area, not by a hue turn on near-orange cloth.

**5. Mahin and Golnar are people Lee has just passed. SEEN.**
- Where: `gl-garden` (18,12) and (13,12); Rooftops (6,17); Oranges (16,10).
- What: Star-reader Nasrin and Gardener Roya, both named recruits, stand in the garden next door. Mahin is Nasrin's figure and Golnar is Roya's. Golnar's dress is even the same peach, with odd green outlines and green sandals. Both are gardeners, so she reads as the same woman with a new name.
- Fix: use generic Sunmarch townspeople for both, or at least properly different clothes. Farid (Old Kaveh's figure) and Parvaneh (Shirin's) are recoloured cleanly, but share faces with two more recruits from the same town.

**6. The walls and pillars look torn and muddled. SEEN.**
- Where: all six maps. Worst are the six pillars in `gl-mm-dawn`, such as (21,27) and (28,27).
- What: The pillars look like lumps of red meat with a scrap of tile stuck on. Side walls lose their tile band and turn into jagged white, teal or green slivers. The bottom walls are a ragged line. A palace should have straight walls.
- Fix: draw the pillars as a prop (a round or square tiled column). On side walls, draw the band straight or leave it off. Turn the wobble off for this place.

**7. Six colours of one room. SEEN, all maps side by side.**
- What: It is bright and all open air, so that rule passes, and each map has its own colour. But every map has the same star-and-cross floor at the same size, the same arched wall, the same sand with the same domes, and often the same four carpets. The Still Pools and the Mirror Hall are both blue-and-white star floors. The Mirror Hall has no mirrors on its walls, though the words promise "ten thousand pieces" and "a hundred Lees".
- Fix: change the floor in three maps (plain stone with a tiled edge for the Oranges, large plain marble in the Mirror Hall, one big carpet pattern in the Windows). Put glittering mirror panels on the Mirror Hall's walls. Use the carpets once.

**8. Careless play can't lose a fight. SEEN.**
- What: In all five fights I picked the first move every time, with auto timing off and no attempt at timing. I won all five first time, with Lee ending on 38 to 43 health out of 57. The guardian took 28 presses. Mathew wants fights "losable with careless play".
- Caution: this was at level 11, the level the builder's test uses. I don't know Lee's true level at g61. Check that first.
- Fix: raise the guardian's health and damage, and make her dazzle matter unless he blocks. Lift the other four slightly.

## Minors

1. **The fountain rule is broken on the same screen. SEEN.** In the Hall of Mornings the first beam goes straight through the left pool's fountain (14,26). The right one (36,26) "breaks up the beam". Fix: remove the left jet, or block the beam there.
2. **Lee pockets old things. READ.** Mahin's one rule is "We put things back where they belong". Then he keeps a purse from "about the year 1300" (Pools 41,27) and coins holding up a bench (Windows 40,26). This is close to the tomb-robbing you ruled out. Fix: make them a gift with a note, like Golnar's oranges, or let him hand the purse to Mahin for a reward.
3. **Her light stops short of her. SEEN.** The words say it "falls on her own feathers", but the beam ends at (30,14), well to her right. Fix: run it to the medallion.
4. **The way in looks pasted on. SEEN.** A hard-edged pale rectangle lies over the dunes at (28 to 34, 8 to 9), with a smudged arrow. Fix: blend the edges.
5. **The gate toast is wrong if he turns the mirror before talking to Mahin. SEEN.** It says "The cedar door swings open", but the rope still blocks him. Fix: hold the first mirror until she has asked.
6. **Mahin's hint goes stale. READ.** She says "send it down to the stone sun" until the whole place is finished. Fix: add a line for after the gate and one for after the stairs.
7. **The Windows goal line can mislead. SEEN.** With gold glass in and the first mirror (23,16) sending light up, it still points to the lower mirror (23,24). Fix: add a line for that case.
8. **Lee arrives half hidden behind the lift on the roof. SEEN.** Fix: land him at (9,19).
9. **The Court's "marked stone" has a moon on it. SEEN.** Everything else here is suns. Fix: use a sun plate.
10. **Parvaneh is "hanging from a rope, upside down". SEEN.** The picture stands upright on the floor with a long pole. Fix: "standing on one leg on a ladder", or similar.
11. **The second tea urn (Windows 38,9) does nothing. READ.** The one in the Pools is a rest. Fix: make it work or remove it.
12. **Domes sit on square-cut strips of sand, some across the wall tiles. SEEN,** for example top of the Oranges (12,0). Fix: soften the strip, and keep them off the walls.
13. **Two facts need a nudge. READ.** ORANGE reached Persian from Sanskrit, so "came through us" is truer than "came from us". "A little bit of me goes in" should be "a little bit of light that bounced off me goes in".
14. **The Simurgh is stand-in art, as you said. SEEN.** Her face is a grey smudge lost in a wing, and the back wing doesn't join on. It is the most urgent picture to replace.

## What I did for each heading

1. **Breakers: good.** I left the Rooftops half way and came back: progress kept. I jammed the cart in a corner: leaving and returning puts it back. I reloaded with the cart half way, and again after solving: all kept. I turned solved mirrors: they stay put. I lost a fight on purpose (health forced to 1): "Press Enter to try again", full health. I said no to Mahin, the kitten and the Simurgh, then came back to each. The lift works both ways and is dead until the end. The builder's six parts and the unit test (622 situations) pass. I also finished the last map at g108.
2. **The way.** Inside, it is clear, almost too clear. Outside, see Major 1.
3. **Looks.** I looked at all six maps whole and close up. The surroundings are right: dunes, no clouds. No text ran off the screen.
4. **Words.** I read every line. British English, short and funny. Hodhod is the best thing here.
5. **Story.** Nothing hints at Kade, and the well is left alone. The grey-ship lines change with the stage (READ).
6. **Play.** Walking is under 5 minutes in all, so thinking has to carry it, and at the moment it doesn't.
7. **Family rules: good.** No family member fights. Nothing is frightening, and nothing looks copied.
8. **Sound and speed.** `gl-mornings` is the chosen track. The ground pictures are 0.69 to 1.02 MB.
9. **Privacy: good.** I found nothing private in this place's source and thread files.

## What I could not check
- The sound itself, and real speed: this machine has no graphics card.
- A real Xbox pad. I used the keyboard.
- Lee's true level and party at g61.
- The later grey-ship lines and the late fights other than the Simurgh, in play.
- Saving through the menu. I reloaded from the game's autosave instead.
- Catching the wild critter in the Court of Oranges.

## Three changes that would make it most fun
1. **Show the second sunrise.** One beam running back through every room he lit, out over the dunes, with Mahin, Golnar, Farid and Parvaneh there to see it.
2. **Give him one real puzzle.** Make the Mirror Hall need a mirror that serves both halves, so he has a proper "aha".
3. **Make the mirrors play back.** Let Lee catch the beam and flash it: dazzle the glint cats into chasing it, or turn the Simurgh's light during the fight as well as before it.

Pictures and scripts are in `/tmp/claude-0/s/959416518963/scratchpad/audit-morning/`: `m.jpg` (all six maps), `close.jpg` (Mahin, Golnar, a pillar), `e.jpg` (the ending), `w.jpg` (the way in), `dumb.mjs` (every mirror once), `fights.mjs` (careless fights).
