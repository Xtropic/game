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

## Not painted
- People: none, by Mathew's rule. That includes the repaints of Fizz, Nasrin, Tam and the grey sailor asked for in `pictures-wanted-look.md`.
- `gl-gloamer`, `gl-bellower`, `gl-treeloper`: the critter session owns these.
