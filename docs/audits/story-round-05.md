# Story audit, round 5 (final release audit)

23 December 2026. Release code `66a03337` plus the then uncommitted change to `src/world/exploreScene.ts` (since committed in `ffc4b9df`; line numbers checked against that), played from a fresh build at 1920x1080 with a faked Xbox pad. Two questions: is it one game, and does a child always know where to go and what to press?

## Verdict

- **ONE GAME.** Nothing breaks the story and nothing the main story sends Lee to feels bolted on.
- **NOT CLEAR, for two short stretches.** Faults 1 and 2 can each leave a child standing still with the needle telling him he has arrived. Both are data fixes of a line or two, and neither touches a recording. With them mended I would call it CLEAR.

No fault needs a voiced line changed. Items 1 to 5 are the ones worth doing before Christmas Day.

## How it was checked

A small pad-driven player followed only the gold needle, reading every line, on two routes:

- **Hard:** tricks Brakk, breaks with Clanghammer, Emberglen and Sunmarch, refuses every apology, leaves the trapped crew, keeps the secret from Nan, refuses Kade, turns him away, leaves him by the keep, fights Skarra, leaves Umbrax in the grey.
- **Kind:** the opposite of all of those, from visiting day on. Everything before visiting day on this route was read, not played.

What was real and what was not:

- The first ten minutes were played whole: real walking, real fights, plain A presses.
- After that, fights were counted as won and Lee was moved next to each needle target instead of walking there.
- The hard route was played in three stretches with the right flags set at the start of each: New Game to the lamp room, the lighthouse to the ship, then the ship to the second Lantern Night. Visiting day to THE END and after was then played again, with a picture of nearly every line.
- On the hard route the three marches were set by flag, not fought.

No page errors and no missing files in any finished run.

## The faults, ranked

### MAJOR: a child can get stuck

**1. The ship to Tidewhistle: the goal never changes once Captain Ami has been spoken to.** Both routes. SEEN.
- `tools/godlee/part4.py:20` (goal line) and `:26` (needle).
- After her talk, Tidewhistle is in sight and the way on is to walk off the right-hand end of the deck (`gl-ship`, column 17). The goal still says "Talk to Captain Ami on deck", the needle shows the "you are here" dot, and she only says "Land ho. I reckon. Is that land? Yep, it's land." No gangplank is drawn. Following the needle goes round for ever.
- *Fix:* add `"g40?glVoyage": "Tidewhistle! Walk off the ship (the right-hand end of the deck)."` and the goal `SH + "?glVoyage": [17, 4]` before the plain one. The ferry (`g20?glEgg`) already does exactly this. Goal lines are not voiced.

**2. The cliff path, about eight minutes in: Lee can walk round the thornpups and then the way out is dead.** Both routes. SEEN, by walking it with the pad.
- `tools/godlee/part1.py:678`: the fight starts in `[12, 4, 14, 8]`, but the grass above it (rows 2 and 3, behind the rock) is open.
- A child who follows the bushes instead of the path misses the fight. The exit to the quarry (`part1.py:671-673`) only works after it, so at the east edge nothing happens and nothing is said, while the needle says he is there. Walking back along the path does start the fight, but nothing tells him to.
- *Fix:* `"area": [12, 2, 14, 8]`. One number. I checked every other fight and scene the main story starts this way, and none of the others can be walked round like this.

### MEDIUM: wrong on screen, in the main story

**3. Brakk says he can't fit through the crack, then walks out the other side.** Kind route (Lee went with Kade). SEEN.
- `tools/godlee/part8.py:211-212`: "I'm not fitting through that. Go on, Charlee. I'll go round". He then follows Charlee through the Gloam and the Hall of Doors, until the cages.
- *Fix:* add `{"alone": True},` after the line at `:212`, inside the same branch. `cages` and `afterCages` already set who follows next.

**4. Jokes and an errand in the raid, and on the grey morning after.** Both routes. SEEN.
- `tools/godlee/part3.py:595-597`: these three stand at the lighthouse at every stage, so also during the raid (g72) and the morning after (g80).
- With troopers round Lochlann's pram, and again when Lee or Charlee has been taken and all is grey, the Mayor says "ANNOUNCING... the weather! It's nice!" and Ami says "The sea's that way, mate. Probably."
- On the kind route Snooze also asks in the raid, "Would you go?" to the Old Workings, with "I'll go / Not just now". At g80 she asks "Have you got time for them now?", calling Charlee "Lee".
- *Fix:* give all three actors a stage list without g72 and g80 (the `HQ` list at `:649`, plus g70). No line changes.

**5. On the hard route Oyun says broken friends will come.** SEEN.
- `tools/godlee/part6.py:307`: "Sunmarch says the same. And Emberglen. And Tidewhistle, and Clanghammer, and Cloudspire. All of them. If the grey comes for the lighthouse, they'll come for you." By then Lee has marched on Clanghammer and Emberglen. At the camp the narrator says neither came.
- *Fix:* wrap it: if Clanghammer, Emberglen or Cloudspire is broken, she says "Word travels fast across the snow. If the grey comes for the lighthouse, Frostmoor will come for you." Oyun is not one of the voices that a change would silence.

**6. "We'll start saying sorry tomorrow", and then there is no way to.** Hard route. SEEN.
- `tools/godlee/rifts.py`, `riftEnding`: Lee ends the game with "Tomorrow, Charlee. We'll start saying sorry tomorrow. One land at a time." In Emberglen afterwards Grimma says "If you ever want to say sorry, you know where the steps are."
- After THE END nobody can be said sorry to: the last chance is the camp (g100). If Lee won those lands, Nan doesn't mention them either (`nan-after` is silent once `kd.won.<land>` is set). If he didn't, she only offers marching.
- *Fix:* one more entry in `WINDOWS`: at the lighthouse, stage g110, running the existing first apology (`amends.<land>.1`) with no "already asked" check. The scene, its words and its results all exist; run `tests/unit/rifts.test.ts` after. This is a choice, not a must: `rifts.py`'s own note says invading is what is open after the end, so ask Mathew. If it's no, leave it.

### SMALL

**7. The goal line describes somewhere else.** Both routes. SEEN. The needle is right each time, so nobody gets stuck. All in `tools/godlee/part3.py`; goal lines are not voiced.

| Stage, line | Where Lee is | It says | Add |
|---|---|---|---|
| g31, `:23` | home in Puddlebrook, after Sunday dinner | "Kade's sky-boat is at the jetty. Time for a visit home." | `"g31@gl-puddlebrook": "Say goodbye, then find Kade's boat on the east road (east edge of the square)."` |
| g35, `:31` | sunny Clanghammer, battle just won | "Fog round the headland. Someone's ringing a ship's bell (the jetty)." | `"g35@gl-clanghammer": "Clanghammer is safe. Fly home in Kade's boat (the west edge of town)."` |
| g33, `:26` | Greyford | "Look through the map room shelves, top of the tower." | `"g33@gl-greyvillage": "Head back to the lighthouse (either end of the road), then look in the map room."` |

The g31 one matters most: a child reads "time for a visit home" while standing at home.

**8. The "Wounded" message in the bottom left corner is painted under its own dark box.** Both routes, from the first fight on. SEEN. "Wounded: Lee 42%. Sleep in a bed at home..." comes out dim brown on black, unreadable from a sofa. `src/world/exploreScene.ts:314` adds `this.wounds` before `this.objBack`, and `:1561` draws the box on `objBack`. *Fix:* swap the two in that list.

**9. The daily lighthouse report pops up over two big moments.** Both routes. SEEN. "The lighthouse: Nobody keeps the pens: the critters are fed, but not handled." appears over "They came" at the camp and over the first line of the second Lantern Night. `src/world/exploreScene.ts:795`: the quiet stretch is `n >= 70 && n <= 99`. *Fix:* `n < 110`.

**10. The notice board on Lantern Night contradicts itself.** Both routes, only if he has built Ami's dock and sails over. SEEN. "Umbrax has fled to the Grey Spire. The whole council is ready." then "Haloria is safe." `tools/godlee/part3.py:657`, `:661`. *Fix:* for part 10 use g100 to g107.

**11. The dead lamp still shines if he looks at it the morning after the raid.** Both routes. SEEN. "The great lamp turns slowly, throwing its beam far out over the sea", hours after it went out. `tools/godlee/part3.py:590`. (This is the words, not the known colours.) *Fix:* give the `lamp` actor a stage list without g80, so there is nothing to look at.

**12. After THE END nothing says how to leave Puddlebrook.** Both routes. SEEN. "Visit friends, finish your collections and play the minigames", with no needle. Captain Ami is out of sight at the bottom right, and she sails only to the lighthouse; other lands need the dock from Nan's ledger. `tools/godlee/part10.py:22`. *Fix:* "Haloria is yours. Captain Ami (bottom right of the square) sails to the lighthouse. Build a dock there and she'll take you anywhere."

**13. People the words put in front of Lee aren't drawn.** SEEN. Nan holds both his hands on the grey morning (hard route, g80) and Kade is "slumped against the wall" by the keep (hard route, g95); neither is there. Leave these unless there's time: each would need one more actor.

## The spine

No "and then" on the main road.

1. Lee wants to win Lantern Night with his brains, **but** Jude's sparkler sends the Launcher into the quarry, **so** he finds a fallen star.
2. **So** Skarra comes for it, **but** light bursts out of Lee and breaks the well, **so** home isn't safe and he goes to Cloudspire to "ask for the tea".
3. **So** Nan trains him, **but** the Armada raids the Clash and Nan gives away her light, **so** they relight the old lighthouse and start a council.
4. **But** Greyford has gone grey, and a torn page shows the Armada is following Nan's own list, **so** Clanghammer, **so** Tidewhistle.
5. **So** Emberglen, from the torn-off part of the page, where Lee learns that Umbrax is Nan's son.
6. **So** Sunmarch and Frostmoor, the bottom of the same page.
7. **But** Lee's light hurts his friends, and only the lighthouse is left on the list, **so** the family come while it's quiet, **but** the raid takes Lee or Charlee.
8. **So** east: Underroot, the wall, the Gloam, the cages, Kade's choice, Skye, Umbrax, God Lee, **but** Umbrax gets away to the Spire.
9. **So** the lands march, or don't; the battle; what to do with Umbrax; **so** a second Lantern Night, and the egg hatches.

## Every part against the spine

| Part | Who sends him, and why now | What it has to do with the story | What comes back later | Who mentions it |
|---|---|---|---|---|
| Puddlebrook | home | the star, the well, the family | the well rebuilt, the second Lantern Night | everyone |
| Cloudspire | the drawing in the well | the Light, Nan, Kade, Brakk | sky-boats at the Spire | the pilot at the camp |
| Greyford | seen from Kade's boat | the first drained place, the list | Hetty at Lantern Night | Hetty, the ending |
| Clanghammer | second on the list | the engine over a Lightwell | riveters, or an empty space | Snooze, Bodge |
| Tidewhistle | third on the list | the bell, the yellow coat | the saved crew win Skye over | Clatter, Lee on the bridge |
| Emberglen | a letter, and the torn list | the page about Umbrax | both clans, or nobody | Grimma, Bolli, Brakk |
| Sunmarch, Frostmoor | the bottom of the list | wells and hounds; Lee's fear of himself | caravan, hounds, the bracelet | Azar, Oyun |
| Eight adventure places, Higglebridge | the notice board, each from a friend | the grey reached there too | a guest at the camp and at Lantern Night | the sender's thank-you, "Somebody went back for them" |
| Critter League | Wren's letter by Ami | which critters will stay | Wren's critters at the Spire | Lantern Night |
| Recruits, council | Nan's empty chairs | the seven lanterns | companies in the last battle | the ending counts them |
| Army battles | Snooze, Nan, the clans | each defends a story place | the way on | the next line |
| Regions, rifts, amends | envoys at the lighthouse | friendship can break | who marches; the ending | Nan, the envoys (but faults 5 and 6) |
| Lessons, minigames | Daddy, Nan, Snooze, Jude | each at its first use | the ending's list | |

Nothing on the main road has two empty columns.

## Routes, the ending and afterwards

- **Goal lines.** Every main-story stage where Lee can walk has one, true apart from faults 1, 7 and 12. The blank ones (g49, g59, g69, g79, g89, g99) only pass by inside scenes. The needle led to the right place at every stage played, apart from fault 1.
- **Lantern Night, the picture ending and the credits** follow what was done on both routes. Hard: three grey lands with "There's a friendship there still to mend", no Kade picture, "Skye slept for a week", "Lord Umbrax is still out there", "The Lonely Grey". Kind: Kade forgiven, Skye talked to, the spark in the tea shop.
- **The star-stone** is right on both: "since the day he got it back" when Skarra took it, "since the night it fell" when she didn't.
- **After THE END** on the hard route, Bodge, Grimma, Bolli, Farrokh and Snooze are all still cold, as they should be.
- **The change in `ffc4b9df`** (no cosy rest message in the raid) was read only. I saw no such message, but my fights were skipped, so nobody was hurt at that point.

## The joins, on screen

All with pad presses, a picture before and after each.

| Join | Result |
|---|---|
| Story to a fight and back (gulls, thornpups) | fine, fought for real |
| Story to an adventure and back (the harbour to the Gurgles shore) | fine: its own goal line and needle inside, the story's goal back again outside |
| Story to the League and back (the Puddlebrook Pet Show) | fine: two rounds fought, lost the second, back on the same spot with the same goal |
| Story to an army battle and back (the Clanghammer pass) | fine: opening, field and victory card; the result was given, not played out. The goal on return is fault 7 |
| City to the next land (Clanghammer to the lighthouse, Emberglen to Sunmarch to Frostmoor) | fine |

Same buttons, same boxes and same hand in the pictures across all of them.

## Not checked

- The three marches fought for real, and any fight after the first ten minutes.
- Parts 2 to 6 on the kind route on screen, and Parts 2 to 6 at 1920x1080 on either (they were played in a small window and read as text).
- Whether each needle route can be walked by hand after the first ten minutes. My player checked a way exists, but didn't walk it.
- Mixed routes, such as tricking Brakk and then going with Kade.
- The insides of the eight adventures, the cities' side quests and the League beyond its first ring. The table's rows for them rest on the script and earlier rounds' play.
- Sound, music and voices, a real Xbox pad and a real television.
