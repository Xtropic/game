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
| `gg-pup` | `people/gurgle-folk.webp` | right | 0.85 | Button, a grey seal pup in his white coat | the Gurgles |
| `hd-thrum` | `battle/hd-thrum.webp`, `people/humdrum-folk.webp` | left | 3.5, 72 | Thrum, the voice of the mountain (guardian) | the Humdrums |
| `mw-guardian` | `battle/mw-guardian.webp`, `people/muddlewood-folk.webp` | left | 3.2, 66 | The mossy old badger in twig spectacles (guardian) | the Muddlewood |
| `gl-weighmaster` | `battle/gl-weighmaster.webp`, `people/gl-weighmaster.webp` | the viewer (battle entry marked left) | 4.6, 84 | The Weighmaster, stern (guardian) | the Hurtlestone Mine |
| `gl-weighmaster-happy` | `people/gl-weighmaster-happy.webp` | the viewer | 4.6 | The same machine and pose, delighted, needle dead centre | the Hurtlestone Mine |
| `gl-captaincrab` | `battle/gl-captaincrab.webp`, `people/gl-captaincrab.webp` | left | 4.0, 80 | The Captain, jammed in a ship's stove, tipping his hat (guardian) | the Groaning Countess |
| `uk-grum` | `battle/uk-grum.webp`, `people/kettle-folk.webp` | left | 3.0, 66 | Grumblecrust the basalt tortoise (guardian) | the Rainbow Kettle |
| `mm-simurgh` | `battle/mm-simurgh.webp`, `people/morning-folk.webp` | left | 3.6, 74 | The Simurgh of the Mirrors (guardian) | the House of a Thousand Mornings |
| `bd-grumble` | `battle/bd-grumble.webp`, `people/glitterway-folk.webp` | left | 2.7, 66 | Old Grumble, awake, icicle in his ear (guardian) | the Glitterway |
| `gg-bat` | `people/gurgle-folk.webp` | the viewer | 0.6 | A furry brown bat, asleep upside down | the Gurgles |
| `hd-hullo` | `people/humdrum-folk.webp` | left | 0.8 | Hullo, the shy pale blue calf | the Humdrums |
| `hd-hushwing` | `battle/hd-hushwing.webp`, `people/hd-hushwing.webp` | left, nearly front on | 0.9, 26 | A sleepy, grumpy lilac hushwing | the Humdrums |
| `hd-beetle` | `battle/hd-beetle.webp` | left | 0.9, 26 | A sock beetle with its stripy sock | the Humdrums |
| `mw-critter` | `battle/mw-critter.webp`, `people/mw-critter.webp` | left | 0.8, 24 | A whisperling with leaf ears | the Muddlewood |
| `gg-clonk` | `battle/gg-clonk.webp`, `people/gg-clonk.webp` | the viewer | 4.0, 72 | Old Clonk, cross, under his bronze bell: the very same crab and face as `gg-clonk2` (4.0 tiles with the bell, so the crab himself matches `gg-clonk2` at 3.2) | the Gurgles |
| `gl-captaincrab-happy` | `people/gl-captaincrab-happy.webp` | left | 4.0 | The same Captain, same pose, wide-eyed and beaming | the Groaning Countess |
| `gl-bootcrab` | `battle/gl-bootcrab.webp`, `people/gl-bootcrab.webp` | left | 0.9, 26 | A boot crab saluting from an old brown boot | the Groaning Countess |
| `gl-bossparrot` | `battle/gl-bossparrot.webp`, `people/gl-bossparrot.webp` | left | 0.9, 28 | A round, bossy parrot, mid-shout | the Groaning Countess |
| `uk-grumhot` | `people/kettle-folk.webp` | left | 3.0 | Grumblecrust in the same pose, asleep, every crack glowing (steam: draw it in the game) | the Rainbow Kettle |
| `uk-clinker` | `battle/uk-clinker.webp`, `people/kettle-folk.webp` | left | 0.95, 26 | A candle pup with a flame on its tail | the Rainbow Kettle |
| `uk-clinkerback` | `battle/uk-clinkerback.webp`, `people/kettle-folk.webp` | left | 1.1, 28 | A lava hedgehog | the Rainbow Kettle |
| `uk-moth` | `battle/uk-moth.webp`, `people/kettle-folk.webp` | left | 0.8, 26 | An ember moth | the Rainbow Kettle |
| `gl-coralnewt` | `battle/gl-coralnewt.webp` | left | 0.9, 26 | A coral newt with coral-branch gills | the Groaning Countess |
| `mm-hodhod` | `people/morning-folk.webp` | left | 0.9 | Hodhod the hoopoe, wing out like a tour guide | the House of a Thousand Mornings |
| `mm-glintcat` | `battle/mm-glintcat.webp`, `people/morning-folk.webp` | left | 0.9, 26 | A glint cat kitten | the House of a Thousand Mornings |
| `mm-mirrorback` | `battle/mm-mirrorback.webp` | left | 0.9, 24 | A mirrorback beetle (asked for as `mm-beetle`; the game calls it this, so it took the stand-in's place) | the House of a Thousand Mornings |
| `bd-grumbleice` | `people/glitterway-folk.webp` | left | 2.7 | Old Grumble asleep on his feet, iced blue, icicles on his chin | the Glitterway |
| `bd-mossroller` | `battle/bd-mossroller.webp`, `people/bd-mossroller.webp` | left | 0.8, 22 | A mossroller | the Glitterway |
| `bd-frostmoth` | `battle/bd-frostmoth.webp` | left | 1.05, 30 | A frost moth, pale blue | the Glitterway |
| `bd-rimewing` | `battle/bd-rimewing.webp` | left | 1.0, 30 | A rimewing, a round pink and lilac bird with an ice crest | the Glitterway |
| `bd-rimebeetle` | `battle/bd-rimebeetle.webp` | left | 0.85, 24 | A rime beetle, shiny turquoise | the Glitterway |
| `bd-mammoth` | `people/bd-mammoth.webp` | right | 5.6 | The mammoth asleep in a block of clear ice, sun shining through. **Not in the game yet**: see below | the Glitterway |
| `mm-dustling` | `battle/mm-dustling.webp` | the viewer | 1.2, 30 | A dust dancer, a giggling whirl of golden sand. **No fight uses it yet** | the House of a Thousand Mornings |

## On the places' sheets
The seven places' `<place>-folk.webp` sheets now hold these paintings instead of the stand-ins. Their `FOLK` lines still name some of the old stand-ins,
so **running `cities.py people <place>` again brings the stand-ins back** unless the line is changed first (`still=True, head=1` on each):
- Rainbow Kettle: `uk-clinker`, `uk-moth`, `uk-clinkerback` from `public-godlee/battle/<id>.webp`.
- House of a Thousand Mornings: `mm-glintcat`, `mm-mirrorback` from `public-godlee/battle/<id>.webp`.
- Humdrums: `hd-thrum`, `hd-beetle` from `public-godlee/battle/<id>.webp`.
- Muddlewood: `mw-guardian` from `public-godlee/battle/mw-guardian.webp` and `mw-whisper` from `public-godlee/battle/mw-critter.webp`.
- Map-only pictures, which need a source file in `tools/godlee/props/<place>/` (cut one from the sheet, or from the file in commit `e7c58de7`): `uk-grumhot`,
  `mm-hodhod`, `hd-hullo`, `gg-pup`, `gg-pupleft` (the same pup, `flip=True`), `gg-bat`, `mw-friend` (the badger in his spectacles; only on the sheet).
- Gurgles: `gg-clonk` and `gg-clonk2` have files of their own, painted as the same crab; the `FOLK` lines still draw the old bell crab.

Bramblebeard now fights and blusters without spectacles, and wears them once he can see (`mw-friend`).

## Ready, but nothing in the game shows them yet
- `bd-mammoth`: `adv_glitterway.py` places `made/mammoth`, which `advart_ice.py` draws. Have `mammoth()` paste this picture, then paint the map again.
- `gl-captaincrab-happy`: for `captain2` in `adv_countess.py`, after the fight.
- `mm-dustling`, `hd-hushwing`: no fight or map names them.

## Not painted
- People: none, by Mathew's rule. That includes the repaints of Fizz, Nasrin, Tam and the grey sailor asked for in `pictures-wanted-look.md`.
- `gl-gloamer`, `gl-bellower`, `gl-treeloper`: the critter session owns these.
- `painted/arena`: not repainted here. The ground has to match the tile map exactly, which `tools/godlee/collage.py` does and this painter can't.
- `gg-sealmum`, and three creatures for the Hurtlestone Mine (`gl-lampmoth`, `gl-copperbeetle`, `gl-crystalcrab`): their lists no longer ask for them.
