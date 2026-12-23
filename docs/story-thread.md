# The story thread

What ties God Lee together. It comes from the first whole-game story audit (`docs/audits/story-round-1.md` on `cloud/story`), 22 December 2026.
Every builder follows it for their own place.

**Who does what**
- The story writer (branch `cloud/story`) makes the changes to the main story, the gathering, the last battle and the endings: everything
  under "Said" or "Paid" that happens at the Spire, on Lantern Night or in an ending. Don't write those in your own branch.
- Each place's builder writes what happens in their own place: who sends Lee (if that person stands in it), three people who
  notice the grey ships, with lines that change as the story goes on, the promise to come if the lamp is lit, and one `<place>.done` flag. If the
  person who sends Lee stands somewhere else, write the line in `docs/threads/<place>.md` and the story writer puts it in.
- Then fill in `docs/threads/<place>.md`: the four answers, the line ids, and the exact name of your done flag.
- Don't have two quests of the same kind: one swap chain, one "ghost that turns out to be science" and one crab in the wrong shell in the whole
  game. The Gurgles keeps the crab, Clanghammer the ghost, Higglebridge the swap chain. Sunmarch and Frostmoor (swaps), Cloudspire and
  the Countess (ghosts), Tidewhistle and the Countess (crabs) change theirs to something new.
- Adventure places have moved into the open air since this was written: keep the link, and change the details to fit your place.
- Optional places can be done early, late or never. Nothing in them may break if so, and nobody may give away what happens later.

## THE THREAD

**One sentence for every builder:** *Umbrax gave away all his light and nobody noticed, so he takes everyone else's. Lee notices. Everybody he goes back for
comes back for him, and the last person he goes back for can be Umbrax.*

This is already in the story: Umbrax's note ("You never asked why you got better", `part5.py`, the page), Plato's cave ("you have to go back for the others", `part9.py`), and
the spark at the end. The adventure places already have the forgotten people. **Nobody may say this sentence out loud, and nobody may hint about Umbrax and Nan, Skye, or Kade.** The player should feel it.

**Four changes to the main story (about ten lines).**
1. *The torn list.* `part3.py:120`: the bottom of Nan's page is ripped away. Nan: "There were more. I was young, and I walked a long way." The Armada has the rest.
2. *Emberglen, Sunmarch and Frostmoor are the missing ones.* In `toEmberglen`, Nan: "A hot spring. Oh. That was on my list." In `toSunmarch`, after the report: "The old water. And the moor. That's the bottom of the page, Lee. That's all of it."
3. *Visiting day has a reason.* Before "Two weeks later", Nan: "They've been to every place I wrote down. There's only one light left they haven't got." Then "So have your family here, while it's quiet." The raid now follows.
4. *The gathering remembers.* In `toSpire` and `lanternNight2`, the lines below.

**One habit for every place.** Four small lines, which are also the brief's four questions:
- *Sent:* somebody Lee has already met asks him, with a reason from this week.
- *Said:* once, Lee says a plain line like "Somebody should have come back for him." Once in each place, different words, never a lesson.
- *Given:* whoever he helped says they'll come if the lamp is ever lit for them. (It's a lighthouse. That is what it's for.)
- *Paid:* one line in `toSpire` or `lanternNight2`, behind that place's done flag.

| Place | Who sends Lee, why now | Link | Where it pays off |
|---|---|---|---|
| **The Gurgles** (`gurgle.done`) | Old Salt: the seals have been strange since the star fell; Pearl needs a hand | Old Clonk: stuck, and nobody came back | *Spire:* "Old Clonk has walked the whole way along the sea bed. He is in a very good mood, for him." *Lantern Night:* Pearl and Button on the harbour steps |
| **Higglebridge** | Mrs Crumb's flour comes over that bridge, and it's late: the grey ships have frightened the carters | giving and taking: a fair swap is both people giving | *Spire:* the bargees bring the eight thousand eggs. That explains Daddy's omelette |
| **Cloudspire districts** | Lhamo, after the raid: people are frightened to come out | they saw Nan give her light away | *Spire:* Dema's bell calls the sky-boats in |
| **The Humdrums** (`humdrum.done`) | Lhamo: the mountain has stopped humming, and everyone thinks it's the Grey. It isn't | Thrum called and nobody answered | *Spire:* the ground hums before the attack, and the whole ridge hums back |
| **Clanghammer districts** | Snooze: the engine runs, but folk below are still cold and don't know why it stopped | people who keep things going, unthanked | *Spire:* Hob lifts the steam carts on to the ridge |
| **Hurtlestone Mine** (`hurtle.done`) | Snooze: the gate needs copper, and Winnie's brother hasn't come home | "nobody came to tell you that you'd finished" | *Spire:* the Weighmaster counts the companies in. "ALL HERE." *Lantern Night:* he counts the lanterns |
| **Tidewhistle's new part** | Doldrum: boats are still out, and the bells that bring them home are missing | the Goodnight Tune, so boats know the way home | *Ending:* the tune plays as Ami sails in |
| **Groaning Countess** | Ami: a ship that never came in, and something aboard still knocks at night | the captain is waiting for a crew who were told to leave him | *Spire:* the boot crabs, marching in step |
| **Emberglen's new part** | Bolli and Grimma: both clans must keep the spring together now | sharing is hard after the shouting stops | already at the Spire as "both clans"; let them share one pan of buns |
| **The Underkettle** (`kettle.done`) | Grimma **and** Bolli, together for once: the bell both clans wake by has gone quiet | Hrefna kept the watch and was cut off | *Spire:* All's Well rings when the battle is won |
| **Sunmarch's new part** | Azar: the water's back but the jars are still empty, and the old water-finder won't believe it | water that is shared goes further | *Spire:* cold water for every company |
| **House of a Thousand Mornings** | Azar: the palace used to light the caravan road, and it has gone dark | mirrors pass light on; none of them keeps it | *Spire:* the mirrors carry the glow of the seven lanterns down the whole ridge |
| **Bluedeep** | Oyun, after the hounds come home: they won't stop howling at the glacier | Old Grumble has waited longer than anyone | *Spire:* he walks behind the hounds. *Ending:* he won't leave Granny's side, because she laughs |
| **Muddlewood** | Wren, or Nan: the grey crept along the edge and the whisperlings have hidden | a guardian who can't see who is a friend any more | *Ending:* the first green in the Gloam is moss from Muddlewood, beside the Root Warden's seeds |

**The systems.**
- **Recruits:** each joining line gives one reason why a lighthouse, now. A map-maker because the edges are going grey; a lamplighter because it's the biggest lamp there is.
  At the Spire, one line if Lee has lots: "There aren't enough tents."
- **Critters:** they feel the grey first (Greyford's thornpups already show it). Wren: "They know before we do. Look after them, and they'll warn you."
- **The League:** Wren sends him once he is home from Tidewhistle (her letter waits its turn, behind the news from the lands): "Any critter can fight. I want to know which ones will *stay*." Its winner brings one company to the Spire ("Wren's critters", using the same `if` that recruits' companies use), and stands with Lee on Lantern Night.
- **Kingdom map and rifts:** every region at peace is a lamp the lighthouse can see. Nan, if Lee marches on a friend: "You can take a place, Lee. You can't take a friend." The rifts already do the rest.
- **Lamp-room games:** Light Bender is Lightkeeper practice. When Lee aims a beam at the Spire, he learned it here.
- **Hats:** at the second Lantern Night, Loughlan wears whichever hat Lee found last.
- **His banner:** it goes up beside the seven lanterns in `council10`. The lanterns are his council; the banner is everyone else.

**The gathering, in `toSpire`, after "They came. All of them."** One sentence for each done flag, never more than four shown, so it doesn't become a register; the rest go to `lanternNight2`.
Then one line for any player who did even one: *"Some of them nobody had come for in years. They came anyway."*

**The last step:** if Lee gives Umbrax the spark, he is the last one Lee goes back for. No new line is needed. The rest of the game will have said it.

**If there is time for only three things:** the torn list; three grey-ship lines in each new place; the gathering lines. That alone would lift the parts the story sends Lee to out of DISJOINTED.

