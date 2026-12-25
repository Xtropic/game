// God Lee: Lee's flat cap, which floats over his head as a halo in every form past Burst (Mathew 2026-12-10).
// It starts as his brown tweed cap; new fabrics are earned through the story, minigames and realms, and
// the player picks one in the menu (Menu > Cap). The halo grows with each form; as God Lee it gains gold rays.

export type CapPattern = "tweed" | "check" | "dots" | "crust" | "shell" | "stripe" | "stars" | "plain";
export interface Cap {
  id: string;
  name: string;
  /** Crown, top highlight, peak. */
  body: string; lite: string; dark: string;
  pattern: CapPattern;
  /** Colour of the pattern marks. */
  mark: string;
  /** How it is earned, shown in the menu once it's yours (and as a hint before). */
  how: string;
  /** The hint before it's his, where `how` reads wrongly or tells what happens. */
  hint?: string;
  /** The stage number the story must reach before the hint shows, so a new player isn't told what is coming. */
  from?: number;
  /** Something else that must be so before the hint shows: a game or a realm he has found. */
  after?: string;
  /** Earned when this is true of the save's flags. */
  got: (f: Record<string, unknown>) => boolean;
}

const has = (k: string) => (f: Record<string, unknown>) => !!f[k];

export const CAPS: Cap[] = [
  { id: "tweed", name: "Brown tweed", body: "#6e4c2c", lite: "#93714a", dark: "#40291a", pattern: "tweed", mark: "#2a1a0c", how: "Grandad's old cap. He gave it to Lee years ago, and Lee has worn it ever since.", got: () => true },
  { id: "bap", name: "Bap banap dots", body: "#e8463a", lite: "#ff7a5e", dark: "#9a2420", pattern: "dots", mark: "#fff4c0", how: "Jude taught Lee the family's nonsense word.", from: 2, hint: "Learn the family's nonsense word from Jude.", got: has("glBap") },
  { id: "mango", name: "Mango's shell", body: "#5a8a3a", lite: "#8ab85a", dark: "#2e4e1e", pattern: "shell", mark: "#2a3a14", how: "Said good morning to Mango the turtle.", hint: "Say good morning to Mango the turtle, in Lee's shed.", got: has("glMango") },
  { id: "pottle", name: "Pottle green check", body: "#2a8a4a", lite: "#4ab06a", dark: "#1a5a30", pattern: "check", mark: "#e8c428", how: "Held Mr Pottle's ladder. He said \"Ah!\"", hint: "Hold Mr Pottle's ladder for him.", got: has("glPottleHelp") },
  { id: "lantern", name: "Lantern Night", body: "#b8322a", lite: "#e05a3a", dark: "#6a1a14", pattern: "stars", mark: "#ffd860", how: "Lantern Night: the Launcher went green and flew east.", from: 5, got: (f) => !!(f.glAngry || f.glCalm) },
  { id: "meteor", name: "Meteorite crust", body: "#2a2626", lite: "#4a4444", dark: "#141212", pattern: "crust", mark: "#ffcf50", how: "Held a real meteorite in the old quarry.", from: 7, got: has("glStar") },
  // later in the game (shown as hints until earned)
  { id: "cloud", name: "Cloudspire sky", body: "#6aa8e0", lite: "#a8d4f8", dark: "#3a6a9a", pattern: "plain", mark: "#ffffff", how: "Win a sky-boat race on Cloudspire.", from: 24, got: has("glCapCloud") },
  { id: "clash", name: "Grand Clash stripe", body: "#2a3a8a", lite: "#4a5ab0", dark: "#18204a", pattern: "stripe", mark: "#f2c440", how: "Reach the final of the Grand Clash.", from: 27, got: has("glCapClash") },
  { id: "ducky", name: "Ducky yellow", body: "#f2c42a", lite: "#ffe070", dark: "#b88a10", pattern: "dots", mark: "#ff8a2a", how: "Reach Master rank in the Isopod Derby.", after: "found.derby", got: has("glCapDucky") },
  { id: "brass", name: "Clanghammer brass", body: "#b8863a", lite: "#e0b060", dark: "#6a4a1a", pattern: "check", mark: "#4a3010", how: "Restart Clanghammer's great engine.", from: 34, got: has("glCapBrass") },
  { id: "sailor", name: "Tidewhistle sailor", body: "#1e2e5a", lite: "#3a4e8a", dark: "#101830", pattern: "stripe", mark: "#ffffff", how: "Keep Tidewhistle's shell afloat.", from: 41, got: has("glCapSailor") },
  { id: "lava", name: "Emberglen lava", body: "#3a1a14", lite: "#5a2a1a", dark: "#1a0a08", pattern: "crust", mark: "#ff6a20", how: "End the Emberglen feud.", from: 51, got: has("glCapLava") },
  { id: "yak", name: "Frostmoor yak wool", body: "#e8e0d0", lite: "#fffaf0", dark: "#a89c88", pattern: "tweed", mark: "#8a7c68", how: "Find Frostmoor's lost sled-hounds.", from: 64, got: has("glCapYak") },
  { id: "dune", name: "Sunmarch dune", body: "#d8a860", lite: "#f0cc88", dark: "#9a7038", pattern: "stripe", mark: "#a86a2a", how: "Cross the Sunmarch desert with the caravan.", from: 60, got: has("glCapDune") },
  { id: "skyreef", name: "Skyreef fog", body: "#eef2f6", lite: "#ffffff", dark: "#9ab4cc", pattern: "stripe", mark: "#6aa8e0", how: "Help a ropewalker, high above the fog.", after: "realm.skyreef", from: 30, got: has("glCapSkyreef") },
  { id: "owl", name: "Library owl", body: "#1e4a4a", lite: "#3a6e6a", dark: "#0e2a2a", pattern: "plain", mark: "#c8a040", how: "Find a library nobody has read in for a very long time.", after: "realm.sunken", from: 30, got: has("glCapSunken") },
  { id: "island", name: "Island Maker", body: "#2e6a2a", lite: "#7ab04a", dark: "#0e2e5a", pattern: "dots", mark: "#d8b878", how: "Make an island with rivers, forest and more.", from: 30, got: has("glCapIsland") },
  { id: "hmm", name: "Pottle's Hmm", body: "#5a5a4a", lite: "#7a7a68", dark: "#34342a", pattern: "plain", mark: "#2a8a4a", how: "Reach Master rank in Mr Pottle Says.", after: "found.pottle", from: 30, got: has("glCapHmm") },
  { id: "why", name: "Why? Why? Why?", body: "#c83a2a", lite: "#e8604a", dark: "#7a2018", pattern: "dots", mark: "#f08a3a", how: "Reach Master rank in Jude's Why Chain.", after: "found.why", from: 30, got: has("glCapWhy") },
  { id: "prism", name: "Prism", body: "#3a4aa8", lite: "#6a7ad8", dark: "#1a2460", pattern: "stripe", mark: "#ffe070", how: "Reach Master rank in Light Bender.", after: "found.light", from: 30, got: has("glCapPrism") },
  { id: "shadow", name: "Cave shadow", body: "#2a2420", lite: "#4a4038", dark: "#140f0c", pattern: "crust", mark: "#d8b878", how: "Reach Master rank in Shadow Cave.", after: "found.cave", from: 30, got: has("glCapShadow") },
  { id: "starmap", name: "Star map", body: "#141a3a", lite: "#2a3466", dark: "#0a0e20", pattern: "stars", mark: "#ffffff", how: "Fill every page of Lee's field notes.", from: 30, got: has("glCapStarmap") },
  { id: "professor", name: "Professor Lee", body: "#5a2a6a", lite: "#8a4a9a", dark: "#2a1234", pattern: "check", mark: "#f2c440", how: "Reach Master rank in every minigame.", from: 30, got: has("glCapProf") },
];
export const CAP = (id: unknown): Cap => CAPS.find((c) => c.id === id) ?? CAPS[0];
/** How to earn a cap Lee hasn't got yet, without telling him what is still to come. */
export const capHint = (c: Cap, f: Record<string, unknown>): string => (Number(String(f.stage ?? "").slice(1)) >= (c.from ?? 0) ? c.hint ?? c.how : "Keep going with the story. This one is further on.");
/** The caps on Lee's page: his own, and those he could be earning by now. The rest aren't mentioned. */
export const capsShown = (f: Record<string, unknown>): Cap[] => CAPS.filter((c) => c.got(f) || (Number(String(f.stage ?? "").slice(1)) >= (c.from ?? 0) && (!c.after || !!f[c.after])));
export const capsOwned = (f: Record<string, unknown>): Cap[] => CAPS.filter((c) => c.got(f));
/** The cap Lee is wearing (the flag glCap), if he still has it; else his tweed. */
export const capWorn = (f: Record<string, unknown>): Cap => { const c = CAP(f.glCap); return c.got(f) ? c : CAPS[0]; };
/** Caps earned since the player was last told; marks them told. */
export function newCaps(f: Record<string, unknown>): Cap[] {
  const out = CAPS.filter((c) => c.id !== "tweed" && c.got(f) && !f[`cap.${c.id}`]);
  for (const c of out) f[`cap.${c.id}`] = true;
  return out;
}

/**
 * Draws the cap, centred at (0,0) in the context's current transform, s units wide-ish, at canvas scale k.
 * Seen from a little above and the front, with the peak pointing right. gold = God Lee's gilt sheen.
 */
export function drawCap(g: CanvasRenderingContext2D, cap: Cap, sc: number, k: number, gold = false): void {
  const P = (v: number) => v * k;
  // the peak (snap brim), jutting out at the front
  g.fillStyle = cap.dark; g.beginPath(); g.moveTo(P(2 * sc), P(-0.2 * sc)); g.quadraticCurveTo(P(8.2 * sc), P(-0.4 * sc), P(8.4 * sc), P(0.6 * sc)); g.quadraticCurveTo(P(6 * sc), P(1.6 * sc), P(1.5 * sc), P(1 * sc)); g.closePath(); g.fill();
  // the crown: a low, flat dome sloping forward onto the peak
  const crown = () => { g.beginPath(); g.moveTo(P(-5.6 * sc), P(0.9 * sc)); g.quadraticCurveTo(P(-5.8 * sc), P(-2.6 * sc), P(-1 * sc), P(-2.8 * sc)); g.quadraticCurveTo(P(4.6 * sc), P(-2.6 * sc), P(6.2 * sc), P(0.2 * sc)); g.quadraticCurveTo(P(1 * sc), P(1.8 * sc), P(-5.6 * sc), P(0.9 * sc)); };
  g.fillStyle = cap.body; crown(); g.fill();
  g.save(); crown(); g.clip();
  g.fillStyle = cap.lite; g.beginPath(); g.ellipse(P(-1.4 * sc), P(-1.7 * sc), P(3.2 * sc), P(0.8 * sc), -0.05, 0, Math.PI * 2); g.fill();
  g.fillStyle = cap.mark; g.strokeStyle = cap.mark;
  const R = (i: number, n: number) => Math.abs(Math.sin(i * 12.9898 + n * 78.233) * 43758.5453) % 1;
  if (cap.pattern === "tweed") for (let i = 0; i < 26; i++) { g.globalAlpha = 0.5; g.fillRect(P((R(i, 1) - 0.5) * 11 * sc), P((R(i, 2) - 0.75) * 4 * sc), P(0.35 * sc + 0.3), P(0.25 * sc + 0.3)); }
  else if (cap.pattern === "dots") for (let i = 0; i < 9; i++) { g.beginPath(); g.arc(P((R(i, 1) - 0.5) * 10 * sc), P((R(i, 2) - 0.8) * 3.4 * sc), P(0.5 * sc), 0, 7); g.fill(); }
  else if (cap.pattern === "check") { g.globalAlpha = 0.55; g.lineWidth = P(0.25 * sc); for (let i = -6; i <= 6; i += 2) { g.beginPath(); g.moveTo(P(i * sc), P(-3 * sc)); g.lineTo(P((i + 1.2) * sc), P(1.5 * sc)); g.stroke(); } for (let j = -2.4; j <= 1; j += 1.1) { g.beginPath(); g.moveTo(P(-6 * sc), P(j * sc)); g.lineTo(P(6.5 * sc), P((j + 0.2) * sc)); g.stroke(); } }
  else if (cap.pattern === "stripe") { g.globalAlpha = 0.85; for (let j = -2.2; j <= 0.8; j += 1.2) { g.fillRect(P(-6 * sc), P(j * sc), P(13 * sc), P(0.35 * sc)); } }
  else if (cap.pattern === "stars") for (let i = 0; i < 8; i++) { const sx = (R(i, 1) - 0.5) * 10 * sc, sy = (R(i, 2) - 0.8) * 3.2 * sc, r = 0.45 * sc; g.fillRect(P(sx - r * 0.25), P(sy - r), P(r * 0.5), P(r * 2)); g.fillRect(P(sx - r), P(sy - r * 0.25), P(r * 2), P(r * 0.5)); }
  else if (cap.pattern === "crust") { g.lineWidth = P(0.22 * sc); g.globalAlpha = 0.9; for (let i = 0; i < 6; i++) { let px = (R(i, 1) - 0.5) * 10 * sc, py = (R(i, 2) - 0.8) * 3 * sc; g.beginPath(); g.moveTo(P(px), P(py)); for (let j = 0; j < 3; j++) { px += (R(i, 3 + j) - 0.4) * 2.4 * sc; py += (R(i, 6 + j) - 0.5) * 1.2 * sc; g.lineTo(P(px), P(py)); } g.stroke(); } }
  else if (cap.pattern === "shell") { g.lineWidth = P(0.22 * sc); g.globalAlpha = 0.8; for (let i = -2; i <= 2; i++) { g.beginPath(); const cx = i * 2.3 * sc, cy2 = -1.2 * sc + (i % 2) * 0.6 * sc; for (let a = 0; a < 6; a++) { const an = (a / 6) * Math.PI * 2; const px = cx + Math.cos(an) * 1.1 * sc, py = cy2 + Math.sin(an) * 0.7 * sc; if (a) g.lineTo(P(px), P(py)); else g.moveTo(P(px), P(py)); } g.closePath(); g.stroke(); } }
  g.globalAlpha = 1;
  if (gold) { g.globalCompositeOperation = "lighter"; g.fillStyle = "rgba(255,200,80,0.35)"; g.fillRect(P(-7 * sc), P(-4 * sc), P(16 * sc), P(7 * sc)); g.globalCompositeOperation = "source-over"; }
  g.restore();
  // the seam from the crown down to the peak
  g.strokeStyle = gold ? "#fff4c0" : "rgba(20,12,6,0.6)"; g.lineWidth = P(0.3 * sc); g.beginPath(); g.moveTo(P(-1 * sc), P(-2.7 * sc)); g.quadraticCurveTo(P(3 * sc), P(-1.8 * sc), P(5.6 * sc), P(0.2 * sc)); g.stroke();
}
