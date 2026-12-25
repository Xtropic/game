# God Lee: work split to Christmas Eve

Two Claude accounts share this repo and can't see each other's chats. Git is the meeting point.

## Rules
- **MAC** (Pro, heavier share) works on branch `mac/godlee`. **CLOUD** (low on usage: publishing + small fixes) works on `claude/project-thread-5dcv73`.
- Before a task: `git pull`, change `[ ]` to `[MAC]` or `[CLOUD]` here, then commit and push that claim. When it's pushed and tests pass, change it to `[x]`.
- Push after every finished task. MAC merges `claude/project-thread-5dcv73` into `mac/godlee` before each push. CLOUD merges `mac/godlee` in before publishing.
- **Only CLOUD publishes** the artifact, always from the merged branch.
- The game's voice lines (`public-godlee/vo/`) and `nothing-left.mp3` are in git since 25 December 2026, with Mathew's permission. Never commit the raw voice samples or family photos. New voice lines: record on the Mac, then commit `public-godlee/vo/`.
- Each round: `python3 tools/godlee/part1.py`, `npx tsc --noEmit`, `npx vitest run`, `npm run build:godlee`, e2e for the parts touched.
- Content rules: `god-lee-private/god-lee/handover/ANSWERS.md` section 10.

## Deadlines
- **22 Dec:** audit 15 done, its blockers fixed.
- **23 Dec, evening:** final audit says SHIP. Feature freeze.
- **24 Dec, morning:** final publish + Xbox check (Mathew).

## Plan (MAC follows this order; tick tasks below as they land)
**Day 1, Mon 21 Dec: blockers + quick wins (all small, high value)**
1. M17.1 critter follower: in exploreScene.ts follow(), skip critter ids (no LOOKS match) so no pixel old man shows. Later swap in a painted map fig per critter (crop from public-godlee/battle/<critter>.webp to 422 px, add to painted/people + rig like figs.py).
2. M17.5 critters level: in company.ts critter unit use max(own level, Lee level - 2).
3. M17.4 critter skills: add 2 skills per critter kind in data/battle/skills.json (bug: sting/shell-up, whisker: pounce/howl-buff, scaly: tail-whip/bask-heal, sky: dive/gust; Puff/Pinch/Sizzle/Foggy/Lantern/Glim/Starwing get one signature move each that sets a SciState: Sizzle hot, Foggy cold, Pinch sticky, Lantern charged, Glim light, Puff airborne) and map them in company.ts:32. Unit test: every critter has 2+ distinct skills.
4. M17.6 hidden realms: drop the g64-65 gate in hidden.py:183,190 (keep needing glOyun), add Greyford + Skyreef to hq.py:30 boat list. e2e hidden.mjs at a later stage.
5. M13 small audit-14 items + M10 voice refs started (recording runs in the background on the Mac while coding).
6. Merge, push, ask CLOUD to publish.

**Day 2, Tue 22 Dec: world payoff + variety**
1. M17.7 treasures: 10 unique items not in any shop (data/items + gl fittings), each with a true science/geography note, hidden in qanat, springcave, icegorge, skytrail, eastroad, doors + 4 obscure rooms (one per realm). E.g. Tuned compass (shows glints on map), Ice-core charm (+cold resist), Qanat clay lamp, Basalt column fragment, Meteorite chip (Starwing food), Sunken atlas page. Some are fittings with real battle effects (covers M14 #7).
2. M17.8 room finds: replace the 7 honey salves in interiors.py:64 with varied finds (coins, fittings parts, critter treats, a hat, a field note, a Brain Spark).
3. M17.9 collections: notebook counter "N/80 spotted" + rewards at 40/80 spots and all hats (cap or fitting).
4. M17.2 / M12 townsfolk: Draw Things 4-6 generic townsfolk per region (prompt recipe in ANSWERS.md section 8); replace every non-story use of fisher/granny/azar figures; give the 8 optional recruits their own look. Story characters appear once, only where the story puts them.
5. M11 Bertram: Lee or Charlee wins the Lantern Night race; Bertram's "nothing left" follows losing.
6. M17.3 battle figures for Newtly and Starwing (Draw Things txt2img 1024, cut, QC on magenta).
7. M1 audit 15 + its blocker fixes. Merge, push, CLOUD publishes.

**Day 3, Wed 23 Dec: polish + final audit**
1. M14 battle salves (Item command), M15 Brain Spark "n of 30", M6/M7 battle polish, M17.10-11.
2. M8 art in priority order (Brakk repaint first) as time allows.
3. M9 final audit with godlee-auditor; fix blockers only. Feature freeze 8 pm. CLOUD publishes final build.

**Thu 24 Dec morning:** CLOUD final publish check; Mathew tests on Daniel's Xbox.
**Mathew 21 Dec:** the four-strand change (HQ/kingdom building, recruits in party and army, critters, army) must ALL be done, HQ first; and the critter world (M18: breeding, training, expeditions, tournaments, wild critters, managing them) is very important and is no longer "after Christmas". MAC is doing M3 (growing HQ with jobs and build days, not just a screen), M18 (critter world), M19 (kingdom and strategy: invasions both ways, fortifying) and M20 (open world feeds base and army; roster) alongside this plan. Mathew: work 24/7, and run the super-critical godlee-auditor on EVERY build (widened 21 Dec to cover animation, mechanics and enjoyability). Each round it audits only that round's changes, in every aspect; full-game audits only when we are getting close.
**After Christmas:** post-game fights for Starwing, richer rooms, M16 art.

## MAC (heavier share)
- [MAC] M1 Run audit 15 (godlee-auditor) on the live build; record its findings here.
- [ ] M2 Fix audit 15 blockers in the recruit / council / HQ / headland army systems.
- [x] M3 (built 21 Dec as a growing HQ: ledger with Buildings, Jobs, Critter pens, Training; build days; daily jobs; e2e lighthouse.mjs. Still to do: buildings drawn on the headland map as they rise, needs art) HQ screen: show buildings, levels, costs and effects (reuse the hidden Lull basePanel, gameMenu.ts:66).
- [ ] M4 Critters: level up with Lee, one join-card line explaining what each does in battle.
- [ ] M5 Army: finale army battle can be lost (retry), clearer panel text, recruit officers named on companies.
- [ ] M6 Battle: stack damage numbers in Burst, Umbrax harder with auto timing, show wrench tier in battle.
- [ ] M7 Brain Spark banner "n of 30"; NORMAL balance check with full late gear.
- [ ] M8 Draw Things art, in order: Brakk original repaint, Skarra, thornpups, scouts, Orla holding Lochlann, trader figures, Leaf Catch art. Wire with tools/godlee/paintedmap.py / figs.py.
- [ ] M10 VOICES (MAC finding 21 Dec: the samples themselves are short: voices/pack/samples/Daddy.wav is 1.35 s, Lee_excited.wav 1.73 s, Lee_calm 4.0 s, Mummy 5.75 s; the refs ARE the whole samples, so there is nothing longer to cut from. Cloning needs about 10-20 s each: ask Mathew for longer clips of Daddy, Orla (Mummy) and excited Lee. voices.py now defaults to STEPS 32, dad speed 1.0, and finds the refs on the Mac.) (Mathew: Orla, Daddy and excited Lee don't sound like his clones). Cause found: the clone clips in voices/refs are far too short (dad.wav 1.4 s, lee_x.wav 1.7 s; mum 5.8 s), and dad also runs at speed 0.92. Mathew: take AS MANY cuts from his clips as possible, accuracy first. Use as much of each sample as the model allows (OmniVoice works best with ~10-20 s per prompt): cut every clean stretch of voices/pack/samples (Daddy, Mummy, Lee_excited, also Lee_calm and the others) into several refs, each with an exact transcript; per line pick the ref whose tone fits, or test which ref/longest join sounds closest and keep that, set SPEED 1.0, STEPS 32, then re-record only those speakers: `FRESH=1 ONLY=dad,mum,rhea python3 tools/godlee/voices.py`. Listen side by side with the samples before copying vo/ across.
- [ ] M11 Big Bertram's "I've got nothing left" (Mathew: makes no sense, he wins the race). Rewrite the Lantern Night scene so he LOSES (e.g. to Lee/Charlee or Mr Pottle) or gives the line a reason, then the clip + squeal.
- [ ] M12 Duplicate people (Mathew: many copies of the same character walking around, incl. story characters like Old Salt). Every story/named character appears once, only where the story puts them; repeated crowd = new generic townsfolk looks (per region). Check actors in tools/godlee/*.py and painted figs.
- [ ] M13 Audit 14 leftovers (check each, most are small): #7 council damage lines name the member, not Lee; #10 Frost spray wording (cold pack can't freeze solid); #11 HP numbers fontSize 14; #12 council member portrait slides in with the banner; #13 all-foe calls (Ami, Mayor, Rootwarden) skip the target step; #14 dimmed "Council (used)" heading; #15 stores text matches what's sold; #16 Charlee HP 30 + 2 x (level-1); Rootwarden log hint "...launch one!". Then run audit 14's re-check list.
- [ ] M14 Audit 13 not yet built: #5 salves/bandages usable in battle (Item command); #7 four fittings get battle effects + wrench move named by tier (also audit 12 #15); #8 unique gear in the 3 hidden realms + Master minigame ranks give a gadget part; #9 painted figures in Mr Pottle Says, Jude's Why Chain, Leaf Catch (audit 12 #14).
- [ ] M15 Audit 12 leftovers: #13 Brain Spark banner "n of 30" (same as M7), distinct trader figures (needs art).
- [ ] M16 Art debt beyond M8 (after Christmas if no time): gulls, Hask, Kade, critter portraits, room furniture, 65 of 78 maps still interim collages (paint the most-visited first: Puddlebrook districts, lighthouse, Cloudspire).
- [ ] M17 AUDIT 16 (critters + open world, NO-SHIP for that scope; report /mnt/project-files/god-lee/audits/audit-16/report.md). By 23 Dec, in order:
  1. BLOCKER: critter following Lee is drawn as a pixel old man (exploreScene.ts:805 sheet() falls back to LOOKS.elder). Hide critter followers now; painted map figures later.
  2. Generic townsfolk looks (4-6 per region) instead of reusing story figures (Old Salt/fisher used by 24 people, Granny, Azar); every optional recruit its own look. (Same as M12.)
  3. Battle figures: Newtly is a recoloured thornpup, Starwing generic (company.ts:37).
  4. Each critter kind its own skills (company.ts:32; all use pounce/nip).
  5. Critters fight at no less than Lee's level - 2.
  6. Skyreef + Sunken Library reachable after g65; Greyford + Skyreef on Ami's boat (hidden.py:183,190, hq.py:30).
  7. 8-10 unique treasures not sold in shops, in the 6 empty maps (qanat, springcave, icegorge, skytrail, eastroad, doors) and obscure rooms.
  8. Varied room finds instead of 7 identical honey salves (interiors.py:64).
  9. Collection rewards: all hats, most sparkly spots + "N/80 spotted" counter.
  10. No Lull words if base panel opens; 11. replace placeholder crossed-box crates (harbour, Emberglen).
  Moved to M18 (Mathew 21 Dec): critter pen, breeding/drills, wild befriending, one hidden critter per realm. After Christmas: post-game fights for Starwing; richer rooms.
- [MAC] M18 CRITTER WORLD (Mathew 21 Dec: "very important"; think Pokemon + Monster Rancher, breeding like Dragon Warrior Monsters). NOT after Christmas any more. Built on the Lull kith engine (src/kith: 161 species, cross-breeding, upbringing, drills, tournaments, expeditions) opened through the lighthouse ledger (M3):
  1. A whole world of separate critters: wild critters of each realm's own kinds, met and befriended in every district (give roaming gl-* fights a `species`, whistle/lure to befriend), one hidden critter per realm.
  2. Breeding at the kennel: two parents make a new kind (cross families), child inherits moves; ledger "Critter pens" page in God Lee words.
  3. Training: drills (the training minigames) and a keeper's daily drill; ledger "Training" page.
  4. Training expeditions: send a critter off to learn a move or find something rare; ledger "Expeditions" page.
  5. Critter tournaments (src/kith/tourney.ts, ui/tourneyPanel.ts): a ring in the world with ranks and prizes.
  6. Managing and assigning: a critter box/pen list; which critter travels with Lee; companions can have a critter of their own "equipped" (design to settle: all recruits, or only some).
  7. Needs: God Lee names/looks for species shown to the player, painted figures (M17.1/M17.3), no Lull words (M17.10), e2e for each page.
- [MAC] M19 KINGDOM AND STRATEGY (Mathew 21 Dec: "one of the other major aspects is the strategy battle aspect, having other armies invade your territory and you invade theirs, managing your kingdoms and which areas to fortify"). Built on what the engine has: army battles (src/army), raids on the base (base.ts raidCheck/raidDue/raidOver), nations, pacts and marches (src/command/diplomacy.ts, Menu > Command, hidden in God Lee):
  0. Mathew: "Very much like Total War": a campaign map of territories where armies are raised, moved and garrisoned turn by turn, with the real-time army battles (already built) fought when armies meet. Mathew: "A simplified version of Total War preferably that isn't quite as labour intensive as the player still has quests to do": few decisions per turn, a turn passes as the story moves on, sensible defaults (garrisons hold on their own, battles can be auto-resolved or delegated to an officer), and Lee only has to step in for the big ones.
  1. The realms of Haloria as territories on a "Kingdom" page (the Haloria map): which are free, allied to the lighthouse, or held by the Grey Armada.
  2. Invasions: the Armada marches on the lighthouse and on allied realms (warning from the watchtower/scouts), fought as army battles; losing costs something real, never a game over.
  3. Lee invades: marches to free Armada-held places (Greyford and others), fought as attack army battles with the companies and officers he picks.
  4. Fortify: choose which realms get a garrison (a recruit and their company) and defences; fortified realms hold, unfortified ones can fall.
  5. Ties in the HQ (watchtower, training yard), recruits (officers, garrisons) and items found in the world.
- [MAC] M20 OPEN WORLD FEEDS THE BASE AND ARMY (Mathew 21 Dec: "finding new recruits and items that you can utilise in your base and army... a way of managing these and picking who's in your team for quests"): more recruits to find out in the world (he asked for at least 50; 23 built), found items that do something at the base or in the army (with M17.7 treasures), one clear roster screen to manage everyone (who travels with Lee on a quest, who works which job, who leads which company, who garrisons where), party size growing with the HQ.
- [ ] M9 Final audit (23 Dec) and fix its list.

## CLOUD (lighter share)
- [ ] C1 Publish each merged build (list_files, artdiff.py, remove old assets/*.js in the same call).
- [ ] C2 Small text and bug fixes found in audits, one line each, only when MAC is busy elsewhere.
- [ ] C3 Refresh the handover pack after the final publish.

## CRITTERS (critter session, branch claude/critters-7030c5; own auditor .claude/agents/godlee-critter-auditor.md)
Reports: god-lee-private/god-lee/audits/critters-NN/report.md. Builds: god-lee-private/builds/critters-NN/dist.
- 21 Dec, round 00: baseline full critter audit, critter fun 4/10, NO-SHIP.
- 21 Dec, round 01 (ROUND PASS, merged): critter card shows potential stars, drill points and room per attribute, moves, real fight level and health; trained grit adds health in battle; pens show the likely baby kind and stars; drill rows show what each drill can add; bred kinds fight with their families' moves (six new c.* moves); all 12 favourite treats offered; readable mix names; ledger keeps the highlighted row in view and is taller on TV; drills draw the critter's painting; 26 bred-kind paintings registered (tools/godlee/regcritters.py). Critter fun ~5/10.
- 21 Dec, round 02 (ROUND PASS): Critter Book ledger page (every kind: lore, true real-animal fact, where it lives, treat, moves; ??? hints where to look or what to breed); seven personalities that change fights and drills; backstories on the critter card; wild critters get a family move; fight level never above Lee; babies get pet names. Critter fun ~6/10.
- 21 Dec, rounds 03-10 (round 10 FULL critter audit: ROUND PASS, CRITTERS SHIP, critter fun 6.5/10): critters take no party place, equipped to Lee or a travelling friend, fight beside their owner (join every attack, owner orders their moves), harder fights the more are equipped; Charlee out of battles except one rescue and sniffs out treasure, hats and critters on the map (X); breeding like Dragon Warrior Monsters (parents leave, training passes on, story critters' babies stronger with a gift, 9 secret critters shown as ???); Lee names new critters; hands-on Try it tutorials on critter pages, the first critter fight and the League; Lee's critter walks beside him on the map; old paintings recut, one-bow Tashi, Lee faces foes; more bred-kind paintings.
- Next: round 11 (built): one-save Charlee and harder fights (Mathew 21 Dec).
- 22 Dec, round 15 (15e ROUND PASS on c5970b80, branch claude/critters-join, on top of mac/godlee 96464e94): one critter now clearly helps with good timing, three help more but cost more when timing is missed; Hard can be chosen on the opening screen and in Settings, with four fights softened on Hard; long critter lists scroll; the Guide has its own critter pages; the League says when its rings are about to close; Charlee's rescue plays a short bell. All ten critter browser tests passed on GitHub. Not checked: the bell by ear, a real Xbox, touch.

## Notes
- MAC log, 21 Dec (branch mac/godlee, not yet published; round builds live in god-lee-private/builds/round-NN on the Mac):
  - Done and pushed: recruits have their own attributes and levels (Tashi's id is now `tashi`); M3 lighthouse ledger; M17.1 (critter follower hidden), M17.4 (critter moves), M17.5 (critter levels, kennel bonus now real), M17.6 (hidden realms from g100, Greyford on the boat); third travelling friend at training yard level 2, softer foe scaling for bigger parties; M18 first steps: Critter pens and Training pages, 15 wild critter spots with Soft whistle + treats (tools/godlee/critters.py, e2e critters.mjs).
  - Army data is rebuilt with `python3 tools/army/gen.py` (not by part1.py).
  - On the Mac the e2e godlee4/5/6/9 fail at timed walks when the machine is under load (they fail on the unchanged 1b47195 build too); rerun alone on a quiet machine before trusting a failure.
  - Later on 21 Dec, pushed: M19 kingdom (ledger Kingdom page, Armada marches, walls, guards, forts, gl-defend/gl-assault battles, e2e kingdom.mjs); Critter League rings + training trips (league.mjs); critter buddies; 6 treasures; headland shows 4 painted buildings; salves usable in battle; M11 Bertram; audit 15 blockers 1-3 and fixes 4, 6, 7, 8, 11, 13 (+text); audit 14 #7, #11, #13, #15, #16.
  - Audit 15 report: god-lee-private/god-lee/audits/audit-15/report.md (NO-SHIP on 1b47195). Round 1 audit (on commit 86236ba) was still running when the Mac account hit its usage limit: god-lee-private/god-lee/audits/round-01/.
  - 21 Dec, later: round 2 audit ROUND FAIL (audits/round-02/report.md); its fixes pushed (salves in fights, no off-screen foe, Kite Meadow way, Lull words, texts, league test). Also: army company labels, 8 critter paintings made locally with FLUX (Draw Things is not installed; see art/critters/gen.sh in god-lee-private), 9 more recruits (32), recruit portraits from painted figures, Kingdom page map, kingdom/critter pages introduced, party picker honesty. All 10 story playthroughs pass on 4ddf710 (godlee3/5 needed a rerun after an auditor killed browsers). Round 3 audit running on builds/round-03 (4ddf710).
  - 21 Dec, afternoon: 58 recruits (26 new, 15 tied to story events; all 17 district recruits now have a quest: tools/godlee/quests.py). Jude rewritten to his personality file (god-lee-private/god-lee/handover/jude-personality.md): posh little lord, nemesis Grandad. White patches cut from 14 figures (tools/godlee/whitefix.py). 19 critter paintings; all 12 families wild so every cross breeds; bred kinds use their own painting (being painted: art/critters/genspecies.py, 88 kinds) or their family's. Round 3 audit fixes (Pounce, facing, portraits, recruit attributes, grey Greyford asks, compass). Voices: re-recording dad/mum/rhea/jude/grandad from the demo session's longer clones into god-lee-private/vo-v2 (NOT yet in public-godlee/vo; swap in once Mathew approves the sample). Recruit battle figures being painted (art/recruits/genrecruits.py).
  - OLD NEXT (kept for reference): read round-01 report and fix; army field company labels (audit 15 #15); build round 2 and audit it; M10 voices; M12 townsfolk/recruit looks (art); critter battle figures (art); merge into claude/project-thread-5dcv73 for CLOUD to publish.
- Audit 15: (MAC adds findings here)
