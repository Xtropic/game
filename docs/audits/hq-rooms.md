# The lighthouse headquarters: final report

24 December 2026. Branch `claude/happy-allen-6mr7nh`. Audited and tested at `2595a042`; this report is the only thing after it.

## Verdict

| Part | Verdict | What the last fresh auditors said |
|---|---|---|
| The rooms, the cellar and the cove | **PASS** | Passed again in place audit 6 |
| The ten brass gulls | **PASS** | Passed in place audits 4 and 6 |
| Nan's note and Captain Ami's lift | **PASS** | Passed with no dock from Sunmarch, Frostmoor and Emberglen, there and back |
| Gentle versions of all four incidents | **PASS** | All four pass the last place audit (7). The last story audit (7) passed the larder and the spoon, and failed Perrin and the escape only because two people had unsuitable pictures. Those pictures are changed, and place audit 7 saw the new ones |
| Challenge 1: Perrin and the grey patrol | **PASS** | Place audit 8, after two fixes. Story audit 7 passed the patrol itself |
| Challenge 2: the kennel escape, herded | **PASS** | Place audit 7, on the new pictures |
| Challenge 3: the larder thief, worked out | **PASS** | Story audit 7 and place audit 7 |
| Challenge 4: the spoon, before the council splits | **PASS** | Place audit 8, after one new picture. Story audit 7 passed it |

**Switch off in `ALL`:** none. All four challenges stay on.

Every auditor was new to the work and built none of it. Their reports are beside this one: `hq-rooms-step-1.md`, `hq-rooms-step-2.md`, `hq-incidents-story-1.md` to `-5.md` and `hq-incidents-place-1.md` to `-6.md`.

## To make a challenge gentle again

Take its name out of `ALL` on the last line of `tools/godlee/hqchallenges.py`, then run `python3 tools/godlee/part1.py`. No picture needs drawing again. It was done and played, both for Perrin alone and for all four at once. A game saved half way through a challenge opens in the gentle version and carries on.

`d8dd1657`, the first fallback, did **not** fully pass and shouldn't be used. The gentle versions are the same commit as the challenges, with `ALL` emptied.

## What was built, and how to reach it

- **Five rooms**, each through its painted door: Nan's cottage as soon as the lighthouse is Lee's; the workshop, kennel, council hall and glasshouse once each is built, and fuller with each level. Lee's friends are found at home in them.
- **The cellar and the cove:** the trapdoor in the lamp room floor, down the ladder, and through the tunnel to the beach and its jetty.
- **Ten brass gulls** hidden round all of it. The rail in the cellar counts them. The prize is 100 coin and a charm, once.
- **Four incidents**, one at a time, starting on the path up from the dock at stages g36 to g69 (Perrin from g37). At most one a stage, but two can happen at g60, when the story brings Lee home. All but Perrin's can also start at g110. They never start during a main scene, an envoy's visit, visiting day, the raid, or while the lamp is out.
- **The note:** at g51, g52, g62 and g64, a gull brings a note from Nan if something is waiting at home. With no dock, Captain Ami comes to fetch him, waits at the jetty, and takes him back to the town he left.

| Incident | The choice | The challenge |
|---|---|---|
| Somebody in the cove | Bring Perrin up to the lighthouse, or send him home | Get him past three lanterns, using sounds the troopers give away |
| The great kennel escape | Say it was you, or let Minnow own up | Work out which thing in the bag each of the five wants |
| The larder thief | A job, or a fair warning | Three clues, then say who and where. Blaming Snooze shuts the stores until Lee says sorry |
| A spoon | Snooze, the Mayor, or an answer that has to be earned | Calm people down and find out what two of them have seen |

## Tests

- 656 unit tests pass, and 17 are skipped.
- `tests/e2e/hqincidents.mjs` plays every ending of all four with a faked Xbox pad, wrong answers as well as right, and passes in all its parts. `hqrooms.mjs` does the same for the rooms, the cove and the gulls.
- GitHub: all 14 test groups passed on `2595a042`, with the incidents, the rooms, the council, the raid and visiting day among them.

## Left out, or worth knowing

- **Not tried by anybody:** a real Xbox pad, a television, the sound by ear, or the whole story played from the beginning. Stages were set by script.
- **Length:** with a script pressing the buttons, each challenge takes about two to four minutes. A slow reader may go over four on the patrol and the escape.
- Perrin stands in front of the rock and the log, not behind them.
- Perrin, Joss, Marnie and Mrs Reddaway are drawn from figures some recruits also use, in other clothes and hats.
- The gulls are sparkles, not hidden pictures.
- Small faults the last auditor saw and I left alone, rather than change audited code: Perrin passes over Charlee for a moment on one way into the tunnel, Mr Peck looks young for his lines, Mrs Reddaway's ankles are purple, and Marnie gives Lee the bag again if he talks to her twice.
- One auditor saw a broken frame once, just after loading in the cove, and couldn't make it happen again. It's worth one look on the real Xbox.
- Three test photographs I made are in a folder called `/a` on this cloud machine, which I wasn't allowed to delete. They aren't in the repository.

## Spoken lines

**Frozen at `4bbda19b`, 23:57 on 23 December.** Nothing has been added or reworded since.

| Who | New lines | Changed | To record |
|---|---|---|---|
| Narrator | 74 (48 of them in the incidents and the note) | 0 | 17 |
| Lee and his family | 0 | 0 | 0 |
| Captain Ami | 0 (she only says lines she already had) | 0 | 0 |
| Everybody else (read, never recorded) | 230 | 0 | 0 |

Existing lines removed or reworded: 0.

### To record: 17 narrator lines

The game records narrator lines only when they are inside a story script. All the others are read on the screen.

1. The wind gets up out of nowhere. For ten minutes the sea tries to climb the headland. Then it stops, as if somebody has shut a door.
2. Charlee runs to the tower and whines at the lamp room floor. There's something down there, in the cove.
3. Lee shakes his head. Charlee shakes everything.
4. There's a boy by the rocks, wet through, in an Armada jersey, holding on to his bag with both arms. The colour has gone out of him, right to the ends of his fingers.
5. Lee holds out a hand. It takes a long time. Then a cold grey one takes hold of it.
6. A boat bumps on the sand. Three lanterns come ashore. Grey coats.
7. Lee fetches bread, cheese and his own spare coat. It's too small. Perrin puts it on anyway, and does up every button.
8. The kennel door is wide open. The kennel door is never open.
9. There's something small and round out on the grass, wearing a flower pot. It thinks that nobody can see it.
10. She gives Lee the other half of the sandwich. It's cheese. It's a very good sandwich.
11. Nobody says anything. The sandwich gets smaller. Then it stops.
12. Minnow goes very pink. She's holding half a sandwich. She looks at Lee.
13. Somebody is arguing with a cheese. No. Somebody is arguing ABOUT a cheese.
14. A man gets up fast, and stands in front of a little girl. She has jam all round her mouth.
15. Joss writes it all down, even the crusts. Lee makes sure that they both get a hot supper, and Mrs Crumb's bakery in Puddlebrook could use a carter.
16. There's a row going on up on the headland. It seems to be about a spoon.
17. By teatime there's a board outside, with a hook for everybody. At sundown the Mayor reads it out, and each time somebody shouts "Here!", Snooze hangs up a name.

### The rooms, the cellar and the cove

- **Narrator:** A note on the armchair, in Nan's writing: GONE TO SEE ABOUT SOMETHING. KETTLE'S ON. I HAVE COUNTED THE BISCUITS.
- **Narrator:** Nan's kettle. It hasn't been off the boil since the day she moved in. Nobody is allowed to ask how.
- **Narrator:** Lee's bench. Everything on it is almost finished. Some of it has been almost finished for weeks.
- **Narrator:** Every bed has a name chalked over it. One just says BISCUIT THIEF. Charlee looks the other way.
- **Narrator:** Somebody has carved NO ELBOWS into the long table. Somebody else has carved an elbow.
- **Narrator:** It's warm in here, and it smells of mint. The glass lets the sunlight in, and stops the warm air blowing away.
- **Master Lhamo:** "Tilly and I have been having the same argument about milk for years. We're both enjoying it very much."
- **Fizz:** "I've given all your spanners names, so they don't get lost. That one's Susan."
- **Stoker Tock:** "Nothing to shovel in here, so I've been sweeping. It's like shovelling, only politer."
- **Narrator:** It fetches Lee a slipper. It's the wrong slipper, and it isn't Lee's, but it's very proud.
- **Narrator:** It looks at Lee's pocket. It looks at Lee. It looks at the pocket again. It knows.
- **Mo:** "Shh! Zoom's asleep in somebody's slipper. If you see anyone hopping, you don't know anything."
- **Keeper Wren:** "They all like to sleep facing the door. They want to be the first to see who's come home."
- **Mrs Crumb:** "Sit down, love, before it goes cold. Then sit down again. There's pudding."
- **Big Bertram:** "I carried this table in all by MYSELF! Then they said it was the wrong way round. So I carried it out, and I carried it in again!"
- **Gardener Roya:** "Don't pull that one up! It isn't a weed. It's a carrot with big ideas."
- **Old Mother Hesketh:** "The bees do the flowers, and I do the toast. We all know our jobs."
- **Narrator:** The old keeper's way down to the beach. The ladder goes all the way down inside the wall, and yes, it's as long as you'd think.
- **Narrator:** Barrels, a very big knot, and a hundred years of dust. Somebody has left a lamp burning, so that nobody trips over the dust.
- **Narrator:** A rock pool. The tide comes in and fills it twice a day, like a bath that runs itself.
- **Narrator:** A little blue rowing boat. In faded white paint, along the side: PROPERTY OF THE KEEPER. HANDS OFF. THIS MEANS YOU, GULLS.
- **Old Saran:** "No ice to cut through, and the fish come right up to say hello. It's almost cheating."
- **Hekla:** "I've found four shells, a boot, and another boot. They're both left ones. I'm looking for somebody very unusual."

### The ten brass gulls

- **Narrator:** Behind the rock there's a little brass gull. Scratched under its feet: GULL ONE. IT IS RAINING.
- **Narrator:** There's a little brass gull holding up the end of Nan's bookcase. Scratched under it: GULL TWO. STILL RAINING.
- **Narrator:** A little brass gull, under the end of the bed. Scratched under it: GULL THREE. POLISHED THE LAMP. RAINING.
- **Narrator:** The builders dug up a little brass gull, and used it to stop a barrel rolling. GULL FOUR. TAUGHT A REAL GULL TO SIT.
- **Narrator:** Something in the straw. A little brass gull, slightly chewed. GULL FIVE. THE REAL GULL HAS TAUGHT ME TO SIT.
- **Narrator:** Somebody's been using a little brass gull as a doorstop. GULL SIX. HAVE EATEN ALL THE BISCUITS. RAINING.
- **Narrator:** A little brass gull, up to its neck in a watering can. GULL SEVEN. TRIED TO GROW A TOMATO. IT DROWNED.
- **Narrator:** A little brass gull on the cellar floor. It must have fallen off its peg. GULL EIGHT. HID THE REST, FOR SOMETHING TO DO.
- **Narrator:** A little brass gull, wedged behind the rock. GULL NINE. IS THAT THE SUN? NO. IT WAS A MAN IN A YELLOW HAT.
- **Narrator:** Right at the end of the jetty, a little brass gull looks out to sea. GULL TEN. IT CAN'T RAIN FOR EVER.
- **Narrator:** Ten brass gulls in a row, all shining. One of them looks a bit smug.
- **Narrator:** Lee sets the last gull on its peg. Click. Behind the rail, a little door swings open.
- **Narrator:** Inside there's a purse, one more gull, no bigger than a thumb, and one more note. TOLD YOU IT WOULD STOP.
- **Narrator:** A brass rail with ten little pegs. Scratched into the stone above it: TEN GULLS. HID THEM ALL MYSELF. IT WAS RAINING AND I WAS BORED.

### Perrin and the patrol

- **Narrator:** The wind gets up out of nowhere. For ten minutes the sea tries to climb the headland. Then it stops, as if somebody has shut a door.
- **Narrator:** Charlee runs to the tower and whines at the lamp room floor. There's something down there, in the cove.
- **A corporal:** "You again? Back over there, sonny, where I can't trip over you."
- **A corporal:** "Halt! ...Oh. It's a boy and a dog. Have you seen another boy? Grey jersey, looks sorry for himself?"
- **Narrator:** Lee shakes his head. Charlee shakes everything.
- **A corporal:** "Well, keep out of the light. We're searching. It's very official."
- **Perrin:** "He's gone down to the water! Now, quick, to the log. Please."
- **A tired trooper:** "I hate this beach. The only good thing about it is the seals. Did you hear a splash? I'd love it to be a seal."
- **A corporal:** "Never mind seals. Eyes on the sand."
- **A tired trooper:** "Something knocked."
- **A corporal:** "It's a cliff. They do that. Eyes on the sand."
- **Perrin:** "He never even turned round. What does he WANT to hear?"
- **A tired trooper:** "A SEAL!"
- **Perrin:** "It worked! He's not looking at the sand any more. We can get to the log."
- **A corporal:** "What was THAT?"
- **A tired trooper:** "Wolf. I'm staying right here, Corporal, in the light, with you."
- **Perrin:** "Now he's holding the lantern even tighter."
- **Perrin:** "I won't move. I'm good at not moving."
- **Perrin:** "There's nobody by the tunnel. Now!"
- **A tall trooper:** "That fishing net keeps rattling, Corporal. That's four times I've been to look at it."
- **A corporal:** "Then stop looking at it. Think! The boy's got no food and no boat. What's he going to want?"
- **A tall trooper:** "A sandwich?"
- **A corporal:** "A BOAT. If you hear one creak of that jetty, we all run."
- **A tall trooper:** "There goes that net again."
- **A corporal:** "Leave it."
- **Perrin:** "They've stopped listening to the net. What are they waiting for?"
- **A corporal:** "Was that a boat?"
- **A tall trooper:** "That was a plop, Corporal. Boats creak."
- **Perrin:** "Nearly! They both looked up."
- **A corporal:** "The jetty! He's after a boat! RUN!"
- **Perrin:** "They've all gone. The tunnel's dark. Come on!"
- **A boy in a grey jersey:** "I'm still here. I didn't know where else to be."
- **Narrator:** There's a boy by the rocks, wet through, in an Armada jersey, holding on to his bag with both arms. The colour has gone out of him, right to the ends of his fingers.
- **A boy in a grey jersey:** "Please don't shout. I'm not with them. I was, until the storm."
- **A boy in a grey jersey:** "They were taking the fishing boats from a village. All of them, and it was all they had. I was meant to hold the rope. I let go of it."
- **A boy in a grey jersey:** "Then the storm came. I don't know if I fell in or jumped."
- **A boy in a grey jersey:** "I've been trying to think what colour our front door is, at home. I can't. I've tried and tried."
- **Narrator:** Lee holds out a hand. It takes a long time. Then a cold grey one takes hold of it.
- **A boy in a grey jersey:** "They'll be angry that I'm gone. I don't think they'll know my name, though. Nobody ever asked it."
- **Perrin:** "It's Perrin."
- **Narrator:** A boat bumps on the sand. Three lanterns come ashore. Grey coats.
- **Perrin:** "They've come back for me."
- **Perrin:** "They're between us and the tunnel. And your friend's boat is right round on the far side of the headland."
- **Narrator:** Lee fetches bread, cheese and his own spare coat. It's too small. Perrin puts it on anyway, and does up every button.
- **A boy in a grey jersey:** "Home? You'd let me go home? Nobody ever asked me what I wanted, before."
- **Perrin:** "My name's Perrin. In case anybody comes looking."
- **A boy in a grey jersey:** "I'll wait. I'm good at waiting."
- **Perrin:** "We're through. I've never liked a crab so much."
- **Hobday:** "That lad was up all night when the lamp went out, carrying blankets. Nobody asked him to."
- **Hobday:** "You did right by him, I think. I still look down at that beach whenever it's stormy."
- **Hobday:** "That lad went home on a fishing boat. I'd have liked to say goodbye."
- **Hobday:** "Somebody was down in that cove, after the storm. I saw the writing. I wish I'd gone and looked."
- **Hobday:** "I go down there after every storm now, with a lamp. Just in case."
- **Hobday:** "He's teaching me to peel a potato in one go. I've peeled potatoes all my life. I thought I knew how."
- **Hobday:** "Captain Ami brought your spare coat back, washed and mended. That's a good home he's got."
- **Hobday:** "I'd have done the same. Mind you, I don't have to sleep under the same roof as him, and Mrs Reddaway does."
- **Hobday:** "You were fair to him, and he's got a coat. But he was shaking, Lee. I'd have kept him."
- **Hobday:** "One of theirs? He's a boy, and he's cold. When I was a boy I did what I was told as well. It took me years to stop."
- **Hobday:** "Mind you, I'm not the one they took a street from. Ask Mrs Reddaway."
- **Hobday:** "Did you see that storm? I've lost my umbrella. If you see an umbrella going past, it's mine."
- **Mrs Reddaway:** "I knitted that boy a second jumper. Don't look at me like that. The first one had shrunk."
- **Mrs Reddaway:** "I've been thinking about that boy. If he ever comes back, tell him that I've got wool."
- **Mrs Reddaway:** "He went before I'd made up my mind about him. I wish I'd been quicker."
- **Mrs Reddaway:** "I thought I heard somebody crying, the night of that storm. I told myself it was the wind."
- **Mrs Reddaway:** "I've knitted some blankets for that cove. Somebody might need them, one night. Anybody might."
- **Mrs Reddaway:** "I went home to look, last week. The gate's red, Lee. It's as red as anything."
- **Mrs Reddaway:** "I still can't look at that grey jersey. So I've knitted him a new one. That's all it is. It's not a present."
- **Mrs Reddaway:** "He had a bundle of letters to his sister inside that jersey. Captain Ami saw them. They never let him post one. I didn't know that."
- **Mrs Reddaway:** "You did ask me. I'll give you that."
- **Mrs Reddaway:** "You didn't ask us, did you?"
- **Mrs Reddaway:** "I'm sleeping up in the lamp room tonight. I'm not cross with you, Lee. I'm just not ready."
- **Mrs Reddaway:** "Thank you. I'll sleep tonight. I wouldn't have wished him any harm. I just couldn't have passed him the salt."
- **Mrs Reddaway:** "I had a red gate, and a street full of flowers. Then a grey ship came. They say that the colour's come back now. I can't see it yet. I only see it grey."
- **Mrs Reddaway:** "Maybe he's sorry. I hope he is. But I came here to feel safe, and I'd hear him through the wall."
- **Mrs Reddaway:** "That wind took all my washing. Every sock. The gulls look very smart."
- **Perrin:** "The war's over, so I'm going home to visit. I'm going to knock on our front door, and stand back, and look at it."
- **Perrin:** "One of those three troopers liked seals. I hope he got to see one."
- **Perrin:** "It's YELLOW! Our front door. I was drying a plate and there it was. I painted it quickly, before it could go away. Look, over there on the wall."
- **Perrin:** "My knees are still wobbling. But we did it, didn't we? Right under their noses."
- **Perrin:** "I've dried all the plates. Is there anything else? I'd like there to be something else."
- **Narrator:** A letter in a bottle. HOME SAFE. THE DOOR IS YELLOW. I STOOD AND LOOKED AT IT FOR SO LONG THAT MY SISTER THOUGHT I WAS SELLING SOMETHING. THANK YOU FOR THE COAT. PERRIN.
- **Narrator:** He's put a little painting in with it. Lee knows just where to hang that.
- **Narrator:** I'M COMING TO VISIT, NOW THAT IT'S ALL OVER. MY SISTER IS COMING TOO. SHE SAYS THAT SHE WANTS TO SEE THE LAMP. PERRIN.
- **Narrator:** Chalked on the rock, above the tide line: A FISHING BOAT IS TAKING ME HOME. THANK YOU FOR LEAVING THE LAMP ON.
- **Perrin:** "Made it. Get down! There are two more of them, by the tunnel."
- **A tired trooper:** "It was a crab, Corporal."
- **A corporal:** "Back to the ship. Nobody mentions the crab."
- **Perrin:** "It's warm. I'd forgotten that it could be."
- **Narrator:** The beach is empty again. There's one grey glove on the sand.

### The kennel escape

- **Narrator:** The kennel door is wide open. The kennel door is never open.
- **Narrator:** There's something small and round out on the grass, wearing a flower pot. It thinks that nobody can see it.
- **The newt in the pot:** It pats the brick. It offers the brick its pot. The brick doesn't want it.
- **The newt in the pot:** It lifts the pot, looks into the box, says something short in newt, and puts the pot down again.
- **The newt in the pot:** It gets a drip on its nose, and shuts the pot like a door.
- **The newt in the pot:** It plants one, in the hole on top. Now it's a flower pot with a flower in it.
- **The newt in the pot:** Out of the old one, into the new one. There's room to turn round! It sits down inside it, and waits to be carried home.
- **The sootwing:** It hugs the brick. It hugs the sock. It walks home behind them with its eyes shut, bumping into things.
- **The sootwing:** It gets into the box, finds that there's no fire in there, and gets out again, very slowly, so that Lee knows it's cross.
- **The sootwing:** It looks at the bucket. It looks at Lee. It moves the bucket away from the fire with one foot.
- **The sootwing:** It sneezes. Now they're black flowers.
- **The sootwing:** It wears the pot as a hat, and goes back to looking at the fire.
- **The coal beetle:** It rolls the brick into a corner and sits as far away from it as it can. Too bright, too hot, too socky.
- **The coal beetle:** In it goes, cobwebs and all. The lid shuts by itself. From inside comes a small, happy hum.
- **The coal beetle:** Its cobwebs get wet. It looks at Lee for a long time. Lee says sorry to a beetle.
- **The coal beetle:** It holds them upside down, by the petals, to be polite.
- **The coal beetle:** It knocks on the pot. It doesn't get in. There's a hole in the top, and light might come through it.
- **The tide newt:** Tsssss. It leaves one wet footprint on the brick, and watches it dry up. It looks worried.
- **The tide newt:** It looks inside for the tide. No tide.
- **The tide newt:** SPLOSH. It gets in, holds on to the rim with both hands, and nods at Lee. Row!
- **The tide newt:** It puts them in the rowing boat, very neatly, and goes on waiting.
- **The tide newt:** It fills the pot with sand, turns it over, and takes it off. A castle! But it isn't going anywhere.
- **The loftbuck:** It eats the sock. It leaves the brick.
- **The loftbuck:** It eats the lid.
- **The loftbuck:** It tastes one drop, pulls a terrible face, and has six daisies to take the taste away.
- **The loftbuck:** It follows the bunch all the way home, one bite at a time. By the kennel door there are only stalks. It eats the stalks.
- **The loftbuck:** It looks in the pot. There's nothing growing in there. What sort of person brings an empty pot?
- **Marnie Fudge:** "YOU? With your own hands? Well, well. Then you'll muck out the kennel today, and every Saturday, like anybody else would."
- **Minnow:** "You didn't have to do that. Nobody's ever done that."
- **Narrator:** She gives Lee the other half of the sandwich. It's cheese. It's a very good sandwich.
- **Narrator:** Nobody says anything. The sandwich gets smaller. Then it stops.
- **Minnow:** "It was me. I went to make a sandwich. I forgot the door, and then I was too frightened to say."
- **Marnie Fudge:** "Thank you. That's a harder thing to catch than a newt. You're still mucking out."
- **Minnow:** "I know."
- **Marnie Fudge:** "And you, Lee. That was well herded. These are for you."
- **Marnie Fudge:** "That newt can't reach the latch. I've seen it try. Have another go."
- **Marnie Fudge:** "Five out of five, and first time, every one! You LOOKED. Most people only chase."
- **Marnie Fudge:** "All five, and the flower pot! Right. Now then. Which of you left my door open?"
- **Narrator:** Minnow goes very pink. She's holding half a sandwich. She looks at Lee.
- **Marnie Fudge:** "They're OUT! Five of my lodgers! They're not lost, they're only being silly. There's nowhere for them to go but here."
- **Marnie Fudge:** "You've caught one already? Good lad! It won't go indoors, though. See if you can work out why."
- **Marnie Fudge:** "Two on the headland. The rest like it warm, or dark, or wet, so try Nan's fire, the cellar and the cove."
- **Marnie Fudge:** "Take my bag: a warm brick, a dark box, a bucket of sea water, a bunch of flowers and a spare pot. There's one thing in there for each of them."
- **Marnie Fudge:** "Watch what they're doing before you choose. A critter always tells you what it wants. It just doesn't do it out loud."
- **Narrator:** Got it! Under the flower pot there's a mossy newt. It looks at Lee, looks at the pot, and pulls the pot back down.
- **Narrator:** The newt is sitting very still. Every so often it tries to turn round inside its pot, and can't.
- **Narrator:** A sootwing has moved in on Nan's rug, as near to the fire as it can get. It's a chimney bird. It must think that this is a hotel.
- **Narrator:** Two round eyes in the dark. It's a coal beetle, covered in cobwebs, and extremely proud of every one.
- **Narrator:** A tide newt is sitting by the rowing boat, waiting for somebody to row it. By the look of it, it has been waiting for some time.
- **Narrator:** The loftbuck has eaten half the flower bed. It looks Lee in the eye, and eats one more.
- **Minnow:** "Um. I think Marnie wants to ask us something."
- **Minnow:** "I don't know who left it open. It could have been anybody. Anybody who likes sandwiches."
- **Narrator:** SHUT THIS DOOR. I MEAN ME. SIGNED, MINNOW, ASSISTANT KEEPER.
- **Narrator:** SHUT THIS DOOR. THIS MEANS LEE. The last word has been crossed out, and MINNOW is written in, very neatly.
- **Narrator:** SHUT THIS DOOR. THIS MEANS LEE.
- **Marnie Fudge:** "I've known who it was since the sandwich. I'm just waiting to be told."
- **Marnie Fudge:** "I've got a helper who checks the door nine times. I timed her. We'd have been quicker to brick it up."
- **Marnie Fudge:** "That door's been shut four times since you left. I'm counting."
- **Minnow:** "I told her. It was me, not you. I couldn't eat my sandwiches. So I've got your Saturdays now, and this is to say thank you."
- **Minnow:** "When the lamp went out, not one of them ran. I'd shut the door. I sat with my back against it all night, just in case."
- **Minnow:** "I've still got five Saturdays to go. It's fine. I like Saturdays."
- **Minnow:** "I keep thinking about it. I'm all right. I'm just thinking about it."
- **Minnow:** "I'm Assistant Keeper now! There's a badge. I made the badge."
- **Minnow:** "My legs were like jelly. But then it was over. It's much worse before than after, isn't it?"

### The larder thief

- **Narrator:** Somebody is arguing with a cheese. No. Somebody is arguing ABOUT a cheese.
- **Miss Pettifer:** "You might go and say sorry to Forewoman Snooze first. I would. She's sharpening a pencil."
- **Miss Pettifer:** "One grown-up, and one little one. So where have they got to?"
- **Miss Pettifer:** "Well? You've seen the crumbs, the biscuit tin and the blanket. So who's been at my cheese?"
- **Miss Pettifer:** "And which of them can write SORRY? Have another look in that biscuit tin."
- **Miss Pettifer:** "Forewoman Snooze, jumping in puddles? ...Oh dear. She's got ears like a bat."
- **Forewoman Snooze:** "I heard that."
- **Miss Pettifer:** "One big, one small, and one blanket between them. And whoever cut that loaf left the big half for somebody else."
- **Miss Pettifer:** "That isn't a robber, is it? That's somebody's mum. Or somebody's dad."
- **Miss Pettifer:** "So where are they now? They're not in the cellar. I've been down there with a broom."
- **Miss Pettifer:** "He'd have to have four feet, and two of them don't match. Look at those footprints again."
- **Miss Pettifer:** "Not one drip on my stairs, and I mopped them twice. What was in that blanket, Lee?"
- **Miss Pettifer:** "Wet sand! Of course. That tunnel comes out right on the beach. Go gently, Lee. You don't know how long they've been frightened."
- **Miss Pettifer:** "And who's had this morning's cheese, then? It was still warm. The space where it was, I mean. What was in that blanket?"
- **Forewoman Snooze:** "I hear that I eat cheese in the middle of the night."
- **Forewoman Snooze:** "Forty years I've counted other people's dinners, and I've never touched a crumb. All right. That was a proper sorry."
- **Forewoman Snooze:** "Don't ask who's awake, Lee. Ask who's hungry."
- **Forewoman Snooze:** "I'm allergic to cheese. It gives me hiccups. You'd have heard me in Clanghammer."
- **Miss Pettifer:** "Two of them? In the cove? Then be careful, Lee. Or be kind. I can never tell which one comes first."
- **Miss Pettifer:** "Eleven cheeses on Monday. Nine today. I'm only the assistant, but I can count to eleven."
- **Miss Pettifer:** "It isn't the critters, they'd have left the rind. Look for clues, Lee. Out here, in Nan's kitchen, and down in that cellar."
- **Joss Tarrow:** "We're still here. I said that we would be."
- **Narrator:** A man gets up fast, and stands in front of a little girl. She has jam all round her mouth.
- **Joss Tarrow:** "It was me. All of it. She doesn't know. She thinks that we're on holiday."
- **Elsie:** "We ARE on holiday. We live in a cave, and there's cheese."
- **Joss Tarrow:** "I'm Joss. I had a cart, and a milk round, all the way to Greyford. Then the grey ships shut the road. By the time that it opened again, I'd had to sell the cart."
- **Joss Tarrow:** "I was going to pay it all back. I know that's what everybody says."
- **Joss Tarrow:** "A job? A real one? With a hat?"
- **Elsie:** "Is the holiday over?"
- **Joss Tarrow:** "No, love. It's just got a lot better."
- **Joss Tarrow:** "That's fair. It's more than fair. You could have shouted."
- **Narrator:** Joss writes it all down, even the crusts. Lee makes sure that they both get a hot supper, and Mrs Crumb's bakery in Puddlebrook could use a carter.
- **Elsie:** "Bye, cave! Bye, cheese!"
- **Joss Tarrow:** "Take as long as you like. We're not going anywhere. That's rather the trouble."
- **Narrator:** SHUT, says a notice on the stores. THE QUARTERMASTER IS BUSY EATING CHEESE, APPARENTLY. ASK HER YOURSELF, IF YOU DARE.
- **Narrator:** A trail of crumbs, and two sets of footprints. One is big. The other is very small, and has jumped in every puddle.
- **Narrator:** Nan's biscuit tin. Four biscuits have gone. In their place there's a button, and a scrap of paper that says SORRY.
- **Narrator:** Somebody has slept down here. One blanket, for two, and full of wet sand. One loaf, cut in half, and only the small half has been eaten.
- **Elsie:** "I've got a bucket. It's my cheese bucket."
- **Miss Pettifer:** "You worked it out without me? I'd made a list, and everything."
- **Miss Pettifer:** "He's asked me to be godmother to a horse. I said yes. I don't know what it involves."
- **Miss Pettifer:** "A milk cart came this morning. There was no bill. The driver said to tell the boy with the dog that it's for the cave."
- **Miss Pettifer:** "He's put the cheeses in order of smell. It's the cleverest thing I've ever seen. I'm still cross."
- **Miss Pettifer:** "I've been leaving a cheese out at night, just in case. Nobody comes for it. I don't like that as much as I thought I would."
- **Miss Pettifer:** "So THAT'S how you get a job here? I filled in a form, Lee. I filled it in three times. It wanted to know my shoe size."
- **Miss Pettifer:** "Rules are rules. I did give the little one my lunch. That isn't a rule. That's a sandwich."
- **Joss Tarrow:** "I've got my milk round back, every village on the road. The first churn always comes here."
- **Joss Tarrow:** "I've paid for the biscuits as well. Nan gave me my button back. She'd sewn it on to a new coat."
- **Joss Tarrow:** "I've counted the cheeses twice. There are nine. There'll be nine tomorrow, too."
- **Elsie:** "I'm not scared of the dark. I lived in a cave. I told everybody that, when the lamp went out, and then I held their hands."
- **Elsie:** "I've got my own bed! It hasn't even got any crabs in it."
- **Elsie:** "Dad says we live here now. Is there still cheese?"
- **Narrator:** TWO CHEESES, PAID. ONE LOAF, PAID. FOUR BISCUITS, PAID. ONE JAR OF JAM. NO, TWO, I'VE ASKED HER. PAID. THANK YOU FOR THE SUPPER. J. TARROW.

### The spoon

- **Narrator:** There's a row going on up on the headland. It seems to be about a spoon.
- **Forewoman Snooze:** "I'm not saying one word about it. Not while there are SIGNS."
- **Forewoman Snooze:** "Thirty-nine, Lee. I've counted again."
- **Forewoman Snooze:** "Forty spoons. I count them every night. Last night there were thirty-nine, and I know exactly who's got the other one."
- **Forewoman Snooze:** "That's what HE said."
- **Forewoman Snooze:** "I don't want another spoon. Then I'd have forty, and it would be a lie."
- **Forewoman Snooze:** "One spoon each, Lee. If they're all back in the drawer at night, then everybody came home and had their supper."
- **Forewoman Snooze:** "The night that the ships came to Clanghammer, I had eleven left over. I sat there with the drawer open till they'd all walked in. I've counted ever since."
- **Mayor Pennyworth:** "I am not discussing it while there are SIGNS! ...I do like mine, though."
- **Mayor Pennyworth:** "I stand by my spoon!"
- **Mayor Pennyworth:** "It was a perfectly good spoon, and I needed something to bang on the table! I was calling a MEETING!"
- **Mayor Pennyworth:** "I DID shout. I ALWAYS shout."
- **Mayor Pennyworth:** "I shall give it back when she stops calling me a cutlery burglar!"
- **Mayor Pennyworth:** "Ah. Well. Nobody, as it happens."
- **Mayor Pennyworth:** "In Puddlebrook I'd bang a spoon and the whole square would come. Everybody here is so busy, and so brave. I only wanted to be some use to somebody."
- **Forewoman Snooze:** "Forty. Thank you. That's all I wanted."
- **Mayor Pennyworth:** "Quite right. A rule is a rule. I'll hold my meetings... quietly."
- **Mayor Pennyworth:** "SPLENDID! Meeting at six! Bring a chair!"
- **Forewoman Snooze:** "Thirty-nine, then. I'll just lie there and wonder. I do that anyway."
- **Mayor Pennyworth:** "You want to know who's home. And I... could READ IT OUT! Every night! LOUDLY!"
- **Forewoman Snooze:** "Every name?"
- **Mayor Pennyworth:** "EVERY name!"
- **Narrator:** By teatime there's a board outside, with a hook for everybody. At sundown the Mayor reads it out, and each time somebody shouts "Here!", Snooze hangs up a name.
- **Forewoman Snooze:** "All home."
- **Mayor Pennyworth:** "ALL HOME!"
- **Forewoman Snooze:** "Everybody's home. I heard them all say so. I'm still short of a spoon, and do you know, I don't mind."
- **Forewoman Snooze:** "Thirty-nine. I counted twice. Don't look at me like that, I'm only saying."
- **Forewoman Snooze:** "Forty, Lee. Forty! I counted them again, just because it was nice."
- **Mayor Pennyworth:** "I've been practising the names. CHARLEE is my favourite. It has such a good echo!"
- **Mayor Pennyworth:** "Two people came to my meeting! One of them was me!"
- **Mayor Pennyworth:** "I tried banging on the table with a carrot. It isn't the same. It's also now soup."
- **Forewoman Snooze:** "The night the lamp went out, he read that list in the pitch dark. One of ours didn't answer. He left the hook empty, and read it out every night till it was full."
- **Forewoman Snooze:** "I carved a new fortieth spoon out of a chair leg. It isn't the same. But it's been a comfort."
- **Forewoman Snooze:** "He never touched the spoons again. I left one out for him once. He didn't notice. I was a bit sorry."
- **Mayor Pennyworth:** "I've written a great many speeches. That list is the best one, you know. It's only names."
- **Mayor Pennyworth:** "Somebody came to my last meeting! Mr Pottle! He was lost, but he stayed!"
- **Mayor Pennyworth:** "When the lamp went out I banged two saucepan lids together. They ALL came to that one."
- **Gilda, who does the drying-up:** "FORTY SPOONS! Oh, hello, Lee. Which side are you on?"
- **Gilda, who does the drying-up:** "HA! Hear that, Peck?"
- **Gilda, who does the drying-up:** "Hm. Well. I did put mine up first."
- **Gilda, who does the drying-up:** "All right. It was only a pillowcase."
- **Gilda, who does the drying-up:** "I went back for my apron last night. She was just standing there, with the drawer open. But she wasn't looking at the spoons, Lee. She was looking at the DOOR."
- **Gilda, who does the drying-up:** "She does that every night, once she's counted. I've never liked to ask her why."
- **Gilda, who does the drying-up:** "There's a row on, about a spoon. You'd better hear it from her first. She tells it louder."
- **Mr Peck, who does the chairs:** "I'll take my sign down when Gilda takes hers down. Hers went up first. Fair's fair."
- **Mr Peck, who does the chairs:** "Hers is down? Then so is mine. It was giving me a headache, anyway."
- **Mr Peck, who does the chairs:** "I put forty chairs out for that meeting. At seven o'clock I put forty chairs away again. He held the door open for me."
- **Mr Peck, who does the chairs:** "He never said a word, Lee. And he ALWAYS says a word. I'd ask him about that, if I were you, and not about the spoon."
- **Mr Peck, who does the chairs:** "I'm for the Mayor! I'm not sure what about. You'd better ask him."
- **Narrator:** FORTY SPOONS OR NO SUPPER. It's written on a pillowcase.
- **Narrator:** BANG TWICE FOR THE MAYOR. Underneath, somebody has been banging.
- **Narrator:** A chalk line. One end says SPOONS and the other says SPEECHES. Something has been pecking at the middle.
- **Narrator:** WHO'S HOME: every hook is full. Somebody has added CHARLEE, twice, in case he goes out and comes back.
- **Narrator:** WHO'S HOME. There's a hook for everybody at the lighthouse. Lee's is at the top.
- **Narrator:** MEETING TONIGHT. SUBJECT: MORE MEETINGS. PLEASE BRING YOUR OWN SPOON.
- **Narrator:** THE MAYOR'S MEETING WILL NOW BE HELD IN A WHISPER. PLEASE LEAN IN.

### The note from Nan and the lift

- **Narrator:** A gull lands on Lee's hat, coughs politely, and holds out a note.
- **Narrator:** BIG STORM COMING. I'VE GONE TO HELP WITH THE BOATS, AND THE KETTLE'S ON. POP HOME WHEN YOU CAN. NAN.
- **Narrator:** THE CRITTERS ARE UP TO SOMETHING. NOTHING IS ON FIRE. POP HOME WHEN YOU CAN. NAN.
- **Narrator:** SOMETHING ODD IN THE STORES. IT ISN'T MICE. MICE DON'T SAY SORRY. POP HOME WHEN YOU CAN. NAN.
- **Narrator:** TWO OF YOUR COUNCIL AREN'T SPEAKING TO EACH OTHER. IT'S VERY LOUD. POP HOME WHEN YOU CAN. NAN.
