// Music and sound effects, all synthesised live with Web Audio: no files to load. Every track borrows from the
// foal song, the tune Rhea sings to the kith. Browsers only allow sound after the player presses something, so
// the engine starts on the first key press, click or touch. N turns all sound (music, effects and voices) on and off.

import { GODLEE } from "../edition/edition";
import { ADVENTURES, CITIES } from "../edition/cities";
import { fetch } from "../core/files";
import { device } from "../core/device";

type Out = AudioNode;
type Kind = "pluck" | "bell" | "flute" | "pad" | "bass" | "drum" | "tick" | "step" | "metal" | "hiss" | "wind" | "crackle" | "whoosh";
interface Track { bpm: number; vol: number; play(n: number, t: number, o: Out, e: number): void; }

const mtof = (m: number): number => 440 * Math.pow(2, (m - 69) / 12);
const rand = Math.random;

/** How far ahead notes are laid down, in seconds: a busy moment on an Xbox can hold the page up for most of a second, and the tune must not drop out. */
const AHEAD = 1.2;

class Engine {
  ctx: AudioContext | null = null;
  private master!: GainNode;
  private verb!: ConvolverNode;
  private effects!: GainNode;
  /** How often an effect has been asked for: menuSound (below) only speaks up when nothing else has. */
  asked = 0;
  /** Where every effect goes. */
  get sfxBus(): GainNode { this.asked++; return this.effects; }
  set sfxBus(g: GainNode) { this.effects = g; }
  private noise!: AudioBuffer;
  /** Listens to what the engine really puts out (keepGoing). */
  private ear!: AnalyserNode;
  private bus: GainNode | null = null;
  /** All music goes through this: it dips under a voice or a fanfare and comes back, whatever track is playing. */
  private dip!: GainNode;
  private talking = false;
  private duckEnd = 0;
  /** Where each place's theme had got to, so coming out of a talk or a fight picks it up instead of starting again. */
  private left = new Map<Track["play"], number>();
  cur: string | null = null;
  private step = 0;
  private next = 0;
  on = true;
  /** Notes that failed to play (a bad note never stops the music; tests check this stays 0). */
  errors = 0;
  lastError = "";
  private listeners: ((on: boolean) => void)[] = [];
  /** Music and effects levels from the settings, 0..1. */
  musicLevel = 0.8;
  effectsLevel = 0.8;

  constructor() { try { this.on = localStorage.getItem("lull-sound") !== "off"; } catch { /* storage may be blocked */ } }

  /** Starts the engine (call from a key press, click or touch). Safe to call again. */
  start(): void {
    if (this.ctx) { if (this.ctx.state !== "running" && !this.hiddenPause) void this.ctx.resume().catch(() => {}); return; }
    const AC = window.AudioContext ?? (window as unknown as { webkitAudioContext?: typeof AudioContext }).webkitAudioContext;
    if (!AC) return;
    try {
      const a = this.ctx = new AC({ latencyHint: device.tv ? "playback" : "interactive" }); // a console gets a longer run-up, so a busy moment leaves no gap
      this.master = a.createGain(); this.master.gain.value = this.on ? 0.75 : 0;
      const comp = a.createDynamicsCompressor(); comp.threshold.value = -16; comp.ratio.value = 3;
      this.master.connect(comp); comp.connect(a.destination); this.ear = a.createAnalyser(); comp.connect(this.ear);
      a.onstatechange = () => { if (this.ctx === a && a.state === "closed") this.remake(); }; a.addEventListener("error", () => { if (this.ctx === a) this.remake(); });
      const len = Math.floor(a.sampleRate * (device.tv ? 1.3 : 3.4)), ir = a.createBuffer(2, len, a.sampleRate); // the long echo is half of all the sound's work: too much for an older Xbox
      for (let c = 0; c < 2; c++) { const d = ir.getChannelData(c); for (let i = 0; i < len; i++) d[i] = (rand() * 2 - 1) * Math.pow(1 - i / len, 2.6); }
      this.verb = a.createConvolver(); this.verb.buffer = ir; const vg = a.createGain(); vg.gain.value = 0.5; this.verb.connect(vg); vg.connect(this.master);
      this.sfxBus = a.createGain(); this.sfxBus.gain.value = 0.8 * this.effectsLevel; this.sfxBus.connect(this.master); const ss = a.createGain(); ss.gain.value = 0.25; this.sfxBus.connect(ss); ss.connect(this.verb);
      this.dip = a.createGain(); this.dip.connect(this.master); const send = a.createGain(); send.gain.value = 0.45; this.dip.connect(send); send.connect(this.verb); this.duckEnd = 0;
      const nb = a.createBuffer(1, a.sampleRate * 2, a.sampleRate), nd = nb.getChannelData(0); for (let i = 0; i < nd.length; i++) nd[i] = rand() * 2 - 1; this.noise = nb;
      clearInterval(this.beatTimer); this.beatTimer = window.setInterval(() => { this.keepGoing(); this.schedule(); }, 35);
      const want = this.cur; this.cur = null; this.track(want);
    } catch { this.ctx = null; }
  }

  /** The browser is holding the sound back until it sees a click, a tap or a key. */
  get blocked(): boolean { return this.on && !this.ran && this.ctx?.state === "suspended" && !document.hidden; }
  /** True once sound can actually be heard (a phone may keep it suspended until a proper tap). */
  get running(): boolean { return this.ctx?.state === "running"; }
  private hiddenPause = false;
  /** Rests the engine while the page is hidden (phone locked, another app) and resumes it on return. */
  pauseFor(hidden: boolean): void {
    const a = this.ctx; if (!a) return;
    if (hidden && a.state === "running") { this.hiddenPause = true; void a.suspend(); }
    else if (!hidden && this.hiddenPause) { this.hiddenPause = false; this.remake(); } // a console may have taken its output away meanwhile, and doesn't say so
  }

  setOn(on: boolean): void {
    this.on = on;
    try { localStorage.setItem("lull-sound", on ? "on" : "off"); } catch { /* fine */ }
    if (this.ctx && on) this.remake(); // so Sound off and on again always brings it back
    else if (this.ctx) this.master.gain.setTargetAtTime(0, this.ctx.currentTime, 0.1);
    for (const l of this.listeners) l(on);
  }
  onChange(fn: (on: boolean) => void): void { this.listeners.push(fn); }

  /** Sets the music and effects levels (0..1) from the settings. */
  setLevels(music: number, effects: number): void {
    this.musicLevel = music; this.effectsLevel = effects;
    const a = this.ctx; if (!a) return;
    this.effects.gain.setTargetAtTime(0.8 * effects, a.currentTime, 0.05);
    if (this.bus && this.cur) { this.bus.gain.cancelScheduledValues(a.currentTime); this.bus.gain.setTargetAtTime((TRACKS[this.cur]?.vol ?? 0.5) * music, a.currentTime, 0.1); }
  }

  /** Pulls the music back for a few seconds (a fanfare, a big moment), then lets it return. */
  duck(seconds: number): void { if (this.ctx) { this.duckEnd = this.ctx.currentTime + seconds; this.dipNow(); } }

  /** Someone starts or stops speaking (audio/voice.ts): the music drops under the voice, and only comes back after a
   *  breath, so it doesn't pump up and down between one line and the next. */
  speech(on: boolean): void { if (on) this.hush?.(); if (on === this.talking) return; this.talking = on; this.dipNow(); }
  /** Fades out a long comic clip still going when the scene's music changes or A is pressed; null when none is playing. A line shown meanwhile holds its voice back (ui/dialogueBox.ts). */
  hush: (() => void) | null = null;
  /** A doesn't hush it before this (performance.now()). */
  hushFrom = 0;
  private dipNow(): void {
    const a = this.ctx; if (!a) return;
    const g = this.dip.gain, now = a.currentTime, rest = this.talking ? 0.4 : 1, wait = this.talking ? 0 : 1.2;
    g.cancelScheduledValues(now);
    if (this.duckEnd > now) { g.setTargetAtTime(0.15, now, 0.15); g.setTargetAtTime(rest, this.duckEnd, 0.8); }
    else g.setTargetAtTime(rest, now + wait, this.talking ? 0.12 : 0.7);
  }

  /** Crossfades to a track by name (null for silence). Remembered until the engine starts. */
  track(name: string | null): void {
    if (name) name = resolveTrack(name);
    if (name && !TRACKS[name]) name = resolveTrack("lull");
    if (this.cur === name) return;
    this.hush?.(); const was = this.cur; this.cur = name;
    const a = this.ctx; if (!a) return;
    const now = a.currentTime;
    // in or out of a house: the same tune carries on, only quieter or louder
    if (this.bus && was && name && TRACKS[was].play === TRACKS[name].play) { this.bus.gain.cancelScheduledValues(now); this.bus.gain.setTargetAtTime(TRACKS[name].vol * this.musicLevel, now, 0.5); return; }
    if (this.bus && was) this.left.set(TRACKS[was].play, this.step);
    if (this.bus) { const old = this.bus; old.gain.cancelScheduledValues(now); old.gain.setTargetAtTime(0, now, 0.6); setTimeout(() => old.disconnect(), 4000); }
    if (!name) { this.bus = null; return; }
    const bus = a.createGain(); bus.gain.value = 0; bus.gain.setTargetAtTime(TRACKS[name].vol * this.musicLevel, now + 0.1, 0.8);
    bus.connect(this.dip);
    this.bus = bus; this.next = now + 0.12;
    this.step = PLACES[name] ? Math.floor((this.left.get(TRACKS[name].play) ?? 0) / 32) * 32 : 0; // a place picks up at the start of a phrase; moods and fights always begin at the beginning
  }

  private beatTimer = 0;
  private heardAt = 0; private checkedAt = 0; private stuck = 0;
  /** Once a second, whether the sound is really moving. An Xbox may rest or stop it on its own and never say (24 December: the music
   *  cut out and stayed out). Asked to go on first; still not moving three seconds later, the engine is made afresh. */
  private keepGoing(): void {
    const a = this.ctx, ms = performance.now(); if (ms - this.checkedAt < 1000) return;
    if (!a) { this.checkedAt = ms; if (this.ran) this.start(); return; } // the last one couldn't be made: try again
    const late = ms - this.checkedAt > 5000, out = new Float32Array(this.ear.fftSize); this.ear.getFloatTimeDomainData(out); this.checkedAt = ms; // the page itself was held up: no verdict this time
    if (document.hidden) { this.stuck = 0; return; }
    this.hiddenPause = false;
    if (a.currentTime !== this.heardAt || late) {
      this.heardAt = a.currentTime; this.stuck = 0; this.ran ||= a.currentTime > 0;
      // running, but is anything coming out? One broken number in a filter silences everything after it for good
      this.silent = this.on && this.cur && this.musicLevel > 0 && out.every((x) => x === 0) ? this.silent + 1 : 0;
      if (out.some((x) => !Number.isFinite(x)) || (this.silent >= 8 && ms - this.madeAt > 30000)) this.remake();
      return;
    }
    void a.resume().catch(() => {});
    if ((a.currentTime === 0 && !this.ran) || ++this.stuck < 3) return; // before the first press a browser keeps it still, rightly
    this.remake();
  }
  private silent = 0; private madeAt = 0; private ran = false;
  /** How many times the sound has been made afresh (tests). */
  remade = 0;
  /** Throws the engine away and starts another on the same tune. */
  private remake(): void {
    const a = this.ctx; if (!a) return;
    this.ctx = null; this.bus = null; this.hush = null; this.talking = false; this.stuck = this.silent = 0; this.madeAt = performance.now(); this.remade++;
    if (a.state !== "closed") void a.close().catch(() => {});
    this.start();
  }

  /** Plays a recorded line straight out, beside the music. Undefined when the engine isn't running. at() is how far in it is, or -1 once it's over. */
  say(line: AudioBuffer, volume: number, over: () => void): { at(): number; stop(): void } | undefined {
    const a = this.ctx; if (!a || a.state !== "running") return;
    const n = a.createBufferSource(), g = a.createGain(), t = a.currentTime; let done = false;
    n.buffer = line; g.gain.value = volume; n.connect(g); g.connect(a.destination); n.start();
    n.onended = () => { g.disconnect(); if (!done) { done = true; over(); } };
    return { at: () => (done || this.ctx !== a ? -1 : a.currentTime - t), stop: () => { done = true; try { n.stop(); } catch { /* already over */ } } };
  }

  private schedule(): void {
    const a = this.ctx; if (!a) return;
    if (!this.cur || !this.on || !this.bus) { this.next = a.currentTime + 0.1; return; }
    const tr = TRACKS[this.cur], e = 60 / tr.bpm / 2;
    if (this.next < a.currentTime) this.next = a.currentTime + 0.05;
    while (this.next < a.currentTime + AHEAD) { try { tr.play(this.step, this.next, this.bus, e); } catch (err) { this.errors++; this.lastError = String(err); } this.step++; this.next += e; }
  }

  /** One note of an instrument. */
  voice(kind: Kind, m: number, t: number, dur: number, vel: number, out: Out | null): void {
    const a = this.ctx; if (!a || !out) return;
    const f = mtof(m), g = a.createGain(); g.gain.value = 0; g.connect(out);
    const end = t + dur;
    const osc = (type: OscillatorType, freq: number, det = 0, start = t, stop = end + 2): OscillatorNode => { const o = a.createOscillator(); o.type = type; o.frequency.value = freq; o.detune.value = det; o.start(start); o.stop(stop); return o; };
    const noise = (start: number, stop: number): AudioBufferSourceNode => { const n = a.createBufferSource(); n.buffer = this.noise; n.loop = true; n.start(start, rand()); n.stop(stop); return n; };
    const filt = (type: BiquadFilterType, freq: number, q = 1): BiquadFilterNode => { const b = a.createBiquadFilter(); b.type = type; b.frequency.value = freq; b.Q.value = q; return b; };
    const gain = (v: number): GainNode => { const x = a.createGain(); x.gain.value = v; return x; };
    switch (kind) {
      case "pluck": {
        const lp = filt("lowpass", f * 9); lp.frequency.setValueAtTime(f * 9, t); lp.frequency.exponentialRampToValueAtTime(f * 1.4, t + 0.7); lp.connect(g);
        osc("triangle", f).connect(lp); const h = gain(0.25); osc("sawtooth", f, 4).connect(h); h.connect(lp);
        g.gain.setValueAtTime(vel, t); g.gain.exponentialRampToValueAtTime(0.0005, t + Math.max(1.2, dur * 2)); break;
      }
      case "bell": {
        const car = osc("sine", f, 0, t, t + 4), mod = osc("sine", f * 3.01, 0, t, t + 4), mg = a.createGain();
        mg.gain.setValueAtTime(f * 1.6, t); mg.gain.exponentialRampToValueAtTime(f * 0.05, t + 1.6); mod.connect(mg); mg.connect(car.frequency); car.connect(g);
        g.gain.setValueAtTime(vel, t); g.gain.exponentialRampToValueAtTime(0.0005, t + 3.5); break;
      }
      case "flute": {
        const o = osc("sine", f), o2 = osc("triangle", f * 2, 3), lfo = osc("sine", 5.2, 0, t), lg = a.createGain();
        lg.gain.setValueAtTime(0, t); lg.gain.linearRampToValueAtTime(f * 0.012, t + 0.35); lfo.connect(lg); lg.connect(o.frequency);
        const h = gain(0.12); o2.connect(h); h.connect(g); o.connect(g);
        const n = noise(t, end + 0.3), bp = filt("bandpass", f * 2, 2), ng = gain(0.05); n.connect(bp); bp.connect(ng); ng.connect(g);
        g.gain.setValueAtTime(0, t); g.gain.linearRampToValueAtTime(vel, t + 0.08); g.gain.setTargetAtTime(vel * 0.8, t + 0.1, 0.3); g.gain.setTargetAtTime(0, end, 0.12); break;
      }
      case "pad": {
        const lp = filt("lowpass", 700 + vel * 600, 0.5); lp.connect(g);
        for (const d of [-9, 0, 8]) osc("sawtooth", f, d, t, end + 2.5).connect(lp);
        g.gain.setValueAtTime(0, t); g.gain.linearRampToValueAtTime(vel * 0.3, t + Math.min(1.5, dur * 0.5)); g.gain.setTargetAtTime(0, end, 0.6); break;
      }
      case "bass": {
        const lp = filt("lowpass", 380); lp.connect(g);
        osc("sine", f).connect(lp); osc("triangle", f * 2).connect(lp);
        g.gain.setValueAtTime(0, t); g.gain.linearRampToValueAtTime(vel, t + 0.02); g.gain.setTargetAtTime(vel * 0.5, t + 0.05, 0.3); g.gain.setTargetAtTime(0, end, 0.1); break;
      }
      case "drum": {
        const o = osc("sine", 110, 0, t, t + 0.6); o.frequency.setValueAtTime(140, t); o.frequency.exponentialRampToValueAtTime(48, t + 0.25); o.connect(g);
        const n = noise(t, t + 0.2), lp = filt("lowpass", 900), ng = gain(0.5); n.connect(lp); lp.connect(ng); ng.connect(g);
        g.gain.setValueAtTime(vel, t); g.gain.exponentialRampToValueAtTime(0.0005, t + 0.45); break;
      }
      case "tick": case "step": {
        const n = noise(t, t + 0.12), bp = filt(kind === "tick" ? "highpass" : "bandpass", kind === "tick" ? 6000 : m); n.connect(bp); bp.connect(g);
        g.gain.setValueAtTime(vel, t); g.gain.exponentialRampToValueAtTime(0.0005, t + (kind === "tick" ? 0.05 : 0.09)); break;
      }
      case "metal": {
        const car = osc("square", f, 0, t, t + 1.5), mod = osc("sine", f * 2.71, 0, t, t + 1.5), mg = a.createGain(); mg.gain.setValueAtTime(f * 4, t); mg.gain.exponentialRampToValueAtTime(10, t + 0.6); mod.connect(mg); mg.connect(car.frequency);
        const bp = filt("bandpass", 1400, 3); car.connect(bp); bp.connect(g);
        g.gain.setValueAtTime(vel, t); g.gain.exponentialRampToValueAtTime(0.0005, t + 1.1); break;
      }
      case "hiss": case "wind": case "crackle": {
        const n = noise(t, end + 1), f2 = filt(kind === "wind" ? "bandpass" : "highpass", kind === "hiss" ? 2500 : kind === "wind" ? 500 : 3000, kind === "wind" ? 0.6 : 0.7); n.connect(f2); f2.connect(g);
        if (kind === "crackle") { g.gain.setValueAtTime(0, t); for (let i = 0; i < 10; i++) { const tt = t + rand() * dur; g.gain.setValueAtTime(vel * rand(), tt); g.gain.setTargetAtTime(0, tt + 0.01, 0.01); } }
        else { g.gain.setValueAtTime(0, t); g.gain.linearRampToValueAtTime(vel, t + dur * 0.4); g.gain.linearRampToValueAtTime(0, end + 0.8); }
        break;
      }
      case "whoosh": {
        const n = noise(t, t + dur + 0.2), lp = filt("lowpass", 200); lp.frequency.setValueAtTime(200, t); lp.frequency.exponentialRampToValueAtTime(1800, t + dur * 0.5); lp.frequency.exponentialRampToValueAtTime(200, t + dur); n.connect(lp); lp.connect(g);
        g.gain.setValueAtTime(0, t); g.gain.linearRampToValueAtTime(vel, t + dur * 0.5); g.gain.linearRampToValueAtTime(0, t + dur); break;
      }
    }
  }
}

export const audio = new Engine();
const v = (kind: Kind, m: number, t: number, dur: number, vel: number, out: Out): void => audio.voice(kind, m, t, dur, vel, out);

// ---- The foal song: 8 bars of eighth notes in D dorian ----
const FOAL: [number, number][] = [[74, 2], [69, 2], [77, 4], [76, 2], [74, 2], [72, 2], [74, 2], [69, 3], [67, 1], [65, 2], [67, 2], [69, 8],
  [74, 2], [69, 2], [77, 4], [79, 2], [77, 2], [76, 2], [74, 2], [72, 3], [74, 1], [76, 2], [72, 2], [74, 8]];
const FOAL_AT: Record<number, [number, number]> = (() => { const m: Record<number, [number, number]> = {}; let p = 0; for (const [n, d] of FOAL) { m[p] = [n, d]; p += d; } return m; })();
const CH = [[50, 57, 62, 65], [48, 55, 60, 64], [53, 57, 60, 65], [45, 52, 57, 60], [50, 57, 62, 65], [46, 53, 58, 62], [48, 55, 60, 64], [50, 57, 62, 65]];
const SOMBRE = [[50, 57, 62, 65], [46, 53, 58, 62], [43, 50, 55, 58], [45, 52, 57, 61]];
const bar = (n: number, len: number): number => Math.floor(n / 8) % len;

// ---- God Lee's score: two motifs, and every God Lee cue grows out of them ----
// LEE: Lee's theme in G major. Up a bright triad, a skip back, then a cheeky "Bap ba-NAP!" ending: a leap to the
// top G, a breath, and the G again. Four bars; the second two answer the first and come home.
// GREY: the Grey Armada (Umbrax, the Gloam). Lee's rising triad turned upside down into a falling minor one, then a
// semitone sag that wobbles and sinks, like colour draining out of the world. 0 is a rest.
const LEE: [number, number][] = [[67, 1], [71, 1], [74, 2], [76, 1], [74, 1], [71, 2], [72, 1], [74, 1], [76, 2], [74, 1], [79, 1], [0, 1], [79, 1],
  [76, 1], [74, 1], [72, 2], [71, 1], [69, 1], [67, 2], [69, 1], [71, 1], [72, 1], [74, 1], [71, 2], [67, 2]];
const GREY: [number, number][] = [[62, 2], [58, 2], [55, 4], [56, 2], [55, 6]];
const atOf = (tune: [number, number][]): Record<number, [number, number]> => { const m: Record<number, [number, number]> = {}; let p = 0; for (const [nt, d] of tune) { if (nt) m[p] = [nt, d]; p += d; } return m; };
const LEE_AT = atOf(LEE), GREY_AT = atOf(GREY);
/** Lee's theme note at eighth p of its 32 (undefined between notes). */
const lee = (p: number): [number, number] | undefined => LEE_AT[((p % 32) + 32) % 32];
const grey = (p: number): [number, number] | undefined => GREY_AT[((p % 16) + 16) % 16];
/** Lee's theme in G minor (B to B flat, E to E flat), for sad scenes and the hard fights. */
const minor = (m: number): number => (m % 12 === 11 || m % 12 === 4 ? m - 1 : m);
/** Lee's theme in G lydian (C to C sharp): the same tune, but full of wonder. */
const lydian = (m: number): number => (m % 12 === 0 ? m + 1 : m);
/** Lee's theme in a five-note scale (no C or F sharp): open and airy, for the mountains and the steppe. */
const pent = (m: number): number => (m % 12 === 0 ? m + 2 : m % 12 === 6 ? m - 2 : m);
/** Lee's theme in Hijaz (A flat, E flat, F natural): a desert colour for Sunmarch. */
const hijaz = (m: number): number => (m % 12 === 9 || m % 12 === 4 || m % 12 === 6 ? m - 1 : m);
/** The note a third below in G major, to sing the theme in two parts. */
const third = (m: number): number => (m % 12 === 11 || m % 12 === 4 || m % 12 === 6 ? m - 4 : m - 3);
const G_CH = [[43, 50, 55, 59], [48, 55, 60, 64], [50, 57, 62, 67], [43, 50, 55, 59], [40, 47, 52, 55], [48, 55, 60, 64], [50, 57, 62, 67], [43, 50, 55, 59]]; // the D chord holds a G, not an F sharp: the theme sits on G there, and the two rubbed

const GL: Record<string, Track> = {
  // home: Puddlebrook and the lighthouse. Lee's theme slow and small on bells over warm G chords, then a rocking pluck.
  "gl-home": { bpm: 64, vol: 0.54, play(n, t, o, e) { const b = bar(n, 8), i = n % 8, c = G_CH[b];
    if (i === 0) { v("pad", c[0] + 12, t, e * 8, 0.28, o); v("pad", c[2], t, e * 8, 0.18, o); }
    if (b < 4) { const nt = lee(b * 8 + i); if (nt) v("bell", nt[0] + 12, t, e, 0.06, o); }
    else if (i % 2 === 0) v("pluck", c[[1, 2, 3, 2][i / 2]] + 12, t, e, 0.06, o); } },
  // lullaby: night and rest. The theme very slow, a little unsteady, like someone humming it half asleep.
  "gl-lullaby": { bpm: 46, vol: 0.58, play(n, t, o, e) { const b = bar(n, 8), i = n % 8, c = G_CH[b];
    if (i === 0) { v("pad", c[0], t, e * 8, 0.32, o); v("pad", c[2] - 0.3, t, e * 8, 0.22, o); }
    const nt = lee(b * 8 + i); if (nt && rand() < 0.85) v("bell", nt[0] + (rand() - 0.5) * 0.4, t, e, 0.05, o); } },
  // wonder: discovery. Sparkling arpeggios over G and A (the bright lydian lift) and the theme on flute, C sharpened.
  "gl-wonder": { bpm: 72, vol: 0.67, play(n, t, o, e) { const b = bar(n, 8), i = n % 8, c = [[43, 50, 55, 59], [45, 52, 57, 61], [43, 50, 55, 59], [47, 54, 59, 62]][b % 4];
    v("pluck", c[[0, 1, 2, 3, 3, 2, 1, 2][i]] + 24, t, e, 0.05, o);
    if (i === 0) { v("pad", c[0] + 12, t, e * 8, 0.24, o); v("bass", c[0] - 12, t, e * 6, 0.16, o); }
    if (b >= 4) { const nt = lee((b - 4) * 8 + i); if (nt) v("flute", lydian(nt[0]), t, nt[1] * e * 0.95, 0.13, o); }
    else if (i === 5 && b % 2 === 1) v("bell", c[3] + 24, t, e, 0.04, o); } },
  // funny: a silly moment. Oom-pah bounce, the theme hopped out staccato, and a wonky slide into its "Bap ba-NAP!".
  "gl-funny": { bpm: 132, vol: 0.6, play(n, t, o, e) { const b = bar(n, 4), i = n % 8, c = [G_CH[0], G_CH[1], G_CH[2], G_CH[0]][b];
    if (i === 0 || i === 4) v("bass", (i === 0 ? c[0] : c[1]) - 12, t, e * 0.8, 0.26, o);
    if (i === 2 || i === 6) { v("pluck", c[2] + 12, t, e * 0.5, 0.07, o); v("pluck", c[3] + 12, t, e * 0.5, 0.06, o); }
    if (i % 2 === 1) v("tick", 0, t, e, 0.03, o);
    if (n % 64 >= 32) { const p = (n % 64) - 32, nt = lee(p); if (nt) v("flute", nt[0] + (p === 15 ? -1 : 0), t, e * 0.5, 0.12, o); }
    if (n % 64 === 30) v("bell", 66, t, e, 0.04, o); } },
  // the Groaning Countess: a sea waltz that leans one way, and then the other, with a knock, knock... knock at the end of every verse
  "gl-countess": { bpm: 138, vol: 0.46, play(n, t, o, e) { const k = Math.floor(n / 6), i = n % 6, c = [[43, 50, 55, 59], [48, 55, 60, 64], [43, 50, 55, 59], [50, 57, 62, 66], [40, 47, 52, 55], [48, 55, 60, 64], [50, 57, 62, 66], [43, 50, 55, 59]][k % 8];
    if (i === 0) v("bass", c[0] - (k % 2 ? 0 : 12), t, e * 2.6, 0.22, o);
    if (i === 2 || i === 4) { v("pluck", c[1] + 12, t, e, 0.06, o); v("pluck", c[2] + 12, t, e, 0.05, o); }
    const m = [[0, 71], [4, 74], [6, 76], [10, 74], [12, 71], [16, 67], [18, 69], [24, 71], [28, 74], [30, 79], [34, 78], [36, 76], [40, 74], [42, 71]], q = m.find((x) => x[0] === n % 48);
    if (q && n % 192 >= 48) v("flute", q[1], t, e * 2.8, 0.1, o);
    if ([42, 43, 46].includes(n % 48)) v("drum", 0, t, e, 0.14, o); } },
  // the Hurtlestone Mine: clickety-clack, clickety-clack, with a tune that keeps nearly falling off the end of the rails
  "gl-hurtle": { bpm: 120, vol: 0.46, play(n, t, o, e) { const b = bar(n, 8), i = n % 8, c = [[45, 52, 57, 60], [45, 52, 57, 60], [50, 57, 62, 65], [45, 52, 57, 60], [45, 52, 57, 60], [41, 48, 53, 57], [50, 57, 62, 65], [40, 47, 52, 57]][b];
    if (i % 4 === 0) v("drum", 0, t, e, i === 0 ? 0.17 : 0.11, o);
    if (i % 4 === 0 || i % 4 === 1) v("tick", 0, t, e, i % 4 === 0 ? 0.05 : 0.03, o);
    if (i === 0 || i === 3 || i === 6) v("bass", c[i === 3 ? 1 : 0] - 12, t, e * 1.5, 0.2, o);
    if (i % 2 === 1) v("pluck", c[[1, 2, 3, 2][(i - 1) / 2]] + 12, t, e * 0.8, 0.055, o);
    const nt = lee((b % 4) * 8 + i); if (nt && n % 128 >= 32) v("flute", minor(nt[0]) + 2, t, nt[1] * e * 0.9, 0.1, o);
    if (n % 128 === 126) v("bell", 83, t, e * 4, 0.05, o); } },
  // heroic: Lee steps up. The theme bold on flute, doubled by bells the second time, over driving plucks and drums.
  "gl-heroic": { bpm: 100, vol: 0.52, play(n, t, o, e) { const b = bar(n, 8), i = n % 8, c = [G_CH[0], G_CH[1], G_CH[2], G_CH[0], G_CH[4], G_CH[1], G_CH[2], G_CH[2]][b];
    v("pluck", c[[1, 2, 3, 2][i % 4]] + 12, t, e, 0.06, o);
    if (i === 0 || i === 4) v("drum", 0, t, e, i === 0 ? 0.34 : 0.2, o);
    if (i === 0 || i === 3 || i === 6) v("bass", c[0] - 12, t, e * 2, 0.24, o);
    const nt = lee(b * 8 + i); if (nt) { v("flute", nt[0], t, nt[1] * e * 0.95, 0.14, o); if (b >= 4) v("bell", nt[0] + 12, t, e, 0.04, o); } } },
  // triumph: victory. The theme lifted into D major as a fanfare, bells on top, drums on every beat.
  "gl-triumph": { bpm: 116, vol: 0.46, play(n, t, o, e) { const b = bar(n, 4), i = n % 8, c = [[50, 57, 62, 66], [55, 62, 67, 71], [57, 64, 69, 74], [50, 57, 62, 66]][b];
    if (i % 2 === 0) v("drum", 0, t, e, i === 0 ? 0.4 : 0.18, o);
    if (i === 0) { v("pad", c[1], t, e * 8, 0.26, o); v("pad", c[2], t, e * 8, 0.2, o); }
    v("bass", c[0] - 12 + (i % 2 ? 12 : 0), t, e * 0.8, i % 2 ? 0.12 : 0.24, o);
    const nt = lee(b * 8 + i); if (nt) { v("flute", nt[0] + 7, t, nt[1] * e * 0.95, 0.14, o); v("bell", nt[0] + 19, t, e, 0.035, o); } } },
  // tender: warm family and friends. The theme slow and soft on bells over G, E minor, C and G.
  "gl-tender": { bpm: 58, vol: 0.7, play(n, t, o, e) { const b = bar(n, 8), i = n % 8, c = [G_CH[0], b < 4 ? G_CH[4] : G_CH[1], G_CH[1], G_CH[0]][b % 4];
    if (i === 0) { v("pad", c[0] + 12, t, e * 8, 0.26, o); v("pad", c[3], t, e * 8, 0.18, o); v("bass", c[0] - 12, t, e * 6, 0.12, o); }
    if (i === 2 || i === 6) v("pluck", c[2] + 12, t, e, 0.045, o);
    const nt = lee(b * 8 + i); if (nt && n % 128 < 96) v("bell", nt[0] + 12, t, e, 0.055, o); } },
  // sad: sorry, loss, a friendship broken. The theme in G minor, low and slow, with gaps. Gentle: no drums, no
  // clashes, nothing frightening; it ends each round on a warm major chord so it never sinks too far.
  "gl-sad": { bpm: 50, vol: 0.53, play(n, t, o, e) { const b = bar(n, 8), i = n % 8, c = [[43, 50, 55, 58], [39, 46, 51, 55], [48, 55, 60, 63], [50, 57, 62, 66], [43, 50, 55, 58], [39, 46, 51, 55], [48, 55, 60, 63], [43, 50, 55, 59]][b];
    if (i === 0) { v("pad", c[0], t, e * 8, 0.36, o); v("pad", c[2], t, e * 8, 0.24, o); v("bass", c[0] - 12, t, e * 8, 0.14, o); }
    const nt = lee(b * 8 + i); if (nt && (b % 4 !== 3 || i < 3)) v("flute", minor(nt[0]) - 12, t, nt[1] * e * 0.9, 0.11, o); } },
  // tension: danger near. A ticking pulse; the Grey motif creeps in high while the head of Lee's theme can't finish.
  "gl-tension": { bpm: 112, vol: 0.5, play(n, t, o, e) { const i = n % 8, b = bar(n, 4), r = [38, 38, 39, 36][b];
    v("bass", r + (i % 2 ? 12 : 0), t, e * 0.7, i % 2 ? 0.12 : 0.22, o);
    v("tick", 0, t, e, i % 2 ? 0.025 : 0.045, o);
    if (i === 0) v("drum", 0, t, e, 0.32, o); if (i === 6) v("drum", 0, t, e, 0.18, o);
    if (i === 0 && b % 2 === 0) v("pad", r + 24, t, e * 16, 0.26, o);
    if (b >= 2) { const nt = grey((b - 2) * 8 + i); if (nt) v("pluck", nt[0] + 12, t, e * 2, 0.07, o); }
    else if (b === 0 && i < 4) { const nt = lee(i); if (nt) v("bell", nt[0] + 7, t, e, 0.04, o); } } },
  // menace: the Grey arrives. Drones a semitone apart, a slow heartbeat, and the Grey motif sinking in the dark.
  "gl-menace": { bpm: 60, vol: 0.55, play(n, t, o, e) { const i = n % 8;
    if (n % 32 === 0) { v("pad", 38, t, e * 32, 0.55, o); v("pad", 39, t, e * 32, 0.26, o); v("wind", 0, t, e * 24, 0.05, o); }
    if (i === 0) v("drum", 0, t, e, 0.3, o); if (i === 1) v("drum", 0, t, e, 0.15, o);
    if (n % 64 < 16) { const nt = grey(n % 16); if (nt) v("flute", nt[0] - 12, t, nt[1] * e * 0.95, 0.12, o); }
    if (n % 64 === 44) v("bell", 87, t, e, 0.025, o); } },
  // mystery: a puzzle or a secret. Plinks round an E minor and a C augmented chord; the theme's first bar asks a
  // question by ending a semitone too high.
  "gl-mystery": { bpm: 76, vol: 0.85, play(n, t, o, e) { const b = bar(n, 4), i = n % 8, c = [[40, 47, 54, 55], [36, 44, 52, 55], [40, 47, 54, 55], [38, 45, 50, 54]][b];
    if (i === 0) { v("pad", c[0] + 12, t, e * 8, 0.22, o); v("bass", c[0] - 12, t, e * 4, 0.14, o); }
    if (i === 0 || i === 3 || i === 5) v("pluck", c[[1, 2, 3][i % 3]] + 24, t, e, 0.05, o);
    if (i % 4 === 2) v("tick", 0, t, e, 0.02, o);
    if (n % 64 >= 32 && n % 64 < 40) { const nt = lee(n % 8); if (nt) v("bell", nt[0] + (n % 8 === 6 ? 1 : 0), t, e, 0.05, o); } } },
  // battle: a fight. The Grey motif as a driving bass riff in D; Lee's theme answers on flute in D dorian.
  "gl-battle": { bpm: 140, vol: 0.49, play(n, t, o, e) { const i = n % 8, b = bar(n, 8), roots = [38, 38, 36, 38];
    if (i === 0 || i === 3 || i === 6) v("drum", 0, t, e, i === 0 ? 0.5 : 0.32, o);
    if (i === 4) v("drum", 0, t, e, 0.22, o);
    v("tick", 0, t, e, i % 2 ? 0.03 : 0.05, o);
    const g = grey((b % 2) * 8 + i); v("bass", g ? g[0] - 24 + (roots[b % 4] - 38) : roots[b % 4] - 12 + (i % 2 ? 12 : 0), t, e * 0.9, 0.26, o);
    if (i === 0 || i === 3 || i === 6) v("pluck", roots[b % 4] + 15, t, e, 0.08, o);
    if (b >= 4) { const nt = lee((b - 4) * 8 + i); if (nt) { const m = nt[0] - 5; v("flute", m % 12 === 6 ? m - 1 : m, t, nt[1] * e * 0.9, 0.11, o); } } } },
  // boss: a big fight with the Grey. The Grey motif huge and low, a semitone-clashing pad, metal on the off-beat, and
  // Lee's theme in minor fighting through on top.
  "gl-boss": { bpm: 112, vol: 0.5, play(n, t, o, e) { const i = n % 8, b = bar(n, 8);
    if (n % 32 === 0) { v("pad", 38, t, e * 32, 0.4, o); v("pad", 39, t, e * 32, 0.22, o); }
    if (i === 0 || i === 2 || i === 3 || i === 6) v("drum", 0, t, e, i === 0 ? 0.58 : 0.36, o);
    const g = grey(n % 16); v("bass", (g ? g[0] : 55) - 24 + (b % 4 >= 2 ? 3 : 0), t, e * 0.85, g ? 0.32 : 0.18, o);
    if (i === 4) v("metal", 62 + (b % 2), t, e * 2, 0.05, o);
    if (b >= 4) { const nt = lee((b - 4) * 8 + i); if (nt) v("flute", minor(nt[0]) - 5, t, nt[1] * e * 0.9, 0.11, o); } } },

  // ---- places: each land's own music, all from Lee's theme or the Grey ----
  // Puddlebrook: the cosy seaside village. A lilting squeezebox pluck, the theme on flute, gulls and wind off the sea.
  "gl-puddlebrook": { bpm: 96, vol: 0.5, play(n, t, o, e) { const b = bar(n, 8), i = n % 8, c = G_CH[b];
    v("pluck", c[[0, 2, 3, 2, 1, 2, 3, 2][i]] + 12, t, e, i % 4 === 0 ? 0.08 : 0.05, o);
    if (i === 0 || i === 4) v("bass", (i === 0 ? c[0] : c[1]) - 12, t, e * 3, 0.22, o);
    if (b >= 4) { const nt = lee((b - 4) * 8 + i); if (nt) v("flute", nt[0], t, nt[1] * e * 0.95, 0.12, o); }
    if (n % 128 === 0) v("wind", 0, t, e * 48, 0.03, o); if (n % 64 === 21) v("flute", 88, t, e * 0.6, 0.03, o); } },
  // Cloudspire: tea terraces above the clouds. An open fifth drone, the theme on flute in a five-note scale, slow
  // plucked strings and high bells like prayer chimes.
  "gl-cloudspire": { bpm: 72, vol: 0.57, play(n, t, o, e) { const b = bar(n, 8), i = n % 8;
    if (n % 32 === 0) { v("pad", 43, t, e * 32, 0.3, o); v("pad", 50, t, e * 32, 0.22, o); }
    if (i === 0 || i === 3 || i === 6) v("pluck", [55, 62, 64, 67, 69][(b + i) % 5], t, e * 2, 0.06, o);
    if (b % 2 === 0) { const nt = lee((b % 4) * 8 + i); if (nt) v("flute", pent(nt[0]), t, nt[1] * e * 0.95, 0.12, o); }
    else if (i === 4) v("bell", [86, 88, 91][b % 3], t, e, 0.035, o); } },
  // The lighthouse: home base. Steady and warm: a slow pulse like the turning beam, the theme on bells, a low toll.
  "gl-lighthouse": { bpm: 76, vol: 0.47, play(n, t, o, e) { const b = bar(n, 8), i = n % 8, c = [G_CH[0], G_CH[4], G_CH[1], G_CH[2]][b % 4];
    if (i === 0) { v("pad", c[0] + 12, t, e * 8, 0.24, o); v("pad", c[2], t, e * 8, 0.18, o); }
    if (i % 4 === 0) v("bass", c[0] - 12, t, e * 3, 0.2, o);
    if (i % 2 === 1) v("pluck", c[[1, 2, 3, 2][(i - 1) / 2]] + 12, t, e, 0.05, o);
    const nt = lee(b * 8 + i); if (nt && n % 128 < 64) v("bell", nt[0] + 12, t, e, 0.05, o);
    if (n % 32 === 0) v("bell", 55, t, e * 4, 0.04, o); } },
  // Greyford gone grey: hollow fifths and the theme in minor with notes missing, the Grey motif underneath.
  "gl-greyford-grey": { bpm: 56, vol: 0.58, play(n, t, o, e) { const b = bar(n, 8), i = n % 8;
    if (n % 32 === 0) { v("pad", 43, t, e * 32, 0.32, o); v("pad", 50, t, e * 32, 0.2, o); }
    const nt = lee(b * 8 + i); if (nt && i % 4 === 0) v("bell", minor(nt[0]), t, e, 0.035, o);
    if (n % 64 >= 48) { const g = grey(n % 16); if (g) v("flute", g[0] - 12, t, g[1] * e * 0.9, 0.08, o); } } },
  // Greyford with its colour back: rising plucks from E minor up to G, and the theme blooming on flute.
  "gl-greyford": { bpm: 70, vol: 0.64, play(n, t, o, e) { const b = bar(n, 8), i = n % 8, c = [G_CH[4], G_CH[1], G_CH[0], G_CH[2]][b % 4];
    v("pluck", c[[0, 1, 2, 3, 1, 2, 3, 3][i]] + 12 + (i >= 6 ? 12 : 0), t, e, 0.05, o);
    if (i === 0) { v("pad", c[0] + 12, t, e * 8, 0.22, o); v("bass", c[0] - 12, t, e * 6, 0.15, o); }
    if (b >= 4) { const nt = lee((b - 4) * 8 + i); if (nt) v("flute", nt[0], t, nt[1] * e * 0.95, 0.12, o); } } },
  // Clanghammer: the cliff mill town. Clank, clank, clank-clank on metal, a pumping bass, steam, and the theme
  // hammered out low and in minor like a work song.
  "gl-clanghammer": { bpm: 108, vol: 0.54, play(n, t, o, e) { const b = bar(n, 8), i = n % 8;
    if (i === 0 || i === 3 || i === 6) v("metal", 50, t, e * 0.5, i === 0 ? 0.06 : 0.04, o);
    if (i === 0 || i === 4) v("drum", 0, t, e, i === 0 ? 0.3 : 0.2, o);
    v("bass", [31, 31, 38, 31, 31, 38, 36, 38][i] + (b % 4 === 3 ? -2 : 0), t, e * 0.6, 0.18, o);
    if (n % 32 === 14) v("hiss", 0, t, e * 2, 0.05, o);
    if (b >= 4) { const nt = lee((b - 4) * 8 + i); if (nt) v("pluck", minor(nt[0]) - 12, t, e * 1.5, 0.08, o); } } },
  // Tidewhistle: the stilt village. Waves rocking the bass, the great tide bell every two bars, the theme on flute.
  "gl-tidewhistle": { bpm: 88, vol: 0.5, play(n, t, o, e) { const b = bar(n, 8), i = n % 8, c = [G_CH[0], G_CH[5], G_CH[4], G_CH[6]][b % 4];
    if (i === 0 || i === 5) v("bass", (i === 0 ? c[0] : c[1]) - 12, t, e * 4, 0.2, o);
    if (i % 2 === 0) v("pluck", c[[1, 2, 3, 2][i / 2]] + 12, t, e * 1.5, 0.05, o);
    if (n % 16 === 0) v("bell", n % 32 === 0 ? 55 : 62, t, e * 4, 0.05, o);
    if (n % 128 === 0) v("wind", 0, t, e * 64, 0.03, o);
    if (n % 128 >= 64) { const nt = lee(n % 32); if (nt) v("flute", nt[0], t, nt[1] * e * 0.95, 0.11, o); } } },
  // Emberglen: hot springs and two clans. West calls a bar of the theme low on flute, east answers high on pluck;
  // the ground rumbles and crackles underneath.
  "gl-emberglen": { bpm: 84, vol: 0.58, play(n, t, o, e) { const b = bar(n, 8), i = n % 8, c = [[43, 50, 55, 58], [41, 48, 53, 57]][b % 2];
    if (i === 0) { v("pad", c[0], t, e * 8, 0.3, o); v("bass", c[0] - 12, t, e * 4, 0.2, o); }
    if (n % 16 === 8) v("crackle", 0, t, e * 4, 0.05, o);
    const nt = lee((b % 4) * 8 + i); if (nt) { if (b % 2 === 0) v("flute", minor(nt[0]) - 12, t, nt[1] * e * 0.9, 0.12, o); else v("pluck", minor(nt[0]) + 12, t, e * 1.5, 0.07, o); }
    if (i === 4) v("drum", 0, t, e, 0.15, o); } },
  // Sunmarch: the desert caravan. A camel-gait drum, a drone, quick hammered-string repeats, and the theme on flute
  // in a Persian-sounding scale (Hijaz) with a little turn on its long notes.
  "gl-sunmarch": { bpm: 92, vol: 0.58, play(n, t, o, e) { const b = bar(n, 8), i = n % 8;
    if (n % 32 === 0) { v("pad", 43, t, e * 32, 0.26, o); v("pad", 50, t, e * 32, 0.18, o); }
    if (i === 0 || i === 3) v("drum", 0, t, e, i === 0 ? 0.3 : 0.18, o); if (i === 5 || i === 6) v("tick", 0, t, e, 0.04, o);
    if (i % 2 === 0) { const m = [55, 56, 59, 60][(b + i / 2) % 4]; v("pluck", m + 12, t, e * 0.5, 0.05, o); v("pluck", m + 12, t + e * 0.5, e * 0.5, 0.035, o); }
    if (b >= 4) { const nt = lee((b - 4) * 8 + i); if (nt) { v("flute", hijaz(nt[0]), t, nt[1] * e * 0.95, 0.12, o); if (nt[1] >= 2) v("flute", hijaz(nt[0]) + 1, t + e * 0.25, e * 0.2, 0.05, o); } } } },
  // The Rainbow Kettle: a sunny walk up a mountain that burbles. A skipping bass, bubbles popping up a chord like a pan coming to
  // the boil, a puff of steam, and Lee's theme on bells, then on flute, with a kettle's whistle at the very end.
  "gl-kettle": { bpm: 116, vol: 0.62, play(n, t, o, e) { const b = bar(n, 8), i = n % 8, c = [[43, 55, 59, 62], [48, 55, 60, 64], [40, 55, 59, 64], [50, 54, 57, 62]][b % 4];
    if (i === 0 || i === 3 || i === 6) v("bass", c[0] - (i === 3 ? 0 : 12), t, e * 1.2, 0.17, o); if (i % 2 === 1) v("tick", 0, t, e, 0.03, o); if (i === 4) v("drum", 0, t, e, 0.12, o);
    v("pluck", c[1 + ((i * 2 + b) % 3)] + 12, t, e * 0.7, i % 2 ? 0.04 : 0.06, o); if (n % 64 === 40) v("crackle", 0, t, e * 3, 0.035, o);
    const r = b % 16, nt = r < 4 ? lee(r * 8 + i) : r >= 8 && r < 12 ? lee((r - 8) * 8 + i) : undefined; if (nt) v(r < 4 ? "bell" : "flute", nt[0] + (r < 4 ? 12 : 0), t, nt[1] * e * 0.95, r < 4 ? 0.055 : 0.11, o);
    if (n % 128 === 124) { v("flute", 91, t, e * 3, 0.035, o); v("flute", 92, t + e * 1.4, e * 2, 0.035, o); } } },
  // The Kettle's Heart: the same tune, slow and glowing, over a deep warm hum.
  "gl-kettle-heart": { bpm: 72, vol: 0.5, play(n, t, o, e) { const b = bar(n, 8), i = n % 8, c = [[31, 43, 50, 59], [36, 43, 52, 55]][b % 2];
    if (i === 0) { v("pad", c[1], t, e * 8, 0.3, o); v("pad", c[3], t, e * 8, 0.12, o); v("bass", c[0], t, e * 6, 0.2, o); } if (i === 4) v("drum", 0, t, e, 0.1, o); if (n % 16 === 10) v("crackle", 0, t, e * 4, 0.05, o);
    v("pluck", c[1 + ((i + b) % 3)] + 12, t, e * 1.4, 0.03, o); const nt = b % 8 < 4 ? lee((b % 4) * 8 + i) : undefined; if (nt) v("flute", nt[0] - 12, t, nt[1] * e * 0.95, 0.12, o); } },
  // The House of a Thousand Mornings: light running from mirror to mirror. Quick hammered strings chase each other round a rising
  // scale over a still drone, small bells answer, and Lee's theme comes in like the sun.
  "gl-mornings": { bpm: 104, vol: 0.68, play(n, t, o, e) { const b = bar(n, 8), i = n % 8, s = [55, 59, 60, 62, 66, 67, 71, 72], up = (b % 4 < 2 ? i : 7 - i);
    if (n % 32 === 0) { v("pad", 43, t, e * 32, 0.24, o); v("pad", 50, t, e * 32, 0.16, o); v("bass", 31, t, e * 12, 0.14, o); }
    v("pluck", s[up] + 12, t, e * 0.5, 0.055, o); v("pluck", s[(up + 2) % 8] + 12, t + e * 0.5, e * 0.5, 0.032, o); if (i === 0 || i === 3 || i === 6) v("drum", 0, t, e, i ? 0.09 : 0.17, o);
    if (b % 4 === 3 && i % 2 === 0) v("bell", s[7 - i] + 24, t, e * 2, 0.03, o);
    if (b % 16 >= 8) { const nt = lee((b % 4) * 8 + i); if (nt) v(b % 16 < 12 ? "flute" : "bell", nt[0] + (b % 16 < 12 ? 0 : 12), t, nt[1] * e * 0.95, b % 16 < 12 ? 0.12 : 0.06, o); } } },
  // Frostmoor: the steppe. A throat-singing drone with its overtones whistling a tune above it, a galloping drum, and
  // now and then an eagle's cry.
  "gl-frostmoor": { bpm: 66, vol: 0.59, play(n, t, o, e) { const b = bar(n, 8), i = n % 8;
    if (n % 32 === 0) { v("pad", 31, t, e * 32, 0.4, o); v("bass", 31, t, e * 30, 0.16, o); }
    if (b % 2 === 0 && (i === 0 || i === 1 || i === 3)) v("drum", 0, t, e, i === 0 ? 0.22 : 0.12, o);
    if (i % 2 === 0) v("flute", [67, 71, 74, 71, 79, 74, 71, 74][(b * 4 + i / 2) % 8], t, e * 1.8, 0.05, o);
    if (b >= 4) { const nt = lee((b - 4) * 8 + i); if (nt) v("pluck", pent(nt[0]) - 12, t, e * 1.5, 0.07, o); }
    if (n % 128 === 100) v("flute", 91, t, e * 3, 0.04, o); } },
  // The Glitterway: a skating waltz in sunshine. A swinging bass, sleigh ticks, glassy bells running up and down like someone
  // sliding from boulder to boulder, and Lee's theme gliding over the top on the flute.
  "gl-glitterway": { bpm: 104, vol: 0.62, play(n, t, o, e) { const i = n % 6, b = Math.floor(n / 6) % 16, c = [[43, 59, 62, 67], [48, 60, 64, 67], [45, 60, 64, 69], [50, 60, 66, 69]][Math.floor(b / 2) % 4];
    if (i === 0) v("bass", c[0], t, e * 3, 0.14, o); if (i === 2 || i === 4) { v("pluck", c[1], t, e, 0.05, o); v("pluck", c[2], t, e, 0.05, o); }
    if (i % 2 === 0) v("tick", 0, t, e, i ? 0.03 : 0.05, o); if (n % 12 === 0) v("pad", c[0] + 12, t, e * 11.5, 0.14, o);
    if (b % 4 === 3) v("bell", c[1 + (i % 3)] + (i > 2 ? 24 : 12), t, e * 1.5, 0.035, o); if (n % 96 === 90) v("bell", 91, t, e * 4, 0.03, o);
    if (b >= 4 && b < 14 && i % 2 === 0) { const nt = lee(Math.floor(((b - 4) * 6 + i) / 2)); if (nt) v("flute", nt[0], t, nt[1] * e * 1.9, 0.11, o); } } },
  // The Gloam and the Grey Spire: the Grey motif at its strongest, in octaves over semitone drones. Once in a long
  // while a single far bell plays the head of Lee's theme: hope, just about.
  "gl-gloam": { bpm: 58, vol: 0.42, play(n, t, o, e) { const i = n % 8;
    if (n % 32 === 0) { v("pad", 31, t, e * 32, 0.5, o); v("pad", 32, t, e * 32, 0.25, o); v("wind", 0, t, e * 24, 0.05, o); }
    if (i === 0) v("drum", 0, t, e, 0.26, o);
    const g = grey(n % 16); if (g) { v("bass", g[0] - 24, t, g[1] * e * 0.95, 0.2, o); v("flute", g[0] - 12, t, g[1] * e * 0.95, 0.1, o); }
    if (n % 128 >= 120 && n % 128 < 123) { const nt = lee(n % 8); if (nt) v("bell", nt[0] + 12, t, e, 0.03, o); } } },

  // ---- people: themes for their big moments ----
  // Charlee: bouncy and waggy. A bass that bounces, a tail-wag of two notes, the theme's head hopping about on bells.
  "gl-charlee": { bpm: 126, vol: 0.5, play(n, t, o, e) { const b = bar(n, 4), i = n % 8, c = [G_CH[0], G_CH[1], G_CH[0], G_CH[2]][b];
    if (i % 2 === 0) v("bass", (i % 4 === 0 ? c[0] : c[1]) - 12, t, e * 0.7, 0.22, o);
    if (i % 2 === 1) v("pluck", (i % 4 === 1 ? c[3] : c[2]) + 12, t, e * 0.5, 0.06, o);
    if (n % 32 >= 16) { const nt = lee(n % 8); if (nt) v("bell", nt[0] + 12, t, e * 0.6, 0.05, o); }
    if (n % 32 === 31) v("drum", 0, t, e, 0.25, o); } },
  // Jude: a posh little lord. A pompous mini-march: snare ticks, a stately bass, and the theme in C major on flute,
  // short and grand, with a fussy little trill at the end.
  "gl-jude": { bpm: 104, vol: 0.5, play(n, t, o, e) { const b = bar(n, 4), i = n % 8, c = [[48, 55, 60, 64], [53, 60, 65, 69], [55, 62, 67, 71], [48, 55, 60, 64]][b];
    v("tick", 0, t, e, i % 2 ? 0.03 : 0.05, o); if (i === 0 || i === 4) v("drum", 0, t, e, i === 0 ? 0.32 : 0.2, o);
    if (i === 0 || i === 4) v("bass", (i === 0 ? c[0] : c[1]) - 12, t, e * 2, 0.22, o);
    if (i === 2 || i === 6) v("pluck", c[2] + 12, t, e * 0.5, 0.05, o);
    const nt = lee(b * 8 + i); if (nt) v("flute", nt[0] + 5, t, nt[1] * e * 0.7, 0.12, o);
    if (b === 3 && i === 6) { v("flute", 77, t, e * 0.4, 0.06, o); v("flute", 76, t + e * 0.5, e * 0.4, 0.06, o); } } },
  // Nan Tilly: warm and wise. The theme low and unhurried on flute over slow chords, and the kettle's soft bell.
  "gl-nan": { bpm: 60, vol: 0.57, play(n, t, o, e) { const b = bar(n, 8), i = n % 8, c = [G_CH[0], G_CH[4], G_CH[1], G_CH[2]][b % 4];
    if (i === 0) { v("pad", c[0] + 12, t, e * 8, 0.26, o); v("pad", c[3], t, e * 8, 0.16, o); v("bass", c[0] - 12, t, e * 6, 0.14, o); }
    const nt = lee(b * 8 + i); if (nt) v("flute", nt[0] - 12, t, nt[1] * e * 0.95, 0.12, o);
    if (n % 64 === 60) v("bell", 91, t, e, 0.025, o); } },
  // Captain Ami: a jaunty sea shanty. Squeezebox chords, a heave-ho bass and the theme as a shanty in G dorian.
  "gl-ami": { bpm: 120, vol: 0.5, play(n, t, o, e) { const b = bar(n, 4), i = n % 8, c = [[43, 50, 55, 58], [41, 48, 53, 57], [43, 50, 55, 58], [38, 45, 50, 53]][b];
    if (i === 0 || i === 4) v("bass", (i === 0 ? c[0] : c[1]) - 12, t, e * 1.5, 0.24, o);
    if (i === 2 || i === 6) { v("pluck", c[2] + 12, t, e * 0.6, 0.06, o); v("pluck", c[3] + 12, t, e * 0.6, 0.05, o); }
    if (i === 0) v("drum", 0, t, e, 0.28, o);
    const nt = lee(b * 8 + i); if (nt) v("flute", nt[0] % 12 === 11 ? nt[0] - 1 : nt[0], t, nt[1] * e * 0.8, 0.12, o); } },
  // Kade: Lee's new friend. A friendly, easy-going tune on bells. (Nothing in it may hint at what comes later.)
  "gl-kade": { bpm: 84, vol: 0.7, play(n, t, o, e) { const b = bar(n, 4), i = n % 8, c = [G_CH[0], G_CH[1], G_CH[2], G_CH[0]][b];
    if (i === 0) { v("pad", c[0] + 12, t, e * 8, 0.2, o); v("bass", c[0] - 12, t, e * 4, 0.18, o); }
    if (i % 2 === 1) v("pluck", c[[1, 2, 3, 2][(i - 1) / 2]] + 12, t, e, 0.045, o);
    const nt = lee(b * 8 + i); if (nt) v("bell", nt[0], t, e, 0.055, o); } },
  // Daddy and Orla: family. The theme sung in two parts a third apart over a gentle rocking accompaniment.
  "gl-family": { bpm: 66, vol: 0.7, play(n, t, o, e) { const b = bar(n, 8), i = n % 8, c = [G_CH[0], G_CH[1], G_CH[4], G_CH[2]][b % 4];
    if (i === 0) v("bass", c[0] - 12, t, e * 4, 0.18, o);
    if (i === 2 || i === 4 || i === 6) v("pluck", c[i / 2] + 12, t, e, 0.045, o);
    const nt = lee(b * 8 + i); if (nt) { v("bell", nt[0] + 12, t, e, 0.05, o); v("flute", third(nt[0]), t, nt[1] * e * 0.95, 0.08, o); } } },
  // Grandad and Granny: an old-time stride, the theme on a slightly out-of-tune bell, never quite in a hurry.
  "gl-grans": { bpm: 76, vol: 0.6, play(n, t, o, e) { const b = bar(n, 4), i = n % 8, c = [G_CH[0], G_CH[1], G_CH[2], G_CH[0]][b];
    if (i === 0 || i === 4) v("bass", (i === 0 ? c[0] : c[1]) - 12, t, e * 1.5, 0.22, o);
    if (i === 2 || i === 6) { v("pluck", c[2] + 12, t, e * 0.6, 0.05, o); v("pluck", c[3] + 12, t, e * 0.6, 0.04, o); }
    const nt = lee(b * 8 + i); if (nt) v("bell", nt[0] + 0.25 * Math.sin(n), t + (i % 2 ? e * 0.08 : 0), e, 0.05, o); } },

  // ---- enemies: ominous, never frightening. All from the Grey motif ----
  // Lord Umbrax: the great Grey, deepest and coldest. The Grey motif slow and very low, a hollow tritone pad, a cold
  // high bell, and far off the head of Lee's theme in minor, because he was a boy who loved his mum once.
  // (His fights play gl-boss, the same motif at full strength.)
  "gl-umbrax": { bpm: 52, vol: 0.6, play(n, t, o, e) { const i = n % 8;
    if (n % 32 === 0) { v("pad", 31, t, e * 32, 0.45, o); v("pad", 37, t, e * 32, 0.2, o); }
    if (i === 0 || i === 1) v("drum", 0, t, e, i === 0 ? 0.24 : 0.12, o);
    const g = grey(n % 16); if (g) v("flute", g[0] - 12, t, g[1] * e * 0.95, 0.13, o);
    if (n % 32 === 12) v("bell", 92, t, e, 0.02, o);
    if (n % 64 >= 40 && n % 64 < 48) { const nt = lee(n % 8); if (nt) v("bell", minor(nt[0]), t, e, 0.03, o); } } },
  // Commander Skarra: a marching menace. Snare on every step, a heavy left-right bass, and the Grey motif clipped
  // short and in step like an order being barked.
  "gl-skarra": { bpm: 100, vol: 0.71, play(n, t, o, e) { const i = n % 8, b = bar(n, 4);
    v("tick", 0, t, e, i % 2 ? 0.03 : 0.055, o); if (i === 0 || i === 4) v("drum", 0, t, e, i === 0 ? 0.42 : 0.3, o);
    if (i % 4 === 0) v("bass", (i === 0 ? 38 : 45) - 12 + (b === 3 ? 1 : 0), t, e * 1.5, 0.26, o);
    if (n % 32 === 0) v("pad", 50, t, e * 32, 0.22, o);
    const g = grey(n % 16); if (g && b % 2 === 1) v("flute", g[0], t, e * 0.6, 0.12, o);
    if (b % 2 === 0 && i === 6) v("metal", 62, t, e, 0.04, o); } },
  // The Grey Armada: its army in the field. War drums thundering under the Grey motif on low brass-like pads.
  "gl-armada": { bpm: 104, vol: 0.6, play(n, t, o, e) { const i = n % 8, b = bar(n, 8);
    if (i === 0 || i === 2 || i === 4 || i === 5 || i === 6) v("drum", 0, t, e, i === 0 ? 0.55 : i === 4 ? 0.42 : 0.22, o);
    if (i === 4) v("metal", 50, t, e, 0.04, o);
    const g = grey(n % 16); if (g) { v("pad", g[0] - 12, t, g[1] * e, 0.32, o); v("bass", g[0] - 24, t, g[1] * e * 0.9, 0.24, o); }
    if (b >= 6 && i % 2 === 0) v("pluck", 62 + (i === 4 ? 1 : 0), t, e * 0.5, 0.06, o); } },
  // The Spire's warden: the last battle. The Grey motif in octaves with metal, and Lee's theme in major breaking
  // through on top as every land fights together.
  "gl-warden": { bpm: 96, vol: 0.5, play(n, t, o, e) { const i = n % 8, b = bar(n, 8);
    if (i === 0 || i === 3 || i === 6) v("drum", 0, t, e, i === 0 ? 0.55 : 0.34, o);
    if (n % 32 === 0) { v("pad", 38, t, e * 32, 0.36, o); v("pad", 45, t, e * 32, 0.22, o); }
    const g = grey(n % 16); if (g) v("bass", g[0] - 24, t, g[1] * e * 0.9, 0.3, o);
    if (i === 2) v("metal", 74, t, e, 0.04, o);
    if (b >= 4) { const nt = lee((b - 4) * 8 + i); if (nt) { v("flute", nt[0] - 5, t, nt[1] * e * 0.9, 0.12, o); v("bell", nt[0] + 7, t, e, 0.03, o); } }
    else if (g) v("flute", g[0], t, g[1] * e * 0.9, 0.09, o); } },
  // Grey scouts and Gloam guards: small and skulking. Tiptoe plucks on the Grey motif, quiet ticks, one soft thump.
  "gl-scouts": { bpm: 116, vol: 1.3, play(n, t, o, e) { const i = n % 8;
    if (i % 2 === 0) v("tick", 0, t, e, 0.03, o); if (i === 0) v("drum", 0, t, e, 0.2, o);
    const g = grey(n % 16); if (g) v("pluck", g[0] + 12, t, e * 0.4, 0.07, o);
    if (n % 16 === 10) v("pluck", 50, t, e * 0.4, 0.06, o);
    if (n % 32 === 0) v("pad", 38, t, e * 32, 0.2, o); } },
  // Bandits and wild critters: a cheeky scrap, not scary. The Grey motif's shape in a bright minor, bouncing.
  "gl-bandits": { bpm: 132, vol: 0.79, play(n, t, o, e) { const i = n % 8, b = bar(n, 4);
    if (i === 0 || i === 4) v("drum", 0, t, e, i === 0 ? 0.34 : 0.22, o); if (i % 2 === 1) v("tick", 0, t, e, 0.03, o);
    v("bass", [45, 45, 43, 40][b] - 12 + (i % 2 ? 12 : 0), t, e * 0.6, i % 2 ? 0.1 : 0.2, o);
    const g = grey((n + 8) % 16); if (g) v("pluck", g[0] + 14, t, e * 0.6, 0.07, o);
    if (b === 3 && i === 6) v("bell", 81, t, e, 0.04, o); } },
};
// Interiors borrow their land's theme softly: the same track, quieter.
for (const id of ["gl-puddlebrook", "gl-cloudspire", "gl-lighthouse", "gl-greyford", "gl-greyford-grey", "gl-clanghammer", "gl-tidewhistle", "gl-emberglen", "gl-sunmarch", "gl-frostmoor", "gl-gloam"]) GL[id + "-soft"] = { ...GL[id], vol: GL[id].vol * 0.55 };

// ---- the rest of the journey: roads, hidden realms, fairs, practice and the adventure places. All from Lee's theme ----
// Lee's theme as a waltz: eight bars of six eighths, the same climb, skip back and "Bap ba-NAP!".
const WALTZ_AT = atOf([[67, 1], [71, 1], [74, 4], [76, 2], [74, 2], [71, 2], [72, 2], [74, 2], [76, 2], [74, 2], [79, 1], [0, 1], [79, 2],
  [76, 2], [74, 2], [72, 2], [71, 2], [69, 2], [67, 2], [69, 2], [71, 1], [72, 1], [74, 2], [71, 3], [67, 3]]);
const waltz = (p: number): [number, number] | undefined => WALTZ_AT[p % 48];
const W_CH = [G_CH[0], G_CH[0], G_CH[1], G_CH[0], G_CH[1], G_CH[0], G_CH[2], G_CH[0]], A_MIN = [45, 52, 57, 60];
const MORE: Record<string, Track> = {
  // the road: walking somewhere new. Two steady feet in the bass, a strummed offbeat, and the theme whistled high.
  "gl-road": { bpm: 92, vol: 0.65, play(n, t, o, e) { const b = bar(n, 8), i = n % 8, c = G_CH[b];
    if (i % 4 === 0) { v("bass", (i === 0 ? c[0] : c[1]) - 12, t, e * 1.6, 0.2, o); v("step", 700, t, e, 0.4, o); }
    if (i === 2 || i === 6) { v("pluck", c[2] + 12, t, e, 0.05, o); v("pluck", c[3] + 12, t + 0.02, e, 0.05, o); }
    if (i === 3 || i === 7) v("pluck", c[1] + 12, t, e, 0.035, o);
    if (n % 128 === 0) v("wind", 0, t, e * 32, 0.03, o);
    if (b >= 4) { const nt = lee((b - 4) * 8 + i); if (nt) v("flute", nt[0] + 12, t, nt[1] * e * 0.7, 0.06, o); } } },
  // hidden realms: Skyreef, the Sunken Library, Underroot. A slow music box: the theme as a waltz on far bells.
  "gl-hidden": { bpm: 82, vol: 0.75, play(n, t, o, e) { const b = Math.floor(n / 6) % 16, i = n % 6, c = W_CH[b % 8];
    if (i === 0) { v("pad", c[0] + 12, t, e * 6, 0.22, o); v("bass", c[0] - 12, t, e * 5, 0.12, o); }
    v("pluck", c[[0, 2, 3, 2, 3, 2][i]] + 24, t, e, i === 0 ? 0.05 : 0.03, o);
    const nt = waltz(n); if (nt && b < 8) v("bell", nt[0] + 12, t, e, 0.05, o);
    if (nt && b >= 12) v("flute", nt[0], t, nt[1] * e * 0.95, 0.08, o); } },
  // the camp under the Spire, the night before: a fire, a low guitar picking out the theme, a held breath.
  "gl-camp": { bpm: 66, vol: 0.62, play(n, t, o, e) { const b = bar(n, 8), i = n % 8, c = [G_CH[4], G_CH[1], A_MIN, G_CH[0]][b % 4];
    if (i === 0) { v("pad", c[0], t, e * 8, 0.24, o); v("pad", c[2], t, e * 8, 0.18, o); v("bass", c[0] - 12, t, e * 6, 0.16, o); }
    if (n % 16 === 0) v("crackle", 0, t, e * 14, 0.03, o);
    if (i === 0 || i === 1) v("drum", 0, t, e, i === 0 ? 0.12 : 0.06, o);
    const nt = lee(b * 8 + i); if (nt) v("pluck", nt[0] - 12, t, e * 2, 0.09, o);
    if (nt && b >= 4) v("flute", nt[0], t, nt[1] * e * 0.95, 0.05, o); } },
  // games, races and fairs: a barrel organ. Oom-pah-pah, and the theme spinning round as a quick waltz.
  "gl-fair": { bpm: 158, vol: 0.55, play(n, t, o, e) { const b = Math.floor(n / 6) % 16, i = n % 6, c = W_CH[b % 8];
    if (i === 0) { v("bass", c[b % 2 ? 1 : 0] - 12, t, e * 1.6, 0.26, o); v("drum", 0, t, e, 0.14, o); }
    if (i === 2 || i === 4) { v("pluck", c[2] + 12, t, e * 0.6, 0.06, o); v("pluck", c[3] + 12, t, e * 0.6, 0.05, o); v("tick", 0, t, e, 0.03, o); }
    const nt = waltz(n); if (nt) { v("flute", nt[0], t, nt[1] * e * 0.8, 0.1, o); if (b >= 8) v("bell", nt[0] + 12, t, e, 0.035, o); } } },
  // a duel: two people circling. The Grey has two bars, Lee answers with two of his own, over a stalking bass.
  "gl-duel": { bpm: 104, vol: 0.7, play(n, t, o, e) { const b = bar(n, 8), i = n % 8;
    if (i === 0 || i === 3) v("bass", (b % 4 === 3 ? 38 : 43) - 12, t, e * 2, 0.24, o);
    if (i === 0) v("drum", 0, t, e, 0.38, o); if (i === 5) v("drum", 0, t, e, 0.18, o);
    if (i % 2 === 0) v("tick", 0, t, e, 0.03, o); if (b % 4 === 3 && i === 6) v("metal", 62, t, e, 0.03, o);
    if (n % 32 === 0) v("pad", 43, t, e * 32, 0.24, o);
    if (b % 4 < 2) { const g = grey(n % 16); if (g) v("pluck", g[0] + 12, t, e * 1.5, 0.09, o); }
    else { const nt = lee((b < 4 ? b - 2 : b - 4) * 8 + i); if (nt) v("flute", minor(nt[0]), t, nt[1] * e * 0.7, 0.11, o); } } },
  // practice: pillow fights, sparring, the scarecrow drill. A small eager march that keeps having another go at the theme.
  "gl-drill": { bpm: 116, vol: 0.74, play(n, t, o, e) { const b = bar(n, 8), i = n % 8, c = G_CH[b];
    if (i === 0 || i === 3 || i === 4) v("drum", 0, t, e, i === 0 ? 0.3 : 0.18, o); v("tick", 0, t, e, i % 2 ? 0.04 : 0.02, o);
    if (i % 2 === 0) v("bass", c[i % 4 ? 1 : 0] - 12, t, e * 0.8, 0.2, o);
    if (i === 2 || i === 6) v("pluck", c[3] + 12, t, e * 0.5, 0.05, o);
    const nt = b < 3 ? (i < 6 ? lee(i) : undefined) : lee(b * 8 + i); if (nt) v(b < 4 ? "pluck" : "flute", nt[0], t, nt[1] * e * 0.7, b < 4 ? 0.08 : 0.1, o); } },
  // Kade alone, when his smile has gone: his bells slow and low, only the falling half of the tune.
  "gl-kade-low": { bpm: 54, vol: 0.58, play(n, t, o, e) { const b = bar(n, 4), i = n % 8, c = [G_CH[4], G_CH[1], A_MIN, G_CH[4]][b];
    if (i === 0) { v("pad", c[0] + 12, t, e * 8, 0.22, o); v("pad", c[2], t, e * 8, 0.18, o); v("bass", c[0] - 12, t, e * 6, 0.12, o); }
    if (b % 2 === 0) { const nt = lee(16 + i); if (nt) v("bell", nt[0], t, e, 0.055, o); }
    else if (i === 2 || i === 4) v("pluck", c[i / 2] + 12, t, e, 0.04, o); } },

  // ---- the adventure places: bright and funny, each its own size and shape ----
  // the Gurgles (sea caves): glug, glug. A bass that swallows, bubbles rising in pairs, the theme plonked out low.
  "gl-gurgle": { bpm: 104, vol: 0.62, play(n, t, o, e) { const b = bar(n, 8), i = n % 8, c = G_CH[b];
    if (i === 0) { v("bass", c[0] - 12, t, e * 0.7, 0.24, o); v("bass", c[1] - 12, t + e * 0.7, e * 0.9, 0.18, o); }
    if (i === 4) v("bass", c[0], t, e * 0.8, 0.16, o);
    if (i === 2 || i === 6) { v("pluck", c[2] + 12, t, e * 0.4, 0.06, o); v("pluck", c[3] + 12, t + e * 0.5, e * 0.4, 0.06, o); v("pluck", c[2] + 24, t + e, e * 0.4, 0.045, o); }
    if (b % 2 === 1 && i === 5) v("bell", [91, 86, 83, 86][(b - 1) / 2], t, e, 0.03, o);
    if (b >= 4) { const nt = lee((b - 4) * 8 + i); if (nt) { v("pluck", nt[0] - 12, t, e, 0.11, o); v("flute", nt[0], t, e * 0.4, 0.05, o); } } } },
  // the Humdrums (the hollow mountain): it hums. One long breathing low note, the theme hummed, and its echo coming back.
  "gl-humdrum": { bpm: 76, vol: 0.57, play(n, t, o, e) { const b = bar(n, 8), i = n % 8, c = G_CH[[0, 0, 1, 1, 1, 1, 0, 0][b]];
    if (i === 0) { v("flute", c[0], t, e * 7, 0.12, o); v("flute", c[1], t + e, e * 6, 0.07, o); v("pad", c[0], t, e * 8, 0.14, o); }
    if (i === 4) v("drum", 0, t, e, 0.12, o);
    const nt = lee((b >> 1) * 8 + i); if (nt) { if (b % 2 === 0) { v("flute", nt[0] - 12, t, nt[1] * e * 0.95, 0.13, o); v("pluck", nt[0], t, e, 0.04, o); } else v("flute", nt[0], t, nt[1] * e * 0.8, 0.04, o); } } },
  // the Muddlewood (the whispering forest): it moves the paths about, and the theme's bars with them.
  "gl-muddle": { bpm: 88, vol: 0.66, play(n, t, o, e) { const b = bar(n, 8), i = n % 8, w = [2, 0, 3, 1, 0, 1, 2, 3][b], c = G_CH[w];
    if (i % 3 === 0) v("pluck", c[1 + i / 3] + 12, t, e * 0.8, 0.06, o);
    if (i === 0) { v("bass", c[0] - 12, t, e * 5, 0.17, o); v("pad", c[1], t, e * 8, 0.13, o); }
    if (n % 32 === 8) v("hiss", 0, t, e * 5, 0.012, o); if (i === 7) v("tick", 0, t, e, 0.03, o);
    if (n % 64 === 60) v("flute", 79, t, e * 1.4, 0.05, o); if (n % 64 === 62) v("flute", 76, t, e * 1.6, 0.05, o);
    const nt = lee(w * 8 + i); if (nt && n % 128 >= 32) v("flute", nt[0], t, nt[1] * e * 0.6, 0.11, o); } },
  // an adventure's guardian: enormous, grumpy, not wicked. The theme stomped out by something with very big feet.
  "gl-guardian": { bpm: 92, vol: 0.4, play(n, t, o, e) { const b = bar(n, 8), i = n % 8;
    if (i % 4 === 0) v("drum", 0, t, e, i === 0 ? 0.5 : 0.34, o); if (i % 2 === 1) v("tick", 0, t, e, 0.035, o); if (i === 6) v("metal", 55, t, e, 0.03, o);
    const nt = lee(b * 8 + i); if (nt) { v("bass", minor(nt[0]) - 24, t, nt[1] * e * 0.8, 0.3, o); v("pluck", minor(nt[0]) - 12, t, e, 0.09, o); }
    if (n % 32 === 0) v("pad", 43, t, e * 32, 0.26, o);
    if (nt && b >= 4) v("flute", minor(nt[0]) + (b === 5 && i >= 5 ? 12 : 0), t, nt[1] * e * 0.6, 0.1, o); } },
};
for (const [name, tr] of Object.entries(MORE)) GL[name] ??= tr; // a place that brings a theme of its own by the same name keeps it

/** Each God Lee map's own music: a land's theme outside, the same theme softly indoors (Greyford's turns from grey to
 *  colour once its needle is broken). Maps not listed keep their own music. */
const PLACES: Record<string, string[]> = {
  "gl-puddlebrook": ["gl-puddlebrook", "gl-harbour", "gl-brookside"], "gl-puddlebrook-soft": ["gl-in-bakery", "gl-in-mayor", "gl-in-gully", "gl-in-pottle", "gl-in-salt", "gl-in-netloft", "gl-in-fishmarket", "gl-in-mill"],
  "gl-cloudspire": ["gl-cloudspire", "gl-terraces", "gl-kitemeadow", "gl-arena"], "gl-cloudspire-soft": ["gl-in-weaver", "gl-in-monk", "gl-in-teafactory", "gl-in-herder", "gl-teashop"],
  "gl-lighthouse": ["gl-lighthouse", "gl-hq-cove"], "gl-lighthouse-soft": ["gl-lamproom", "gl-in-hq-cottage", "gl-in-hq-workshop", "gl-in-hq-kennel", "gl-in-hq-hall", "gl-in-hq-garden", "gl-in-hq-cellar"],
  "gl-greyford": ["gl-greyvillage", "gl-orchard"], "gl-greyford-soft": ["gl-in-grey1", "gl-in-grey2", "gl-in-grey3", "gl-in-grey4", "gl-in-ciderbarn"],
  "gl-clanghammer": ["gl-clanghammer", "gl-lowerworks"], "gl-clanghammer-soft": ["gl-in-foundry", "gl-in-workshop"],
  "gl-tidewhistle": ["gl-tidewhistle", "gl-mangroves"], "gl-tidewhistle-soft": ["gl-bellhall", "gl-in-stilt1", "gl-in-stilt2", "gl-in-netmaker", "gl-in-reefhut"],
  "gl-emberglen": ["gl-emberglen", "gl-blacksand"], "gl-emberglen-soft": ["gl-springcave", "gl-in-turf1", "gl-in-turf2", "gl-in-turf3", "gl-in-hotbread"],
  "gl-sunmarch": ["gl-sunmarch", "gl-garden", "gl-sm-dunes"], "gl-sunmarch-soft": ["gl-qanat", "gl-in-windtower", "gl-in-bluedoor", "gl-in-brass", "gl-in-seedhouse"],
  "gl-frostmoor": ["gl-frostmoor", "gl-icegorge"], "gl-frostmoor-soft": ["gl-frozenlake", "gl-in-ropehut", "gl-in-birdhut"],
  "gl-gloam": ["gl-gloam", "gl-keep", "gl-spiretop", "gl-greywall"], "gl-gloam-soft": ["gl-doors"],
  "gl-ami": ["gl-ship"], "gl-grans": ["gl-in-grans"], "gl-family": ["gl-in-home"],
  "gl-home": ["gl-shed"], "gl-road": ["gl-cliffpath", "gl-eastroad", "gl-ferry", "gl-skytrail"], "gl-camp": ["gl-spirecamp"], "gl-mystery": ["gl-quarry"],
  "gl-hidden": ["gl-skyreef", "gl-sunken", "gl-underroot"],
  // adventure places whose own file asks for a borrowed tune (a place that brings its own theme needs no row here)
  "gl-gurgle": ["gl-gg-gullet", "gl-gg-lake", "gl-gg-clock", "gl-gg-grotto", "gl-gg-store"],
  "gl-humdrum": ["gl-hd-step", "gl-hd-green", "gl-hd-hollow", "gl-hd-echo", "gl-hd-pipes", "gl-hd-wool"],
  "gl-muddle": ["gl-mw-gate", "gl-mw-signs", "gl-mw-glade", "gl-mw-dell", "gl-mw-ropes", "gl-mw-oak"],
};
const PLACE_OF: Record<string, string> = {};
for (const [track, maps] of Object.entries(PLACES)) for (const m of maps) PLACE_OF[m] = track;
/** A city's or town's districts play their land's theme, its rooms the soft one (data/godlee/cities/*.json). */
function cityTheme(map: string): string | undefined {
  const a = ADVENTURES.find((p) => p.maps.includes(map) || p.rooms.includes(map)); if (a) return a.tunes?.[map] ?? a.music;
  const c = CITIES.find((c) => c.maps.includes(map) || c.rooms.includes(map));
  return c && (c.rooms.includes(map) ? `gl-${c.land}-soft` : `gl-${c.land}`);
}
/** The place theme for a God Lee map, or undefined. */
export function placeTheme(map: string, flags?: Record<string, unknown>): string | undefined {
  const p = PLACE_OF[map] ?? cityTheme(map);
  return p?.startsWith("gl-greyford") && !flags?.glNeedle ? p.replace("gl-greyford", "gl-greyford-grey") : p;
}
/** Stage moods that are a feeling (these beat a land's theme); everyday place music (town, road...) does not. */
const FEELINGS = new Set(["tender", "dread", "tension", "hope", "grief", "fire", "lull", "wonder", "funny", "heroic", "triumph", "sad", "menace", "mystery",
  "lee", "charlee", "jude", "nan", "ami", "kade", "kadesad", "family", "grans", "umbrax", "skarra", "armada", "warden", "scouts", "bandits"]);

/** God Lee fights led by an enemy with a theme: battle or army battle id -> track. */
const FOES: Record<string, string[]> = {
  "gl-boss": ["gl-umbrax", "gl-umbrax-k"],
  "gl-skarra": ["gl-skarra", "gl-skarra-chase", "gl-skarra9"],
  "gl-armada": ["gl-armada", "gl-lhraid", "gl-flood", "gl-greyford", "gl-bell", "gl-vent", "gl-qanat", "gl-gorge", "gl-wall", "gl-wallc", "gl-headland", "gl-pass", "gl-lavafield", "gl-defend", "gl-assault"],
  "gl-warden": ["gl-spire", "gl-greybridge"],
  "gl-scouts": ["gl-scouts", "gl-road8", "gl-road8c", "gl-cages", "gl-cages-k"],
  "gl-bandits": ["gl-gulls", "gl-crabs", "gl-thornpups", "gl-steamwings", "gl-dunebeetles", "gl-raiders"],
  "gl-guardian": ["gl-adv-gurgle-clonk", "gl-adv-glitterway-grumble", "gl-adv-hurtle-weighmaster", "gl-adv-humdrum-thrum", "gl-adv-kettle-grumblecrust", "gl-adv-muddlewood-bramblebeard", "gl-adv-countess-captain", "gl-adv-morning-simurgh"],
  "gl-drill": ["gl-drill", "gl-spar", "gl-spar3", "gl-spar6", "gl-tut-pillow", "gl-tut-sock", "gl-tut-gear"],
};
const FOE_OF: Record<string, string> = {};
for (const [track, ids] of Object.entries(FOES)) for (const id of ids) FOE_OF[id] = track;
/** The enemy's theme for a God Lee fight (wild critters, favour fights and adventure critters are bandit scraps), or
 *  undefined. An adventure fight's "-late" twin is the same fight. */
export function foeTheme(battle: string): string | undefined {
  return FOE_OF[battle.replace(/-late$/, "")] ?? (/^gl-(wild|quest|adv)-/.test(battle) ? "gl-bandits" : undefined);
}

/** Mood names a God Lee script can ask for that only exist in its score. */
const GL_MOODS: Record<string, string> = { wonder: "gl-wonder", funny: "gl-funny", heroic: "gl-heroic", triumph: "gl-triumph", sad: "gl-sad", menace: "gl-menace", mystery: "gl-mystery",
  // people's themes, for their big moments
  lee: "gl-heroic", charlee: "gl-charlee", jude: "gl-jude", nan: "gl-nan", ami: "gl-ami", kade: "gl-kade", kadesad: "gl-kade-low", family: "gl-family", grans: "gl-grans",
  // enemies' themes, when they appear
  umbrax: "gl-umbrax", skarra: "gl-skarra", armada: "gl-armada", warden: "gl-warden", scouts: "gl-scouts", bandits: "gl-bandits" };
/** In God Lee, the Lull's moods and fights play the God Lee score instead and so does its everyday music. */
const GL_SWAP: Record<string, string> = { tender: "gl-tender", dread: "gl-menace", tension: "gl-tension", hope: "gl-heroic", grief: "gl-sad", home: "gl-home", lull: "gl-lullaby", battle: "gl-battle", skirmish: "gl-battle", boss: "gl-boss", war: "gl-armada",
  road: "gl-road", town: "gl-fair", camp: "gl-camp", caves: "gl-mystery", night: "gl-lullaby", dusk: "gl-lullaby", duel: "gl-duel", drill: "gl-drill" };
/** The track that really plays for a name (a God Lee mood, or a Lull one swapped in the God Lee build). */
export function resolveTrack(name: string, godlee = GODLEE): string { return GL_MOODS[name] ?? (godlee ? GL_SWAP[name] : undefined) ?? name; }

/** Each track plays one eighth-note step: n is the step count, t its time, o the output, e an eighth's length. */
export const TRACKS: Record<string, Track> = {
  larkfold: { bpm: 84, vol: 0.5, play(n, t, o, e) { const b = bar(n, 16), i = n % 8, c = CH[b % 8];
    const arp = [0, 1, 2, 3, 2, 1, 2, 3][i]; v("pluck", c[arp] + (arp >= 2 ? 12 : 0), t, e, 0.13, o);
    if (i === 0) v("bass", c[0] - 12, t, e * 4, 0.28, o); if (i === 4) v("bass", c[1] - 12, t, e * 3, 0.18, o);
    if (i % 2 === 1) v("tick", 0, t, e, 0.025, o);
    if (b >= 8) { const nt = FOAL_AT[(b - 8) * 8 + i]; if (nt) v("flute", nt[0], t, nt[1] * e * 0.95, 0.16, o); } } },
  dusk: { bpm: 64, vol: 0.5, play(n, t, o, e) { const b = bar(n, 8), i = n % 8, c = CH[b];
    if (i === 0) { v("pad", c[0], t, e * 8, 0.5, o); v("pad", c[3], t, e * 8, 0.35, o); v("bass", c[0] - 12, t, e * 7, 0.2, o); }
    const nt = FOAL_AT[b * 8 + i]; if (nt && n % 128 < 64) v("bell", nt[0], t, e, 0.09, o);
    if (n % 128 >= 64 && (i === 0 || i === 3 || i === 6)) v("pluck", c[i / 3 + 1] + 12, t, e, 0.08, o); } },
  home: { bpm: 60, vol: 0.8, play(n, t, o, e) { const b = bar(n, 8), i = n % 8, c = CH[b];
    const nt = FOAL_AT[b * 8 + i]; if (nt) v("bell", nt[0] + 12, t, e, 0.07, o);
    if (i === 0) v("pad", c[0] + 12, t, e * 8, 0.3, o); } },
  caves: { bpm: 52, vol: 0.5, play(n, t, o, e) { const i = n % 8;
    if (n % 32 === 0) { v("pad", 38, t, e * 32, 0.6, o); v("pad", 45, t, e * 32, 0.4, o); }
    if (i === 0) v("bass", 38, t, e * 2, 0.16, o);
    if (rand() < 0.14) v("bell", [74, 76, 81, 84, 86][Math.floor(rand() * 5)], t, e, 0.05, o); } },
  sombre: { bpm: 56, vol: 0.5, play(n, t, o, e) { const b = bar(n, 4), i = n % 8, c = SOMBRE[b];
    if (i === 0) { v("pad", c[0], t, e * 8, 0.45, o); v("pad", c[2], t, e * 8, 0.3, o); v("pad", c[3], t, e * 8, 0.25, o); v("bass", c[0] - 12, t, e * 8, 0.22, o); }
    if (i === 2 || i === 5) v("pluck", c[3] + (i === 5 ? 12 : 0), t, e, 0.06, o); } },
  night: { bpm: 66, vol: 0.55, play(n, t, o, e) { const i = n % 8, b = bar(n, 8);
    if (n % 64 === 0) { v("pad", 38, t, e * 64, 0.55, o); v("wind", 0, t, e * 32, 0.05, o); }
    if (i === 0) v("drum", 0, t, e, 0.35, o); if (i === 1) v("drum", 0, t, e, 0.2, o);
    if (n % 64 === 32) v("pad", 39, t, e * 16, 0.25, o);
    if (b === 3) { const nt = FOAL_AT[i]; if (nt) v("flute", nt[0] - 12, t, nt[1] * e * 0.9, 0.1, o); }
    if (b === 7 && i === 4) v("bell", 81, t, e, 0.03, o); } },
  battle: { bpm: 138, vol: 0.55, play(n, t, o, e) { const i = n % 8, b = bar(n, 4), roots = [38, 38, 34, 36];
    if (i === 0 || i === 3 || i === 6) v("drum", 0, t, e, i === 0 ? 0.55 : 0.35, o);
    if (i === 4) v("drum", 0, t, e, 0.25, o);
    v("tick", 0, t, e, i % 2 ? 0.03 : 0.05, o);
    v("bass", roots[b] + [0, 0, 12, 0, 3, 0, 7, 5][i], t, e * 0.9, 0.28, o);
    if (i === 0 || i === 3 || i === 6) { const c = [CH[0], CH[0], CH[5], CH[6]][b]; v("pluck", c[2] + 12, t, e, 0.1, o); v("pluck", c[3] + 12, t, e, 0.08, o); }
    if (b === 3 && i === 0) v("flute", 74, t, e * 2, 0.1, o); if (b === 3 && i === 2) v("flute", 69, t, e * 2, 0.1, o); if (b === 3 && i === 4) v("flute", 77, t, e * 4, 0.1, o); } },
  // ---- fights: a light one for chance meetings, a hard one for bosses, a duel and a war march ----
  skirmish: { bpm: 126, vol: 0.5, play(n, t, o, e) { const i = n % 8, b = bar(n, 4), c = CH[[0, 2, 0, 6][b]];
    if (i === 0 || i === 4) v("drum", 0, t, e, i === 0 ? 0.4 : 0.25, o);
    if (i % 2 === 1) v("tick", 0, t, e, 0.035, o);
    v("bass", c[0] - 12 + [0, 0, 7, 0, 0, 12, 7, 0][i], t, e * 0.8, 0.2, o);
    v("pluck", c[[2, 3, 2, 1, 2, 3, 1, 3][i]] + 12, t, e, 0.07, o); } },
  boss: { bpm: 112, vol: 0.6, play(n, t, o, e) { const i = n % 8, b = bar(n, 8), roots = [38, 38, 41, 36, 38, 34, 33, 36];
    if (n % 32 === 0) { v("pad", roots[b], t, e * 32, 0.4, o); v("pad", roots[b] + 3, t, e * 32, 0.25, o); }
    if (i === 0 || i === 2 || i === 3 || i === 6) v("drum", 0, t, e, i === 0 ? 0.6 : 0.38, o);
    v("bass", roots[b] - 12 + [0, 0, 0, 1, 0, 0, 3, 1][i], t, e * 0.85, 0.32, o);
    if (i === 4) v("metal", roots[b] + 24, t, e * 2, 0.05, o);
    if (b >= 4 && i % 4 === 0) { const nt = FOAL_AT[((b - 4) * 8 + i) % 64]; if (nt) v("flute", nt[0] - 1, t, e * 3, 0.1, o); } } },
  duel: { bpm: 96, vol: 0.55, play(n, t, o, e) { const i = n % 8, b = bar(n, 4);
    if (n % 32 === 0) v("pad", 38, t, e * 32, 0.35, o);
    if (i === 0) v("drum", 0, t, e, 0.5, o); if (i === 5) v("drum", 0, t, e, 0.22, o);
    if (i === 0 || i === 3) v("bass", [38, 38, 36, 34][b] - 12, t, e * 2.5, 0.28, o);
    if (i === 2 || i === 6) v("metal", 74 + (b % 2 ? 1 : 0), t, e, 0.04, o);
    if (b === 3 && i === 0) v("flute", 69, t, e * 6, 0.09, o); } },
  war: { bpm: 104, vol: 0.6, play(n, t, o, e) { const i = n % 8, b = bar(n, 8), c = [CH[0], CH[0], CH[5], CH[6], CH[0], CH[2], CH[5], CH[6]][b];
    if (i === 0 || i === 2 || i === 4 || i === 5 || i === 6) v("drum", 0, t, e, i === 0 ? 0.55 : i === 4 ? 0.45 : 0.22, o);
    if (i === 0) { v("bass", c[0] - 12, t, e * 4, 0.3, o); v("pad", c[0], t, e * 8, 0.3, o); v("pad", c[2], t, e * 8, 0.22, o); }
    if (b >= 4) { const nt = FOAL_AT[(b - 4) * 8 + i]; if (nt) v("flute", nt[0], t, nt[1] * e * 0.9, 0.12, o); }
    else if (i === 4) v("bell", c[3] + 12, t, e * 2, 0.05, o); } },
  ash: { bpm: 50, vol: 0.55, play(n, t, o, e) { const b = bar(n, 8), i = n % 8;
    if (n % 64 === 0) { v("pad", 38, t, e * 64, 0.55, o); v("pad", 45, t, e * 64, 0.35, o); }
    if (i === 0) v("crackle", 0, t, e * 8, 0.06, o);
    const nt = FOAL_AT[b * 8 + i]; if (nt && (b % 2 === 0 || i < 4)) v("flute", nt[0] - 12, t, nt[1] * e, 0.14, o); } },
  vantry: { bpm: 72, vol: 0.5, play(n, t, o, e) { const i = n % 8;
    if (n % 32 === 0) { v("pad", 38, t, e * 32, 0.5, o); v("pad", 39, t, e * 32, 0.2, o); }
    if (i === 0) v("metal", 62, t, e, 0.08, o); if (i === 5) v("metal", 57, t, e, 0.05, o);
    if (i % 2 === 0) v("bass", 26, t, e, 0.18, o);
    if (n % 64 === 40) v("bell", 63, t, e, 0.04, o); } },
  hatchery: { bpm: 126, vol: 0.55, play(n, t, o, e) { const i = n % 8;
    if (n % 16 === 0) v("hiss", 0, t, e * 16, 0.08, o);
    if (i % 2 === 0) v("bell", n % 4 === 0 ? 88 : 87, t, e, 0.05, o);
    if (i === 0 || i === 4) v("drum", 0, t, e, 0.4, o);
    v("bass", [38, 38, 39, 38][bar(n, 4)], t, e * 0.8, 0.2, o); } },
  lull: { bpm: 48, vol: 0.7, play(n, t, o, e) { const b = bar(n, 8), i = n % 8, c = CH[b];
    if (i === 0) { v("pad", c[0], t, e * 8, 0.35, o); v("pad", c[2] - 0.4, t, e * 8, 0.25, o); }
    const nt = FOAL_AT[b * 8 + i]; if (nt && rand() < 0.8) v("bell", nt[0] + (rand() - 0.5) * 0.5, t, e, 0.05, o); } },
  // ---- new for the open world ----
  world: { bpm: 92, vol: 0.5, play(n, t, o, e) { const b = bar(n, 16), i = n % 8, c = CH[b % 8];
    if (i === 0) { v("pad", c[0] + 12, t, e * 8, 0.25, o); v("bass", c[0] - 12, t, e * 3, 0.25, o); }
    if (i === 3 || i === 6) v("bass", c[1] - 12, t, e * 2, 0.15, o);
    if (i % 2 === 0) v("pluck", c[(i / 2) % 4] + 12, t, e, 0.07, o);
    if (i === 4) v("drum", 0, t, e, 0.12, o);
    if (b >= 8 && b % 2 === 0) { const nt = FOAL_AT[((b - 8) / 2) * 8 + i]; if (nt) v("flute", nt[0] - 12, t, nt[1] * e * 0.95, 0.12, o); } } },
  road: { bpm: 78, vol: 0.5, play(n, t, o, e) { const b = bar(n, 8), i = n % 8, c = CH[(b + 2) % 8];
    v("pluck", c[[0, 2, 1, 3, 2, 1, 3, 2][i]] + 12, t, e, 0.09, o);
    if (i === 0) v("bass", c[0] - 12, t, e * 6, 0.24, o);
    if (n % 64 === 0) v("wind", 0, t, e * 32, 0.04, o);
    if (b >= 4) { const nt = FOAL_AT[(b - 4) * 8 + i]; if (nt && rand() < 0.7) v("bell", nt[0], t, e, 0.05, o); } } },
  camp: { bpm: 96, vol: 0.5, play(n, t, o, e) { const b = bar(n, 8), i = n % 8, c = CH[b];
    if (i === 0 || i === 5) v("drum", 0, t, e, i === 0 ? 0.3 : 0.18, o);
    if (i % 2 === 1) v("tick", 0, t, e, 0.03, o);
    v("bass", c[0] - 12 + (i === 6 ? 7 : 0), t, e * 0.8, i % 2 ? 0.1 : 0.2, o);
    if (i === 0) v("pad", c[1], t, e * 8, 0.3, o);
    const nt = FOAL_AT[b * 8 + i]; if (nt && n % 128 >= 64) v("flute", nt[0] - 12, t, nt[1] * e * 0.9, 0.11, o); } },
  town: { bpm: 100, vol: 0.5, play(n, t, o, e) { const b = bar(n, 8), i = n % 8, c = CH[b];
    v("pluck", c[[0, 2, 3, 2, 1, 2, 3, 2][i]] + (i % 4 === 2 ? 24 : 12), t, e, 0.09, o);
    if (i === 0 || i === 4) v("bass", c[0] - 12, t, e * 2, 0.22, o);
    if (i === 2 || i === 6) v("tick", 0, t, e, 0.04, o);
    if (n % 128 >= 64) { const nt = FOAL_AT[b * 8 + i]; if (nt) v("bell", nt[0] + 12, t, e, 0.05, o); } } },
  /** Training in the yard: driving, purposeful, a little cocky. Steady drums under a bright pluck riff; the foal
   *  song comes in on the bell in the second half, as the kith starts to get it. */
  drill: { bpm: 118, vol: 0.5, play(n, t, o, e) { const b = bar(n, 8), i = n % 8, c = [[50, 57, 62, 66], [55, 59, 62, 67], [52, 57, 60, 64], [57, 61, 64, 69]][b % 4];
    if (i === 0 || i === 3 || i === 4) v("drum", 0, t, e, i === 0 ? 0.32 : 0.2, o);
    if (i === 2 || i === 6) v("metal", 0, t, e * 0.5, 0.05, o);
    v("tick", 0, t, e, i % 2 ? 0.035 : 0.02, o);
    v("bass", c[0] - 12 + ([0, 0, 7, 0, 12, 0, 7, 5][i]), t, e * 0.9, 0.2, o);
    if (i % 2 === 0) v("pluck", c[[1, 2, 3, 2][(i / 2) % 4]] + 12, t, e * 1.6, 0.1, o);
    if (n % 128 >= 64) { const nt = FOAL_AT[b * 8 + i]; if (nt) v("bell", nt[0] + 12, t, nt[1] * e, 0.05, o); } } },
  // ---- moods: what a scene should make the player feel, whatever the place ----
  // tender: close, warm, quiet. The foal song an octave up on soft bells over a held major chord.
  tender: { bpm: 58, vol: 0.7, play(n, t, o, e) { const b = bar(n, 8), i = n % 8, c = [[50, 57, 62, 66], [47, 54, 59, 62], [43, 50, 55, 59], [45, 52, 57, 61]][b % 4];
    if (i === 0) { v("pad", c[0] + 12, t, e * 8, 0.28, o); v("pad", c[3], t, e * 8, 0.2, o); v("bass", c[0] - 12, t, e * 6, 0.12, o); }
    if (i === 2 || i === 6) v("pluck", c[2] + 12, t, e, 0.05, o);
    const nt = FOAL_AT[b * 8 + i]; if (nt) v("bell", nt[0] + 12, t, e, 0.06, o); } },
  // dread: something terrible is coming. A low drone a semitone apart, a slow heartbeat, a high thin bell.
  dread: { bpm: 60, vol: 0.6, play(n, t, o, e) { const i = n % 8;
    if (n % 32 === 0) { v("pad", 38, t, e * 32, 0.6, o); v("pad", 39, t, e * 32, 0.3, o); v("wind", 0, t, e * 24, 0.05, o); }
    if (i === 0) v("drum", 0, t, e, 0.32, o); if (i === 1) v("drum", 0, t, e, 0.16, o);
    if (n % 64 === 44) v("bell", 87, t, e, 0.03, o);
    if (n % 32 === 20) v("bass", 25, t, e * 8, 0.18, o); } },
  // tension: something has to be done now. A driving pulse, ticking, a phrase that never resolves.
  tension: { bpm: 112, vol: 0.5, play(n, t, o, e) { const i = n % 8, b = bar(n, 4), r = [38, 38, 39, 36][b];
    v("bass", r + (i % 2 ? 12 : 0), t, e * 0.7, i % 2 ? 0.12 : 0.24, o);
    v("tick", 0, t, e, i % 2 ? 0.025 : 0.045, o);
    if (i === 0) v("drum", 0, t, e, 0.35, o); if (i === 6) v("drum", 0, t, e, 0.2, o);
    if (i === 0 && b % 2 === 0) v("pad", r + 24, t, e * 16, 0.3, o);
    if (b === 3 && (i === 0 || i === 2 || i === 4)) v("pluck", [74, 69, 75][i / 2], t, e * 2, 0.08, o); } },
  // grief: loss. A slow minor chord walk and the foal song alone, an octave down, with gaps where notes should be.
  grief: { bpm: 46, vol: 0.65, play(n, t, o, e) { const b = bar(n, 8), i = n % 8, c = [[50, 57, 62, 65], [46, 53, 58, 62], [43, 50, 55, 58], [45, 52, 57, 60], [41, 48, 53, 57], [43, 50, 55, 58], [45, 52, 57, 61], [50, 57, 62, 65]][b];
    if (i === 0) { v("pad", c[0], t, e * 8, 0.4, o); v("pad", c[2], t, e * 8, 0.28, o); v("bass", c[0] - 12, t, e * 8, 0.18, o); }
    const nt = FOAL_AT[b * 8 + i]; if (nt && (b % 4 !== 3 || i < 3)) v("flute", nt[0] - 12, t, nt[1] * e * 0.9, 0.12, o); } },
  // hope: the way forward. The foal song whole, bright and rising, over moving arpeggios.
  hope: { bpm: 80, vol: 0.55, play(n, t, o, e) { const b = bar(n, 16), i = n % 8, c = [[50, 57, 62, 66], [55, 59, 62, 67], [57, 61, 64, 69], [50, 57, 62, 66], [47, 54, 59, 62], [55, 59, 62, 67], [57, 61, 64, 69], [50, 57, 62, 66]][b % 8];
    v("pluck", c[[0, 1, 2, 3, 2, 3, 1, 2][i]] + 12, t, e, 0.08, o);
    if (i === 0) { v("bass", c[0] - 12, t, e * 4, 0.24, o); v("pad", c[1] + 12, t, e * 8, 0.22, o); } if (i === 4) v("bass", c[1] - 12, t, e * 3, 0.16, o);
    if (b >= 8) { const nt = FOAL_AT[(b - 8) * 8 + i]; if (nt) v("flute", nt[0] + (nt[0] % 12 === 5 ? 1 : 0), t, nt[1] * e * 0.95, 0.15, o); } } },
  // fire: the burning. Crackle, war drums, a held dissonance, the foal song fighting through it.
  fire: { bpm: 120, vol: 0.55, play(n, t, o, e) { const i = n % 8, b = bar(n, 8);
    if (n % 32 === 0) { v("pad", 38, t, e * 32, 0.5, o); v("pad", 44, t, e * 32, 0.3, o); }
    if (i % 4 === 0) v("crackle", 0, t, e * 4, 0.08, o);
    if (i === 0 || i === 3 || i === 6) v("drum", 0, t, e, i === 0 ? 0.5 : 0.3, o);
    v("bass", [38, 38, 44, 43][Math.floor(n / 16) % 4] - (i % 2 ? 0 : 12), t, e * 0.8, 0.2, o);
    const nt = FOAL_AT[b * 8 + i]; if (nt && n % 128 >= 64) v("flute", nt[0], t, nt[1] * e * 0.9, 0.12, o); } },
  ...GL,
};

/** A soft wooden knock with a pitch, falling a touch as it dies. */
function knock(t: number, f: number, vel: number): void {
  const a = audio.ctx; if (!a) return; const o = a.createOscillator(), g = a.createGain();
  o.type = "triangle"; o.frequency.setValueAtTime(f * 1.3, t); o.frequency.exponentialRampToValueAtTime(f, t + 0.03);
  g.gain.setValueAtTime(0, t); g.gain.linearRampToValueAtTime(vel, t + 0.004); g.gain.exponentialRampToValueAtTime(0.0005, t + 0.09);
  o.connect(g); g.connect(audio.sfxBus); o.start(t); o.stop(t + 0.1);
}
/** The sound a line of news on screen makes, from what it says. Only good news makes one. */
export function newsSound(t: string): void {
  if (/ joins the lighthouse/.test(t)) return; // the join card has its own fanfare
  if (/now level|is level/.test(t)) sfx.level();
  else if (/^(Found|\+|Hat for|New cap|Treasure|New gadget|Cap unlocked)|into the pack/.test(t)) sfx.pickup();
  else if (/^(New: |New field note|Sharp thinking|Friends with|Go back to|Hidden realm|Council call|The .* takes|.* takes the .* chair|Welcome)|^\d+\. /.test(t)) sfx.quest();
}

/** Short effects for what happens on screen. */
export const sfx = {
  choose(): void { const a = audio.ctx; if (a) audio.voice("bell", 81, a.currentTime, 0.3, 0.06, audio.sfxBus); },
  next(): void { const a = audio.ctx; if (a) audio.voice("pluck", [74, 76, 79, 81][Math.floor(rand() * 4)], a.currentTime, 0.1, 0.045, audio.sfxBus); },
  door(): void { const a = audio.ctx; if (a) audio.voice("whoosh", 0, a.currentTime, 0.5, 0.2, audio.sfxBus); },
  pickup(): void { const a = audio.ctx; if (!a) return; const t = a.currentTime; [74, 81, 86].forEach((m, i) => audio.voice("bell", m, t + i * 0.09, 0.3, 0.08, audio.sfxBus)); },
  sing(): void { const a = audio.ctx; if (!a) return; const e = 60 / 84 / 2; (GODLEE ? [[67, 1], [71, 1], [74, 2], [79, 1], [79, 3]] : [[74, 2], [69, 2], [77, 4]]).reduce((tt, [m, d]) => { audio.voice("flute", m, tt, d * e * 0.95, 0.14, audio.sfxBus); return tt + d * e; }, a.currentTime); },
  hit(): void { const a = audio.ctx; if (!a) return; audio.voice("drum", 0, a.currentTime, 0.2, 0.5, audio.sfxBus); audio.voice("tick", 0, a.currentTime, 0.1, 0.15, audio.sfxBus); },
  heal(): void { const a = audio.ctx; if (!a) return; const t = a.currentTime; [69, 74, 78].forEach((m, i) => audio.voice("bell", m, t + i * 0.07, 0.3, 0.06, audio.sfxBus)); },
  swing(): void { const a = audio.ctx; if (a) audio.voice("whoosh", 0, a.currentTime, 0.25, 0.16, audio.sfxBus); },
  note(m: number): void { const a = audio.ctx; if (a) { audio.duck(1); audio.voice("flute", m, a.currentTime, 0.32, 0.2, audio.sfxBus); } }, // the music steps back while the drill has a tune or a beat of its own
  /** The recruit fanfare: the music steps back, a drum roll, a rising bell run, then the tune's opening (Lee's theme in
   *  God Lee, the foal song in the Lull) in a bright major key over a full chord. About four seconds. */
  join(): void {
    const a = audio.ctx; if (!a) return; const t = a.currentTime, out = a.createGain(); out.gain.value = 0.4; out.connect(audio.sfxBus);
    audio.duck(5);
    for (let k = 0; k < 10; k++) audio.voice("drum", 0, t + k * 0.05, 0.1, 0.12 + k * 0.03, out);
    [62, 66, 69, 74, 78, 81].forEach((m, i) => audio.voice("bell", m, t + 0.5 + i * 0.07, 0.4, 0.07, out));
    audio.voice("drum", 0, t + 0.95, 0.3, 0.6, out);
    for (const m of [50, 57, 62, 66]) audio.voice("pad", m, t + 0.95, 3.2, 0.5, out);
    audio.voice("bass", 38, t + 0.95, 3, 0.35, out);
    const e = 60 / 96 / 2; let tt = t + 0.95;
    for (const [m, d] of GODLEE ? [[74, 1], [78, 1], [81, 2], [83, 1], [81, 1], [78, 2], [81, 2], [86, 2], [86, 6]] : [[74, 2], [69, 2], [78, 4], [76, 2], [74, 2], [81, 6]]) { audio.voice("flute", m, tt, d * e * 0.95, 0.2, out); audio.voice("bell", m + 12, tt, d * e, 0.04, out); tt += d * e; }
    audio.voice("drum", 0, tt - 6 * e, 0.3, 0.45, out);
    [74, 78, 81, 86].forEach((m, i) => audio.voice("bell", m, tt + i * 0.06, 0.6, 0.06, out));
  },
  /** A small wooden tok: moving through a menu, or something that can't be done. */
  bump(): void { const a = audio.ctx; if (a) knock(a.currentTime, 520, 0.24); },
  /** One footfall on what's underfoot, a little different every time and always quieter than the music. */
  step(ground = ""): void {
    const a = audio.ctx; if (!a) return; const t = a.currentTime, near = 0.85 + rand() * 0.3;
    const [f, vel] = /snow|sand|cloud/.test(ground) ? [900, 0.36] : /plank|bridge|roofwalk|ladder/.test(ground) ? [260, 0] : /path|flag|cobble|steps|cave|brick|trail|road|floor/.test(ground) ? [1500, 0.26] : /water|shoal|marsh|wet/.test(ground) ? [600, 0.5] : [420, 0.6];
    if (f === 260) knock(t, 170 * near, 0.16); else audio.voice("step", f * near, t, 0.05, vel * near, audio.sfxBus);
  },
  /** A fight won: Lee's own "Bap ba-NAP!". Short, so it is still welcome the hundredth time. */
  win(): void { const a = audio.ctx; if (!a) return; const t = a.currentTime; audio.duck(1.8); for (const [m, d] of [[74, 0], [79, 0.16], [79, 0.44]]) { audio.voice("bell", m + 12, t + d, 0.4, 0.05, audio.sfxBus); audio.voice("flute", m, t + d, d === 0.44 ? 0.7 : 0.12, 0.13, audio.sfxBus); } for (const m of [55, 62, 67, 71]) audio.voice("pluck", m, t + 0.44, 0.8, 0.07, audio.sfxBus); audio.voice("drum", 0, t + 0.44, 0.2, 0.3, audio.sfxBus); },
  /** A fight lost: the same three notes, sinking home gently. Never a telling-off. */
  lose(): void { const a = audio.ctx; if (!a) return; const t = a.currentTime; audio.duck(2.2); [71, 69, 67].forEach((m, i) => audio.voice("flute", m - 12, t + i * 0.32, i === 2 ? 0.9 : 0.28, 0.13, audio.sfxBus)); for (const m of [43, 50, 59]) audio.voice("pluck", m, t + 0.64, 0.9, 0.06, audio.sfxBus); },
  /** Someone goes up a level: a quick run up the scale with a bright top. */
  level(): void { const a = audio.ctx; if (!a) return; const t = a.currentTime; [67, 69, 71, 74, 79].forEach((m, i) => audio.voice("pluck", m, t + i * 0.07, 0.3, 0.09, audio.sfxBus)); audio.voice("bell", 91, t + 0.35, 0.6, 0.06, audio.sfxBus); },
  /** Something finished: a goal, a favour, a new idea. Two warm bells, a fourth apart. */
  quest(): void { const a = audio.ctx; if (!a) return; const t = a.currentTime; [74, 79].forEach((m, i) => audio.voice("bell", m, t + i * 0.16, 0.5, 0.08, audio.sfxBus)); audio.voice("pluck", 67, t + 0.16, 0.5, 0.06, audio.sfxBus); },
  /** Off a mushroom, up into the air. */
  boing(): void { const a = audio.ctx; if (!a) return; const t = a.currentTime; [48, 55, 62, 69, 74].forEach((m, i) => audio.voice("pluck", m, t + i * 0.045, 0.16, 0.2 - i * 0.025, audio.sfxBus)); },
  /** Off your feet and away: one long slippery rush. */
  slide(): void { const a = audio.ctx; if (!a) return; const t = a.currentTime; audio.voice("whoosh", 0, t, 0.7, 0.14, audio.sfxBus); [76, 72, 69, 64].forEach((m, i) => audio.voice("flute", m, t + i * 0.09, 0.12, 0.06, audio.sfxBus)); },
  /** Cart wheels over a gap in the rails: clickety-clack, brighter the faster it goes. */
  rail(k: number): void { const a = audio.ctx; if (!a) return; const t = a.currentTime; audio.voice("drum", 0, t, 0.07, 0.1 + 0.12 * k, audio.sfxBus); audio.voice("pluck", 50 + Math.round(5 * k), t + 0.075, 0.07, 0.04 + 0.05 * k, audio.sfxBus); },
  /** Water rushing in or draining out: a long wash and a few drips. */
  water(): void { const a = audio.ctx; if (!a) return; const t = a.currentTime; [0, 0.25, 0.55].forEach((d) => audio.voice("whoosh", 0, t + d, 0.9, 0.12, audio.sfxBus)); [83, 78, 81, 74].forEach((m, i) => audio.voice("pluck", m, t + 0.7 + i * 0.13, 0.15, 0.03, audio.sfxBus)); },
  /** A miss in a training drill: a dull low thud and a falling pluck. */
  miss(): void { const a = audio.ctx; if (!a) return; const t = a.currentTime; audio.voice("drum", 0, t, 0.2, 0.25, audio.sfxBus); audio.voice("pluck", 57, t + 0.03, 0.2, 0.06, audio.sfxBus); audio.voice("pluck", 52, t + 0.12, 0.3, 0.05, audio.sfxBus); },
  /** A clean hit in a training drill: a bright bell over a drum, pitched up the scale as a streak grows. */
  good(streak = 0): void { const a = audio.ctx; if (!a) return; const t = a.currentTime, m = [74, 76, 78, 81, 83, 86][Math.min(5, streak)]; audio.voice("drum", 0, t, 0.15, 0.3, audio.sfxBus); audio.voice("bell", m, t, 0.3, 0.08, audio.sfxBus); },
  /** A drum beat for rhythm drills. */
  beat(accent = false): void { const a = audio.ctx; if (a) { audio.duck(1); audio.voice("drum", 0, a.currentTime, 0.12, accent ? 0.35 : 0.18, audio.sfxBus); } },
  /** A drill counting in: three ticks and a bell. */
  count(last = false): void { const a = audio.ctx; if (a) audio.voice(last ? "bell" : "tick", last ? 81 : 0, a.currentTime, 0.25, last ? 0.09 : 0.2, audio.sfxBus); },
};

export const TRACK_NAMES = (): string[] => [...Object.keys(TRACKS), ...Object.keys(GL_MOODS)];

/** Which track plays: the scene's mood first (set by the story while a scene plays), then the mood of the story
 *  at this stage, then the place's own music. The music always says how the moment should feel. */
/** Comedy noises for story scenes: a slide-whistle squeal, a burp, a trump. Synthesised, no recordings. */
/** God Lee's private build: Mathew's own clip for Big Bertram's wobble (public-godlee/sfx). Played through the
 *  effects bus so sound on/off and the effects level apply; falls back to the synth squeal if it can't load. Decoded and played
 *  by the same engine as the music, so where the music is heard, so is he. */
let clipData: Promise<AudioBuffer> | null = null;
const clip = (): Promise<AudioBuffer> => (clipData ??= fetch(import.meta.env.BASE_URL + "sfx/nothing-left.mp3").then((r) => { if (!r.ok) throw new Error(String(r.status)); return r.arrayBuffer(); }).then((b) => audio.ctx!.decodeAudioData(b)).catch((e) => { clipData = null; throw e; }));
const ring = (notes: [number, number][], dur: number, vel = 0.25): void => { const a = audio.ctx; if (a) for (const [m, wait] of notes) audio.voice("bell", m, a.currentTime + wait, dur, vel, audio.sfxBus); };
export const FUNNY = {
  /** One note on the steam organ: a breathy pipe with a little wobble. */
  pipe(hz = 261.63): void {
    const a = audio.ctx, out = audio.sfxBus; if (!a || !out) return; audio.duck(1.5); const t = a.currentTime, g = a.createGain(); g.gain.setValueAtTime(0, t); g.gain.linearRampToValueAtTime(0.2, t + 0.04); g.gain.setValueAtTime(0.2, t + 0.32); g.gain.linearRampToValueAtTime(0, t + 0.55); g.connect(out);
    for (const [m, v] of [[1, 1], [2, 0.42], [3, 0.2], [4, 0.1]]) { const o = a.createOscillator(), q = a.createGain(); o.type = "sine"; o.frequency.value = hz * m; q.gain.value = v; o.connect(q); q.connect(g); o.start(t); o.stop(t + 0.6); }
  },
  /** The falling star lands: a giant bell, rung under water. */
  star(): void { const a = audio.ctx; if (!a) return; const t = a.currentTime; audio.duck(3); audio.voice("drum", 0, t, 0.5, 0.5, audio.sfxBus); audio.voice("whoosh", 0, t, 1.4, 0.2, audio.sfxBus); for (const [m, d, v] of [[38, 0, 0.3], [45, 0.03, 0.16], [62, 0.06, 0.05]]) audio.voice("bell", m, t + d, 3.5, v, audio.sfxBus); },
  /** Something goes up in a hurry: a launcher, a geyser. */
  whoosh(): void { const a = audio.ctx; if (!a) return; const t = a.currentTime; audio.voice("drum", 0, t, 0.3, 0.3, audio.sfxBus); audio.voice("whoosh", 0, t, 1.6, 0.4, audio.sfxBus); audio.voice("hiss", 0, t + 0.1, 0.9, 0.05, audio.sfxBus); [55, 62, 67, 74, 79].forEach((m, i) => audio.voice("pluck", m, t + 0.05 + i * 0.07, 0.15, 0.08, audio.sfxBus)); },
  /** A grey needle cracks, and the colour comes back: a snap, then small bells. */
  crack(): void { const a = audio.ctx; if (!a) return; const t = a.currentTime; knock(t, 900, 0.4); knock(t + 0.07, 640, 0.3); audio.voice("drum", 0, t, 0.3, 0.45, audio.sfxBus); [67, 71, 74, 79, 83].forEach((m, i) => audio.voice("bell", m, t + 0.5 + i * 0.13, 0.7, 0.06, audio.sfxBus)); },
  /** A slap like a dinner gong. */
  gong(): void { const a = audio.ctx; if (!a) return; const t = a.currentTime; audio.duck(2.5); knock(t, 1100, 0.45); for (const [m, v] of [[50, 0.24], [56.4, 0.12], [61.8, 0.08]]) audio.voice("bell", m, t + 0.02, 3, v, audio.sfxBus); audio.voice("metal", 57, t + 0.02, 1, 0.05, audio.sfxBus); },
  /** A kettle coming to the boil and starting to sing. */
  kettle(): void { const a = audio.ctx; if (!a) return; const t = a.currentTime; audio.voice("hiss", 0, t, 1.8, 0.04, audio.sfxBus); [[79, 0, 0.5, 0.04], [84, 0.45, 0.4, 0.06], [88, 0.8, 1.5, 0.08]].forEach(([m, d, l, v]) => audio.voice("flute", m, t + d, l, v, audio.sfxBus)); },
  /** One clear note, held, with a bell inside it. */
  clear(): void { const a = audio.ctx; if (!a) return; const t = a.currentTime; audio.duck(2.5); audio.voice("bell", 86, t, 2.5, 0.12, audio.sfxBus); audio.voice("flute", 86, t + 0.02, 2.2, 0.1, audio.sfxBus); },
  /** Fetches the clip ahead of its moment (the contest asks as it starts), so it is ready on a slow console. */
  nothingleftready(): void { void clip().catch(() => {}); },
  nothingleft(): void {
    const a = audio.ctx; if (!a) return;
    let ended = false; const g = a.createGain(), n = a.createBufferSource(); g.gain.value = 0.6; n.connect(g); g.connect(audio.sfxBus);
    const over = (): void => { ended = true; if (audio.hush === stop) audio.hush = null; };
    const stop = (): void => { over(); audio.duck(0.3); g.gain.setTargetAtTime(0, a.currentTime, 0.3); try { n.stop(a.currentTime + 1.5); } catch { /* it hadn't started */ } };
    audio.hush = stop; audio.hushFrom = performance.now() + 7000; // the words themselves always get heard: A counts after that
    void clip().then((b) => { if (ended) return; n.buffer = b; n.onended = over; n.start(); audio.hushFrom = performance.now() + 7000; audio.duck(b.duration); }).catch(() => { if (ended) return; over(); audio.hushFrom = 0; FUNNY.squeal(); });
  },
  /** Boing, boing: something small bounding away. */
  hop(): void {
    const a = audio.ctx; if (!a) return;
    for (let i = 0; i < 3; i++) { const t = a.currentTime + i * 0.16, o = a.createOscillator(), g = a.createGain(); o.type = "triangle"; o.frequency.setValueAtTime(300 + i * 70, t); o.frequency.exponentialRampToValueAtTime(760 + i * 120, t + 0.1); g.gain.setValueAtTime(0.0001, t); g.gain.exponentialRampToValueAtTime(0.13, t + 0.02); g.gain.exponentialRampToValueAtTime(0.0001, t + 0.15); o.connect(g).connect(audio.sfxBus); o.start(t); o.stop(t + 0.17); }
  },
  /** A big man's wobble ending in a long, high, wavering kettle squeal. */
  squeal(): void {
    const a = audio.ctx; if (!a) return; const t = a.currentTime, o = a.createOscillator(), g = a.createGain(), v = a.createOscillator(), vg = a.createGain();
    o.type = "sine"; o.frequency.setValueAtTime(700, t); o.frequency.exponentialRampToValueAtTime(1500, t + 0.35); o.frequency.setValueAtTime(1500, t + 1.2); o.frequency.exponentialRampToValueAtTime(1100, t + 1.6);
    v.frequency.value = 9; vg.gain.setValueAtTime(10, t); vg.gain.linearRampToValueAtTime(45, t + 1.5); v.connect(vg); vg.connect(o.frequency);
    g.gain.setValueAtTime(0.0001, t); g.gain.exponentialRampToValueAtTime(0.09, t + 0.12); g.gain.setValueAtTime(0.09, t + 1.3); g.gain.exponentialRampToValueAtTime(0.0001, t + 1.7);
    o.connect(g); g.connect(audio.sfxBus); o.start(t); v.start(t); o.stop(t + 1.75); v.stop(t + 1.75);
  },
  /** A big wooden ship leaning over: a long low creak, up and down, and a bump at the end. */
  groan(): void {
    const a = audio.ctx; if (!a) return; const t = a.currentTime, o = a.createOscillator(), v = a.createOscillator(), vg = a.createGain(), lp = a.createBiquadFilter(), g = a.createGain();
    o.type = "sawtooth"; o.frequency.setValueAtTime(74, t); o.frequency.linearRampToValueAtTime(128, t + 0.45); o.frequency.linearRampToValueAtTime(62, t + 1.2); v.frequency.value = 17; vg.gain.value = 9; v.connect(vg); vg.connect(o.frequency); lp.type = "lowpass"; lp.frequency.value = 620;
    g.gain.setValueAtTime(0.0001, t); g.gain.exponentialRampToValueAtTime(0.13, t + 0.15); g.gain.setValueAtTime(0.12, t + 0.8); g.gain.exponentialRampToValueAtTime(0.0001, t + 1.3);
    o.connect(lp); lp.connect(g); g.connect(audio.sfxBus); o.start(t); v.start(t); o.stop(t + 1.35); v.stop(t + 1.35); audio.voice("drum", 0, t + 0.95, 0.3, 0.3, audio.sfxBus);
  },
  /** Iron on iron: a gate, a latch, something heavy dropping into place. */
  clank(): void { const a = audio.ctx; if (!a) return; const t = a.currentTime; audio.voice("drum", 0, t, 0.2, 0.4, audio.sfxBus); audio.voice("bell", 52, t + 0.02, 0.25, 0.09, audio.sfxBus); audio.voice("bell", 59, t + 0.14, 0.3, 0.05, audio.sfxBus); },
  /** A shutter opens and the wind gets up: one long rush of air, swelling and dying away. */
  wind(): void { const a = audio.ctx; if (!a) return; const t = a.currentTime; [[0, 0.09], [0.22, 0.15], [0.5, 0.1]].forEach(([d, v]) => audio.voice("whoosh", 0, t + d, 1.1, v, audio.sfxBus)); },
  /** A shout, and the shout coming back off a wall: straight away, or after a long wait. */
  echoquick(): void { const a = audio.ctx; if (!a) return; const t = a.currentTime; [[0, 0.2], [0.16, 0.13]].forEach(([d, v]) => { audio.voice("flute", 69, t + d, 0.13, v, audio.sfxBus); audio.voice("flute", 65, t + d + 0.13, 0.2, v, audio.sfxBus); }); },
  echoslow(): void { const a = audio.ctx; if (!a) return; const t = a.currentTime; [[0, 0.2], [1.1, 0.09], [2.1, 0.045]].forEach(([d, v]) => { audio.voice("flute", 69, t + d, 0.13, v, audio.sfxBus); audio.voice("flute", 65, t + d + 0.13, 0.25, v, audio.sfxBus); }); },
  echonone(): void { const a = audio.ctx; if (!a) return; const t = a.currentTime; audio.voice("flute", 69, t, 0.13, 0.2, audio.sfxBus); audio.voice("flute", 65, t + 0.13, 0.12, 0.12, audio.sfxBus); },
  /** The mountain's own low hum. */
  hum(): void { const a = audio.ctx; if (!a) return; const t = a.currentTime; [38, 45, 50].forEach((m, i) => audio.voice("flute", m, t + i * 0.25, 2.6, 0.16, audio.sfxBus)); },
  /** Three pipes, longest to shortest: the longer the pipe, the lower the note. */
  pipelow(): void { sfx.note(50); }, pipemid(): void { sfx.note(57); }, pipehigh(): void { sfx.note(66); },
  /** A woodpecker drumming, or somebody knocking on a hollow log. */
  knock(): void { const a = audio.ctx; if (!a) return; const t = a.currentTime; [0, 0.07, 0.14, 0.21, 0.28].forEach((d, i) => { audio.voice("tick", 0, t + d, 0.05, 0.22 - i * 0.02, audio.sfxBus); audio.voice("drum", 0, t + d, 0.05, 0.12, audio.sfxBus); }); },
  /** A lamp catching light. */
  ding(): void { const a = audio.ctx; if (!a) return; const t = a.currentTime; [76, 83, 88].forEach((m, i) => audio.voice("bell", m, t + i * 0.08, 0.5, 0.07, audio.sfxBus)); },
  /** Something dropping into water. */
  splash(): void { sfx.water(); },
  /** The bells of the medium towns: Tidewhistle's three, every porch answering, and Higglebridge's town clock. */
  belllow(): void { ring([[50, 0]], 1.8); }, bellmid(): void { ring([[57, 0]], 1.4); }, bellhigh(): void { ring([[69, 0]], 0.9); },
  porchbells(): void { ring([[50, 0], [69, 0.7], [57, 1.4], [74, 2.1], [69, 2.35], [77, 2.6], [81, 2.85], [74, 3.1]], 1.4, 0.16); },
  bong(): void { ring([[38, 0], [38, 1.1], [38, 2.2]], 2.4, 0.28); },
  /** A long, low, wobbling burp. */
  burp(): void {
    const a = audio.ctx; if (!a) return; const t = a.currentTime, o = a.createOscillator(), g = a.createGain(), f = a.createBiquadFilter(), v = a.createOscillator(), vg = a.createGain();
    o.type = "sawtooth"; o.frequency.setValueAtTime(110, t); o.frequency.linearRampToValueAtTime(80, t + 0.9);
    v.frequency.value = 23; vg.gain.value = 18; v.connect(vg); vg.connect(o.frequency);
    f.type = "lowpass"; f.frequency.setValueAtTime(700, t); f.frequency.linearRampToValueAtTime(350, t + 0.9); f.Q.value = 6;
    g.gain.setValueAtTime(0.0001, t); g.gain.exponentialRampToValueAtTime(0.16, t + 0.06); g.gain.setValueAtTime(0.14, t + 0.7); g.gain.exponentialRampToValueAtTime(0.0001, t + 1);
    o.connect(f); f.connect(g); g.connect(audio.sfxBus); o.start(t); v.start(t); o.stop(t + 1.05); v.stop(t + 1.05);
  },
  /** A rumbling, fluttering trump. */
  trump(): void {
    const a = audio.ctx; if (!a) return; const t = a.currentTime, o = a.createOscillator(), g = a.createGain(), f = a.createBiquadFilter(), fl = a.createOscillator(), fg = a.createGain();
    o.type = "square"; o.frequency.setValueAtTime(75, t); o.frequency.linearRampToValueAtTime(58, t + 0.8); o.frequency.linearRampToValueAtTime(90, t + 0.95);
    f.type = "lowpass"; f.frequency.value = 420; f.Q.value = 3;
    fl.frequency.value = 31; fg.gain.value = 0.06; fl.connect(fg); fg.connect(g.gain);
    g.gain.setValueAtTime(0.0001, t); g.gain.exponentialRampToValueAtTime(0.1, t + 0.04); g.gain.setValueAtTime(0.1, t + 0.85); g.gain.exponentialRampToValueAtTime(0.0001, t + 1);
    o.connect(f); f.connect(g); g.connect(audio.sfxBus); o.start(t); fl.start(t); o.stop(t + 1.05); fl.stop(t + 1.05);
  },
};

export function trackFor(map: string, music: string | undefined, sceneMood?: string, stageMood?: string, flags?: Record<string, unknown>): string {
  const known = (m?: string): m is string => !!m && !!TRACKS[resolveTrack(m)];
  if (known(sceneMood)) return sceneMood;
  // God Lee: a land's own theme beats a stage's everyday place music (town, road...), not a stage's feeling
  const place = GODLEE ? placeTheme(map, flags) : undefined;
  if (known(stageMood) && !(place && !FEELINGS.has(stageMood))) return stageMood;
  if (place) return place;
  if (map.startsWith("town-")) return "town";
  return music && TRACKS[music] ? music : "lull";
}

/** Starts sound on the first press, and lets N switch it on and off. */
/** Every menu answers a press: a bell to choose, a small tok to move or go back, unless the menu made a sound of its own.
 *  Call after each step with whether a menu is up and what was asked for before the step. */
export function menuSound(up: boolean, asked: number, inp: { wasPressed(a: "up" | "down" | "left" | "right" | "confirm" | "cancel"): boolean }): void {
  if (!up || audio.asked !== asked) return;
  if (inp.wasPressed("confirm")) sfx.choose(); else if ((["up", "down", "left", "right", "cancel"] as const).some((k) => inp.wasPressed(k))) sfx.bump();
}
export function attachSound(target: Window): void {
  const wake = (): void => audio.start();
  target.addEventListener("keydown", (e) => { wake(); if (e.code === "KeyN" && !e.repeat) audio.setOn(!audio.on); });
  // Phones only count the END of a touch as a press that may start sound (Chrome on Android ignores touchstart
  // and pointerdown for this), so every one of these tries again until the sound is actually running.
  for (const ev of ["pointerdown", "pointerup", "touchend", "click"]) target.addEventListener(ev, wake, { passive: true, capture: true });
  target.addEventListener("touchstart", wake, { passive: true });
  // a phone that locks or switches apps: rest the sound, and bring it back on return
  document.addEventListener("visibilitychange", () => audio.pauseFor(document.hidden));
}
