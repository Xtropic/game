// Input: maps keys and touch buttons to game actions, so scenes never read raw keys.
import { GODLEE } from "../edition/edition";
export type Action = "up" | "down" | "left" | "right" | "confirm" | "cancel" | "run" | "menu" | "timing" | "auto" | "sing" | "company" | "notes" | "ledger" | "guide";

export const DEFAULT_KEYS: Record<string, Action> = {
  ArrowUp: "up", KeyW: "up",
  ArrowDown: "down", KeyS: "down",
  ArrowLeft: "left", KeyA: "left",
  ArrowRight: "right", KeyD: "right",
  Enter: "confirm", Space: "confirm", KeyE: "confirm",
  Escape: "cancel", Backspace: "cancel", BrowserBack: "cancel", GamepadB: "cancel", GamepadA: "confirm",
  ShiftLeft: "run", ShiftRight: "run",
  Tab: "menu", KeyM: "menu",
  KeyT: "timing",
  KeyB: "auto",
  KeyQ: "sing",
  KeyR: "company",
  KeyJ: "notes",
  KeyL: "ledger",
  KeyG: "guide", F1: "guide",
};

/** Set once a game pad has been used, so on-screen prompts name pad buttons instead of keys. */
export const padState = { used: false, listeners: [] as (() => void)[] };
/** A pad button was pressed: prompts switch to pad words (listeners redraw anything already on screen). */
export const markPad = (): void => { if (padState.used) return; padState.used = true; for (const l of padState.listeners) l(); };
const NAMES: Record<string, [string, string]> = {
  confirm: ["Enter", "A"], space: ["Space", "A"], cancel: ["Esc", "B"], timing: ["T", "LT"], auto: ["B", "LB"], company: ["R", "Y"],
  notes: ["J", "LB"], ledger: ["L", "RB"], menu: ["Tab", "Menu"], sing: ["Q", "X"], hold: ["H", "Y"], run: ["Shift", "RT"], guide: ["G", "Menu > Guide"],
  up: ["↑", "D-pad ↑"], down: ["↓", "D-pad ↓"], left: ["←", "D-pad ←"], right: ["→", "D-pad →"], move: ["Arrows", "D-pad"],
};
/** On a touch screen: the on-screen button (or the gesture) for an action. */
const TAPS: Record<string, string> = {
  confirm: "A", space: "tap", cancel: "B", timing: "the Auto timing button", auto: "the Auto battle button", company: "Menu > Party",
  notes: "Menu", ledger: "the Ledger button", menu: "the Menu button", sing: GODLEE ? "Sniff" : "Sing", hold: "Hold", run: "Run", guide: "the Guide button",
};
/** Set by the device module: true while the player is using a touch screen and no pad. */
export const touchState = { taps: false };
/**
 * Rewrites keyboard words in a prompt into Xbox pad words ("Enter" -> "A", "Esc" -> "B", "Tab or M" -> "Menu"),
 * so a prompt written for the keyboard still reads right on a controller. Longer phrases go first.
 */
const PAD_WORDS: [RegExp, string][] = [
  [/\b(?:Tab or M|Tab\/M|M or Tab)\b/g, "Menu"],
  [/\b(?:the )?arrow keys or WASD\b/gi, "the left stick or D-pad"],
  [/\b(?:the )?arrow keys\b/gi, "the left stick or D-pad"],
  [/\b[Aa]rrows\b(?=:| move)/g, "D-pad"], // only as keys: "green arrows" and "a bow and arrows" stay arrows
  [/\bUp \/ Down\b/g, "D-pad Up / Down"], [/\bLeft\/Right\b/g, "D-pad Left/Right"], [/\bUp\/Down\b/g, "D-pad Up/Down"],
  [/\bLeft and Right\b/g, "D-pad Left and Right"], [/\bUp and Down\b/g, "D-pad Up and Down"],
  [/\bEnter\b/g, "A"], [/\bSpace\b/g, "A"], [/\bEsc(?:ape)?\b/g, "B"], [/\bBackspace\b/g, "B"],
  [/\bShift\b/g, "RT"], [/\bTab\b/g, "Menu"],
  [/\(G\)/g, "(Menu > Guide)"], [/\bT in a fight\b/g, "LT in a fight"], [/\bN switches it any time\b/g, "N on a keyboard switches it any time"],
  [/\b[Cc]lick\b(?= (?:an?|one|on|it|the|your|to|or|ground)\b)/g, // only as an order: a click beetle, and a pane that clicks into place, stay as they are
    "point with the right stick and press A on"],
];
export const padWords = (t: string): string => PAD_WORDS.reduce((s, [re, w]) => s.replace(re, w), t);

/** The key or pad button to name in a prompt for an action. */
export const keyFor = (a: keyof typeof NAMES | string): string => (touchState.taps && !padState.used && TAPS[a] ? TAPS[a] : (NAMES[a] ?? [a, a])[padState.used ? 1 : 0]);

export class Input {
  private held = new Set<Action>();
  private pressedThisFrame = new Set<Action>();
  private queued = new Set<Action>();
  runToggle = false;

  constructor(private keys: Record<string, Action> = DEFAULT_KEYS) {}

  /** Wire to the window. Returns a function that removes the listeners. */
  attach(target: Window): () => void {
    const down = (e: KeyboardEvent) => {
      const a = this.keys[e.code] ?? this.keys[e.key];
      if (!a) return;
      e.preventDefault();
      if (!e.repeat) this.press(a);
    };
    const up = (e: KeyboardEvent) => { const a = this.keys[e.code] ?? this.keys[e.key]; if (a) this.release(a); };
    const blur = () => this.held.clear();
    target.addEventListener("keydown", down);
    target.addEventListener("keyup", up);
    target.addEventListener("blur", blur);
    return () => { target.removeEventListener("keydown", down); target.removeEventListener("keyup", up); target.removeEventListener("blur", blur); };
  }

  press(a: Action): void { if (!this.held.has(a)) this.queued.add(a); this.held.add(a); }
  release(a: Action): void { this.held.delete(a); }
  /** Still held down (after the page lost sight of it for a moment): no fresh press. */
  hold(a: Action): void { this.held.add(a); }
  /** A held button repeating (a pad's direction held down in a list): counts as a fresh press, stays held. */
  repeat(a: Action): void { this.queued.add(a); this.held.add(a); }

  /** Call once at the start of each fixed update. */
  beginFrame(): void { this.pressedThisFrame = this.queued; this.queued = new Set(); }

  isHeld(a: Action): boolean { return this.held.has(a) || (a === "run" && this.runToggle); }
  wasPressed(a: Action): boolean { return this.pressedThisFrame.has(a); }

  /** Movement direction from held keys, each axis -1..1. */
  axis(): { x: number; y: number } {
    return {
      x: (this.held.has("right") ? 1 : 0) - (this.held.has("left") ? 1 : 0),
      y: (this.held.has("down") ? 1 : 0) - (this.held.has("up") ? 1 : 0),
    };
  }
}
