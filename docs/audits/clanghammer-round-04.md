# Clanghammer, audit round 04 (narrow recheck, fresh eyes): PASS

No Blockers, no Majors, eight Minors. This was not a full audit: it covers round 3's three Majors, Snooze's two jobs, and what those fixes could have broken.
Audited on the finished build of 1a0e090d (the joined version), in Chromium: walked with real key presses at 640 x 360, photographed at 1920 x 1080.

## Round 3's Majors

| | Now |
|---|---|
| M1 Top town empty from g37 | **Mended.** Five townspeople are there at every stage looked at (g34 before and after the engine, g35, g36, g37, g40, g52, g66, g90, g108, g110). All five were talked to at g34 before, g34 after and g66: the lines change when the engine runs. At six of those stages, every door, gate and stair on the map, every person, and every tile where Lee can arrive from another map was free and reachable. |
| M2 Houses half one colour, half another | **Mended enough to pass.** All eight looked at close to. No blue or teal walls, no speckles. A milder difference between the two walls is left (Minor 2). |
| M3 Torn paint by the market stair | **Mended.** Cobbles run up to the stair on both sides. (6, 2) is clean. Small scraps are left behind the engine hall (Minor 3). |

## Snooze's two jobs

Played four ways, plus a check with the mine marked as already finished. Every one behaves.

- **Valve opened before she asks:** she thanks him, and the job is finished. Only the next talk brings up the mine.
- **No:** the next talk brings up the mine. After that she offers the Old Workings again. Opening the valve later still gets the thanks.
- **Yes:** she repeats the way and doesn't mention the mine. Lee can still walk up the stair at (8, 0) into the mine. Valve, thanks, then the mine.
- **Mine already finished** (set by a flag, not played): the Old Workings are still offered and can be taken.

One way round it is left: the notice board (Minor 1).

## Minors, worst first

1. **The notice board gives the mine away early.** Lighthouse, board at (20, 12), stage g35, before Snooze has been spoken to: "a note from Forewoman Snooze: No copper from the Hurtlestone Mine, and one uncle who hasn't come home." It starts nothing, but she is meant to hold it back.
   Fix: in `tools/godlee/gathering.py`, pin the `hurtle` note only when `ch.settled` is set.
2. **Some brick is still two shades.** The shaded wall takes the new colour and the lit wall stays orange. Plainest: Terraces (17, 5), top floor olive on the left and orange on the right; Market (8, 14) and its neighbour left of (31, 29), mustard and orange; Old Workings (42, 16) and Terraces (14, 19), crimson and orange.
   It can pass for light and shade, so it isn't failed. Fix: a smaller turn still, or none, on those houses.
3. **Small scraps of old painting are left in the top town.** A green one behind the engine hall, about (20, 1), and a few pale orange chips on the cobbles, about (22, 4), (20, 13) and (9, 10). Fix: the same cobble patch.
4. **Some washing and bunting is still tied to nothing.** It no longer crosses doors. Terraces (17, 5): both ends stop in the air. Market, about (11, 17): the line runs across a lamp-post. Top town, about (21, 9) and (10, 13): one end of the bunting stops in the air. Fix: move the ends on to walls, or draw a pole.
5. **Mrs Batch never moves on.** At g66 and after she still says "I haven't been able to shout it all day!" Fix: "I do love shouting it!"
6. **The Yards waterfall** (44, 17) joins the river now, but keeps a hard, bent white stripe along its lip. Soften it.
7. **A seam across the tall towers**, Terraces (17, 12), Market (31, 29), Yards (10, 7): a hard line half way up where a floor has been repeated. Blend it.
8. **Purple flowers overlap the edge of the mine's stair** at `gl-clanghammer`, about (7, 1), and seem to grow on bare rock. Move them.

## Nothing broken by the fixes

- Steam and bunting are absent before the engine runs and there after it.
- The mine's stair and signpost are painted, can be read, and work.
- The signs and Snooze now say "the gap in the rocks", and the directions are right: all four gates and stairs of the top town were walked there and back, and the mine's stair was walked up.
- If Lee has broken with Clanghammer, the three grown-ups in the square answer coldly; the two children carry on playing.
- `tests/e2e/godlee3.mjs` passed from start to end on this build: engine hall, Snooze, the drill, the pass battle, Snooze joining at g35, and on to g40. No script errors.

## Not checked

- An Xbox pad, real sound, smoothness on a TV.
- Losing the pass battle, saving and loading, and the mine beyond its first map.
- Top-town talk at every stage: heard at g34 and g66 only. Who is there was read from the running game at the rest.
- The rest of the city, and round 3's other Minors.
