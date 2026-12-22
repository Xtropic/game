# Emberglen audit, round 3

**PASS: 0 Blockers, 0 Majors, 12 Minors.** Both round 2 Majors are fixed. I found no way for Lee to get stuck. Fix Minors 1 and 2 first, because a child will notice them.

## Is round 2 really fixed?

| Round 2 finding | Now |
|---|---|
| Major 1: never told where to call the debate | **Fixed.** I played the cave, Dr Tansy and the horn in all six orders. The goal line always named one unfinished job, the needle always pointed to it, and every order reached g53 (the debate). |
| Major 2: slabs like TV static | **Fixed.** Clean boardwalk between the pools. |
| 1 White patch on the small stone house | **Fixed there.** The same fault shows on another house (Minor 1). |
| 2 Una's hat | **Better.** The flat cap is gone. The resemblance is accepted. |
| 3 Feuding after the handshake | **Fixed** in the source: Orm and Thorbjorn both change at `glDebateDone`. |
| 4 Shop signs | **Fixed.** Anvil, shield, towel, bun and game board all read clearly. |
| 5 Old Grumbler cut off | **Fixed, and splendid.** The whole spout shows. |
| 6 Chairs | **Fixed.** Four chairs, clear of the roof. |
| 7 "That's one" | **Fixed.** I saw "Good! Still to go: Thora the shepherd and Big Helga the smith." |
| 10 Una friendly after Lee marches on the land | **Fixed.** She is cold and offers no quest. |

**The sliding view (`view.up`).** It came back to 0 after the quest eruption and after the chairs. It can't be saved half way: autosave waits until the scene is over, and the save I checked during the eruption didn't contain it. The menu can't open during a scene either.

## Minors, worst first

1. **White patches on the wooden-fronted turf houses in the old valley.**
   - **Where:** `gl-emberglen`, the bakery (24,8 to 28,10) and the house by the cave path (4,9). A bright white triangle sits between the roof and the hanging banner, with a smaller one behind the chimney.
   - **Why it matters:** it breaks Mathew's "no white patches" rule. At 1920x1080 the triangle is about 25 pixels wide.
   - **Fix:** make the white transparent in `tools/godlee/props/emberglen/longhouse.png`, then repaint the old valley. The districts' copies look clean.
2. **Cloud shadows make Emberglen gloomy.** Frostmoor's were lightened, but these weren't. On ground that is already black, whole screens go dim: the Long Fire court, Granny Runa's street and Bun Square. About a quarter of my district screens were affected. **Fix:** use Frostmoor's lighter setting here too.
3. **The lanterns go out at night.** They glow by day, but in Steamrift at night (g54) every lantern is dark while the doorsteps are lit. **Fix:** give `made/lantern` a light at dusk and night.
4. **The great spring doesn't look hot.** It is plain blue water, and Dr Tansy's three "different" springs are three identical blue puddles. She says one glows. The districts have lovely rainbow pools. **Fix:** use the `hotspring` picture for the great spring, and tint Tansy's three differently.
5. **Una's reminder still lists all three witnesses.** The pop-up is right, but if Lee goes back to her after seeing Leif, she names Leif again. **Fix:** use the "still to go" list there too.
6. **Indoors there is no way back to the story.** Rooms show "look in the spring cave (north-west)" with no needle, and that direction means nothing in a house. **Fix:** in rooms, say "The story goes on back in the old valley."
7. **There is no goat in the best chair.** The text says there is (Steamrift 34,4). **Fix:** draw one, or change the line.
8. **The fish-smoker's yard has no fish.** The "fish racks" are a washing line of trousers (Ashfell 33,22). **Fix:** hang fish on it.
9. **Birta isn't on her bridge.** She says "This bridge is fine" but stands one tile west of it, at the water's edge (Steamrift 24,26). **Fix:** start the bridge one tile further west, or move her to 25.
10. **Speech marks inside speech marks.** Hild's "What are you thinking about?" and Ylva's "Your king is in trouble, you old turnip" both end `""`. **Fix:** single marks inside.
11. **Una has no portrait when she talks**, though Mathew's rule gives recruits one.
12. **The path to the east gate** (30,12 to 33,15) still has ruler-straight edges.

## What I did, point by point

- **Breakers:** the builder's test passed. My own runs covered:
  - both chiefs and the three jobs in all six orders;
  - Una's quest with one witness, an early return, then the finish;
  - the eruption, the chairs and the marched-on state.
  - No page errors. The only quest I reloaded part-way was Frostmoor's.
- **The way:** signposts speak and glint. The districts say which gate leads back.
- **Looks:** I viewed 28 district and tube screens, all 10 rooms, ten old valley screens and six at night. No two houses alike side by side, black rock at the edges, no clouds round it.
- **Words, facts and story:** I read every line in the source. It is British, short and funny. I found no false fact, nothing about Kade in the new town, and no family member fighting.
- **Files:** the largest picture is 1.04 MB and the ground pictures are under 0.7 MB. Nothing private found.

## What I couldn't check

- An Xbox pad, 1920x1080, stutter, and how the music sounds.
- The story fights and the wild critter fight. I opened the critter question but didn't fight.
- A reload in the middle of the eruption. I checked the save instead.
- Arriving by boat. I set later stages by hand.

## Three changes that would make it most fun

1. **Let Old Grumbler go off by himself** every few minutes, so Lee can count down and be there. Add a shake and a proper roar: the sound is a burp at the moment.
2. **Make the king's game a real puzzle.** The words still give the answer away. Show the board and let Lee slide the king three times.
3. **Let Biscuit lead the sheep through town** to the bakery, with Lee turning them round.
