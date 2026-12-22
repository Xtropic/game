# Sound notes, by branch (22 December 2026)

The sound session measured the music and effects that other branches brought, using `tests/e2e/sound.mjs` and a check for
notes a semitone apart ringing together. Nobody has listened to any of it. `src/audio` is edited only on
`cloud/polish-sound`; what is marked "done" is already changed there.

| Branch | What came | Verdict |
|---|---|---|
| cloud/adv-mine-ship | `gl-hurtle` | It had a tune of its own in A minor, not Lee's theme. Done: the same clickety-clack, now with the theme in the minor. |
| cloud/adv-mine-ship | `gl-countess` | Kept as written. The captain's fight now has the guardians' theme. |
| cloud/adv-ice | `gl-glitterway` | One low pad note rang through every chord and rubbed against the D chord. Done: the pad follows the chords. |
| claude/keen-ride-6ozquj | `gl-kettle`, `gl-kettle-heart`, `gl-mornings` | Kept. Done: one note of the Heart's pad moved, so it no longer rubs against the chord before it. The Simurgh's fight has the guardians' theme. |
| cloud/sea-caves | the Gurgles asked for `gl-mystery` | Done: `gl-gurgle`, its own theme. The shore keeps Puddlebrook's, as the branch asked. |
| cloud/adv-mountain-forest | the Humdrums and the Muddlewood borrowed Cloudspire's and Greyford's indoor tunes | Done: `gl-humdrum` and `gl-muddle`. |
| cloud/cloudspire, claude/brave-hypatia-vaafs8 and the other cities | bells, echoes, boing, slide, water | All sit under the voices. The great bell was the loudest; done: 3 dB down. |
| cloud/playthroughs | the joined game | Buying anything played the six-second recruit fanfare, and so did winning the crane and the organ. Done: short sounds. The notebook was silent. Done. |

## For the battle session (not edited here)

- `battleScene.ts` makes no sound of its own when a fight is won or lost. `main.ts` plays it instead, up to 0.3 seconds
  after the fight ends. It would be sharper in `battleScene.ts`; if it is added there, take the matching lines out of `main.ts`.
- `battleScene.ts` uses `sfx.join` when someone comes into a fight half-way. It is a six-second fanfare in the middle of a
  fight; `sfx.good` or a short bell would fit better.

- The fight's list has no sounds of its own. `menuSound`, called from `main.ts`, answers its presses. If sounds are added
  in `battleScene.ts`, nothing needs taking out: `menuSound` keeps quiet when a menu has made a sound itself.

## For anyone adding a place

Give the adventure's file a `music` of its own, or leave it to borrow a tune and add a row in `PLACES`. A row in `PLACES`
wins over the file. `tests/unit/score.test.ts` fails if a map has no theme, or if two tracks play the same notes.
