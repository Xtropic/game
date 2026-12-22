# Hurtlestone Mine, audit round 3 (build 0a39ef2c): PASS

No Blockers, no Majors, 9 Minors. This was a short audit of round 2's fixes; what I left out is at the end. The ride home, which froze 5 times in 7, came home every time.

## Faults, worst first (all Minor)
1. **Old pixel tiles can replace the painting.** `src/world/exploreScene.ts` `setPainted()` (352-374) and `src/world/painted.ts` `destroy()` (333-336). It is in the shared engine and is not new.
   If Lee walks out of a map before its picture arrives and comes straight back, he sees black ground, market stalls and a pixel man in place of the Weighmaster. It lasts until he leaves the map; coming in again puts it right, and nothing froze.
   *How to see it:* slow `**/painted/hs-*/**` by 1.5 s, arrive at gl-hs-glitter 47,22, go to the Summit and straight back. With two or three doors in a row it happened 8 times in 8 in one run (1.5 s and 2.5 s), but only 1 in 5 in two earlier runs at 1.5 s, so timing matters. Never at 0.8 s or less, or with one door.
   Minor because he must go through two doors in the dark, faster than the pictures load. Worth fixing first, as it can probably happen in any painted place.
   *Likely cause (from the code, not proved):* the abandoned copy unloads the picture that the new copy is using. *Fix:* don't unload if the map now showing uses the same files; and if a load fails, try once more before falling back to tiles.
2. **Coming into the Copper Falls from Wheelwater, the goal points the wrong way** (gl-hs-green 45,18): "The gate's open! Over the bridge and through it", with the needle on the bridge behind the gate. It rights itself by 41,18.
   *Fix:* set `far3` when he comes in by that door, as walking to 41,18 does.
3. **After the slide, the goal is one step late** (gl-hs-glitter 17,26). With the bridge gone it still says "Magnus is out! Talk to him by the haystack", which he can't reach. One step puts it right. *Fix:* clear `far5` in the slide's own script.
4. **The Hollow's "bridge has gone" goal is too long for a seven-year-old:** "Magnus is out, but the bridge has gone. Near points over the water, far points (up on the ledge) to the gap, then ring."
   *Fix:* "The bridge has gone! Send the cart back into the gap." then the ordinary one-step hints.
5. **"(the talk button)" on the ride home** doesn't name a button. *Fix:* "Press A to ring the bell!" on a pad, Enter on a keyboard.
6. **The Summit's goal line does the last sum for him.** At six and two it says "that's eight! Ring the bell" before he has rung, so he can pull levers until it speaks. *Fix:* show that line only after two wrong tries.
7. **The Summit's tiled floor looks torn** (gl-hs-weigh 29-38,15-20): a wavy bite all round, with loose specks at the corners. Better than the ruler edge. *Fix:* a soft drift of snow over the edge, and no specks.
8. **The slide's ends are cut straight, and its label is hard to read** (gl-hs-glitter 18-27,26). It reads as a slide, but the top stops in a flat vertical edge at the bank, the sign hides Lee's legs, and "Enter: A slide" is written across his face.
   *Fix:* round the top into the bank, and move the sign one tile right.
9. **Left from round 2:** some cliff ends are still cut dead straight (its fault 11), and nobody met earlier sends Lee here (its fault 15, waiting for the story writer).

## What I checked
**1. The ride home.** 7 fresh browsers from the Summit: 3 at normal speed, and 4 with pictures late by 1.2 s, by 2.5 s, and twice by a random 0 to 3.5 s. All 7 got home with the quest finished. In each I then took the Express up and down: 7 of 7.
In 2 of them the talk button was pressed all the way, with no harm. An eighth ride, for pictures, also got home. No page errors. Lee can walk away from where the Express stops.

**2. Slide and block, at TV size.** The slide is a wet blue chute, high on the east with a splash at the west, and no longer looks like a bridge. Its foot has a sparkle and says it only goes one way.
The block is a tall red stone with an iron ring; the plate is flat, dark and yellow-edged, with arrows pointing in. Nobody would mix them up.

**3. Coming back.** The Falls and the Hollow, from both sides once solved, and from the west half solved: never stuck. Once solved, the cart is waiting as the bridge. I rang it away from the near side at the Falls and the far side in the Hollow, and got it back both times.
Freed Magnus, rang the bridge away, slid back without speaking to him, and still reached him. The goal was right except in faults 2 and 3.

**4. Goals.** Enough to go on in all four maps.
- *Falls:* "Get across the gap. What could you put in it?" The bell and lever are close by, and one wrong send brings step-by-step help.
- *Meadow:* the sign, the goal and the bridge going up explain each other.
- *Hollow:* the goal sends him to Winnie, just inside the door. Asking her or one light cart on the plate starts the steps.
- *Summit:* the first ring gives seven, "too light", so he learns by trying. Three and two gives five.
- *Thinnest spot (read, not played):* if he bridges the Falls with no wrong try, the far side only says the plate "wants something HEAVY". The chain, bell and lever stand together there, and the chain says what it needs.

**5. Saving by itself.** Closed and reopened 11 times: after levers, on the high ledge, after the lift, with the bridge gone, with the block half pushed and on its plate, before the last ring, and after the treasure. Always the same tile and the same story flags, nothing doubled.
From the code, no save is written during the ride home, so closing then puts him back at the Summit.

**6. Anything broken by the fixes.**
- *Maps:* all six side by side are bright, in the open air, and no two alike. Each ground picture is 306 to 503 KB.
- *New words:* British, short and kind; the copper and quartz facts are right; no hint of what comes later. The great engine is a good answer to "why now?".
- *Crab fight:* one shielded queen and a small helper, clearly different from the others. Won in 23 s on automatic; Lee was on 33 of 50 early on. The Weighmaster took 50 s.
- *Unit proof:* passes (6 tests).

## Could not check
- A real pad, a real TV, the music by ear, or smoothness on a real graphics card. Voices are missing by design.
- The fights by hand (automatic play and timing only), and the harder later fights.
- One unbroken play from the city to the end: I started each part by script with the right flags.
- Coins across a reopen: I compared the story flags, not the purse.
- How fast pictures load on Lee's own machine, which decides whether fault 1 can ever happen to him.
- Not repeated from rounds 1 and 2: losing fights, the title screen's Continue, the menu's own save slots, and every older line of text.

## Three changes that would make it most fun
1. **Give the ride home something to catch:** tickets hanging over the track, one press each, and Winnie counts them at the Halt. The bell is a good start, but nothing answers it.
2. **A new number each time he comes back to the Summit,** with a third pair of chutes, so the Weighmaster always has a sum for him.
3. **Let the mountain answer the bell:** sootwings take off, Charlee howls, the Weighmaster dings back.
