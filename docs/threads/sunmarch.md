# Sunmarch and the story

Done flag: **`sunmarch.done`** (set when Pouri's quest `smjars`, "Every jar in the city", ends). It can be done from stage g62, once `glQanat` is set, and at any time after. Nothing breaks if it never is.

1. **Who sends Lee, and why now?** Speedy Azar, in the old square, the moment the qanat runs again (g62): the water is back, but everyone fears the grey ships will take it again, so the jars are still empty, "and the old water-master won't believe a word of it". She sends him to Pouri. He may ride on at once instead. (`tools/godlee/part6.py`, `azarGo`)
2. **What has it to do with the main story?** A grey ship stopped the water (`gl-qanat`). Behrooz, the water-master, went up on the city wall that day, and nobody came to fetch him. Lee: "...Somebody should have come up." (`sunmarch-mirab`, quest step 1). The answer is sharing: the bowl with a hole in it, one turn each.
3. **What does he bring back that matters later?** A promise. Behrooz: "If you ever light that great lamp of yours for US, we'll come. And I'll bring the water. Cold. For everybody." (`sunmarch-mirab2`, by the bazaar fountain, the last step). Pouri: "Well, so will I. I've got four hundred jars, and I know where to get camels." (`sunmarch-pouri`, the end). Pouri can join the lighthouse.
4. **Who mentions it afterwards?** Azar, if it was done before the crossing: "Every jar full, and old Behrooz down off his wall!" Behrooz himself, who comes down off the wall for good and floats his copper bowl in the bazaar fountain (`sunmarch-mirab2`). Bibi Gol, Nader the baker and old Shapur each say something once (`remember()`). **For the story writer** (`toSpire`, behind `sunmarch.done`): cold water for every company, carried by Behrooz and Pouri, poured by turns with the copper bowl. Please write that line; it is not in this branch.

**Who notices the grey ships** (`grey()` in `city_sunmarch.py`; each has four lines: well dry, water back, after the Armada goes west at g72, after the end at g109): `sunmarch-wallman`, `sunmarch-counter`, `sunmarch-gazer`, `sunmarch-courtgran`, `sunmarch-walkid`.

**Who does what with caravans:** Azar takes people across the desert by night. Farrokh is a merchant: his caravans carry goods. Shirin looks after all the camels.

`rifts.py` lines about "Farrokh's caravan" still fit, and are left to the story writer.
