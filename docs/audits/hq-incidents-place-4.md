# Lighthouse incidents, place audit 6 (a87c4328; aud8 = challenges, aud9 = gentle)

| Part | Challenge (aud8) | Gentle (aud9) |
|---|---|---|
| Perrin and the patrol | **FAIL** (1 Major: a picture fault, small fix) | **PASS** |
| Kennel escape | **PASS** | **PASS** |
| Larder thief | **PASS** | **PASS** |
| The spoon | **PASS** | **PASS** |

Saves, aud8 into aud9: **PASS** (1 Minor). Lift, no dock: **PASS**. Rooms, cellar, cove, gulls: **PASS**.
No Blockers. Nobody was stranded, no progress was lost, and there were no page errors.

## Ranked faults
1. **MAJOR (patrol): at the happy ending, Perrin jumps back to the log.** `gl-hq-cove`, every time, both endings.
   - See it: after the jetty, walk Lee to (12,6). Perrin runs from the log to the tunnel (last seen at 12.0,5.9), then is instantly back at (11,9) for the next three lines. He says "We're through" from the log, half under the speech box, five tiles from Lee. In the same moment the troopers vanish, daylight comes back and the beach child appears, before the troopers say their crab lines. Pictures: `au6/shots/end0.jpg` to `end2.jpg`.
   - Cause: `inc-perrin-log` shows while `inc.patrol.2` is on and the quest isn't ended, and the ride doesn't move him for good.
   - Fix, in the `z([12, 5, 13, 6] ...)` scene in `hqchallenges.py`: hide `perrin-log` on `inc.patrol.over`, and add a Perrin at (13,6) shown on `inc.patrol.over` until the quest ends. Better still, say the two crab lines before `F: False` and `dawn`, so the troopers are there to say them.
2. **Minor (larder): stores can stay shut with nothing to say why.** Blame Snooze, then find Joss without saying sorry. The quest ends, Joss "works in the stores", and the stores still say SHUT. Saying sorry still opens them, but the notebook no longer mentions it. Fix: end the notice with "ASK FOREWOMAN SNOOZE", or clear `inc.larder.blamed` at the end of the quest.
3. **Minor (patrol): two troopers in one pile.** At (15,10) the tired one stands right in front of the tall one at (15,9), like a totem pole, and in the lantern light, not at the water. `sea3.jpg`. Fix: send him somewhere clear of (15,9), at the water's edge.
4. **Minor (escape): the caught flower pot sits under the SHOP label.** At (8,12) the word covers the newt's face. `e2-marnie.jpg`. Fix: move it to a free tile beside Marnie. It also says "Got it!" again each time he talks to it.
5. **Minor (saves): friends don't come back.** A save from inside the patrol, opened in aud9: Brakk and Fizz were still gone after Perrin's ending and on the headland. Fix: add `{"regroup": True}` to `calm`. Dusk and lanterns also stay until Lee's first step.
6. **Minor (patrol): Perrin runs through Lee.** On the way to the log his path crosses (9,9), where Lee has just stopped.
7. **Minor (patrol): Perrin still stands in front of the rock and the log**, in plain sight.
8. **Minor (spoon): the pillowcase picture looks like a red key**, and the chalk line is a plain white bar with no gull, though the words promise one.
9. **Minor (looks): Lee and the person he talks to still overlap** (loftbuck, sootwing, Gilda, Mayor, Marnie). In Frostmoor, Ami stands among the tree tops at the edge.

## Last audits' faults
- **Patrol left until g70: fixed.** I took saves from five states (before the first sound, after the seal, at the log, after the jetty, slipped away), set the stage to g70, walked on the headland, then went down on foot at g110. Every time: daylight, no lights, no troopers, Saran and the beach child there. The chalk writing was there too. In play he can only leave by slipping away; the other four I forced.
- **Creeping back: fixed.** He is behind the rocks (or the log) in the dusk at once. Three times running, and after a reload.
- **Friends: fixed.** Two friends stay away during the patrol and return after slipping away and after both endings.
- **Flower pot: fixed.** Caught first, it sits down, survives a reload, takes the bag, and counts once. None lost or doubled. Lee can walk off if it lands on him.
- **Larder, Joss and Elsie: fixed.** They were in the cove after only the blanket clue, after two clues, and after all three. Miss Pettifer's "You worked it out without me?" plays once.
- **Cheese joke: fixed.** Snooze says nothing about cheese at g70, g72, g79 or g80. Sorry reopened the stores at g52 and at g110.
- **Spoon signs: fixed.** (20,8), (14,6) and (17,8) are clear to see, can be read, block nobody, and go when the signs come down.

## Time
A script presses A far faster than a child reads, so these are the shortest likely times.

| Challenge | Script | Words shown |
|---|---|---|
| Patrol, right first time | 2 min 11 s | about 550 |
| Escape | 4 min 4 s in two parts, with a reload and a few extra talks | about 930 |
| Larder, found by himself | 3 min 11 s, about 25 s of it my walker catching on the blanket | about 400 |
| Spoon, with all the signs | 2 min 46 s | about 650 |

A slow reader will probably pass four minutes on the escape and the patrol. That is my estimate, not a measurement.
Gentle: Perrin 1 min 3 s, escape 2 min 29 s, larder 1 min 48 s, spoon 54 s.

## Other checks
- **Saves into aud9:** from the rocks, after the seal, the log, the jetty and slipped away. After one step: daylight, no lights, no troopers. I finished Perrin from the jetty save. Saves from the middle of the larder, escape and spoon also opened and the people answered.
- **Lift:** Emberglen g52 and Frostmoor g64: gull's note, Ami, home, and back with the errand unfinished. From Frostmoor I also finished the errand: she and the notebook entries were gone.
- **Rooms:** in and out of all five, the lamp room, cellar and cove. All ten gulls, the rail and its prize.

## Not checked
- Stages, buildings and friends were set with flags, not played from the start. Lee was placed on the headland for each run.
- A real pad (it was a faked one), a TV, sound, voices, and smoothness: this machine draws in software at about 9 frames a second.
- Spoon ending "the spoon goes back"; escape "It was me" in aud8; "five out of five"; a third friend; Sunmarch's lift this time.
- I read the lines I met, but did not do a fresh story, fact or privacy audit.

## Three changes for the most fun
1. Let Lee and Perrin run into the tunnel together, with the three troopers staring at a crab on the jetty behind them.
2. Draw the gull eating the chalk line.
3. Show the splash and a seal's head when the stone lands.
