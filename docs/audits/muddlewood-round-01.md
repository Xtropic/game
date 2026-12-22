# The Muddlewood, audit round 1: FAIL

**0 Blockers, 5 Majors, 14 Minors.** Commit 07e6fbd, the ready-made build. I found nowhere to get stuck, and the words are good. It fails on what Lee sees and does: the treetops look like a wooden floor, the guardian's entrance is off the screen, and several things aren't what the words say they are.

Content is in `tools/godlee/adv_muddlewood.py` unless another file is named. Tiles are x,y. Pictures are in `test-results/` (not committed), mostly starting `adventure-muddlewood-`.

## Majors

**M1. The Treetop Ropes doesn't look like treetops.** `gl-mw-ropes`, the whole map.
- *See it:* `12-ropes.jpg`, `13-treehouse.jpg`, `look-house.jpg`, `look-onbridge.jpg`. It is a brown plank floor in a wood. The trees round it stand on trunks, with shadows on the planks and grass beside them. There are no edges, no rails, no ropes and no drop. The "rope bridge" is a log raft lying on the floor, and its end lies over the treehouse deck.
- *Why it matters:* Mathew asked for climbing through the treetops as the main thing to do. This is also the only brown map of the six.
- *Fix:* use leafy crowns with no trunks or shadows round the decks, or sky and a far-off forest floor below. Give the decks an edge and a rope rail. Draw a real rope bridge, one for each direction.

**M2. Bramblebeard's entrance, and the giant tree, are off the screen.** `gl-mw-oak`, the "met" scene, area 16-28,22-28.
- *See it:* walk in from the south. The scene stops Lee at 21,28: "In the middle of the wood stands the biggest tree Lee has ever seen... An enormous old badger is standing guard." The screen shows a bit of mossy tail in the top left corner, and no tree. Pictures: `aug60-met-00.jpg`, `-02`, `-04`. The tree is never seen properly: near it, he sees mostly trunk (`look-bigoak.jpg`).
- *Fix:* use the new `look` step, as Thrum's scene now does. Slide to the oak (about 22,8), then to the badger (about 13,24), then back to Lee.

**M3. Things aren't what the words say.** Lee will notice each of these.
- "A boy catching leaves" is a **girl** with bunches (`gl-mw-gate` 20,9, `au-boy.jpg`). Call her a girl, or use a boy's figure.
- "Three round balls of prickles" are three smooth **fox cubs** (`gl-mw-signs`, the hogs fight, `au-hogs.jpg`). Change the words to suit cubs, or add prickles.
- "A round iron stove" on the treehouse porch is an open **campfire on a wooden floor** (`gl-mw-ropes` 24,12). Draw a stove.
- In the Signpost Muddle's dead ends there is no bush, no hat, no bench, no plaque and no frying pan: only a sparkle (`au-wrong1.jpg` to `au-wrong4.jpg`). These are the rewards for a wrong turn, so draw one thing in each.

**M4. There is very little bouncing, and no climbing.** `gl-mw-dell`, `gl-mw-ropes`.
- *See it:* the way through the Dell is four bounces and the purple cap: five presses of one button. The builder's own run, with the frogs detour, walks 37 tiles there. In the Ropes, Lee walks, turns a wheel and rides a basket. All six maps together are about 790 tiles, some two minutes at a run, not counting talk, fights and thinking.
- The listening puzzle also asks for nothing. The words say "It's to the left", and every wrong hop has a yellow toadstool back.
- *Fix:* put toadstools in the other maps too, and in the Ropes put bouncy branches, ladders and slides between decks at different heights. In the Dell, let him bounce for something: a jar on a high branch, a cap that sinks if he waits, or two caps in a row.

**M5. Trees are sliced off in straight lines, on nearly every screen.** The ground pictures of the wooded maps.
- *See it:* `02-fox.jpg` (right of the middle), `04-badger.jpg`, `au-wrong4.jpg`, `17-glade.jpg`. Tree tops end in a dead straight upright edge. These trees are also flat, jagged shapes, next to softly painted ones.
- *Why:* they are in the finished ground picture. The woods are painted by the shared code in `tools/godlee/collage.py`, near line 668. I didn't trace the exact cause.
- *Fix:* give the big crowns a wider canvas, so the sides aren't cut. It is probably the same fault in any adventure place with woods.

## Minors

1. **Psst loses his name.** After "Psst the whisperling joins!" the game asks what to call him, and pressing A quickly made mine "Pudding", then "Thimble". Set `named.gl-psst`, as was done for Pardon.
2. **The whisperlings are never seen being found.** They "come creeping out" and hold up spectacles "as big as a bicycle", but the screen shows only eyes in leaves (`aug60-found-06.jpg`). This is the heart of the story. Show three whisperlings and the spectacles (`mwspecs` is already painted).
3. **Whisperlings and acorn loopers use the same figure:** a ring-tailed lemur. Lee fights two, then is asked to be kind to three. `mw-critter` is already in the pictures-wanted list.
4. **If Lee walks out after helping Bramblebeard, the quest waits.** The slide takes him to the gate, Twig isn't there, and the goal sends him all the way back to the oak (about 180 tiles to the Glade, then the oak). Let the ending also start at the gate once the treasure is found.
5. **Lee is hidden behind Bramblebeard** at the oak's little door, 21,11, while the badger is by the oak (`aug60-door.jpg`). Move the door, or make the badger see-through.
6. **Bramblebeard's promise is out of date after the war.** At g110 he still says "if you ever light a lamp because you need somebody". Read in the source. Zimba now has a version for later.
7. **Nobody sends him yet.** In the orchard the goal is still the main story, and only a signpost on the far east side shows the way in. Wren's lines are waiting for the story writer.
8. **"A tree worth drumming on is a BIG tree" isn't right.** Woodpeckers choose wood that rings: dead or hollow. Try "a tree that rings like a bell".
9. **"There they are, all three"** is wrong if Psst has already gone to the lighthouse.
10. **The goal gives away the first log.** `gl-mw-oak`: "Knock on a hollow log!" comes with a needle pointing at the right-hand one. Drop the needle until he has knocked on one.
11. **The hide-and-seek can be done by trying every pile.** All six sparkle and a wrong one costs nothing. Only let a sparkle show close up.
12. **Hazel "who listens to owls" is holding a guitar,** and there is no owl to see.
13. **Bramblebeard's shadow ends in a hard straight edge** (`21-knock.jpg`, `25-friend.jpg`). His feet also stand beside the shadow, not on it.
14. **The music is `gl-mystery` everywhere,** in the woods and at the oak. It is the tune the Gurgles and the Humdrums use. A bright autumn wood deserves its own.

## The nine checks

1. **Breakers: none found.** I saved and loaded on all four lower decks with the bridge both ways, on the bridge itself both ways, on the high deck, on all five toadstool islands, beside the badger in all three places, and half way through hide and seek. Each time he could go on. I also tried going in before Greyford has its colour (he stays put), leaving without asking Twig (he is told to ask), "Not yet", every wrong path, and leaving half way and coming back. After the ending he can go back in. The unit test passes: 1,460 situations. One page error came up, once: "Cannot read properties of null (reading 'alphaMode')", in a run where I reloaded the page about 20 times. I didn't find the cause.
2. **The way:** clear. The arrows can be read from their shape, wrong ways are short, and the goal line keeps up. Much of each map is solid trees: only about 20 to 45 tiles in every hundred can be walked on.
3. **Looks:** side by side the six maps are clearly different and bright: gold, pink, teal, yellow and brown, violet, crimson. All are in the open air. The Glade is evening, but not gloomy.
4. **People and words:** I read every line in the source. British English, short, warm, and the best jokes are Twig's. The facts are true, from my own knowledge, apart from Minor 8.
5. **Story:** no spoilers, and nothing about Kade. The three people's grey-ship lines change at g33, g40, g72 and g108, and I saw them all.
6. **Play:** the signs are the best puzzle: a real idea, taught and then tested. The badger and the logs come next. I got bored in the Dell and the Ropes. The builder's runs won every fight on auto battle with auto timing, against Lee at level 3: the pups in 28 seconds and Bramblebeard in 52.
7. **Family rules:** kept. Nothing frightening. Nothing I recognised as copied.
8. **Sound and speed:** ground pictures are 0.45 to 0.61 MB.
9. **Privacy:** nothing private in the place's source, notes or file names.

**The late game:** at g60 and g110 I played from the Glade to the end. Psst joined, Bramblebeard was helped, Lee bounced home, and Barnaby Twig joined the lighthouse.

## What I could not check

- Music and sounds by ear, or speed on a real TV with a real Xbox pad. I used the keyboard.
- **Losing a fight.** I tried to lose to Bramblebeard, but auto timing and Charlee kept Lee going, so I never saw the retry.
- The whole wood in one sitting. I ran the builder's six parts separately and started my own runs part-way with flags set. In my late-game runs I cut the enemies' health.
- The middle of a bounce. My picture was taken after landing.
- Twig and Psst fighting beside Lee.

My scripts are `tests/e2e/audit-*.mjs`, uncommitted. Some print FAIL because of mistakes in my own steps.

## The three changes that would make it most fun

1. **Make the Ropes a real treetop playground.** Decks at different heights over a deep golden drop, a bridge that swings while he watches, branches that fling him up, and slides down.
2. **Let the toadstools be the way about everywhere.** Put one or two in each map: over a hedge in the Signpost Muddle, up to a lantern in the Glade, and over Bramblebeard's head at the oak.
3. **Give the whisperlings their moment.** Three of them pop out and hold up the giant spectacles, then ride along on Charlee whispering "psst, this way" until they climb onto Bramblebeard's back.
