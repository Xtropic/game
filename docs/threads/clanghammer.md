# Clanghammer's part of the story thread

**Done flag: `clanghammer.done`.** Set when Lee has got Big Marigold lifting again (quest `chcrane`) and Hob has made his promise.
Second flag, for a small touch: `ch.warm`, once Lee has opened the valve and the Old Workings have heat again.

## The four answers
- **Sent.** Forewoman Snooze, once she is quartermaster (`snooze-lh`, script `snoozeTalk` in `tools/godlee/part3.py`; flag `ch.sent`): the engine is running, but a letter
  says the folk in the Old Workings are still cold, and nobody went down to tell them why it stopped. When Lee has put it right she says so (flag `ch.thanked`).
- **Said.** At the shut valve in the Old Workings (`clanghammer-valve`, `gl-ch-old` 25,7). Lee: "They waited. Somebody should have come back down."
- **Given.** Hob, at the end of his quest (`clanghammer-hob`): "if that lamp of yours ever gets lit because YOU need somebody, I'm coming. With every steam cart in this
  Yard. I don't care how high up it is. I've got a crane." Wick makes a smaller promise at the end of his (`clanghammer-wick`, quest `chknock`, flag `quest.chknock.end`).
- **Paid.** For the story writer, in `toSpire`, behind `clanghammer.done`. A suggestion: "A yellow crane comes over the ridge, very slowly, on a steam cart. Behind it are eleven more
  steam carts. Hob is waving. He is also apologising to the mountain." For Lantern Night, if there's room, behind `ch.warm`: "The Old Workings have sent two hundred and twelve lamps."

Nothing here needs either flag. All of it can be done early, late or never.

## Who notices the grey ships
Gateman Ferris (`clanghammer-gate`, Hammer Yards), Granny Vane (`clanghammer-telescope`, Cliff Terraces) and Digger Lode (`clanghammer-digger`, Old Workings). Each has five sets of lines:
g34 before the engine runs; g34 after, to g70; g72 to g83 (only once the lighthouse has been raided); g85 to g103; g108 on. `news()` in `tools/godlee/city_clanghammer.py`.
Little Seam and the lamp girl also have lines for while the Old Workings are cold.

## Kind of quest kept here
The ghost that turns out to be science (`chknock`, "Something is knocking").

## Snooze's jobs, in order
She offers the Old Workings first, yes or no. `ch.settled` is set when Lee has finished it (and she has thanked him) or turned it down. **Any other job of hers should wait for `ch.settled`.**
In `tools/godlee/gathering.py`, the `hurtle` sender does. If he turned it down she asks again later; it can be taken at any time.

## Joining this with the Hurtlestone Mine
Both repaint `public-godlee/painted/clanghammer/ground.webp`: taking either side alone loses something (the mine's stair, or the town's new cobbles and steam). A finished join, with the
stair painted on top of this version, `gathering.py` waiting for `ch.settled`, and a browser test (`snoozejobs`), is on branch `claude/youthful-cerf-9p3pkj`.
