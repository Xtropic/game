import { ensureSpecies } from "../kith/kith";
import { EDITION } from "../edition/edition";
import type { Kith } from "../kith/kith";
// Saves: versioned JSON in slots. Storage is injected so tests can run without a browser.
export interface KV { getItem(k: string): string | null; setItem(k: string, v: string): void; removeItem(k: string): void; }

export const SAVE_VERSION = 4;
export const SLOTS = ["auto", "1", "2", "3"] as const;
export type Slot = (typeof SLOTS)[number];

export interface SaveData {
  version: number;
  savedAt: string;
  playSeconds: number;
  place: { map: string; x: number; y: number; facing: "up" | "down" | "left" | "right" };
  flags: Record<string, boolean | number | string>;
  /** Each character's level and experience toward the next level. */
  party: Record<string, { level: number; xp: number }>;
  /** Each character's keepsake weapon tier, branch and fittings. */
  gear: Record<string, { tier: number; branch?: string; work?: string; charm?: string }>;
  coin: number;
  /** Owned kith, with how they have been raised (habits) and what it has done to them (shaped). */
  kith: Record<string, Kith>;
}

export interface SaveSummary { slot: Slot; savedAt: string; playSeconds: number; map: string; }

/** Upgrades older save files step by step. Add a case for every SAVE_VERSION bump. */
export function migrate(raw: { version?: number } & Record<string, unknown>): SaveData {
  const d = { ...raw } as Record<string, unknown>;
  const v = typeof d.version === "number" ? d.version : 0;
  if (v > SAVE_VERSION) throw new Error(`Save is from a newer version (${v})`);
  if (v < 1) { d.flags = d.flags ?? {}; d.playSeconds = d.playSeconds ?? 0; d.version = 1; }
  if ((d.version as number) < 2) { d.party = {}; d.version = 2; }
  if ((d.version as number) < 3) { d.gear = {}; d.coin = 0; d.version = 3; }
  if ((d.version as number) < 4) { d.kith = {}; d.version = 4; } // the game adds Ash when a save has none
  for (const k of Object.values((d.kith ?? {}) as Record<string, { species?: string }>)) if (k?.species) ensureSpecies(k.species); // bred mixes are made again
  return d as unknown as SaveData;
}

export class SaveStore {
  constructor(private kv: KV, private prefix = EDITION === "godlee" ? "godlee.save." : "lull.save.") {}

  /** True when the last write didn't reach storage. */
  failed = false;
  write(slot: Slot, data: Omit<SaveData, "version" | "savedAt">, now = new Date()): SaveData {
    const full: SaveData = { ...data, version: SAVE_VERSION, savedAt: now.toISOString() };
    try { this.kv.setItem(this.prefix + slot, JSON.stringify(full)); this.failed = false; } catch { this.failed = true; } // storage full or blocked: say so, don't crash
    return full;
  }

  read(slot: Slot): SaveData | null {
    const s = this.kv.getItem(this.prefix + slot);
    if (!s) return null;
    try { return migrate(JSON.parse(s)); } catch { return null; }
  }

  list(): SaveSummary[] {
    const out: SaveSummary[] = [];
    for (const slot of SLOTS) { const d = this.read(slot); if (d) out.push({ slot, savedAt: d.savedAt, playSeconds: d.playSeconds, map: d.place.map }); }
    return out;
  }

  /** A slot as text, for a backup file. */
  exportText(slot: Slot): string | null { return this.kv.getItem(this.prefix + slot); }

  /** Puts a backup file into a slot. Returns false (and changes nothing) if the text is not a save. */
  importText(slot: Slot, text: string): boolean {
    try {
      const d = migrate(JSON.parse(text));
      if (!d.place || typeof d.place.map !== "string" || typeof d.flags !== "object") return false;
      this.kv.setItem(this.prefix + slot, JSON.stringify(d));
      return true;
    } catch { return false; }
  }

  remove(slot: Slot): void { this.kv.removeItem(this.prefix + slot); }
}

/** In-memory storage, for tests and for browsers that block localStorage. */
export class MemoryKV implements KV {
  private m = new Map<string, string>();
  getItem(k: string) { return this.m.has(k) ? this.m.get(k)! : null; }
  setItem(k: string, v: string) { this.m.set(k, v); }
  removeItem(k: string) { this.m.delete(k); }
}

/** False when this browser won't keep saves (storage blocked): the title screen warns the player. */
export let storageOk = true;
export function browserKV(): KV {
  try { const t = "__lull_test"; localStorage.setItem(t, t); localStorage.removeItem(t); return localStorage; } catch { storageOk = false; return new MemoryKV(); }
}
