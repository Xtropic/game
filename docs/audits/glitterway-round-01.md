# The Glitterway, audit round 1

**FAIL.** No Blockers, 7 Majors, 14 Minors. Build audited: `c8a23e7` on `cloud/adv-ice`.

It is solid to play: I could not get Lee stuck, and the story, the jokes and the snoring guardian are good. It fails on how it looks and on fight hints that aren't true.

## Majors
1. **The Clear Hall is not a hall of clear ice.** `gl-gw-old`, stand at 21,12. The mammoth is a flat blue panel set into a brown rock bank, on yellow, pebbly ground. It looks like a desert canyon. Mathew asked for a glowing hall of clear ice with the sun shining through, and this is the sight the whole journey leads to. The sunbeams on the floor also start and stop at hard straight edges.
   *Fix:* make the walls and caps near her clear blue ice, make the floor frosted ice or snow, and keep brown permafrost only by the entrance, where Lee explains it. Fade the sides of `made/sunbeams`.
2. **The boss hint is false, and so is the beetles' hint.** The Grumble fight says "He's dripping wet from the thaw. What does Frost spray do to wet things?" I started that fight and read every fighter's state: he isn't wet, so by the rules Frost spray can't set off Flash Freeze. The rime beetles are said to be "soaking wet", and the frostmoths "cold already". Neither has a starting state in its battle file. A child who follows the hint gets nothing. This is also the "thinking" half of the guardian fight.
   *Fix:* the battle rules have a `states` field on each fighter, but I didn't test whether a fight can start with it set. If it can, start them wet or cold. Otherwise change the words to "Soak him first, then...". `src/battle` belongs to another session.
3. **The open-air maps still look like cave maps.** On all five upper maps the floor is a cave-shaped patch with a wall along the top, and outside it is blank pale ground with the same few spikes, trees or flowers scattered about. On the south and side edges only a thin coloured line stops Lee, so it looks as if he could walk out. Rock walls end in dead straight vertical cuts (`gl-gw-garden` around the hat ledge at 47,4 and the sledge room; `gl-gw-drip` at 9,3; `gl-gw-grumble` at 37,18). By the hat, about half the screen is empty. The colours do differ well from map to map, but nothing says "on top of a huge glacier".
   *Fix:* give the edges a snow bank, a crevasse or a drop to blue ice. Round off the cut walls. Put distant peaks, ice ridges and crevasses in the empty parts.
4. **Pop-up messages can hardly be read.** They are small white letters with no backing, over white, pink or cream ground. See "Got the paddle!", "Welcome, Pudding!", and "Turn off the great steam wheel" in the Clear Hall. The lesson "New: ice! Walk onto it and you'll slide" and the thin ice warning come the same way.
   *Fix:* put the goal line's dark box behind `toastLabel` in `src/world/exploreScene.ts`. This helps every bright place.
5. **Charlee ends up under the ice floe.** `gl-gw-drip`: ride the floe west and stand still at 9,5. Charlee shows faintly through the ice below the slab, as if under water, and stays there until Lee walks on. Seen in two separate runs. It could upset a small child.
   *Fix:* after a ride, put followers on the land side of Lee (the end of `glideOn`), or draw the floe behind them.
6. **Old Grumble stands on a measuring pole, in the wrong place.** `gl-gw-mouth` 26,19, after finishing. The first pole is on the same tile, so its foot sticks out under his hoof. The words say he is "just outside Nergui's ger" with a plate of cheese beside him. The ger is about 14 tiles west, and there is no plate.
   *Fix:* move him beside the ger, on a free tile, and add the plate or cut the sentence.
7. **The ice cutter wears a thin robe and open sandals in the snow.** `gl-gw-mouth` 30,23. He is a re-dressed Cloudspire man. Re-using figures is allowed, but his clothes should change for the land. Tuya's bare legs at `gl-frostmoor` 24,2 are a smaller case.
   *Fix:* use a figure in a coat and boots.

## Minors
8. **The end doesn't fit the way out.** Lee says Sarnai went home "the quick way, down the other side". Her quick way is the sledge run, and it lands at the same glacier foot, below Grumble. So she left him and came out by the same camp. *Fix:* cut "down the other side" and give one kind reason why she couldn't go back.
9. **Ice core fact.** "What the air was like before anybody was here to breathe it" is too strong: people of some kind were already alive when even very old core ice formed. *Fix:* "what the air was like thousands of years ago". Also, each layer is a year's snow, not only "one winter's".
10. **Glacier speed.** Twelve centimetres a day is not "a gallop" for a glacier, as many go faster. *Fix:* "For Old Creaker, that's a gallop!"
11. **Buttercups.** Lee says "we know there were buttercups *here*" from other mammoths' stomachs. *Fix:* "where mammoths lived".
12. **"Three weeks".** Grumble has always been asleep for three weeks, even when the place is first visited at g100 or g110. *Fix:* "for weeks and weeks".
13. **Nergui is in several places at once.** Once she is cold, his conditions put him in the Flower Field, the Green Spring and the Clear Hall together, still chatting. *Fix:* hide each one when the next appears.
14. **Lines that go stale once Nergui has joined.** Tuya still says he "just keeps smiling at his soup", and his door still says "GONE TO WATCH THE GLACIER". *Fix:* one new line each.
15. **The small mossroller gets two names.** The message says "Roly the mossroller joins!", then the game asks for a name and says "Welcome, Pudding!" *Fix:* "A mossroller joins!"
16. **The Sunny Slides look like a beach.** `gl-gw-halls`: the "gold snow" is flat beige, like sand. *Fix:* whiter snow with gold light on it.
17. **The biggest frozen waterfall is small.** It is said to be "as tall as the lighthouse" but is about four tiles high (`gl-gw-drip` 37,2). *Fix:* paint it much taller, or change the words.
18. **Mechanical look to the pieces.** The large frost flowers, the ice spikes and the route stones are the same few shapes at the same angle many times over. *Fix:* mirror them, vary the sizes, overlap them in clumps.
19. **The first view is dull.** Lee arrives at 22,26 to trees and empty snow, with no glacier, door or Nergui in sight. *Fix:* start him nearer, or lift the camera (`m.lift`).
20. **The way in doesn't stand out in the camp.** The path runs between flat placeholder trees, and the goal line there is still the main story's. Only Tuya points to it. *Fix:* a painted signpost or a glimpse of blue ice at 22,0.
21. **The builder's test failed once.** Part 1 stopped with "never got to 30,23" (the ice cutter) while two parts ran together. It passed when run again, and walking there by hand was fine, so I think it is the test, not the game.

## What I did and saw
- **Breakers.** The Glitterway unit tests pass (5). I ran the builder's play-through in its six parts: all pass except the one failure in 21. In my own scripts I tried:
  - *Ice:* diagonal steps on to it, two, three and opposite keys at once, holding a direction, saving and reloading in the middle of a slide pool and on the frozen gap.
  - *Sledge:* pushing it against a boulder, and reloading while standing on its starting tile. Lee is moved aside.
  - *Thin ice:* turning back half way, and reloading half way. He can always get up to the ledge.
  - *Wheels:* melting the lake from the far shore.
  - *Leaving:* walking out at g67, a stage when the way in is closed.
  - *Fights:* losing to Old Grumble gives a fair retry.
  - *After the end:* the sledge ride works again.

  No trap and no console errors in any of these.
- **Stages.** Tuya and the way in are there at g64, g65, g100, g105 and g110. At g67 she is gone and the path gives a kind "Not now". I did not look before g64, but the condition leaves those stages out.
- **Size.** Six maps, about 74 screens by area, much of it ground Lee can't reach. All six are bright and in the open air.
- **Play.** Shortest answers for the seven ice rooms: 5, 9, 10, 13, 11, 14 and 17 moves. It teaches, twists and combines well, and a route stone gives a clue or the whole way. Four set fights, plus chance meetings in the Flower Field. With the test's level 23 Lee, the three smaller fights took 15 to 21 seconds each on auto.
- **Words and facts.** I read every line in the content file. Apart from 9 to 11 the science is right: ice creeping, blue ice, floating, glacier mice, the rock table, frost flowers, falling cold air, goggles, coats, ears, tusks, permafrost and the aurora. The mammoth stays where she is and isn't brought back.
- **Story and family.** Nothing hints at what comes later or about Kade. No family member is in the place. The four story answers are there, but the lines marked for the story writer are not in the main story yet.
- **Speed and files.** Every ground picture is under 0.7 MB. The largest sheet is 1.4 MB.

## Not checked
- The music and sound by ear: I only saw that the track exists and is set for the place.
- Speed on a real TV or Xbox, and playing with a pad.
- One unbroken play-through from camp to end: it was played in parts, with story flags set between them.
- Fights at the level Lee will really be at g64, and with his friends along. I also did not play the easier versions.
- The later-stage talk on screen for the ice cutter, Nergui and Grumble: I read those lines but didn't open them in the game.
- Losing the three smaller fights, and saving in the middle of a floe ride.
- Pushing the sledge into every wrong place in the browser: the unit test covers that.
- A privacy search of all the files on the branch, beyond this place's own content.

## Three changes that would make it most fun
1. **Make the Clear Hall a real "wow".** Lee slides the last stretch on glass-clear ice, light rippling over everything, and she comes slowly into view as the camera pulls back.
2. **Let Lee steer Sarnai's sledge home.** The ride is a few lines of text now. Make it a 30 second run past the falls and the flowers, with coins to catch and no way to lose. The mine cart code may be a start.
3. **Skate with somebody.** Add a skating pond with a silly timed lap against Nergui, who falls down a hole and still wins, or let Old Grumble slide too and bump things loose.
