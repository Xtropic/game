# Join rehearsal: do the four branches make one game?

24 December 2026. **Yes. They join cleanly, and the joined game passes its tests.** The code to take is `eda6f935`, now the head of `mac/godlee`: the join
(`d6fbc91e`) and three commits of auditors' fixes made on the Mac: `01c8b01f`, `569b9f8f` and `eda6f935`. Later commits on this branch only change this report.

**State at 06:40.** Everything passes up to `569b9f8f`, and nothing is failing. `eda6f935` landed at 06:19: it joins and builds cleanly and passes the pack check, but its tests are still running, here and on GitHub.
Both routes through the whole story last passed on `01c8b01f`.

## Where the join starts

On `claude/kind-volta-dtjl93`, the systems work alone ends at `08379d9c` (the report `final-systems.md`; its code is `48cf4957`, on which all 56 GitHub
jobs passed). **The join starts at the next commit, `235dd03f`.** To take the systems work without the join, use `08379d9c`.

## What was joined

| Branch | Commit |
|---|---|
| `mac/godlee` | `93a13a5a` (the new title; includes `132e2c08`), then `01c8b01f`, `569b9f8f` and `eda6f935` on top of the join |
| `cloud/playthroughs` | `27215ed1` |
| `cloud/final-places` | `b2594d4a` |
| `claude/kind-volta-dtjl93` (systems) | `48cf4957` |
| `claude/happy-allen-6mr7nh` (lighthouse) | `ccc59254` |

## What clashed

| Where | What happened | How it was settled |
|---|---|---|
| `data/godlee/story.json` | Generated, so every branch had its own copy | Rebuilt with `python3 tools/godlee/part1.py`, never merged by hand |
| `tools/godlee/part8.py` | Playthroughs and places both added the same setting, with different comments | One copy kept |
| `tools/godlee/rifts.py` | Playthroughs moved Farrokh and places moved Chief Grimma, to stop them sharing a tile | Both moves kept: Farrokh at (9, 11), Grimma at (11, 11) as envoy and (6, 11) to make amends |
| The lighthouse at (8, 11) | **Found by a unit test, only in the join.** Farrokh, back to make amends, stood on the tile where the lighthouse now puts Elsie | Farrokh makes amends at (10, 11) instead (`rifts.py`) |
| `tests/e2e/godlee7.mjs` | The hard-road test looked for Grimma at the old spot, so it stopped on visiting day. The game was right | The test looks at (6, 11) |

No picture was made separately on two branches. No army sources changed in the join, so `gen.py` wasn't needed.

## Tests

Types check. The pack check (`node tools/pack.mjs --check`) passes on a `PACK_TEXT=1` build and on the normal build: 68 files.
Eight old saves open: g5, g9 and g20 were really played on an older build; g40, g57, g64, g70 and g110 were made from a filled-in save.
Unit tests: 665 and 117 pass on `569b9f8f`, and the old saves open there.

**GitHub ran every test on `d6fbc91e` and all 57 jobs passed** (run 51488688584; the maps job only runs on `mac/godlee`). On `569b9f8f` 53 passed,
none failed, and 5 were stopped when `eda6f935` replaced it. The run on `eda6f935` (51526840168) had just started when this was written.

The table is my own runs, the latest of each; the build column is the commit tested. `ce9dd8cb` came before the lighthouse's last changes, `63dda484`
before the two fixes above, `d6fbc91e` before the Mac's fixes, and
`569b9f8f` before the last of them. On `63dda484` two things failed, both from the clashes above and both passing
since: one unit test (Farrokh and Elsie) and the hard road (Grimma's spot).

| Test | Result | Build |
|---|---|---|
| kingdom | pass, 13 checks | `01c8b01f` |
| army | pass, 5 checks | `ce9dd8cb` |
| travel | pass, 12 checks | `ce9dd8cb` |
| tutorials | pass, 37 checks | `ce9dd8cb` |
| lighthouse | pass, 9 checks | `569b9f8f` |
| league | pass, 8 checks | `63dda484` |
| critters | pass, 4 checks | `ce9dd8cb` |
| battlefields | pass, 1 checks | `ce9dd8cb` |
| adventure | pass, 36 checks | `ce9dd8cb` |
| adv-hurtle | pass, 30 checks | `ce9dd8cb` |
| adv-countess | pass, 25 checks | `ce9dd8cb` |
| adventure-glitterway | pass, 25 checks | `ce9dd8cb` |
| adventure-humdrum | pass, 40 checks | `ce9dd8cb` |
| adventure-kettle | pass, 33 checks | `ce9dd8cb` |
| adventure-muddlewood | pass, 52 checks | `ce9dd8cb` |
| adventure-morning | pass, 27 checks | `ce9dd8cb` |
| godlee | pass, 14 checks | `ce9dd8cb` |
| godlee2 | pass, 16 checks | `569b9f8f` |
| godlee3 | pass, 14 checks | `569b9f8f` |
| godlee4 | pass, 5 checks | `63dda484` |
| godlee5 | pass, 8 checks | `63dda484` |
| godlee6 | pass, 9 checks | `63dda484` |
| godlee7 | pass, 3 checks | `01c8b01f` |
| godlee8 | pass, 6 checks | `63dda484` |
| godlee9 | pass, 5 checks | `63dda484` |
| godlee10 | pass, 5 checks | `d6fbc91e` |
| godlee-whole | pass, 95 checks | `01c8b01f` |
| godlee-whole-hard | pass, 98 checks | `01c8b01f` |
| clanghammer | pass, 63 checks | `63dda484` |
| clanghammer2 | pass, 40 checks | `63dda484` |
| city-cloudspire | pass, 35 checks | `569b9f8f` |
| city-sunmarch | pass, 86 checks | `63dda484` |
| towns | pass, 124 checks | `63dda484` |
| town | pass, 86 checks | `63dda484` |
| league-loss | pass, 4 checks | `63dda484` |
| xbox | pass, 39 checks | `569b9f8f` |
| long | pass, 5 checks | `d6fbc91e` |
| city-cloudspire2 | pass, 34 checks | `d6fbc91e` |
| grey | pass, 2 checks | `d6fbc91e` |
| sound | pass, 8 checks | `d6fbc91e` |
| sound-game | pass, 22 checks | `d6fbc91e` |
| difficulty | pass, 7 checks | `d6fbc91e` |
| rooms | pass, 170 checks | `569b9f8f` |
| rooms2 | pass, 86 checks | `d6fbc91e` |
| minis | pass, 8 checks | `d6fbc91e` |
| strike | ran to the end (records a scene, checks nothing) | `d6fbc91e` |
| tide | ran to the end (records a scene, checks nothing) | `d6fbc91e` |
| moments | ran to the end (records a scene, checks nothing) | `d6fbc91e` |
| moments-story | ran to the end (records a scene, checks nothing) | `d6fbc91e` |
| moments-choices | ran to the end (records a scene, checks nothing) | `d6fbc91e` |
| moments-enda | ran to the end (records a scene, checks nothing) | `d6fbc91e` |
| moments-endb | ran to the end (records a scene, checks nothing) | `01c8b01f` |
| moments-endc | ran to the end (records a scene, checks nothing) | `01c8b01f` |
| moments-endings | pass, 3 checks | `01c8b01f` |
| moments-games | pass, 6 checks | `01c8b01f` |
| moments-games2 | pass, 3 checks | `01c8b01f` |
| hqrooms | pass, 63 checks | `569b9f8f` |
| hqincidents | pass, 322 checks | `569b9f8f` |
| critter-keeps | pass, 10 checks | `d6fbc91e` |

## Auditors

Both were new to the work, and both played earlier joins, before the lighthouse's last changes:

- **Story auditor, `2a9495aa`: ONE GAME.** 0 Blockers, 2 Majors, 7 Minors.
- **General auditor, `7edd4c20`: SHIP.** 0 Blockers, 3 Majors, 7 Minors, all in the lighthouse incidents.

No auditor of mine has played `d6fbc91e` or anything later. The handover session ran its own from `d6fbc91e` on, and the Mac's three commits are its answers to them.

## The eight lighthouse points

Checked in the code of `d6fbc91e` (and nothing later undoes them), and in the lighthouse's own test where it covers them. **Seven are fixed and one is partly fixed.**

1. **Captain Ami takes Lee back:** fixed. Talking to her on the jetty now gives the way home; the test does it.
2. **The flower-pot newt:** fixed. It runs to where Lee can see it, and sits by Marnie once caught.
3. **Look-alikes:** partly fixed. Marnie (ginger, straw hat) and Hobday (white beard) no longer look like recruits. **Mrs Reddaway has brown hair, no
   headscarf and a straw hat, but is still Mrs Crumb's figure and basket in another colour.** Small; I left it, because pictures are frozen.
4. **Perrin's time words:** fixed ("until the storm", "I've tried and tried"), and the storm no longer starts on the eve of sailing at g36.
5. **Lantern light on the beach:** fixed. Moving the story on clears it.
6. **Room to walk out of the hall:** fixed another way. Joss and Elsie moved instead of Gale; the test walks Lee out with everybody about.
7. **Snooze's cheese joke:** fixed. Only at the headquarters stages, and not after breaking with Clanghammer.
8. **Small wording:** fixed. The pot has a line of its own, and the chalk line no longer promises a gull.

## Not checked

- A real Xbox, its pad, a television, or the sound by ear.
- The four incidents from a real New Game: the tests set the stage by script.
- The first auditors didn't play a Critter League match, all ten gulls, or the raid, Part 8 and the ending on screen. The tests play all of these.

## Spoken lines, against `mac/godlee` `93a13a5a`

Counted from the finished script. `(lighthouse)`, `(places)` and `(playthroughs)` say which branch a line came from;
`(mac)` is a line changed on the Mac after the join. The 19 to record are the same in `d6fbc91e` and `eda6f935`.

| Who | New or changed | To record |
|---|---|---|
| Narrator | 80 (72 from the lighthouse, whose limit is 125, and 3 changed or added on the Mac after the join) | 18 |
| Family (Lee) | 1 | 1 |
| Captain Ami | 0 | 0 |
| Everybody else (read, never recorded) | 231 | 0 |

"To record" uses the game's own rule: narrator lines are only recorded when they are inside a story script.

### To record: narrator (18)

1. (places) By the fire, a herder is singing. Two notes come out of her at once: a low drone, and a high whistle above it, like a flute.
2. (lighthouse) The wind gets up out of nowhere. For ten minutes the sea tries to climb the headland. Then it stops, as if somebody has shut a door.
3. (lighthouse) Charlee runs to the tower and whines at the lamp room floor. There's something down there, in the cove.
4. (lighthouse) Lee shakes his head. Charlee shakes everything.
5. (lighthouse) There's a boy by the rocks, wet through, in an Armada jersey, holding on to his bag with both arms. The colour has gone out of him, right to the ends of his fingers.
6. (lighthouse) Lee holds out a hand. It takes a long time. Then a cold grey one takes hold of it.
7. (lighthouse) A boat bumps on the sand. Three lanterns come ashore. Grey coats.
8. (lighthouse) Lee fetches bread, cheese and his own spare coat. It's too small. Perrin puts it on anyway, and does up every button.
9. (lighthouse) The kennel door is wide open. The kennel door is never open.
10. (lighthouse) There's something small and round out on the grass, wearing a flower pot. It thinks that nobody can see it.
11. (lighthouse) She gives Lee the other half of the sandwich. It's cheese. It's a very good sandwich.
12. (lighthouse) Nobody says anything. The sandwich gets smaller. Then it stops.
13. (lighthouse) Minnow goes very pink. She's holding half a sandwich. She looks at Lee.
14. (lighthouse) Somebody is arguing with a cheese. No. Somebody is arguing ABOUT a cheese.
15. (lighthouse) A man gets up fast, and stands in front of a little girl. She has jam all round her mouth.
16. (lighthouse) Joss writes it all down, even the crusts. Lee makes sure that they both get a hot supper, and Mrs Crumb's bakery in Puddlebrook could use a carter.
17. (lighthouse) There's a row going on up on the headland. It seems to be about a spoon.
18. (lighthouse) By teatime there's a board outside, with a hook for everybody. At sundown the Mayor reads it out, and each time somebody shouts Here!, Snooze hangs up a name.

### To record: family (1)

- **Lee** (places): "Throat singing! She's shaping her throat and mouth so one of the hidden high notes inside her voice gets loud enough to hear on its own."

### No longer said, so their recordings aren't needed

- By the fire, an old herder is singing. Two notes come out of him at once: a low drone, and a high whistle above it, like a flute.
- Throat singing! He's shaping his throat and mouth so one of the hidden high notes inside his voice gets loud enough to hear on its own.

### All new or changed narrator lines (80)

- (lighthouse) SHUT, says a notice on the stores. THE QUARTERMASTER IS BUSY EATING CHEESE, APPARENTLY. ASK HER YOURSELF, IF YOU DARE.
- (places) The tiny crab climbs onto Lee's boot, and holds on tight.
- (places) The little moth lands on the end of Lee's nose, and folds its wings as if it has always lived there.
- (places) The pup turns round three times on Lee's boots, and sits on them. It is like wearing two pies.
- (lighthouse) A note on the armchair, in Nan's writing: GONE TO SEE ABOUT SOMETHING. KETTLE'S ON. I HAVE COUNTED THE BISCUITS.
- (lighthouse) Nan's kettle. It hasn't been off the boil since the day she moved in. Nobody is allowed to ask how.
- (lighthouse) Lee's bench. Everything on it is almost finished. Some of it has been almost finished for weeks.
- (lighthouse) Every bed has a name chalked over it. One just says BISCUIT THIEF. Charlee looks the other way.
- (lighthouse) Somebody has carved NO ELBOWS into the long table. Somebody else has carved an elbow.
- (lighthouse) It's warm in here, and it smells of mint. The glass lets the sunlight in, and stops the warm air blowing away.
- (lighthouse) It fetches Lee a slipper. It's the wrong slipper, and it isn't Lee's, but it's very proud.
- (lighthouse) It looks at Lee's pocket. It looks at Lee. It looks at the pocket again. It knows.
- (mac) The old keeper's way down to the beach. The ladder goes all the way down inside the wall, and yes, it's as long as you'd think. It only goes to the beach.
- (lighthouse) Barrels, a very big knot, and a hundred years of dust. Somebody has left a lamp burning, so that nobody trips over the dust.
- (lighthouse) A rock pool. The tide comes in and fills it twice a day, like a bath that runs itself.
- (lighthouse) A little blue rowing boat. In faded white paint, along the side: PROPERTY OF THE KEEPER. HANDS OFF. THIS MEANS YOU, GULLS.
- (lighthouse) Behind the rock there's a little brass gull. Scratched under its feet: GULL ONE. IT IS RAINING.
- (lighthouse) There's a little brass gull holding up the end of Nan's bookcase. Scratched under it: GULL TWO. STILL RAINING.
- (lighthouse) A little brass gull, under the end of the bed. Scratched under it: GULL THREE. POLISHED THE LAMP. RAINING.
- (lighthouse) The builders dug up a little brass gull, and used it to stop a barrel rolling. GULL FOUR. TAUGHT A REAL GULL TO SIT.
- (lighthouse) Something in the straw. A little brass gull, slightly chewed. GULL FIVE. THE REAL GULL HAS TAUGHT ME TO SIT.
- (lighthouse) Somebody's been using a little brass gull as a doorstop. GULL SIX. HAVE EATEN ALL THE BISCUITS. RAINING.
- (lighthouse) A little brass gull, up to its neck in a watering can. GULL SEVEN. TRIED TO GROW A TOMATO. IT DROWNED.
- (lighthouse) A little brass gull on the cellar floor. It must have fallen off its peg. GULL EIGHT. HID THE REST, FOR SOMETHING TO DO.
- (lighthouse) A little brass gull, wedged behind the rock. GULL NINE. IS THAT THE SUN? NO. IT WAS A MAN IN A YELLOW HAT.
- (lighthouse) Right at the end of the jetty, a little brass gull looks out to sea. GULL TEN. IT CAN'T RAIN FOR EVER.
- (lighthouse) Ten brass gulls in a row, all shining. One of them looks a bit smug.
- (lighthouse) Lee sets the last gull on its peg. Click. Behind the rail, a little door swings open.
- (lighthouse) Inside there's a purse, one more gull, no bigger than a thumb, and one more note. TOLD YOU IT WOULD STOP.
- (lighthouse) A brass rail with ten little pegs. Scratched into the stone above it: TEN GULLS. HID THEM ALL MYSELF. IT WAS RAINING AND I WAS BORED.
- (lighthouse) A letter in a bottle. HOME SAFE. THE DOOR IS YELLOW. I STOOD AND LOOKED AT IT FOR SO LONG THAT MY SISTER THOUGHT I WAS SELLING SOMETHING. THANK YOU FOR THE COAT. PERRIN.
- (lighthouse) He's put a little painting in with it. Lee knows just where to hang that.
- (lighthouse) I'M COMING TO VISIT, NOW THAT IT'S ALL OVER. MY SISTER IS COMING TOO. SHE SAYS THAT SHE WANTS TO SEE THE LAMP. PERRIN.
- (lighthouse) Chalked on the rock, above the tide line: A FISHING BOAT IS TAKING ME HOME. THANK YOU FOR LEAVING THE LAMP ON.
- (lighthouse) Got it! Under the flower pot there's a mossy newt. It looks at Lee, looks at the pot, and pulls the pot back down.
- (lighthouse) The newt is sitting very still. Every so often it tries to turn round inside its pot, and can't.
- (lighthouse) A sootwing has moved in on Nan's rug, as near to the fire as it can get. It's a chimney bird. It must think that this is a hotel.
- (lighthouse) Two round eyes in the dark. It's a coal beetle, covered in cobwebs, and extremely proud of every one.
- (lighthouse) A tide newt is sitting by the rowing boat, waiting for somebody to row it. By the look of it, it has been waiting for some time.
- (lighthouse) The loftbuck has eaten half the flower bed. It looks Lee in the eye, and eats one more.
- (lighthouse) SHUT THIS DOOR. I MEAN ME. SIGNED, MINNOW, ASSISTANT KEEPER.
- (lighthouse) SHUT THIS DOOR. THIS MEANS LEE. The last word has been crossed out, and MINNOW is written in, very neatly.
- (lighthouse) SHUT THIS DOOR. THIS MEANS LEE.
- (lighthouse) A trail of crumbs, and two sets of footprints. One is big. The other is very small, and has jumped in every puddle.
- (lighthouse) Nan's biscuit tin. Four biscuits have gone. In their place there's a button, and a scrap of paper that says SORRY.
- (lighthouse) Somebody has slept down here. One blanket, for two, and full of wet sand. One loaf, cut in half, and only the small half has been eaten.
- (lighthouse) TWO CHEESES, PAID. ONE LOAF, PAID. FOUR BISCUITS, PAID. ONE JAR OF JAM. NO, TWO, I'VE ASKED HER. PAID. THANK YOU FOR THE SUPPER. J. TARROW.
- (lighthouse) FORTY SPOONS OR NO SUPPER. It's written on a pillowcase.
- (lighthouse) BANG TWICE FOR THE MAYOR. Underneath, somebody has been banging.
- (lighthouse) A chalk line. One end says SPOONS and the other says SPEECHES. Something has been pecking at the middle.
- (lighthouse) WHO'S HOME: every hook is full. Somebody has added CHARLEE, twice, in case he goes out and comes back.
- (lighthouse) WHO'S HOME. There's a hook for everybody at the lighthouse. Lee's is at the top.
- (lighthouse) MEETING TONIGHT. SUBJECT: MORE MEETINGS. PLEASE BRING YOUR OWN SPOON.
- (lighthouse) THE MAYOR'S MEETING WILL NOW BE HELD IN A WHISPER. PLEASE LEAN IN.
- (places) The tide road, and the sea is over it. Ami's boat is quicker.
- (lighthouse) The beach is empty again. There's one grey glove on the sand.
- (lighthouse) A gull lands on Lee's hat, coughs politely, and holds out a note.
- (mac) FUNNY SORT OF WEATHER. I'VE GONE TO HELP WITH THE BOATS, AND THE KETTLE'S ON. POP HOME WHEN YOU CAN. NAN.
- (lighthouse) THE CRITTERS ARE UP TO SOMETHING. NOTHING IS ON FIRE. POP HOME WHEN YOU CAN. NAN.
- (lighthouse) SOMETHING ODD IN THE STORES. IT ISN'T MICE. MICE DON'T SAY SORRY. POP HOME WHEN YOU CAN. NAN.
- (lighthouse) TWO OF YOUR COUNCIL AREN'T SPEAKING TO EACH OTHER. IT'S VERY LOUD. POP HOME WHEN YOU CAN. NAN.
- (mac) The arena gates are chained. A poster says: THE GRAND CLASH. SEE YOU NEXT YEAR.
- (places) By the fire, a herder is singing. Two notes come out of her at once: a low drone, and a high whistle above it, like a flute.
- (lighthouse) The wind gets up out of nowhere. For ten minutes the sea tries to climb the headland. Then it stops, as if somebody has shut a door.
- (lighthouse) Charlee runs to the tower and whines at the lamp room floor. There's something down there, in the cove.
- (lighthouse) Lee shakes his head. Charlee shakes everything.
- (lighthouse) There's a boy by the rocks, wet through, in an Armada jersey, holding on to his bag with both arms. The colour has gone out of him, right to the ends of his fingers.
- (lighthouse) Lee holds out a hand. It takes a long time. Then a cold grey one takes hold of it.
- (lighthouse) A boat bumps on the sand. Three lanterns come ashore. Grey coats.
- (lighthouse) Lee fetches bread, cheese and his own spare coat. It's too small. Perrin puts it on anyway, and does up every button.
- (lighthouse) The kennel door is wide open. The kennel door is never open.
- (lighthouse) There's something small and round out on the grass, wearing a flower pot. It thinks that nobody can see it.
- (lighthouse) She gives Lee the other half of the sandwich. It's cheese. It's a very good sandwich.
- (lighthouse) Nobody says anything. The sandwich gets smaller. Then it stops.
- (lighthouse) Minnow goes very pink. She's holding half a sandwich. She looks at Lee.
- (lighthouse) Somebody is arguing with a cheese. No. Somebody is arguing ABOUT a cheese.
- (lighthouse) A man gets up fast, and stands in front of a little girl. She has jam all round her mouth.
- (lighthouse) Joss writes it all down, even the crusts. Lee makes sure that they both get a hot supper, and Mrs Crumb's bakery in Puddlebrook could use a carter.
- (lighthouse) There's a row going on up on the headland. It seems to be about a spoon.
- (lighthouse) By teatime there's a board outside, with a hook for everybody. At sundown the Mayor reads it out, and each time somebody shouts "Here!", Snooze hangs up a name.

### Everybody else (231)

**Miss Pettifer (22)**

- (lighthouse) "You worked it out without me? I'd made a list, and everything."
- (lighthouse) "He's asked me to be godmother to a horse. I said yes. I don't know what it involves."
- (lighthouse) "A milk cart came this morning. There was no bill. The driver said to tell the boy with the dog that it's for the cave."
- (lighthouse) "He's put the cheeses in order of smell. It's the cleverest thing I've ever seen. I'm still cross."
- (lighthouse) "I've been leaving a cheese out at night, just in case. Nobody comes for it. I don't like that as much as I thought I would."
- (lighthouse) "So THAT'S how you get a job here? I filled in a form, Lee. I filled it in three times. It wanted to know my shoe size."
- (lighthouse) "Rules are rules. I did give the little one my lunch. That isn't a rule. That's a sandwich."
- (lighthouse) "You might go and say sorry to Forewoman Snooze first. I would. She's sharpening a pencil."
- (lighthouse) "One grown-up, and one little one. So where have they got to?"
- (lighthouse) "Well? You've seen the crumbs, the biscuit tin and the blanket. So who's been at my cheese?"
- (lighthouse) "And which of them can write SORRY? Have another look in that biscuit tin."
- (lighthouse) "Forewoman Snooze, jumping in puddles? ...Oh dear. She's got ears like a bat."
- (lighthouse) "One big, one small, and one blanket between them. And whoever cut that loaf left the big half for somebody else."
- (lighthouse) "That isn't a robber, is it? That's somebody's mum. Or somebody's dad."
- (lighthouse) "So where are they now? They're not in the cellar. I've been down there with a broom."
- (lighthouse) "He'd have to have four feet, and two of them don't match. Look at those footprints again."
- (lighthouse) "Not one drip on my stairs, and I mopped them twice. What was in that blanket, Lee?"
- (lighthouse) "Wet sand! Of course. That tunnel comes out right on the beach. Go gently, Lee. You don't know how long they've been frightened."
- (lighthouse) "And who's had this morning's cheese, then? It was still warm. The space where it was, I mean. What was in that blanket?"
- (lighthouse) "Two of them? In the cove? Then be careful, Lee. Or be kind. I can never tell which one comes first."
- (lighthouse) "Eleven cheeses on Monday. Nine today. I'm only the assistant, but I can count to eleven."
- (lighthouse) "It isn't the critters, they'd have left the rind. Look for clues, Lee. Out here, in Nan's kitchen, and down in that cellar."

**Forewoman Snooze (22)**

- (lighthouse) "I heard that."
- (lighthouse) "I hear that I eat cheese in the middle of the night."
- (lighthouse) "Forty years I've counted other people's dinners, and I've never touched a crumb. All right. That was a proper sorry."
- (lighthouse) "Don't ask who's awake, Lee. Ask who's hungry."
- (lighthouse) "I'm allergic to cheese. It gives me hiccups. You'd have heard me in Clanghammer."
- (lighthouse) "I'm not saying one word about it. Not while there are SIGNS."
- (lighthouse) "Thirty-nine, Lee. I've counted again."
- (lighthouse) "Forty spoons. I count them every night. Last night there were thirty-nine, and I know exactly who's got the other one."
- (lighthouse) "That's what HE said."
- (lighthouse) "I don't want another spoon. Then I'd have forty, and it would be a lie."
- (lighthouse) "One spoon each, Lee. If they're all back in the drawer at night, then everybody came home and had their supper."
- (lighthouse) "The night that the ships came to Clanghammer, I had eleven left over. I sat there with the drawer open till they'd all walked in. I've counted ever since."
- (lighthouse) "Forty. Thank you. That's all I wanted."
- (lighthouse) "Thirty-nine, then. I'll just lie there and wonder. I do that anyway."
- (lighthouse) "Every name?"
- (lighthouse) "All home."
- (lighthouse) "Everybody's home. I heard them all say so. I'm still short of a spoon, and do you know, I don't mind."
- (lighthouse) "Thirty-nine. I counted twice. Don't look at me like that, I'm only saying."
- (lighthouse) "Forty, Lee. Forty! I counted them again, just because it was nice."
- (lighthouse) "The night the lamp went out, he read that list in the pitch dark. One of ours didn't answer. He left the hook empty, and read it out every night till it was full."
- (lighthouse) "I carved a new fortieth spoon out of a chair leg. It isn't the same. But it's been a comfort."
- (lighthouse) "He never touched the spoons again. I left one out for him once. He didn't notice. I was a bit sorry."

**Perrin (21)**

- (lighthouse) "We're through. I've never liked a crab so much."
- (lighthouse) "The war's over, so I'm going home to visit. I'm going to knock on our front door, and stand back, and look at it."
- (lighthouse) "One of those three troopers liked seals. I hope he got to see one."
- (lighthouse) "It's YELLOW! Our front door. I was drying a plate and there it was. I painted it quickly, before it could go away. Look, over there on the wall."
- (lighthouse) "My knees are still wobbling. But we did it, didn't we? Right under their noses."
- (lighthouse) "I've dried all the plates. Is there anything else? I'd like there to be something else."
- (lighthouse) "Made it. Get down! There are two more of them, by the tunnel."
- (lighthouse) "It's warm. I'd forgotten that it could be."
- (lighthouse) "He's gone down to the water! Now, quick, to the log. Please."
- (lighthouse) "He never even turned round. What does he WANT to hear?"
- (lighthouse) "It worked! He's not looking at the sand any more. We can get to the log."
- (lighthouse) "Now he's holding the lantern even tighter."
- (lighthouse) "I won't move. I'm good at not moving."
- (lighthouse) "There's nobody by the tunnel. Now!"
- (lighthouse) "They've stopped listening to the net. What are they waiting for?"
- (lighthouse) "Nearly! They both looked up."
- (lighthouse) "They've all gone. The tunnel's dark. Come on!"
- (lighthouse) "It's Perrin."
- (lighthouse) "They've come back for me."
- (lighthouse) "They're between us and the tunnel. And your friend's boat is right round on the far side of the headland."
- (lighthouse) "My name's Perrin. In case anybody comes looking."

**Mayor Pennyworth (18)**

- (lighthouse) "I am not discussing it while there are SIGNS! ...I do like mine, though."
- (lighthouse) "I stand by my spoon!"
- (lighthouse) "It was a perfectly good spoon, and I needed something to bang on the table! I was calling a MEETING!"
- (lighthouse) "I DID shout. I ALWAYS shout."
- (lighthouse) "I shall give it back when she stops calling me a cutlery burglar!"
- (lighthouse) "Ah. Well. Nobody, as it happens."
- (lighthouse) "In Puddlebrook I'd bang a spoon and the whole square would come. Everybody here is so busy, and so brave. I only wanted to be some use to somebody."
- (lighthouse) "Quite right. A rule is a rule. I'll hold my meetings... quietly."
- (lighthouse) "SPLENDID! Meeting at six! Bring a chair!"
- (lighthouse) "You want to know who's home. And I... could READ IT OUT! Every night! LOUDLY!"
- (lighthouse) "EVERY name!"
- (lighthouse) "ALL HOME!"
- (lighthouse) "I've been practising the names. CHARLEE is my favourite. It has such a good echo!"
- (lighthouse) "Two people came to my meeting! One of them was me!"
- (lighthouse) "I tried banging on the table with a carrot. It isn't the same. It's also now soup."
- (lighthouse) "I've written a great many speeches. That list is the best one, you know. It's only names."
- (lighthouse) "Somebody came to my last meeting! Mr Pottle! He was lost, but he stayed!"
- (lighthouse) "When the lamp went out I banged two saucepan lids together. They ALL came to that one."

**Mrs Reddaway (15)**

- (lighthouse) "I knitted that boy a second jumper. Don't look at me like that. The first one had shrunk."
- (lighthouse) "I've been thinking about that boy. If he ever comes back, tell him that I've got wool."
- (lighthouse) "He went before I'd made up my mind about him. I wish I'd been quicker."
- (lighthouse) "I thought I heard somebody crying, the night of that storm. I told myself it was the wind."
- (lighthouse) "I've knitted some blankets for that cove. Somebody might need them, one night. Anybody might."
- (lighthouse) "I went home to look, last week. The gate's red, Lee. It's as red as anything."
- (lighthouse) "I still can't look at that grey jersey. So I've knitted him a new one. That's all it is. It's not a present."
- (lighthouse) "He had a bundle of letters to his sister inside that jersey. Captain Ami saw them. They never let him post one. I didn't know that."
- (lighthouse) "You did ask me. I'll give you that."
- (lighthouse) "You didn't ask us, did you?"
- (lighthouse) "I'm sleeping up in the lamp room tonight. I'm not cross with you, Lee. I'm just not ready."
- (lighthouse) "Thank you. I'll sleep tonight. I wouldn't have wished him any harm. I just couldn't have passed him the salt."
- (lighthouse) "I had a red gate, and a street full of flowers. Then a grey ship came. They say that the colour's come back now. I can't see it yet. I only see it grey."
- (lighthouse) "Maybe he's sorry. I hope he is. But I came here to feel safe, and I'd hear him through the wall."
- (lighthouse) "That wind took all my washing. Every sock. The gulls look very smart."

**Marnie Fudge (14)**

- (lighthouse) "I've known who it was since the sandwich. I'm just waiting to be told."
- (lighthouse) "I've got a helper who checks the door nine times. I timed her. We'd have been quicker to brick it up."
- (lighthouse) "That door's been shut four times since you left. I'm counting."
- (lighthouse) "YOU? With your own hands? Well, well. Then you'll muck out the kennel today, and every Saturday, like anybody else would."
- (lighthouse) "Thank you. That's a harder thing to catch than a newt. You're still mucking out."
- (lighthouse) "And you, Lee. That was well herded. These are for you."
- (lighthouse) "That newt can't reach the latch. I've seen it try. Have another go."
- (lighthouse) "Five out of five, and first time, every one! You LOOKED. Most people only chase."
- (lighthouse) "All five, and the flower pot! Right. Now then. Which of you left my door open?"
- (lighthouse) "They're OUT! Five of my lodgers! They're not lost, they're only being silly. There's nowhere for them to go but here."
- (lighthouse) "You've caught one already? Good lad! It won't go indoors, though. See if you can work out why."
- (lighthouse) "Two on the headland. The rest like it warm, or dark, or wet, so try Nan's fire, the cellar and the cove."
- (lighthouse) "Take my bag: a warm brick, a dark box, a bucket of sea water, a bunch of flowers and a spare pot. There's one thing in there for each of them."
- (lighthouse) "Watch what they're doing before you choose. A critter always tells you what it wants. It just doesn't do it out loud."

**Hobday (12)**

- (lighthouse) "That lad was up all night when the lamp went out, carrying blankets. Nobody asked him to."
- (lighthouse) "You did right by him, I think. I still look down at that beach whenever it's stormy."
- (lighthouse) "That lad went home on a fishing boat. I'd have liked to say goodbye."
- (lighthouse) "Somebody was down in that cove, after the storm. I saw the writing. I wish I'd gone and looked."
- (lighthouse) "I go down there after every storm now, with a lamp. Just in case."
- (lighthouse) "He's teaching me to peel a potato in one go. I've peeled potatoes all my life. I thought I knew how."
- (lighthouse) "Captain Ami brought your spare coat back, washed and mended. That's a good home he's got."
- (lighthouse) "I'd have done the same. Mind you, I don't have to sleep under the same roof as him, and Mrs Reddaway does."
- (lighthouse) "You were fair to him, and he's got a coat. But he was shaking, Lee. I'd have kept him."
- (lighthouse) "One of theirs? He's a boy, and he's cold. When I was a boy I did what I was told as well. It took me years to stop."
- (lighthouse) "Mind you, I'm not the one they took a street from. Ask Mrs Reddaway."
- (lighthouse) "Did you see that storm? I've lost my umbrella. If you see an umbrella going past, it's mine."

**A corporal (12)**

- (lighthouse) "Back to the ship. Nobody mentions the crab."
- (lighthouse) "You again? Back over there, sonny, where I can't trip over you."
- (lighthouse) "Halt! ...Oh. It's a boy and a dog. Have you seen another boy? Grey jersey, looks sorry for himself?"
- (lighthouse) "Well, keep out of the light. We're searching. It's very official."
- (lighthouse) "Never mind seals. Eyes on the sand."
- (lighthouse) "It's a cliff. They do that. Eyes on the sand."
- (lighthouse) "What was THAT?"
- (lighthouse) "Then stop looking at it. Think! The boy's got no food and no boat. What's he going to want?"
- (lighthouse) "A BOAT. If you hear one creak of that jetty, we all run."
- (lighthouse) "Leave it."
- (lighthouse) "Was that a boat?"
- (lighthouse) "The jetty! He's after a boat! RUN!"

**Minnow (11)**

- (lighthouse) "Um. I think Marnie wants to ask us something."
- (lighthouse) "I don't know who left it open. It could have been anybody. Anybody who likes sandwiches."
- (lighthouse) "I told her. It was me, not you. I couldn't eat my sandwiches. So I've got your Saturdays now, and this is to say thank you."
- (lighthouse) "When the lamp went out, not one of them ran. I'd shut the door. I sat with my back against it all night, just in case."
- (lighthouse) "I've still got five Saturdays to go. It's fine. I like Saturdays."
- (lighthouse) "I keep thinking about it. I'm all right. I'm just thinking about it."
- (lighthouse) "I'm Assistant Keeper now! There's a badge. I made the badge."
- (lighthouse) "My legs were like jelly. But then it was over. It's much worse before than after, isn't it?"
- (lighthouse) "You didn't have to do that. Nobody's ever done that."
- (lighthouse) "It was me. I went to make a sandwich. I forgot the door, and then I was too frightened to say."
- (lighthouse) "I know."

**Joss Tarrow (11)**

- (lighthouse) "I've got my milk round back, every village on the road. The first churn always comes here."
- (lighthouse) "I've paid for the biscuits as well. Nan gave me my button back. She'd sewn it on to a new coat."
- (lighthouse) "I've counted the cheeses twice. There are nine. There'll be nine tomorrow, too."
- (lighthouse) "We're still here. I said that we would be."
- (lighthouse) "It was me. All of it. She doesn't know. She thinks that we're on holiday."
- (lighthouse) "I'm Joss. I had a cart, and a milk round, all the way to Greyford. Then the grey ships shut the road. By the time that it opened again, I'd had to sell the cart."
- (lighthouse) "I was going to pay it all back. I know that's what everybody says."
- (lighthouse) "A job? A real one? With a hat?"
- (lighthouse) "No, love. It's just got a lot better."
- (lighthouse) "That's fair. It's more than fair. You could have shouted."
- (lighthouse) "Take as long as you like. We're not going anywhere. That's rather the trouble."

**A boy in a grey jersey (8)**

- (lighthouse) "I'm still here. I didn't know where else to be."
- (lighthouse) "Please don't shout. I'm not with them. I was, until the storm."
- (lighthouse) "They were taking the fishing boats from a village. All of them, and it was all they had. I was meant to hold the rope. I let go of it."
- (lighthouse) "Then the storm came. I don't know if I fell in or jumped."
- (lighthouse) "I've been trying to think what colour our front door is, at home. I can't. I've tried and tried."
- (lighthouse) "They'll be angry that I'm gone. I don't think they'll know my name, though. Nobody ever asked it."
- (lighthouse) "Home? You'd let me go home? Nobody ever asked me what I wanted, before."
- (lighthouse) "I'll wait. I'm good at waiting."

**Elsie (7)**

- (lighthouse) "I've got a bucket. It's my cheese bucket."
- (lighthouse) "I'm not scared of the dark. I lived in a cave. I told everybody that, when the lamp went out, and then I held their hands."
- (lighthouse) "I've got my own bed! It hasn't even got any crabs in it."
- (lighthouse) "Dad says we live here now. Is there still cheese?"
- (lighthouse) "We ARE on holiday. We live in a cave, and there's cheese."
- (lighthouse) "Is the holiday over?"
- (lighthouse) "Bye, cave! Bye, cheese!"

**Gilda, who does the drying-up (7)**

- (lighthouse) "FORTY SPOONS! Oh, hello, Lee. Which side are you on?"
- (lighthouse) "HA! Hear that, Peck?"
- (lighthouse) "Hm. Well. I did put mine up first."
- (lighthouse) "All right. It was only a pillowcase."
- (lighthouse) "I went back for my apron last night. She was just standing there, with the drawer open. But she wasn't looking at the spoons, Lee. She was looking at the DOOR."
- (lighthouse) "She does that every night, once she's counted. I've never liked to ask her why."
- (lighthouse) "There's a row on, about a spoon. You'd better hear it from her first. She tells it louder."

**A tired trooper (5)**

- (lighthouse) "It was a crab, Corporal."
- (lighthouse) "I hate this beach. The only good thing about it is the seals. Did you hear a splash? I'd love it to be a seal."
- (lighthouse) "Something knocked."
- (lighthouse) "A SEAL!"
- (lighthouse) "Wolf. I'm staying right here, Corporal, in the light, with you."

**The newt in the pot (5)**

- (lighthouse) It pats the brick. It offers the brick its pot. The brick doesn't want it.
- (lighthouse) It lifts the pot, looks into the box, says something short in newt, and puts the pot down again.
- (lighthouse) It gets a drip on its nose, and shuts the pot like a door.
- (lighthouse) It plants one, in the hole on top. Now it's a flower pot with a flower in it.
- (lighthouse) Out of the old one, into the new one. There's room to turn round! It sits down inside it, and waits to be carried home.

**The sootwing (5)**

- (lighthouse) It hugs the brick. It hugs the sock. It walks home behind them with its eyes shut, bumping into things.
- (lighthouse) It gets into the box, finds that there's no fire in there, and gets out again, very slowly, so that Lee knows it's cross.
- (lighthouse) It looks at the bucket. It looks at Lee. It moves the bucket away from the fire with one foot.
- (lighthouse) It sneezes. Now they're black flowers.
- (lighthouse) It wears the pot as a hat, and goes back to looking at the fire.

**The coal beetle (5)**

- (lighthouse) It rolls the brick into a corner and sits as far away from it as it can. Too bright, too hot, too socky.
- (lighthouse) In it goes, cobwebs and all. The lid shuts by itself. From inside comes a small, happy hum.
- (lighthouse) Its cobwebs get wet. It looks at Lee for a long time. Lee says sorry to a beetle.
- (lighthouse) It holds them upside down, by the petals, to be polite.
- (lighthouse) It knocks on the pot. It doesn't get in. There's a hole in the top, and light might come through it.

**The tide newt (5)**

- (lighthouse) Tsssss. It leaves one wet footprint on the brick, and watches it dry up. It looks worried.
- (lighthouse) It looks inside for the tide. No tide.
- (lighthouse) SPLOSH. It gets in, holds on to the rim with both hands, and nods at Lee. Row!
- (lighthouse) It puts them in the rowing boat, very neatly, and goes on waiting.
- (lighthouse) It fills the pot with sand, turns it over, and takes it off. A castle! But it isn't going anywhere.

**The loftbuck (5)**

- (lighthouse) It eats the sock. It leaves the brick.
- (lighthouse) It eats the lid.
- (lighthouse) It tastes one drop, pulls a terrible face, and has six daisies to take the taste away.
- (lighthouse) It follows the bunch all the way home, one bite at a time. By the kennel door there are only stalks. It eats the stalks.
- (lighthouse) It looks in the pot. There's nothing growing in there. What sort of person brings an empty pot?

**Mr Peck, who does the chairs (5)**

- (lighthouse) "I'll take my sign down when Gilda takes hers down. Hers went up first. Fair's fair."
- (lighthouse) "Hers is down? Then so is mine. It was giving me a headache, anyway."
- (lighthouse) "I put forty chairs out for that meeting. At seven o'clock I put forty chairs away again. He held the door open for me."
- (lighthouse) "He never said a word, Lee. And he ALWAYS says a word. I'd ask him about that, if I were you, and not about the spoon."
- (lighthouse) "I'm for the Mayor! I'm not sure what about. You'd better ask him."

**A tall trooper (4)**

- (lighthouse) "That fishing net keeps rattling, Corporal. That's four times I've been to look at it."
- (lighthouse) "A sandwich?"
- (lighthouse) "There goes that net again."
- (lighthouse) "That was a plop, Corporal. Boats creak."

**Master Lhamo (1)**

- (lighthouse) "Tilly and I have been having the same argument about milk for years. We're both enjoying it very much."

**Fizz (1)**

- (mac) "I'm only up for the day. I've given all your spanners names, so they don't get lost. That one's Susan."

**Stoker Tock (1)**

- (lighthouse) "Nothing to shovel in here, so I've been sweeping. It's like shovelling, only politer."

**Mo (1)**

- (mac) "Shh! We're only visiting, and Zoom's asleep in somebody's slipper. If you see anyone hopping, you don't know anything."

**Keeper Wren (1)**

- (lighthouse) "They all like to sleep facing the door. They want to be the first to see who's come home."

**Mrs Crumb (1)**

- (mac) "Sit down, love, before it goes cold. Then sit down again. There's pudding. I can't stop long, I've bread in the oven at home."

**Big Bertram (1)**

- (lighthouse) "I carried this table in all by MYSELF! Then they said it was the wrong way round. So I carried it out, and I carried it in again!"

**Gardener Roya (1)**

- (mac) "Don't pull that one up! It isn't a weed. It's a carrot with big ideas. I'm just up from Sunmarch to check on it."

**Old Mother Hesketh (1)**

- (mac) "The bees do the flowers, and I do the toast. We all know our jobs. The orchard can manage without me till supper."

**Old Saran (1)**

- (mac) "No ice to cut through, and the fish come right up to say hello. It's almost cheating. I'm only here till the tide turns."

**Hekla (1)**

- (mac) "I've found four shells, a boot, and another boot. They're both left ones. I'm looking for somebody very unusual. I'm on holiday."

**Grandmother Oyun (1)**

- (playthroughs) "Word travels fast across the snow. If the grey comes for the lighthouse, Frostmoor will come for you."
