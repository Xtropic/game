# Lighthouse headquarters, audit 4 (commit d8dd1657)

| Part | Verdict |
|---|---|
| Deserter (`perrin`) | **PASS** |
| Great kennel escape (`escape`) | **PASS** |
| Larder thief (`larder`) | **PASS** |
| The spoon (`spoon`) | **PASS** |
| Nan's note and the boat lift | **FAIL** (1 Major, a small fix) |
| The ten brass gulls | **PASS** |

No Blockers. Nothing I tried stranded Lee. The Major is that Captain Ami, on the jetty at home, appears to refuse the lift she has just promised.

## Ranked faults

1. **MAJOR (lift). On the jetty at home, Captain Ami doesn't take Lee back, and tells him to build a dock.**
   - Where: `gl-lighthouse`, Ami `marisol-lh` at (14,19); the thing that works is a plain sparkle, `inc-lift-home`, at (18,19).
   - See it: no dock, g62, take the note, sail home with her. The message says "Captain Ami will wait on the jetty, to take you back." She is standing on the jetty beside a red boat. Talk to her: "Letter for you, mate... The bridge is still down, so you'll want a boat. Build me a dock, it's in Nan's ledger, and I'll run you to every ring there is." With that letter and the Countess errand done: "The sea's that way, mate. Probably." No offer to sail either way. A child will believe he must find 120 coin and three recruits to get back.
   - What softens it: the gold needle points to the sparkle, and the Quests page says "Captain Ami's boat is waiting on the jetty".
   - Fix: while `inc.lift.from` is on and `hq.dock1` is off, put the "Where should Ami's boat go?" question first in `marisol-lh`'s talk (as `last()` does for Snooze and the Mayor). Keep the sparkle, or move it beside the red boat.

2. **Minor, fix first (lift). An unfinished errand leaves the lift on for good, and stops all later notes.**
   - See it: note at g52, sail home, start Perrin, sail back without finishing, then finish him when the story brings Lee home at g60. `inc.lift` stays on. At g61, g62 and g64 Ami stands in Sunmarch and Frostmoor with no note and nothing in the notebook, and no new note comes, because the gull waits for `inc.lift` to be off. It clears only if Lee takes the pointless trip.
   - The same thing survives g70: leave Perrin unfinished at g64 and `inc.lift` is still on after the g70 tidy-up, which runs only if `inc.note` is on. By the rules she would then stand in all three towns from g100.
   - Fix: in `end()`, turn `inc.lift` off when `inc.lift.from` is off; and let the g70 tidy-up run on `inc.lift` as well as `inc.note`.

3. **Minor (lift). Half way through, the notebook doesn't say how to get home again.** Back in Sunmarch with Perrin still waiting, both the note and "The way back" have gone; "Somebody in the cove" only says to use the trapdoor. Ami is beside him as he lands, but not once he walks off. From g60 it is worse: start Perrin there, take the caravan, and at g61 there is no Ami and no way home without a dock, though the quest is still listed. Fix: turn `inc.lift` on when Lee leaves with one unfinished and has no dock, and add "Captain Ami will take you" to the step.

4. **Minor (lift). With an envoy waiting, Nan's note leads to nothing.** Note at g62, then Emberglen is broken with, then sail home: only Grimma, at (11,11), and no storm. After Lee makes amends the storm starts when he next crosses the path, so nothing is lost. Fix: a message such as "Somebody is waiting to see you first."

5. **Minor (lift). Ami is cheerful in a sad scene.** Frostmoor at g67 with a note still out: she is at (16,20), "Back to the lighthouse, mate?", while the camp is hushed. Fix: hide her at g67.

6. **Minor (lift). Kade stands on Ami's toes in Sunmarch.** She is at (3,10) and he is at (3,11), so his head covers her boots, and the critter sparkle is on the other side at (2,9). Everybody can still be reached. Frostmoor and Emberglen are clear. Fix: move her to (3,9), after checking that the camel at (5,8) is clear.

7. **Minor (perrin). With two friends, Perrin is hidden at "It's warm".** In the cottage the friends stand on him, at (3,4), with Brakk behind and Fizz in front. With only Charlee he is clear. Fix: `alone` before that scene and `regroup` after it.

8. **Minor (escape, larder). Lee stands in front of whoever he is talking to when he comes from below.** Loftbuck (17,5) and the sootwing (5,4) are half hidden; so is Joss (9,6). They can be seen before he walks up.

9. **Minor (gulls). Still collecting rather than hunting.** Every gull is the same white sparkle as everything else, and on the rail they look like yellow ducklings.

10. **Minor (cove). The puffins still sit on floating green shelves.**

## Was each old fault really fixed?

| Audit 3 fault | Now |
|---|---|
| 1. Minnow looks like Hekla | Fixed. Black pigtails, green top; Hekla was on the beach in the same run. |
| 2. Snooze talks about copper first | Fixed. With her errand waiting, the spoon came first, and the copper came after it was settled. |
| 3. Spoon stuck if Clanghammer is broken with | Fixed, by reading the code; not played. |
| 4. Perrin out of date at g110 | Reworded, by reading; not played. |
| 5. Hobday's hat | Fixed. It's an umbrella. |
| 6. Perrin hidden in the cottage | Fixed with Charlee alone; see 7 for friends. |
| 7. Words and pictures | Fixed. |
| 8. Short chase, borrowed shout | Fixed. More room, and no "TOOT!". |
| 9. New people share recruits' figures | Minnow changed. The others still do; clothes and colours differ. |
| 10. Gull rail gives no help | Fixed. "Some are in rooms that aren't built yet." |
| 11. Gulls are only sparkles | Not changed; see 9. The rail does start empty and fill up. |
| 12. Cove goes dingy | Fixed. Bright in every picture. Puffins not changed. |
| 13. Unfinished ones listed from g70 to g99 | Fixed, by reading the code. |
| 14. Snooze and the Mayor silent afterwards | Fixed. Both spoke of it straight away. |

## The note and lift, with no dock

**Sunmarch (g62):** note by the well, one step from Azar. The Quests page said where to go. Refused Ami, and she waited. Went home, left at once, and she still took him again. Up the path: storm. Met Perrin, sailed back half way, sailed home, saved and reloaded: he was still there. Brought him up, sailed back, and Ami and the notebook entries were gone. Azar then offered "Ride tonight".

**Frostmoor (g64):** the same, but sending Perrin home. Back at (15,20), then Oyun started the main job as usual.

**Trying to strand him:**

| Tried | Result |
|---|---|
| Refuse the boat; leave at once; leave half way | Always a way on |
| Save and load at home | Same place, same way back |
| Go home with an envoy waiting | Way back open; see 4 |
| Dock built while at home | Usual boat with every land, Sunmarch included; the lift is tidied away |
| Dock built while a note is out | Usual boat home; storm starts |
| Go on from Sunmarch to Frostmoor with the note out | Ami is in Frostmoor instead |
| Reach g70 with a note out | Note put away; nothing starts |
| Reach g70 with Perrin unfinished | He goes home by himself; see 2 |
| Two friends along (Brakk and Fizz) | Followed there and back; see 7 |

## The incidents and the gulls

- **perrin:** both endings, "ask first", Hobday and Mrs Reddaway.
- **escape:** all four quiet ones found; the flower pot was caught in 9, 9 and 12 seconds by a chaser that goes round corners. Played the newt answer and "It was me". Lee's own critters were the same before and after. A chaser that only pushed straight at it got stuck on the hall; a child would walk round.
- **larder:** all three clues, then the job. Miss Pettifer, Joss and Elsie each had something new to say.
- **spoon:** both reasons heard, then the third answer. The board appeared at once.
- **gulls:** all ten, in every room. 100 coin and the charm, once only.
- The builder's own `nudge` and `liftSunmarch` tests pass, but they never talk to Ami on the jetty, so they miss fault 1.
- No page errors. Cove ground picture 372 KB.

## What I didn't check

- The game was set to each stage with flags, not played from the start. The dock, the envoy and the friends were set the same way, not built, fought for or recruited.
- I didn't sit through Azar's night ride: my script ran out of time in it. I set Frostmoor by hand after it.
- Emberglen: note, ride home and back only. At g60 I ended Perrin with flags for fault 2.
- This time I didn't play `escape` "say nothing", `larder` "pay it back", `spoon` "drawer" or "meeting", or any line at g100 or later.
- Ami standing in the towns from g100 (fault 2) is from the rules, not seen.
- Main runs were at 1920x1080; the stranding checks were mostly at 960x540 and the gulls at 1280x720.
- Sound, speed, a real Xbox pad or a TV. I read the incident, note and gull lines, not every line on the headland.

## Three improvements

1. Let Ami have a joke of her own on each trip: one line going home, one coming back. Now she says exactly what the ordinary boat says.
2. Show the gull. A real gull landing on Lee's cap with the note would be the best laugh in it; now it's only words.
3. Hide the brass gulls properly: a beak poking out of the straw, and Charlee barking when one is near.
