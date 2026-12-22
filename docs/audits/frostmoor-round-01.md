# Audit: Frostmoor (old camp, Winter Market, Ring Camp, 12 rooms)

**FAIL: 1 Blocker, 8 Majors, 13 Minors.**

The writing is warm and mostly very good, the yak story is lovely, and nothing crashed. The Blocker stops one quest for a child who takes the obvious option. Several things people talk about are not on the screen.

**Counts from the built data:** 32 buildings (19 + 13), 12 rooms, 45 people entries (including goats, yaks and the two g67 neighbours), 13 finds including 2 hats, 2 wild spots, 2 shops, 2 quests, 1 recruit.

## Blocker

**1. "A song for a yak" tells Lee to repeat a job he has already done, and the obvious answer goes round for ever.**
- **Where:** `tools/godlee/cities.py` line 235, in `quest()`. It is the shared kit, so any quest there with two or more steps is affected, Cloudspire's and Emberglen's included. I read that from the code and did not play them.
- **See it:** Get the horsehair from Enkhee and take it to Nomin. She says "Ask Enkhee for some horsehair", with "I'm on it" (highlighted) and "Just chat". "I'm on it" closes the box. I chose it three times running and nothing moved. Only "Just chat" hands the horsehair over.
- **Also:** Batu has the same fault. At step 5 he still says "Ask Tsend about the bell." The notebook's Favours page shows the right step, so the two disagree.
- **Why the test misses it:** `town.mjs` deliberately picks "Just chat".
- **Cause:** the loop runs from the last step to the first, so the step 1 check ends up outermost and always wins.
- **Fix:** use `for k in range(1, len(steps) + 1)`. When the current step belongs to the giver, run that step straight away with no menu. Test it by choosing the first option every time.

## Majors

**2. The main story's path is no longer obvious.**
- **Where:** `part6.py`, `objectives` and `goals` for g64 and g65.
- **No arrow:** the goal arrow vanishes in both new districts and all their rooms, because goals are set only for `gl-frostmoor`.
- **Stale goal:** after Lee has talked to Oyun, the line still says "Ask Grandmother Oyun (the fire)" and the arrow still points at her.
- **Wrong gers:** the real clue is the ger doors in the old camp. The districts now hold many more gers, and the market ger doors I tried at g64 (16,10; 7,4; 30,4) only gave jokes. "The fire" is also unclear, because the Ring Camp has a "ring fire" with an old man beside it.
- **Fix:**
  - Add goals for the market (23,32) and the ring (46,20) at g64 and g65.
  - Add an objective `g64?glOyun`: "Which way did the blizzard blow? Look at the ger doors in Oyun's camp."
  - Add a goal `gl-frostmoor?glOyun` pointing at a ger door.

**3. A herders' camp with no herds.**
- **Where:** `gl-fm-ring`, the pens (35–45, 10–18) and the horse line (36–43, 24–25).
- **See it:** Tulga has "forty yaks", but the pens are empty. Enkhee says "look at that coat!", and there is no horse. Lee is told hair is being combed from a horse that isn't there. The only animal is one goat, until the quest brings one yak.
- **Fix:** put three or four yaks and two goats in the pens, using `fm-yak` and `fm-goat`, which are already painted. For horses, ask for a picture in `docs/pictures-wanted-frostmoor.md`. Until then, have Enkhee say they are out on the hill.

**4. The gers don't look like gers.**
- **Where:** pictures `frostmoor/ger_a` and `ger_b`, used all over all three maps, and the room plans.
- **See it:** outside they are plaster towers with thatched roofs and glazed windows, and one has a second front door upstairs. The words say felt tents that go up in an hour. Inside they are square rooms with plank floors and pot plants, so "Our school hasn't got any corners" is spoken in a room with four corners.
- **Note:** the pictures are older than this build, but the brief asks for accuracy and the town now repeats them about 20 times.
- **Fix:** make one low, round, white felt ger cut-out with a single painted door, and recolour it. Round off the corners of the ger rooms. If that can't be done in time, cut the corners joke.

**5. "Hold your dog!" is the wrong way round.**
- **Where:** `city_frostmoor.py`: the market knock at 14,10, the ring knock at 24,6, and Ochir.
- **What's wrong:** the visitor calls it out to the people inside, instead of knocking. Here the people inside shout it at Lee. The same joke is also used three times.
- **Fix:** keep it once, with Lee calling it and someone inside answering. Give the other two doors new lines, and have Ochir say, "You're meant to shout HOLD YOUR DOG when you visit."

**6. People have purple, teal and green skin, and stand in the snow in sandals.**
- **Where:** `FOLK` in `city_frostmoor.py`.
- **See it:**
  - Dorj (`fm_trader`): purple hands and ankles.
  - `fm_herder2`: teal hands and feet.
  - Ochir (`fm_herder1`): green patches on his face.
  - Erlan (`fm_eagler1`): magenta feet.
- **Clothes:** Dorj sells boots while wearing sandals. Four men and the tea-seller wear light, kimono-like robes, which is the wrong country as well as the wrong weather.
- **Not a fault:** repeated townsfolk are allowed. This is about colour and fit.
- **Fix:** use smaller hue changes, or protect the skin with the kit's `skin=` option. Base most townsfolk on the warm figures: Oyun, Saran, Yangchen, Solongo and the eagler.

**7. Rooms can be almost too dark to see.**
- **Where:** `src/world/painted.ts` line 259. It affects every painted room in the game.
- **See it:** go into the Big Ger, the Trading Hall or the Blue Scarf Shop and wait. Three outdoor cloud shadows drift through the room and overlap. The scarf shop was still nearly black after 4 seconds.
- **Fix:** skip the cloud shadows when the map id starts `gl-in-`.

**8. Aslak is a blocky pixel man in a painted world.**
- **Where:** `gl-frostmoor` 7,14. There is no `aslak` in `public-godlee/painted/index.json`.
- **Note:** he is a named story character and was like this before the build. The new west path now leads right past him.
- **Fix:** point `aslak` at a figure already painted that no other named person here uses.

**9. The new paths don't join the old camp's painting properly.**
- **Where:** `gl-frostmoor`, about 13–15, 6–10, right beside Oyun; the `JOIN` list.
- **See it:** hard square corners, sideways steps and cut-off ends, next to soft-edged old paths. It is the first thing Lee sees on the way to the market.
- **Fix:** one smooth curve with a soft edge.

## Minors

10. **Stray stars in speech.** Sukh says: "Listen. \*He taps the bell by the door.\* Ting." The kit only treats a star as narration at the start of a line. By the source, the same will show in Tulga's dumplings ("\*One, two, three…\*" and "\*He looks at it…\* ...She says") and Mönkh's "\*Whoomph!\*". Split them into separate lines.
11. **A chest is missing.** "A chest behind the saddles" (45,30) is dropped silently because that tile became hillside, so Maralaa's stirrup joke is never seen. Move it to a free tile and remove the `if`.
12. **The yak scene doesn't match its words.** The calf isn't drawn while Lee is told it is shivering behind her. Dulmaa isn't drawn either, though she is playing beside him. The mother's face is not to the fence. The newborn has full-grown horns. Show the calf and Dulmaa during step 4.
13. **The fiddle never goes back.** Dulmaa keeps it and Nomin doesn't mention it. Add half a line.
14. **At g67 the north and west ways are kindly closed, but the lake is open.** I walked out through 0,12 to the frozen lake during the serious scene. The critter spot and the Frostmoor Crown are also still there. The way out is old; use the same quiet neighbour.
15. **The frozen waterfall isn't one.** At the market's east edge it is drawn as bright rippling water, with glints. Lines there describe icicles "as thick as tree trunks".
16. **The old camp's lake is dark blue open water**, while its own line says "frozen solid". This is an older fault, but it now sits beside a pale frozen river.
17. **The edges read as cracked grey rock**, not snowy hills. Lighten the cracks.
18. **Ice safety.** "Thinner than my hand is long" is too thin for a market. Guides I checked give about 10 cm for one walker and 20–30 cm for a car, with more for groups. Say "as long as my arm", and add "never go on ice without a grown-up who has checked it".
19. **Smaller facts.**
    - Enkhee takes "a hundred" hairs, but Nomin needs more than a hundred for each of two strings. Say "hundreds".
    - Sukh and Elder Baatar put guests in different places. Say "special guests" for the back.
    - "As heavy as a big cat" sounds like a lion. Say "a fat pet cat".
    - I could not confirm "a stick across the door means back soon". Cut it.
    - The coaxing song is recorded for camels. I could not confirm it for yaks.
20. **"The very middle of the pens" isn't the middle.** The tin is at 41,17, at the bottom. The middle is the hay at 38,13.
21. **The dumpling house is hard to find.** The hint says only "at the Winter Market", among 19 doors. Add "the stone house on the north bank".
22. **Repeats.** Dung that "hardly smells at all" is said twice. The girl in the hall "on somebody's shoulders" is Zaya's picture again. Auntie Tuya and Dolgor both have recruit Old Saran's face, barely changed.

## What I did, point by point

- **Breakers:**
  - Played both quests at once and out of order, moving from g64 to g100 half way.
  - Said no, gave wrong answers and talked twice. Rewards came only once.
  - Reloaded a save in mid-quest and it came back correctly.
  - Without the council, Batu waits and joins later.
  - No page errors.
- **The way:** the gates and doors all worked both ways. The three districts make a real loop.
- **Looks:** looked at 24 district screens, all 12 rooms, the old camp, two fights, a shop and the notebook.
- **People and words:** read every new line. British English, short and funny, and the yak scene stays serious.
- **Story:** no spoilers, and nothing about Kade. The ger-door clue moves g64 to g65. The g67 scene played through to the lighthouse. Ochir and Dolgor change once the hounds are home.
- **Play:** the two quests feel different. Both wild spots start and were won on auto-battle, with a much stronger Lee than he will be.
- **Family rules:** no family member fights.
- **Sound and speed:** the steppe music plays outdoors and a soft version indoors. The largest ground picture is 1.16 MB.
- **Privacy:** no names, email addresses or private paths in the two Frostmoor files I searched.

## What I could not check

- 1920x1080, an Xbox pad, real speed or stutter, and how the music sounds. I used 1280x720 or smaller, with keys.
- The whole land in one unbroken run. I used real key presses but set story flags and jumped between some maps.
- The ice gorge walk and fight. My attempt to walk there stopped because my script had not finished the ger scene, so this is untested, not broken.
- Losing a fight, fight balance at Lee's true level, and calming or befriending a critter here.
- Buying something. I opened one shop but had no coin.
- The hidden realms, and every person's "cold" lines.

## Three changes that would make it most fun

1. **Fill the pens.** Add yaks that shuffle about, and let Lee catch Tulga's escaped goat in the maze. The maze has no game in it yet.
2. **Make the ice slippery.** Let Lee slide on one clear patch beside Ganaa, with a coin at the far end.
3. **Let Lee play the ankle bones.** Granny Tsetseg is a champion with nobody to beat. A short flick-and-match game for a lucky bone would give the market something to do as well as hear.

**Sources for the facts I looked up:** [Minnesota ice thickness guide](https://dnr.state.mn.us/safety/ice/thickness.html), [US Army Corps on ice](https://www.army.mil/article/272561/corps_of_engineers_urges_caution_as_lakes_and_rivers_freeze), [Wanderlust on visiting a ger](https://www.wanderlustmagazine.com/inspiration/the-ins-and-outs-of-visiting-a-mongolian-ger/), [Discover Mongolia on gers](https://www.discovermongolia.mn/about-mongolia/culture-art-history/ger-mongolian-traditional-dwelling), [Atlas Obscura on camel coaxing](https://atlasobscura.com/articles/mongolian-camel-coaxing-art-ritual-lost), [UNESCO on the horse-head fiddle](https://ich.unesco.org/en/RL/traditional-music-of-the-morin-khuur-00068). I checked these from search summaries, not the full pages. The other facts I judged from general knowledge.
