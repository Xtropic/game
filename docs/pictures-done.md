# Pictures done on the Mac (branch `cloud/pictures`)

Finished cut-outs, ready to merge: the files, `battle/index.json`, `painted/index.json` and nothing else. Creatures, guardians and things
only: Mathew's rule of 22 December is no new paintings of people, so people are existing figures in different clothes.

**Mind the 512-file limit.** Each picture used both ways is two files here. If your place packs its figures on one sheet, point your `FOLK`
entry at the battle picture, `dict(src="public-godlee/battle/<id>.webp", h=..., still=True)`, and `cities.py people <place>` puts it on the sheet and
removes the single file. For a map-only picture, move the file from `painted/people/` into `tools/godlee/props/<place>/` first and use that as `src`.

| id | files | faces | height (tiles, battle) | what it is | wanted by |
|---|---|---|---|---|---|
| `gl-lampcrab` | `battle/gl-lampcrab.webp`, `people/gl-lampcrab.webp` | left, nearly front on | 1.2, 28 | Wick the lamp crab, inside a lit brass lantern | the Gurgles |
| `gg-clonk2` | `people/gurgle-folk.webp` | the viewer | 3.2 | Old Clonk delighted, in his copper pot | the Gurgles |
| `gg-pup` | `people/gurgle-folk.webp` | right | 0.85 | Button, a pup made of sea foam, mostly eyes | the Gurgles |
| `hd-thrum` | `battle/hd-thrum.webp`, `people/humdrum-folk.webp` | left | 3.5, 72 | Thrum, the voice of the mountain, a great cloud-headed creature with horns (guardian) | the Humdrums |
| `mw-guardian` | `battle/mw-guardian.webp`, `people/muddlewood-folk.webp` | left | 3.2, 66 | Bramblebeard the mossback, ferns and three toadstools on his back, twig spectacles (guardian) | the Muddlewood |
| `gl-weighmaster` | `battle/gl-weighmaster.webp`, `people/gl-weighmaster.webp` | the viewer (battle entry marked left) | 4.6, 84 | The Weighmaster, stern (guardian) | the Hurtlestone Mine |
| `gl-weighmaster-happy` | `people/gl-weighmaster-happy.webp` | the viewer | 4.6 | The same machine and pose, delighted, needle dead centre | the Hurtlestone Mine |
| `gl-captaincrab` | `battle/gl-captaincrab.webp`, `people/gl-captaincrab.webp` | left | 4.0, 80 | The Captain, jammed in a ship's stove, tipping his hat (guardian) | the Groaning Countess |
| `uk-grum` | `battle/uk-grum.webp`, `people/kettle-folk.webp` | left | 3.0, 66 | Old Grumblecrust, cooled and awake: black stone plates, a long snout, moss and flowers on top (guardian) | the Rainbow Kettle |
| `mm-simurgh` | `battle/mm-simurgh.webp`, `people/morning-folk.webp` | left | 3.6, 74 | The Simurgh of the Mirrors (guardian) | the House of a Thousand Mornings |
| `bd-grumble` | `battle/bd-grumble.webp`, `people/glitterway-folk.webp` | left | 2.7, 66 | Old Grumble, awake: a snowdrift with a blue beak, one curling ice horn and an icicle hanging from it (guardian) | the Glitterway |
| `gg-bat` | `people/gurgle-folk.webp` | the viewer | 0.6 | A furry little bat hanging by a stalk, its wings like a big purple flower | the Gurgles |
| `hd-hullo` | `people/humdrum-folk.webp` | left | 0.8 | Hullo, a shy young one of Thrum's kind | the Humdrums |
| `hd-hushwing` | `battle/hd-hushwing.webp`, `people/hd-hushwing.webp` | left, nearly front on | 0.9, 26 | A sleepy, grumpy lilac hushwing | the Humdrums |
| `hd-beetle` | `battle/hd-beetle.webp` | left | 0.9, 26 | A yarn beetle, a walking ball of wool | the Humdrums |
| `mw-critter` | `battle/mw-critter.webp`, `people/mw-critter.webp` | left | 0.8, 24 | A whisperling of another world | the Muddlewood |
| `gg-clonk` | `battle/gg-clonk.webp`, `people/gg-clonk.webp` | the viewer | 4.0, 72 | Old Clonk, cross, under his bronze bell: the very same crab and face as `gg-clonk2` (4.0 tiles with the bell, so the crab himself matches `gg-clonk2` at 3.2) | the Gurgles |
| `gl-bootcrab` | `battle/gl-bootcrab.webp`, `people/gl-bootcrab.webp` | left | 0.9, 26 | A boot crab saluting from an old brown boot | the Groaning Countess |
| `gl-bossparrot` | `battle/gl-bossparrot.webp`, `people/gl-bossparrot.webp` | left | 0.9, 28 | A bossy parrot of another world: brass-trumpet beak, sea-green belly, sailcloth coat and rope tail | the Groaning Countess |
| `uk-grumhot` | `people/kettle-folk.webp` | left | 3.0 | The same Grumblecrust asleep, his plates and cracks glowing (steam: draw it in the game) | the Rainbow Kettle |
| `uk-clinker` | `battle/uk-clinker.webp`, `people/kettle-folk.webp` | left | 0.95, 26 | A candle pup of golden wax, its flame on the top of its head | the Rainbow Kettle |
| `uk-clinkerback` | `battle/uk-clinkerback.webp`, `people/kettle-folk.webp` | left | 1.1, 28 | A lava hedgehog | the Rainbow Kettle |
| `uk-moth` | `battle/uk-moth.webp`, `people/kettle-folk.webp` | left | 0.8, 26 | An ember moth, four petal wings lit from inside | the Rainbow Kettle |
| `gl-coralnewt` | `battle/gl-coralnewt.webp` | left | 0.9, 26 | A coral newt with coral-branch gills | the Groaning Countess |
| `mm-hodhod` | `people/morning-folk.webp` | left | 0.9 | Hodhod, who thinks he's a king: night blue with a crown of gold rays, gold stars on his chest and tiled wings | the House of a Thousand Mornings |
| `mm-glintcat` | `battle/mm-glintcat.webp`, `people/morning-folk.webp` | left | 0.9, 26 | A glint cat of gold scales and jewels, with stained-glass ears | the House of a Thousand Mornings |
| `mm-mirrorback` | `battle/mm-mirrorback.webp` | left | 0.9, 24 | A mirrorback beetle: a silver mirror dome on a mosaic body with ruby eyes (asked for as `mm-beetle`; the game calls it this, so it took the stand-in's place) | the House of a Thousand Mornings |
| `bd-grumbleice` | `people/glitterway-folk.webp` | left | 2.7 | The same Old Grumble asleep on his feet, iced blue, icicles on his chin | the Glitterway |
| `bd-mossroller` | `battle/bd-mossroller.webp`, `people/bd-mossroller.webp` | left | 0.8, 22 | A mossroller | the Glitterway |
| `bd-frostmoth` | `battle/bd-frostmoth.webp` | left | 1.05, 30 | A frost moth, a ball of snow with leaf wings of ice | the Glitterway |
| `bd-rimewing` | `battle/bd-rimewing.webp` | left | 1.0, 30 | A rimewing, a round pink and lilac flyer with an ice crown and glassy wings | the Glitterway |
| `bd-rimebeetle` | `battle/bd-rimebeetle.webp` | left | 0.85, 24 | A rime beetle, a teapot of frosted porcelain on crystal legs | the Glitterway |
| `mm-dustling` | `battle/mm-dustling.webp` | the viewer | 1.2, 30 | A dust dancer, a giggling whirl of golden sand. **No fight uses it yet** | the House of a Thousand Mornings |
## Safe to rebuild
The seven places' `FOLK` lines, their fights and their wild creatures name these paintings, and the code that drew the old stand-ins is gone. So
`part1.py`, `cities.py people <place>` and `collage.py` can be run at every merge: run twice, they change nothing. Pictures seen only on the map have their source in
`tools/godlee/props/<place>/`; the rest are read from `public-godlee/battle/`.

- `bd-mammoth` is part of her map: `mammoth()` in `advart_ice.py` pastes `tools/godlee/props/frostmoor/bd-mammoth.webp`.
  She is a real mammoth on purpose, not an ordinary animal left over: her scene teaches true things about mammoths (little ears, long brown hair,
  buttercups in the tummy), so she was kept when the other creatures were redesigned on 22 December.
- `hd-hushwing` is the Humdrums' hushwing in the fight and in the wild. The one caught in a spring (`hd-pardon`) is made from the same picture.
- Bramblebeard now fights and blusters without spectacles, and wears them once he can see (`mw-friend`).
- The Countess's creatures and her happy captain (`captain2`) keep a second copy in `tools/godlee/props/countess/`: change both copies together.

## Not in the game
- `mm-dustling`: no fight or map has a creature of that name.

## Not painted
- People: none, by Mathew's rule. That includes the repaints of Fizz, Nasrin, Tam and the grey sailor asked for in `pictures-wanted-look.md`.
- `gl-gloamer`, `gl-bellower`, `gl-treeloper`: the critter session owns these.
- `painted/arena`: not repainted here. The ground has to match the tile map exactly, which `tools/godlee/collage.py` does and this painter can't.
- `gg-sealmum`, and three creatures for the Hurtlestone Mine (`gl-lampmoth`, `gl-copperbeetle`, `gl-crystalcrab`): their lists no longer ask for them.
