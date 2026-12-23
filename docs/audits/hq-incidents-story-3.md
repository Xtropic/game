# Lighthouse incidents: story audit 5 (commit 64942199; aud5 = with challenges, aud6 = gentle)

| Part | Challenge (aud5) | Gentle (aud6) |
|---|---|---|
| 1. Perrin and the grey patrol | **PASS** (Minors) | **PASS** |
| 2. The kennel escape, herded | **PASS** (Minors) | **PASS** |
| 3. The larder thief, worked out | **FAIL** (1 Major) | **PASS** |
| 4. The spoon, before the council splits | **PASS** (Minors) | **PASS** |
| 5. Nan's note and Ami's lift | **PASS** | same code; not played in aud6 |

No Blockers. One Major. All four of last audit's Majors are fixed.

## Major
1. **Larder: the boy who works it out for himself is shown that he's wrong.** (`hqincidents.py`, `larder`: `joss` and `elsie` are `here(found)`; with the challenge `found` is `quest.inc-larder.3`, set only by answering Miss Pettifer.)
   Played: the third clue is a blanket "full of wet sand", in the cellar. The cellar's own door opens on the beach. I read the blanket, walked straight out, and the cove was empty: no people, no clue, no line.
   So the best deduction is met with false evidence. He will rule out the cove, and may pick "On a ship, far away by now". When Miss Pettifer then says "They're in the cove. Go and see", they appear on sand he has just searched.
   It is the likeliest route, not a rare one, and it breaks "the clues must really point to the right one, fairly" and "thinking must pay off".
   Fix, best: let Joss and Elsie be there once all three clues are found (`quest.inc-larder.2`), and set `.3` when Lee meets them. Finding them himself is then a right answer; Miss Pettifer's questions stay for a boy who goes back up.
   Fix, smallest: a sparkle in the cove from clue 3 until `found`: "Small footprints, a big pair beside them, and a bucket. They go behind the rocks and stop. Somebody doesn't want to be found." Add to the toast "Tell Miss Pettifer."

## Minors, most important first
**Larder**
2. **One hint gives the whole answer away.** To "One very hungry sailor", Miss Pettifer says "He'd have to be two sailors, and one of them would have to be about six." The right answer on the same menu is "Somebody grown up, with a small child".
   Fix: "He'd have to have four feet, and two of them don't match. Look at those footprints again."
3. **The first question is too easy.** Clue 1 alone gives it ("One is big. The other is very small"), and the right label is the only one that repeats a clue. The other two clues aren't needed. The second question (where?) is the real thinking.
   Fix: change one wrong answer to something that fits two clues: "Two of the critters, a big one and a small one", answered "And which of them can write SORRY? Look in that tin again."
   (Miss Pettifer has already said "It isn't the critters, they'd have left the rind", so a boy who listened has the edge.)

**Patrol**
4. **After the seal, Perrin is hiding in plain sight.** The tired trooper goes to (13,11), two tiles from Perrin, facing him. Perrin stands in front of the log, not behind it. He says "He's not looking at the sand any more", and the picture says he is.
   Fix: turn that trooper to face the water, or send him further along the shore.
5. **Coming back after slipping away looks wrong until Lee takes a step.** He stands at the tunnel mouth, in a lantern's light, beside a trooper, in daylight, and nothing happens. Then "Lee creeps back round the edge of the cove, in the dark" and he is at the rocks.
   Fix: play that as he comes through the door.
6. **Perrin jokes a little soon.** A minute after "I can't. I've been trying all day" he says "before he runs out of seals". Fix: "Now, quick, to the log. Please." Keep "I've never liked a crab so much": by then he has earned it.
7. **Sending him home: nobody says why he needs the tunnel.** He has just been promised a boat, and stands on a beach. Fix, in Perrin's line for that plan: "They've come back for me. They're between us and the tunnel, and your friend's boat is round by the jetty."
8. **Nobody mentions the patrol afterwards.** Fix: with the challenge, `perrin-new` could add "I keep listening for the jetty. It hasn't creaked once."

**Escape**
9. The toast reads "A flower pot, running has run out of puff. Now!" (seen on screen; both versions). Fix: name it "The running flower pot".
10. "I've got a helper who checks the door nine times. I timed her" is still said a minute after it happened (left over from audit 4, 13).
11. The clues and the bag match one to one (by the fire: brick; eating flowers: flowers), so most boys will get five out of five. That's fine for 8, light for 12. The wrong answers are the funniest lines here, and the "first time, every one!" boy never sees them: see improvement 2.

**Spoon**
12. Gilda says "You could ask her what she's waiting for", but the new question is "What happens when you've counted them?" Fix Gilda's line: "She does that every night, once she's counted. I've never liked to ask her why."
13. The right question isn't on the menu until Lee has heard the witness, so when it appears it is plainly the one to pick. The thinking is in whom to talk to, not what to ask. Acceptable: guessing earlier costs a sign.

**Rule to note**
14. **Challenge narrator lines: 7, plus 25 read under a critter's name** ("The sootwing: It hugs the brick..."). They are narration with a name on. Counted that way it is 32, against a limit of 30. The incidents have 41 of their 60, so the total is 73 of 90. Mathew's call, or drop two.

## The four Majors from audit 4, played again in aud5
- **Asked, then told off:** fixed. After asking her, then the patrol: "You did ask me. I'll give you that." then "I'm not cross with you, Lee. I'm just not ready."
- **Met, but forgotten:** fixed, also when Lee leaves him hiding half way through the patrol. "I'd have liked to say goodbye." / "I wish I'd been quicker." at g104 and g110; daylight is back, and the chalk is there.
- **Minnow's confession lost:** fixed. Covered, next seen at g110: "I told her. It was me, not you..." and the brew come first, the lamp line on the next talk, and the sign changes only after it.
- **Ami doesn't know she promised:** fixed. Talked to her on the jetty: "Where to, mate?", with "Sail to Sunmarch" and "Not now". "Not now" can be asked again; sailing back with the errand unfinished keeps the lift.
- Also good now: the gate that is "as red as anything", the knitted blankets, "Nobody ever asked me what I wanted, before."

## Judging each test
- **Patrol: thinking pays, and it fits.** The trooper who longs for a seal, and "If you hear one creak of that jetty, we all run", are fair clues to a boy who listens. Wrong sounds help without telling: "What does he WANT to hear?", "That was a plop, Corporal. Boats creak."
  Being seen costs a few steps and never touches Perrin. The troopers are bored and human, not wicked, which suits Hobday's "When I was a boy I did what I was told as well". The fun stays with them, apart from Minor 6.
- **Escape:** funny whichever way he goes. "It eats the lid." "Lee says sorry to a beetle." "It looks inside for the tide. No tide." A wrong try costs one line. Meeting a critter before getting the bag is handled.
- **Larder:** hints name the clue to look at, and the clues can be read again. Blaming Snooze is the best part: "She's sharpening a pencil", the stores shut, and then "Don't ask who's awake, Lee. Ask who's hungry." She always stands in the same place, so he can always put it right.
- **Spoon:** getting it wrong is as good as getting it right, and mending it has its own small logic (hers went up first). "I put forty chairs away again. He held the door open for me" is the best new line in the set. "Together" stayed hidden until both reasons were heard.

## Gentle versions
Each played once from its start to a choice (Perrin stays; Minnow owns up; Joss is sent to find work; the board). Whole, clear, and no bag, patrol, signs, Gilda, Mr Peck or questions from Miss Pettifer, in play or on the Quests page.
"The trail goes down to the cove" replaces the guess, so Major 1 doesn't arise.

## Rules
- Compared with `origin/mac/godlee`: no existing line, toast or choice reworded or removed, in either build.
- No new line for Lee or Captain Ami. Nan's four written notes are as before. British English. No hint about Umbrax and Nan, Skye, Kade or Pip.
- No timer, dead end or lost progress found. No page errors.

## Not checked
- For most talks the script set the stage and stood Lee beside the person. The walks in the light, rocks to log, cellar to beach, and the flower pot chase were real; the last stretch from the log to the tunnel began beside the log. For the first run of the flower pot chase I set the other four critters as home.
- How long each takes for a boy (the machine was too slow and busy to time); saving and loading in the middle; a real pad; a TV at 1920x1080; sound and voices.
- In aud5: "firm", the drawer and meeting endings and the chalk line sign were read, not played. Only the larder note, from Sunmarch, was played. In aud6 the flower pot was set as caught. Whole-game questions are outside this audit.

## Three things that would make it better
1. Major 1's better fix: let Lee find Joss and Elsie by himself, and have Miss Pettifer say "You worked it out without me? I'd made a list and everything."
2. After "Five out of five", let Lee try the bag on the five in the kennel, just for fun, so careful boys see the wrong answers too.
3. If Perrin stays, let him mention the patrol once, much later: "One of those three liked seals. I hope he got to see one."
