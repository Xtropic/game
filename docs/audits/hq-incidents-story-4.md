# Lighthouse incidents: story audit 6 (commit a87c4328; aud8 = with challenges, aud9 = gentle)

| Part | Challenge (aud8) | Gentle (aud9) |
|---|---|---|
| 1. Perrin and the grey patrol | **PASS** (Minors) | **PASS** |
| 2. The kennel escape | **FAIL** (1 Major, a one-tile fix) | **PASS** |
| 3. The larder thief | **PASS** (last audit's Major is fixed) | **PASS** (1 Minor) |
| 4. The spoon | **PASS** (Minors) | **PASS** |

No Blockers. The verdict covers these incidents only, not the whole game.

## Major
1. **Escape: the caught flower pot isn't "next to Marnie". It is hidden behind the SHOP sign, and from her side A opens the shop.**
   - Where: `hqincidents.py`, `escape`, `I.person("sat1", LH, 8, 12, ...)`. Marnie is at (6,14). The stores' sparkle is at (8,13), and its gold SHOP label is drawn over the newt's face. Only the top of the pot shows, so it looks like part of the shop. Pictures: `hqa6-shots/esc-sat.png`, `sat-near.png`, `sat-below.png`.
   - Played: caught it before meeting Marnie. The toast says "It sits down next to Marnie. She has a bag that might help." I stood below the pot, on Marnie's side, and pressed A: "Quartermaster's stores. Salves, spare parts and wrench work." From above or the left it does work.
   - Why it matters: it is the first critter a boy sees, so many will catch it first. When he has the bag, the running pot has gone, Marnie still says "Two on the headland", and the only words that say where it is are wrong. He can finish, but only if he spots it and comes from another side.
   - Fix: put `sat1` at (7,14), beside Marnie. The map isn't solid there or on the tiles round it, and nobody else stands there while the five are out. Then look at it once on screen.

## Minors, most important first
**Patrol**
2. **"They've all gone" isn't true on screen.** After the jetty the tired trooper is still at the water (15,10), four tiles from Perrin, facing out of the picture. The corporal has just promised "we all run". (`hqa6-shots/pat-jetty.png`)
   Fix, best: send him to the jetty with the others; then "It was a crab, Corporal" is his to say. Smallest: "The two by the tunnel have gone. It's dark in there. Come on!"
3. **Two jetties (send-home plan).** "Your friend's boat is round by the jetty, on the far side of the headland", but this cove has a jetty in full view, and one minute later it is the answer. Fix: "And your friend's boat is right round on the far side of the headland."
4. **"One of those three liked seals"** comes much later, straight after his front door, with nothing to say which three. Fix: "One of those three troopers liked seals. I hope he got to see one."
5. After the seal, the tired trooper stands inside the tall one's light, almost on top of him, and talking to him gets the corporal's answer. Perrin still stands in front of the rock and the log, not behind them.

**Larder**
6. **"You worked it out without me?" is untrue if she helped.** Played: told her "Somebody grown up, with a small child" (right), then went to the cove myself. She still says it. Fix: in `inc.larder.meet`, set `inc.larder.clever` only if `inc.larder.who` is off.
7. **Blamed Snooze, never said sorry, Joss given the job:** the toast says "Joss works in the stores now" while the stores say "SHUT ... THE QUARTERMASTER IS BUSY EATING CHEESE, APPARENTLY." It can stay like that to the end, and once the quest is done nothing sends him to her. (Snooze does say it herself if he talks to her, and sorry still works at g110.) Fix: add to the notice "ASK HER YOURSELF, IF YOU DARE."
8. **Gentle version only:** find the blanket first, walk out to the cove, and it is empty until all three clues are found. Weaker than last time's Major, because the toast says "Clues: 1 of 3" and nobody asks him to guess. Fix: use `inc.larder.clue3` for both versions; `inc.larder.meet` would then have to set `.2` in the gentle one too.

**Escape**
9. **The sitting pot is told as if it were still running.** Each talk to it starts "Got it!" again (three times in my run), it is still "The running flower pot", and flowers give "...running away." Fix for `sat1`: name "The flower pot, sitting still", text "The newt is sitting very still. Every so often it tries to turn round in its pot, and can't." That is also a fairer clue to the bigger pot. Flowers: "Now it's a flower pot with a flower in it."
10. Marnie says "They're OUT! Five of my lodgers!" and "Two on the headland" with one already caught. Fix, if `sat` is on: "You've got one already? Then there's one more on the headland."

**Spoon**
11. With only her sign up, Gilda says "I did put mine up first". Nobody else has one yet. Fix: at one sign, "Hm. Well. It was only a pillowcase."
12. Mr Peck: "My arms were getting tired", but his sign now stands on its own post. Fix: "It was giving me a headache, anyway."

## The four changes
**Larder: thinking now pays off.** All played:
- *Through Miss Pettifer, every wrong answer:* true, kind and funny. "He'd have to have four feet, and two of them don't match" no longer gives it away, and "And which of them can write SORRY?" points at the right clue.
- *Straight to the cove, and blanket first of the three:* walked from the cellar's own door; Joss and Elsie are there. The other clues go away, and Miss Pettifer has "Two of them? In the cove?" and then "You worked it out without me? I'd made a list, and everything."
- *Elsie before Joss:* nothing breaks; Miss Pettifer carries on asking.
- *Blamed Snooze, then the cove:* all true except number 7. Her cheese line no longer turns up at g72.

**Patrol: it fits.** The danger is real, nobody is wicked, and the fun stays with the troopers. "Now, quick, to the log. Please." is right.
- Only Charlee comes, and friends return afterwards. Perrin runs along behind on both stretches; that is the best of the changes.
- Creeping back happens in the dark, before anybody can see him.
- "My knees are still wobbling... Right under their noses" is said only if they did it.
- The send-home plan now makes sense apart from number 3.
- Left unfinished to g70 (sent plan): daylight, no troopers or lanterns, and the chalk, Hobday and Mrs Reddaway are all true.

**Escape:** the idea is right and it doesn't run off again; the place is wrong (Major 1).

**Spoon:** "She does that every night, once she's counted. I've never liked to ask her why" now leads straight to "What happens when you've counted them?" The signs can be told apart from the sofa: a red spoon, a bang and a chalk line. The notebook says to get signs taken down and asks who was first, before Lee needs it.

## Gentle versions
Each played to its end: Perrin both ways, Joss's job, Minnow owning up, the board. I found no line, toast or notebook step that is only true with the challenge: no bag, patrol, signs, Gilda, Mr Peck, guessing, "noses" or "seals".

## Rules
- Against `origin/mac/godlee` (132e2c08): no existing line, toast or choice reworded or removed, in either build.
- No new line for Lee, Captain Ami, Nan or the family. British English. No hint about Umbrax and Nan, Skye, Kade or Pip.
- No choice is marked right except the spoon's earned third way. No page errors in any run.

## Not checked
- The script set the stage and usually stood Lee beside the person. Walks that were real: into the light, rocks to log, log to tunnel, cellar to cove, and the pot chase.
- For the gentle escape I met the other four before chasing the pot.
- Endings not played this time: spoon "goes back" and "keep it" (either build), escape "owned up" in aud8, Joss "find work" in aud9, patrol left unfinished on the "stay" plan.
- Nan's notes and Ami's lift, saving and loading, how long it takes a boy, a real pad or TV, sound. The other notebook pages were read in the source; only the spoon's first page was seen on screen.
- `HANDOVER.md` isn't in this checkout, so I haven't read it. The wider whole-game questions are outside this audit.
