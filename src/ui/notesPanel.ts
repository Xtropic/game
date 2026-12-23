// Notes: every word the story has explained so far, so a player who skipped past a note can look it up (J).
// God Lee's notebook has tabs (Notes, Big ideas, Combo Book, Hats, Ranks): left/right (or LB/RB) switch, up/down scroll.
import { sfx } from "../audio/music";
import FAVOURS from "../../data/godlee/favours.json";
import { keyFor, padState, type Input } from "../core/input";
import { readable, safe, sofa } from "./safe";
import { device } from "../core/device";
import { Assets, Container, Graphics, Sprite, Text, type Texture } from "pixi.js";
import { TERMS } from "../story/terms";
import { fogTexture } from "./mapFog";
import type { Flags } from "../story/story";
import { GODLEE } from "../edition/edition";
import { REACTIONS } from "../battle/rules";
import { HATS } from "../edition/hats";
import { MINIGAMES, RANK_NAMES } from "../edition/minigames";

interface Entry { title: string; text: string; dim?: boolean; }
interface Tab { name: string; empty: string; entries: Entry[]; /** A picture page (Lee's map): image layers, bottom first. */ image?: string[]; /** Fog over the lands Lee can't reach yet, laid over the first image. */ fog?: Texture; }

/** Moves that also count as reactions in the Combo Book (Charlee's Ear Glide Drop is how he hits back when he saves Lee). */
const EXTRA_COMBOS: { name: string; science: string }[] = [
  { name: "Mirror Bounce", science: "A mirror reflects light at the same angle it arrives. Lee's Spark does it to a blow." },
  { name: "Ear Glide Drop", science: "Spread wide, Charlee's ears add drag and slow his fall, like a parachute." },
];

export class NotesPanel {
  readonly view = new Container();
  open = false;
  /** Called when the panel is tapped (to close it). */
  onTap?: () => void;
  private tab = 0;
  private scroll = 0;
  private tabs: Tab[] = [];
  private w = 0; private h = 0;
  constructor() { this.view.visible = false; }

  toggle(learned: (id: string) => boolean, w: number, h: number, flags: Record<string, unknown> = {}): void {
    this.open = !this.open; this.view.visible = this.open;
    if (!this.open) { this.view.removeChildren().forEach((c) => c.destroy({ children: true })); return; }
    this.w = w; this.h = h; this.scroll = 0;
    this.tabs = GODLEE ? godleeTabs(learned, flags) : [{ name: "Notes", empty: "Nothing yet.", entries: TERMS.filter((t) => learned(t.id)).map((t) => ({ title: t.name, text: t.note })) }];
    if (this.tab >= this.tabs.length) this.tab = 0;
    this.draw();
  }

  /** Returns false once the panel wants to close. */
  update(inp: Input): boolean {
    if (inp.wasPressed("cancel") || inp.wasPressed("notes") && !GODLEE) return false;
    const n = this.tabs.length;
    if (inp.wasPressed("left") || inp.wasPressed("notes")) { this.tab = (this.tab + n - 1) % n; this.scroll = 0; this.draw(); sfx.bump(); }
    else if (inp.wasPressed("right") || inp.wasPressed("ledger")) { this.tab = (this.tab + 1) % n; this.scroll = 0; this.draw(); sfx.bump(); }
    else if (inp.wasPressed("down")) { this.scroll = Math.min(this.scroll + 1, Math.max(0, this.tabs[this.tab].entries.length - 1)); this.draw(); sfx.bump(); }
    else if (inp.wasPressed("up")) { this.scroll = Math.max(0, this.scroll - 1); this.draw(); sfx.bump(); }
    return true;
  }

  private drawImage(tab: Tab, x: number, y: number, w: number, h: number): void {
    const want = this.tab, layers = tab.image ?? [];
    Promise.all(layers.map((u) => Assets.load<Texture>(u))).then((texs) => {
      if (!this.open || this.tab !== want) return;
      texs.forEach((t, n) => {
        const sp = new Sprite(t), k = Math.min(w / t.width, h / t.height);
        sp.scale.set(k); sp.x = x + (w - t.width * k) / 2; sp.y = y + (h - t.height * k) / 2; this.view.addChild(sp);
        if (n === 0 && tab.fog) { const fg = new Sprite(tab.fog); fg.x = sp.x; fg.y = sp.y; fg.width = t.width * k; fg.height = t.height * k; this.view.addChild(fg); }
      });
    }).catch(() => { /* the map didn't load: the page just stays empty */ });
  }

  private draw(): void {
    this.view.removeChildren().forEach((c) => c.destroy({ children: true }));
    const { w, h } = this, tab = this.tabs[this.tab];
    const far = sofa() && w > h, m = safe(w, h), fs = far ? 18 : 15; // bigger words, clear of the edges, on a TV
    const W = Math.min(far ? 1240 : 800, w - 2 * Math.max(16, m.x)), x0 = (w - W) / 2, y0 = Math.max(20, m.y), H = h - 2 * y0;
    const dim = new Graphics().rect(0, 0, w, h).fill({ color: 0x000000, alpha: 0.55 }); dim.eventMode = "static"; dim.on("pointertap", () => this.onTap?.());
    this.view.addChild(dim);
    this.view.addChild(new Graphics().roundRect(x0, y0, W, H, 10).fill({ color: 0x14100c, alpha: 0.96 }).roundRect(x0, y0, W, H, 10).stroke({ color: 0xe0c070, width: 2 }));
    const title = new Text({ text: GODLEE ? "Lee's notebook" : "Notes", style: { fontFamily: "Georgia, serif", fontSize: 24, fill: "#fff4dc", fontWeight: "bold" } }); title.x = x0 + 20; title.y = y0 + 14;
    const keys = device.taps ? "Tap to close" : GODLEE ? padState.used ? `D-pad: page and scroll   ·   ${keyFor("cancel")}: close` : `${keyFor("left")}/${keyFor("right")}: page · ${keyFor("up")}/${keyFor("down")}: scroll · ${keyFor("cancel")} to close` : `${keyFor("notes")} or ${keyFor("cancel")} to close`;
    const hint = new Text({ text: keys, style: { fontFamily: "Georgia, serif", fontSize: readable(13), fill: "#a89a80" } }); hint.x = x0 + W - hint.width - 20; hint.y = y0 + 22;
    this.view.addChild(title, hint);
    let y = y0 + 56;
    if (this.tabs.length > 1) {
      let x = x0 + 20;
      this.tabs.forEach((t, i) => {
        const on = i === this.tab, label = new Text({ text: t.name, style: { fontFamily: "Georgia, serif", fontSize: far ? 17 : 15, fill: on ? "#1a1612" : "#e8dcc0", fontWeight: on ? "bold" : "normal" } });
        const bw = label.width + 18;
        this.view.addChild(new Graphics().roundRect(x, y, bw, far ? 28 : 24, 6).fill({ color: on ? 0xf2c94c : 0x2a241c }));
        label.x = x + 9; label.y = y + 3; this.view.addChild(label); x += bw + 6;
      });
      y += far ? 44 : 36;
    }
    if (tab.image) { this.drawImage(tab, x0 + 12, y, W - 24, y0 + H - y - 12); return; }
    if (!tab.entries.length) { const e = new Text({ text: tab.empty, style: { fontFamily: "Georgia, serif", fontSize: fs, fill: "#a89a80", wordWrap: true, wordWrapWidth: W - 40 } }); e.x = x0 + 20; e.y = y; this.view.addChild(e); return; }
    if (this.scroll > 0) { const more = new Text({ text: "▲ more above", style: { fontFamily: "Georgia, serif", fontSize: readable(12), fill: "#a89a80" } }); more.x = x0 + W - more.width - 20; more.y = y - 16; this.view.addChild(more); }
    let shown = this.scroll;
    for (const t of tab.entries.slice(this.scroll)) {
      const line = new Text({ text: `${t.title}: ${t.text}`, style: { fontFamily: "Georgia, serif", fontSize: fs, fill: t.dim ? "#8a8070" : "#e8dcc0", wordWrap: true, wordWrapWidth: W - 40, lineHeight: far ? 25 : 20 } });
      if (y + line.height > y0 + H - 24) { line.destroy(); break; }
      line.x = x0 + 20; line.y = y; this.view.addChild(line); y += line.height + 10; shown++;
    }
    if (shown < tab.entries.length) { const more = new Text({ text: "▼ more below", style: { fontFamily: "Georgia, serif", fontSize: readable(12), fill: "#a89a80" } }); more.x = x0 + W - more.width - 20; more.y = y0 + H - 20; this.view.addChild(more); }
  }
}

// Lee's map of Haloria (public-godlee/map, made by tools: see /mnt/project-files/god-lee/world-map/map.py):
// the base sheet, plus a layer inked on for each hidden realm Lee has found (flag realm.<id>).
const HIDDEN_REALMS = ["underroot", "skyreef", "sunken"];
const mapUrl = (n: string): string => `${import.meta.env.BASE_URL}map/${n}.webp`;


/** Who has asked Lee for something, what to do next, and where (data/godlee/favours.json from tools/godlee/quests.py). */
function favourEntries(f: Record<string, unknown>): Entry[] {
  const out: Entry[] = [];
  for (const [id, v] of Object.entries(FAVOURS as Record<string, { name: string; where: string; steps?: string[]; flag?: string; stages?: string[]; story?: boolean; city?: boolean }>)) {
    if (f[`recruited.${id}`] || (v.city ? f[`quest.${id}.end`] : !f["chair.nan"])) continue; // a city's quests need no council
    if (v.steps) {
      if (!f[`quest.${id}.1`] || (v.stages && !v.stages.includes(String(f.stage)))) continue;
      let k = 0; while (k + 1 < v.steps.length && f[`quest.${id}.${k + 2}`]) k++;
      const done = !!f[`quest.${id}.${v.steps.length + 1}`];
      out.push({ title: `${v.name} (${v.where})`, text: done ? `Done! Go back to ${v.name}.` : v.steps[k] });
    } else if (v.flag && f[v.flag] && !f[`met.${id}`] && (!v.stages || v.stages.includes(String(f.stage)))) out.push({ title: `${v.name} (${v.where})`, text: `${v.name} would like a word with Lee.` }); // only while they're standing where it says
  }
  return out;
}

function godleeTabs(learned: (id: string) => boolean, f: Record<string, unknown>): Tab[] {
  const known = TERMS.filter((t) => learned(t.id));
  const combos = [...REACTIONS.map((r) => ({ name: r.name, science: r.science })), ...EXTRA_COMBOS].filter((c, i, all) => all.findIndex((o) => o.name === c.name) === i);
  return [
    { name: "Map", empty: "", entries: [], fog: fogTexture(f as Flags), image: [mapUrl("haloria"), ...HIDDEN_REALMS.filter((r) => f[`realm.${r}`]).map((r) => mapUrl(`found-${r}`))] },
    { name: "Notes", empty: "Nothing yet. Pages fill in as Lee learns things.", entries: known.filter((t) => !t.name.startsWith("Big idea")).map((t) => ({ title: t.name, text: t.note })) },
    { name: "Big ideas", empty: "No big ideas yet. The great thinkers turn up as the story goes on.", entries: known.filter((t) => t.name.startsWith("Big idea")).map((t) => ({ title: t.name.replace(/^Big idea: /, ""), text: t.note })) },
    { name: "Combo Book", empty: "", entries: combos.map((c) => f[`combo.${c.name}`] ? { title: c.name, text: c.science } : { title: "???", text: "Not found yet. Mix two tricks on one foe and see what happens.", dim: true }) },
    { name: "Favours", empty: "Nobody has asked Lee for a favour yet. Talk to people in the towns.", entries: favourEntries(f) },
    { name: "Hats", empty: "", entries: HATS.map((h) => h.got(f) ? { title: h.name, text: `Found: ${h.from}. Loughlan is wearing it. Loughlan is wearing all of them.` } : { title: "???", text: "Somewhere, someone still has their hat.", dim: true }) },
    { name: "Ranks", empty: "", entries: [{ title: `Brain Sparks: ${Number(f.brainSparks ?? 0)}`, text: "One for every science question Lee gets right first time, each worth 10 coin. There are about 30 in the story." }, ...MINIGAMES.map((m) => { const r = Number(f[`rank.${m.id}`] ?? 0); return f[`found.${m.id}`] || r ? { title: m.name, text: `${r ? RANK_NAMES[r - 1] : "Not ranked yet"}. ${m.note}` } : { title: "???", text: "A game Lee hasn't found yet.", dim: true }; })] },
  ];
}
