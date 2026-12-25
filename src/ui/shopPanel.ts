// A stall in one of the larger towns (data/towns/shops.json): a list of wares, items and fittings, bought with coin.
// Up/Down move, Enter buys one, Esc closes. All tappable.
import { device } from "../core/device";
import { readable, safe, sofa } from "./safe";
import { GODLEE } from "../edition/edition";
import { Container, Graphics, Text } from "pixi.js";
import type { Game } from "../core/game";
import { keyFor, padState, type Input } from "../core/input";
import data from "../../data/towns/shops.json";
import { ITEMS, owned } from "../gear/items";
import { FITTINGS, KEEPSAKES, MASTERWORK, TIERS, fittingSummary, weaponName, type Loadout } from "../gear/weapons";
import { sfx } from "../audio/music";
import { priceAt } from "../command/diplomacy";

export interface Shop { name: string; note: string; wares: [string, number][]; }
export const SHOPS = data.shops as unknown as Record<string, Shop>;

const serif = (size: number, fill: string, bold = false) => ({ fontFamily: "Georgia, serif", fontSize: size, fill, fontWeight: bold ? ("bold" as const) : ("normal" as const) });
const GOLD = 0xe0c070, INK = 0x14100c, SEL = 0x3a2c18;

/** God Lee: "up:N" or "up:N:branch" wares rebuild Lee's wrench to tier N (his keepsake is "rhea"). */
const upgrade = (id: string): { tier: number; branch?: string } | null => { const m = id.match(/^up:(\d)(?::(\w+))?$/); return m ? { tier: Number(m[1]), branch: m[2] } : null; };
export function wareInfo(id: string): { name: string; text: string } {
  const up = upgrade(id);
  if (up) {
    const b = up.branch ? KEEPSAKES.rhea?.branches.find((x) => x.id === up.branch) : undefined, t = TIERS[up.tier];
    const l: Loadout = { tier: up.tier, branch: up.branch };
    return { name: `Wrench upgrade: ${b ? b.name : t.name}`, text: `Lee rebuilds his big wrench into ${weaponName("rhea", l)}. ${b ? `${b.note}.` : "Every hit lands a bit harder."}${up.tier >= MASTERWORK ? " Pick one kind: you can't have both." : ""}` };
  }
  const it = ITEMS[id]; if (it) return { name: it.name, text: it.text };
  const f = FITTINGS[id]; if (f) return { name: f.name, text: `${GODLEE ? ({ work: "A gadget part for Lee's wrench", charm: "A lucky charm", outfit: "An outfit for Lee to wear" } as const)[f.slot] : "A fitting for a weapon"}: ${fittingSummary(f)}.${f.note ? ` ${f.note}` : ""}` };
  return { name: id, text: "" };
}

/** Buys one; returns false if the coin isn't there. */
export function buy(game: { coin: number; flags: Record<string, boolean | number | string>; gear?: Record<string, Loadout> }, id: string, price: number): boolean {
  if (game.coin < price) return false;
  const up = upgrade(id);
  if (up && game.gear) { const l = game.gear.rhea ?? { tier: 0 }; if (l.tier !== up.tier - 1) return false; game.coin -= price; game.gear.rhea = { ...l, tier: up.tier, branch: l.branch ?? up.branch }; return true; }
  game.coin -= price; game.flags[`have.${id}`] = owned(game.flags, id) + 1; return true;
}

export class ShopPanel {
  readonly view = new Container();
  open = false;
  private game!: Game;
  private shop!: Shop;
  private id = "";
  private i = 0;
  private msg = "";
  private w = 800;
  private h = 600;

  constructor() { this.view.visible = false; }
  show(game: Game, id: string, w: number, h: number): void {
    const s = SHOPS[id]; if (!s) return;
    this.game = game; this.shop = s; this.id = id; this.w = w; this.h = h; this.i = 0; this.msg = ""; this.open = true; this.view.visible = true; sfx.bump(); this.draw();
  }
  close(): void { this.open = false; this.view.visible = false; this.view.removeChildren().forEach((c) => c.destroy({ children: true })); }
  resize(w: number, h: number): void { this.w = w; this.h = h; if (this.open) this.draw(); }

  update(inp: Input): boolean {
    if (!this.open) return false;
    if (inp.wasPressed("menu") || inp.wasPressed("cancel")) { this.close(); return false; }
    const n = this.shop.wares.length;
    if (inp.wasPressed("up")) this.i = (this.i + n - 1) % n;
    else if (inp.wasPressed("down")) this.i = (this.i + 1) % n;
    else if (inp.wasPressed("confirm")) this.buyNow();
    else return true;
    this.draw(); return true;
  }

  /** Why an upgrade can't be bought yet, or "" if it can. */
  private upBlock(id: string): string {
    const up = upgrade(id); if (!up) return GODLEE && FITTINGS[id] && owned(this.game.flags, id) > 0 ? "Lee has one of these already. Fit it in Menu > Gear." : "";
    const t = (this.game.gear.rhea ?? { tier: 0 }).tier, kind = this.game.gear.rhea?.branch;
    if (GODLEE && t >= up.tier && up.branch && kind && kind !== up.branch) return "Lee picked the other kind for his wrench.";
    if (t >= up.tier) return "Done: the wrench is already this good or better.";
    if (t < up.tier - 1) return `Needs the ${TIERS[up.tier - 1].name} upgrade first${this.shop.wares.some(([w]) => w.startsWith(`up:${up.tier - 1}`)) ? " (it's on this list too)" : " (from an earlier town)"}.`;
    return "";
  }

  private buyNow(): void {
    const [id, list] = this.shop.wares[this.i], price = priceAt(this.game.flags, this.id, list);
    const block = this.upBlock(id); if (block) { this.msg = block; sfx.bump(); return; }
    if (buy(this.game, id, price)) { this.msg = upgrade(id) ? `Done! It's ${weaponName("rhea", this.game.gear.rhea)} now.` : FITTINGS[id] ? `Bought: ${wareInfo(id).name}. Fit it in Menu > Gear.` : `Bought: ${wareInfo(id).name}. In the pack now.`; if (upgrade(id)) sfx.quest(); else sfx.pickup(); }
    else this.msg = `Not enough coin: it costs ${price}, you have ${this.game.coin}.`;
  }

  private text(s: string, x: number, y: number, size: number, fill: string, bold = false, wrap = 0): Text {
    size = readable(size);
    const t = new Text({ text: s, style: { ...serif(size, fill, bold), ...(wrap ? { wordWrap: true, wordWrapWidth: wrap } : {}) } });
    t.x = Math.round(x); t.y = Math.round(y); this.view.addChild(t); return t;
  }

  private draw(): void {
    this.view.removeChildren().forEach((c) => c.destroy({ children: true }));
    const w = this.w, h = this.h, far = sofa() && w > h, m = safe(w, h), W = Math.min(far ? 1000 : 720, w - 2 * m.x), H = Math.min(h > w ? 900 : far ? 640 : 520, h - 2 * m.y), x0 = Math.round((w - W) / 2), y0 = Math.round((h - H) / 2);
    const small = W < 560, fs = small ? (device.touch ? 14 : 13) : far ? 18 : 15, s = this.shop, g = this.game;
    const dim = new Graphics().rect(0, 0, w, h).fill({ color: 0, alpha: 0.6 }); dim.eventMode = "static"; this.view.addChild(dim);
    this.view.addChild(new Graphics().roundRect(x0, y0, W, H, 10).fill({ color: INK, alpha: 0.97 }).roundRect(x0, y0, W, H, 10).stroke({ color: GOLD, width: 2 }));
    this.text(s.name, x0 + 16, y0 + 12, fs + 6, "#fff4dc", true);
    const coin = this.text(`Coin ${g.coin}`, 0, y0 + 16, fs + 1, "#e0c070", true); coin.x = x0 + W - coin.width - 16;
    let y = y0 + 16 + fs + 14;
    y += this.text(s.note, x0 + 16, y, fs - 1, "#bfae8e", false, W - 32).height + 10;
    const stack = W < 480 && h > w, listW = Math.round(stack ? W - 28 : small ? W * 0.5 : W * 0.46), rowH = Math.min(Math.max(fs + 20, device.taps ? 44 : 0), stack ? 99 : Math.floor((y0 + H - (device.taps ? 48 : far ? 58 : 42) - 6 - y) / Math.max(1, s.wares.length))), x = x0 + 14;
    const block0 = (id: string): boolean => this.upBlock(id).startsWith("Lee picked");
    s.wares.forEach(([id, list], k) => {
      const price = priceAt(g.flags, this.id, list);
      const on = k === this.i, ry = y + k * rowH, have = upgrade(id) ? 0 : owned(g.flags, id), done = !!upgrade(id) && this.upBlock(id).startsWith("Done");
      const box = new Graphics().roundRect(x, ry, listW, rowH - 4, 6).fill({ color: on ? SEL : 0x1c1610, alpha: on ? 1 : 0.6 });
      if (on) box.roundRect(x, ry, listW, rowH - 4, 6).stroke({ color: GOLD, width: 1 });
      box.eventMode = "static"; box.cursor = "pointer"; box.on("pointertap", () => { if (this.i === k) this.buyNow(); else this.i = k; this.draw(); });
      this.view.addChild(box);
      this.text(wareInfo(id).name, x + 10, ry + (rowH - 4 - fs * 1.2) / 2, fs, on ? "#fff4dc" : "#e8dcc0", on);
      const p = this.text(done ? "done" : block0(id) ? "not picked" : `${price}${have ? `  (have ${have})` : ""}`, 0, ry + (rowH - 4 - fs * 1.2) / 2 + 1, fs - 2, price > g.coin ? "#a07060" : "#e0c070"); p.x = x + listW - p.width - 10;
    });
    const [id, list] = s.wares[this.i], price = priceAt(g.flags, this.id, list), info = wareInfo(id), dx = stack ? x0 + 18 : x + listW + 18, dw = stack ? W - 36 : W - listW - 46;
    let dy = stack ? y + s.wares.length * rowH + 10 : y;
    dy += this.text(info.name, dx, dy, fs + 3, "#fff4dc", true, dw).height + 6;
    dy += this.text(info.text, dx, dy, fs - 1, "#d8ccb4", false, dw).height + 10;
    const block = this.upBlock(id);
    if (block) this.text(block, dx, dy, fs - 1, "#e8b8a0", false, dw); else this.text(g.coin >= price ? (device.taps ? `Tap it again to buy one for ${price} coin.` : `${keyFor("confirm")} to buy one for ${price} coin.`) : `Costs ${price} coin.`, dx, dy, fs - 1, g.coin >= price ? "#cfe8b0" : "#e8b8a0", false, dw);
    const fy = y0 + H - (device.taps ? 48 : far ? 58 : 42);
    this.view.addChild(new Graphics().rect(x0 + 12, fy - 4, W - 24, 1).fill({ color: GOLD, alpha: 0.4 }));
    if (this.msg) this.text(this.msg, x0 + 16, fy, fs, "#cfe8b0", false, W - (device.taps ? 140 : 32));
    if (device.taps) {
      const cb = new Graphics().roundRect(x0 + W - 112, fy + 6, 96, 34, 7).fill(0x2a2016).roundRect(x0 + W - 112, fy + 6, 96, 34, 7).stroke({ color: GOLD, width: 1 });
      cb.eventMode = "static"; cb.cursor = "pointer"; cb.on("pointertap", () => this.close()); this.view.addChild(cb);
      const ct = this.text("Close  ✕", 0, 0, 14, "#f0c060", true); ct.x = x0 + W - 112 + (96 - ct.width) / 2; ct.y = fy + 6 + (34 - ct.height) / 2; ct.eventMode = "none";
      return;
    }
    if (padState.used) { const k = this.text(`${keyFor("confirm")}: buy   ·   ${keyFor("cancel")}: leave the shop`, 0, fy + 28, 16, "#b8a888"); k.x = x0 + W - k.width - 16; return; }
    const keys = this.text(small ? `${keyFor("cancel")} closes` : `${keyFor("up")}/${keyFor("down")} choose · ${keyFor("confirm")} buys · ${keyFor("cancel")} closes`, 0, fy + 20, 12, "#8a7e68"); keys.x = x0 + W - keys.width - 16;
    const closeBtn = this.text("Close", x0 + 16, fy + 20, 12, "#e0c070", true); closeBtn.eventMode = "static"; closeBtn.cursor = "pointer"; closeBtn.on("pointertap", () => this.close());
  }
}
