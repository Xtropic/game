// Player settings: sound levels, voices, text and battle speed, auto timing, always run. Kept in the browser
// (not in save files), so they carry across every save slot. The in-game menu changes them; whoever cares about
// a setting listens for changes.

export interface Settings {
  /** 0..1 */
  music: number;
  /** 0..1 */
  effects: number;
  /** 0..1 */
  voices: number;
  /** Multiplier on how fast lines without a recording type out. */
  textSpeed: number;
  /** Multiplier on battle animations (not on timing rings, which keep their real speed). */
  battleSpeed: number;
  /** Hits and braces land as "good" without pressing. */
  autoTiming: boolean;
  /** Battles choose each ally's move for them. */
  autoBattle: boolean;
  /** Run without holding Shift. */
  alwaysRun: boolean;
  /** Draw the world in 3D (off: the flat pixel-art view). */
  world3d: boolean;
  /** Phones and tablets: tilt the screen to walk (off: drag the on-screen stick). */
  tilt: boolean;
  /** Show a "How it works" card the first time each system turns up (the Guide keeps them either way). */
  tutorials: boolean;
  /** Short cinematic scenes at the story's big moments (each can be skipped). */
  cutscenes: boolean;
  /** A flash of the fighter and the move's name when a finisher, kith art or Call lands. */
  moveCutIns: boolean;
  /** God Lee: 0 Story, 1 Normal, 2 Hard (see setDifficulty in battle/rules.ts). */
  difficulty: number;
  /** Fewer particles and glows, for slower machines (the Xbox's browser). */
  reduceFx: boolean;
  /** How big the game is drawn: 0 = auto (bigger on a TV), else a multiplier (1 = as the browser lays it out). */
  screenSize: number;
  /** How far the picture is drawn in from the edges, in hundredths of the screen, for a TV that cuts its edges off. */
  screenEdges: number;
}

export const DEFAULTS: Settings = { music: 0.8, effects: 0.8, voices: 1, textSpeed: 1, battleSpeed: 1, autoTiming: false, autoBattle: false, alwaysRun: false, world3d: true, tilt: true, tutorials: true, cutscenes: true, moveCutIns: true, difficulty: 1, reduceFx: false, screenEdges: 0, screenSize: 0 };
export const SCREEN_SIZES = [0, 1, 1.25, 1.5, 1.75, 2];
export const SCREEN_EDGES = [0, 2, 3, 4, 5];
export const TEXT_SPEEDS = [0.6, 1, 1.6, 3];
export const BATTLE_SPEEDS = [1, 1.5, 2];

const KEY = "lull.settings", OLD_AUTO = "lull.autoTiming";

interface Store { getItem(k: string): string | null; setItem(k: string, v: string): void; }
const store = (): Store | null => { try { return localStorage; } catch { return null; } };

const clamp01 = (x: unknown, d: number): number => (typeof x === "number" && isFinite(x) ? Math.max(0, Math.min(1, x)) : d);
const oneOf = (x: unknown, list: number[], d: number): number => (typeof x === "number" && list.includes(x) ? x : d);

/** Reads settings, filling anything missing or broken with the defaults. */
export function parseSettings(raw: string | null, oldAuto: string | null = null): Settings {
  let o: Record<string, unknown> = {};
  try { o = raw ? JSON.parse(raw) : {}; } catch { o = {}; }
  if (typeof o !== "object" || !o) o = {};
  return {
    music: clamp01(o.music, DEFAULTS.music), effects: clamp01(o.effects, DEFAULTS.effects), voices: clamp01(o.voices, DEFAULTS.voices),
    textSpeed: oneOf(o.textSpeed, TEXT_SPEEDS, DEFAULTS.textSpeed), battleSpeed: oneOf(o.battleSpeed, BATTLE_SPEEDS, DEFAULTS.battleSpeed),
    autoTiming: typeof o.autoTiming === "boolean" ? o.autoTiming : oldAuto === "1",
    autoBattle: typeof o.autoBattle === "boolean" ? o.autoBattle : DEFAULTS.autoBattle,
    alwaysRun: typeof o.alwaysRun === "boolean" ? o.alwaysRun : DEFAULTS.alwaysRun,
    world3d: typeof o.world3d === "boolean" ? o.world3d : DEFAULTS.world3d,
    tilt: typeof o.tilt === "boolean" ? o.tilt : DEFAULTS.tilt,
    tutorials: typeof o.tutorials === "boolean" ? o.tutorials : DEFAULTS.tutorials,
    cutscenes: typeof o.cutscenes === "boolean" ? o.cutscenes : DEFAULTS.cutscenes,
    moveCutIns: typeof o.moveCutIns === "boolean" ? o.moveCutIns : DEFAULTS.moveCutIns,
    difficulty: o.difficulty === 0 || o.difficulty === 1 || o.difficulty === 2 ? o.difficulty : DEFAULTS.difficulty,
    reduceFx: typeof o.reduceFx === "boolean" ? o.reduceFx : DEFAULTS.reduceFx,
    screenSize: oneOf(o.screenSize, SCREEN_SIZES, DEFAULTS.screenSize),
    screenEdges: oneOf(o.screenEdges, SCREEN_EDGES, DEFAULTS.screenEdges),
  };
}

class SettingsStore {
  value: Settings;
  private listeners: ((s: Settings) => void)[] = [];
  constructor() { const s = store(); this.value = parseSettings(s?.getItem(KEY) ?? null, s?.getItem(OLD_AUTO) ?? null); }
  get<K extends keyof Settings>(k: K): Settings[K] { return this.value[k]; }
  set<K extends keyof Settings>(k: K, v: Settings[K]): void {
    this.value = { ...this.value, [k]: v };
    const s = store();
    try { s?.setItem(KEY, JSON.stringify(this.value)); if (k === "autoTiming") s?.setItem(OLD_AUTO, v ? "1" : "0"); } catch { /* storage may be blocked */ }
    for (const l of this.listeners) l(this.value);
  }
  /** Keeps a second copy beside the saves, and starts from it if the first is gone. */
  copy(kv: Store): void {
    const k = "godlee.save.settings", s = store();
    let mine: string | null = null; try { mine = s?.getItem(KEY) ?? null; } catch { /* blocked */ }
    const kept = kv.getItem(k); if (!mine && kept) this.value = parseSettings(kept, null);
    this.onChange((v) => { try { kv.setItem(k, JSON.stringify(v)); } catch { /* nowhere to keep it */ } });
  }
  onChange(fn: (s: Settings) => void): void { this.listeners.push(fn); }
}

export const settings = new SettingsStore();
