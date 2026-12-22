# Waiting to go in

`story-army-battles.patch`: Mathew asked on 22 December for at least two more story army battles. Two are written, balanced and
played: the lava field (Part 5: Emberglen's two clans attack Sergeant Slag's diggers) and the grey bridges (Part 9: the council holds
them while Lee reaches the keep, with Skye's troopers beside them if she came home). They need `cloud/polish-army`, so they go in the
moment that branch does: `git apply --3way docs/waiting/story-army-battles.patch`, then `python3 tools/army/gen.py` and
`python3 tools/godlee/part1.py`. Then delete this folder.
