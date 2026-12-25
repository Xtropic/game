import { townsBack } from "./edition/kingdom";
import { Game } from "./core/game";
import { SAVE_PREFIX, SaveStore } from "./core/save";
import { Vault } from "./core/vault";
import { ExploreScene } from "./world/exploreScene";
import { loadingCorner } from "./ui/loadingCorner";
import { BattleScene } from "./battle/battleScene";
import { DuelScene } from "./battle/duelScene";
import { ArmyScene } from "./army/armyScene";
import { drawPortrait, loadPortraits } from "./art/portraits";
import { loadBattleArt } from "./battle/painted";
import { castSheet, looksSheet } from "./art/gallery";
import { MAPS, STORY } from "./world/content";
import { bakeWorld } from "./art/worldTiles";
import { WorldMap } from "./world/map";
import { fromOldWorld } from "./world/oldWorld";
import { GuideScene } from "./guide/guideScene";
import { padState } from "./core/input";
import { TRACK_NAMES, attachSound, audio, menuSound, sfx } from "./audio/music";
import { settings, type Settings } from "./core/settings";
import { TouchControls } from "./core/touch";
import { device } from "./core/device";
import { TITLE } from "./edition/edition";
import { skinAllText } from "./edition/skinText";
import { applyEditionLooks } from "./edition/looks";
import { loadPaintedIndex } from "./world/painted";
import { preloadRecruitFaces } from "./ui/joinCard";
import { GODLEE } from "./edition/edition";
import { setupTv } from "./core/tv";
import { TitleScene, titleWanted } from "./ui/titleScene";

/** Tests drive the page with a clean slate each time: no copy of the saves, no timed saves. With ?title they see it all. */
const TESTING = navigator.webdriver && !location.search.includes("title");
/** The page's own short-term notes, which a sandboxed frame may refuse. */
const note = { take: (k: string): string | null => { try { const v = sessionStorage.getItem(k); sessionStorage.removeItem(k); return v; } catch { return null; } }, put: (k: string, v: string): void => { try { sessionStorage.setItem(k, v); } catch { /* fine */ } } };

async function boot(): Promise<void> {
  document.title = TITLE; skinAllText(); applyEditionLooks();
  device.attach(window);
  const vault = await Vault.open(SAVE_PREFIX, !TESTING);
  if (!TESTING) settings.copy(vault);
  if (GODLEE && !TESTING) new SaveStore(vault).startAfresh(device.tv);
  const game = new Game(vault);
  await game.init(document.getElementById("game")!);
  await Promise.all([game.voices.load(), loadPortraits(), loadBattleArt(), GODLEE ? loadPaintedIndex().then(() => preloadRecruitFaces()) : Promise.resolve()]);
  const saved = game.saves.read("auto");
  if (saved?.place.map === "ostrel") { const at = fromOldWorld(saved.place.x, saved.place.y, MAPS); if (at) saved.place = at; }
  const going = !!(saved && saved.flags.stage);
  if (saved && going) { game.playSeconds = saved.playSeconds; game.flags = { ...saved.flags }; game.party = { ...saved.party }; game.gear = { ...saved.gear }; game.coin = saved.coin; game.kith = { ...game.kith, ...saved.kith }; }
  if (GODLEE) townsBack(game.flags); // an older save may have towns the Armada captured
  game.flags.gid ??= String(Date.now()); // which game this is, so an older copy of it is known from a different game
  // opened twice: the tab left behind starts again from the newer save instead of writing over it
  const again = (): void => { if (vault.overtaken && !document.hidden) { game.leaving = true; location.reload(); } };
  vault.onOvertaken = again; document.addEventListener("visibilitychange", again); window.addEventListener("focus", again);
  // a place that's gone from the game (or won't open) puts Lee back in the village, with everything he has
  const home = GODLEE && going ? { map: "gl-puddlebrook" } : undefined;
  const skip = note.take("godlee.skipTitle");
  game.atTitle = GODLEE && titleWanted() && !skip && !going; // before the first scene, which saves as it opens
  let scene = new ExploreScene(STORY, MAPS, saved && going && MAPS[saved.place.map] ? saved.place : home);
  try { game.scenes.replace(scene); }
  catch (e) { if (!home) throw e; console.error(e); scene = new ExploreScene(STORY, MAPS, home); game.scenes.replace(scene); }
  // God Lee opens on a title screen: Continue, or New Game (which clears the autosave and starts from the shed)
  if (GODLEE) loadingCorner.hide(); else document.getElementById("loading")?.remove();
  if (GODLEE && titleWanted() && !skip) game.scenes.push(new TitleScene(going, () => { if (!going) scene.save("auto"); }, () => { game.leaving = true; game.saves.shelve(); note.put("godlee.skipTitle", "1"); loadingCorner.remember(false); void game.saves.settled().then(() => location.reload()); }));
  // phones and tablets: tilt (or a stick) to walk, A/B/Sing/Run buttons
  if ((TouchControls.wanted() && !device.tv) || location.search.includes("touch")) { game.touch = new TouchControls(game.input, () => scene.canWalk()); game.touch.attach(); }
  // sound: starts on the first press; N switches music, effects and voices on and off together
  attachSound(window); game.pads.onPress.push(() => audio.start());
  if (GODLEE) audio.start(); // straight away where the browser allows it (a new game loads the page afresh, and its first scene has music); otherwise the first press wakes it
  // Edge on an Xbox starts sound only after a click of its own pointer: a controller's buttons don't count there (Lee's Xbox, 24 December)
  if (GODLEE) {
    const box = document.createElement("div"); let shown = 0;
    box.style.cssText = "position:fixed;top:5vh;left:50%;transform:translateX(-50%);max-width:70vw;padding:1.6vh 2.4vh;font:3vh/1.4 Georgia,serif;color:#fff4dc;background:#1a120cf2;border:2px solid #d89a4a;border-radius:1.4vh;text-align:center;z-index:50";
    box.innerHTML = "<b>Turn the sound on</b><br>1. Hold the Menu button and turn game controls off.<br>2. Point at this box and press A once.<br>3. Hold Menu again and choose Use game controls.";
    setInterval(() => { if (padState.used && audio.blocked && shown < 90) { shown++; if (!box.isConnected) document.body.append(box); } else box.remove(); }, 1000); // a minute and a half at most, so it can't stay in the way
  }
  // every menu answers every press
  const menuUp = (): boolean => { const t = game.scenes.top; return t === scene ? scene.panelUp : t instanceof BattleScene ? t.mode === "menu" || t.mode === "target" || t.mode === "over" : t instanceof TitleScene || t instanceof DuelScene || t instanceof GuideScene || (t instanceof ArmyScene && t.phase === "over"); };
  let wasUp = false, wasPanel = false, asked = 0;
  if (GODLEE) { game.beforeStep = () => { wasUp = menuUp(); wasPanel = scene.panelUp; asked = audio.asked; }; game.afterStep = () => {
    if (game.scenes.top === scene && scene.panelUp !== wasPanel && asked === audio.asked) sfx.bump(); // a page opened or shut
    else menuSound(wasUp, asked, game.input);
  }; }
  document.addEventListener("visibilitychange", () => { if (document.hidden) game.voices.stop(); });
  // the Android app's Back button (android/): opens the menu on the open world, otherwise acts as Esc
  (window as unknown as { lullBack?: () => void }).lullBack = () => { const a = scene.backOpensMenu() ? "menu" : "cancel"; game.input.press(a); setTimeout(() => game.input.release(a), 90); };
  (window as unknown as { lullPause?: (away: boolean) => void }).lullPause = (away) => { audio.pauseFor(away); if (away) game.voices.stop(); };
  game.voices.muted = !audio.on;
  // settings from the menu: levels, voices, always run
  const apply = (s: Settings) => { audio.setLevels(s.music, s.effects); game.voices.volume = s.voices; if (s.voices <= 0) game.voices.stop(); game.input.runToggle = s.alwaysRun; };
  apply(settings.value); settings.onChange(apply);
  // screen size: bigger on a TV (Edge on Xbox) so words read from the sofa; the menu can change it
  const zoomNow = () => game.setZoom(settings.get("screenSize") || device.autoZoom(), settings.get("screenEdges"));
  zoomNow(); settings.onChange(zoomNow); window.addEventListener("resize", zoomNow);
  setupTv(game, scene, !!skip);
  // a controller picked up (or put down for the keyboard or a finger): redraw, so every prompt names the right buttons
  device.onChange(() => game.scenes.resize(game.width, game.height));
  audio.onChange((on) => { game.voices.muted = !on; if (!on) game.voices.stop(); scene.toast((on ? "Sound on" : "Sound off") + (padState.used ? "" : " (N)")); });
  let fight: BattleScene | null = null, rung: BattleScene | null = null;
  setInterval(() => {
    const top = [...game.scenes.all].reverse().find((s) => s.id !== "guide"); // the Guide keeps the music of whatever it's over
    // God Lee: a fight that ends says so, and the place's own music comes back while the result is on screen
    if (GODLEE && top instanceof BattleScene) fight = top;
    if (fight && fight !== rung && fight.mode === "over") { rung = fight; (fight.s.escaped ? sfx.door : fight.s.phase === "won" ? sfx.win : sfx.lose)(); } // heard even if the result was hurried past
    if (fight === rung && top !== fight) fight = rung = null;
    if (GODLEE && top === fight && fight?.mode === "over") return audio.track(scene.musicNow());
    if (GODLEE && top instanceof ArmyScene && top.phase === "over") return audio.track(scene.musicNow());
    audio.track(top instanceof DuelScene ? "duel" : top instanceof ArmyScene ? top.music : (top as { music?: string } | undefined)?.music ?? scene.musicNow());
  }, 300);
  // Saved without being asked: every half minute if anything has changed, and whenever the page is put away. Never in the middle
  // of a scene or a fight: those save when they end.
  if (!TESTING) {
    let last = "";
    const keep = (): void => {
      const d = scene.debug(); if (game.leaving || game.scenes.top !== scene || d.fading || d.busy || d.dialog || d.ended) return;
      const now = JSON.stringify([d.map, d.x, d.y, game.coin, game.gear, game.party, game.flags, game.kith]); if (now === last) return;
      last = now; scene.save("auto");
    };
    setInterval(() => { if (!document.hidden) keep(); }, 30_000);
    document.addEventListener("visibilitychange", () => { if (document.hidden) keep(); }); window.addEventListener("pagehide", keep);
  }
  // Test and debugging hook; read-only views plus the input object so automated tests can play.
  (window as unknown as { __lull: unknown }).__lull = { game, input: game.input, explore: () => scene.debug(), scene: () => scene, saves: () => game.saves.list(),
    battle: () => { const top = game.scenes.top; return top instanceof BattleScene ? top : null; },
    startBattle: (id: string) => scene.startBattle(id),
    duel: (id: string) => scene.duel(id, () => {}),
    armyState: () => { const top = game.scenes.top; return top instanceof ArmyScene ? { phase: top.phase, t: top.s.t, over: top.s.over, paused: top.paused, cos: top.s.cos.map((c) => `${c.id}:${c.state}:${Math.round(c.men)}:${c.x.toFixed(1)},${c.y.toFixed(1)}`) } : null; }, duelState: (foeGuard?: number) => { const top = game.scenes.top; if (top instanceof DuelScene && foeGuard != null) top.s.foe.guard = foeGuard; return top instanceof DuelScene ? { phase: top.phase, round: top.s.round, over: top.s.over, hero: top.s.hero.guard, foe: top.s.foe.guard } : null; },
    goto: (map: string, x: number, y: number) => scene.goto(map, x, y, undefined, () => {}),
    refresh: () => scene.refresh(),
    menu: () => scene.openMenu(), settings,
    sound: audio, tracks: TRACK_NAMES,
    looks: () => looksSheet(),
    cast: () => castSheet(),
    worldMap: (id = "land-cloudline") => bakeWorld(new WorldMap(MAPS[id])).toDataURL(),
    portrait: (id: string, size = 256, talk = 0) => { const c = document.createElement("canvas"); c.width = c.height = size; drawPortrait(c.getContext("2d")!, id, size, 0.5, talk, game.buildFor(id)); return c.toDataURL(); } };
}

// Never a black screen: if the game can't start, say so, and let any button have another go. Nothing saved is touched.
boot().catch((e) => {
  console.error(e);
  const d = document.createElement("div"); d.textContent = `The game couldn't start. Your saved game is safe. Press ${device.tv ? "A" : "A or Enter"} to try again.`;
  Object.assign(d.style, { position: "fixed", inset: "0", display: "grid", placeItems: "center", textAlign: "center", padding: "10%", background: "#0c0f12", color: "#fff4dc", font: "4vh Georgia, serif", zIndex: "90" });
  document.body.appendChild(d);
  const again = (): void => location.reload(); for (const ev of ["keydown", "pointerdown"]) addEventListener(ev, again);
  setInterval(() => { if ([...(navigator.getGamepads?.() ?? [])].some((p) => p?.buttons[0].pressed)) again(); }, 100);
});
