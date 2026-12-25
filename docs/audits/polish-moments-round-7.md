# Opening, ending and minigames: polish audit, round 7

**FAIL.** 0 blockers, 2 majors, 11 minors.

Commit 4efb2ba6, branch cloud/polish-moments, 23 December 2026. Judged from GitHub run 51274581828 on this commit (all 11 jobs passed), the smaller games' pictures from run 51266377473, and one 75-second play on the Mac at 1920 x 1080.

The scouts now stand in Puddlebrook's square and the troopers by the pram. All three endings play right through to carrying on after the last card. But the figures at the cages never appear in the real game: only the test sees them.

Pictures are in `/private/tmp/claude-502/s/962014160763/scratchpad/audit7/`: `real` is the Mac play, `gh/<job>` is GitHub's, `s` holds the sheets.

## MAJOR

### M1. The cages are still empty in the real game, and the caged Charlee has the wrong picture
- **Repeat:** at stage `g91`, walk to the last door in the Hall of Doors and choose the hat, hops and spin.
- **Pictures:** `real/007` to `021`. Compare `gh/moments-story/tour-102` and `tour-109`.
- **What Lee sees:** nobody in a cage, and no Kade or Pip on the floor, while the words describe all three. Kade only appears once he is forgiven and follows Lee. Pip never does.
- **Why the test passed:** the four new figures wait for stage `g92`, and nothing in the game ever sets it. The scene plays at `g91` and goes straight to `g93`. The test sets `g92` by hand (`tests/e2e/moments-story.mjs` line 35).
- **A second fault behind it:** at `g92`, the caged Charlee is drawn as a blocky, grey-haired old man (`tour-102` to `105`). The figures use the looks `charlee` and `lee`, which don't exist. The painted ones are called `ash` and `rhea`. Mending only the stage would put that old man in Lee's game, at the moment he finds his dog.
- **Smallest fix:** in `tools/godlee/part9.py` lines 269 and 270, change `g92` to `g91`, `lee` to `rhea` and `charlee` to `ash`. Set the test to `g91` too. A check that every figure's look has a painting would catch the next one.
- **Why it matters:** round 6 called this a minor because the stage was only empty. It is a major now because the obvious half-fix makes it worse, and because the fix was reported as done and isn't.

### M2. Two Charlees and no Lee at the reunion, if Lee went with Kade
- **Repeat:** the same door, having gone with Kade in Part 7, so Lee has been playing as Charlee.
- **Pictures:** `real/038` to `048`, and close up in `s/dogs.jpg`.
- **What Lee sees:** after the hug, two identical golden dogs side by side and no Lee, for the rest of the scene (11 lines here). That includes his own choice about forgiving Kade. He comes back on the next map.
- **Cause:** the story changes who the player is without changing map. The painted figure is made once and kept (`figFor`, `src/world/exploreScene.ts` line 426), so it stays a dog while Charlee joins as a second one.
- **Probably the same fault once more:** in `part8.py`, the morning after the raid switches from Lee to Charlee after he has already been moved to the lighthouse. Lee would be standing there while Brakk says "Let's go and get our lightbulb back". Read, not played.
- **Smallest fix:** drop the player's painted figure whenever the hero changes (`this.dropFig(this.player.sprite)`). That mends both places. Moving the player again after the change may not be enough on the same map.
- **Not new in this commit.** No earlier round played this version of the scene. I skipped the fight in the middle, so I can't say whether a real fight would put Lee back for the last line.

## MINOR, worst first

1. **One empty screen at Lantern Night**, in ending B again: the first line over plain dark blue. `gh/moments-endb/finb-029`. Fourth round running, so it is not a one-off, though GitHub is slow. Hold the first line until the map has drawn.
2. **The square doesn't lose its colour.** The words say the cobbles, the bunting and a little girl's yellow coat go grey. The cobbles stay bright, and the girl, now in plain sight, wears a green dress in full colour. `gh/moments-story/tour-008`, `009`. Add Puddlebrook at `g10` to `greyPlace` in `src/world/grey.ts`, or drop "yellow".
3. **Troopers still by the pram after they have run away.** "The troopers tumble back down the cliff... Lee scoops up Lochlann", with a trooper and the pram still there. They go when the scene moves on. `tour-093`. Hide them at the start of `afterRaid`.
4. **Kade at Big Bertram's feet.** At Lantern Night he stands directly below Bertram and covers his boots. The words put him "at the long table" or "at the edge of the square". `finc-031`, `fina-035`. Move him a few steps away. Lee himself has nobody on top of him.
5. **The quarry.** Bertram "comes puffing down the quarry path" and takes off his hat, unseen, until the slap picture. Daddy "sits down on a rock" and stands. Now pictured in all three endings: `finc-057` to `061`.
6. **A choice with only one answer** on the bridge. `gh/moments-choices/fight-013`.
7. **Mr Pottle over sleeping Skarra** stares straight out, hands in pockets, while the words say he picks her up. `fight-016`, `017`.
8. **Umbrax kneeling** looks like a shorter man standing. `finc-008`.
9. **Words that don't match pictures**, smaller ones. Bertram is bald in the square before the joke that needs his hat (`finc-031`), and Nan is missing from the grey hall for her line (`told-030`). Nan "sits down" but stands, Mr Pottle keeps his hat on, and Sunmarch's "The water came back" shows a dark smudge.
10. **"Gold moth" is a cross blue ball of fluff.** The words have a grey moth turn gold on Lee's cap, then the card shows Glim. `real/016`. That is the critter session's picture: pass it on.
11. **Orla behind the objective box** when Lee carries on after the ending (`finc-099`), and the pram behind it on the next load (`finc-100`).

The Lantern Launcher is still the plainest drawing in the opening. That is taste, not a fault, so I have stopped counting it.

## Round 6's list, checked again

| Fault | Now |
|---|---|
| M1 Empty square | **Fixed for the scouts.** Three stand clear of Lee and each other, and the townspeople stay. Colour is minor 2. Skarra: see "Not checked" |
| Ending tests can't find Bertram | **Fixed.** All three reach the last card and carry on |
| 1 Pram and cages empty | Pram fixed, with a leftover (3). Cages **not fixed** (M1) |
| 2 Mr Pottle over Skarra | Open (7) |
| 3 A choice with one answer | Open (6) |
| 4 Umbrax kneeling | Open (8) |
| 5 Empty screen | Open (1) |
| 6 Bertram bald in the square | Open (9) |
| 7 The quarry | Open, now pictured (5) |
| 8 Words that don't match | Open (9) |
| 9 Nan missing from the grey hall | Open (9) |
| 10 Orla behind the objective box | Open, now pictured (11) |
| 11 The Launcher | Open, no longer counted |

## Does anybody stand on anybody, or stay behind?

- **Square:** nobody overlaps while the scouts are there. No line says anybody is there twice. By the script, the scouts and Skarra are cleared at the burst.
- **Pram:** nobody overlaps. The troopers stay a line too long (minor 3), and are gone by the next scene.
- **Cages:** in the test's version Kade, Pip and Lee stand clear of each other. By the script they are gone at the next stage. In the version played as Charlee, Brakk stands about where the caged Lee will be, so look at that again after the fix.

## Minigames

All nine opened, played and closed, and could be left part-way. Every one that can be lost ends kindly.

In the Derby, the test that never steers came first this time, with rank Master. I ran the race's own rules 5,000 times: untouched, Bap comes first about 7% of the time and last 53%. Steered well, he comes first about 78%. So that was luck, and the race is fair.

## Good, and must not be lost

- The square with the scouts in it: tall, dark and clearly bad news, with the town still watching.
- The endings, start to finish: Bertram's lantern, Orla's small print, the egg, the slap, the memories, the credits, and Puddlebrook in sunshine with the Starwing beside him. The memories change with what he did.
- Ending B, with broken friendships, is honest and still kind.
- The grey hall as one unbroken scene, and the bridge by talking.
- The opening: "A quiet little town", BANG!, "Eats washing lines."

## Not checked

- **Skarra standing in the square.** Still a gap. GitHub's test ran all her lines without fault but took no picture of them, and my one Mac play stopped short because the little girl stood in the straight path I had set. By the script she lands two steps from Lee, in front of a scout she may partly cover. Take a picture of every line after the first fight.
- The two big fights as fights, the bridge when Lee refused Kade, and skipping the opening with B.
- The morning after the raid, played as Charlee (see M2).
- An Xbox, a real pad, a real television, and speed. GitHub has no graphics card.
- Sound, and how the voices fit the pictures.
- A pad unplugged or asleep mid-scene.
- The smaller games (crane, organ, Island Maker) at this commit: judged from the run before. The Island Maker as a whole game.
- The story walked from start to finish: scenes were started at their stage. The "A NEW FRIEND: Brakk" cards, and Charlee missing from some of GitHub's pictures, come from how the tests start.
