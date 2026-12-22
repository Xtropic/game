# Narrow recheck of the round 2 Majors, both towns, build 77abc827

**HIGGLEBRIDGE: PASS.** 0 Blockers, 0 Majors.
**TIDEWHISTLE: PASS.** 0 Blockers, 0 Majors.

This was a narrow recheck of build 77abc827, played in a real browser with real key presses. A route-finder steered Lee, and I jumped to later stages and late quest steps by setting flags. Pictures are 1920x1080, in `audit-both/test-results/`. The `rc-sheet*` and `rc-S*` files are contact sheets.

## The four Majors

**1. Higglebridge directions: FIXED.** I checked each direction against the map data and found none wrong.
- **Arrival:** a WELCOME sign and the boy selling directions are both on the first screen (`rc-hag-arrive.jpg`). His directions to the market, the river and the pumpkin lady are all right.
- **hgswap:**
  - Past the clock and down Tumble Lane to Mabel, at wharf (16,11): right.
  - Alby on the left by the pond, at Haggle (9,16): right.
  - Turn right for the big bridge and Old Wilf, at (23,16): right.
  - Miss Rusk's round thatched house, at (37,7): right, and the only one on the wharf (`rc-rusk-roof.jpg`). See Minor 1.
  - Clock tower by the market: right.
- **hgpumpkin:**
  - Garden at the top of the lane: right.
  - Ivy near the bottom, on the right, at (20,25): right.
  - Perkin on the jetty past the bridge, at (30,15): right.
  - The smear where the lane meets the river, at (14,11): right.
  - The far end by the wobbly bridge, at (43,12): right.
- **Signs:** both lane signs, at (13,17) and (16,27), point the right way. The second names the Wharf and Cobblers' Row, and stands beside the lane (`rc-hag-lanelow.jpg`).

**2. Higglebridge's happy ending: FIXED.** I heard Mabel, the miller, Wilf and the wharf board at g31, g50, g100 and g110, before and after hgswap (`rc-words.log`).
- After the quest, the miller always says "They've taken every sack!" The "nobody dares" line is gone.
- I played hgswap for the first time at g110. The carters "run to help", and Mabel says "Any time you need a boat, I'll come". There is no lamp promise and nobody is hiding.
- At g31, g50 and g100, Mabel's lamp promise still fits.
- No "Nettie" is left in Higglebridge. The ones that remain belong to Nettie Suds in the Gurgles.

**3. Named faces in Tidewhistle: FIXED.**
- Captain Nod is now the generic fisherman in a blue jacket and yellow cap, nothing like Bolli (`rc-st-captain.jpg`).
- The spinning girl, Mr Driftwood, Cook Dollop, Joiner Tarn and the net girl are all clearly recoloured (`rc-S4.jpg`, `rc-ri-in.jpg`, `rc-st-bob.jpg`). So is Miller Grist.
- In both FOLK lists, the only untinted people are Tolly, Granny Kelp and the dry-feet lady. They use the generic Tidewhistler figures, which is allowed.

**4. Floating washing and flags: FIXED.** The ropes now meet the pole tops on all five maps. I looked at several on each (`rc-sheet0.jpg` to `rc-sheet3.jpg`).

## The new scenes
- **Slide, Ridge (29,17):** it now looks like a pink slide. It stops at the top, the side and the entrance, then lands at (44,22). Lee could walk off in every direction. "Not just now", a reload and a second go all worked.
- **End of twbells:** wrong tunes are harmless. The right one takes Lee to the jetty at Stilts (9,30), where four lamp boats appear.
  - Afterwards the boats clear, Lee can walk back, and Marlow talks normally.
  - A reload keeps the quest. Bellamy finishes it once, and ringing the bells again changes nothing.
- **Big Maureen:** she shows on the right of the bridge, then on the left, and then she is in the garden (`rc-S1.jpg`).
  - Lee can walk away and talk to Wilf, and a reload is safe.
  - Mrs Marrable pays once.
- There were no page errors in any run.

## Minors, worst first
1. **Miss Rusk's direction is vague.** Lee gets "on this side of the river" while standing on the bridge, and her house is about 14 tiles off to the right. *Fix in `city_higglebridge.py`:* "Go back over the bridge to the quay and turn right. It's the round house with the thatched roof."
2. **The late flour is never mentioned on a late first visit.** At g100 and g110, before hgswap, neither Mabel nor the miller brings it up, so "We're taking Mrs Crumb her flour!" comes from nowhere. *Fix:* give Mabel one line about waiting for the tide at those stages.
3. **Mabel at g100, after hgswap,** says "It's very quiet on the river", then that flour goes "on every tide". *Fix:* use the quiet line only before the quest.
4. **Maureen jumps instead of floating.** She appears on one side of the bridge, then the other. In the second spot, the goal label covers her duck's head (`rc-pump-07.jpg`). Moving her a tile or two down would clear the label.
5. **The returning boats also just appear and vanish.** The message box hides part of the lowest ones (`rc-bells-06.jpg`, `rc-bells-07.jpg`). It is bright daylight, though Bellamy talks about "in the dark".
6. **Marlow stands almost on top of Lee** in the jetty scene, because he is on the next tile, (9,31). *Fix:* land Lee at (9,29).
7. **The slide's middle stop is behind the notice board,** at Ridge (20,29) (`rc-slide-05.jpg`). *Fix:* stop a few tiles further left.

## What I could not check
- A real Xbox pad, real speed, music or bell sounds.
- A real child finding the way. I judged the words, signs and map; my route-finder already knew where to go.
- hgpumpkin steps 1 to 3 in play. I checked those directions from the data only.
- hgswap's ending played at g31, g50 or g100. I read those lines in the data and played the ending only at g110.
- Quitting in the middle of a cutscene. I reloaded shortly after each one.
- Tuppence or Limpet joining, and any fights.

## Three changes that would make it most fun
1. Make Big Maureen really glide past the bridge, with Biscuit pulling.
2. Make the lamp boats sail in, in evening light.
3. Move Lee and Charlee smoothly along the slide.

I added scratch scripts only: `rc.mjs`, `rc-looks.mjs`, `rc-words.mjs`, `rc-new.mjs` and `rc-rusk.mjs`, in `audit-both/tests/e2e/`.
