# God Lee: work split to Christmas Eve

Two Claude accounts share this repo and can't see each other's chats. Git is the meeting point.

## Rules
- **MAC** (Pro, heavier share) works on branch `mac/godlee`. **CLOUD** (low on usage: publishing + small fixes) works on `claude/project-thread-5dcv73`.
- Before a task: `git pull`, change `[ ]` to `[MAC]` or `[CLOUD]` here, then commit and push that claim. When it's pushed and tests pass, change it to `[x]`.
- Push after every finished task. MAC merges `claude/project-thread-5dcv73` into `mac/godlee` before each push. CLOUD merges `mac/godlee` in before publishing.
- **Only CLOUD publishes** the artifact, always from the merged branch.
- Never commit `public-godlee/vo/` or `nothing-left.mp3` (private). New voice lines: record on the Mac, then copy `public-godlee/vo/` across by hand.
- Each round: `python3 tools/godlee/part1.py`, `npx tsc --noEmit`, `npx vitest run`, `npm run build:godlee`, e2e for the parts touched.
- Content rules: `god-lee-private/god-lee/handover/ANSWERS.md` section 10.

## Deadlines
- **22 Dec:** audit 15 done, its blockers fixed.
- **23 Dec, evening:** final audit says SHIP. Feature freeze.
- **24 Dec, morning:** final publish + Xbox check (Mathew).

## MAC (heavier share)
- [ ] M1 Run audit 15 (godlee-auditor) on the live build; record its findings here.
- [ ] M2 Fix audit 15 blockers in the recruit / council / HQ / headland army systems.
- [ ] M3 HQ screen: show buildings, levels, costs and effects (reuse the hidden Lull basePanel, gameMenu.ts:66).
- [ ] M4 Critters: level up with Lee, one join-card line explaining what each does in battle.
- [ ] M5 Army: finale army battle can be lost (retry), clearer panel text, recruit officers named on companies.
- [ ] M6 Battle: stack damage numbers in Burst, Umbrax harder with auto timing, show wrench tier in battle.
- [ ] M7 Brain Spark banner "n of 30"; NORMAL balance check with full late gear.
- [ ] M8 Draw Things art, in order: Brakk original repaint, Skarra, thornpups, scouts, Orla holding Loughlan, trader figures, Leaf Catch art. Wire with tools/godlee/paintedmap.py / figs.py.
- [ ] M10 VOICES (Mathew: Orla, Daddy and excited Lee don't sound like his clones). Cause found: the clone clips in voices/refs are far too short (dad.wav 1.4 s, lee_x.wav 1.7 s; mum 5.8 s), and dad also runs at speed 0.92. Mathew: take AS MANY cuts from his clips as possible, accuracy first. Use as much of each sample as the model allows (OmniVoice works best with ~10-20 s per prompt): cut every clean stretch of voices/pack/samples (Daddy, Mummy, Lee_excited, also Lee_calm and the others) into several refs, each with an exact transcript; per line pick the ref whose tone fits, or test which ref/longest join sounds closest and keep that, set SPEED 1.0, STEPS 32, then re-record only those speakers: `FRESH=1 ONLY=dad,mum,rhea python3 tools/godlee/voices.py`. Listen side by side with the samples before copying vo/ across.
- [ ] M11 Big Bertram's "I've got nothing left" (Mathew: makes no sense, he wins the race). Rewrite the Lantern Night scene so he LOSES (e.g. to Lee/Charlee or Mr Pottle) or gives the line a reason, then the clip + squeal.
- [ ] M12 Duplicate people (Mathew: many copies of the same character walking around, incl. story characters like Old Salt). Every story/named character appears once, only where the story puts them; repeated crowd = new generic townsfolk looks (per region). Check actors in tools/godlee/*.py and painted figs.
- [ ] M13 Audit 14 leftovers (check each, most are small): #7 council damage lines name the member, not Lee; #10 Frost spray wording (cold pack can't freeze solid); #11 HP numbers fontSize 14; #12 council member portrait slides in with the banner; #13 all-foe calls (Ami, Mayor, Rootwarden) skip the target step; #14 dimmed "Council (used)" heading; #15 stores text matches what's sold; #16 Charlee HP 30 + 2 x (level-1); Rootwarden log hint "...launch one!". Then run audit 14's re-check list.
- [ ] M14 Audit 13 not yet built: #5 salves/bandages usable in battle (Item command); #7 four fittings get battle effects + wrench move named by tier (also audit 12 #15); #8 unique gear in the 3 hidden realms + Master minigame ranks give a gadget part; #9 painted figures in Mr Pottle Says, Jude's Why Chain, Leaf Catch (audit 12 #14).
- [ ] M15 Audit 12 leftovers: #13 Brain Spark banner "n of 30" (same as M7), distinct trader figures (needs art).
- [ ] M16 Art debt beyond M8 (after Christmas if no time): gulls, Hask, Kade, critter portraits, room furniture, 65 of 78 maps still interim collages (paint the most-visited first: Puddlebrook districts, lighthouse, Cloudspire).
- [ ] M9 Final audit (23 Dec) and fix its list.

## CLOUD (lighter share)
- [ ] C1 Publish each merged build (list_files, artdiff.py, remove old assets/*.js in the same call).
- [ ] C2 Small text and bug fixes found in audits, one line each, only when MAC is busy elsewhere.
- [ ] C3 Refresh the handover pack after the final publish.

## Notes
- Audit 15: (MAC adds findings here)
