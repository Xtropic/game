# Audit: Frostmoor, round 2 (old camp, Winter Market, Ring Camp, 12 rooms)

**FAIL: 0 Blockers, 2 Majors, 11 Minors.**

This is much better than round 1. The gers look like gers, the pens have animals and the goat chase is fun. Both quests run from start to end. Two story faults remain, and both have small fixes.

## Is round 1 really fixed?

| Round 1 finding | Now |
|---|---|
| 1 Blocker: Nomin repeats a finished job | **Fixed.** Choosing the first option every time now reaches the string question. Batu still offers "I'm on it" and "Just chat", but only while a step belongs to someone else. |
| 2 Story path not obvious | **Fixed.** The goal line and the needle work in both districts at g64 and g65. After Oyun, the line says to look at the ger doors. |
| 3 No herds | **Fixed.** Yaks and goats are there, and Enkhee's horses are "up on the hill". |
| 4 Gers not like gers | **Fixed outside.** Inside they are still square plank rooms, but the corners joke is gone. See Minor 11. |
| 5 "Hold your dog" the wrong way round | **Fixed.** |
| 6 Coloured skin, sandals | **Skin fixed** on everyone I saw. Some sandals remain. See Minor 9. |
| 7 Dark rooms | **Fixed.** All 12 rooms are clear. |
| 8 Pixel Aslak | **Fixed.** |
| 9 Rough paths beside Oyun | **Fixed.** They are smooth curves with soft edges. |

## Majors

**1. Temur thanks Lee for finding the hounds before Lee has found them.**
- **Where:** `tools/godlee/quests.py` line 158, `id="temur"`; map `gl-frostmoor`, tile 3,18.
- **See it:** At g64, talk to Oyun, who says every sled-hound is gone. Take the west path towards the Ring Camp. Temur stands beside the signpost with two dogs. He says, "You found my sled-hounds! Every one, even Tumble," then "The hounds have Grandmother Oyun", and joins.
- **Why it matters:** The goal on the screen is still to find out which way the hounds went. It tells a child the story is over, and gives away how it ends. The line is older than this build, but the new path now leads straight to him.
- **Also:** By the data he is there at g67, in the sad scene, if he hasn't joined yet.
- **Fix:** Change `flag="glOyun"` to `flag="glHounds"`. He then appears when Lee can next visit, at g100.

**2. A child following the story is never told the town is there until the night before the last battle.**
- **Where:** `gl-frostmoor` at g64 and g65; the two signposts at about 14,5 and 2,18; `sent()` in `city_frostmoor.py`.
- **See it:**
  - Nobody in the old camp mentions the Winter Market or the Ring Camp at g64 or g65.
  - Both signposts are blank arrows. I faced each one and pressed Enter, and nothing happened.
  - With the closer camera, neither way out shows from the fire.
  - The goal line sends Lee to a ger door and then east.
- **Oyun's sending scene comes too late:** It is set for g68, g69 and g100 on. But `frostEnd` sets g69 at the lighthouse and runs straight on into `toVisit`, which sets g70. I finished the g67 scene and landed at g70. So Lee can first hear it at g100, when his goal line reads "The night before the battle".
- **Fix, two small parts:**
  - Make the signposts speak and show a glint: "UP: THE WINTER MARKET. Hot dumplings." and "LEFT: THE RING CAMP. Mind the goat."
  - Give Oyun one line at the end of her g64 talk: "If you're cold, the Winter Market's up the north path. Ask if anyone there saw anything." The needle can stay on the ger doors.
- **Thread note:** `docs/threads/frostmoor.md` should say g100 on, not g68 and g69.

## Minors

3. **Cloud shadows make the snow gloomy.** In several screens half the view, or all of it, goes dark grey (old camp at 25,12; market south-east; Ring Camp west). Three shadows overlap at 0.6 strength in `src/world/painted.ts` line 274. Use about 0.3 on snowy maps.
4. **A stale hint in the letter quest.** After a wrong answer, Granny Odval's step says, "Somebody told him to keep to the bits with stalls on." Auntie Odval no longer says that. Use "Somebody told him never to go on ice without a grown-up. Somebody by a gate..."
5. **Sukh's ger is described wrongly.** "The first ger on the north bank, top left" fits the purple ger in the lane behind (5,4) better, and that one only gives a joke. Say "the ger with the red band, right by the river, at the west end".
6. **The yak doesn't have her back turned.** She faces right, towards Lee and the calf, while the words say she won't look. Flip the picture until step 5.
7. **Critter glints at g67.** "Something rustling" (3,11) and the Frostmoor Crown (12,14) still sparkle beside Kade in the sad scene. The three ways out are now closed properly. Hide both at g67.
8. **A storehouse hides the way to the gorge.** At `gl-frostmoor` 25,12 the roof covers Lee's feet and most of Charlee, on the main path. Move that storehouse down two tiles.
9. **Summer things in deep winter.** The stone houses have green grass and flower pots at the door. Batu, Saikhan and some of the children wear open sandals. Paint snow over the base of the houses, and give Batu boots first, because he is a recruit.
10. **The old camp's edges.** The east side is a hard, straight wall of dark cracked rock against the snow. Bright blue open water shows round the corners of the frozen lake. Lighten the rock, and make the ice cover the whole lake.
11. **The ger rooms are still square**, with plank floors and full bookcases, and nearly all share one layout. Even a curved felt back wall would help "The Round School".
12. **The wild fight's background is the camp seen from above**, blurred, with Lee standing over a tent and washing lines. I saw this at the Ring Camp spot. A side-on snowy hill would suit it better.
13. **The goat vanishes instead of hopping.** The words say "Hup!", but it simply isn't there any more. A short hop would sell the joke.

## What I did, point by point

- **Breakers:**
  - The builder's test passed for all parts.
  - My own run took both quests at once, tried wrong answers and moved from g64 to g100 half way.
  - Both quests ended. Batu joined, and the bell, the bow string and `frostmoor.done` were all given.
  - I reloaded in the middle of a quest and came back to the same place with the quest kept.
  - Everyone and everything in both districts can be reached.
  - No page errors. There is one 404 in the console at start-up, which I didn't trace.
- **The way:** I played g64 from Oyun to the ger doors to g65, on to the gorge map and into Sergeant Sunny's fight. At g67 all three ways out are closed, and Kade's scene plays through to visiting day.
- **Looks:** I looked at 24 district screens, all 12 rooms, the old camp by day and at dusk, the gorge, two fights and a shop.
- **People and words:** I read all the Frostmoor lines in the source. They are British, short, warm and funny, and the yak and letter scenes stay serious. I found no wrong facts, judging from general knowledge.
- **Story:** Nothing about Kade. The only spoiler is Temur.
- **Play:** The goat chase, the slide and the bone game all work. Wrong answers are kind, and the bone prize comes only once. If Lee has marched on the land, people are cold and Batu offers no quest.
- **Family rules:** No family member fights, and nothing is frightening.
- **Sound and speed:** The two district ground pictures are 0.85 MB and 0.69 MB.
- **Privacy:** Nothing private in the three Frostmoor files I searched.

## What I could not check

- An Xbox pad, 1920x1080, real speed or stutter, and how the music sounds.
- Winning or losing a fight, and fight balance. My test Lee was only level 3, so Charlee nearly being knocked out proves nothing.
- Buying something: I opened the scarf shop but had no coin.
- The whole land in one unbroken run. I pressed real keys but set story flags and jumped between some maps.

## Three changes that would make it most fun

1. **Make Ganaa's slide something Lee does.** At the moment it is a jump and two lines of text. Let him glide along the river past the stalls, with coins to scoop up on the way.
2. **Let the post bell ring as Lee walks** during the letter quest, with people turning to look, or a quick "Post!" from whoever he passes.
3. **Bring the feast to the fire.** Once both quests are done, put Sukh, both Odvals and Nomin round Oyun's fire, with a tune and a bowl of soup, so Lee sees what he put right.
