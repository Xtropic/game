# Story audit, round 1 (a script audit)

22 December 2026. Main game read at `0372187` (`mac/godlee` has since gained only two polish documents). Branches read at:
cloudspire `1054259`, clanghammer `aec5769`, sunmarch `4563d72`, brave-hypatia (Higglebridge, Tidewhistle) `c688acb`,
sweet-tesla (Emberglen) `62bf6ba`, sea-caves `2696bcb`, adv-mountain-forest `dbe9116`, adv-mine-ship `6f4908a`,
keen-ride (volcano, palace) `68ac85b`, adv-ice `18fcf8b`, critters `9f2c905`, playthroughs `1cb480e`.

## Verdict: DISJOINTED (provisional)

There is no joined-up build yet, so section 8 (on screen) was **not done** and this verdict is provisional.

The main story is good. Its start and its end hold together, and it has a real theme: **light can only be given, never taken, and you go
back for the others.** Two things break it up:

1. **The middle is a list.** From Emberglen to Frostmoor, Lee goes where the next letter tells him to.
2. **The new places don't know the story is happening.** I searched all six new city scripts and all four written adventure scripts for the
   Armada, the grey ships, Umbrax, the Gloam, Skarra, the Lightwells and Kade. **No line of dialogue mentions any of them.** (Clanghammer's gateman
   and a few Emberglen and Sunmarch people do notice that their engine, spring or well stopped, but never who did it.) Nothing Lee does in
   them is mentioned in the last battle or the ending.

The good news: the adventure places already share the game's theme without knowing it. Each has somebody who was stuck or calling, and nobody came.
So the repair is mostly changed lines. See THE THREAD.

## The spine

What Lee wants at first: to win Lantern Night with his brains. What he learns: to give his light away, and go back for people.

1. Lee builds the Lantern Launcher to win the contest, **but** the launcher goes astray, **so** he and Charlee find the fallen star.
2. **So** Skarra's Armada comes for it, **but** Lee bursts with light and breaks the well, **so** home isn't safe, **so** he goes to Cloudspire and "asks for the tea".
3. Nan trains him and he makes friends with Kade and Pip, **but** the Armada raids the Grand Clash: Nan gives away the last of her light, her journal is stolen, Pip is gone.
4. **So** they relight the old lighthouse and start a council.
5. He visits home, **but** Greyford has gone grey, **so** they read Nan's torn page: the Armada is going down her list of Lightwells.
6. **So** Clanghammer (second on the list), **so** Tidewhistle (third on the list).
7. **AND THEN** a letter comes from Emberglen (`part5.py:40-41`). It isn't on the list and nobody asks why the Armada is there.
   What it gives the story is strong (Umbrax is Nan's son, who gave her all his light), but Lee finds that by luck.
8. **AND THEN** "A week later", a report about Sunmarch and Frostmoor (`part6.py:43-49`). Two more lands, no reason these two.
9. **AND THEN** "Two weeks later. Visiting day" (`part7.py:26`). A good quiet scene, but nothing causes it.
10. **But** the Armada raids the lighthouse and somebody Lee loves is taken, **so** east: Underroot, the grey wall, the Gloam.
11. **So** the cages, Skye, Umbrax; Lee gives all his light away and it comes back, **but** Umbrax flees to the Spire.
12. **So** every land marches; the last battle; what to do with Umbrax; **so** a second Lantern Night, and the star-stone hatches.

Three "and then"s, all in a row, at exactly the stage where most of the optional places open. That is why the game feels like parts there.

## Every part against the spine

"-" means nothing in the script. A row with two or more "-" is a fault. Places with only a design document are judged on that document.

| Part | Who sends Lee, and why now | Link to story or theme | What he brings back that matters later | Who mentions it after |
|---|---|---|---|---|
| Puddlebrook | home | the start and end | everything | everybody |
| Cloudspire, story | the drawing: "ask for the tea" | Nan, Kade, the raid | training, the lighthouse | sky-boats at the Spire |
| Cloudspire, new districts | - | - (nobody mentions the raid on their own arena) | recruits Tsering, Dema | - **FAULT** |
| Greyford | he sees it on the way home | the first drained place | Hetty, the needle idea | Hetty at the end |
| Clanghammer, story | Nan's list | Lightwell | the engine, Snooze | riveters, steam carts |
| Clanghammer, new districts | - | the engine stopped, never by whom | recruits Hob, Wick | - **FAULT** |
| Tidewhistle, story | Nan's list | Lightwell; go back for the crew | sailors, Clatter | sailors at the Spire |
| Tidewhistle, new part | - (the bells follow from the flood) | bells so boats know the way home (nearly the theme) | recruit Limpet | - **FAULT** |
| Higglebridge | - | - | recruit Tuppence | - **FAULT** |
| Emberglen, story | a letter | the page about Umbrax | Tansy, both clans | clans at the Spire |
| Emberglen, new part | the story passes through | the debate is noticed | recruit Una | - **FAULT** (light) |
| Sunmarch, story | Clatter's or Ami's report | the needle in the water | Azar, the still | riders at the Spire |
| Sunmarch, new part | the story passes through | well dry or flowing is noticed | recruits Pouri, Darya | - **FAULT** (light) |
| Frostmoor | the same report | sled-hounds pulling grey sledges | hounds, the bracelet | hounds at the Spire |
| Underroot | on the road east | seeds, to undo the grey | Root Warden, foxfire louse | the Spire |
| The Gurgles | Pearl, at the shore | a pup and a stuck crab nobody came for (never said) | tide charm, crab, Plunge | - **FAULT** |
| The Humdrums | Zimba | Thrum calls and nobody answers (never said) | charm, hushwing, Zimba | - outside the city **FAULT** |
| Hurtlestone Mine | Winnie | the Weighmaster: "nobody came to tell you that you'd finished" | needle, moth, Magnus | - **FAULT** |
| The Underkettle | Ketil | gran cut off, a bell that wakes both clans | charm, Clinker, Hrefna | - outside Emberglen **FAULT** |
| Muddlewood (design) | - | - | a critter | - **FAULT until written** |
| Groaning Countess (design) | - | - | - | - **FAULT until written** |
| Bluedeep (design) | - | Old Grumble, frozen and waiting: fits | - | - **FAULT until written** |
| House of a Thousand Mornings (design) | - | "wake the light"; "himself and everyone who helped": the best fit of all | recruit Parvaneh | - **FAULT until written** |
| Recruits tied to the story (`quests.py:131-165`) | they come because of what Lee did | yes, each one | a companion | themselves; few later |
| Recruits met in the districts (`quests.py:32-128`) | each wants a small favour | - | a companion; eight bring a company to the Spire | - unless one of the eight **FAULT** |
| City quests | the giver | - | coin, a hat, sometimes a recruit | the giver only **FAULT** as a group |
| Critters | Wren, "which kind are you?" | "that kind will trust you" | team mates | Temur, Wren |
| The Critter League | - (a sign appears) | - | a rank, coin | - **FAULT** |
| Army battles in the story | the story | yes | yes | yes |
| Kingdom map, regions, bandits | Nan's ledger | marching on friends is *taking*, never said | coin, companies | only the broken lands |
| Rifts | each land comes to the door | yes: taking or sharing | alliance kept or lost | cold greetings, making up, the Spire line-up: **the best memory in the game** |
| Hidden places (Skyreef, sunken library) | Lee sees them | light wonder, no link | Haldis (a company), atlas, a hat | partly |
| Tutorials | whoever is there | - | how to play | not needed |
| Lamp-room minigames, Island Maker | the lighthouse | bending light: fits, never said | - | - **FAULT** (small) |
| Hats for Lochlann | Lee | family | a collection | nobody at the ending (small) |

**Works, so please don't touch:** Pottle's routine; saved sailors helping with Skye; Hetty; Orla's small print; Jude's map; the seven lanterns; the egg;
the rifts; Old Salt's knot turning up in the Underkettle (`adv_kettle.py:231`). These are the pattern to copy.

## Faults

### BREAKS THE STORY

1. **No new place knows about the grey ships.** All of `tools/godlee/city_*.py` and `adv_*.py` on their branches.
   *A child feels:* "Nan lost her light and Pip was stolen, and everyone here is swapping spoons." It hurts most after the raid (g70)
   and with the last battle waiting (g100-107), when Higglebridge and Tidewhistle are open (`city_higglebridge.py:26`, `city_tidewhistle.py:19`) and talk as if nothing is wrong.
   *Smallest fix:* three people in each place get one extra line by stage: before their land is helped, after the raid, and before the Spire.
   Cloudspire needs one more: somebody who was in the stands when Nan held up the dome.
2. **The middle is three "and then"s.** `part5.py:40-41`, `part6.py:43-49`, `part7.py:26`; the list ends at three places in `part3.py:120`.
   *A child feels:* "Why are we going there?"
   *Smallest fix:* the page is torn. Add to `part3.py:120` that the bottom is ripped off. Then "Emberglen. That's one of the ones off the bottom of my list" in
   the letter scene, and the same for Sunmarch and Frostmoor. Three lines make one chase out of the whole game.
3. **Clanghammer's water puzzle can vanish.** `part1.py:218-223` (Old Salt's chat about cliffs) sets `glWater`. `part3.py:352` and `360-363` use the same
   flag for "the boiler is full".
   *A child feels:* Snooze says the boiler is empty, then the engine starts anyway. The player who talks to everyone gets the broken version.
   On `cloud/playthroughs` a new objective also reads this flag, so it would say the boiler is full before Lee has carried a bucket.
   *Smallest fix:* rename the one in `part1.py` to `glLaozi`.
4. **Brakk makes friends and then forgets.** If Lee beat him by a trick, Emberglen mends it (`part5.py:193`, `302-306`, "...Maybe a bit."). But at the lighthouse
   `part3.py:505-509` still says "I'm not working for someone who wins like that", and his chair only opens for the fair route (`part3.py:472`).
   Yet he leads the rescue in Part 8 either way.
   *Smallest fix:* open the trials when `glBrakkFair` **or** `glBrakkSoft` is set. His visiting stages (`part3.py:569`, g35-36) must then also cover g60.

### FEELS BOLTED ON

5. **Nothing optional reaches the last battle or the ending.** `part10.py:35` lists only the main lands. `armies.py:239` on has eight recruits' companies and no
   adventure place, city recruit or critter. The second Lantern Night (`part10.py:118-155`) has Puddlebrook people, Hetty and Skye only.
   *A child feels:* "I helped a hundred people. Where are they?"
   *Smallest fix:* one line each, by flag, in `toSpire` and `lanternNight2` (words in THE THREAD).
6. **Adventure places have no reason to go now.** Gurgles, Humdrums, Hurtlestone and Underkettle each begin with a stranger at the door.
   *Smallest fix:* somebody Lee already knows points him there in one line; the lighthouse notice board (`part3.py:619-634`) is ready made for it.
7. **The Critter League is a separate game.** `critters.py:158`: "A roped ring and a chalk board". Nobody sends Lee, and no story line reads a win
   (`krank.*` and `won.tourney.*` are used only in `src/kith/tourney.ts` and its panel).
   *Smallest fix:* one line from Wren to start it, one for the final win, one critter company at the Spire.
8. **The same quest twice, and the same idea three times.** Swap chains in Higglebridge (`city_higglebridge.py:255`) and Sunmarch (`city_sunmarch.py:848`).
   A "ghost" that turns out to be science in Cloudspire (`city_cloudspire.py:338`) and Clanghammer (`city_clanghammer.py:375` on).
   A hermit crab in the wrong shell in the Gurgles (`adv_gurgle.py:192`), Tidewhistle (`city_tidewhistle.py:201`), and planned for the Countess.
   *A child feels:* "I've done this one."
   *Smallest fix:* give Pouri a different favour, or let her have heard of Tuppence ("There's a girl in Higglebridge who swapped a button for a clock. I'm going to beat her").
   Give the Countess's captain a different trouble: he won't leave his ship because he promised to wait for his crew.
9. **District recruits ask favours with no story in them** (`quests.py:32-128`): lost feathers, tongs, hoods, bells, then a quiz.
   *Smallest fix:* leave the favours; change each joining line to say why a lighthouse, now. The story recruits further down the same file show how.
10. **Three different people run the Sunmarch caravans**: Speedy Azar (`part6.py:50`, `part10.py:35`), Caravan-master Shirin (`quests.py:154`) and Caravan Boss Farrokh
    (`rifts.py:39`), whose camel is called Speedy (`rifts.py:119`).
    *Smallest fix:* one clause: Farrokh is "minding Azar's caravans while she's with you"; Shirin becomes a trader.
11. **Choices the game forgets.** Save the crowd or chase Skarra sets a flag nobody reads (`part2.py:421`, `429`; the map scrap from the chase is used, the saved crowd isn't).
    Keeping Hetty's light (`part3.py:303`) isn't read either.
    *Smallest fix:* the Cloudspire person in fault 1 says "You came back for us" if `glSaveCrowd`. Hetty says one line at the end if `glKeptLight`.
12. **Island Maker, Light Bender and Shadow Cave** have no reason to be there (`part3.py:98-111`, `546-554`). *Smallest fix:* Nan calls them a Lightkeeper's practice.

### SMALL

13. **How long was the engine stopped?** "Grey ships came over yesterday" (`part3.py:332`), "hadn't turned in a month" (`quests.py:138`). Change Tock's to "in days".
14. **How was the prisoner taken?** "On a grey ship" (`part8.py:124`), then "in a grey cage on a grey cart" a few days ago (`part8.py:168`, `171`). Say the ship landed and they went on by cart.
    Kade has had the key "for weeks" (`part9.py:95`) on a journey of days: "for days".
15. **Why not fly?** "My boat can get anywhere. Probably." (`part3.py:125`), and Tansy flies into Frostmoor (`part6.py:257`), yet Lee needs a caravan. One line: grey ships own the sky out east.
16. **The star-stone.** "He has hardly let it out of his sight since the night it fell" (`part10.py:171`) is untrue on the route where Skarra took it (`part7.py:181`, returned at `part9.py:155`, `164`).
    On that route say "since he got it back".
17. **Orla sits "in the same spot as before"** (`part10.py:152`). There is no earlier scene on the wall. Cut the words, or set her there on the first Lantern Night.
18. **Kade in the wrong place.** The Skyreef and frozen lake scenes open again from g100 (`hidden.py:13`, `190`, `197`) and Kade speaks (`29`, `141`, `183`) even if Lee turned him away. Use his `KADE_WITH` check, or Charlee.
19. **Snooze's coal.** The Armada jammed Clanghammer's engine, then Bodge wants to sell the Armada coal (`rifts.py`, `riftClang`). Give him one line: "I know what they did. The pipes still want paying for."
20. **Ami's dock** can be built before she is met, and she speaks there (`hq.py:28`, `105`). Make it need `chair.marisol`.
21. **"Pema and Skye's kite flyers"** fight at the Spire even if Skye is asleep (`armies.py:262`). Make it "Pema's kite flyers" unless `glSkyeHome`.
22. **Old words from the other game:** "Your kith fight for themselves here; no handler steps over the rope" (`src/kith/tourney.ts:76`) and "kith with no rank yet" (`src/ui/tourneyPanel.ts:87`).
    I didn't check whether God Lee swaps the word before it's shown.
23. **The herald gives things away.** From g30 the board says Clanghammer's engine has stopped (`part3.py:622`), before Lee learns the list. Start that line at g34.
24. **One objective for two stages** (`part5.py:23-24`, g51 and g52): after one job is done it still lists all three.
25. **Names used twice.** Biscuit (a League critter, an ox, a ram and a cat), Gerald, Nettie, Finn, Duchess, Wick (a crab and a lamplighter who can both live at the lighthouse), Kaveh, Ketil and Ketill,
    Parvaneh (a Sunmarch woman and the planned recruit). Background people may repeat; **anyone who joins needs a name of their own.** Rename the lamp crab and Sunmarch's Parvaneh.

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
- **The League:** Wren sends him after the lighthouse is lit: "Any critter can fight. I want to know which ones will *stay*." Its winner brings one company to the Spire ("Wren's critters", using the same `if` that recruits' companies use), and stands with Lee on Lantern Night.
- **Kingdom map and rifts:** every region at peace is a lamp the lighthouse can see. Nan, if Lee marches on a friend: "You can take a place, Lee. You can't take a friend." The rifts already do the rest.
- **Lamp-room games:** Light Bender is Lightkeeper practice. When Lee aims a beam at the Spire, he learned it here.
- **Hats:** at the second Lantern Night, Lochlann wears whichever hat Lee found last.
- **His banner:** it goes up beside the seven lanterns in `council10`. The lanterns are his council; the banner is everyone else.

**The gathering, in `toSpire`, after "They came. All of them."** One sentence for each done flag, never more than four shown, so it doesn't become a register; the rest go to `lanternNight2`.
Then one line for any player who did even one: *"Some of them nobody had come for in years. They came anyway."*

**The last step:** if Lee gives Umbrax the spark, he is the last one Lee goes back for. No new line is needed. The rest of the game will have said it.

**If there is time for only three things:** the torn list; three grey-ship lines in each new place; the gathering lines. That alone would lift the parts the story sends Lee to out of DISJOINTED.

## What I did not check

- **Nothing was seen on screen.** No build, browser, test or picture was run, by order. Section 8 wasn't done. Section 7 (look, sound, controls) was judged from scripts and data only, which can't show whether places look or sound alike.
- Frostmoor's city, Muddlewood, the Groaning Countess, Bluedeep and the palace have no script yet, only design or picture documents.
- `HANDOVER.md`, which the auditor file tells me to read, isn't in the repo. `docs/threads/` doesn't exist yet either.
- I didn't read every line of the TypeScript in `src/`, nor all of `tutorials.py`, `treasures.py` and `battlefields.py`.
- Faults 3, 4, 18 and 20 come from reading flags and conditions. They should be confirmed by playing them.
- I didn't listen to voices or music, or open anything private.
- The branches are still moving. Anything added after the commits above isn't covered.
