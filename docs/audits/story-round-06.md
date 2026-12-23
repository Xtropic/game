# Story audit, round 6 (second and last release audit)

23 December 2026. Commit `81207f98`, a ready-made build of exactly that, in a real browser at 1920x1080 with a faked Xbox pad.

## Verdict

- **ONE GAME.** Nothing breaks the story, and nothing the main story sends Lee to feels bolted on.
- **CLEAR.** Both faults that held round 5 back are mended. Lee walked three routes with the stick, following only the gold needle. He never walked past something he needed and always had a next step. The needle was one step out in one place (fault 3), where the person he needs is standing in plain view.

Three small faults are left. None loses progress, and none needs a recorded line changed. The game can go out as it is.

## The faults, ranked

The fixes below are suggestions; I haven't tried them in a build.

### SMALL

**1. Kade says "I'm with you. All the way to the end", and is gone one fight later.** Any route where Lee forgives Kade at the cages. SEEN, on all three routes.
- `tools/godlee/part9.py:113-117` puts Kade beside Lee and he fights the cage guards with him. Then `:133` in `afterCages`, `{"regroup": True}`, puts back only the friends Lee had chosen before, so Kade disappears.
- Lee walks to the bridge and to the keep (g93, g95) with only Charlee and his critter. Nobody mentions it. Kade is next seen at the camp.
- *Fix:* after that `regroup`, add `iff({"flag": "glForgaveKade"}, [{"follow": [CHARLEE, "kade"]}])`. The next `regroup` (`part10.py`, `toSpire`) already tidies up. The price: on this route any other friend travelling with Lee isn't seen for those two short walks. If that seems worse, leave it.

**2. After the old horn in Emberglen, the needle says "you are here" and A does nothing.** Every route. SEEN.
- `tools/godlee/part5.py:167`. Lee blows the horn standing on the very spot the next step needs (g53, "The debate: the Speaking Rock (north)"). Pressing A only says "The old horn of the Speaking Rock.", however often he does it.
- The first touch of the stick starts the debate, even without leaving the spot, so no child will be stuck for long.
- *Fix:* change that last branch to `[iff({"stage": "g53"}, [run("debate")], [n("The old horn of the Speaking Rock.")])]`. The words don't change.

**3. In Sunmarch the needle points behind Speedy Azar.** Every route. SEEN.
- `tools/godlee/part6.py:34`, `[15, 6]`. Azar stands at (15, 7). A child who walks round him to the exact spot gets "The caravanserai: a courtyard full of camels..." and no more. Azar is in plain view beside him, and coming from the well he bumps into Azar first.
- *Fix:* `[15, 7]`. One number.

## Round 5's mends, checked

| Fault | Result | How |
|---|---|---|
| 1. Captain Ami's ship | Mended | Three routes, walked from arriving to landing. After her talk the goal becomes "Tidewhistle! Walk off the ship (the right-hand end of the deck)", the needle swings right, and walking there lands him |
| 2. The cliff path | Mended | Walked along row 2 at the very top and row 7 at the bottom: the thornpups come out both times, and the quarry opens after. Rows 3 and 8 are blocked by rocks at that point |
| 3. Brakk at the crack | Mended | Two routes. Brakk walks and fights with Charlee up to the wall and stays there. Charlee goes on alone (his critter follows) through the Gloam and the Hall of Doors, with no fights. At the cages Lee takes over. Brakk is back at the camp |
| 4. Jokes in the raid and on the grey morning | Mended | Both routes, g72 and g80, with the buildings up. Only the troopers and the pram are there in the raid, and nobody the morning after |
| 5. Oyun's promise | Mended | "All of them" when nobody is broken with; "Frostmoor will come for you" with Emberglen broken and Clanghammer made up with. Her hint about the glacier still follows |
| 7. Goal lines that described somewhere else | Mended | g31 at home, g33 in Greyford, g35 in Clanghammer: each says where Lee is and how to leave, and each is true |
| 8. "Wounded" | Mended | Clear to read on its box |
| 9. The lighthouse report over big moments | Mended | None from visiting day to THE END, on three routes. It comes back afterwards |
| 10. The notice board | Mended | After THE END it says only that Haloria is safe. On Lantern Night itself: read, not seen |
| 11. The dead lamp | Mended | Nothing to look at in the lamp room at g80 |
| 12. How to leave Puddlebrook | Mended | The line names Captain Ami. She is at the bottom right, and on Mixed 2 she took Lee to the lighthouse and home again |
| Grimma and Farrokh (`ffc4b9df`) | Mended | Visiting day with Emberglen, Clanghammer and Cloudspire all broken: four envoys on four tiles, each reached on foot and each answers, with the lighthouse buildings unbuilt, at level 1 and at level 3. Nobody is hidden behind a roof |

Nothing I saw was broken by the mends.

## The routes

Lee really walked the whole main story here: the stick was held along the way to the needle, then A was pressed or he pushed on through the door. Only the visits to four lands after THE END were jumps.

| Route | From | To | What he did |
|---|---|---|---|
| Kind | New Game | after THE END | fair with Brakk, talks everybody round, saves the crew, tells Nan, goes with Kade, forgives him, talks to Skye, the spark |
| Mixed 1 | New Game | after THE END | tricks Brakk, keeps the secret from Nan, breaks with Clanghammer and Emberglen, makes amends only with Clanghammer, goes with Kade, fights Skarra, seals Umbrax away |
| Mixed 2 | the ship | after THE END | fair with Brakk, leaves the crew, breaks with Sunmarch and says sorry only at the camp, refuses Kade, forgives him, leaves Umbrax in the grey |

- **Kind and Mixed 1 were each played in two pieces**, joined at Sunmarch's square (g62) with the right flags set. My player stopped there over fault 3, not the game. Mixed 2 began with flags too.
- **Who comes to the camp is right each time.** Mixed 1: "Nobody came from Emberglen", and Clanghammer is there. Mixed 2: "Azar's caravan didn't come", then Farrokh walks in and can be won back.
- **The ending remembers it.** Mixed 1 shows "You broke a friendship there. Then you went back and mended it." for Clanghammer and "There's a friendship there still to mend." for Emberglen. The star-stone line is right on all three.
- **After THE END** on the kind route everyone is home and warm, Bodge, Grimma and Bolli are friendly, and nothing contradicts what Lee did.

## Walking past a trigger

- I checked every scene the main story starts by walking into a place, against the map it is on. Since the cliff path was mended, the needle points at the scene itself, or the way is closed until the scene has played.
- The one that can still be walked round is the slab guardian at the grey wall. There the crack says "The guardian is watching", and the guardian is in plain view, so a child knows what to do. READ.

## Not checked

- Fights and army battles: all were counted as won. The marches on broken lands were set by flag, not fought. No fault here is about them.
- Eight adventure places, the cities' side quests and the League. Nothing in them changed since round 5.
- The hard route from start to finish. Round 5 played it; I checked only the places the mends touched, and Mixed 2 shares most of its second half.
- Between pictures the game was drawn at low resolution, to keep the walking at full speed on this machine. Every picture was taken at the full 1920x1080. I looked at about half the lines on screen in Parts 2 to 10 on the kind route and read the rest as text.
- Sound, music and voices, a real Xbox pad and a real television.

Round 5's faults 6 and 13 were left on purpose and are not counted here. No page errors in any run that finished, and no missing files apart from the known ones.

## Recheck (build `dist-s4`)

Faults 2 and 3 were changed after this report, and only those two places were played again, with the stick and A. Fights were counted as won, and flags were set at the start of each go. Fault 1 was left on purpose.

- **Fault 2, the horn: mended.** With the horn as the last job, pressing A again without moving starts the debate, both from below the flagpole (16,5) and from below the horn (17,5). With the horn blown first or second, the needle leads back to the Speaking Rock afterwards and walking there starts the debate. Five goes, with the three jobs in five different orders or spots and Brakk both a friend and a rival: one debate each time, and the story moved on to the lava field. Pressing A or walking about there afterwards never starts it again.
- **New, SMALL, looks only: the horn's sparkle hangs over the debate.** SEEN. The star at (17,4) stays from the first line to the last, just above Charlee's back. Nothing goes wrong if it stays. It is gone when the debate ends, and nothing is left at the horn.
  - *Where:* `tools/godlee/part5.py:419`, the new `horn-debate` actor, shown for all of g53.
  - *Fix, not tried:* set a flag at the start of the debate, before its `goto` (`sett(glDebateOn=True)`), and add `"not": "glDebateOn"` to that actor.
- **Fault 3, Speedy Azar: mended.** From the well, from the west and from the east, the needle leads to him and A talks to him. A also works standing on his left, on his right and behind him. The caravanserai door line never got in the way.
