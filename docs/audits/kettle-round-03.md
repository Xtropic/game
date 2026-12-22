# The Rainbow Kettle: audit round 3 (worktree at 20fae0c1)

**PASS.** No Blockers, no Majors, 10 Minors. This was a narrow round: the three Majors from round 2, and what their fixes could have broken. It was not a full audit.

## Round 2's Majors

1. **Warm-stone puzzle: fixed.** With the stone unmoved there is no way to the hat, and pushing up beside the ice stops Lee at 30,4. I then pushed the stone into place with real keys, got the hat and walked out again. A new unit test covers it. The hat's sparkle shows behind the ice, which is a good tease.
2. **Flat stickers round the maps: fixed.** The triangles and dolls' houses are gone. The edges are plain ice, striped ground and moss: simple, but nothing looks wrong.
3. **Waterfall in the Heart: fixed.** Frozen, it is a row of icicles set in the cliff. Running, it has a foaming foot, and the camera shows both the fall and the tank. The Glacier's Toe fall has a stone lip and sits properly in its cliff. One oddity is left (Minor 1).

## What the changes could have broken

- **All six ground pictures:** looked at side by side. No new faults. The largest is 1,137,014 bytes.
- **Wheels:** I turned eight with real keys. On six (w1, red, blue and waterfall wheels on the Glacier's Toe, plug, tank) the camera left first and the change came under it. The lava fades to black with steam rising, and it is much better. The other two are Minor 2.
- **Saving round a camera move:** the game puts off a save until the scene ends. I asked for one before and during the move, then reloaded: Lee was back beside an unturned wheel, free to move, with the right goal. After the scene, the change was kept and he walked down the new road.
- **Geysers:** all four throw him to the right place. They now look like spouting water. After the big one, the arrow is right at once.
- **The notice:** a proper board with papers, clear of the road. Reading it works.
- **The ending:** Ketil stands by the bell with new, funny lines, both when Hrefna joins and when she stays. His old figure across the lake is gone. The lift works both ways.
- **Everything else:** parts 1 to 6 all pass with real keys. All 17 adventure unit tests pass, including "never trapped" at both stages.

## Round 2's Minors

| | Now |
|---|---|
| 1. Notice has no picture | Fixed. There is still no goal line after reading it. |
| 2. Ketil out of date in the Heart | Fixed |
| 3. Arrow after the geyser | Fixed |
| 4. Camera arrives late | Fixed on six of the eight wheels I turned |
| 5. Cut cliff edges | The two strips at the map edges are gone. The square cut right of the snow stair is still there. |
| 6. Rainbow colours over cliffs | Mostly fixed. Cliffs are now plain rock, with a little red still showing behind them. |
| 7. Geysers look like flowers | Fixed |
| 8. Steam like bubbles | Mostly fixed. Over pools it is still faint discs. |
| 9. Old Salt's knot | Fixed |
| 10. Goal lines give answers away | The drum line is fixed. Others, such as "Turn the blue wheel", are left. |
| 11. Grumblecrust changes animal | Left, waiting for the new pictures |
| 12. Moon on the plates | Fixed: a flame, and a round mark for the drum |

## Minors now, worst first

1. **The Heart's waterfall lands on lava and nothing happens.** `gl-uk-heart`, 42.6,13. The words say it drops into the tank, but there is open lava between them, and it runs for good without cooling any. That breaks the one rule the place teaches. *Fix:* a patch of black rock under the fall, and a stone gutter from there to the tank.
2. **Two wheels still change before the camera gets there:** the Geyser Field wheel sent east, and the Organ Cliffs wheel. `watched()` in `tools/godlee/adventures.py` only finds a camera move at the top level, and these sit inside an `iff`. *Fix:* look inside the `iff` branches too.
3. **The square cut in the cliff** right of the snow stair (`gl-uk-frost`, about 35,14).
4. **The ice walls are still flat slabs** with a straight foot (`made/icewall`, 28,4).
5. **Some goal lines still give the answer.**
6. **No goal line after reading the notice**, only a passing message.
7. **Grumblecrust's two shapes**, as above.
8. **Faint discs of steam over the pools.** This may be shared code.
9. **The snow stair still looks a little like a metal shutter.**
10. **A stale face for an instant.** One picture, taken as a line opened, had Lee's name beside Orla's portrait, with no words yet. From the code, the face is only redrawn on the next frame, so on a normal TV it should be too quick to see. Shared code (`src/ui/dialogueBox.ts`): draw the face in `show()`.

## What I could not check

- The whole place in one unbroken run, or arriving from the real story. Each part started from set-up flags.
- Music by ear, smoothness on a real TV, and an Xbox pad.
- Whether careless play loses. Fights were on auto: four wins, 23 to 28 seconds each.
- Reloading at every possible moment. I tried before, during and after a camera move.
- I didn't re-read the unchanged lines or re-check their facts.

## Three changes that would make it most fun

1. **Finish the waterfall.** Water crashes down, black rock spreads under it, and it races along a gutter into the tank.
2. **Make geysers a toy.** A rumble first, a higher launch, Charlee's ears flapping, and a hidden ledge that needs two in a row.
3. **Use the idea in the boss fight.** Grumblecrust heats up every few turns, and Squirt bottle or Frost spray makes him stiff again.
