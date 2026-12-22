# Frostmoor audit, round 3

**PASS: 0 Blockers, 0 Majors, 9 Minors.** Both round 2 Majors are fixed. It is bright, warm and funny, and it feels like a real place.

## Is round 2 really fixed?

| Round 2 finding | Now |
|---|---|
| Major 1: Temur thanks Lee too early | **Fixed.** He isn't there at g64 or g67. At g100 he stands in the old camp's pen, Lee can reach him, and he joins. |
| Major 2: never told the town is there | **Fixed.** Oyun now says "the Winter Market is up the north path. Hot dumplings." Both signposts glint and speak. |
| 3 Gloomy cloud shadows | **Fixed.** Every screen is bright. |
| 4 Stale hint in the letter quest | **Fixed.** |
| 5 Sukh's ger described wrongly | **Fixed.** |
| 6 Yak's back | **Fixed** in the source: she is flipped until the song works. I didn't see her on screen. |
| 7 Glints in the sad scene (g67) | **Fixed.** Only Kade and two quiet neighbours are there. |
| 8 Storehouse hiding the gorge path | **Fixed.** The path is clear. |
| 9 Summer things in winter | **Mostly fixed.** Snowy doorsteps, and boots on Batu. Some others still wear sandals (Minor 3). |
| 10 Edges of the old camp | **Partly fixed.** The lake is frozen right across. The rock still ends in a straight line (Minor 4). |

## Minors, worst first

1. **Kade isn't "by the fire" in the sad scene.** The neighbour says "Go and sit with your friend by the fire", but at g67 Kade stands beside a ger at 9,12, and the fire is up at about 15,8. Grandmother Oyun, who has just bound his leg, isn't there either. The goal and needle still lead to Kade. **Fix:** drop "by the fire" from both neighbours' lines, or put Kade and Oyun beside the fire.
2. **"Last night's blizzard" was three nights ago.** Oyun says "Three nights ago", then at the ger doors Lee says "last night's blizzard". Both lines are in `part6.py`. **Fix:** change Lee's to "So that blizzard drove your hounds...".
3. **Sandals in the snow.** Bold (market 7,6), Ganbold (Ring Camp 11,25), Tulga and some children still have open sandals. **Fix:** give them the same `boots` setting as Batu.
4. **The rock on the east side of the old camp** still begins in a straight vertical line (`gl-frostmoor`, about x 28 to 31). **Fix:** make the edge uneven.
5. **The frozen lake twinkles like water.** Small white dashes drift over the ice in the old camp. **Fix:** turn off water sparkle there.
6. **Oyuna the tea-seller looks as if she is standing on her stall's roof** (market 11,15). **Fix:** move her in front or to one side.
7. **The goat still vanishes** when the words say "Hup!" **Fix:** a short hop.
8. **Batu has no portrait when he talks**, though recruits should have one.
9. **Most ger rooms share one layout:** stove, rug, bookcase, bed. **Fix:** give each one big thing of its own, such as an eagle's perch or a blackboard. (The square walls are accepted.)

## What I did, point by point

- **Breakers:**
  - The builder's test passed, including both quests from start to end.
  - I played g64 from Oyun to the signposts, the ger doors and on to the gorge map.
  - At g67 the market, the Ring Camp and the gorge stay shut, and I found nowhere to get trapped.
  - I started Batu's quest, reloaded, and came back to the same room with the quest kept.
- **The way:** after Oyun, the goal line says to look at the ger doors and the needle points to them. It then changes to the gorge.
- **Looks:** I viewed 24 district screens, all 12 rooms, ten old camp screens and six at dusk. Snow, pines and drifts at the edges. No white patches.
- **Words, facts and story:** I read every line in the source. The yak and letter scenes stay serious. I found no wrong fact. Nothing gives away what comes later, and nothing suggests anything about Kade.
- **Play:** I caught the goat (30 coin), won the bone game after a deliberate wrong answer, and rode the slide. The dumpling shop opens with the right stock.
- **Marched-on land:** Nomin is cold and offers no quest. I didn't manage to reach Batu in that test, but he uses the same rule.
- **Family rules and privacy:** no family member fights, nothing frightening, nothing private found.
- **Files:** ground pictures are 0.85 MB and 0.69 MB.

## What I couldn't check

- An Xbox pad, 1920x1080, stutter, and how the music sounds.
- Any fight, won or lost, including the wild critters.
- A finished purchase in the shop.
- Kade's scene at g67 through to visiting day. Round 2 played it.
- The whole land in one unbroken run. I set story stages by hand and jumped between some maps.

## Three changes that would make it most fun

1. **Make Ganaa's slide something Lee does:** glide down the river past the stalls, scooping up coins.
2. **Let the post bell ring as Lee walks** during the letter quest, with people turning round and calling "Post!"
3. **Bring the feast to the fire.** When both quests are done, put Sukh, both Odvals and Nomin round Oyun's fire with a tune, so Lee sees what he put right.
