# Cloudspire: its place in the story

**Done flag:** `cloudspire.done` (set at the end of Dema's quest "After you", `quest.csbell.end`).

The quest needs the raid (`glClashDone`). The rest of the city can be visited any time from g21.

## The four answers
- **Sent:** Master Lhamo, in the old square, once the lighthouse has its council (`chair.nan`). She asks when Lee goes to fetch her for the lighthouse: "Nobody there has opened their
  curtains since the grey ships... Start with Dema, who used to ring the bell." (`tools/godlee/quests.py`, `STORY`, id `lhamo`.)
- **Said:** Lee, to Dema, at the end: "I should have come back sooner, to see if you were all right. I'm sorry."
- **Given:** Dema: "That big lamp of yours. If you ever light it because you need somebody, I'll ring this till my arms drop off. And every
  sky-boat on the mountain will come."
- **Paid (for the story writer):** at the Spire, behind `cloudspire.done`: Dema's bell calls the sky-boats in. Dema may already have joined the
  lighthouse (`met.dema`), and then Kuenga, the smallest monk, rings it. He has to jump.

## The quest
After the raid most people stay indoors (`cloudspire.hush`: set with `glClashDone`, cleared by the bell, or at g100 if Lee never rang it).
Everybody is waiting for somebody else to come out first: Tsomo for Nima, Nima for Old Penjor, Penjor for Tsomo. A bell lets the whole city go
first at the same moment. It replaces the ghost in the bell tower. Tsomo saw Nan give her light away, and ran, and never said thank you.

## Who notices the grey ships
Each says something different before the raid, just after it (`glClashDone`), from the council (g36), in the last days (g100 to g103), and
afterwards (g104 on). They are `C.tale(...)` in `tools/godlee/city_cloudspire.py`.

| Actor id | Who | Where |
|---|---|---|
| `cloudspire-deck` | The old lady with the telescope | the lookout deck, Market Steps |
| `cloudspire-wind` | Tandin the wind-watcher | the last pier, Cloud Docks |
| `cloudspire-flags` | Phub, who hangs the flags | the court, Monastery Heights |
| `cloudspire-innkeep` | Mother Yeshi | the Snoring Yak Inn |

## Why a lighthouse, now
- **Tsering** the map-maker: the edges of the maps are going grey, and a lighthouse is the best place to look from.
- **Dema** the bell-ringer: a lighthouse that can only shine isn't much use in fog.
