// An army battle: first the war council (who leads which company, which stratagem, what is known of their plan),
// then the field in real time. Click one of your companies, then the ground to move or one of theirs to attack.
// Space pauses, Tab picks the next company, T changes speed, H tells the chosen company to hold.
// With a controller (or the arrow keys) everything works without pointing: in the council the D-pad moves between
// the buttons and A presses one; on the field the stick moves a cursor over the ground, A on one of yours chooses it,
// A on the ground or on theirs sends the order; X pauses, RB / LB pick the next or last company, Y holds, LT speed.
import { GODLEE } from "../edition/edition";
import { RECRUIT } from "../edition/company";
import { keyFor, padState } from "../core/input";
import { device } from "../core/device";
import { DragScroll } from "../ui/scroll";
import { Container, Graphics, Text, type FederatedPointerEvent } from "pixi.js";
import type { Game } from "../core/game";
import type { Scene } from "../core/scene";
import { foeTheme, sfx } from "../audio/music";
import { openGuide, teach } from "../guide/guideScene";
import { PEOPLE, type Attrs } from "../cast/attributes";
import { KINDS, attackLimit, createArmy, give, live, orderDelay, planAhead, suggestOfficers, terrainAt, tick, type ArmyDef, type ArmyState, type Company, type Terrain } from "./army";
import { LOOKS, PLAIN, type Look } from "./looks";

export interface Officer { id: string; name: string; attrs: Attrs; }
type Phase = "intro" | "council" | "field" | "over";
const serif = (size: number, fill: string, bold = false) => ({ fontFamily: "Georgia, serif", fontSize: size, fill, fontWeight: bold ? ("bold" as const) : ("normal" as const) });
const OURS = 0x4a7ad0, THEIRS = 0xc04a3a;

export class ArmyScene implements Scene {
  readonly id = "army";
  /** The fight's music: in God Lee, the enemy's own theme (the Armada's war drums, the Spire's warden). */
  get music(): string { return foeTheme(this.def.id) ?? "war"; }
  readonly view = new Container();
  private game!: Game;
  s!: ArmyState;
  phase: Phase = "intro";
  private introAt = 0;
  private officerOf: Record<string, string>;
  private stratagem: string[];
  private field = new Container();
  private ground = new Graphics();
  private marks = new Graphics();
  private labels = new Container();
  private hud = new Container();
  private W = 800; private H = 600; private cell = 20; private ox = 0; private oy = 0;
  private sel: string | null = null;
  paused = false;
  private speed = 1;
  private logShown = "";
  private hudDirty = true;
  /** The war council scrolls with a drag on a small screen. */
  private councilScroll = new DragScroll();
  /** Buttons on screen now, for moving between them with a pad or keys; `fi` is the one with focus. */
  private focusables: { x: number; y: number; w: number; h: number; on: () => void; scrolls: boolean }[] = [];
  private fi = -1;
  /** The field cursor (in cells), driven by the stick or arrow keys; shown once they're used. */
  private cur = { x: 0, y: 0, on: false };
  private spaceAt = -1e9;
  private keys = (e: KeyboardEvent) => { if (this.phase !== "field" || this.game.scenes.top !== this) return; if (e.code === "Space") this.spaceAt = performance.now(); if (e.key === "+" || e.key === "=") this.setSpeed(Math.min(3, this.speed + 1)); else if (e.key === "-") this.setSpeed(Math.max(1, this.speed - 1)); else if (e.key === "h" || e.key === "H") this.hold(); };

  /** How many stratagems the council may pick (by rank). */
  private picks: number;
  constructor(private def: ArmyDef, private pool: Officer[], private hero: Officer, private onDone: (won: boolean, s: ArmyState) => void, private rng: () => number = Math.random, opts: { stratagems?: number } = {}) {
    this.officerOf = suggestOfficers(def, pool, hero.id);
    this.picks = Math.max(1, opts.stratagems ?? 1);
    this.stratagem = def.stratagems.slice(0, this.picks).map((x) => x.id);
  }

  enter(game: Game): void {
    this.game = game;
    const back = new Graphics(); back.eventMode = "static"; back.rect(0, 0, 4000, 4000).fill({ color: 0x0b0d10 });
    this.view.addChild(back, this.field, this.hud, this.coachBox);
    this.field.addChild(this.ground, this.marks, this.labels);
    this.field.eventMode = "static"; this.field.on("pointertap", (e: FederatedPointerEvent) => this.tap(e));
    window.addEventListener("keydown", this.keys);
    this.s = this.build();
  }
  exit(): void { window.removeEventListener("keydown", this.keys); this.councilScroll.destroy(); }

  private officers(): Record<string, { attrs: Attrs } | undefined> {
    const by = new Map([this.hero, ...this.pool].map((o) => [o.id, o]));
    return Object.fromEntries(Object.entries(this.officerOf).map(([c, id]) => [c, by.get(id)]));
  }
  private build(): ArmyState {
    const s = createArmy(this.def, this.officers(), this.stratagem, this.hero.attrs.wits);
    for (const c of s.cos) if (c.side === "ours") c.officer = this.officerOf[c.id];
    return s;
  }
  /** One pick: replaces the choice. Two or more: toggles, and the oldest choice drops off when there's no room. */
  private pickStratagem(id: string): void {
    if (this.picks <= 1) { this.stratagem = [id]; return; }
    if (this.stratagem.includes(id)) { if (this.stratagem.length > 1) this.stratagem = this.stratagem.filter((x) => x !== id); return; }
    this.stratagem = [...this.stratagem, id].slice(-this.picks);
  }
  private nameOf(id?: string): string { return id ? [this.hero, ...this.pool].find((o) => o.id === id)?.name ?? id : "a sergeant"; }

  resize(w: number, h: number): void {
    this.W = w; this.H = h;
    const rows = this.def.terrain.length, cols = this.def.terrain[0].length, side = w > h * 1.25 ? Math.min(300, w * 0.28) : 0, bottom = side ? 0 : Math.min(220, h * 0.34);
    this.cell = Math.max(8, Math.floor(Math.min((w - side - 16) / cols, (h - bottom - 16) / rows)));
    this.ox = Math.round((w - side - cols * this.cell) / 2); this.oy = Math.round((h - bottom - rows * this.cell) / 2);
    this.field.x = this.ox; this.field.y = this.oy;
    this.drawGround(); this.hudDirty = true;
  }

  // ---------------- council ----------------
  private cycleOfficer(cid: string): void {
    if (cid === this.def.ours[0].id || cid.startsWith("ally-")) return; // the hero leads their own company; allies bring their own captains
    const taken = new Set(Object.entries(this.officerOf).filter(([c]) => c !== cid).map(([, id]) => id));
    const opts = [undefined, ...this.pool.map((o) => o.id).filter((id) => !taken.has(id))];
    const i = opts.indexOf(this.officerOf[cid]); const next = opts[(i + 1) % opts.length];
    if (next) this.officerOf[cid] = next; else delete this.officerOf[cid];
    sfx.bump(); this.s = this.build(); this.hudDirty = true;
  }
  /** What your officers say about a stratagem, by their archetype. */
  private opinions(stId: string): string[] {
    const st = this.def.stratagems.find((x) => x.id === stId); if (!st?.opinions) return [];
    const by = new Map<string, string[]>();
    for (const id of new Set(Object.values(this.officerOf))) {
      const arch = PEOPLE[id]?.arch, line = arch && st.opinions[arch];
      if (line && id !== this.hero.id) by.set(line, [...(by.get(line) ?? []), this.nameOf(id)]);
    }
    const names = (n: string[]) => n.length > 1 ? `${n.slice(0, -1).join(", ")} and ${n[n.length - 1]}` : n[0];
    return [...by].map(([line, n]) => `${names(n)}: ${line}`).slice(0, 3);
  }

  // ---------------- field ----------------
  private setSpeed(n: number): void { this.speed = n; this.hudDirty = true; }
  private hold(): void { if (this.sel) { give(this.s, this.sel, { kind: "hold" }); this.hudDirty = true; } }
  private at(e: FederatedPointerEvent): [number, number] { const p = this.field.toLocal(e.global); return [p.x / this.cell, p.y / this.cell]; }
  private tap(e: FederatedPointerEvent): void { const [x, y] = this.at(e); this.tapAt(x, y); }
  /** A tap or the cursor's A at a point on the field (in cells): choose one of ours, or order the chosen one there. */
  private tapAt(x: number, y: number): void {
    if (this.phase !== "field") return;
    const hit = live(this.s).filter((c) => Math.hypot(c.x - x, c.y - y) < 1.4 && !(c.side === "theirs" && c.hidden)).sort((a, b) => Math.hypot(a.x - x, a.y - y) - Math.hypot(b.x - x, b.y - y))[0];
    if (hit?.side === "ours") { this.sel = hit.id; sfx.bump(); }
    else if (this.sel && hit) { this.ordered = true; const d = give(this.s, this.sel, { kind: "attack", target: hit.id }); this.say(`Order sent: attack ${hit.name}. It reaches them in ${d.toFixed(1)}s.`); sfx.choose(); }
    else if (this.sel) { if (!this.def.coach) this.ordered = true; const d = give(this.s, this.sel, { kind: "move", to: [x, y] }); this.say(`Order sent: move. It reaches them in ${d.toFixed(1)}s.`); sfx.choose(); }
    this.hudDirty = true; // (the drill counts only a charge at the scarecrows as its order)
  }
  private say(t: string): void { this.logShown = t; this.hudDirty = true; }

  /** The drill's prompts (def.coach): which step the player is on. */
  private coachBox = new Container(); private ordered = false; private pausedOnce = false;
  private drawCoach(): void {
    this.coachBox.removeChildren().forEach((x) => x.destroy({ children: true }));
    const c = this.def.coach; if (!c || this.phase === "intro" || this.phase === "over") return;
    if (this.phase === "field" && this.paused && this.ordered) this.pausedOnce = true;
    const line = this.phase === "council" ? c.council : !this.ordered ? c.order : !this.pausedOnce ? c.pause : this.paused ? c.done : "";
    if (!line) return; // drilled: the rest is theirs
    const btn = (k: string) => (k === "pause" ? (padState.used ? "press X" : device.taps ? "tap Pause" : "press Space") : padState.used ? "press A" : device.taps ? "tap them" : "press Enter");
    const text = `${c.by}: ${line.replace(/\{(pick|pause)\}/g, (_, k: string) => btn(k))}`;
    const fs = Math.max(16, Math.round(Math.min(this.W, this.H * 1.6) / 50)), w = Math.min(this.W - 24, fs * 32);
    const t = new Text({ text, style: { ...serif(fs, "#fff4dc", true), align: "center", wordWrap: true, wordWrapWidth: w - 28 } });
    const bh = t.height + 16, y0 = this.phase === "field" ? this.H - bh - 6 : 6, x0 = Math.max(6, this.phase === "field" ? this.ox + (this.def.terrain[0].length * this.cell - w) / 2 : (this.W - w) / 2); // on the field: under the ground, clear of the side panel
    t.anchor.set(0.5, 0); t.x = x0 + w / 2; t.y = y0 + 8;
    const g = new Graphics().roundRect(x0, y0, w, bh, 10).fill({ color: 0x14100c, alpha: 0.92 }).roundRect(x0, y0, w, bh, 10).stroke({ color: 0xe0c070, width: 2 });
    g.eventMode = "none"; t.eventMode = "none"; this.coachBox.addChild(g, t);
  }

  private taught = false;
  update(dt: number): void {
    const inp = this.game.input;
    if (!this.taught) { this.taught = true; if (teach(this.game, "army")) return; }
    if (inp.wasPressed("guide")) { openGuide(this.game, "army"); return; }
    if (this.phase === "intro") { if (inp.wasPressed("confirm")) this.next(); return; }
    if (this.phase === "council") { this.councilKeys(); return; }
    if (this.phase === "over") { if (inp.wasPressed("confirm")) this.finish(); return; }
    // the cursor: the stick or arrow keys move it over the field
    const a = inp.axis();
    if (a.x || a.y) {
      if (!this.cur.on) { const c = this.s.cos.find((q) => q.id === this.sel); this.cur = { x: c?.x ?? this.def.terrain[0].length / 2, y: c?.y ?? this.def.terrain.length / 2, on: true }; this.hudDirty = true; }
      const sp = (inp.isHeld("run") ? 22 : 11) * dt, cols = this.def.terrain[0].length, rows = this.def.terrain.length;
      this.cur.x = Math.max(0, Math.min(cols - 0.01, this.cur.x + a.x * sp)); this.cur.y = Math.max(0, Math.min(rows - 0.01, this.cur.y + a.y * sp));
    }
    if (inp.wasPressed("confirm") && performance.now() - this.spaceAt < 400) { this.paused = !this.paused; this.hudDirty = true; } // Space always pauses
    else if (inp.wasPressed("confirm")) { if (this.cur.on) this.tapAt(this.cur.x, this.cur.y); else { this.paused = !this.paused; this.hudDirty = true; } }
    if (inp.wasPressed("sing")) { this.paused = !this.paused; this.hudDirty = true; }
    if (inp.wasPressed("menu") || inp.wasPressed("ledger")) this.nextCompany(1);
    if (inp.wasPressed("notes")) this.nextCompany(-1);
    if (inp.wasPressed("timing")) this.setSpeed(this.speed % 3 + 1);
    if (inp.wasPressed("cancel")) { this.sel = null; this.hudDirty = true; }
    if (inp.wasPressed("company")) this.hold(); // Y on a pad: the chosen company holds
    if (this.paused) return;
    const n = this.s.log.length;
    for (let i = 0; i < this.speed; i++) tick(this.s, dt, this.rng);
    if (this.s.log.length > n) { this.say(this.s.log[this.s.log.length - 1]); sfx.hit(); }
    if (this.s.over) { this.phase = "over"; this.hudDirty = true; if (this.s.over === "won") sfx.win(); else sfx.lose(); }
    if (Math.floor(this.s.t * 4) !== Math.floor((this.s.t - dt * this.speed) * 4)) this.hudDirty = true;
  }
  /** Picks the next (or last) of your companies, and brings the cursor to it. */
  private nextCompany(d: number): void {
    const ours = live(this.s, "ours"); if (!ours.length) return;
    const i = ours.findIndex((c) => c.id === this.sel), c = ours[(i + d + ours.length) % ours.length];
    this.sel = c.id; if (this.cur.on) { this.cur.x = c.x; this.cur.y = c.y; } sfx.bump(); this.hudDirty = true;
  }
  /** The war council with a pad or keys: move between the buttons, A presses one. */
  private councilKeys(): void {
    const inp = this.game.input, n = this.focusables.length; if (!n) return;
    if (this.fi < 0 || this.fi >= n) this.fi = n - 1;
    const f = this.focusables[this.fi];
    if (inp.wasPressed("confirm")) { f.on(); this.hudDirty = true; return; }
    const dir = inp.wasPressed("up") ? "up" : inp.wasPressed("down") ? "down" : inp.wasPressed("left") ? "left" : inp.wasPressed("right") ? "right" : null;
    if (!dir) return;
    // the nearest button that way (by centres), so two columns work as they look
    const cx = f.x + f.w / 2, cy = f.y + f.h / 2;
    let best = -1, bestD = Infinity;
    this.focusables.forEach((o, i) => {
      if (i === this.fi) return;
      const ox = o.x + o.w / 2, oy = o.y + o.h / 2, dx = ox - cx, dy = oy - cy;
      const ok = dir === "up" ? dy < -4 : dir === "down" ? dy > 4 : dir === "left" ? dx < -4 : dx > 4; if (!ok) return;
      const d = dir === "up" || dir === "down" ? Math.abs(dy) + Math.abs(dx) * 2.5 : Math.abs(dx) + Math.abs(dy) * 2.5;
      if (d < bestD) { bestD = d; best = i; }
    });
    if (best < 0 && (dir === "up" || dir === "down")) best = (this.fi + (dir === "down" ? 1 : n - 1)) % n; // wrap round
    if (best >= 0) { this.fi = best; sfx.bump(); this.hudDirty = true; }
  }
  private next(): void { this.introAt++; if (this.introAt >= this.def.intro.length) this.phase = "council"; this.hudDirty = true; sfx.bump(); }
  private toField(): void { this.s = this.build(); this.phase = "field"; this.sel = this.def.ours[0].id; const c0 = this.s.cos.find((q) => q.id === this.sel); this.cur = { x: c0?.x ?? 0, y: c0?.y ?? 0, on: padState.used }; this.logShown = padState.used ? "Move the cursor with the left stick. A on a company of yours chooses it; A on the ground or on theirs sends it there. X pauses." : device.taps ? "Tap a company of yours, then where it should go." : "Space pauses. Click a company of yours (or move the cursor with the arrow keys and press Enter), then where it should go."; this.hudDirty = true; sfx.choose(); }
  private finish(): void { this.game.scenes.pop(); this.onDone(this.s.over === "won", this.s); }

  // ---------------- drawing ----------------
  private drawGround(): void {
    const d = this.s?.def ?? this.def, g = this.ground.clear(), c = this.cell, rows = d.terrain, L = LOOKS[d.look ?? ""] ?? PLAIN, G = L.ground;
    const at = (x: number, y: number): Terrain => d.legend[rows[y]?.[x]] ?? "open", hash = (x: number, y: number): number => ((x * 73856093) ^ (y * 19349663)) >>> 0;
    const each = (fn: (k: Terrain, x: number, y: number, n: number) => void): void => rows.forEach((r, y) => [...r].forEach((_, x) => fn(at(x, y), x, y, hash(x, y))));
    g.rect(0, 0, rows[0].length * c, rows.length * c).fill({ color: G.open });
    each((k, x, y, n) => { if (k === "open" || k === "woods") { if ((n & 3) === 0) g.circle(x * c + (n % 97) / 97 * c, y * c + ((n >> 5) % 89) / 89 * c, c * 0.07).fill({ color: L.speck, alpha: 0.7 }); if ((n & 15) === 5) g.ellipse(x * c + c / 2, y * c + c / 2, c * 0.9, c * 0.35).fill({ color: L.speck, alpha: 0.12 }); } });
    // soft-edged ground: each tile spills a little into the next, so shores and hills curve instead of stepping. The far end of a map edge stays covered
    const soft = (kinds: Terrain[], grow: number, color: number): void => each((k, x, y) => { if (kinds.includes(k)) g.roundRect(x * c - c * grow, y * c - c * grow, c * (1 + 2 * grow), c * (1 + 2 * grow), c * 0.42).fill({ color }); });
    soft(["hill"], 0.2, L.edge.hill); soft(["hill"], 0.08, G.hill);
    each((k, x, y, n) => { if (k === "hill" && at(x, y - 1) === "hill") g.ellipse(x * c + c * (0.3 + 0.4 * ((n >> 3) & 1)), y * c + c * 0.5, c * 0.34, c * 0.09).fill({ color: L.edge.hill, alpha: 0.55 }); });
    soft(["road"], 0.06, G.road);
    soft(["water", "ford"], 0.17, L.edge.water); soft(["water", "ford"], 0.06, G.water);
    each((k, x, y, n) => { if (k === "water" && (n & 3) === 1) g.ellipse(x * c + c / 2, y * c + c * (0.3 + 0.1 * (n % 5)), c * 0.32, c * 0.05).fill({ color: L.edge.water, alpha: 0.5 }); });
    soft(["ford"], 0.02, G.ford);
    each((k, x, y) => { if (k === "ford") g.rect(x * c + c * 0.12, y * c + c * 0.24, c * 0.76, c * 0.1).rect(x * c + c * 0.12, y * c + c * 0.62, c * 0.76, c * 0.1).fill({ color: L.edge.water, alpha: 0.35 }); });
    each((k, x, y, n) => {
      if (k === "yard") { g.rect(x * c, y * c, c + 0.5, c + 0.5).fill({ color: G.yard }); if (n & 1) g.rect(x * c + c * 0.1, y * c + c * 0.1, c * 0.8, c * 0.8).fill({ color: L.edge.wall, alpha: 0.12 }); }
      else if (k === "gate") g.rect(x * c, y * c, c + 0.5, c + 0.5).fill({ color: G.gate }).rect(x * c, y * c + c * 0.45, c, c * 0.12).fill({ color: 0x3a2818 });
      else if (k === "wall") g.rect(x * c, y * c, c + 0.5, c + 0.5).fill({ color: G.wall }).rect(x * c, y * c, c + 0.5, c * 0.34).fill({ color: L.edge.wall }).rect(x * c + c * (n & 1 ? 0.3 : 0.62), y * c + c * 0.34, c * 0.06, c * 0.66).fill({ color: 0x000000, alpha: 0.22 });
    });
    each((k, x, y, n) => { if (k === "woods") for (let i = 0; i < 2; i++) this.growth(g, L, x * c + c * (0.25 + 0.5 * ((n >> (i * 4)) & 1)), y * c + c * (0.35 + 0.35 * ((n >> (i * 4 + 2)) & 1)), c * 0.32); });
    if (this.s?.stakes) { const [x0, y0, x1, y1] = this.s.stakes; for (let x = x0; x <= x1; x += 0.7) for (let y = y0; y <= y1; y += 0.9) g.moveTo(x * c, y * c + 3).lineTo(x * c + 3, y * c - 2).stroke({ color: 0x5a3a20, width: 1.5 }); }
  }

  /** One tree, bush or whatever else gives cover on this ground, standing at x, y. */
  private growth(g: Graphics, L: Look, x: number, y: number, r: number): void {
    const leaf = L.leaf, trunk = 0x5a3e22, hi = 0xffffff;
    if (L.tree === "pine") g.rect(x - r * 0.12, y + r * 0.5, r * 0.24, r * 0.6).fill({ color: trunk }).poly([x, y - r * 1.3, x + r * 0.9, y + r * 0.6, x - r * 0.9, y + r * 0.6]).fill({ color: leaf }).poly([x, y - r * 1.3, x + r * 0.35, y - r * 0.5, x - r * 0.35, y - r * 0.5]).fill({ color: hi, alpha: 0.35 });
    else if (L.tree === "palm") { g.moveTo(x, y + r).lineTo(x + r * 0.2, y - r * 0.5).stroke({ color: 0x8a6438, width: r * 0.26 }); for (let i = 0; i < 6; i++) { const a = i * 1.05 + 0.3; g.moveTo(x + r * 0.2, y - r * 0.5).lineTo(x + r * 0.2 + Math.cos(a) * r * 1.15, y - r * 0.5 + Math.sin(a) * r * 0.75).stroke({ color: leaf, width: r * 0.32, cap: "round" }); } }
    else if (L.tree === "mangrove") { for (const k of [-0.6, 0, 0.6]) g.moveTo(x, y).lineTo(x + k * r * 1.2, y + r * 1.1).stroke({ color: trunk, width: r * 0.16 }); g.ellipse(x, y - r * 0.2, r * 1.25, r * 0.8).fill({ color: leaf }).ellipse(x - r * 0.3, y - r * 0.4, r * 0.5, r * 0.28).fill({ color: hi, alpha: 0.18 }); }
    else if (L.tree === "bramble") g.circle(x - r * 0.5, y + r * 0.2, r * 0.7).circle(x + r * 0.5, y + r * 0.2, r * 0.7).circle(x, y - r * 0.2, r * 0.75).fill({ color: leaf }).circle(x - r * 0.4, y, r * 0.14).circle(x + r * 0.45, y + r * 0.1, r * 0.14).circle(x + r * 0.05, y - r * 0.4, r * 0.14).fill({ color: L.speck });
    else if (L.tree === "dead") for (const [dx, dy] of [[0, -1.3], [-0.7, -0.8], [0.75, -0.6]]) g.moveTo(x, y + r).lineTo(x, y - r * 0.1).lineTo(x + dx * r, y + dy * r).stroke({ color: leaf, width: r * 0.2, cap: "round" });
    else if (L.tree === "scrap") g.rect(x - r * 0.8, y - r * 0.1, r * 1.3, r * 0.9).fill({ color: leaf }).rect(x - r * 0.8, y - r * 0.1, r * 1.3, r * 0.22).fill({ color: hi, alpha: 0.3 }).circle(x + r * 0.55, y - r * 0.1, r * 0.42).fill({ color: L.ground.wall }).circle(x + r * 0.55, y - r * 0.1, r * 0.16).fill({ color: L.ground.open });
    else if (L.tree === "spike") g.poly([x - r * 0.7, y + r * 0.8, x - r * 0.3, y - r * 0.7, x + r * 0.05, y + r * 0.8]).poly([x - r * 0.1, y + r * 0.8, x + r * 0.35, y - r * 1.2, x + r * 0.8, y + r * 0.8]).fill({ color: leaf }).poly([x + r * 0.1, y + r * 0.8, x + r * 0.35, y - r * 1.2, x + r * 0.4, y + r * 0.8]).fill({ color: hi, alpha: 0.3 });
    else g.rect(x - r * 0.13, y, r * 0.26, r * 1.1).fill({ color: trunk }).circle(x, y, r).fill({ color: leaf }).circle(x - r * 0.3, y - r * 0.3, r * 0.45).fill({ color: hi, alpha: 0.2 });
  }

  render(): void {
    if (!this.s) return;
    const m = this.marks.clear(), c = this.cell, s = this.s;
    this.labels.removeChildren().forEach((x) => x.destroy());
    // what is known of their plan: arrows for the steps still to come
    if (this.phase === "council" || this.phase === "field") {
      const ahead = planAhead(s), show = s.intel === 2 ? ahead : s.intel === 1 ? ahead.slice(0, 1) : [];
      for (const p of show) for (const o of p.orders) {
        const co = s.cos.find((q) => q.id === o.company); if (!co || co.state !== "ok") continue;
        const pts = [[co.x, co.y], ...(o.via ? [o.via] : []), o.to];
        m.moveTo(pts[0][0] * c, pts[0][1] * c); for (const q of pts.slice(1)) m.lineTo(q[0] * c, q[1] * c);
        m.stroke({ color: 0xff8a6a, width: 2, alpha: 0.45 });
        const [ax, ay] = pts[pts.length - 1], [bx, by] = pts[pts.length - 2], a = Math.atan2(ay - by, ax - bx);
        m.moveTo(ax * c, ay * c).lineTo(ax * c - Math.cos(a - 0.5) * 8, ay * c - Math.sin(a - 0.5) * 8).moveTo(ax * c, ay * c).lineTo(ax * c - Math.cos(a + 0.5) * 8, ay * c - Math.sin(a + 0.5) * 8).stroke({ color: 0xff8a6a, width: 2, alpha: 0.6 });
      }
    }
    for (const co of s.cos) {
      if (co.state === "gone" || (co.side === "theirs" && co.hidden)) continue;
      this.drawCompany(m, co);
    }
    // orders: where the chosen company is going, and orders still on their way
    for (const co of live(s, "ours")) {
      const o = co.pending?.order ?? co.order, tgt = o.target ? s.cos.find((q) => q.id === o.target) : undefined, to = tgt ? [tgt.x, tgt.y] : o.to;
      if (!to || (co.id !== this.sel && !co.pending)) continue;
      m.moveTo(co.x * c, co.y * c).lineTo(to[0] * c, to[1] * c).stroke({ color: co.pending ? 0xffe39a : 0x9ad0ff, width: co.pending ? 1.5 : 2, alpha: 0.8 });
      m.circle(to[0] * c, to[1] * c, 4).stroke({ color: tgt ? 0xff8a6a : 0x9ad0ff, width: 2 });
      if (co.pending) this.tag(`${co.pending.in.toFixed(1)}s`, co.x * c, co.y * c - c * 1.9, 0xffe39a);
    }
    // the pad / keys cursor, and what's under it
    if (this.phase === "field" && this.cur.on) {
      const x = this.cur.x * c, y = this.cur.y * c, r = Math.max(8, c * 0.8), pulse = 0.6 + 0.4 * Math.sin(performance.now() / 160);
      const under = live(s).filter((q) => Math.hypot(q.x - this.cur.x, q.y - this.cur.y) < 1.4 && !(q.side === "theirs" && q.hidden))[0];
      const col = under ? (under.side === "ours" ? 0x9ad0ff : 0xff8a6a) : 0xfff0b0;
      m.circle(x, y, r).stroke({ color: 0x000000, width: 5, alpha: 0.5 }).circle(x, y, r).stroke({ color: col, width: 2.5, alpha: pulse });
      for (const [dx, dy] of [[1, 0], [-1, 0], [0, 1], [0, -1]]) m.moveTo(x + dx * r * 0.55, y + dy * r * 0.55).lineTo(x + dx * r * 1.45, y + dy * r * 1.45).stroke({ color: col, width: 2.5 });
      if (under) this.tag(under.side === "ours" ? (under.id === this.sel ? under.name : `Choose ${under.name}`) : this.sel ? `Attack ${under.name}` : under.name, x, y - r - c * 0.9, col);
      else if (this.sel) this.tag("Move here", x, y - r - c * 0.6, col);
    }
    if (this.hudDirty) { this.drawHud(); this.hudDirty = false; }
  }
  private tag(t: string, x: number, y: number, col: number): void {
    const l = new Text({ text: t, style: { fontFamily: "Georgia, serif", fontSize: Math.max(10, this.cell * 0.55), fill: col, fontWeight: "bold", stroke: { color: 0x000000, width: 3 } } });
    l.anchor.set(0.5); l.x = x;
    // ponytail: linear scan over labels already drawn (a dozen at most); nudge down a line, then up, else drop it
    const hit = (yy: number) => this.labels.children.some((o) => Math.abs(o.x - x) * 2 < (o as Text).width + l.width + 4 && Math.abs(o.y - yy) * 2 < (o as Text).height + l.height);
    const spot = [0, 1, -1, 2, -2].map((k) => y + k * l.height).find((yy) => !hit(yy));
    if (spot === undefined) { l.destroy(); return; }
    l.y = spot; this.labels.addChild(l);
  }
  private drawCompany(m: Graphics, co: Company): void {
    const c = this.cell, col = co.side === "ours" ? OURS : THEIRS, k = KINDS[co.kind];
    const alpha = co.hidden ? 0.45 : co.state === "routing" ? 0.55 : 1;
    // little soldiers in ranks, turned to face the way the company faces
    const n = Math.max(1, Math.round(co.men / 3)), perRow = co.kind === "horse" ? 4 : 6, gap = c * (co.kind === "horse" ? 0.42 : 0.3);
    const fx = Math.cos(co.facing), fy = Math.sin(co.facing), sx = -fy, sy = fx;
    for (let i = 0; i < n; i++) {
      const r = Math.floor(i / perRow), q = (i % perRow) - (Math.min(n, perRow) - 1) / 2;
      const jit = co.state === "routing" ? Math.sin(i * 7.1 + this.s.t * 9) * c * 0.25 : 0;
      const px = (co.x + (sx * q * gap - fx * r * gap) / c) * c + jit, py = (co.y + (sy * q * gap - fy * r * gap) / c) * c + jit * 0.5;
      m.circle(px, py, co.kind === "horse" ? c * 0.15 : c * 0.1).fill({ color: col, alpha });
      if (co.kind === "pike") m.moveTo(px, py).lineTo(px + fx * c * 0.4, py + fy * c * 0.4).stroke({ color: 0xd8d0b8, width: 1, alpha });
    }
    // banner
    const bx = co.x * c - fx * c * 0.9, by = co.y * c - fy * c * 0.9 - c * 0.6;
    m.moveTo(bx, by + c * 0.6).lineTo(bx, by - c * 0.4).stroke({ color: 0x2a2018, width: 1.5, alpha });
    m.rect(bx, by - c * 0.4, c * 0.55, c * 0.35).fill({ color: col, alpha });
    if (co.id === this.sel) m.circle(co.x * c, co.y * c, c * 1.3).stroke({ color: 0xffe39a, width: 2 });
    // morale and strength under the company
    const w = c * 1.6, y = co.y * c + c * 0.9;
    m.rect(co.x * c - w / 2, y, w, 3).fill({ color: 0x1a1410, alpha: 0.8 }).rect(co.x * c - w / 2, y, w * Math.max(0, co.morale / co.maxMorale), 3).fill({ color: co.side === "ours" ? 0xc8d8f0 : 0xf0c8b8, alpha });
    if (this.cell >= 14 || co.id === this.sel) { // who leads it (ours) or what it is (theirs), and how many are on their feet
      const lead = co.side === "ours" ? (co.officer === this.hero.id ? this.hero.name : RECRUIT[co.officer ?? ""]?.short ?? this.pool.find((p) => p.id === co.officer)?.name) : undefined;
      this.tag(GODLEE ? `${lead ?? (co.side === "theirs" && this.def.coach ? co.name : k.name)} ${Math.round(co.men)}` : `${k.name[0]} ${Math.round(co.men)}`, co.x * c, y + c * 0.55, co.side === "ours" ? 0xd8e8ff : 0xffd8c8);
    }
  }

  private drawHud(): void {
    this.hud.removeChildren().forEach((x) => x.destroy({ children: true }));
    this.focusables = []; this.drawCoach();
    let scrolls = false;
    const w = this.W, h = this.H, s = this.s, wide = w > h * 1.25;
    const px = wide ? w - Math.min(300, w * 0.28) + 8 : 12, py = wide ? 12 : this.oy + this.def.terrain.length * this.cell + 8, pw = wide ? Math.min(300, w * 0.28) - 20 : w - 24;
    const fs = w < 640 ? 13 : 15;
    const txt = (t: string, x: number, y: number, size = fs, fill = "#d8cdb6", bold = false, wrap = pw) => { const o = new Text({ text: t, style: { ...serif(size, fill, bold), wordWrap: true, wordWrapWidth: wrap, lineHeight: Math.round(size * 1.3) } }); o.x = x; o.y = y; this.hud.addChild(o); return o; };
    const btn = (label: string, x: number, y: number, bw: number, bh: number, on: () => void, lit = false) => {
      const focus = this.phase === "council" && this.focusables.length === this.fi;
      if (this.phase === "council") this.focusables.push({ x, y, w: bw, h: bh, on: () => { on(); this.hudDirty = true; }, scrolls });
      const b = new Graphics().roundRect(x, y, bw, bh, 7).fill({ color: focus ? 0x5a4422 : lit ? 0x3a2c18 : 0x1c1610, alpha: 0.95 }).roundRect(x, y, bw, bh, 7).stroke({ color: focus ? 0xfff0b0 : 0xe0c070, width: focus ? 3 : lit ? 2 : 1 });
      b.eventMode = "static"; b.cursor = "pointer"; b.on("pointertap", (e) => { e.stopPropagation(); if (this.councilScroll.dragged) return; on(); this.hudDirty = true; }); this.hud.addChild(b);
      const t = new Text({ text: label, style: { ...serif(fs, "#f2e3c4", true), align: "center", wordWrap: true, wordWrapWidth: bw - 10 } }); t.anchor.set(0.5); t.x = x + bw / 2; t.y = y + bh / 2; this.hud.addChild(t);
    };
    const panel = (x: number, y: number, pw2: number, ph: number) => this.hud.addChild(new Graphics().roundRect(x, y, pw2, ph, 10).fill({ color: 0x14100c, alpha: 0.94 }).roundRect(x, y, pw2, ph, 10).stroke({ color: 0xe0c070, width: 2 }));

    if (this.phase === "intro") {
      const bw = Math.min(640, w - 32), bx = (w - bw) / 2, bh0 = device.touch ? 40 : 34;
      const body = new Text({ text: this.def.intro[this.introAt], style: { ...serif(fs, "#d8cdb6"), wordWrap: true, wordWrapWidth: bw - 36, lineHeight: Math.round(fs * 1.3) } });
      const ph = Math.min(h - 16, 50 + body.height + 20 + bh0 + 14), by = Math.max(8, h / 2 - ph / 2);
      panel(bx, by, bw, ph);
      txt(this.def.name, bx + 18, by + 14, fs + 6, "#fff4dc", true, bw - 36);
      body.x = bx + 18; body.y = by + 50; this.hud.addChild(body);
      btn("Go on", bx + bw - 130, by + ph - bh0 - 12, 112, bh0, () => this.next());
      return;
    }
    if (this.phase === "council") {
      const bw = Math.min(900, w - 16), bh = Math.min(h - 16, h > w ? 1100 : 600), bx = (w - bw) / 2, by = (h - bh) / 2;
      const one = bw < 640, rowH = Math.max(fs + 18, device.touch ? 40 : 0); // a narrow screen: one column, scrolling
      panel(bx, by, bw, bh);
      txt("War council", bx + 18, by + 12, fs + 6, "#fff4dc", true);
      const col = one ? bw - 36 : Math.min(400, bw * 0.48);
      const from = this.hud.children.length;
      scrolls = true;
      let y = by + 50;
      txt(device.taps ? "Who leads what (tap to change)" : padState.used ? `Who leads what (${keyFor("confirm")} to change)` : "Who leads what (click or Enter to change)", bx + 18, y, fs - 1, "#e0c070", true); y += fs + 10;
      for (const cd of this.def.ours) {
        const co = s.cos.find((q) => q.id === cd.id)!, who = this.officerOf[cd.id];
        btn(`${cd.name} (${KINDS[cd.kind].name}): ${cd.id === this.def.ours[0].id ? this.hero.name : cd.id.startsWith("ally-") ? "their own captain" : this.nameOf(who)}  ·  ${co.men} strong`, bx + 18, y, col, rowH, () => this.cycleOfficer(cd.id));
        y += rowH + 6;
      }
      y += 6;
      txt("What we know of their plan", bx + 18, y, fs - 1, "#e0c070", true); y += fs + 8;
      const notes = s.intel === 2 ? this.def.plan.map((p) => `• ${p.note}`) : s.intel === 1 ? [`• ${this.def.plan[0].note}`, "• More than that, nobody can tell. Someone sharper might read it."] : ["Nothing. Their captain is cleverer than anyone you have. A sharper officer would see more."];
      y += txt(notes.join("\n"), bx + 18, y, fs - 1, "#d8cdb6", false, col).height + 14;
      // stratagems
      const sx = one ? bx + 18 : bx + col + 40, sw = one ? col : bw - col - 58; let sy = one ? y : by + 50;
      txt(this.picks > 1 ? `Stratagems (pick ${this.picks})` : "Stratagem (pick one)", sx, sy, fs - 1, "#e0c070", true); sy += fs + 10;
      for (const st of this.def.stratagems) {
        const on = this.stratagem.includes(st.id);
        btn(st.name, sx, sy, sw, rowH, () => { this.pickStratagem(st.id); this.s = this.build(); this.drawGround(); }, on); sy += rowH + 4;
        if (on) {
          sy += txt(st.text, sx + 6, sy, fs - 1, "#d8cdb6", false, sw - 12).height + 6;
          for (const o of this.opinions(st.id)) sy += txt(o, sx + 6, sy, fs - 2, "#bfae8e", false, sw - 12).height + 4;
          sy += 6;
        }
      }
      this.councilScroll.wrap(this.hud, from, { x: bx + 6, y: by + 46, w: bw - 12, h: bh - 46 - 60 });
      scrolls = false;
      if (this.fi < 0 || this.fi > this.focusables.length) this.fi = this.focusables.length; // "To the field" until moved
      const ff = this.focusables[this.fi]; if (ff?.scrolls) this.councilScroll.show(ff.y, ff.h);
      btn("To the field", bx + bw - 170, by + bh - 52, 150, device.touch ? 42 : 38, () => this.toField(), true);
      return;
    }
    this.councilScroll.off();
    // the field
    if (wide) panel(px - 8, 4, pw + 16, h - 8);
    let y = py;
    const ours = live(s, "ours").length, theirs = live(s, "theirs").length;
    y += txt(`${this.def.name}`, px, y, fs + 2, "#fff4dc", true).height + 4;
    y += txt(`${this.def.hold ? `Dark in ${Math.max(0, Math.ceil(this.def.hold - s.t))}s  ·  ` : this.def.attack ? `Daylight left ${Math.max(0, Math.ceil(attackLimit(this.def) - s.t))}s  ·  ` : ""}Yours ${ours}  ·  Theirs ${theirs}${this.paused ? "  ·  PAUSED" : ""}  ·  x${this.speed}`, px, y, fs - 1, "#e0c070").height + 8;
    const sel = this.sel ? s.cos.find((q) => q.id === this.sel && q.state === "ok") : undefined;
    if (sel) {
      y += txt(`${sel.name}: ${KINDS[sel.kind].name}, led by ${sel.id === this.def.ours[0].id ? this.hero.name : this.nameOf(this.officerOf[sel.id])}`, px, y, fs, "#fff4dc", true).height + 2;
      y += txt(`${Math.round(sel.men)} of ${sel.max} on their feet · nerve ${Math.max(0, Math.round(sel.morale))} · orders reach them in ${orderDelay(s, sel).toFixed(1)}s${sel.hidden ? " · hidden" : ""}${sel.flanked > 0 ? " · FLANKED" : ""}`, px, y, fs - 2, "#bfae8e").height + 8;
    } else y += txt(padState.used ? "RB picks one of your companies (blue), or move the cursor onto one and press A." : `${device.taps ? "Tap" : "Click"} one of your companies (blue) to give it orders.`, px, y, fs - 1, "#bfae8e").height + 8;
    if (this.logShown) y += txt(this.logShown, px, y, fs - 1, "#cfe8b0").height + 8;
    const bw = wide ? (pw - 8) / 2 : Math.min(140, (pw - 18) / 4), bh = device.touch ? 40 : 34;
    const row = (items: [string, () => void, boolean?][]) => { items.forEach(([l, f, lit], i) => btn(l, px + (wide ? (i % 2) * (bw + 8) : i * (bw + 6)), y + (wide ? Math.floor(i / 2) * (bh + 6) : 0), bw, bh, f, lit)); y += (wide ? Math.ceil(items.length / 2) : 1) * (bh + 6); };
    row([[this.paused ? "Resume" : "Pause", () => { this.paused = !this.paused; }, this.paused], [`Speed x${this.speed}`, () => this.setSpeed(this.speed % 3 + 1)], ["Hold", () => this.hold()], ["Next company", () => { const o = live(s, "ours"); const i = o.findIndex((c) => c.id === this.sel); this.sel = o[(i + 1) % o.length]?.id ?? null; }]]);
    if (wide && y < h - 120) txt(device.taps ? "Tap ground to move, a red company to attack. The faint red arrows are what you know of their plan." : padState.used ? "Left stick moves the cursor. A on one of yours chooses it; A on ground moves it there, on a red company attacks. X pauses, RB / LB next or last company, LT speed, Y hold. Hold RT to move the cursor faster. The faint red arrows are what you know of their plan." : "Click ground to move, a red company to attack (or arrow keys and Enter). Space pauses, Tab next, T speed, H hold, G guide. The faint red arrows are what you know of their plan.", px, y + 6, fs - 3, "#8a7e68");
    if (this.phase === "over") {
      const bw2 = Math.min(520, w - 32), bx = (this.ox + (this.def.terrain[0].length * this.cell) / 2) - bw2 / 2, by2 = h / 2 - 70;
      panel(Math.max(8, bx), by2, bw2, 140);
      txt(s.over === "won" ? this.def.won : this.def.lost, Math.max(8, bx) + 18, by2 + 16, fs + 8, s.over === "won" ? "#ffe39a" : "#f2c4b4", true, bw2 - 36);
      txt(s.over === "won" ? this.def.wonNote ?? (live(s, "theirs").length ? "Dark comes down. The Wardens pull back down the road." : "The last of them break and run for the ford.") : this.def.lostNote ?? "Your company breaks. The yard is theirs for the night.", Math.max(8, bx) + 18, by2 + 56, fs, "#d8cdb6", false, bw2 - 36);
      btn("Done", Math.max(8, bx) + bw2 - 120, by2 + 94, 100, 34, () => this.finish(), true);
    }
  }
  /** For tests: the terrain under a point. */
  terrain(x: number, y: number): Terrain { return terrainAt(this.s, x, y); }
}
