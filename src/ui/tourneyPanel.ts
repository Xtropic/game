// The entry table at a kith tournament (data/kith/tournaments.json): the event, its rounds, and which of your
// kith may go in. Up/Down move, Enter picks a kith (or takes the team into the ring on the last row), Esc closes.
import { device } from "../core/device";
import { Container, Graphics, Text } from "pixi.js";
import type { Game } from "../core/game";
import { keyFor, type Input } from "../core/input";
import { SPECIES, type Kith } from "../kith/kith";
import { critterName } from "../edition/critters";
import { names, ringsClosing, cannotEnter, entrants, kithRank, rankName, tourney, type Tourney } from "../kith/tourney";
import { sfx } from "../audio/music";
import { GODLEE } from "../edition/edition";
import { readable, safe, sofa } from "./safe";

const serif = (size: number, fill: string, bold = false) => ({ fontFamily: "Georgia, serif", fontSize: size, fill, fontWeight: bold ? ("bold" as const) : ("normal" as const) });
const GOLD = 0xe0c070, INK = 0x14100c, SEL = 0x3a2c18;

export class TourneyPanel {
  readonly view = new Container();
  open = false;
  private game!: Game;
  private t!: Tourney;
  private away: (id: string) => boolean = () => false;
  private go: (t: Tourney, team: Kith[]) => void = () => {};
  private team: string[] = [];
  private i = 0;
  private top = 0; // the first critter shown, when there are more than fit
  private msg = "";
  private w = 800;
  private h = 600;

  constructor() { this.view.visible = false; }
  show(game: Game, id: string, w: number, h: number, away: (id: string) => boolean, go: (t: Tourney, team: Kith[]) => void): void {
    const t = tourney(id); if (!t) return;
    this.game = game; this.t = t; this.away = away; this.go = go; this.w = w; this.h = h; this.i = this.top = 0; this.msg = ""; this.team = [];
    this.open = true; this.view.visible = true; sfx.bump(); this.draw();
  }
  close(): void { this.open = false; this.view.visible = false; this.view.removeChildren().forEach((c) => c.destroy({ children: true })); }
  resize(w: number, h: number): void { this.w = w; this.h = h; if (this.open) this.draw(); }

  private able(): Kith[] { return entrants(this.game.flags, this.game.kith, this.t, this.away); }

  update(inp: Input): boolean {
    if (!this.open) return false;
    if (inp.wasPressed("menu") || inp.wasPressed("cancel")) { this.close(); return false; }
    const n = this.able().length + 1;
    if (inp.wasPressed("up") || inp.wasPressed("down")) this.msg = ""; // a warning goes once he moves on
    if (inp.wasPressed("up")) this.i = (this.i + n - 1) % n;
    else if (inp.wasPressed("down")) this.i = (this.i + 1) % n;
    else if (inp.wasPressed("confirm")) this.pick(this.i);
    else return true;
    if (this.open) this.draw(); return this.open;
  }

  private pick(i: number): void {
    const able = this.able();
    if (i < able.length) {
      const id = able[i].id;
      if (this.team.includes(id)) this.team = this.team.filter((x) => x !== id);
      else if (this.team.length >= this.t.size) { this.msg = `${this.t.size} kith at most in this ring.`; sfx.bump(); return; }
      else this.team.push(id);
      sfx.bump(); this.msg = ""; return;
    }
    const team = this.team.map((id) => this.game.kith[id]).filter(Boolean);
    const no = cannotEnter(this.game.flags, this.game.coin, this.t, team);
    if (no) { this.msg = no; sfx.bump(); return; }
    if (GODLEE) this.game.flags["coach.League"] = true;
    this.close(); this.go(this.t, team);
  }

  private text(s: string, x: number, y: number, size: number, fill: string, bold = false, wrap = 0): Text {
    if (GODLEE) size = readable(size);
    const t = new Text({ text: s, style: { ...serif(size, fill, bold), ...(wrap ? { wordWrap: true, wordWrapWidth: wrap, lineHeight: Math.round(size * 1.35) } : {}) } });
    t.x = Math.round(x); t.y = Math.round(y); this.view.addChild(t); return t;
  }
  private row(x: number, y: number, w: number, h: number, on: boolean, tap: () => void): void {
    const g = new Graphics().roundRect(x, y, w, h, 6).fill({ color: on ? SEL : 0x1c1610, alpha: on ? 1 : 0.6 });
    if (on) g.roundRect(x, y, w, h, 6).stroke({ color: GOLD, width: 1 });
    g.eventMode = "static"; g.cursor = "pointer"; g.on("pointertap", tap); this.view.addChild(g);
  }

  private draw(): void {
    this.view.removeChildren().forEach((c) => c.destroy({ children: true }));
    const w = this.w, h = this.h, far = GODLEE && sofa() && w > h, m = safe(w, h), W = far ? Math.min(1000, w - 2 * m.x) : Math.min(760, w - 16), H = far ? Math.min(760, h - 2 * m.y) : Math.min(h > w ? 900 : 560, h - 16), x0 = Math.round((w - W) / 2), y0 = Math.round((h - H) / 2);
    const small = W < 560, fs = small ? (device.touch ? 14 : 13) : far ? 18 : 15, t = this.t, g = this.game, f = g.flags;
    const dim = new Graphics().rect(0, 0, w, h).fill({ color: 0, alpha: 0.6 }); dim.eventMode = "static"; this.view.addChild(dim);
    this.view.addChild(new Graphics().roundRect(x0, y0, W, H, 10).fill({ color: INK, alpha: 0.97 }).roundRect(x0, y0, W, H, 10).stroke({ color: GOLD, width: 2 }));
    this.text(t.name, x0 + 16, y0 + 12, fs + 6, "#fff4dc", true);
    const coin = this.text(`Coin ${g.coin}`, 0, y0 + 16, fs + 1, "#e0c070", true); coin.x = x0 + W - coin.width - 16;
    let y = y0 + 16 + fs + 14;
    y += this.text(t.blurb, x0 + 16, y, fs - 1, "#d8ccb4", false, W - 32).height + 6;
    y += this.text(`For ${rankName(t.needs) === "Unranked" ? "kith with no rank yet" : `${rankName(t.needs)}-ranked kith`}. Winners become ${rankName(t.gives)}. Up to ${t.size} go in together. Entry ${t.fee} coin. ${t.rounds.length} rounds. Purse ${f[`won.tourney.${t.id}`] ? Math.round(t.prize.coin / 3) : t.prize.coin} coin${f[`won.tourney.${t.id}`] ? " (you've won it before)" : " and a prize"}.`, x0 + 16, y, fs - 2, "#e0c070", false, W - 32).height + 12;
    if (GODLEE) { const top = Math.max(...t.rounds.flatMap((r) => r.foes.map((x) => x.level))), sizes = Math.max(...t.rounds.map((r) => r.foes.length));
      y += this.text(`Toughest critter there: level ${top}. Bring ${sizes} of about that level that have done some training.`, x0 + 16, y - 6, fs - 1, "#ffd890", true, W - 32).height + 6; }
    const closing = ringsClosing(f); if (closing) y += this.text(closing, x0 + 16, y - 4, fs - 1, "#b8e0a0", true, W - 32).height + 8;
    const able = this.able(), rowH = Math.max(fs + 20, device.touch ? 44 : 0), x = x0 + 14, lw = W - 28;
    if (!able.length) y += this.text(`None of your kith can enter: this event is for ${rankName(t.needs) === "Unranked" ? "kith with no rank yet" : `${rankName(t.needs)}-ranked kith`}.`, x + 4, y, fs - 1, "#e8b8a0", false, lw).height + 8;
    // only as many critters as fit: the row into the ring, the lesson and the footer always stay on the panel
    const fy = y0 + H - (device.taps ? 48 : 42), lesson = GODLEE && able.length > 0 && !f["coach.League"], n = able.length;
    const room = fy - 12 - y - rowH - (lesson ? Math.round(readable(fs) * 2.7) + 34 : 10), fits = Math.floor(room / rowH) >= n;
    const shown = fits ? n : Math.max(1, Math.floor((room - fs - 14) / rowH));
    if (this.i < n) this.top = Math.max(Math.min(this.top, this.i), this.i - shown + 1);
    this.top = Math.max(0, Math.min(this.top, n - shown));
    able.slice(this.top, this.top + shown).forEach((k, at) => {
      const i = this.top + at, on = i === this.i, inTeam = this.team.includes(k.id);
      this.row(x, y, lw, rowH - 4, on, () => { this.i = i; this.pick(i); this.draw(); });
      this.text(`${inTeam ? "☑" : "☐"}  ${k.name}`, x + 10, y + 7, fs, on ? "#fff4dc" : "#e8dcc0", on);
      const r = this.text(`${critterName(k.species) ?? SPECIES[k.species]?.name ?? k.species} · level ${k.level} · ${rankName(kithRank(f, k.id))}`, 0, y + 8, fs - 2, "#a89a80"); r.x = x + lw - r.width - 10;
      y += rowH;
    });
    if (!fits) {
      const more = this.text(`${this.top + 1} to ${this.top + shown} of ${n}${device.taps ? " (tap for more)" : ""}`, x + 10, y + 3, fs - 2, "#a89a80");
      more.eventMode = "static"; more.cursor = "pointer"; more.on("pointertap", () => { this.i = this.top = this.top + shown >= n ? 0 : this.top + shown; this.draw(); });
      y += fs + 14;
    }
    const go = able.length, on = this.i === go;
    this.row(x, y + 6, lw, rowH, on, () => { this.i = go; this.pick(go); if (this.open) this.draw(); });
    this.text(this.team.length ? `Into the ring with ${names(this.team.map((id) => g.kith[id]).filter(Boolean))} (${t.fee} coin)` : "Into the ring (choose kith first)", x + 10, y + 13, fs, on ? "#fff4dc" : "#e0c070", true);
    if (lesson) { // the hands-on lesson the first time at a ring (Mathew 21 Dec)
      const tip = this.text(`Try it: ${this.team.length ? `now go down to Into the ring and press ${keyFor("confirm")} to fight!` : `pick a critter with Up and Down, and press ${keyFor("confirm")} to put it in your team.`}`, x + 12, y + rowH + 22, fs, "#fff4b0", true, lw - 24);
      const box = new Graphics().roundRect(x, y + rowH + 14, lw, tip.height + 16, 8).fill({ color: 0x3a2a08, alpha: 0.96 }).roundRect(x, y + rowH + 14, lw, tip.height + 16, 8).stroke({ color: 0xffd860, width: 2 });
      this.view.removeChild(tip); this.view.addChild(box, tip);
    }
    this.view.addChild(new Graphics().rect(x0 + 12, fy - 4, W - 24, 1).fill({ color: GOLD, alpha: 0.4 }));
    const alone = GODLEE && this.team.length === 1 && t.size > 1 ? `Only ${g.kith[this.team[0]]?.name}? This ring is much harder alone.` : "";
    if (this.msg || alone) this.text(this.msg || alone, x0 + 16, fy, fs, "#e8b8a0", false, W - (device.taps ? 140 : 32));
    if (device.taps) {
      const cb = new Graphics().roundRect(x0 + W - 112, fy + 6, 96, 34, 7).fill(0x2a2016).roundRect(x0 + W - 112, fy + 6, 96, 34, 7).stroke({ color: GOLD, width: 1 });
      cb.eventMode = "static"; cb.cursor = "pointer"; cb.on("pointertap", () => this.close()); this.view.addChild(cb);
      const ct = this.text("Close  ✕", 0, 0, 14, "#f0c060", true); ct.x = x0 + W - 112 + (96 - ct.width) / 2; ct.y = fy + 6 + (34 - ct.height) / 2; ct.eventMode = "none";
      return;
    }
    const keys = this.text(small ? `${keyFor("cancel")} closes` : `Up/Down choose · ${keyFor("confirm")} picks · ${keyFor("cancel")} closes`, 0, fy + 20, 12, "#8a7e68"); keys.x = x0 + W - keys.width - 16;
    const closeBtn = this.text("Close", x0 + 16, fy + 20, 12, "#e0c070", true); closeBtn.eventMode = "static"; closeBtn.cursor = "pointer"; closeBtn.on("pointertap", () => this.close());
  }
}
