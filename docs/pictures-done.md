# Pictures done on the Mac (branch `cloud/pictures`)

Finished cut-outs, ready to merge: the files, `battle/index.json`, `painted/index.json` and nothing else. Creatures, guardians and things
only: Mathew's rule of 22 December is no new paintings of people, so people are existing figures in different clothes.

**Mind the 512-file limit.** Each picture used both ways is two files here. If your place packs its figures on one sheet, point your `FOLK`
entry at the battle picture, `dict(src="public-godlee/battle/<id>.webp", h=..., still=True)`, and `cities.py people <place>` puts it on the sheet and
removes the single file. For a map-only picture, move the file from `painted/people/` into `tools/godlee/props/<place>/` first and use that as `src`.

| id | files | faces | height (tiles, battle) | what it is | wanted by |
|---|---|---|---|---|---|
| `gl-lampcrab` | `battle/gl-lampcrab.webp`, `people/gl-lampcrab.webp` | left, nearly front on | 1.2, 28 | Wick the lamp crab, inside a lit brass lantern | the Gurgles |
| `gg-clonk2` | `people/gg-clonk2.webp` | the viewer | 3.2 | Old Clonk delighted, in his copper pot | the Gurgles |
| `gg-pup` | `people/gg-pup.webp` | right | 0.85 | Button, a grey seal pup in his white coat | the Gurgles |
| `hd-thrum` | `battle/hd-thrum.webp`, `people/hd-thrum.webp` | left | 3.5, 72 | Thrum, the voice of the mountain (guardian) | the Humdrums |
| `mw-guardian` | `battle/mw-guardian.webp`, `people/mw-guardian.webp` | left | 3.2, 66 | The mossy old badger in twig spectacles (guardian) | the Muddlewood |
| `gl-weighmaster` | `battle/gl-weighmaster.webp`, `people/gl-weighmaster.webp` | the viewer (battle entry marked left) | 4.6, 84 | The Weighmaster, stern (guardian) | the Hurtlestone Mine |
| `gl-weighmaster-happy` | `people/gl-weighmaster-happy.webp` | the viewer | 4.6 | The same machine and pose, delighted, needle dead centre | the Hurtlestone Mine |
| `gl-captaincrab` | `battle/gl-captaincrab.webp`, `people/gl-captaincrab.webp` | left | 4.0, 80 | The Captain, jammed in a ship's stove, tipping his hat (guardian) | the Groaning Countess |
| `uk-grum` | `battle/uk-grum.webp`, `people/uk-grum.webp` | left | 3.0, 66 | Grumblecrust the basalt tortoise (guardian) | the Rainbow Kettle |
| `mm-simurgh` | `battle/mm-simurgh.webp`, `people/mm-simurgh.webp` | left | 3.6, 74 | The Simurgh of the Mirrors (guardian) | the House of a Thousand Mornings |
| `bd-grumble` | `battle/bd-grumble.webp`, `people/bd-grumble.webp` | left | 2.7, 66 | Old Grumble, awake, icicle in his ear (guardian) | the Glitterway |
| `gg-bat` | `people/gg-bat.webp` | the viewer | 0.6 | A furry brown bat, asleep upside down | the Gurgles |
| `hd-hullo` | `people/hd-hullo.webp` | left | 0.8 | Hullo, the shy pale blue calf | the Humdrums |
| `hd-hushwing` | `battle/hd-hushwing.webp`, `people/hd-hushwing.webp` | left, nearly front on | 0.9, 26 | A sleepy, grumpy lilac hushwing | the Humdrums |
| `hd-beetle` | `battle/hd-beetle.webp` | left | 0.9, 26 | A sock beetle with its stripy sock | the Humdrums |
| `mw-critter` | `battle/mw-critter.webp`, `people/mw-critter.webp` | left | 0.8, 24 | A whisperling with leaf ears | the Muddlewood |
| `gg-clonk` | `battle/gg-clonk.webp`, `people/gg-clonk.webp` | the viewer | 4.0, 72 | Old Clonk, cross, under his bronze bell: the very same crab and face as `gg-clonk2` (4.0 tiles with the bell, so the crab himself matches `gg-clonk2` at 3.2) | the Gurgles |
| `gl-captaincrab-happy` | `people/gl-captaincrab-happy.webp` | left | 4.0 | The same Captain, same pose, wide-eyed and beaming | the Groaning Countess |
| `gl-bootcrab` | `battle/gl-bootcrab.webp`, `people/gl-bootcrab.webp` | left | 0.9, 26 | A boot crab saluting from an old brown boot | the Groaning Countess |
| `gl-bossparrot` | `battle/gl-bossparrot.webp`, `people/gl-bossparrot.webp` | left | 0.9, 28 | A round, bossy parrot, mid-shout | the Groaning Countess |
| `uk-grumhot` | `people/uk-grumhot.webp` | left | 3.0 | Grumblecrust in the same pose, asleep, every crack glowing (steam: draw it in the game) | the Rainbow Kettle |
| `uk-clinker` | `battle/uk-clinker.webp`, `people/uk-clinker.webp` | left | 0.95, 26 | A candle pup with a flame on its tail | the Rainbow Kettle |
| `uk-clinkerback` | `battle/uk-clinkerback.webp`, `people/uk-clinkerback.webp` | left | 1.1, 28 | A lava hedgehog | the Rainbow Kettle |
| `uk-moth` | `battle/uk-moth.webp`, `people/uk-moth.webp` | left | 0.8, 26 | An ember moth | the Rainbow Kettle |
| `gl-coralnewt` | `battle/gl-coralnewt.webp` | left | 0.9, 26 | A coral newt with coral-branch gills | the Groaning Countess |
| `mm-hodhod` | `people/mm-hodhod.webp` | left | 0.9 | Hodhod the hoopoe, wing out like a tour guide | the House of a Thousand Mornings |
| `mm-glintcat` | `battle/mm-glintcat.webp`, `people/mm-glintcat.webp` | left | 0.9, 26 | A glint cat kitten | the House of a Thousand Mornings |
| `mm-beetle` | `battle/mm-beetle.webp`, `people/mm-beetle.webp` | left | 0.8, 24 | A mirrorback beetle | the House of a Thousand Mornings |
| `bd-grumbleice` | `people/bd-grumbleice.webp` | left | 2.7 | Old Grumble asleep on his feet, iced blue, icicles on his chin | the Glitterway |
| `bd-mossroller` | `battle/bd-mossroller.webp`, `people/bd-mossroller.webp` | left | 0.8, 22 | A mossroller | the Glitterway |

## Not painted
- People: none, by Mathew's rule. That includes the repaints of Fizz, Nasrin, Tam and the grey sailor asked for in `pictures-wanted-look.md`.
- `gl-gloamer`, `gl-bellower`, `gl-treeloper`: the critter session owns these.
