**FAIL**: 0 Blockers, 2 Majors, 16 Minors.

The town is much better. Nine of last round's ten Majors are fixed and one is half fixed. Both quests finish and there were no page errors. Both Majors are small wording fixes in `tools/godlee/city_higglebridge.py`.

HAG = `gl-hg-haggle`, WHF = `gl-hg-wharf`. Pictures and logs are in `audit-hg2/test-results/`.

## Last round's Majors

| # | Round 1 fault | Now |
|---|---|---|
| 1 | Mrs Trickle hidden, Lee vanishes in the street | Fixed. She stands in the open at WHF (4,26), and the round houses have gone from the lower rows. Lee is still hidden for a tile or two behind some houses. |
| 2 | Bottom lanes buried under trees | Fixed. Both lanes are clear, with a fence behind them (`g-haggle-29-*.jpg`, `g-wharf-29-*.jpg`). |
| 3 | Big Maureen never shown | Fixed. She is on the bank with her ducks, then in the garden, then in the Weigh House with a rosette (`e-maureen.jpg`, `e-home.jpg`, `e-winner.jpg`). |
| 4 | One picture used for two people | Fixed. All five shared pictures are now separate. The new brief allows other repeats. |
| 5 | Damaged recolouring | Fixed on everyone I zoomed in on: Alby, the twins, Mrs Marrable, Ma Crust and Tuppence (`s-folk.jpg`). |
| 6 | White patches on buildings | Fixed, apart from two specks (Minor 9). |
| 7 | Mending the clock changes nothing | **Half fixed.** The man, Granny Wattle and the board now have new lines in the data. I didn't replay those three. The miller still ignores it (Major 2). |
| 8 | Things talked about but not there | Fixed. The ox, barges, swan, ducks and door are all there. The bridge still shows no arch, but Wilf now says the arches are underneath. |
| 9 | Rooms missing their star object | Fixed. The clockwork, scales, snail race, millstones, Gladys and painted line are all there. |
| 10 | Finds hidden behind roofs | Fixed. One is still half hidden (Minor 7). |

## MAJOR

**1. Nobody tells Lee where Duckpaddle Wharf is.** Stage g31, quest `hgswap`; it matters more with the closer camera.
- Tuppence stands at HAG (25,19). Her first job is "Nettie Plank the bargee is on the quay at Duckpaddle Wharf". Neither she, the Mayor nor the notice board says which way that is.
- The way out is at HAG (14–15,33), about 10 tiles left and 14 down, so it is well off the screen.
- The only clue is the crooked signpost at HAG (13,17). It is about 12 tiles from her, also off the screen, and Lee has to press A to read it.
- The gold needle keeps pointing to the main story.
- `hgpumpkin` has the same trouble. It sends him to "Tumble Lane" and "Cobblers' Row". Tumble Lane is named only on that signpost, and Cobblers' Row is never signed.
- See `p-toast.jpg`, `p-tup-mid.jpg`, `g-haggle-16-18.jpg`.
- *Fix:*
  - Give directions in the first task: "Go past the clock tower, then down Tumble Lane to the river. Nettie Plank is on the quay, holding her trousers up."
  - Do the same for the Perkin, Alby and Old Wilf steps.
  - Put a second fingerpost at the top of the lane's last stretch, near HAG (16,26).
  - Let the Mayor point out Tuppence and Mrs Marrable. At the moment he only mentions Ma Crust.

**2. The town contradicts its own happy ending.** The late flour is the reason Lee is sent.
- **Miller Grist, g31, after `hgswap`.** Lee has just watched the carters pick up the sacks. The miller still says: "The sacks keep on piling up. Nobody dares to drive them." I heard it (`play2.log`).
- **Nettie, g110, after `hgswap`.** She says "No grey ships! The carters are all back out", then "If that lamp's ever lit for help, we'll come up the river". The battle is already won (`play3.log`).
- **Doing `hgswap` for the first time at g110.** Nettie says the carters are all back out singing. Then the ending has them coming out from behind their carts, and makes the promise about the lamp.
- *Fix:*
  - Give the miller a line once `quest.hgswap.end` is set, such as "They've taken every sack! I can see my bed!"
  - At g110, swap Nettie's promise and the carters' line for something like "Any time you need a boat, Lee, I'll come."

## MINOR

1. **"With him crew on board."** This is on screen at Big Maureen's big moment. The data says "with her crew", but the word swaps in `src/edition/edition.ts` line 29 change every "with her" to "with him". *Fix:* write "floats home up the river, crew and all". Other places should check for "with her" too.
2. **Biscuit's face is behind a lantern.** The ox is at WHF (13,10) and the lantern at (13,11) (`p-smear.jpg`). Move the lantern.
3. **The man with the door is behind a lantern too.** He is at HAG (43,29) and the lantern at (43,30). A flowerpot also seems to grow out of his head (`g-haggle-29-41.jpg`).
4. **A washing post goes straight through Ivy**, at HAG (17,26). She is a quest stop (`p-ivy.jpg`).
5. **A washing post stands in the canal**, near WHF (32,22) (`g-wharf-22-30.jpg`).
6. **Biscuit is described as looking at "the boat"**, but both barges are off to one side of him.
7. **The pie at WHF (34,2) is half hidden by washing** (`g-wharf-04-30.jpg`).
8. **Tuppence holds a big fish.** She sells swaps, and her stall has no fish (`p-toast.jpg`). Mayor Lobb holds a spade and has a bucket. One line each would turn these into jokes.
9. **Two specks are left on buildings.** There is a small white triangle under the watermill's left roof edge at WHF (3,10), and a greenish lump under the clock tower's bell (`s-z.jpg`).
10. **Arriving is dull.** The first view at HAG (45,15) has one stall, trees and no person or town sign (`e-arrive.jpg`). Put somebody there, or a WELCOME sign.
11. **Hay bales look like blank yellow cushions**, at HAG (4–5,29), (12,4) and other spots.
12. **Ma Crust stands on a campfire** in the pie shop (`p-pies.jpg`).
13. **Nettie's news is too quick.** Seconds after the clock is mended, the flour has arrived and a bun has come back.
14. **The mended clock looks the same inside and out.** The hands don't move.
15. **The two districts still share the same few houses.** No two alike stand side by side, and the river makes the Wharf feel different.
16. **The board still says "Nettie, Thursday, if Biscuit feels like it"** after she has sailed.

## The story writer's lines (not counted)

- Mrs Crumb's two lines in `docs/threads/higglebridge.md` are short, funny and match what Lee finds.
- The sending line should only show while the road is open. It is shut at g41, g43, g71–g72, g80, g103, g108 and g109.
- At g110 "the grey ships have frightened all the carters" would be wrong, so it needs a different line there.

## For other sessions (not counted)

- **Quest messages are hard to read on a TV.** They are small white text with no dark backing, over roofs and pale paths, and they go after about 7 seconds (`p-ivy.jpg`). The goal above has a dark backing. The task is kept in Menu > Guide > Favours, but a young child may not look there. A backing and a longer time would help every town.
- **Rooms open with their top cut off.** From the doorway, people lose their heads and the clock can't be seen, while up to a third of the screen below is black (`s-rooms.jpg`). `zoomFor` and the camera allow an empty border round rooms.
- **Passing cloud shadows are very dark.** They can turn half a sunny screen nearly grey (`g-wharf-22-18.jpg`).
- **Test script:** `towns.mjs` can fail with "never got to" if Lee's feet end up on a person's tile. Lee himself can walk away; I checked with all four arrow keys.

## What I did

- **The builder's walk, on real keys:** all four parts passed. It reached 21 people and things in the Haggle, 19 on the Wharf, went in and out of all 13 rooms, and came home.
- **My own play:**
  - Both quests at once, with wrong answers in both puzzles.
  - Saying "Not now", and every haggling answer except "Five. Deal."
  - Leaving town half way, then a save and page reload with both quests part done. The quests and Lee's place were kept.
- **Later stages:**
  - g50: Mayor, Nettie, Wilf and miller.
  - g100: Mayor, Nettie and Wilf. My script stopped before the miller.
  - g110: Nettie and Tuppence, with the swap steps skipped by setting flags.
  - g41: the lane is shut, with a kind line.
- **Pictures:** 40 TV-sized views covering both maps, plus every room.
- **Words:** I read every line in the town file. British English, no hint about Kade or later events, no family fighting, nothing frightening, and no wrong facts found.
- **Size and privacy:** the largest picture is 1.35 MB. I saw nothing private in the town's files.

## What I could not check

- A real pad, an Xbox, real speed, or how the music sounds. Both maps are set to the "town" music.
- Wild fights: I didn't replay them this round.
- Tuppence joining once Lee has a council. I only saw her "come and find me" line.
- The town after Lee has marched on this land.

## What is good

- Big Maureen with her ducks is now a proper sight worth finding.
- Haggling backwards with Ma Crust is the best joke in town, and Lee now plays it himself.
- The two quests feel different, and wrong answers give a useful hint.
- The buildings look lovely close up, and the river is bright and busy.

## Three changes that would make it most fun

1. **Show the clock being mended.** Move the hands, ring a loud BONG, and have a few people run across the square shouting "LUNCH!"
2. **Show Biscuit pulling Big Maureen home.** It is one line of text now. Even a few seconds of the pumpkin floating past the bridge would be the town's best moment.
3. **Let the tower's bell ring on later visits,** with somebody always rushing off to lunch, so Lee can see that he changed the place.
