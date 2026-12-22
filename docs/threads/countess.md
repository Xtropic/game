# The Groaning Countess: its place in the story

Built in `tools/godlee/adv_countess.py`. Open from g41, along the sandbank at the end of the Mangrove Walk's pier. Can be done early, late or never.

- **Sent.** Ami stands in Tidewhistle and at the lighthouse, not here, so this is for the story writer to place (g41 on,
  `"not": "quest.countess.1"`): Ami: "There's a big crooked ship out past the Mangrove Walk, mate. The locals reckon something on it knocks, every single night.
  Nobody's ever been out to ask. I would, but... nah, you go. Tell me EVERYTHING." Everything here still makes sense if she never says it.
- **Said.** Lee, to the Captain (when he knocks the right way): "You were knocking for them. Somebody should have knocked back." And to him afterwards
  (script `countess.finale`): "We live in a lighthouse. If you ever see the big lamp lit for you..."
- **Given.** Captain Clamp (script `countess.finale`): "Then we'll come. ALL of us. In STEP." With it, the silver bosun's call: "When you blow it, somebody comes. That's what it's FOR."
- **Paid.** At the Spire, forty boots march up the beach, very nearly in step. On Lantern Night, somebody knocks at the lighthouse door: knock, knock... knock. Not written here.

**Flags.** Place finished: `countess.done`. The Captain is out of puff: `countess.beat`. He knows the truth: `countess.knocked` (always set before `countess.done`).
Bootle has joined as a critter: `countess.friend` (critter id `gl-bootle`).

**Who notices the grey ships** (their lines change from g50, and stop from g100): Bosun Bootle (as Lee sets off), the bossy parrot on the deck (`countess-dparrot`),
Captain Clamp (after the end, `countess-captain2`).
