# Sunmarch, audit round 1 (commit 8ed8336): FAIL

1 Blocker, 6 Majors, 14 Minors. By a fresh `godlee-place-auditor`. What was done about each is in brackets.

**Blocker**
1. The desert crossing (`crossing`, stage g62) drops to old pixel art: a `goto` to the map Lee is on unloads the pictures the new copy is loading. [Fixed in `painted.ts`: each shared picture is counted and goes only when nobody uses it. The walk now tests it.]

**Major**
2. Rooms nearly black: cloud shadows are drawn indoors. [None in rooms.]
3. The same shadows black out desert streets. [None over dunes.]
4. Nothing points Lee back to the story once he leaves the old square; ways out aren't named. [The needle leads home from every street and room; every gate has a name or a signpost; a quarter's name shows on arrival.]
5. The city is painted full of water while the story says it's dry. [Fountains, pools and channels are dry until `glQanat`, then run.]
6. Many people wear Japanese or monks' clothes. [All based on the desert figures now.]
7. Two Puddings in the contest. [One.]

**Minor**
8. The mystery's jars vanish. [Painted in.] 9. Black scratches at the edge of the sand. [Gone.] 10. A fisherman and a village girl as desert townsfolk. [Changed, and in the three old houses.] 11, 12. The sundial's shadow never moves; the shadow stones are only sparkles. [The shadow swings round, and three real stones light up.] 13. Pennants hang from nothing. [Poles.] 14. Arches look like cardboard. [Thicker, with feet, and moved on to firm sand.] 15. Turned round by the west gate. [Signposts.] 16. Heads cut off in rooms. [Rooms are centred.] 17. False fact: 1,022 stars. [Corrected.] 18. Repeated lessons. [The North Star is now about how to find it; hump and night-travel lines replaced.] 19. No guests in the tea house. [Two.] 20. Stars in daylight. [Night falls.] 21. Tired jokes. [Three cut.]

**Most fun, says the auditor:** the water coming back all over the city [done]; a working sundial and a starry night on the terrace [done]; a proper parade for the camel contest [next].
