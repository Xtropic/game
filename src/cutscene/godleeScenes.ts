// God Lee's cut scenes, painted live over the game's own place paintings: the lantern rising on Lantern Night and
// the star falling into the quarry. Wordless, like the others: the lines that follow carry the words.
import { Image } from "../core/files";
import { FUNNY, sfx } from "../audio/music";
import type { CutDef, Layer } from "./cutsceneScene";
import { VH, VW, glow, orb, sky, stars, type G } from "./kit";

const L = (pf: number, draw: Layer["draw"]): Layer => ({ pf, draw });
const C = (x: number, y: number, z = 1, r = 0) => ({ x, y, z, r });

const imgs: Record<string, HTMLImageElement> = {};
function pic(src: string): HTMLImageElement { if (!imgs[src]) { const i = new Image(); i.src = src; imgs[src] = i; } return imgs[src]; }
/** A place painting filling the frame (with a margin for the camera), cropped around fx, fy (0..1). */
function place(g: G, src: string, fx: number, fy: number, zoom = 1, filter = "none"): void {
  const im = pic(src); if (!im.complete || !im.naturalWidth) { g.fillStyle = "#1a1a28"; g.fillRect(-40, -40, VW + 80, VH + 80); return; }
  const W = VW + 80, H = VH + 80, iw = im.naturalWidth, ih = im.naturalHeight;
  let cw = iw / zoom, ch = (cw * H) / W; if (ch > ih) { ch = ih; cw = (ch * W) / H; }
  const sx = Math.max(0, Math.min(iw - cw, fx * iw - cw / 2)), sy = Math.max(0, Math.min(ih - ch, fy * ih - ch / 2));
  g.save(); g.filter = filter; g.drawImage(im, sx, sy, cw, ch, -40, -40, W, H); g.restore();
}
const night = (g: G, a: number) => { g.fillStyle = `rgba(14,18,48,${a})`; g.fillRect(-40, -40, VW + 80, VH + 80); };
/** Lee's Lantern Launcher: a brass tube on three legs. */
function launcher(g: G, x: number, y: number, s: number, tilt = 0): void {
  g.save(); g.translate(x, y); g.rotate(tilt); g.scale(s, s);
  g.strokeStyle = "#5a3a1a"; g.lineWidth = 1.2; g.beginPath(); g.moveTo(0, 0); g.lineTo(-5, 8); g.moveTo(0, 0); g.lineTo(5, 8); g.moveTo(0, 0); g.lineTo(0, 9); g.stroke();
  const gr = g.createLinearGradient(-3, -12, 3, -12); gr.addColorStop(0, "#8a5a20"); gr.addColorStop(0.5, "#f0c060"); gr.addColorStop(1, "#8a5a20");
  g.fillStyle = gr; g.save(); g.rotate(-0.5); g.fillRect(-2.5, -16, 5, 16); g.fillStyle = "#3a2a18"; g.fillRect(-3, -17, 6, 2); g.restore();
  g.restore();
}

/** A dark skyline: quarry rocks, or Puddlebrook's roofs and chimneys with lit windows. */
function rim(g: G, t: number): void {
  g.fillStyle = "#0c0a14"; g.beginPath(); g.moveTo(-40, VH + 40);
  for (let x = -40; x <= VW + 40; x += 8) g.lineTo(x, 140 + Math.sin(x * 0.07) * 6 + Math.sin(x * 0.19 + 1) * 4 + (x > 200 && x < 250 ? -14 : 0));
  g.lineTo(VW + 40, VH + 40); g.fill(); void t;
}
function roofs(g: G, t: number): void {
  const R = [[-30, 40, 128, 22], [8, 36, 120, 18], [42, 46, 134, 24], [86, 34, 116, 16], [118, 50, 130, 26], [166, 40, 120, 20], [204, 44, 132, 24], [246, 38, 118, 18], [282, 48, 128, 22], [326, 40, 124, 20]];
  for (const [x, w, y, peak] of R) {
    g.fillStyle = "#1a1220"; g.beginPath(); g.moveTo(x, VH + 40); g.lineTo(x, y); g.lineTo(x + w / 2, y - peak); g.lineTo(x + w, y); g.lineTo(x + w, VH + 40); g.fill();
    g.fillRect(x + w * 0.7, y - peak * 0.9, 4, peak * 0.6); // chimney
    const lit = 0.75 + 0.25 * Math.sin(t * 3 + x);
    g.fillStyle = `rgba(255,190,90,${lit})`; g.fillRect(x + w * 0.25, y + 8, 4, 5); g.fillRect(x + w * 0.6, y + 14, 4, 5);
  }
}

const starfall: CutDef = {
  id: "gl-starfall", music: "lull",
  shots: [
    { dur: 3.6, from: C(160, 84, 1), to: C(160, 90, 1.06), cues: [[0.4, () => sfx.heal()]], layers: [
      L(0, (g, f) => { sky(g, [[0, "#06081c"], [0.6, "#1a2050"], [1, "#3a3a6a"]]); stars(g, 120, f.T, 1, 140); }),
      L(0.3, (g, f) => {
        // the light streaks in from the top left and down behind the quarry's rim
        const p = Math.min(1, f.t / 3.2), hx = 10 + p * 170, hy = -20 + p * 160;
        const tr = g.createLinearGradient(hx - 70, hy - 66, hx, hy); tr.addColorStop(0, "rgba(255,250,220,0)"); tr.addColorStop(1, "rgba(255,250,220,0.95)");
        g.strokeStyle = tr; g.lineWidth = 2.5; g.lineCap = "round"; g.beginPath(); g.moveTo(hx - 70, hy - 66); g.lineTo(hx, hy); g.stroke();
        orb(g, hx, hy, 2.5 + p * 2, "#ffffff", "rgba(255,236,170,.7)", 24 + p * 26);
      }),
      L(0.8, (g, f) => rim(g, f.T)),
    ] },
    { dur: 4.4, from: C(160, 100, 1.5), to: C(160, 104, 1.75), into: "white", shake: (p) => Math.max(0, 3 * (1 - p * 4)), cues: [[0.05, () => FUNNY.star()]], layers: [
      L(0, (g) => sky(g, [[0, "#0a0c24"], [1, "#2e3060"]])),
      L(1, (g, f) => {
        place(g, "painted/quarry/ground.webp", 0.5, 0.6, 1.4, "brightness(0.6) saturate(0.75)"); night(g, 0.4);
        launcher(g, 214, 122, 1.1, 1.3);
        // the crater and the stone, glowing gold and humming; rings of light run out over the ground
        g.fillStyle = "rgba(30,20,10,0.55)"; g.beginPath(); g.ellipse(160, 108, 26, 9, 0, 0, Math.PI * 2); g.fill();
        for (let k = 0; k < 3; k++) { const r = ((f.t * 22 + k * 18) % 54); g.strokeStyle = `rgba(255,220,130,${0.5 * (1 - r / 54)})`; g.lineWidth = 1; g.beginPath(); g.ellipse(160, 106, r * 1.6, r * 0.55, 0, 0, Math.PI * 2); g.stroke(); }
        glow(g, 160, 104, 40 + Math.sin(f.t * 5) * 4, "rgba(255,210,110,0.55)");
        orb(g, 160, 104, 4.5, "#fff4c8", "rgba(255,200,90,.8)", 18);
        g.fillStyle = "rgba(40,24,14,0.85)"; g.beginPath(); g.arc(161.5, 105.5, 3, 0, Math.PI * 2); g.fill(); // its black fusion crust
      }),
    ] },
  ],
};

const lanternNight: CutDef = {
  id: "gl-lantern", music: "hope",
  shots: [
    { dur: 4.8, from: C(160, 100, 1.15), to: C(160, 76, 1), cues: [[0.2, () => sfx.heal()]], layers: [
      L(0, (g, f) => { sky(g, [[0, "#1a1440"], [0.5, "#6a3a6a"], [0.85, "#e8805a"], [1, "#ffb070"]]); stars(g, 50, f.T, 0.7, 60); }),
      L(0.5, (g, f) => {
        // paper lanterns going up all over the town, and Bertram's big one ahead of the rest
        for (let i = 0; i < 16; i++) { const x = 20 + ((i * 53) % 290), y = 160 - ((f.t * (9 + (i % 4) * 3) + i * 13) % 190); glow(g, x, y, 8, "rgba(255,190,90,0.5)"); g.fillStyle = "#ffcc66"; g.fillRect(x - 1.2, y - 2, 2.4, 3.6); }
        const by = 150 - f.t * 26; glow(g, 150, by, 20, "rgba(255,210,120,0.65)"); g.fillStyle = "#ffe08a"; g.fillRect(146, by - 5, 8, 10); g.fillStyle = "#c0702a"; g.fillRect(146, by + 5, 8, 2);
      }),
      L(0.9, (g, f) => roofs(g, f.T)),
    ] },
  ],
};

export const GODLEE_CUTSCENES: CutDef[] = [starfall, lanternNight];
void VH;
