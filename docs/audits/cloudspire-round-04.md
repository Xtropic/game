# Cloudspire, round 04: narrow recheck

**PASS.** 0 Blockers, 0 Majors, 7 Minors. Checked at commit 66b9d7d4.

This looked only at the round 03 fixes and what they might have broken. It was not a full audit. **[seen]** means in the built game with real key presses or in a photograph of it; **[read]** means from the content or code only. Tiles are x,y. "City file" is `tools/godlee/city_cloudspire.py`.

## Why the round 03 Major is closed

- The chase plays from Choden to the hat: Market, Weavers' Quarter, docks, back to her. All 12 hops move on. The wrong answer keeps the thief there; the right one moves it on. She pays 60 coin and the hat. [seen]
- Choden's reminder was true when I asked in the middle step, on the bottom street, and after the thief had left for the Weavers' Quarter [seen]. The Favours page uses the same three sentences [read].
- It survived a house, a loop through the docks and Weavers' Quarter, and a reload in the Market and in the Weavers' Quarter. Nothing turned up early in the Weavers' Quarter. [seen]
- **It is not true that the thief stays in sight all the way.** See Minor 1. I call it Minor because Lee sees which way it jumps, most messages back that up, the reminder is now right, and a few more steps the same way bring it into view.

## Minor, worst first

1. **The thief still lands off the screen on 10 of 12 hops.** [seen, measured] It hops when Lee is two tiles away and lands 5 or 6 tiles further on, but the view reaches only about 6 tiles sideways and 3 or 4 up and down. If Lee stops when it hops, it is gone. Sideways hops need one or two more steps. The clearest cases are Market 34,18 to 35,23, Weavers 25,9 to 22,14 and Weavers 18,16 to 12,17. Only the hops to Market 14,17 and 30,23 landed in view. Fix: hops of about 4 tiles sideways and 2 down, or let it hop when Lee is one tile away. (City file, `csthief`; the two-tile zone is in `tools/godlee/cities.py`, `quest`.)
2. **The thief is partly hidden at two stops.** [seen] At Market 25,24 it is half behind the green stall. At 30,16 it overlaps the woman in blue. Fix: move each a tile or two.
3. **Some stalls stay open while the city hides.** [seen] Seven are covered. Those near Market 10,19, 13,19 and 35,19 still have goods out and nobody there, two of them right beside covered ones. Fix: three more covers in `hiding`. (Chimi's tea stall is rightly open.)
4. **The Deputy Mayor's line is still untrue.** [seen] "The only one left on the street", with Chimi, Choden, Pem and the Warden outside too. Fix: "one of the last on the street".
5. **Kite strings are tied to walls and cliffs.** [seen] At Market 8,11, 26,11 and 43,21, Weavers 25,14 and Docks 22,15 the reel hangs on a wall or rock face with a faint dark patch behind it. The kites themselves look good. Fix: stand them on open ground where that blocks nothing, and drop the shadow.
6. **Thanks still wait for Dema.** [seen] Ring the bell, meet the three friends, then visit Tsomo before Dema, and she only says "Sit, sit". Her thank-you comes once Dema has been told. The kites now go up with the bell, so this matters less. Fix: use `quest.csbell.4` for the thank-yous too.
7. **Small rooms are still mostly brown sides.** [seen] The side walls now match left and right, with no uneven posts. In the Bell Tower and Cheese Cellar over half the screen is still plain planks, and the carried-on back wall is greyer than the room's own.

## What I checked

| Question | Answer |
|---|---|
| Hiding city | Covered stalls with a note, empty streets in all four districts, and worried lines that replace the cheerful ones. [seen] |
| Quests while hiding | Yak, parcels and missing green: all started during the hush. The yak finished during it; the green was finished before the bell; the parcels were all delivered before the bell and paid after it. The hat chase was started and moved on, but not finished, in this state. [seen] |
| "After you" | Played to the end. The bell rings, the streets fill, Dema joins and leaves her spot, and Kuenga speaks about the bell. [seen] |
| Kites | In all four districts, nine places. [seen] |
| Tsomo, Penjor and Nima | In the street at Market 27,13, 25,13 and 29,13 [seen]. Their rooms' versions are switched off by the same flag, so they can't be in two places [read]. After the laugh they are gone from the street, and each was back in their own room with a thank-you [seen]. If Lee never talks to them, they simply stay in the street [read]. |
| Started, then g100 before the bell | The city stays hidden, the lines still make sense, and it finishes with Dema joining [seen]. I set the stage by hand; the scene that really does it keeps the hush only if the quest is under way [read]. |
| New breakage | No page errors in any walk. No blocked path met. The city's own 20 unit tests pass. |
| Four districts | 17 views side by side, plus the kites and 8 rooms. Nothing Major. The flat outlined trees and crates beside painted houses are still there, as in round 03. |

Two of my walks ended marked "failed" for one reason: I asked Lee to walk to Docks 22,17, which is solid cliff. That was my mistake, not the game's.

## What I did not check

- Real sound, a real pad, a real Xbox, speed or stutter.
- The raid scene and the g100 scene themselves: I set their flags by hand.
- The Favours page on screen this time; the three save slots; shops; fights; the map quest; the dyeing game.
- "After you" never started, then g100: read only.
- Facts, music and every line: only the changed or spoken ones were read. Not every room was photographed.

## The three changes that would make it most fun

1. **Shorter hops with a look back.** Keep the thief on the screen and let it wave the hat before it goes. This also cures Minor 1.
2. **Boats after the bell.** The scene promises sky-boats sailing in; let one or two move at the piers.
3. **A twitching curtain.** While the city hides, one door that opens a crack and shuts as Lee passes would make the bell feel even better.
