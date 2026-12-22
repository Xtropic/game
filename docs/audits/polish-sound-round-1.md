# Sound audit, round 1: FAIL

Commit 05efa2db (some runs on 4a45a7a3), 22 December 2026, by a `godlee-polish-auditor`. No blockers, 3 majors, 9 minors.
Shortened from the auditor's report; the "Answer" lines are the builder's.

## Major

1. **Most of the controls Lee uses all day are silent**: rows in the shop, settings, save page, ledger, rings and fight
   menu, choosing a move, changing target, B to go back, opening the notebook and friends page. Story choices and the war
   council do click, so it feels unfinished.
   *Answer: fixed for all of them in one place (`menuSound` in music.ts, called from main.ts after each step).*
2. **Bertram's long "nothing left" clip plays over Jude's voiced lines.** 19.6 s, overlapping two lines, at times louder than
   the voice, and starting over music that doesn't step back.
   *Answer: about 4 dB quieter, the music steps back under it, and it fades when someone speaks or the scene's music changes.*
3. **The falling star lands with a menu click** at about -43 LUFS, though the story says "like a giant bell being rung underwater".
   *Answer: it has a deep bell of its own (`star`).*

## Minor

1. The six-second New Game fanfare covers Lee's first spoken line. *Fixed: two short bells.*
2. New Game over an old save reloads the page, which cuts the fanfare off, and the first scene is silent until the next press.
   *Fixed where the browser allows sound at once; otherwise the first press still starts it.*
3. A on New Game with a save makes no sound. *Fixed with major 1.*
4. Big moments described in words have no sound: the launcher, the needle cracking, Daddy's slap, Nan's kettle, the Starwing's
   note, the great bell; the geyser uses the burp. *Fixed.*
5. The steam organ's notes play over a busy waltz. *Fixed: the music steps back while the pipes play.*
6. The Show drill has the same problem (from the code). *Fixed, and in the singing and drum drills.*
7. "Sound on (N)" names a key to a boy with a pad. *Fixed.*
8. Army results keep the war music on, while fights bring the place's tune back. *Fixed.*
9. Running from a fight has no sound (from the code). *Fixed.* One 1.1 s gap in the music, seen once on a busy Mac and not
   again. *Nothing changed.*

## Good, and must not be lost

Every map has a God Lee theme and no fight or scene has a leftover. Loudness is even over 65 tracks and 50 effects, and
nothing clips (highest real peak 0.87). Music drops about 8 dB under voices without pumping. Place tunes carry on after a
talk or a fight. Winning and losing sounds are short and kind. Volume settings work from the pad and survive a reload. No page errors.

## Not checked

The auditor cannot hear. No real Xbox, no usable slow-processor recording. Scenes were jumped to, not played through. 494 of
3,235 spoken lines have recordings on this Mac; 22 were measured.
