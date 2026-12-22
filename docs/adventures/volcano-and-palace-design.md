# Two adventure places: the design

One screen is about 16 x 9 tiles. Each place is six maps, each about 36 x 24 or more (six screens a map, 36 in all).

## Fixed points in the story
- Emberglen has two mountains, Old Smoulder (west, Ashfell) and the Kettle (east, Steamrift). They share one magma chamber:
  Lee proves it during g51 to g52. Before g54 nobody knows why the great spring is fading, so nothing down here may explain it.
- Sunmarch's well is dry at g61 because of the needle in the qanat. The palace has its own water and must not fix, or explain, the well.
- Neither place mentions Kade, the Armada's plans, or anything after its own stage. Both can be done late, in any order.

## 1. THE RAINBOW KETTLE (Emberglen, from g51)
Built: see the note at the top of `tools/godlee/adv_kettle.py`. It was drawn as tunnels (the Underkettle) and moved up on to the sunny
slopes when Mathew asked for bright, open places: five maps in daylight and one short glowing one inside. The puzzles, people and story are the same.

## 2. THE HOUSE OF A THOUSAND MORNINGS (Sunmarch, from g61)
**Why go.** Sunmarch's own people are uncovering it, led by Mahin, whose family has kept its story. Its halls were lit by one sunbeam passed from
mirror to mirror. The mirrors have slipped, and in the dark nobody can read the walls, which hold the town's oldest poems and star maps.
Wake the light. Nothing is taken away: everything found stays, and the treasure is a gift from the people it belongs to.
**Helper.** Hodhod, a hoopoe (hodhod is the Persian word for one). In Attar's poem the hoopoe leads the birds. This one is a very grand guide, and always sure of the way,
usually the wrong one.
**The idea.** Light goes straight until something turns it. It leaves a mirror at the angle it came in.
| Map | Looks like | Puzzle |
|---|---|---|
| The Wind Tower | sand slopes, tall shafts, daylight | TEACH: turn one mirror, light one door |
| The Hall of Columns | a forest of stone columns | One beam, several mirrors; columns in the way |
| The Garden Under Glass | a four-part garden with water channels | Small idea: water steps, sluices |
| The Ice House | a tall cool dome, still water | TWIST: the beam bounces off still water; ripples scatter it |
| The Mirror Gallery | cut mirror mosaic on every wall | One beam split in two, both needed at once |
| The Hall of Mornings | the great domed hall, star ceiling | COMBINE, and the guardian |
**Guardian.** The Simurgh of the Mirrors: thousands of mirror pieces that rise as the wise bird of Persian poetry, to test whoever wakes the hall.
It shines too brightly to touch until its own light is turned back. At the end Lee looks up and sees himself and everyone who helped,
as in Attar's poem, where thirty birds (si morgh) look for the Simurgh and find it is themselves.
**Recruit.** Mahin's niece Parvaneh, the mirror-setter. **Way out.** The old water-lift up the wind tower.
**True things to use.** Wind towers catch the breeze. Domed ice houses kept winter ice into summer in the desert. A Persian garden is in four parts.
Ibn al-Haytham (about 965 to 1040) showed that we see because light comes into our eyes. Kamal al-Din al-Farisi, a Persian scientist,
used a glass ball full of water to explain the rainbow, about 700 years ago.

## Never stuck
Every puzzle state lives in flags. The unit test searches all states a player can reach, from every tile, and proves that from
each one the treasure and the way out can still be reached. Each puzzle also has a lever that puts it back to the start.
Lava never hurts: Lee stops at the edge and says why.
