# Menus and the first hour, round 1: FAIL

Commit 47fce908. No blockers, 6 majors, 11 minors. Played with a faked pad at 1920 x 1080, at about 60 frames a second. No page errors.
Pictures are in /private/tmp/claude-502/s/962014160763/scratchpad/menus-audit/shots .

**Time for a child reader** (estimate: 2.6 words a second, plus walking and fights)
- First fun (pillow fight): about 3 minutes, 265 words.
- First real fight (gulls): about 5½ minutes.
- First new friend (Keeper Wren's critter): about 40 minutes, roughly 4,000 words. Pieced together from four runs.

## MAJOR

1. **The needle points to the wrong place after Mrs Crumb's cart is freed.** Stage g8: talk to her, then free the cart. The words say tell Mrs Crumb, but the needle stays on the empty crates ("Crates of this and that"). Cause: `goals.g8` has `?glFlourAsked` but nothing for `glFlour`. Fix: put `gl-puddlebrook?glFlour: [20,7]` before it.
2. **The needle and words don't move on during Nan's chores.** Stage g22: sweep the floor. The needle still points at the sweeping spot, where A now gives "Lee's bed... He's not tired yet", and the words still list all three chores (q12-stuck). Fix: goals and objectives that follow `glChoreSweep` and `glChorePour`.
3. **The Party page changes the wrong friend.** With Mo, Peg and Clem, press A on Clem: he joins and jumps up the list, but the highlight stays on row five, now Peg. Press A again to undo it and Peg joins too (zz007, zz008). Fix: after `setTravelling` in `gameMenu.ts` `choose()`, set `this.i` to that friend's new row.
4. **The Cap page gives the story away from the first minute.** New game, Menu, Cap, fifth row: "Lantern Night: the Launcher went green and flew east" (y001). That is the first scene's surprise. Other rows are written to name lands he hasn't reached and "End the Emberglen feud" (`caps.ts`). Fix: show only "Keep exploring" until the story reaches it. Some hints also read wrongly: "How to find it: Held Mr Pottle's ladder".
5. **Fights name a button that does nothing.** Every fight shows "Menu > Guide: guide". Pressing Menu did nothing (p10). The Guide's introduction also says it opens "even in the middle of a fight". Fix: make Menu open the Guide in fights, or remove the hint. `battleScene.ts` line 999, another session's file.
6. **Fight words sit in the outer 5% of the screen.** The move list starts about 30 pixels from the left, and the bottom hints about 25 from the bottom, at about 21 pixels high (f37). A television that trims its edges could cut off the moves. Same file.

## MINOR

1. The Guide says "X: dance". X makes Charlee sniff. It also says "Handy keys" on a pad. `topics.ts`, basics.
2. The Guide has a heading "KITH", a word from the other game (b046). `GROUP_NAME` needs "Critters".
3. "Guide 1 new" glows after the pillow fight, for a page he was never shown: `hush("leaving")` marks it met but not read. After the stall it says 2 new.
4. The market lesson is easy to miss. Nothing sends Lee to the harbour, there is no sign at the steps, and the two stalls in the square are empty.
5. Small words: Lee's friends (Y) and the ledger, about 20 pixels; "Wounded", about 20 with no backing. "Menu" fades into cobbles and flags.
6. On the Gear page, LB and RB do nothing once a slot is open, though the footer still offers them.
7. Hard words: "Composure: braces", "slipping blows", "timing window +6%", "Hits x1.00". The shop's honey salve never says it heals.
8. Lee's finisher is called "Opening", "one exact cut". He has a wrench. "Pick Opening" puzzles.
9. Lesson wording: Daddy says "Press A just as the ring closes!" before any ring or menu. "Run, right at the end" is wrong when "Let them go" follows it. Sid's steel bucket isn't drawn.
10. Harbour: a white patch in the round chimney of the house left of the steps (w011). There is no needle back to town.
11. The Settings row "Screen size" is cut through at the bottom until he scrolls. The notebook's Combo Book is 12 identical "???" lines.

**For other areas:** Mr Pottle's copying game is plain flat shapes, unlike the rest (w034). The Lantern Night contest is about 570 words with no play.

## Good: keep it
- The pillow fight: early, funny, and wrong choices and early presses did no harm.
- The stall lesson copes with buying nothing, buying something else, and refusing the sock. It doesn't repeat.
- The Gear lesson kindly allows a second try, then lets go.
- Quests works empty and full, with the main story first.
- The SHOP sign and speech without a portrait are clear.
- Saving asks before overwriting. Continue works after a reload, and music volume is remembered.

## Not checked
- A real Xbox or television, sound, and voices.
- Losing a fight: pressing A with no timing still beat the gulls, so I never saw the retry.
- Tea pouring, leaf catching, and typing a critter's name with a pad.
- The Party, ledger and army lessons as he would meet them. Later menu pages were seen with story flags set by hand.
- Loading a slot, and every ledger page in detail.
- The whole first hour in one sitting: I skipped ahead between runs.
