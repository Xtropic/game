# Lighthouse headquarters, audit 3 (commit 549784f6)

| Part | Verdict |
|---|---|
| A. Step 2 recheck, cellar and cove | **PASS** (0 Blockers, 0 Majors) |
| B. Step 3, the ten brass gulls | **PASS** (Minors only) |
| C1. Deserter (`perrin`) | **PASS** (Minors only) |
| C2. The great kennel escape (`escape`) | **FAIL** (1 Major, a small fix) |
| C3. The larder thief (`larder`) | **PASS** (Minors only) |
| C4. The spoon (`spoon`) | **PASS** (Minors only) |

Nothing I tried trapped Lee, blocked the main story, started at a wrong time or paid twice.

## Ranked faults

1. **MAJOR (escape). Minnow is the recruit Hekla: the same picture, in the same colours.**
   - Where: `gl-lighthouse` (9,14), then `gl-in-hq-kennel` (7,6). Hekla stands at `gl-hq-cove` (16,9).
   - See it: with Hekla recruited and at home, start the escape. Minnow is by the kennel; go to the cove for the tide newt and the same girl is on the beach, with the same hat, jumper and crab bag. The girl who left the door open seems to be in two places. This breaks "recruits keep one face".
   - Cause: `inc-minnow` takes `ch-girl`, which is Hekla's picture turned by hue 110, and turns it by -110: straight back to the original.
   - Fix: `tools/godlee/hqincidents.py`, the `FOLK.update` above `escape`: a clearly different hue, or better another child figure, then redraw the people.

2. **Minor, fix first (spoon). Snooze may talk about something else.** If Lee hasn't yet had her Hurtlestone errand (`ch.settled` on, `sent.hurtle` off), the notice says "Hear them both", but her first talk is all about copper. The spoon comes only if he talks to her again. Fix: put the spoon talk ahead of the errand while `quest.inc-spoon.1` is on.

3. **Minor (spoon). It can't be settled while Clanghammer is broken with.** If Lee marches on Clanghammer after the row starts but before hearing Snooze, she only says "Give me a while" and "I'm ready to settle this" never appears. Still so at g104 and g110 with the break left on. Making amends takes the break off (read in the code, not played). It is the last incident, so it holds nothing else up, but the quest stays in the notebook. Fix: end it quietly if `kd.broken.clanghammer` comes on, or let the Mayor alone be enough.

4. **Minor (perrin). Out of date at g110.** `gl-in-hq-cottage` (3,5): "When the war's over I'm going home to visit", when the war is over. Fix: a g110 line, such as "I'm going home to visit on Saturday."

5. **Minor (perrin). Hobday says "I've lost my hat" while wearing a bright yellow cap.** `gl-lighthouse` (18,13), first talk. Fix: "I've lost my other hat", or lose something else.

6. **Minor (perrin). The grey boy is hidden at his best moment.** Arriving in the cottage, Lee is put at (3,5), right in front of Perrin at (3,4), so only Perrin's head and shoulders show as he says "It's warm". Fix: put Lee at (4,5) or (2,4).

7. **Minor (escape). Words and pictures disagree.**
   - Sootwing, cottage (6,5): "asleep... on its back, with its feet to the fire". It is standing with its eyes wide open. The same kind of fault was reported in audit 2.
   - Flower pot at the start: "goes past at great speed". It stands still, under the toast.
   - "All five of my lodgers": two more critters live in the kennel.
   - Loftbuck: there is no DO NOT EAT sign.
   - Perrin, cove (5,8): "sitting behind the rocks", but he is standing in front, with a suitcase.

8. **Minor (escape). The chase is short, and borrows somebody else's shout.** The newt always ends in the corner at (7,13), partly hidden behind Marnie. The toast "TOOT! Straight between Lee's legs!" belongs to the tea trolley in Clanghammer. Fix: widen the box away from Marnie, and let each runaway have its own shout.

9. **Minor (all). Other new people share a recruit's figure, recoloured.** Perrin is Bjarki, Marnie is Tuppence (still holding her fish), Hobday is Barnaby Twig, and Mrs Reddaway is Mrs Crumb with a purple apron. Clothes do differ, so not a Major, but these are named people with a story. Mrs Crumb lives on the same headland.

10. **Minor (gulls). No help when stuck.** The rail gives only the count. Four gulls are in rooms that must be built first, and nothing says so. Fix: one extra line at the rail, such as "HID SOME WHERE NOBODY HAS BUILT ANYTHING YET."

11. **Minor (gulls). It is collecting rather than hunting.** All ten are the same white sparkle as everything else, in plain sight; the words "behind", "under" and "up to its neck in a flower pot" don't match, as the sparkle is on open floor. The gulls on the rail look like yellow ducklings, and all ten already hang there before "Lee sets the last gull on its peg".

12. **Minor (step 2). The cove still goes dingy.** Cloud shadows were not turned off, so the sand was sometimes bright and sometimes dull brown. The cliff is calmer but still a repeating pattern, and the puffins still sit on floating green shelves. Fix: `clouds: false` for this map.

13. **Minor (escape, larder, spoon). An unfinished one stays in the notebook from g70 to g99**, when its people have gone and the trapdoor is shut. It can be finished from g100. Fix: hide it for those stages.

14. **Minor (spoon). Little changes straight away.** After settling it, neither Snooze nor the Mayor mentions it until g100. The board or notice is the only sign.

## A. Step 2 recheck

| Old fault | Now |
|---|---|
| Major: Lee vanishes behind the sea arch | Fixed. Lee and Charlee are clear at (19,11), (20,10) and (21,11). |
| Trapdoor like an upright chest | Fixed. Flat, and Lee stands clear of it. |
| Invisible grass tufts | Fixed. |
| Cliff like wallpaper | Better, see 12. |
| Cellar doesn't show its words | Fixed. Lantern, big knot, glow at the way out, no rug. |
| Trapdoor muddles the raid's stair; ladder length | Fixed by the new line. |
| Cloud shadows | Not fixed, see 12. |
| Lamp post in the net, rock over the water | Fixed. |

All 109 open tiles of the cove join up; nobody is cut off there, in the cellar, the lamp room or the five rooms.

## B. The gulls

- Found all ten with the pad. The count showed each time, from "1 of 10" to "10 of 10. Take them back to the rail", and the rail shows them.
- Reward: 100 coin and the keeper's brass gull, once. A second press gives only the "smug" line.
- Fair: every one can be reached. The notes make a good running joke with a proper ending.

## C. The incidents

- **perrin:** played both endings and "ask first". Saved and reloaded half way: he was still there. Hobday and Mrs Reddaway each say something different before, after, a stage later and at g104. The boy is grey, then in colour, with the yellow door on the wall; sent home, a bottle comes. The best of the four.
- **escape:** played both endings and the newt answer. All five can be reached. A chaser that looked for the newt about three times a second, with no route-finding, caught it in 1.4 to 5.7 seconds when nothing was in the way; it got stuck on a building or Minnow in the other runs, where a child would walk round. Sign, Minnow's and Marnie's lines all follow the choice.
- **larder:** all three clues, "think about it", both endings, and lines at g54, g55, g104 and g110. Joss, Elsie and Miss Pettifer can all be reached and block no door.
- **spoon:** all three endings; the third appears only once both reasons are heard. Notice or board appears, and the g104 lines come once.

**When they start:** nothing started at g35, with Bodge or Grimma waiting, with Pasang waiting, with a broken realm's envoy due, or at g70, g72, g79, g80, g99, g100 and g109. The deserter started at g37, g48, g49, g59, g61 and g69; at g110 the escape started instead. One at a time, one a stage.

**Trying to break it:** went straight to the council at g36 and the caravan at g60 with the storm under way: both played through to the next stage. Left each unfinished through g70, g72, g79 and g80: none of their people were there. At g100 Perrin had gone home by himself, and the other three waited. Sailed to Puddlebrook and back during the escape: it was as I left it. No script here touches Lee's own critters.

**Old things:** ledger (RB and Nan's marker), stores, news board, workshop, tower, garden, hall and dock markers, and Snooze's and the Mayor's usual talk all work.

**Words, size, privacy:** read every new line. British, short, kind, none about Kade, none spoken by the family. Largest ground picture 376 KB. Nothing private seen.

## What I didn't check

- Travelling with friends: I asked for Fizz and Mo, but only Charlee followed, so this is untested.
- The game was put at each stage by setting flags, not played from the start. Some later scenes began from a set-up state rather than one long walk. Main runs were at 1920x1080, but many repeats were at 1280x720 or smaller because the machine was busy.
- I checked that no script changes Lee's critters by reading, not by comparing before and after.
- Walking on through visiting day and the raid themselves with an incident open; I only looked at the headland at those stages.
- The full `hqrooms` test, type check and unit tests. From `hqincidents` I ran only `quiet` and `late`: both passed.
- Sound by ear, a real Xbox or TV, and speed on one.
- One page error came up with `hq.hall3` set by hand, the false alarm audit 2 describes. No others.

## Three changes that would make it most fun

1. Make the flower pot a real chase: more room to run, a wobble, its own squeak, and Charlee joining in.
2. Hide the gulls properly: a beak poking out of a pot or the straw instead of a sparkle, and Charlee barking when one is near.
3. Let Lee see the choices happen: the Mayor reading out the names at sundown with people shouting "Here!", and Elsie skipping round the headland.
