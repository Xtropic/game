**FAIL**: 0 Blockers, 10 Majors, 15 Minors.

The wiring is sound. Both quests finish, saves reload properly, the lane opens and shuts, and there were no page errors. The faults are in what Lee sees: hidden people, a lane buried under trees, missing star props, repeated or badly recoloured faces, and a town that ignores its mended clock.

Unless I say otherwise, fixes go in `tools/godlee/city_higglebridge.py`, then regenerate and repaint. HAG = `gl-hg-haggle`, WHF = `gl-hg-wharf`. My evidence is in `audit-hg1-work`: `tv/`, `c-h*.jpg`, `c-w*.jpg`, `rooms.jpg`, `last.jpg`, `folk.jpg`, `pairs.jpg`, `half.log`, `gate.log`.

## MAJOR

1. **Mrs Trickle can't be seen, and Lee vanishes in the street.**
   - She stands at WHF (8,26), 99% covered by the blue round house (`h(STORE…, 8, 30, 4)`). I talked to her and saw only a dialogue box beside a building.
   - Lee is also hidden at WHF (9,25), (8–9,26), (5,20), (14,20), (17,20) and (37–40,3).
   - In the Haggle he is hidden at (28,25) and (27–30,26), behind the dovecote `h(STORE…, 27, 30, 4)`, and at (19,3).
   - See `last-nan.png`, `last-nan-talk.png`.
   - *Fix:* swap both round houses on the lower rows for low cottages, and move Mrs Trickle to about (5,26).

2. **Bottom Lane and Bobbin Lane are buried under treetops.**
   - HAG row 31 (x16–44) and WHF row 31 (x3–30) are walkable paths, but the crowns of the row 32 trees are painted over them. Lee, Charlee, the man with the door (36,31) and the planter (25,31) all stand on top of a forest.
   - See `tv/haggle-27-31.jpg`, `haggle-38-31.jpg`, `wharf-14-31.jpg`.
   - *Fix:* make row 32 grass or hedge on both maps, so the trees start at row 33. The Wharf's east side (x34–45) already does this and looks right.

3. **The biggest pumpkin in Haloria is never shown.**
   - The big moment of `hgpumpkin`, at WHF (43,12), is an ordinary white sparkle on bare sand. There is no pumpkin, no duck, no ducklings and no reeds. See `maureen.png`.
   - She isn't seen back in the garden or at the Weigh House afterwards either.
   - *Fix:* draw one "giant pumpkin with ducks" cut-out. Use it as that step's `look`, and show it in Mrs Marrable's garden once `quest.hgpumpkin.end` is set.

4. **One face per person is broken many times.** (`FOLK`, `pairs.jpg`)
   - Exactly the same picture is used for two people in this town:
     - Ivy and the girl with a stick (`hg-twin1`)
     - Granny Wattle and Mrs Trickle (`hg-gran`)
     - the man on a bench and the man with the swan (`hg-gent`)
     - Dilly and Nettie's little brother (`hg-snail`; he is drawn as a girl with plaits)
     - the man with a door and Porter Stubb (`hg-porter`)
   - Mr Rindle and Miller Grist are the same man in two colours.
   - Nearly everyone else is a named person from elsewhere in new clothes. The worst are Tuppence (Postwoman Peg, also a recruit) and Ma Crust (Mrs Crumb, the baker one village away). Both originals are in Puddlebrook.
   - *Fix:* at the least, give the five shared pictures their own look, and give Tuppence and Ma Crust new faces.

5. **Recolouring has damaged people.** (`folk.jpg`)
   - Alby has a red moustache and a green beard.
   - Ivy's, Olive's and Tuppence's dresses are blotchy, half old colour and half new. The twins also have coloured stains on their legs.
   - Mrs Marrable holds a jar of glowing green liquid (it was honey).
   - Ma Crust has a jagged white halo.
   - *Fix:* raise `head=` for Alby so his beard is left alone, choose looks with plain clothes for the twins and Tuppence, and clean Ma Crust's edge.

6. **White patches on buildings.** The brief forbids these.
   - The fish-market picture has solid white holes in its roof ends. It is used at HAG (35,13), (41,22), (22,30) and WHF (32,7), (9,24), (19,30).
   - The watermill has a white slab at its foot at WHF (3,10) and HAG (9,13).
   - The clock tower's bell has a white lump under it at HAG (17,15).
   - See `z-h1.jpg`, `z-w1.jpg`, `z-clock.jpg`.
   - *Fix:* clear those areas in `tools/godlee/props/puddlebrook/fishmarket`, `puddlebrook/watermill` and `tidewhistle/belltower`, then repaint.

7. **Mending the clock changes almost nothing.**
   - After `hgswap` ends, the man at HAG (34,19) still says "The clock says half past nine".
   - Granny Wattle still says it's always wrong, and the notice board still says it's running late.
   - The board also still advertises the Veg Show after Big Maureen has won it.
   - Only the quest-givers notice (`half.log`).
   - *Fix:* give these three a second line once `quest.hgswap.end` is set, and change the Veg Show notice once `quest.hgpumpkin.end` is set.

8. **People talk about things that aren't there.**
   - Nettie: "That's my barge horse, Biscuit, having a lie-down." No horse, and no boat anywhere on the wharf.
   - "There is a swan behind him." No swan at WHF (40,25).
   - "A man on a bench" is standing up, and there is no bench.
   - The man carrying a door is holding a shovel.
   - Duckpaddle Wharf has no ducks, though a sign says they've all gone there.
   - Old Wilf explains the bridge's arch, but the bridge is a flat stone slab with no arch.
   - *Fix:* add a horse, a barge, a swan and 2–3 ducks. Reword the bench and door lines, or draw those things too.

9. **The rooms aren't what their names promise.**
   - "The House with a Line Down the Middle" (`gl-in-higglebridge-twins`) has no line, no people and nothing to find.
   - The clock room has no clock or pendulum, and it is empty outside the quest.
   - The Snail Stables have no snails, the Weigh House no scales, the mill no stones or wheel, and the Duck Hospital no Gladys.
   - All 13 are the same brown floor with crates and coloured shelves (`rooms.jpg`). That is the game's usual room style, so I'm marking down the missing star object, not the style.
   - *Fix:* add one special prop per room. Put a painted line and something funny to look at in the twins' house, or make it a knock-only door.

10. **Things to find are hidden from view.**
    - The wild critter spot at HAG (33,10) is 99% covered by the dentist's roof. The lost hat at (43,4) is 98% covered, and the flowerpot at (18,4) is 100% covered.
    - The wild spot at WHF (26,20) is about half hidden behind the knot school roof.
    - Lee can only find the first three by pressing Q or bumping about.
    - *Fix:* move the wild spots into the open, for example HAG (12,20) and WHF (37,20). Move the hat and flowerpot one or two tiles so their sparkle shows past the roof.

## MINOR

1. **Old Wilf's face is covered by bunting** at WHF (23,17). He is a quest stop. *Fix:* move him to (23,16) or raise the bunting (`tv/wharf-23-15.jpg`).
2. **Nobody mentions the town.** Nothing in Puddlebrook or Brookside points to Higglebridge until Lee steps on Brookside (0,8). *Fix:* a signpost near (2,7) in Brookside.
3. **The lane is open at some urgent stages.** I walked through at g103 ("Face Lord Umbrax"). `OPEN` also includes g41 (Tidewhistle is sinking) and g43. I didn't check whether Lee can get home then. *Fix:* drop those stages from `OPEN` if he can.
4. **Washing and bunting hang from nothing.** WHF (21,5) washing floats over trees, (28,22) over water, and (21,14) bunting over the quay. HAG bunting crosses house fronts. *Fix:* add posts or move them.
5. **Edges look like wallpaper.** The woods are the right thing to have outside, but they are one tree stamped in a grid with pale diamond gaps. Brookside has it too. *Fix:* put dark green ground under them, and vary them.
6. **Odd details on houses.** The farmhouse has a satellite dish, and the fish-market shop sign is in made-up writing that looks Japanese.
7. **The districts look alike.** Both reuse the same small set of houses, and `wall=` barely changes them, so orange roofs repeat. I saw no identical pair right next to each other.
8. **"Very steep" Tumble Lane is flat.** There are no steps and no slope.
9. **The clock faces** show about twenty past ten, not half past nine.
10. **Facts that are too strong:**
    - "The last lowest place is always the sea" is wrong, because some rivers end in lakes or deserts. Say "nearly always".
    - A bowline "never slips, and it always unties" is not strictly true. Say "hardly ever slips".
    - Squirrels: "The rest grow into trees" should be "Some of the rest".
11. **"The pudding shop"** in Alby's quest line doesn't exist. Say "the pie shop".
12. **Eight market stalls, no stallholders.** The Mayor points out a "hat man" who isn't there.
13. **Pickles are poor value:** 8 coins to heal .25, when bandages cost 6 and heal .3. *Fix:* price them at 4.
14. **Critter fights are drawn on a shrunken map,** so the critters stand on rooftops and water (`wild-gl-hg-wharf.png`). This belongs to the battle session.
15. **Hidden engine fault, in `src/world/painted.ts` `destroy()`.** Loading a city map again while standing in it can lose the painting and leave the old pixel tiles. It happened on 3 of 5 tries, using the test hook. I found no way to cause it in normal play here, because Load restarts the page. Cloudspire's code path is the same.

## What I did and saw

- **Way in:** the lane is shut at g1–g7, g12, g20, g80, g108 and g109. It is open at g8, g9, g13, g30, g31, g103 and g110. When shut, Lee gets a short line and can walk away. g10 and g11 have no goal text, so I didn't test them.
- **Main story:** the goal text stays up. At g9 the needle points home in both districts.
- **Walking:** the builder's walker reached all 20 people and things in the Haggle and all 16 on the Wharf, then went home (89 s of running). It also went in and out of all 13 rooms.
- **Quests:** both finish, about 36 s of running each. With both on the go I saved, reloaded twice, gave wrong answers and talked again. No reward was paid twice.
- **Tuppence:** she waits if Lee has no lighthouse yet, then joins once and leaves her stall.
- **Fights:** after a forced knock-out the fight restarted by itself, and Lee ended up free to move with the story unchanged. The Wharf fight, on auto, was won with Lee on about 30 of 50 health.
- **Counts:** 24 buildings in the Haggle and 20 on the Wharf, 13 rooms, about 28 people and animals, 15 finds including the hat, and 2 wild spots. The shop sells three things not sold elsewhere.
- **Music and size:** the land's own music plays. Each ground picture is under 1 MB, and the largest file is 1.4 MB.
- **Story and family rules:** I read every line. No hint about Kade or later story, no family fighting, nothing frightening, and nothing I recognised as copied.
- **Privacy:** I saw nothing private in the town's file or in the list of files in its main commit.

## What I could not check

- Real speed or stutter on an Xbox and TV, and playing with a real pad.
- Voices, which aren't recorded yet, and how the music sounds.
- Losing a wild fight for good, and taming a critter here.
- How the town behaves after Lee has marched on this land. I only read those lines.
- I moved Lee directly to some spots for photos and for the save tests. The full walks used real keys.

## Three changes that would make it most fun

1. **Show Big Maureen.** Lee finds a cow-sized pumpkin with ducklings on top, sees it floating home behind Biscuit, then finds it at the Weigh House with a rosette.
2. **Let the town come alive when the clock is mended.** One loud BONG in the square, people with new lines, and a "LUNCH!" joke from the stalls.
3. **Let Lee haggle backwards himself.** Make it a tiny game at Ma Crust's counter where he offers MORE and she asks for LESS. It's the town's best joke, and at the moment he only hears about it.
