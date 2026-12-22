# Frostmoor's part of the story thread

Done flag: **`frostmoor.done`** (set when the quest "The letter that never got there", id `fmletter`, ends; `tools/godlee/city_frostmoor.py`).

1. **Sent.** Grandmother Oyun, back by her fire once the hounds are home (actor `frostmoor-oyun`, in practice from g100, when Lee can next visit; at g64 she already points him to the Winter Market). With grey ships about, people shut their doors,
   and that's when you lose somebody and don't notice. Old Sukh the post rider has stopped coming to the fire.
   (Lee can also find the quest by himself from g64: Batu, at the south end of the Winter Market.)
   *For Bluedeep:* Oyun sends Lee there as well. Please add your line to this same actor (`sent()` in `city_frostmoor.py`), so there is only ever one Oyun.
2. **Said.** Lee, to Sukh, about the one letter he never delivered: "And nobody ever came to ask about it?"
3. **Given.** Batu, as the quest ends: "That big lamp of yours: if you ever light it for us, we'll come. He says a rider can see a lamp from a very long way off."
4. **Paid: for the story writer.** Behind `frostmoor.done`. A suggestion for `toSpire`: "A bell comes ringing up the ridge. It's Batu, with a sack of letters from everyone who couldn't come."

**Who notices the grey ships**, with lines for before the hounds are home (`glHounds`), after, while the lands gather (g100 to g107) and when it's over (g108 on):
`frostmoor-crunch` (Zaya, the market), `frostmoor-eagler` (Aisulu, the Ring Camp), `frostmoor-ringman` (Old Tömör, the Ring Camp).
Ochir, Dolgor and the market's notice board change as well once the hounds are home.

**Recruit:** Batu, post rider (`batu`): the grey ships have cut people off, and nobody is bringing them any letters.
**The swap chain is gone** (Higglebridge keeps the only one). **At g67**, after the accident, kind neighbours close the ways to the market, the camp and the lake until morning.
