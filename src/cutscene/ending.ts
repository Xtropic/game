// The end of God Lee, after the egg: what this player did (read from the save, so no two are quite the same), then the
// family's credits. Every line here is a thing that happened: a land Lee broke with says so, and one he mended says that.
import { sfx } from "../audio/music";
import { critterLook } from "../edition/company";
import { hatsOwned } from "../edition/hats";
import { REALMS, owner } from "../edition/kingdom";
import { hasPaintedFig } from "../battle/painted";
import type { Flags } from "../story/story";
import type { CutDef, Shot } from "./cutsceneScene";
import { C, L, fig, friendsOf, lantern, lanterns, lighthouse, night, place, words } from "./moments";
import { VH, VW, clamp01, cloudSea, embers, glow, orb, rays, ridge, rnd, sky, smooth, stars, type G } from "./kit";

export interface Pet { id: string; name: string; species: string; }
const F = "Georgia, serif";
/** One line along the bottom of the picture, big enough for the far side of the room, and a smaller one under it. */
function line(g: G, t: number, big: string, small = "", out = 1): void { // out: gone again before the next picture melts in
  const a = clamp01((t - 0.35) / 0.5) * out, b = clamp01((t - 0.9) / 0.5) * out, y = small ? 137 : 143;
  const gr = g.createLinearGradient(0, 100, 0, 162); gr.addColorStop(0, "rgba(8,6,16,0)"); gr.addColorStop(0.55, `rgba(8,6,16,${0.72 * a})`); gr.addColorStop(1, `rgba(8,6,16,${0.85 * a})`); g.fillStyle = gr; g.fillRect(-120, 100, VW + 240, 90);
  g.textAlign = "center"; g.lineJoin = "round"; g.strokeStyle = "rgba(10,6,16,0.85)";
  let s = 11.5; g.font = `bold ${s}px ${F}`; const w = g.measureText(big).width; if (w > 272) { s *= 272 / w; g.font = `bold ${s}px ${F}`; }
  g.globalAlpha = a; g.lineWidth = 2.4; g.strokeText(big, 160, y); g.fillStyle = "#ffe9b0"; g.fillText(big, 160, y);
  if (small) { let z = 8; g.font = `italic ${z}px ${F}`; const v = g.measureText(small).width; if (v > 272) { z *= 272 / v; g.font = `italic ${z}px ${F}`; } g.globalAlpha = b; g.lineWidth = 1.8; g.strokeText(small, 160, y + 13); g.fillStyle = "#fff6e4"; g.fillText(small, 160, y + 13); }
  g.globalAlpha = 1;
}
const chime: [number, () => void][] = [[0.35, () => sfx.heal()]];
const page = (big: string, small: string, layers: Shot["layers"], o: Partial<Shot> = {}): Shot => ({ dur: 3.4, from: C(152, 90, 1.1), to: C(168, 88, 1.02), ease: "linear", into: "dissolve", vignette: 0.35, cues: chime, layers, over: (g, f) => { g.save(); line(g, f.t, big, small, clamp01(((1 - f.p) * (o.dur ?? 3.4)) / 0.45)); g.restore(); }, ...o });
/** A land: its own painting, Lee and Charlee standing in it. A friendship still broken shows a little of the grey. */
const land = (id: string, fx: number, fy: number, z: number, big: string, small: string, sad = false, who: [string, number, number, number][] = []): Shot => page(big, small, [
  L(1, (g) => { place(g, id, fx, fy, z, sad ? "saturate(0.35) brightness(0.8)" : "saturate(1.1)"); for (const [w, x, y, h] of who) fig(g, w, x, y, h, { flip: x > 160 }); }),
]);

/** The ones in the far places, whom nobody had come for until Lee did. */
const WENT: [string, string][] = [["gurgle", "Old Clonk has a home that fits"], ["humdrum", "Thrum called, and you climbed up"], ["hurtle", "Magnus got home from the mine"], ["countess", "The boot crabs found their captain"], ["kettle", "The All's Well bell rings again"], ["morning", "The Thousand Mornings are shining"], ["glitterway", "Old Grumble has stopped waiting"], ["muddlewood", "Bramblebeard knows his friends now"]];
/** A list on the wall of the shed, a lantern lighting beside each line. */
const list = (title: string, lines: string[]): Shot => ({ dur: 3 + lines.length * 0.6, from: C(160, 90, 1.02), to: C(160, 90, 1.05), ease: "linear", into: "dissolve", vignette: 0.4, cues: lines.map((_, i) => [0.5 + i * 0.5, () => sfx.pickup()] as [number, () => void]), layers: [L(0.4, (g) => { place(g, "shed", 0.5, 0.4, 1.5, "brightness(0.5)"); })],
  over: (g, fr) => { g.textAlign = "left"; g.lineJoin = "round"; const out = clamp01(((1 - fr.p) * (3 + lines.length * 0.6)) / 0.45), gap = lines.length > 6 ? 13.5 : 17, y0 = 100 - ((lines.length - 1) * gap) / 2; g.globalAlpha = out; words(g, fr.t, title, "", 160, y0 - (gap > 14 ? 18 : 14), 13); lines.forEach((s, i) => { const a = clamp01((fr.t - 0.5 - i * 0.5) / 0.25) * out; g.globalAlpha = a; g.font = `bold 9.5px ${F}`; const y = y0 + i * gap + 3; g.strokeStyle = "rgba(10,6,16,0.9)"; g.lineWidth = 2; lantern(g, 56, y - 3, 1.1); g.textAlign = "left"; g.strokeText(s, 68, y); g.fillStyle = "#fff4dc"; g.fillText(s, 68, y); }); g.globalAlpha = 1; } });

const count = (n: number): string => ["No", "One", "Two", "Three", "Four", "Five", "Six", "Seven", "Eight", "Nine", "Ten"][n] ?? String(n);
/** What Lee did, one picture at a time. */
export function remember(f: Flags, all: Pet[]): CutDef {
  const pets = all.filter((p) => p.id !== "ash"); // Charlee has his own place in every picture
  const shots: Shot[] = [page("It started with a bang.", "", [
    L(1, (g, fr) => { place(g, "quarry", 0.5, 0.6, 1.5, "brightness(0.7)"); night(g, 0.42); glow(g, 160, 96, 60, "rgba(255,210,120,0.7)"); orb(g, 160, 99, 3.4, "#fffbe8", "rgba(255,214,110,0.9)", 22 + Math.sin(fr.T * 3) * 3); fig(g, "lee", 122, 118, 58); fig(g, "charlee", 196, 116, 34, { flip: true }); }),
  ], { into: "black", dur: 3.6 })];
  const rift = (k: string, kept = ""): [string, boolean] => (f[`kd.broken.${k}`] ? ["There's a friendship there still to mend.", true] : f[`kd.mended.${k}`] ? ["You broke a friendship there. Then you went back and mended it.", false] : [kept, false]);
  const cs = rift("cloudspire", "You learned to point the Light."), ch = rift("clanghammer", "The great engine is turning again."), eg = rift("emberglen", "Two chiefs, one warm spring."), sm = rift("sunmarch", "The water came back.");
  shots.push(land("cloudspire", 0.5, 0.42, 1.5, "Cloudspire", cs[0], cs[1], [["nan", 206, 112, 40]]));
  shots.push(land("greyvillage", 0.5, 0.45, 1.3, "Greyford", "You gave it its colour back.", false, [["hetty", 196, 108, 36]]));
  shots.push(land("clanghammer", 0.5, 0.42, 1.5, "Clanghammer", ch[0], ch[1], ch[1] ? [] : [["b/rc-snooze", 196, 110, 44]]));
  shots.push(land("tidewhistle", 0.5, 0.5, 1.6, "Tidewhistle", "It was sinking. Now it floats.", false, [["clatter", 194, 110, 42]]));
  shots.push(land("emberglen", 0.46, 0.45, 1.7, "Emberglen", eg[0], eg[1], eg[1] ? [] : [["grimma", 62, 112, 42], ["bolli", 88, 114, 42]]));
  shots.push(land("sunmarch", 0.5, 0.45, 1.6, "Sunmarch", sm[0], sm[1], sm[1] ? [] : [["azar", 196, 112, 42]]));
  shots.push(land("frostmoor", 0.42, 0.42, 1.7, "Frostmoor", "You followed Charlee's nose and brought the hounds home.", false, [["oyun", 198, 112, 42], ["charlee", 128, 112, 28]]));

  // the people: how he treated the ones who had hurt him
  if (f.glForgaveKade || f.glWentBack) shots.push(page(f.glForgaveKade ? "Kade let you down. You forgave him." : "Kade let you down. You still went back for him.", "", [
    L(0, (g) => { sky(g, [[0, "#4a3a7a"], [0.45, "#d8688a"], [0.75, "#ffa45e"], [1, "#ffe0a0"]]); orb(g, 236, 70, 13, "#fff2c0", "rgba(255,196,110,0.8)", 90); }), L(0.3, (g, fr) => cloudSea(g, 92, fr.T, "#ffdcae", "#a85a86", 5, 3)),
    L(1, (g) => { g.fillStyle = "#6e4630"; g.fillRect(-60, 118, VW + 120, 90); g.fillStyle = "#8a5a3c"; g.fillRect(-60, 118, VW + 120, 5); fig(g, "lee", 126, 124, 78); fig(g, "charlee", 78, 124, 42); fig(g, "kade", 174, 124, 76, { flip: true }); fig(g, "pip", 214, 124, 52); }),
  ]));
  shots.push(page(f.glSkyeHome ? "You talked to Skye when it would have been easier to fight." : "Skye slept for a week, and woke up at home.", "", [
    L(1, (g, fr) => { place(g, "puddlebrook", 0.52, 0.5, 2.6, "saturate(1.1)"); night(g, 0.28); fig(g, "npc3", 132, 122, 76); fig(g, "skye", 184, 122, 72, { flip: true }); for (let i = 0; i < 6; i++) lantern(g, 30 + i * 52, 28 + Math.sin(fr.T + i) * 3, 1.3); }),
  ]));
  shots.push(page(f.glEndSeal ? "You gave Lord Umbrax a quiet room, a kettle and a shelf of books." : f.glEndGrey ? "Lord Umbrax is still out there, in the last patch of grey." : "You gave Lord Umbrax one small spark, to start again.", "", f.glEndSeal ? [
    L(0.1, (g, fr) => { sky(g, [[0, "#141a40"], [0.7, "#4a5a90"], [1, "#a88aa0"]]); stars(g, 80, fr.T, 1, 100); }),
    L(1, (g, fr) => { g.fillStyle = "#1c2a54"; g.fillRect(-60, 108, VW + 120, 120); for (let i = 0; i < 40; i++) { g.fillStyle = `rgba(255,220,150,${0.35 * rnd(i, 1)})`; g.fillRect(130 + rnd(i, 2) * 60 + Math.sin(fr.T + i) * 2, 112 + rnd(i, 3) * 30, 8, 0.8); } g.fillStyle = "#26242e"; g.beginPath(); g.ellipse(160, 112, 46, 13, 0, 0, 7); g.fill(); g.fillStyle = "#8a8698"; g.fillRect(142, 76, 36, 34); g.fillStyle = "#4a4660"; g.beginPath(); g.moveTo(137, 77); g.lineTo(160, 56); g.lineTo(183, 77); g.fill(); glow(g, 160, 91, 34, "rgba(255,206,120,0.8)"); g.fillStyle = "#ffe6a8"; g.beginPath(); g.arc(160, 91, 6.5, 0, 7); g.fill(); g.strokeStyle = "#4a4660"; g.lineWidth = 1; g.beginPath(); g.moveTo(160, 84.5); g.lineTo(160, 97.5); g.moveTo(153.5, 91); g.lineTo(166.5, 91); g.stroke(); }),
  ] : f.glEndGrey ? [
    L(0.3, (g) => place(g, "gloam", 0.5, 0.4, 2, "brightness(0.8)")), L(1, (g) => { glow(g, 160, 100, 70, "rgba(190,190,210,0.35)"); fig(g, "umbrax", 160, 122, 66); }),
  ] : [
    L(0.3, (g) => { g.save(); g.translate(0, 24); place(g, "teashop", 0.62, 0, 1.15, "brightness(0.85)"); g.restore(); }), L(1, (g, fr) => { fig(g, "nan", 194, 122, 58); fig(g, "umbrax", 136, 122, 74); g.save(); g.globalCompositeOperation = "lighter"; orb(g, 150, 86, 1.6 + Math.sin(fr.T * 5) * 0.3, "#fff8d8", "rgba(255,206,110,0.9)", 20); g.restore(); }),
  ]));

  // everybody who joined, walking past
  const who = friendsOf(f), n = who.length;
  if (n) { const step = 17, span = n * step; shots.push(page(n === 1 ? "One friend came to stay at the lighthouse." : `${count(n)} friends came to stay at the lighthouse.`, "They came because you asked.", [
    L(0, (g) => { sky(g, [[0, "#3a7ac8"], [0.7, "#a8d8f0"], [1, "#fff0d0"]]); }), L(0.2, (g) => ridge(g, 3, 96, 22, "#5a8ab0", "#a8c8d8", "rgba(255,255,255,0.7)")),
    L(1, (g, fr) => { g.fillStyle = "#6a9a48"; g.fillRect(-120, 104, VW + 240, 120); g.fillStyle = "#d8b880"; g.fillRect(-120, 110, VW + 240, 9); const from = Math.min(150, 300 - 40), x0 = n > 14 ? from - (fr.t / Math.min(10, 2.5 + n * 0.17)) * (span - 200) : 160 - span / 2 + step / 2; who.forEach((id, i) => { const x = x0 + i * step - (n > 14 ? 110 : 0); if (x > -60 && x < VW + 60) fig(g, id, x, 114 + (i % 2) * 4 - Math.abs(Math.sin(fr.T * 6 + i)) * 1.4, 56); }); }),
  ], { dur: Math.min(10, 3.4 + n * 0.17), from: C(160, 88, 1), to: C(160, 88, 1.02) })); }

  // every critter, with the name it was given
  const seen = pets.map((p) => ({ ...p, look: critterLook(p.id, p.species).split(":")[0] })).filter((p) => p.look === "starwing" || p.id === "gl-starwing" || hasPaintedFig(p.look)).map((p) => (p.id === "gl-starwing" ? { ...p, look: "starwing" } : p));
  for (let i = 0; i < Math.min(18, seen.length); i += 6) { const row = seen.slice(i, i + 6); shots.push(page(i ? "...and them." : pets.length === 1 ? "One critter trusted you." : `${count(pets.length)} critters trusted you.`, "", [
    L(1, (g, fr) => { place(g, "orchard", 0.5, 0.4, 1.8, "saturate(1.1) brightness(1.05)"); row.forEach((p, k) => { const x = 160 + (k - (row.length - 1) / 2) * 46, y = 84 + (k % 2) * 13, hop = Math.max(0, Math.sin(fr.T * 4 + k * 1.3)) * 4; g.save(); g.translate(x, y - hop); const s = fr.t < 0.2 + k * 0.12 ? 0 : 1; g.scale(s, s); fig(g, `b/${p.look}`, 0, 0, p.look === "starwing" ? 48 : 34); g.restore(); if (s) { let z = 8; g.font = `bold ${z}px ${F}`; const w = g.measureText(p.name).width; if (w > 44) { z *= 44 / w; g.font = `bold ${z}px ${F}`; } g.textAlign = "center"; g.lineWidth = 2; g.strokeStyle = "rgba(20,30,10,0.9)"; g.strokeText(p.name, x, y + 11); g.fillStyle = "#fff"; g.fillText(p.name, x, y + 11); } }); }),
  ], { cues: [[0.3, () => sfx.pickup()]], dur: 3.8 })); }

  // the other things he got up to
  const N = (k: string) => Number(f[k] ?? 0), held = REALMS.filter((r) => owner(f, r.id) === "lee").length, hats = hatsOwned(f).length;
  const also = [held > 1 ? `${held} places fly your lantern on the map` : "", N("rank.derby") >= 4 ? "Bap is the fastest isopod in Puddlebrook" : "", N("rank.pottle") >= 4 ? "Mr Pottle said \"Hmm!\" and meant it" : "", N("rank.why") >= 4 ? "Jude ran out of whys" : "", hats ? `${hats} woolly hat${hats > 1 ? "s" : ""} for Loughlan's cold head` : "", N("isl.species") ? `${N("isl.species")} kinds of life on your own island` : "", N("glLeaves") ? `${N("glLeaves")} leaves for Nan` : "", Object.keys(f).some((k) => k.startsWith("won.tourney.") && f[k]) ? "A cup from the Critter League" : ""].filter(Boolean);
  const went = WENT.filter(([k]) => f[`${k}.done`]).map(([, s]) => s);
  if (went.length === 1) also.unshift(went[0]);
  if (went.length > 1) shots.push(list("Somebody went back for them:", went));
  if (also.length > 1) shots.push(list("And don't forget:", also.slice(0, 6)));

  // home
  shots.push(page("And every single time, you came home.", "", [
    L(0.1, (g) => { sky(g, [[0, "#5a6ac0"], [0.5, "#f0a0a0"], [0.8, "#ffd08a"], [1, "#fff0c0"]]); orb(g, 78, 104, 17, "#fff8d8", "rgba(255,214,130,0.9)", 120); }),
    L(0.4, (g, fr) => { g.fillStyle = "#4a6aa0"; g.fillRect(-80, 116, VW + 160, 140); for (let i = 0; i < 40; i++) { g.fillStyle = `rgba(255,236,180,${0.55 * rnd(i, 1)})`; g.fillRect(50 + rnd(i, 2) * 60 + Math.sin(fr.T * 1.5 + i) * 3, 118 + rnd(i, 3) * 40, 10, 0.9); } }),
    L(1, (g, fr) => { lighthouse(g, fr.T, 0.35, 232, 118); fig(g, "b/glgod", 176, 119, 46, { flip: true }); fig(g, "charlee", 150, 119, 24, { flip: true }); }),
  ], { dur: 5, from: C(168, 92, 1.16), to: C(160, 88, 1), cues: [[0.3, () => sfx.heal()], [1.4, () => sfx.pickup()]] }));
  return { id: "gl-remember", music: "home", shots };
}

/** The family, one at a time, then everyone. */
const CAST: [string, string, string, number, string, string][] = [
  ["b/glgod", "LEE", "The one and only. Inventor. God Lee.", 150, "#ffc93a", "#c85a1e"],
  ["charlee", "CHARLEE", "Best dog in the world", 84, "#4ab8c8", "#1e5a8a"],
  ["mum", "ORLA", "Always reads the small print", 150, "#5a78c0", "#28366e"],
  ["dad", "DADDY", "Two dreams. Both came true, sort of.", 150, "#4a9a68", "#1c5038"],
  ["jude", "JUDE", "Fuses, sparklers and commentary", 140, "#e85a4a", "#8a2030"],
  ["loughlan", "LOUGHLAN", "\"Ba!\"", 128, "#7ac0e8", "#3a6aa8"],
  ["granny", "GRANNY", "The biggest laugh in Haloria", 150, "#f06ab0", "#8a2a6a"],
  ["grandad", "GRANDAD", "Golf expert. Just ask him.", 150, "#8ab04a", "#3a5a28"],
  ["nan", "NAN TILLY", "Not today, thank you.", 146, "#a88ad8", "#4a3a80"],
];
export function credits(f: Flags): CutDef {
  const how = f.glEndSeal ? "The Quiet Island" : f.glEndGrey ? "The Lonely Grey" : "A Spark to Start Again";
  const shots: Shot[] = [{ dur: 3.6, from: C(160, 92, 1.1), to: C(160, 84, 1), into: "white", bloom: 0.95, cues: [[0.05, () => sfx.join()]], layers: [
    L(0, (g, fr) => { sky(g, [[0, "#20265e"], [0.55, "#8a4a8a"], [1, "#ffb870"]]); rays(g, 160, 96, fr.T, "rgba(255,240,190,0.6)", 14, 240); }), L(0.4, (g, fr) => lanterns(g, 30, fr.T + 6)),
    L(1, (g) => { fig(g, "b/glgod", 160, 158, 96, { shadow: false }); fig(g, "charlee", 218, 156, 44, { flip: true, shadow: false }); fig(g, "b/starwing", 92, 122, 50, { shadow: false }); }),
  ], over: (g, fr) => words(g, fr.t, "GOD LEE", how, 160, 50, 34, { smallSize: 12, gap: 17 }) }];
  CAST.forEach(([who, name, what, h, a, b], i) => { const left = i % 2 === 0, x = left ? 92 : 232, tx = left ? 222 : 92; shots.push({ dur: 2.7, from: C(160, 90, 1), to: C(160, 90, 1.03), ease: "linear", into: "cut", vignette: 0.25, bloom: 0.5, bars: 0.06, cues: [[0.02, () => sfx.next()]], layers: [
    L(0, (g, fr) => { const gr = g.createLinearGradient(0, 0, VW, VH); gr.addColorStop(0, a); gr.addColorStop(1, b); g.fillStyle = gr; g.fillRect(-60, -60, VW + 120, VH + 120); g.globalAlpha = 0.35; lanterns(g, 14, fr.T + i * 3, true); g.globalAlpha = 1; }),
    L(1, (g, fr) => { const k = 1 - (1 - clamp01(fr.t / 0.3)) ** 3; fig(g, who, x + (1 - k) * (left ? -120 : 120), 92 + h / 2, h, { flip: !left && who !== "loughlan", shadow: false }); }),
  ], over: (g, fr) => { g.font = `bold 30px ${F}`; const s = Math.min(30, (30 * 140) / g.measureText(name).width); words(g, fr.t, name, "", tx, 88, s); const c = clamp01((fr.t - 0.5) / 0.3); g.globalAlpha = c; g.textAlign = "center"; let z = 9.5; g.font = `italic ${z}px ${F}`; const w = g.measureText(what).width; if (w > 146) { z *= 146 / w; g.font = `italic ${z}px ${F}`; } g.lineJoin = "round"; g.lineWidth = 2.2; g.strokeStyle = "rgba(20,10,20,0.75)"; g.strokeText(what, tx, 105); g.fillStyle = "#fff8ea"; g.fillText(what, tx, 105); } }); });
  // the dedication: Mathew's words, nothing else on the screen
  shots.push({ dur: 6, from: C(160, 100, 1.12), to: C(160, 84, 1), into: "fade", bloom: 0.95, cues: [[0.6, () => sfx.heal()], [2, () => sfx.pickup()]], layers: [
    L(0.1, (g, fr) => { sky(g, [[0, "#0c0e30"], [0.5, "#33306e"], [1, "#a8607a"]]); stars(g, 110, fr.T, 1, 130); }), L(0.4, (g, fr) => lanterns(g, 34, fr.T + 9)),
    L(1, (g, fr) => { g.fillStyle = "#17121e"; g.beginPath(); g.moveTo(-60, 240); for (let x = -60; x <= VW + 60; x += 10) g.lineTo(x, 146 + Math.sin(x * 0.03) * 7); g.lineTo(VW + 60, 240); g.fill(); embers(g, 10, fr.T, 60, 260, 150, 60); [["grandad", 74, 34], ["granny", 92, 34], ["dad", 112, 38], ["mum", 128, 36], ["b/glgod", 156, 34], ["charlee", 182, 19], ["jude", 202, 25], ["loughlan", 222, 24], ["nan", 244, 32]].forEach(([w, x, h]) => fig(g, w as string, x as number, 149 + Math.sin((x as number) * 0.03) * 4, h as number, { shadow: false })); }),
  ], over: (g, fr) => { words(g, fr.t, "Made for Lee,", "", 160, 62, 24, { at: 0.5 }); words(g, fr.t, "with love from Uncle Mathew.", "", 160, 86, 16, { at: 1.3, col: "#ffe9b0" }); } });
  shots.push({ dur: 6, from: C(160, 90, 1), into: "fade", bloom: 0.8, layers: [L(0.1, (g, fr) => { sky(g, [[0, "#0a0c28"], [1, "#2a2858"]]); stars(g, 120, fr.T, 1, VH); })],
    over: (g, fr) => { const a = smooth(0.1, 0.8, fr.t); g.globalAlpha = a; g.textAlign = "center"; const row = (s: string, y: number, z: number, col: string, st = "") => { g.font = `${st} ${z}px ${F}`; g.fillStyle = col; g.fillText(s, 160, y); }; row("With the voices of", 46, 9, "#ffe9b0", "italic"); row("Lee, Orla, Daddy, Jude,", 63, 13, "#fff6e4", "bold"); row("Grandad, Granny and Amy", 79, 13, "#fff6e4", "bold"); row("Baby sounds from Wikimedia Commons:", 107, 6.6, "#e0d8c8"); row("reinsamba (CC BY 3.0), Litlok (CC BY-SA 4.0) and stephan", 117, 6.6, "#e0d8c8"); g.globalAlpha = 1; } });
  return { id: "gl-credits", music: "hope", shots };
}

/** Both parts of the ending, painted from the save. */
export const ENDING: Record<string, (f: Flags, pets: Pet[]) => CutDef> = { "gl-remember": remember, "gl-credits": credits };
