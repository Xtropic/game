# Final story audit

23 and 24 December 2026. The version to release is `7df910d0` or later on `cloud/playthroughs`.

## Verdict

**ONE GAME, and CLEAR to a child with a pad.** Two auditors who wrote none of it looked at it, one after the other, in the ways the table below says. The first said ONE GAME but not clear, because of two places where Lee could get stuck. Both were mended. The second said ONE GAME and CLEAR.

**The release at `66a03337` does not have these mends.** It still has both of the places where Lee could get stuck, so the next build should be made from `7df910d0` or later. `mac/godlee` had three newer commits at 01:10 UTC on 24 December (the title, the narrator's voice and the build's media). They join with this branch without a clash, but the two together haven't been played here.

The full reports are `story-round-05.md` and `story-round-06.md`.

## How it was played

| What | Version | Result |
|---|---|---|
| Whole story, New Game to after THE END, kind ending | `7df910d0`, on GitHub | passed |
| Whole story, New Game to after THE END, broken alliances | `7df910d0`, on GitHub | passed |
| All 56 browser tests, those two included (run `51416272914`) | `81207f98` | all passed |
| All 56 browser tests again (run `51454678795`) | `7df910d0` | all passed, first time |
| Unit tests | `7df910d0` | 661 passed, 17 skipped |
| First auditor: hard route in stretches; kind route played from visiting day, read before that | the build that became `ffc4b9df` | 13 faults |
| Second auditor: kind and two mixed routes, walked with the stick, one of them from the ship on | `81207f98` | 3 small faults |
| Second auditor again: only the two places mended last | the build before `7df910d0` | both work; one stray sparkle, since mended |

The sparkle mend was checked by its maker, in pictures and by replaying Part 5, and not by an auditor.

## What was fixed

**Lee could have got stuck**
1. **The cliff path, about eight minutes in.** He could walk round the thornpups, and then the way to the quarry never opened.
2. **Captain Ami's ship to Tidewhistle.** The goal still said to talk to her after he had, and nothing said to walk off the end of the deck.

**Wrong or contradictory**

3. On visiting day Farrokh and Chief Grimma could stand on the same tile, so one of them couldn't be talked to.
4. Brakk says he can't fit through the crack in the wall, and now does stay behind.
5. The Mayor, Captain Ami and Snooze no longer joke or give errands during the raid or on the grey morning after, and there is no cosy "good rest" during the raid. The dead lamp no longer shines.
6. Oyun no longer promises help from lands Lee has marched on.
7. The goal lines at stages 31, 33 and 35 now match where Lee is.
8. The notice board no longer contradicts itself on the second Lantern Night.
9. After THE END, the goal says how to leave Puddlebrook.

**Hard to see, or in the way**

10. The "Wounded" message was drawn under its own dark box. It can be read now.
11. The lighthouse report no longer pops up over the camp or the second Lantern Night.
12. After the horn in Emberglen, pressing A did nothing although the needle said he had arrived. It now starts the debate.
13. In Sunmarch the needle pointed one tile behind Speedy Azar. It now points at him.

New unit tests cover 1, 2, 3, 12 and 13.

## Changed spoken lines

**None.** Every recording that fits `66a03337` still fits. Oyun, who has no recorded voice, has one new line, for when Lee has marched on a friend.

## What is left

**For Mathew to decide**
- **Saying sorry after the hard ending.** Lee's last words there are "We'll start saying sorry tomorrow", but afterwards he can't say sorry to anyone. It was left because of the rule already recorded: *invading* is what opens after the end.

**Small, and left on purpose**
- **Kade, once forgiven,** says "I'm with you. All the way to the end", but isn't beside Lee on the next two short walks. Whoever walks with Lee also fights beside him, so putting Kade there would push out the friends Lee chose just before the last big fights.
- **Two people are described but not drawn,** on the hard route only: Nan holding Lee's hands on the grey morning, and Kade slumped by the keep.
- **The crane game's first instruction** runs slightly past the TV's safe edge.
- **One beetle in Mirrorback** (`mm-mirrorback`) has a leg that doesn't touch the ground.
- **The `clanghammer` test failed once on GitHub.** The cause was never found, and it has passed every time since.

## Not checked

- **A real Xbox pad, a real television, and the sound and voices.** Everything here was a browser with a pretend pad.
- **The story army battles on the hard whole-story run** were opened and then handed over, not fought there. Other tests fight army battles.
- **The auditors counted most fights as won.** The whole-story tests fight them, using the game's own auto battle.
- **Whether it is fun.** That needs a person.
