# Menus and the first hour, round 2 (six majors only): FAIL

Commit d8056ace, faked Xbox pad, 1920 x 1080. Five majors are fixed, one partly. No page errors.
Pictures: /private/tmp/claude-502/s/962014160763/scratchpad/menus-audit2/shots

1. **Mrs Crumb's cart: FIXED.** After freeing it, the words say to tell Mrs Crumb and the needle points to her. Telling her moves the story on (h8-2-freed, h8-3-told).
2. **Nan's chores: FIXED.** After sweeping, words and needle move to the teapot; after pouring, to the door, then the sky trail (h22-1, h22-2, h22-3). Minor: if he pours first, the needle rightly shows the broom, but the words still say "Then pour the tea" (g22-2-poured).
3. **Party page: FIXED.** A on Clem: he joins, moves up, and the highlight goes with him. A again rests him. Nobody else changes (party-Clem-1, party-Clem-2).
4. **Cap page: FIXED.** In a new game, Lantern Night and the caps from later lands say only "Keep going with the story. This one is further on." The ladder hint reads properly (cap-pressA).
5. **Menu in fights: FIXED.** Menu opens the Guide from the move list, while choosing a target, and during a move. From the move list, B returned to the same fight, unchanged. The hint says "Menu: guide" (one-guide).
6. **Fight words in the outer 5%: PARTLY.** Moves now start 96 pixels in; the bottom hints end at 1024 and are 24 pixels high. Lee alone, and Lee with three friends and a six-move list, both fit without overlaps (long-menu, many-menu). Still outside:
   - **"B to go back".** Gulls fight, Gadget uppercut, A: the note wraps, and "to go back" sits at 1023 to 1050. The safe area ends at 1026 (one-target). Other long notes should wrap too. Fix: raise `cmdNote` when it wraps, in `battleScene.ts`.
   - **NERVE and its bar**, about 22 to 48 pixels from the top; the safe area starts at 54. The Guide tells Lee to break it. Fix: move it down, `battleScene.ts` line 934.

**Newly broken:** nothing else found where these changes are.

**Not checked:** a real Xbox or television, sound, catching the leaves, a full party of six, or Lee's own longest single list. Stages, friends and items were set by hand. The Mac was very busy, so I judged no timings, and I ran about 10 minutes over.
