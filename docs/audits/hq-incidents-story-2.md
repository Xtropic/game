# Lighthouse incidents and the note home: story audit 4 (commit d8dd1657)

| Part | Verdict | Why |
|---|---|---|
| 1. Perrin, "Somebody in the cove" | **FAIL** | 2 Majors |
| 2. "The great kennel escape" | **FAIL** | 1 Major |
| 3. "The larder thief" | **PASS** | Minors only |
| 4. "A spoon" | **PASS** | Minors only |
| 5. Nan's note and Ami's lift | **FAIL** | 1 Major |

No Blockers. All four Majors were seen in play. Each is a condition or a reordered line in `tools/godlee/hqincidents.py`; none needs new scenes.

## Majors
1. **Perrin: Lee asks first, and is then told off for not asking.** (`washed`, Mrs Reddaway, `stay` branch.)
   Played: chose "Ask what people up on the headland think first". She said "I came here to feel safe, and I'd hear him through the wall." Lee then brought Perrin up, and she said:
   "You didn't ask us, did you?" The child who took most care gets a false telling-off, in the most serious of the four.
   Fix: set `inc.perrin.asked` when Lee talks to her after meeting Perrin. If it is on: "You did ask me. I'll give you that. I'm sleeping up in the lamp room tonight. I'm not cross with you, Lee. I'm just not ready."
2. **Perrin: met, but never fetched. Both neighbours forget him.** (`gone`, the `later` branch of both.)
   Played: met him at g60, talked to both neighbours, went on to g70, looked again at g104 and g110. Hobday, who had said "He's a boy, and he's cold", now says "Somebody was down in that cove, after the storm. I saw the writing."
   Mrs Reddaway says "I thought I heard somebody crying... I told myself it was the wind." These lines are right only if Lee never went down.
   With no dock it is easy to reach. The story brings Lee home at g60 and the storm starts; if he then leaves for Sunmarch, there is no lift back (see Minor 5).
   Fix: test `inc.perrin.met`. Hobday: "That lad went home on a fishing boat. I'd have liked to say goodbye." Mrs Reddaway: "He went before I'd made up my mind about him. I wish I'd been quicker."
3. **Escape, covering for Minnow: her confession can be lost for good.** (`escape`, actor `minnow-in`: the LATE branch comes first and also sets `inc.escape.told`.)
   Played: covered at g62, next in the kennel at g110. Minnow only says "When the lamp went out, not one of them ran." The sign outside then changes to MINNOW by itself, and "I told her. It was me, not you" and the ginger brew never come.
   A player without a dock often sees the lighthouse once, so this is a likely route, and it loses the point of the kinder choice.
   Fix: if covered and not told, give the confession first, at any later stage. Say the lamp line on the next talk.
4. **Lift: Captain Ami, who said she would wait, doesn't know about it.** (`nudge`, `inc-lift-home`; `marisol-lh`.)
   The message says "Captain Ami will wait on the jetty, to take you back." She stands there beside a red boat. Lee talks to her: "The sea's that way, mate. Probably." Played three times in a row.
   Before that she may give him Wren's letter ("Build me a dock... and I'll run you to every ring there is") or send him to the Groaning Countess. The real way back is a sparkle on bare planks at the other end of the jetty.
   He met her in person on the way out, so he will go to her on the way back. He isn't stuck, but the promise is broken at the join.
   Fix: while `inc.lift.from` is on and there is no dock, talking to Ami runs the same choice, with the line she already has: "Where to, mate?" Do this before the letter. Keep the sparkle, or put it by the red boat.

## Minors
**Note and lift**
5. **An open errand with no way home.** If something starts at g60 and Lee leaves for Sunmarch without a dock, the Quests page still says to go to the cove, but no lift is offered and no gull comes, because `inc.on` is still set.
   Nan hasn't asked him, so the rule isn't broken. Played: left at g60, and in Sunmarch at g62 the quest is open with no Ami and no note. Fix: turn `inc.lift` on whenever `inc.on` is set, there is no dock and he is in one of the three towns.
6. **Nan calls him home and isn't there.** "COME AND SEE THAT WE'RE ALL RIGHT", but Nan stands on the headland only from g30 to g36. The one answer is an easily missed note on her armchair: "GONE TO SEE ABOUT SOMETHING."
   Fix the storm note: "BIG STORM COMING. I'M OUT SEEING TO THE BOATS. GO AND SEE THAT THE OTHERS ARE ALL RIGHT, WHEN YOU CAN. KETTLE'S ON. NAN."
7. **The main goal has no place while he is home.** The top of the screen still says "Tell Speedy Azar at the caravanserai (north)", with no needle to follow, and the Main story page still says to follow the gold needle.
   This was already so with a dock. "The way back" on the Quests page mostly rescues it. Fix: say "back in Sunmarch" there.
8. **Perrin sent home during a lift:** her boat "slips out on the evening tide" with him, and is waiting on the jetty as Lee comes up. Fix: "One of Ami's sailors rows him out on the evening tide...", or leave it.

**Perrin**
9. "Nobody asked me what I wanted before. I want to go home." comes when Lee has chosen for him, and hasn't asked. Fix: start the scene "Lee asks him what he wants. Then he fetches bread, cheese and his own spare coat."
10. Two lines can never be heard: Hobday's "I go down to that cove after every storm now, with a lamp" and Mrs Reddaway's "I've knitted some blankets for that cove". "Gone" only happens from g70, so `before` is never set. They are good lines: use them at g110.
11. Mrs Reddaway's grey street still has no glad line at g110, when all the colour is back.

**Escape**
12. "So I've got your Saturdays now": Lee was never given Saturdays, only an hour of mucking out. Fix, Marnie: "Then you'll muck out the kennel, like anybody else would. Every Saturday."
13. "I've got a helper who checks the door nine times. I timed her." can be heard a minute after it happened. Hold it until `later`.

**Spoon**
14. "Forty, Lee. Every night this week." is said seconds after the spoon goes back (played). Fix: "Forty, Lee. I've counted them three times. I like it."
15. If it is settled at g110, neither of them mentions it (played, board ending): straight back to the weather and the next errand. Let the "straight after" lines work at g110 too.

**Larder**
16. After "firm", Joss and Elsie are still never seen in Puddlebrook. The list and the milk cart carry it.

## Audit 3: was each fault really fixed?
- **Fixed:** the coat he never gave (1, only when Lee never went down: see Major 2); "When the war's over" (2); his name shown too soon (3); Hobb's bakery (4); "Every single name shouted back" (5); two cheeses (6);
  the road at g110 (7); the spoon stalling (8); a line straight afterwards (9, but see 14 and 15); two post services (10); buckets (11); the row of cottages (13); the watering can (14).
- **Half fixed:** Mrs Reddaway's colour (12): "They say that the colour's come back now. I can't see it yet." is true and moving at g51, but never resolved.
- **Left, and fine:** the echoes in other towns (15).

## The note and lift: does it make sense?
- **It works.** Sunmarch and Frostmoor with no dock, there and back: the gull, Ami in person, home, the storm, Perrin sent home, back to the town he came from, and then the lift and its quest are gone. From Sunmarch I also sailed back early: she kept offering the lift, as she should. Emberglen with a dock: there and back on the usual boat.
- **He is never asked home without a way to get there.** The note turns the lift on in the same moment, or needs a dock. An unused note from Emberglen still worked at g54, at g61 in Sunmarch, and at g64 in Frostmoor.
- **It is easy to ignore.** "WHEN YOU CAN", "There's no hurry", "Do them in any order, whenever you like", and the main story stays at the top of the Quests page.
- **Nan's mood is right.** Dry, warm, and she hides worry in washing. Nothing hints at the page Lee found, whether or not he told her.
- **Ami's whereabouts:** standing in the desert or the snow with no sea is odd, but the dock already lands there, and seeing her in person is clearer than a sparkle.

## Balance, humour and feeling
- **Perrin:** still the best. Neither choice wins, somebody disagrees either way, and the yellow door comes on both. The second bottle finishes "sent" properly.
- **Escape:** the choice is fair on paper (pasty and salve, or pasty and ginger brew later), but only once Major 3 is fixed.
- **Larder:** still leans to the job, but "firm" now says what it means, and "I don't like that as much as I thought I would" is honest.
- **Spoon:** the third way is best and earned: it shows only after hearing both reasons. One side alone keeps it hidden.
- **Best new lines:** "MICE DON'T SAY SORRY"; "It's also now soup"; "He left the hook empty, and read it out every night till it was full."; "The first one had shrunk."

## Rules
- No existing line reworded or removed: every line of text, goal and script compared with `origin/mac/godlee`.
- About 44 narrator lines (limit 60). No new line for the family, Lee or Captain Ami; hers are the two she already had. Nan's four notes are new words in her hand, read by the narrator. If "no new lines for the family" covers Nan, Mathew should know.
- No hint about Umbrax and Nan, Skye, Kade or Pip. British English throughout.
- The committed test's "quiet" and "nudge" parts pass: nothing starts for the eight forbidden cases, never two at once, never the same note twice.

## What I played
Faked Xbox pad, 1280x720. Perrin: stay, sent, asked then stay, met then gone, never went down. Escape: covered and owned, each to g110. Larder: job and firm, each at g62 and g110. Spoon: drawer, meeting and board at g62, board at g110.
The way home and the walk to the cove were real walks. For most talks the script set the stage and stood Lee beside the person.

## Not checked
- The story played through from stage to stage, saving part-way, a real controller, a TV at 1920x1080, sound and voices.
- How long each one lasts. A broken Clanghammer or Puddlebrook with a note already waiting. The rest of the committed test.

## Three things that would make it better
1. At g110, let Mrs Reddaway see one colour: "There's a red gate in my dream again. I can see it, Lee. It's RED."
2. After "firm", put Joss and Elsie by Mrs Crumb's bakery with a line each, so both larder choices end with a face.
3. On the "stay" route, let Perrin and Mrs Reddaway stand together once at g110, him in the second jumper. It is the ending both of them earned.
