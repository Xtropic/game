// What the player is holding: a phone or tablet (touch) or a keyboard and mouse. Screens use this to name taps
// instead of keys, to make rows big enough for a thumb, and to keep text large enough to read at arm's length.
// The last thing pressed wins, so a tablet with a keyboard plugged in reads as a keyboard once a key is pressed.
import { padState, padWords, touchState } from "./input";

const coarse = (): boolean => {
  if (typeof window === "undefined") return false;
  try { return (navigator.maxTouchPoints ?? 0) > 0 && (matchMedia?.("(pointer: coarse)").matches || "ontouchstart" in window); } catch { return false; }
};

/** Edge on an Xbox. Lee's own console gave no "Xbox" in its name and passed for a touch screen (24 December), so a touch screen
 *  that is no phone, tablet, Mac or Chromebook counts as one too. ponytail: so does a Windows laptop with a touch screen. */
export const isXbox = (ua: string, touch: boolean): boolean => /Xbox/i.test(ua) || (touch && !/Android|iPhone|iPad|iPod|Mobile|Macintosh|CrOS|Linux/i.test(ua));

class Device {
  /** The last press was a finger on the screen. */
  touch = coarse() || this.forced;
  /** ?touch in the address: behave as a touch screen whatever is pressed (for testing on a desktop). */
  private get forced(): boolean { return typeof location !== "undefined" && location.search.includes("touch"); }
  private listeners: (() => void)[] = [];
  constructor() { if (this.tv) { this.touch = false; padState.used = true; } /* an Xbox is played with a controller: its buttons are named from the first word */ touchState.taps = this.touch; padState.listeners.push(() => { if (this.touch && !this.forced) { this.touch = false; touchState.taps = false; } for (const l of this.listeners) l(); }); }
  /** Microsoft Edge on an Xbox (or a browser on a smart TV): played from the sofa with a controller. */
  readonly xbox = typeof navigator !== "undefined" && isXbox(navigator.userAgent, coarse()) && !this.forced;
  readonly tv = this.xbox || typeof navigator !== "undefined" && /SMART-TV|SmartTV|Tizen|Web0S|WebOS|AFT[A-Z]|CrKey/i.test(navigator.userAgent) || (typeof location !== "undefined" && location.search.includes("tv"));
  /** How much bigger everything is drawn than one CSS pixel (screen size setting; 1 = as is). Set by main at boot. */
  zoom = 1;
  /** What "Auto" screen size means here: on a TV, scale so the game lays out as if the screen were about 720 tall. An Xbox can call its screen 960 x 540, too short for the menus, so there it draws smaller (and just as sharp). */
  autoZoom(h = typeof innerHeight === "number" ? innerHeight : 720): number { return this.tv ? Math.max(0.75, Math.min(2.5, Math.round((h / 720) * 4) / 4)) : 1; }

  attach(target: Window): void {
    target.addEventListener("pointerdown", (e) => this.set(e.pointerType === "touch" || e.pointerType === "pen"), true);
    target.addEventListener("keydown", (e) => { if (!["Shift", "Control", "Alt", "Meta"].includes(e.key)) this.set(false); }, true);
  }
  private set(t: boolean): void { if (this.tv) return; /* nothing turns an Xbox's words back into keys or taps */ if (this.forced) t = true; if (t === this.touch) return; this.touch = t; if (t) padState.used = false; touchState.taps = t; for (const l of this.listeners) l(); }
  onChange(fn: () => void): void { this.listeners.push(fn); }

  /** Touch, and no pad in use: on-screen words should name taps, not keys. */
  get taps(): boolean { return this.touch && !padState.used; }
  /** The smallest a tappable row or button should be, in CSS pixels. */
  get row(): number { return this.touch ? 44 : 30; }
  /** A font size grown for touch screens, where the screen is small and held further away. */
  fs(size: number): number { return this.touch ? Math.max(13, Math.round(size * 1.08)) : size; }
  /** Smallest text (key hints, notes): never below 12px on a phone. */
  small(size: number): number { return this.touch ? Math.max(12, size) : size; }
}

export const device = new Device();

/** The words for a control: keys on a keyboard, buttons on a pad (rewritten from the key words, or given), taps on a touch screen. */
export const say = (keys: string, taps: string, pad?: string): string => (padState.used ? pad ?? padWords(keys) : device.taps ? taps : keys);
/** A prompt written with keyboard words: rewritten to pad words while a controller is in use. */
export const kb = (keys: string): string => (padState.used ? padWords(keys) : keys);

/** Full screen on or off. Browsers allow it only right after a press, so call it from a press. */
export const toggleFullscreen = (): void => {
  if (typeof document === "undefined") return;
  try {
    if (document.fullscreenElement) void document.exitFullscreen?.().catch(() => undefined);
    else void document.documentElement.requestFullscreen?.({ navigationUI: "hide" }).catch(() => undefined);
  } catch { /* not allowed here */ }
};
