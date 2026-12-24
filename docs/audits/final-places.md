# Final places audit, 23 December 2026

Part 2 of 3 of the last overnight audit: every city, town, village and adventure place on the release build.
Branch `cloud/final-places`, started from `mac/godlee` 66a03337. The game as audited is commit f656522b.

## Verdict: PASS

No Blockers and no Majors are left. Nobody found a place where Lee can get stuck.

| Round | Build | Who | Result |
|---|---|---|---|
| 1 | c34fdcf1 | three `godlee-place-auditor`s, one region each | FAIL: 6 Majors |
| 2 | f934f528 | a fourth, on every change and on the places round 1 skipped | FAIL: 2 Majors, both old faults in the skipped places |
| 3 | f656522b | the same fourth auditor, on round 2's fixes only | PASS |

None of the auditors built any of it.

**Tests.** TypeScript clean; 657 unit tests pass (17 skipped). Full run on GitHub (run 51434186388, on f656522b): every job passed, among them the whole story played in one go on one save, from the first scene to THE END. The `maps` job, which walks the packed build, only runs on `mac/godlee`, `cloud/all` and `cloud/pack`, so it hasn't run on this work yet.

## How it was walked

- Before the audits, a sweep with key presses over about 210 maps: each person, thing, door and way out, at several points in the story.
- The auditors then walked the towns and adventure places the same way, and played the adventure places from the way in to the way out.
- Every map and every room was looked at as a picture.
- For most checks the starting place and point in the story were set with the game's test hook, and then played with keys.

## What was fixed

### Serious
1. **The meteorite chip could never be picked up** (ice gorge). It is now by the frozen lake.
2. **Lee stood on bare cloud in Cloudspire's old square** on the way to the Kite Meadow. Planks now lead there and to the Terraces, and the sky trail reaches its end. They are pieces of the same picture.
3. **Greyford still said "Something's wrong with this village" after he saved it.** Its roads now offer to sail him home.
4. **Puddlebrook's east road was dead after the first hour**, with two hats behind it. The cliff path and the quarry are open while Lee can sail about.
5. **Mo was hidden behind a lamp post** in the harbour.
6. **Farrokh and Grimma could stand on the same tile** at the lighthouse on visiting day. (Sunmarch's own envoy had the same clash.)
7. **Tidewhistle's bell tower stayed shut for good**, guarded by troopers who weren't there. It opens once the bell is freed.
8. **Brakk said he couldn't fit through the crack in the grey wall, then stood beside Charlee on the other side.** He now stays behind.

### Smaller
- Three people in the Humdrums showed as old pixel figures.
- An envoy and the same person making amends could both be at the lighthouse.
- Kade in Greyford, and Flick in Cloudspire, stood where Lee is put down.
- Two old paths in Clanghammer led nowhere, over painted rock.
- Shopkeepers and hosts in ten rooms of Sunmarch and Frostmoor stood on stoves, tables or a rose bush. A woman in Sunmarch looked as if she was on a roof.
- The round thatched towers (17 of them, in 11 maps) had a stick floating over a white patch.
- Mushroom glows in Underroot and the spring cave had square edges. The Cloudspire fountain had a square corner.
- A girl in Clanghammer had blue skin. Two men had red moustaches and green or blue beards. Fizz and Hob had see-through sleeves.
- The Hurtlestone Mine's sign was wider than its board.
- A ger in Frostmoor stopped Lee every time he walked past.
- The compass, the honeycomb and the atlas page could be missed for good. The sky trail is open again; the honeycomb is under the orchard's hives; the atlas page is in the Sunken Library.
- Old Salt, Mo and Mr Pottle were in Puddlebrook's square and its harbour at once in the first days (Old Salt still is at g8 and g9: see below).
- Emberglen's south road said "Emberglen still needs you" long after.
- Four browser tests always played the build in `dist-godlee`, even when given another. They now take `DIST`.

## Spoken lines that changed

These need recording again, if they had a recording:

| Where | Who | Now |
|---|---|---|
| Frozen lake, `flSing` | Narrator | "By the fire, a herder is singing. Two notes come out of her at once: a low drone, and a high whistle above it, like a flute." |
| Frozen lake, `flSing` | Lee | "Throat singing! She's shaping her throat and mouth so one of the hidden high notes inside her voice gets loud enough to hear on its own." |

The singer is Solongo, a young woman; the lines said "he" and "an old herder".

Same words, but no longer in speech marks, because nobody is saying them:
- "The tiny crab climbs onto Lee's boot, and holds on tight."
- "The little moth lands on the end of Lee's nose, and folds its wings as if it has always lived there."
- "The pup turns round three times on Lee's boots, and sits on them. It is like wearing two pies."

New, with no recording: "The tide road, and the sea is over it. Ami's boat is quicker." (Narrator, Emberglen's south road, after g59.)

## What is left

All small; none stops the release.

- **People:** Old Salt is in the square and the harbour at g8 and g9 (he has a job in each). Grandad and Granny are in both Brookside and Puddlebrook at g31 and g110, and Brother Tenzin is both at home and on the Terraces. Norbu the yak half hides Snooze at the lighthouse while Pasang visits, and Fenwick covers Pasang from g100.
- **Lines that read oddly:** the Cloudspire lift's "Not yet" at g110; the lighthouse bridge still being mended at g110; the ferry's "The gangplank's still up" when it is drawn down; the eastern road's "Not without Charlee". Changing these would lose their voice.
- **Ways out that say nothing:** Puddlebrook's east road at g8, g9, g108 and g109; Cloudspire's sky trail at g108 and g109.
- **Pictures:** furniture overlaps the walls in six Tidewhistle rooms; candle glows have flat edges in the qanat, the Keep and the Spire; a stray lamp foot on the Rooftops of the House of a Thousand Mornings; seams in the Glitterway's ice cliffs; Greyford's houses have a slightly jagged edge; two Puddlebrook houses run into each other; two clumps of mushrooms sit on rock in the spring cave; Lee looks as if he is on the bookcase beside the atlas page; Frostmoor's town pines are flatter than the others.
- **The wild critter in Underroot** can only be met while the story is there.
- **Kade** doesn't walk with Lee straight after "Then I'm with you. All the way to the end." The party goes back to the one Lee picked, and Kade can then be asked to join. It may be meant.

## Not checked

- A real Xbox pad, a real television, true speed, or any sound or music.
- Losing a fight on purpose in these places. Fights were won on auto battle, which shows they can be won, not that they are fair or fun.
- Every line of text, and every side quest from start to finish.
- Every stage of the story by walking: the stages in between were checked from the data.

## For whoever paints next

The release pictures can't be repainted exactly on another machine: the ground textures come out different. Tonight's mends were made straight on the finished
pictures. The tower cut-out, the sign and the two beards are also mended at their source. **The Cloudspire planks and fountain, the lamp girl's skin, and Fizz's and Hob's
sleeves are only in the finished pictures**, so repainting `gl-cloudspire` or dressing Clanghammer's people again would undo them.
Running `tools/godlee/maps.py` alone also rewrites `gl-clanghammer` and `gl-lowerworks` without their later changes: put those two back from git afterwards.
