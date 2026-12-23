# Join rehearsal (in progress; last written 22:30, 23 December)

**So far: it joins cleanly, and both fresh auditors passed it (ONE GAME; SHIP).** This file is finished at about 06:45 on 24 December.

## Where the join starts

On `claude/kind-volta-dtjl93`: the systems work alone ends at `08379d9c` (the report `final-systems.md`; its code is `48cf4957`, on which all 56 GitHub
jobs passed). **The join starts at the next commit, `235dd03f`.** To take the systems work without the join, use `08379d9c`.

## For the lighthouse session (`claude/happy-allen-6mr7nh`)

Found by the two auditors on the joined build, still there at `64942199`. All are in `tools/godlee/hqincidents.py` or `hqchallenges.py`.

1. **Captain Ami won't take Lee back, though the game says she will.** With no dock, after the gull's note has brought him home, talking to her on the
   jetty gives only her usual chat; the way back is a bare sparkle beside her. Fix: give `marisol-lh`'s talk a first branch, in `last()`: when
   `inc.lift.from` is set and `hq.dock1` isn't, do what `inc-lift-home` does. Keep the sparkle.
2. **The flower-pot newt is caught out of sight behind the built council hall**, and Lee is then asked what to take out of the bag for a critter he can't
   see. Fix, tried once in the running game: `a["flee"] = [8, 13, 16, 15]` in `escape()`.
3. **Mrs Reddaway is Mrs Crumb in a purple dress** (`mw-nutter` is itself made from `baker`), and both can be in the hall. Fix: another townswoman as the
   base, such as `tidewhistler2`. Marnie is still very like the recruit Tuppence (she holds a fish), and Hobday like Barnaby Twig.
4. **Perrin's time words.** "I was, this morning" and "I've been trying all day" are said however long after the storm Lee first comes. Suggested: "I was,
   until the storm", "I've tried and tried". The storm can also still start at g36, just before the council sails.
5. **Lantern light stays on the beach for ever** if Lee hides Perrin and the story moves on. Fix: also clear `inc.patrol` and `inc.patrol.away` in the
   g70 to g110 zone of `washed()`.
6. **Lee comes out of the hall into a pen of people** when the larder is finished and Gale is still waiting. Fix: stand `q-gale-6` at (18, 15).
7. **Snooze's cheese joke** can still open her talk on visiting day, and after Lee has marched on Clanghammer, with the stores shut until he says sorry.
   Fix: in `hqchallenges.last()`, only at the headquarters stages, and not once Clanghammer is broken with.
8. Small: "It won't budge" as the pot dashes off, if caught before Marnie is met; the chalk line's "gull standing on it" isn't there.

Nothing here for the other sessions.
