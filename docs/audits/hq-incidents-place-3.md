# Lighthouse headquarters, audit 5: the four challenges (commit 64942199)

| Part | Verdict |
|---|---|
| Perrin and the patrol (aud5) | **FAIL** (1 Major, a small fix) |
| The kennel escape | **PASS** |
| The larder thief | **PASS** |
| The spoon | **PASS** |
| Gentle Perrin (aud7) | **PASS** |
| Saves, gentle (aud6) to challenge (aud5) | **PASS** |
| Nan's note and the lift | **PASS** (last audit's Major is fixed) |

No Blockers. Nothing I tried stranded Lee or lost his progress. No page errors.

## Ranked faults

1. **MAJOR (perrin). Leave the patrol unfinished until g70, and the cove is spoilt for good.**
   - Where: `gl-hq-cove`. Picture: `au5/shots/y1-cove110.jpg`.
   - See it: start the patrol, choose "Leave Perrin well hidden, and come back later", and go on with the story to g70. Perrin goes home by himself, but `inc.patrol` stays on. At g110 the three big yellow patches of lantern light are still painted on the sunny beach, with nobody there. They do nothing, and nothing clears them.
   - Two recruits who live in the cove, Saran and the beach child, never appear there again. They came back the moment I turned `inc.patrol` off by hand.
   - The game offers "come back later", so a child can easily do this.
   - Fix: in `washed()`'s g70 zone in `tools/godlee/hqincidents.py`, also set `inc.patrol` and `inc.patrol.away` to False. As a safeguard, add "not `quest.inc-perrin.end`" to the light pictures and to the two recruits' `when`. Add a test that looks at the cove at g110.

2. **Minor, fix first (larder). A cheese joke in the darkest scenes.** Blame Snooze and never say sorry: at g72 (the raid), g79 (the lamp is out) and g80 she still opens with "I hear that I eat cheese in the middle of the night." `last()` in `hqchallenges.py` has no stage limit. Fix: limit it to `hq.HQ_STAGES`, as the spoon does.

3. **Minor (perrin). Creeping back in looks wrong for a moment.** Lee comes out of the tunnel in broad daylight, inside the light, one step from the corporal, and nobody minds. At his first step it cuts to dusk and he is behind the rocks. It breaks the rule he has just learnt. Picture: `p2-back.jpg`. Fix: start the "creeps back" scene as he arrives, or send him straight from the cellar to the hiding place.

4. **Minor (perrin). Perrin is never seen to hide or to move.** He stands in front of the rock and of the log, in full view, one or two steps from a trooper. Lee walks to the log alone and Perrin appears there. At the end Lee walks to the tunnel alone, and Perrin says "We're through" from there. Fix: put him behind the rock and the log, and give him a short walk each time.

5. **Minor (perrin). With two friends along it looks silly.** Brakk and Saran stand beside the troopers, sometimes in the light, and the corporal sees only "a boy and a dog". They also crowd Perrin in the cottage. Fix: `alone` for the patrol and the cottage scene, `regroup` after it.

6. **Minor (escape). Catch the flower pot before meeting Marnie, and the catch doesn't count.** "Got it!", then "It won't budge. Marnie has a bag that might help", and it runs off again. It is the first critter he sees, so many children will chase it first. Fix: once caught, let it sit still until he brings the bag.

7. **Minor (spoon). The notebook can lag behind the row.** Wind up the Mayor twice before ever hearing Snooze, and she only says "Not while there are SIGNS." By the source, the notebook step still says to hear both of them, and signs are mentioned only in the next step. Mr Peck does point to Gilda, so nobody is stuck. Fix: mention the signs in the first step.

8. **Minor (looks). Lee stands in front of whoever he talks to from below.** The loftbuck, the sootwing, Snooze, Gilda and Mr Peck were half hidden. Charlee partly covers Perrin in the cottage.

9. **Minor (looks). The first patch of light is cut off straight at top and bottom**, where the others have round corners.

10. **Minor (larder). "She's right behind you", but she isn't.** Snooze is at (19,7), off the screen, when Miss Pettifer at (10,13) says it.

11. **Minor (only if Perrin's challenge is taken out later).** A save made in the middle of the patrol, loaded in aud7, opens in the cove at dusk with `inc.patrol` still on. Perrin can still be talked to. Leave the challenge in or out before Christmas, not after.

## What I played

**Perrin.** I walked it from the jetty to the cottage, with every wrong sound, and to the "sent" ending.
- The light is very clear: yellow with a pale edge. He was caught on the first lit tile each time, at (7,5), (7,8), (7,9) and (11,6). Charlee may stand in it.
- He can't get past. The patches fill the whole way across the beach, and going round the top of the log is caught at the tunnel.
- Ten times sent back in a row: always the same place, always able to go on.
- I reloaded at the rocks, after the seal, at the log, after the jetty, in the cellar and on the headland. All carried on correctly.
- I slipped away from the rocks and from the log. It was daylight in the cellar and on the headland, and dusk again when he crept back. Daylight returned after both endings and at g70.
- Talking to a trooper sends him back too. The clues are fair: seals, then a creaking jetty.

**Escape.** Talked to the loftbuck and Minnow before Marnie. Every wrong thing in the bag was tried on all five; each has its own joke. Reloaded with one of them half done. "Five out of five" came only when all were right first time. Both endings. The chase took 20 seconds with a simple chaser. Lee's own critters and party were unchanged at the check I made part way through; I did not compare them again at the end.

**Larder.** Clues before Miss Pettifer, all three wrong names, both wrong places, a reload while blamed, and a reload after the first half: she remembers it. Nothing is shut for good: he can still say sorry at g110, and the stores open again. Played to "job".

**Spoon.** Up to the top, reloaded, Mr Peck asked first (he won't), Gilda, Mr Peck, both reasons, the board. All three signs show and can be read. Left at the top until g110, it could still be mended, and I settled it for the Mayor.

**Gentle Perrin (aud7).** Both endings on foot. No patrol, no dusk. The yellow door and the bottle came later. The other three challenges are still in that build.

**Saves.** Real saves from aud6, loaded in aud5:

| Saved | In aud5 |
|---|---|
| Perrin, met, still deciding | The choice, then the patrol |
| Escape, two home, no bag | "It won't budge"; the two stay home |
| Larder, two clues | Third clue, then the question |
| Larder, Joss already met | Joss is gone until Lee answers, then "We're still here" |
| Spoon, both heard, one reason | Signs, second reason, the board |

For the escape I checked separately, with the same flags, that Marnie then gives him the bag.

**Lift, no dock.** Captain Ami on the jetty now offers "Sail to Sunmarch / Not now", before and during the patrol. I left Perrin at the log, sailed to Sunmarch, reloaded, sailed home and finished. After the last trip back she and the notebook entries were gone. Started at g60 and carried off by the story, she was waiting in Sunmarch at g62 with an entry in the notebook. At g70 the lift was off.

## What I didn't check

- The stage and the buildings were set with flags, not played from the start. "Go on to g70" was a change of stage. For the escape I didn't try it at all.
- Some later parts began from a set-up state beside the person, not from the jetty. The friends were put beside Lee by the script, not recruited.
- The main runs were at 1920x1080. The first slip-away run, the g70, late spoon and save checks were at 1280x720. I opened the patrol pictures at full size, and most of the rest side by side at half size.
- Endings not played: larder "pay it back", spoon "the spoon goes back".
- The lift from Frostmoor and Emberglen, and a dock built half way.
- I didn't time them against "two to four minutes": a script's speed isn't a child's.
- Sound, smoothness, a real Xbox pad or a TV. I read the notebook steps in the source; I only opened the first Quests page.

## Three improvements

1. Let Perrin run with Lee: hand in hand from the rock to the log to the tunnel. It is the moment the whole challenge is about.
2. Show the sounds: a splash and a seal's head, a rattling net, three troopers pelting down the jetty after a crab.
3. Let the signs be funnier to look at. All three small boards look the same from a sofa. A pillowcase on a stick, a banged saucepan and a gull on the chalk line would each get a laugh.
