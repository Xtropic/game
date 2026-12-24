# Lighthouse incidents: final story audit 7 (commit 1cf3bbe9; aud10 = with challenges, aud11 = gentle)

| Part | Challenge (aud10) | Gentle (aud11) |
|---|---|---|
| 1. Perrin and the grey patrol | **FAIL** (Major 1, one line. The patrol itself passes) | **FAIL** (same line) |
| 2. The kennel escape | **FAIL** (Major 2, a picture. The escape itself passes) | **FAIL** (same picture) |
| 3. The larder thief | **PASS** | **PASS** |
| 4. The spoon | **PASS** | **PASS** |
| Nan's notes and Ami's lift, words | **PASS** | **PASS** (same words; read, not replayed) |

No Blockers, two Majors. Both came in with the new figures, not with the fixes to the last audit. Major 1 is a spoken line, so settle it before the freeze. Major 2 is only a picture. This covers the incidents only, not the whole game.

## Majors
1. **Hobday is now drawn as a boy, and talks like an old man.**
   - Where: `hqincidents.py`, `washed`. His figure is `inc-hobday: dict(of="tidewhistler1", ...)`: a slim, barefoot, smiling lad in a straw hat (`hqa7-shots/pat-hobday.png`).
   - Line: "When I was a boy I did what I was told as well. It took me years to stop." Also "I've peeled potatoes all my life."
   - Why a child feels it: Lee is asking a grown-up's advice about a boy, in the most serious of the four, and somebody who looks about fourteen says "when I was a boy".
   - Fix, words only: "One of theirs? He's a boy, and he's cold. I used to do what I was told as well. It took me a long time to stop." And: "He's teaching me to peel a potato in one go. I thought I knew how to peel a potato." Or keep the words and give him an older figure.
2. **Marnie Fudge is Dr Tansy Panic in a green coat.**
   - Where: `hqincidents.py`, `inc-marnie: dict(of="tansy", hue=0, tint="7a9a70")`. Same face, hair, glasses, tablet, long coat and pose.
   - Seen: at g59, with the escape under way, Marnie is at (6,14) and Dr Tansy at (13,9), **both on one screen** (`hqa7-shots/fig-tansy-headland.png`). Dr Tansy is a council member and can be a travelling friend.
   - Rule: the brief says "A named story character or recruit keeps one face everywhere" and "don't stand two the same side by side".
   - Why a child feels it: "Why is the doctor green, and why does she say she's Marnie?"
   - Fix: another figure, or change hair, hat and coat with `new=True`. Not `hg-tuppence` again, as she is a recruit. No words change.

## Minors, most important first
3. **"Then that's only four to go" isn't quite true.** The pot still has to be coaxed, and giving it the new pot then says "Critters home: 1 of 5". She goes on: "Two on the headland", with one of them beside her. Fix: "You've caught one already? Good lad! It won't go indoors, though. See if you can work out why." Then "two on the headland" is right as well.
4. **Gentle escape, pot caught first:** Marnie still says "They're OUT! Five of my lodgers!... Two on the headland", because the new line needs a flag only the challenge sets. Fix: in the gentle version show "You've caught one already? Good lad. Then that's only four to go." when `inc.escape.out1` is on. It is exactly true there.
5. **Mrs Reddaway is Harbourmistress Doldrum with a purple bag and boots** (`of="doldrum", hue=-75`). Same face, coat, papers and pose as somebody Lee met at Tidewhistle and can recruit. Two other towns already use this figure, and I didn't see the two together, so Minor. Her words fit. Change it with Marnie if you're redrawing.
6. **"If you hear one creak of that jetty, we all run", but for about two seconds only the corporal runs.** The camera follows him past the other two, who stand still, then all three are at the jetty (`p4-jetty3.png`, `p4-jetty5.png`). Fix: `walk` for the other two as well, if it's cheap.
7. **"Shh! You'll frighten them." can't be heard.** From the map, every way to the tired trooper at (16,10) crosses a lit patch, so Lee is sent back first. Harmless, but don't spend a recording on it.

## The last audit's 12 points
| | Point | Now |
|---|---|---|
| 1 | Caught flower pot hidden by the shop | **Fixed.** In plain view beside Marnie at (7,14). A works from above, below and the right; the shop never opened |
| 2 | "They've all gone" untrue | **Fixed.** Jetty: tired (21,10), corporal (19,10), tall (20,11). None in Lee's view as Perrin says it. "It was a crab, Corporal" now fits |
| 3 | Two jetties | **Fixed** |
| 4 | "One of those three" | **Fixed** in the source; not heard in play |
| 5 | Tired trooper on top of the tall one | **Better.** One tile further off, with his own line (see 7). Perrin still stands in front of the rock and the log |
| 6 | "You worked it out without me?" after her help | **Fixed.** Not said when she helped; said once when she didn't |
| 7 | Blamed Snooze, never said sorry | **Fixed.** The notice sends him to her |
| 8 | Gentle: empty cove after the blanket | **Fixed.** Joss and Elsie are there |
| 9 | Sitting pot told as if running | **Fixed**, and it is a fair clue |
| 10 | Marnie, with one already caught | **Partly** (3 and 4) |
| 11 | "I did put mine up first" with one sign | **Fixed.** Said only when there are two or more |
| 12 | Mr Peck's arms | **Fixed** |

Nothing else was broken by these fixes. The new sign, Joss and Elsie can all be reached.

## What I played, with the faked pad
- **Escape, both endings, walking all the way:** caught the pot before meeting Marnie, then the bag, the coaxing, cottage, tower, trapdoor, cellar, cove and back. One run got wrong answers from the pot and the loftbuck; the other was right first time and earned "You LOOKED". Later lines were right at g53 and g104.
- **Patrol, sent and stay:** walked rocks, log, tunnel. Tired trooper (8,7), then (16,10) after the splash; "There are two more of them, by the tunnel" is right. Later lines for "sent" were right at g53, g104 and g110.
- **Larder:** through Miss Pettifer with three wrong guesses; half with her, then alone; blanket first and straight to the cove; Snooze blamed, then alone. Gentle: blanket first, both endings.
- **Spoon:** one sign up and down; two; three; the board ending. Gentle: the drawer ending.
- **Gentle Perrin both ways, gentle escape with the pot first.**
- **Notes and lift:** the project's own test passed for the notes and the Sunmarch lift (aud10).

## Figures
Mr Peck: fits, and "a headache" suits his sign. Gilda, Miss Pettifer, Joss and Elsie fit. Hobday, Marnie and Mrs Reddaway: see 1, 2 and 5.

## Every new line
- Against `origin/mac/godlee` (93a13a5a): no existing line, toast or choice reworded or removed, in either build.
- None for Lee, Captain Ami, Nan or the family. British English, spelling sound. No hint about Umbrax and Nan, Skye, Kade or Pip.
- No page errors in any completed run.

## Not checked
- The script set the stage of the story. In the larder and spoon it mostly stood Lee beside people instead of walking him.
- Patrol: the wrong sounds, being seen, and leaving and creeping back were not replayed. Perrin's later "stay" lines were read only.
- Spoon "keep it", gentle "board" and gentle "covered" were not replayed. Frostmoor's lift was not replayed.
- Mrs Reddaway beside a travelling Doldrum: I tried, but Doldrum didn't appear.
- Sound, saving and loading, a real pad or TV. `HANDOVER.md` isn't in this checkout. The whole-game questions (spine, every place, pace) are outside this audit.
- Housekeeping: I emptied the last auditor's `hqa6-head.txt` by mistake and rebuilt it from their own `.mjs` files, where four copies agreed.
