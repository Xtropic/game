# Lighthouse incidents: story audit 3 (commit 549784f6)

| Incident | Verdict | Why |
|---|---|---|
| 1. Perrin, "Somebody in the cove" | **FAIL** | 3 Majors |
| 2. "The great kennel escape" | **PASS** | small things only |
| 3. "The larder thief" | **FAIL** | 1 Major |
| 4. "A spoon" | **FAIL** | 1 Major |

No Blockers. Every Major is a changed line or a condition in `tools/godlee/hqincidents.py`; none needs new content.
By the story auditor's scale: none BREAKS THE STORY; the Majors make these parts forget or contradict what happened.

## Majors
1. **Perrin, never visited: Hobday thanks Lee for a coat he never gave.** (`washed`, Hobday's `later` branch.) Played: storm at g52, never went down, on to g70, then g110.
   The rock says a fishing boat is taking him home, but Hobday says "Your spare coat came back in the post, washed and mended. That's a good home he's got."
   Mrs Reddaway says "He had a bundle of letters to his sister inside that jersey, Hobday says", about a boy nobody met. Cause: "not stay" is treated as "sent".
   Fix: test `sent` for those lines; for `gone`, one line each, e.g. Hobday "Somebody was down in that cove, after the storm. I saw the writing. I wish I'd gone and looked."
2. **Perrin, stay: "When the war's over I'm going home to visit."** (`perrin-in`, LATE.) Seen at g110. It is always wrong: at g100 the camp has no way back to the lighthouse, so Lee can only
   hear it from g108, after the war. Fix: "The war's over, so I'm going home to visit. I'm going to knock on our front door, and stand back, and look at it."
3. **Perrin's name is on screen before he gives it.** His first line, "Please don't shout", comes up under the heading **Perrin** (pictured). The best line in the piece, "Nobody ever asked it. It's Perrin.",
   is spoilt. Fix: a second cast name, "A boy in a grey jersey", for everything until he says it (both routes).
4. **Larder, firm: "Hobb's bakery in Puddlebrook could use a carter."** (`firm`.) Puddlebrook's bakery is Mrs Crumb's. There is no Hobb in the game (there is a Hob, in Clanghammer), and Lee's first job was
   Mrs Crumb's flour cart. Fix: "Mrs Crumb's bakery in Puddlebrook could use a carter." It also ties in, since her flour is late because her carters are frightened.
5. **Spoon, third way: "Every single name shouted back."** (`snooze2`, board.) That night either Lee had gone with Kade or Charlee had been taken. Lee's hook is at the top and CHARLEE is up twice, so one name
   cannot have answered. It is the pay-off of the best ending, and it forgets the worst moment of the story. Fix, true on both routes: "The night the lamp went out, he read that list in the pitch dark.
   One of ours didn't answer. He left the hook empty, and read it again every night till it was full."

## Minors
6. **Larder, firm:** the list pays for "ONE CHEESE", but eleven less nine is two. Fix: "TWO CHEESES, PAID."
7. **Larder at g110:** "Then the grey ships shut the road" gives no reason to be hiding now the war is won. Fix: at g110 add "It's open again now. But I'd sold the cart."
8. **Spoon can stall.** If Lee marches on Clanghammer while it is under way, Snooze only says "Give me a while" (played), the notebook still says to hear them both, and `inc.on` keeps every other incident
   waiting until amends are made. Fix: let her spoon talk come before the cold line, or close the incident.
9. **Spoon, straight after:** Snooze and the Mayor go back to "Stores are full" and "the weather! It's nice!" at once, and say nothing about it until g110. Only the board or notice shows it. One line each would do.
10. **Perrin sent, two post services:** the coat comes "in the post", his letter in a bottle. "He had a bundle of letters... Hobday says" also needs a reason Hobday saw them.
11. **Perrin, stay:** Hobday has him "filling buckets" all night when the lamp went out. Nothing was on fire, and the story puts everyone in the lamp room drinking tea. Fix: "carrying blankets".
12. **Mrs Reddaway:** she "still can't see what colour anything is on that street", but Greyford's colour came back at g32 and all colour by g110. Name another place, or give her one glad line at g110.
13. **Mrs Reddaway:** "the other end of the row": there is one cottage on the headland, not a row. "The other end of the house" is safer.
14. **Escape:** the newt in a flower pot repeats brass gull seven, "up to its neck in a flower pot", on the same headland. Harmless, but a colander would be fresher.
15. **Echoes:** Sunmarch already has a "There's a THIEF" quest, and Emberglen somebody whose job is Counting Spoons. Different enough to keep.

## Are the choices balanced?
- **Perrin: yes, the best of the four.** No reward either way, one neighbour unhappy either way, and the yellow door painting comes on both routes.
- **Escape: yes.** Owning up gives a pasty and a salve; covering gives a pasty, then a gingerbrew when Minnow owns up by herself. Each has its own sign.
- **Larder: leans to the job.** Two happy new neighbours against a list and Miss Pettifer's regret. The milk cart "for the cave" at g110 mostly rescues "firm". Joss and Elsie are never seen in Puddlebrook.
  "Firm" also says he must pay it back, and then sends them away: say so in the choice.
- **Spoon: the third way is plainly best, as asked, and is earned.** One half alone does not unlock it, and the notebook hints fairly ("You can ask them more first"). The other two are kind and funny.

## The writing
- **Moving:** Perrin's forgotten front door; "I wouldn't have wished him any harm. I just couldn't have passed him the salt."; the small half of the loaf; Snooze with the drawer open.
- **Funny:** "Somebody is arguing ABOUT a cheese"; "cutlery burglar"; "PLEASE LEAN IN"; "godmother to a horse"; the badge Minnow made herself.
- **It belongs.** The spoons grow out of the first council scene ("I've already counted the spoons"). No jokes in Perrin's scene. British spelling, short lines (longest narration 169 characters).
- **Perrin is not Gale again.** Both have left the grey ships, but Gale is a grown sailor who joins the party in a few lines; Perrin is a lost child, and he does not join.

## Checks that passed
- 35 narrator lines (limit 60). No new line for Lee, the family or Captain Ami. No hint about Umbrax and Nan, Skye, Kade or Pip.
- Starts, pointers, a choice, something to see and a later line: present in all four.
- Nothing starts for Bodge, Grimma, Pasang, a broken realm's envoy, visiting day, the lamp out, or before the council (eight cases).
- Left unfinished, none of the incident people appear at g70, g72 or g79. Escape, larder and spoon are still open at g110. Perrin closes himself at g70.
- Started at g110: escape and larder play through, and nobody claims to have been there when the lamp went out.
- Notebook: they sit under "The lighthouse, 1 extra quest", apart from the main story. The step wording is clear.

## What I played
Twelve routes with a faked pad: Perrin stay, sent, gone; escape owned, covered, covered at g110; larder job, firm, job at g110; spoon drawer, meeting, board. The scripts placed Lee beside people between talks.

## The committed test
`tests/e2e/hqincidents.mjs` fails here if "quiet" runs before "perrin-stay" (twice out of two); "perrin-stay" alone was passing in the part I looked at. After "quiet", Lee does not move when Up is held, so no
incident starts. I think it is the test leaving a cut-off scene behind, but I did not prove that. It needs a look before anyone trusts a green or red run.

## Not checked
- A real walk through the game to each stage, saving and loading part-way, a real controller, or a TV.
- Whether each one lasts 2 to 3 minutes: not timed.
- Spoon started at g110; escape, larder and spoon left open and then finished at g110; firm and owned at g110; a broken Puddlebrook.
- The words inside the notebook's lighthouse entry on screen: read in the data, only the list was pictured.
- Whether any existing line was reworded: I did not compare with the version before.
- Sound and music, voices, and how the pictures hold up at 1920x1080.
- Whether players without the dock see more than two: the story itself seems to bring Lee over that path only around g36 and g60, so the rest may wait until g110. Read from the script, not played.

## Three things that would make it better
1. Let the empty hook do the work: at g110 the board could read "WHO'S HOME: every hook is full. Lee's has been polished."
2. After "firm", put Joss and Elsie by Mrs Crumb's bakery with one line each. It makes the two larder choices equal.
3. Give Perrin one line at g110 on the "sent" route, or a second bottle, so sending him home also ends with him and not only with the neighbours.
