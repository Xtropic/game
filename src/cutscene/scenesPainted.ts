// Painted versions of the cut scenes: the same beats as scenes.ts, on hand-painted plates (plates.ts) with the
// painted cast standing in them. A painted scene plays when all its plates have loaded; otherwise the drawn
// version in scenes.ts plays, so a missing file never leaves a hole in the story.
import type { CutDef, Layer } from "./cutsceneScene";
import { sfx } from "../audio/music";
import { setGroundShadow } from "../battle/painted";
import { figure, fire, flakes, focusLines, glow, smoke, smooth as sm, VH, VW } from "./kit";
import { blaze, plateImg, sparks, birds, chimney, dawnGrade, dew, hasPlates, mist, motes, onPlate, plate, px, py, ripples, steam, sun, PS } from "./plates";
import { CUTSCENES } from "./scenes";

const L = (pf: number, draw: Layer["draw"]): Layer => ({ pf, draw });
const C = (x: number, y: number, z = 1, r = 0) => ({ x, y, z, r });

/** A painted figure standing in a plate: feet at plate (x, y), `hpx` plate px tall, on a soft contact shadow that
 *  spreads away from the light (`lean` > 0 casts it to the right), in place of the battle stage's hard ellipse. */
function fig(g: CanvasRenderingContext2D, look: string, x: number, y: number, hpx: number, pose: Parameters<typeof figure>[5], opts: Parameters<typeof figure>[6] = {}, lean = 0.4, dark = 0.62, h = 52): void {
  onPlate(g, () => {
    g.save(); g.filter = `blur(${Math.max(2, hpx * 0.02)}px)`;
    const gr = g.createRadialGradient(x + lean * hpx * 0.12, y, 0, x + lean * hpx * 0.12, y, hpx * 0.3); gr.addColorStop(0, `rgba(8,5,10,${dark})`); gr.addColorStop(1, "rgba(8,5,10,0)");
    g.fillStyle = gr; g.save(); g.translate(x + lean * hpx * 0.12, y); g.scale(1 + Math.abs(lean) * 0.8, 0.09); g.translate(-x - lean * hpx * 0.12, -y); g.fillRect(x - hpx * 0.6, y - hpx * 0.4, hpx * 1.2, hpx * 0.8); g.restore();
    g.restore();
  });
  setGroundShadow(false); figure(g, look, px(x), py(y), (hpx * PS) / h, pose, opts); setGroundShadow(true);
}

// ------------------------------------------------------------------ the prologue: Larkfold at dawn
const larkfoldDawn: CutDef & { plates: string[] } = {
  id: "larkfold-dawn", music: "larkfold",
  plates: ["lark-wide-bg", "lark-wide-fg", "lark-terrace-bg", "lark-terrace-fg", "lark-spring-bg", "lark-spring-fg"],
  shots: [
    // wide: the village on its terraces above the cloud sea, the sun just up behind the far ridges
    { dur: 5.2, from: C(155, 88, 1.06), to: C(167, 91, 1.15), bloom: 0.3, vignette: 0.5, over: (g) => dawnGrade(g), layers: [
      L(0.55, (g, f) => { plate(g, "lark-wide-bg"); onPlate(g, () => { sun(g, 323, 343, f.T, 300); mist(g, f.T, 520, 1000, -100, 1000, 0.12); birds(g, f.T, 460, 300, 4, 0.9, 34); }); }),
      L(1, (g, f) => {
        plate(g, "lark-wide-fg");
        onPlate(g, () => {
          for (const [x, y] of [[1141, 550], [1815, 603], [1800, 369], [1323, 375]]) chimney(g, x, y, f.T, 0.32, 0.55, 1.2);
          motes(g, f.T, 30, 0.6, [0, 120, 1400, 700]);
        });
      }),
    ] },
    // the upper terraces: moss trays wet with dew, loftbucks grazing
    { dur: 5, from: C(155, 90, 1.08), to: C(165, 92, 1.17), into: "dissolve", bloom: 0.3, vignette: 0.5, over: (g) => dawnGrade(g), layers: [
      L(0.5, (g, f) => { plate(g, "lark-terrace-bg"); onPlate(g, () => { sun(g, 96, 235, f.T, 280); mist(g, f.T, 300, 720, -100, 700, 0.1); birds(g, f.t, 300, 150, 3, 0.7, 40); }); }),
      L(1, (g, f) => {
        plate(g, "lark-terrace-fg");
        onPlate(g, () => { chimney(g, 931, 245, f.T, 0.34, 0.8); chimney(g, 1165, 112, f.T, 0.3, 0.6); dew(g, f.T, 8, [1060, 480, 800, 130]); });
        fig(g, "drove-loftbuck-dawn", 1262, 434, 82, { t: f.T + 1 }, { tint: "#8a6a5a", tintAmt: 0.35 }, -0.4, 0.4, 33);
        fig(g, "loftbuck-dawn", 600, 868, 236, { t: f.T }, {}, -0.4, 0.5, 33);
        onPlate(g, () => motes(g, f.T, 40, 0.7, [0, 100, 1920, 800]));
      }),
    ] },
    // Rhea at the warm spring on the terrace edge, looking out over the cloud
    { dur: 4.4, from: C(163, 88, 1.07), to: C(170, 93, 1.16), into: "dissolve", bloom: 0.3, vignette: 0.5, over: (g) => dawnGrade(g), layers: [
      L(0.45, (g, f) => { plate(g, "lark-spring-bg"); onPlate(g, () => { sun(g, 1693, 226, f.T, 300); mist(g, f.T, 300, 620, -200, 2100, 0.14); }); }),
      L(1, (g, f) => {
        plate(g, "lark-spring-fg");
        onPlate(g, () => { ripples(g, f.T, [220, 610, 520, 70]); steam(g, f.T, 160, 820, 690); });
        fig(g, "rhea-calm-dawn", 1000, 880, 520, { t: f.T }, {}, -0.5, 0.45);
        onPlate(g, () => motes(g, f.T, 46, 0.8, [200, 80, 1700, 820]));
      }),
    ] },
  ],
};

// ------------------------------------------------------------------ the cloud path at night: Corran leads the Wardens
/** A night grade: cold blue over the top, deep shadow at the foot of the frame. */
function nightGrade(g: CanvasRenderingContext2D): void {
  g.save(); g.globalCompositeOperation = "soft-light";
  const gr = g.createLinearGradient(0, 0, 0, 180); gr.addColorStop(0, "rgba(70,100,170,.35)"); gr.addColorStop(0.6, "rgba(30,40,80,.2)"); gr.addColorStop(1, "rgba(5,6,16,.45)");
  g.fillStyle = gr; g.fillRect(-40, -40, 400, 260); g.restore();
}
/** A lamp flame's glow in plate pixels: a hot core and a wide warm spill that breathes with the flame. */
function lamp(g: CanvasRenderingContext2D, x: number, y: number, t: number, size: number): void {
  const k = 1 + Math.sin(t * 11) * 0.05 + Math.sin(t * 17.3) * 0.04;
  g.save(); g.globalCompositeOperation = "screen";
  for (const [r, a, c] of [[size * 3.2 * k, 0.28, "255,150,60"], [size * 1.2 * k, 0.5, "255,190,110"], [size * 0.32 * k, 0.95, "255,240,200"]] as const) {
    const gr = g.createRadialGradient(x, y, 0, x, y, r); gr.addColorStop(0, `rgba(${c},${a})`); gr.addColorStop(1, `rgba(${c},0)`);
    g.fillStyle = gr; g.fillRect(x - r, y - r, r * 2, r * 2);
  }
  g.restore();
}
// The path as painted (plate pixels, near to far) and how tall a man stands at each depth.
const CC_PATH: [number, number][] = [[412, 1037], [600, 900], [750, 800], [950, 681], [1125, 600], [1250, 556], [1375, 481], [1500, 412], [1550, 381]];
const manH = (y: number): number => Math.max(60, 95 + (y - 440) * 0.92);
/** The path measured in "man heights", so a steady walk looks steady at any distance: [u, x, y] every few pixels. */
const CC_U: [number, number, number][] = (() => {
  const out: [number, number, number][] = [[0, ...CC_PATH[0]]]; let u = 0;
  for (let i = 1; i < CC_PATH.length; i++) {
    const [x0, y0] = CC_PATH[i - 1], [x1, y1] = CC_PATH[i], n = 20;
    for (let k = 1; k <= n; k++) {
      const x = x0 + ((x1 - x0) * k) / n, y = y0 + ((y1 - y0) * k) / n, [, px0, py0] = out[out.length - 1];
      u += Math.hypot(x - px0, y - py0) / manH((y + py0) / 2); out.push([u, x, y]);
    }
  }
  return out;
})();
const onPath = (u: number): [number, number] => {
  const i = Math.max(1, CC_U.findIndex((p) => p[0] >= u)); const a = CC_U[i - 1], b = CC_U[i] ?? a;
  const k = b[0] > a[0] ? (u - a[0]) / (b[0] - a[0]) : 0; return [a[1] + (b[1] - a[1]) * k, a[2] + (b[2] - a[2]) * k];
};
const cloudColumn: CutDef & { plates: string[] } = {
  id: "cloud-column",
  plates: ["cc-path", "cc-face"],
  shots: [
    // the cairn path over the cloud at night: Corran first, with the lamp, four Wardens behind him
    { dur: 5.6, from: C(160, 108, 1.3), to: C(182, 96, 1.38), ease: "linear", vignette: 0.7, over: nightGrade, layers: [
      L(1, (g, f) => {
        plate(g, "cc-path");
        onPlate(g, () => mist(g, f.T, 330, 640, -100, 1500, 0.1, "150,170,215"));
        const lead = 2.3 + f.t * 0.42;
        for (let i = 0; i <= 4; i++) {
          const [x, y] = onPath(lead - [0, 0.5, 1.12, 1.6, 2.25][i]), h = manH(y), ph = f.T * 5.2 - i * 1.7;
          if (i === 0) {
            figure(g, "corran-walk", px(x), py(y), (h * PS) / 52, { t: f.T, run: ph, stride: 0.3 }, { tint: "#1a2440", tintAmt: 0.25 });
            onPlate(g, () => { lamp(g, x + h * 0.095, y - h * 0.62, f.T, h * 0.08); g.save(); g.globalCompositeOperation = "lighter"; g.translate(x + h * 0.1, y); g.scale(1, 0.35); const gr = g.createRadialGradient(0, 0, 0, 0, 0, h * 0.9); gr.addColorStop(0, "rgba(255,150,70,.22)"); gr.addColorStop(1, "rgba(255,150,70,0)"); g.fillStyle = gr; g.fillRect(-h, -h, h * 2, h * 2); g.restore(); });
          } else {
            figure(g, "warden-walk", px(x + [0, 14, -10, 18, -6][i] * h / 300), py(y), (h * [1, 1.04, 0.97, 1.06, 0.99][i] * PS) / 52, { t: f.T + i, run: ph * [1, 1.03, 0.97, 1.05, 0.98][i] + i * 0.9, stride: [0.3, 0.34, 0.27, 0.32, 0.29][i] }, { tint: "#0e1528", tintAmt: 0.62 });
          }
        }
      }),
      L(1.35, (g, f) => onPlate(g, () => mist(g, f.T * 1.6, 820, 1100, -200, 2100, 0.16, "120,140,190"))),
    ] },
    // close on Corran's face in the lamp light, the Wardens dark behind him
    { dur: 4.2, from: C(164, 92, 1.02), to: C(170, 91, 1.08), into: "dissolve", vignette: 0.85, over: nightGrade, layers: [
      L(1, (g, f) => { plate(g, "cc-face"); onPlate(g, () => { lamp(g, 1815, 800, f.T, 120); mist(g, f.T, 80, 500, -100, 1500, 0.08, "120,140,190"); }); }),
      L(1.3, (g, f) => onPlate(g, () => mist(g, f.T * 1.4, 760, 1080, -200, 2100, 0.12, "90,110,160"))),
    ] },
  ],
};


// ------------------------------------------------------------------ batch 1: the lamp, the ash, the flag, the torches
/** Plate point to world point. */
const W = (x: number, y: number): [number, number] => [px(x), py(y)];
/** Smoke rising from plate points (heights in plate pixels). */
const smokeP = (g: CanvasRenderingContext2D, at: [number, number][], t: number, col: [number, number, number], a: number, hpx: number) => smoke(g, at.map(([x, y]) => W(x, y)), t, col, a, hpx * PS);
/** Flames along plate x0..x1 at plate ground y, hpx tall. */
const fireP = (g: CanvasRenderingContext2D, x0: number, x1: number, y: number, hpx: number, t: number, heat = 1) => fire(g, px(x0), px(x1), py(y), hpx * PS, t, heat);

const lampSignal: CutDef & { plates: string[] } = {
  id: "lamp-signal",
  plates: ["ls-ridge", "ls-crag"],
  shots: [
    // Rhea and Tamsin, black against the cloud, watching the dark crag
    { dur: 3.6, from: C(150, 96, 1.03), to: C(176, 86, 1.14), vignette: 0.6, over: nightGrade, layers: [
      L(1, (g, f) => { plate(g, "ls-ridge"); onPlate(g, () => mist(g, f.T, 480, 760, -100, 2100, 0.1, "140,160,210")); }),
      L(1.3, (g, f) => onPlate(g, () => mist(g, f.T * 1.4, 880, 1100, -200, 2100, 0.1, "60,70,110"))),
    ] },
    // the crag: once, twice, three times; then it goes out
    { dur: 4.4, from: C(160, 70, 1.25), to: C(160, 68, 1.4), into: "cut", vignette: 0.8, over: nightGrade, layers: [
      L(1, (g, f) => {
        plate(g, "ls-crag");
        const t = f.t, on = [0.6, 1.4, 2.2].some((a) => t > a && t < a + 0.45);
        onPlate(g, () => { if (on) { lamp(g, 962, 372, f.T, 40); lamp(g, 962, 372, f.T, 14); } mist(g, f.T, 420, 900, -100, 2100, 0.12, "140,160,210"); });
      }),
    ] },
  ],
};

const larkfoldAsh: CutDef & { plates: string[] } = {
  id: "larkfold-ash", music: "ash",
  plates: ["ash-wide", "ash-lane"],
  shots: [
    // Larkfold from across the valley, burnt out, still smoking
    { dur: 5.4, from: C(170, 92, 1.2), to: C(162, 90, 1.03), ease: "out", vignette: 0.5, layers: [
      L(1, (g, f) => {
        plate(g, "ash-wide");
        onPlate(g, () => { sun(g, 225, 350, f.T, 220); mist(g, f.T, 520, 900, -100, 2100, 0.1, "200,170,160"); });
        smokeP(g, [[1010, 520], [1290, 360], [1560, 470], [1750, 380]], f.T, [70, 64, 64], 0.4, 600);
      }),
      L(1.25, (g, f) => flakes(g, 90, f.T, "#c8c0b8", 7, 0.4, 3)),
    ] },
    // Rhea alone in the lane between the burnt houses
    { dur: 4.2, from: C(160, 104, 1.3), to: C(160, 102, 1.42), into: "fade", vignette: 0.6, layers: [
      L(1, (g, f) => {
        plate(g, "ash-lane");
        smokeP(g, [[630, 320], [1035, 440], [1500, 270], [1660, 250]], f.T, [60, 56, 56], 0.35, 500);
        fig(g, "rhea-grief", 960, 860, 330, { t: f.T }, { tint: "#5a4038", tintAmt: 0.3 }, -0.5, 0.45);
      }),
      L(1.4, (g, f) => flakes(g, 70, f.T, "#d8d0c8", 6, 0.45, 2)),
    ] },
  ],
};

let flagCv: HTMLCanvasElement | null = null;
const rookGone: CutDef & { plates: string[] } = {
  id: "rook-gone", music: "grief",
  plates: ["rook-pole", "rook-flag"],
  shots: [
    { dur: 6.5, from: C(160, 118, 1.1), to: C(160, 56, 1.1), layers: [
      L(1, (g, f) => {
        plate(g, "rook-pole");
        smokeP(g, [[300, 900], [1650, 900]], f.T, [80, 74, 74], 0.3, 900);
        // the torn flag at the top of the pole: the painted cloth drawn in thin upright strips, each lifted by
        // a wave that grows toward the fly end and shaded by which way its fold faces
        const img = plateImg("rook-flag");
        if (img) {
          const [x0, y0] = W(960, 92), fw = 34, k = fw / img.width, pad = 40;
          if (!flagCv) { flagCv = document.createElement("canvas"); flagCv.width = img.width; flagCv.height = img.height + pad * 2; }
          const fg = flagCv.getContext("2d")!, n = 60, sw = img.width / n;
          fg.clearRect(0, 0, flagCv.width, flagCv.height);
          for (let i = 0; i < n; i++) {
            const u = i / n, ph = f.T * 2.2 - u * 5, amp = u * pad * 0.8, dy = Math.sin(ph) * amp, slope = Math.cos(ph) * Math.min(1, u * 4);
            const sx = i * sw * (1 - 0.03 * (1 + Math.sin(f.T * 1.3)) * u);
            fg.globalCompositeOperation = "source-over"; fg.drawImage(img, i * sw, 0, sw, img.height, sx, pad + dy, sw + 1, img.height * (1 - u * 0.05));
            fg.globalCompositeOperation = "source-atop";
            fg.fillStyle = slope > 0 ? `rgba(255,215,180,${0.16 * slope})` : `rgba(18,6,6,${-0.42 * slope})`; fg.fillRect(sx, 0, sw + 1, flagCv.height);
          }
          fg.globalCompositeOperation = "source-over";
          g.drawImage(flagCv, x0, y0 - pad * k, flagCv.width * k, flagCv.height * k);
        }
        // one bird, going
        const bx = 120 + f.T * 14, by = 40 - f.T * 2; g.strokeStyle = "rgba(30,26,28,.8)"; g.lineWidth = 0.6; g.beginPath(); g.moveTo(bx - 3, by - 1 + Math.sin(f.T * 9)); g.lineTo(bx, by); g.lineTo(bx + 3, by - 1 + Math.sin(f.T * 9)); g.stroke();
      }),
      L(1.3, (g, f) => flakes(g, 60, f.T, "#cfc8c0", 4, 0.4, 1)),
    ] },
  ],
};

// torch posts along the lane, far to near: plate point at the post top and flame height
const TORCHES: [number, number, number][] = [[1080, 760, 26], [1035, 748, 28], [1358, 718, 40], [878, 688, 46], [776, 672, 58], [1403, 708, 60], [1538, 706, 72], [548, 670, 84], [1823, 766, 100]];
const torches: CutDef & { plates: string[] } = {
  id: "torches", music: "fire",
  plates: ["tor-lane", "tor-house"],
  shots: [
    { dur: 3.4, from: C(160, 96, 1.06), to: C(160, 94, 1.16), vignette: 0.6, cues: [[0.4, () => sfx.door()], [1.1, () => sfx.door()], [1.8, () => sfx.door()]], over: nightGrade, layers: [
      L(1, (g, f) => {
        plate(g, "tor-lane");
        // torches catching, one after another, up the lane toward us
        TORCHES.forEach(([x, y, h], i) => {
          const at = 0.3 + i * 0.28; if (f.t < at) return;
          const k = sm(0, 1, (f.t - at) / 0.3);
          g.save(); g.globalCompositeOperation = "lighter"; const [wx, wy] = W(x, y); glow(g, wx, wy - h * PS * 0.4, h * PS * 4 * k, `rgba(255,130,50,${0.22 * k})`); g.restore();
          fireP(g, x - h * 0.22, x + h * 0.22, y, h * k, f.T + i, 1);
        });
      }),
    ] },
    { dur: 5, from: C(160, 96, 1.05), to: C(160, 92, 1.25), into: "cut", shake: (p) => p * 1.2, cues: [[0.2, () => sfx.door()], [1.4, () => sfx.hit()]], vignette: 0.6, layers: [
      L(1, (g, f) => {
        plate(g, "tor-house");
        smokeP(g, ([[300, 380], [600, 330], [900, 280], [1200, 230], [1450, 200]] as [number, number][]).filter(([x]) => x < 200 + 1450 * sm(0, 0.85, f.p)), f.T, [30, 16, 14], 0.75, 800);
        const reach = 200 + 1450 * sm(0, 0.85, f.p);
        onPlate(g, () => {
          blaze(g, 170, reach, 560, 260 + f.p * 260, f.T, 1);
          blaze(g, 180, Math.min(1640, reach), 745, 90, f.T + 3, 0.55, 0.45);
          sparks(g, f.T, 70, 170, reach, 520, 520);
        });
      }),
    ] },
  ],
};

// ------------------------------------------------------------------ batch 2: the Commons, Thornwick, the bridge
/** One raised hand: the painted arm swung up from its shoulder point (plate px), `len` long, side +1 swings in from
 *  the left, -1 from the right; `far` ones are lit from the front by the fire rather than from behind. */
let armCv: HTMLCanvasElement | null = null;
function raiseArm(g: CanvasRenderingContext2D, x: number, y: number, k: number, side: number, len: number, t: number, far = false): void {
  const src = plateImg("hu-arm"); if (!src || k <= 0) return;
  if (!armCv) { // once: warm the cold sleeve and fade its cut end, so the arm grows out of the shoulder
    armCv = document.createElement("canvas"); armCv.width = src.width; armCv.height = src.height; const a = armCv.getContext("2d")!;
    a.drawImage(src, 0, 0); a.globalCompositeOperation = "source-atop"; a.fillStyle = "rgba(40,18,8,.35)"; a.fillRect(0, 0, src.width, src.height);
    a.globalCompositeOperation = "destination-in"; const gr = a.createLinearGradient(0, 0, 0, src.height); gr.addColorStop(0, "#000"); gr.addColorStop(0.62, "#000"); gr.addColorStop(0.95, "rgba(0,0,0,0)");
    a.fillStyle = gr; a.fillRect(0, 0, src.width, src.height);
  }
  const im = armCv;
  const w = len * (im.width / im.height), ang = side * (1 - k) * 2.1 + Math.sin(t * 1.1 + x) * 0.03 - side * 0.06;
  g.save(); g.translate(x, y); g.rotate(ang); g.globalAlpha = Math.min(1, k * 2.5);
  if (far) g.filter = "brightness(1.7) saturate(1.2)";
  if (side < 0) g.scale(-1, 1);
  g.drawImage(im, -w / 2, -len, w, len); g.restore();
}
const handsUp: CutDef & { plates: string[] } = {
  id: "hands-up", music: "tender",
  plates: ["hu-circle", "hu-arm"],
  shots: [
    { dur: 6.4, from: C(160, 96, 1.06), to: C(160, 92, 1.2), vignette: 0.6, layers: [
      L(1, (g, f) => {
        plate(g, "hu-circle");
        onPlate(g, () => {
          // the fire breathing light over the circle, sparks lifting
          g.save(); g.globalCompositeOperation = "lighter"; const fl = 0.07 + 0.04 * Math.sin(f.T * 7) + 0.03 * Math.sin(f.T * 13.1);
          const gr = g.createRadialGradient(1000, 700, 0, 1000, 700, 900); gr.addColorStop(0, `rgba(255,140,60,${fl})`); gr.addColorStop(1, "rgba(255,120,40,0)"); g.fillStyle = gr; g.fillRect(100, -200, 1800, 1400); g.restore();
          sparks(g, f.T, 36, 860, 1180, 600, 520, 30);
          // one hand goes up, then another, then enough
          const ups: [number, number, number, number, number, boolean][] = [[0.5, 560, 760, 1, 420, false], [1.2, 1478, 500, -1, 170, true], [2.0, 1150, 740, -1, 430, false], [2.5, 615, 380, 1, 160, true], [3.1, 1500, 740, -1, 420, false], [3.7, 1185, 400, 1, 165, true], [4.2, 160, 520, 1, 200, true]];
          for (const [at, x, y, side, len, far] of ups) raiseArm(g, x, y, sm(at, at + 0.55, f.t), side, len, f.T, far);
        });
      }),
    ] },
  ],
};

/** Redraws the plate below `y` (plate px) over what is already drawn: water in front of whatever is rising from it. */
const waterCache: Record<string, HTMLCanvasElement> = {};
function waterOver(g: CanvasRenderingContext2D, id: string, y: number, a: number): void {
  const im = plateImg(id); if (!im) return;
  const key = id + y;
  if (!waterCache[key]) { // once: the plate below the waterline, its top edge feathered so no line shows
    const sy = Math.floor((y / 1080) * im.height) - 40, cv = document.createElement("canvas"); cv.width = im.width; cv.height = im.height - sy;
    const c = cv.getContext("2d")!; c.drawImage(im, 0, sy, im.width, cv.height, 0, 0, im.width, cv.height);
    c.globalCompositeOperation = "destination-in"; const gr = c.createLinearGradient(0, 0, 0, 80); gr.addColorStop(0, "rgba(0,0,0,0)"); gr.addColorStop(1, "#000");
    c.fillStyle = gr; c.fillRect(0, 0, cv.width, cv.height); waterCache[key] = cv;
  }
  const cv = waterCache[key], top = y - (40 * 1080) / im.height;
  g.save(); g.globalAlpha = a; g.drawImage(cv, -VW * 0.025, py(top), VW * 1.05, py(1080) - py(top) + VH * 0.025); g.restore();
}
const oldMother: CutDef & { plates: string[] } = {
  id: "old-mother", music: "boss",
  plates: ["om-hall", "om-ledge"],
  shots: [
    { dur: 3, from: C(160, 96, 1.04), to: C(160, 92, 1.14), vignette: 0.6, layers: [
      L(1, (g, f) => { plate(g, "om-hall"); onPlate(g, () => { lamp(g, 185, 200, f.T, 30); lamp(g, 1730, 205, f.T + 1, 28); ripples(g, f.T, [500, 640, 900, 300]); mist(g, f.T, 520, 760, -100, 2100, 0.14, "200,214,224"); }); }),
    ] },
    { dur: 3.6, from: C(160, 96, 1.1), to: C(160, 80, 1.4), into: "cut", shake: (p) => (p > 0.62 && p < 0.8 ? 3 : 0), cues: [[2.2, () => sfx.hit()], [2.25, () => sfx.miss()]], vignette: 0.6, layers: [
      L(1, (g, f) => {
        plate(g, "om-ledge");
        onPlate(g, () => lamp(g, 235, 130, f.T, 34));
        figure(g, "reedcat", px(470), py(515), (130 * PS) / 38, { t: f.T + 2 });
        const rise = sm(0.1, 0.7, f.p);
        figure(g, "old-mother", px(980), py(1060 - rise * 230), (560 * PS) / 38, { t: f.T, brace: rise < 0.6 });
        waterOver(g, "om-ledge", 712, 0.92 - rise * 0.12);
        onPlate(g, () => {
          g.save(); g.strokeStyle = "rgba(220,235,240,.35)"; g.lineWidth = 3; g.setLineDash([26, 18, 8, 22]); g.filter = "blur(1.5px)";
          for (const [lx, ph] of [[760, 0], [900, 0.4], [1150, 0.2], [1290, 0.7]]) for (let r = 0; r < 3; r++) { const k = (f.T * 0.7 + ph + r / 3) % 1; g.globalAlpha = (1 - k) * (0.4 + rise * 0.6); g.beginPath(); g.ellipse(lx, 735, 30 + k * 160, 6 + k * 26, 0, 0, 7); g.stroke(); }
          g.restore(); ripples(g, f.T * 1.6, [500, 720, 1000, 260]); mist(g, f.T, 620, 900, -100, 2100, 0.16, "200,214,224");
        });
      }),
    ] },
    { dur: 1.7, from: C(212, 104, 1.9), to: C(214, 102, 2.15), into: "white", over: (g, f) => focusLines(g, VW / 2, VH / 2, f.T, "rgba(255,250,240,1)", 70, 50), layers: [
      L(1, (g, f) => { plate(g, "om-ledge"); figure(g, "old-mother", px(980), py(830), (560 * PS) / 38, { t: f.T }); waterOver(g, "om-ledge", 712, 0.6); }),
    ] },
  ],
};

const springRuns: CutDef & { plates: string[] } = {
  id: "spring-runs", music: "hope",
  plates: ["sr-yard", "sr-falls"],
  shots: [
    // the basin brimming over, the channel running to the edge, Rhea and Tamsin watching it go
    { dur: 5.2, from: C(140, 100, 1.25), to: C(178, 98, 1.2), ease: "inout", bloom: 0.3, vignette: 0.4, layers: [
      L(1, (g, f) => {
        plate(g, "sr-yard");
        onPlate(g, () => { sun(g, 1838, 295, f.T, 260); ripples(g, f.T, [40, 480, 520, 90]); steam(g, f.T, 520, 600, 840, 0.18); dew(g, f.T, 14, [600, 640, 1150, 220]); });
        fig(g, "tamsin-calm", 1130, 690, 330, { t: f.T }, {}, -1.4, 0.55);
        fig(g, "rhea-calm", 1310, 705, 345, { t: f.T + 1 }, {}, -1.4, 0.55);
        onPlate(g, () => motes(g, f.T, 40, 0.7, [200, 100, 1700, 800]));
      }),
    ] },
    // Thornwick on its hill, the water going over the edge and falling into the cloud
    { dur: 4.8, from: C(166, 92, 1.06), to: C(170, 88, 1.14), into: "dissolve", bloom: 0.3, vignette: 0.4, layers: [
      L(1, (g, f) => {
        plate(g, "sr-falls");
        onPlate(g, () => {
          sun(g, 236, 438, f.T, 280);
          g.save(); g.globalCompositeOperation = "lighter";
          for (let i = 0; i < 40; i++) { const k = (f.T * 0.9 + i / 40) % 1, x = 1062 + (i % 5) * 4 - 6 + k * 18, y = 440 + k * 520; g.fillStyle = `rgba(255,255,255,${0.35 * Math.sin(k * Math.PI)})`; g.fillRect(x, y, 3, 26); }
          g.restore();
          mist(g, f.T, 900, 1060, 900, 1300, 0.3, "255,255,255");
          birds(g, f.T, 300, 260, 3, 1, 36);
        });
        smokeP(g, [[1572, 60]], f.T, [240, 236, 230], 0.2, 240);
      }),
    ] },
  ],
};

const bridgeHood: CutDef & { plates: string[] } = {
  id: "bridge-hood",
  plates: ["bh-bridge", "bh-finch", "bh-sack"],
  shots: [
    // on the bridge at sunset: the grey stops, turns, and comes back toward her, dragging him
    { dur: 4.2, from: C(160, 92, 1.12), to: C(172, 88, 1.38), vignette: 0.5, layers: [
      L(1, (g, f) => {
        plate(g, "bh-bridge");
        onPlate(g, () => { sun(g, 960, 370, f.T, 300); ripples(g, f.T, [700, 640, 520, 300]); });
        const turn = f.p > 0.35, back = sm(0.4, 1, f.p) * 110;
        figure(g, "loftbuck", px(1080 - back), py(432), (78 * PS) / 33, { t: f.T, flip: !turn, run: turn ? f.T * 7 : 0, stride: 0.4 }, { tint: "#1a0c08", tintAmt: 0.9 });
        figure(g, "finch", px(1130 - back * 0.8), py(432), (74 * PS) / 52 * 0.6 / 0.6, { t: f.T, lunge: turn }, { tint: "#1a0c08", tintAmt: 0.94 });
        const [hx, hy] = W(1132 - back * 0.8, 380); g.fillStyle = "#1a0c08"; g.beginPath(); g.ellipse(hx, hy, 1.5, 1.8, 0, 0, 7); g.fill(); // the sack over his head
      }),
    ] },
    // the sack comes off: Finch, in the low sun
    { dur: 2.6, from: C(160, 90, 1.02), to: C(160, 88, 1.07), into: "cut", vignette: 0.6, cues: [[0.6, () => sfx.door()]], layers: [
      L(1, (g, f) => {
        plate(g, "bh-finch");
        const sack = plateImg("bh-sack"); if (!sack) return;
        const k = sm(0.2, 0.85, f.p);
        onPlate(g, () => { g.save(); g.translate(930 + k * 380, 330 + k * 1300); g.rotate(k * 0.45); const w = 980, h = w * (sack.height / sack.width); g.filter = "sepia(0.5) saturate(1.5) brightness(1.05)"; g.drawImage(sack, -w / 2, -h * 0.55, w, h); g.restore(); });
      }),
    ] },
    { dur: 2.8, from: C(152, 52, 1.8), to: C(152, 52, 1.95), into: "white", bars: 0.36, layers: [
      L(1, (g) => plate(g, "bh-finch")),
    ] },
  ],
};

// ------------------------------------------------------------------ batch 3: the end of it
/** The lull in its tin, drawn over the painted moss (plate px): a short, wet, dark-red ringed body that turns,
 *  slowly, toward the warmth of the hand. `S` scales it, `sq` flattens it to the tin's angle. */
function lullP(g: CanvasRenderingContext2D, x: number, y: number, t: number, S: number, sq: number): void {
  const a = Math.sin(t * 0.5) * 0.35 + t * 0.12;
  // it lies in the moss: a soft wet shadow under it first
  g.save(); g.filter = "blur(10px)"; g.fillStyle = "rgba(0,0,0,.55)"; g.beginPath(); g.ellipse(x, y + 4 * S, 19 * S, 19 * S * sq, 0, 0, 7); g.fill(); g.restore();
  for (let i = 0; i < 26; i++) {
    const k = i / 25, ang = a + k * 3.9, r = (17 - k * 12) * S, sx = x + Math.cos(ang) * r, sy = y - 2 * S + Math.sin(ang) * r * sq - Math.sin(k * Math.PI) * 3 * S;
    const sz = (5.4 - Math.abs(k - 0.35) * 4.6 + Math.sin(t * 2 + k * 9) * 0.15) * S, rot = ang + 1.4;
    const gr = g.createRadialGradient(sx - sz * 0.3, sy - sz * 0.3, sz * 0.1, sx, sy, sz * 1.2);
    gr.addColorStop(0, `rgb(${62 + 22 * Math.sin(k * Math.PI)},${26 + 6 * Math.sin(k * 7)},20)`); gr.addColorStop(0.7, "#22100c"); gr.addColorStop(1, "#0e0605");
    g.fillStyle = gr; g.beginPath(); g.ellipse(sx, sy, sz * 1.15, sz * 0.72, rot, 0, 7); g.fill();
    g.strokeStyle = "rgba(10,2,4,.6)"; g.lineWidth = S * 0.35; g.beginPath(); g.ellipse(sx, sy, sz * 1.15, sz * 0.72, rot, 0.3, 2.6); g.stroke(); // the ring between segments
    g.fillStyle = `rgba(255,214,170,${0.3 * (1 - k * 0.6)})`; g.beginPath(); g.ellipse(sx - sz * 0.25, sy - sz * 0.4, sz * 0.3, sz * 0.07, rot, 0, 7); g.fill(); // wet highlight from the lamp
  }
}
const tinInHand: CutDef & { plates: string[] } = {
  id: "tin-in-hand", music: "lull",
  plates: ["tin-hand"],
  shots: [
    { dur: 5.6, from: C(160, 92, 1.04), to: C(162, 84, 1.38), vignette: 0.9, cues: [[0.4, () => sfx.beat(false)], [1.4, () => sfx.beat(false)], [2.4, () => sfx.beat(false)], [3.3, () => sfx.beat(true)], [4.2, () => sfx.beat(true)]], layers: [
      L(1, (g, f) => {
        plate(g, "tin-hand");
        onPlate(g, () => {
          lamp(g, 172, 60, f.T, 50);
          g.save(); g.beginPath(); g.ellipse(930, 455, 312, 205, 0, 0, 7); g.clip(); lullP(g, 930, 470, f.T, 7.5, 0.72); g.restore();
        });
      }),
    ] },
  ],
};

const halloranFalls: CutDef & { plates: string[] } = {
  id: "halloran-falls", music: "sombre",
  plates: ["hf-yard", "hf-ruins", "hf-kneel"],
  shots: [
    { dur: 3.4, from: C(170, 90, 1.55), to: C(172, 100, 1.8), ease: "out", vignette: 0.6, shake: (p) => (p > 0.5 && p < 0.58 ? 1.4 : 0), layers: [
      L(1, (g, f) => {
        plate(g, "hf-yard");
        onPlate(g, () => { blaze(g, 40, 460, 470, 220, f.T, 0.7, 0.6); sparks(g, f.T, 24, 60, 440, 420, 380, 40); });
        smokeP(g, [[250, 300], [900, 480]], f.T, [40, 34, 32], 0.45, 600);
        // he stands, sways, and goes down onto his knees
        const down = sm(0.47, 0.53, f.p);
        if (down < 1) fig(g, "halloran", 1040, 760, 390, { t: f.T * 0.6, fall: sm(0.25, 0.5, f.p) * 0.12 + Math.sin(f.T * 2.2) * 0.012 }, { tint: "#2a140c", tintAmt: 0.5, alpha: 1 - down }, 0.5, 0.45 * (1 - down));
        const kn = plateImg("hf-kneel");
        if (kn && down > 0) onPlate(g, () => { const h = 250, w = h * (kn.width / kn.height); g.save(); g.globalAlpha = down; g.filter = "sepia(0.55) brightness(0.62) saturate(1.2)";
          g.filter = "blur(10px)"; g.fillStyle = "rgba(0,0,0,.4)"; g.beginPath(); g.ellipse(1060, 758, w * 0.42, 16, 0, 0, 7); g.fill(); g.filter = "sepia(0.55) brightness(0.62) saturate(1.2)";
          g.drawImage(kn, 1040 - w * 0.5, 765 - h, w, h); g.restore(); });
      }),
    ] },
    // smoke over what is left, the sky going on above it
    { dur: 3.8, from: C(160, 100, 1.02), to: C(160, -150, 1.02), into: "dissolve", layers: [
      L(1, (g, f) => {
        const im = plateImg("hf-ruins"); if (!im) return;
        const w = VW * 1.05, h = w * (im.height / im.width); g.drawImage(im, -VW * 0.025, VH * 1.025 - h, w, h);
        smoke(g, [[60, 170], [150, 175], [250, 168]], f.T, [50, 44, 44], 0.35, 220);
      }),
    ] },
  ],
};

// the halls' window rows (plate px): x from, x to, and the two rows of window heights
// the roof line across all five halls (plate px): flames are clipped to above it, so they come out of the roofs
const ROOF: [number, number][] = [[-100, 450], [0, 450], [172, 375], [405, 525], [600, 393], [825, 548], [967, 428], [1178, 563], [1345, 443], [1545, 578], [1710, 465], [1905, 590], [2100, 590]];
const HALLS: [number, number][] = [[30, 368], [450, 780], [855, 1140], [1215, 1500], [1590, 1860]];
const hallsBurn: CutDef & { plates: string[] } = {
  id: "halls-burn", music: "fire",
  plates: ["hb-halls", "hb-door"],
  shots: [
    { dur: 5.4, from: C(160, 96, 1.3), to: C(160, 94, 1.03), ease: "out", shake: () => 0.5, layers: [
      L(1, (g, f) => {
        plate(g, "hb-halls");
        onPlate(g, () => {
          g.save(); g.globalCompositeOperation = "lighter";
          HALLS.forEach(([x0, x1], h) => { for (const wy of [560, 660]) for (let x = x0 + 25; x < x1 - 10; x += 57) { const fl = 0.55 + 0.45 * Math.sin(f.T * (7 + h) + x * 0.1); const gr = g.createRadialGradient(x, wy, 0, x, wy, 38); const R = 38; gr.addColorStop(0, `rgba(255,170,70,${0.3 * fl})`); gr.addColorStop(1, "rgba(255,120,40,0)"); g.fillStyle = gr; g.fillRect(x - R, wy - R, R * 2, R * 2); } });
          g.restore();
          g.save(); g.beginPath(); g.moveTo(-100, -100); for (const [rx, ry] of ROOF) g.lineTo(rx, ry); g.lineTo(2100, -100); g.closePath(); g.clip();
          HALLS.forEach(([x0, x1], h) => { const start = 0.05 + h * 0.12, k = sm(start, start + 0.5, f.p); if (k > 0) blaze(g, x0 + 30, x1 - 30, 520 - (h % 2) * 10, 300 * k, f.T + h * 3, k, 0.7); });
          g.restore();
          sparks(g, f.T, 90, 0, 1920, 450, 500, 70);
        });
        smokeP(g, [[200, 380], [620, 390], [1000, 420], [1360, 430], [1730, 440]], f.T, [26, 14, 12], 0.7, 700);
      }),
    ] },
    { dur: 3.4, from: C(160, 92, 1.08), to: C(160, 92, 1.3), into: "dissolve", layers: [
      L(1, (g, f) => {
        plate(g, "hb-door");
        onPlate(g, () => { blaze(g, 740, 1170, 940, 380, f.T, 1); blaze(g, 880, 1040, 720, 200, f.T + 2, 0.8, 0.6); sparks(g, f.T, 50, 740, 1170, 700, 600, 20); });
        smokeP(g, [[960, 140], [860, 120], [1060, 130]], f.T, [20, 12, 10], 0.8, 500);
      }),
    ] },
  ],
};

const PAINTED: (CutDef & { plates: string[] })[] = [larkfoldDawn, lampSignal, larkfoldAsh, rookGone, cloudColumn, torches, handsUp, oldMother, springRuns, bridgeHood, tinInHand, halloranFalls, hallsBurn];
const byId: Record<string, CutDef & { plates: string[] }> = Object.fromEntries(PAINTED.map((d) => [d.id, d]));

/** The scene to play for `id`: its painted version when that is ready, else the drawn one. */
export function cutsceneFor(id: string): CutDef | undefined {
  const p = byId[id];
  return p && hasPlates(p.plates) ? p : CUTSCENES[id];
}
export const PAINTED_IDS = PAINTED.map((d) => d.id);
export const paintedDef = (id: string): (CutDef & { plates: string[] }) | undefined => byId[id];
