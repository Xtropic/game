// Game controllers (an Xbox pad over Bluetooth, or any pad the browser maps to the standard layout).
// Buttons feed the same actions as the keyboard, so every scene and panel already understands them:
//   Left stick / D-pad  move, menus          A  talk, choose, timed hits     B  back
//   X  sing                                  Y  company                      LB notes      RB  ledger
//   LT auto-timing                           RT hold to run                  Left stick click  run on/off
//   View  auto battle                        Menu  the menu
// The right stick moves an on-screen pointer for anything you would otherwise click or tap (army orders,
// on-screen buttons); while the pointer shows, A clicks where it points. It hides again after a few seconds.
import { markPad, type Action, type Input } from "./input";

const BUTTONS: Partial<Record<number, Action>> = { 0: "confirm", 1: "cancel", 2: "sing", 3: "company", 4: "notes", 5: "ledger", 6: "timing", 7: "run", 8: "auto", 9: "menu", 12: "up", 13: "down", 14: "left", 15: "right" };
const DIRS: Action[] = ["up", "down", "left", "right"];
const DEAD = 0.25;
/** A stick lying still this long, this far off centre, is a worn one: that's its middle now. Further off than WORN_MILD it walks
 *  Lee, and so does a gentle push: that much is only believed of a stick that has never been seen near the middle. */
const WORN_AFTER = 2.5, WORN_MOST = 0.65, WORN_MILD = 0.45;
const REPEAT_AFTER = 0.38, REPEAT_EVERY = 0.11;
const POINTER_SHOWS = 3.5;

export class Gamepads {
  private down = new Map<string, boolean>(); // "b<n>" buttons, "s<dir>" stick directions
  private heldFor = new Map<Action, number>();
  private pointer?: HTMLDivElement;
  private px = 0; private py = 0;
  private pointerSeen = -1e9;
  private clock = 0;
  private hint?: HTMLDivElement;
  /** True once any pad has pressed something: lets the game show pad prompts. */
  used = false;
  /** Called on every fresh press of a pad button (which browsers count as a press: sound and full screen may start from it). */
  onPress: (() => void)[] = [];
  /** The controller in use has gone (asleep, flat or unplugged): the game waits until a button or key is pressed. */
  away = false;
  /** When B was last down, so the browser's own Back for the same press isn't counted twice. */
  backAt = -1e9;
  private active = -1;
  private panel?: HTMLDivElement;
  private sticks = new Map<string, { x: number; y: number; still: number; rx: number; ry: number; fine: boolean }>();

  /** Where a stick points, less the lean of a worn one. */
  private stick(id: string, x: number, y: number, dt: number): [number, number] {
    let s = this.sticks.get(id); if (!s) this.sticks.set(id, s = { x, y, still: 0, rx: 0, ry: 0, fine: false });
    s.still = Math.hypot(x - s.x, y - s.y) < 0.02 ? s.still + dt : 0;
    if (!s.still) { s.x = x; s.y = y; }
    const far = Math.hypot(x, y);
    if (far < DEAD) s.fine = true;
    if (s.still > WORN_AFTER && far < (s.fine ? WORN_MILD : WORN_MOST)) { s.rx = x; s.ry = y; }
    else if (far < Math.hypot(s.rx, s.ry) * 0.6) s.rx = s.ry = 0; // it can come back to the middle after all
    return far > WORN_MOST ? [x, y] : [x - s.rx, y - s.ry]; // right over is a real push, whatever the middle
  }

  private lost(): void {
    this.releaseAll(); this.away = true; this.active = -1; this.sticks.clear();
    if (typeof document === "undefined") return;
    const d = this.panel ??= document.createElement("div");
    d.innerHTML = "<div><b>Your controller has gone to sleep</b><br>Press the round <b>Xbox button</b> in the middle of it to wake it up, then press <b>A</b>.<br><span style='opacity:.8;font-size:80%'>The game is waiting for you. If it won't wake, it needs new batteries or its cable.</span></div>";
    Object.assign(d.style, { position: "fixed", inset: "0", display: "flex", flexDirection: "column", justifyContent: "center", textAlign: "center", padding: "0 12%", background: "rgba(12,9,6,0.88)", color: "#fff4dc", font: `${Math.max(18, Math.round(innerHeight / 34))}px Georgia, serif`, lineHeight: "1.6", zIndex: "80" });
    document.body.appendChild(d);
  }
  /** Something was pressed: on with the game. */
  private back(): void { this.away = false; this.panel?.remove(); }

  constructor(private input: Input, private target: () => HTMLCanvasElement | undefined) {
    if (typeof window === "undefined") return;
    window.addEventListener("gamepadconnected", (e) => this.say(`Controller connected: ${(e as GamepadEvent).gamepad.id.split("(")[0].trim() || "game pad"}. Right stick moves a pointer; A clicks with it.`));
    // a keyboard, mouse or finger takes over from a controller that has gone; that press does nothing else
    for (const ev of ["keydown", "pointerdown"]) window.addEventListener(ev, (e) => { if (this.away) { e.preventDefault(); e.stopImmediatePropagation(); this.back(); } }, true);
  }

  /** Read every connected pad. Call once per rendered frame with the seconds since the last call. */
  poll(dt: number): void {
    const first = !this.clock; this.clock += dt;
    let pads: Gamepad[] = [];
    try { pads = typeof navigator !== "undefined" && navigator.getGamepads ? [...navigator.getGamepads()].filter((p): p is Gamepad => !!p && p.connected) : []; } catch { /* a page that may not read pads (a frame's permissions) */ }
    if (this.active >= 0 && !pads.some((p) => p.index === this.active)) this.lost();
    if (!pads.length) { if (this.down.size) this.releaseAll(); return; }
    const want = new Map<string, boolean>();
    let rx = 0, ry = 0, rsClick = false;
    for (const p of pads) {
      p.buttons.forEach((b, i) => { if (b.pressed || b.value > 0.5) { want.set(`b${i}`, true); this.active = p.index; } });
      const [lx, ly] = this.stick(`${p.index}l`, p.axes[0] ?? 0, p.axes[1] ?? 0, dt), [ax, ay] = this.stick(`${p.index}r`, p.axes[2] ?? 0, p.axes[3] ?? 0, dt);
      // once pushed over, a stick has to come most of the way back to count as let go, so a shaky thumb doesn't stutter
      const lean = (v: number, dir: Action) => { if (v > (this.down.has(`s${dir}`) ? 0.35 : 0.5)) want.set(`s${dir}`, true); };
      lean(-ly, "up"); lean(ly, "down"); lean(-lx, "left"); lean(lx, "right");
      if (Math.hypot(ax, ay) > DEAD) { rx += ax; ry += ay; }
      if (p.buttons[11]?.pressed) rsClick = true;
    }
    if (first) { this.down = want; return; } // held since before there was anything to see
    if (want.get("b1")) this.backAt = performance.now();
    if ([...want.keys()].some((k) => k[0] === "b" && !this.down.has(k))) {
      for (const f of this.onPress) f();
      if (this.away) { this.back(); this.down = want; return; } // waking the game up is all this press does
    }
    if (this.away) return;
    // right stick: the pointer
    if (rx || ry) {
      const r = this.target()?.getBoundingClientRect(); const w = r?.width || innerWidth, h = r?.height || innerHeight; // screen pixels, so a zoomed screen moves the same
      if (this.clock - this.pointerSeen > POINTER_SHOWS) { this.px = w / 2; this.py = h / 2; }
      const m = Math.hypot(rx, ry), sp = 1100 * Math.pow(Math.min(1, (m - DEAD) / (1 - DEAD)), 2) * dt / m;
      this.px = Math.max(0, Math.min(w - 1, this.px + rx * sp)); this.py = Math.max(0, Math.min(h - 1, this.py + ry * sp));
      this.pointerSeen = this.clock; this.drawPointer(); this.send("pointermove");
    }
    // back on the D-pad or left stick: the pointer goes, or A would click where it was left instead of choosing
    if (!rx && !ry && [...want.keys()].some((k) => !this.down.has(k) && DIRS.includes((k[0] === "b" ? BUTTONS[Number(k.slice(1))] : k.slice(1)) as Action))) this.pointerSeen = -Infinity;
    const pointing = this.clock - this.pointerSeen < POINTER_SHOWS;
    if (this.pointer) this.pointer.style.opacity = pointing ? "1" : "0";
    // A (or a right stick click) clicks while the pointer shows
    const click = (want.get("b0") && pointing) || rsClick;
    if (click) markPad();
    if (click && !this.down.get("click")) { this.send("pointerdown"); this.pointerSeen = this.clock; }
    if (!click && this.down.get("click")) this.send("pointerup");
    if (click) want.set("click", true);
    if (pointing || this.down.get("click")) { want.delete("b0"); if (this.down.get("b0")) { this.input.release("confirm"); this.down.delete("b0"); } }
    // left stick click toggles running
    if (want.get("b10") && !this.down.get("b10")) this.input.runToggle = !this.input.runToggle;
    // buttons and stick to actions
    const actions = new Set<Action>();
    for (const k of want.keys()) { const a = k[0] === "b" ? BUTTONS[Number(k.slice(1))] : k[0] === "s" ? (k.slice(1) as Action) : undefined; if (a) actions.add(a); }
    const before = new Set<Action>();
    for (const k of this.down.keys()) { const a = k[0] === "b" ? BUTTONS[Number(k.slice(1))] : k[0] === "s" ? (k.slice(1) as Action) : undefined; if (a) before.add(a); }
    for (const a of actions) {
      if (!before.has(a)) { this.input.press(a); this.heldFor.set(a, 0); this.used = true; markPad(); continue; }
      this.input.hold(a);
      if (!DIRS.includes(a)) continue;
      // held direction repeats, so menus and battle lists can be scrolled
      const t = (this.heldFor.get(a) ?? 0) + dt; this.heldFor.set(a, t);
      if (t > REPEAT_AFTER && Math.floor((t - REPEAT_AFTER) / REPEAT_EVERY) !== Math.floor((t - dt - REPEAT_AFTER) / REPEAT_EVERY)) this.input.repeat(a);
    }
    for (const a of before) if (!actions.has(a)) { this.input.release(a); this.heldFor.delete(a); }
    this.down = want;
  }

  private releaseAll(): void {
    for (const k of this.down.keys()) { const a = k[0] === "b" ? BUTTONS[Number(k.slice(1))] : k[0] === "s" ? (k.slice(1) as Action) : undefined; if (a) this.input.release(a); }
    if (this.down.get("click")) this.send("pointerup");
    this.down.clear(); this.heldFor.clear();
  }

  private send(type: "pointermove" | "pointerdown" | "pointerup"): void {
    const c = this.target(); if (!c) return;
    const r = c.getBoundingClientRect(), x = r.left + this.px, y = r.top + this.py;
    const ev = new PointerEvent(type, { clientX: x, clientY: y, screenX: x, screenY: y, pointerId: 9, pointerType: "mouse", isPrimary: true, button: 0, buttons: type === "pointerup" ? 0 : 1, bubbles: true, cancelable: true, composed: true });
    c.dispatchEvent(ev); // bubbles to the document and window, where Pixi listens for moves and releases
  }

  private drawPointer(): void {
    if (!this.pointer) {
      const d = document.createElement("div");
      d.setAttribute("aria-hidden", "true");
      Object.assign(d.style, { position: "fixed", left: "0", top: "0", width: "26px", height: "26px", marginLeft: "-13px", marginTop: "-13px", borderRadius: "50%", border: "3px solid #ffe39a", boxShadow: "0 0 0 2px #2a1a08, 0 0 12px #ffe39a", background: "rgba(255,227,154,0.25)", pointerEvents: "none", zIndex: "50", transition: "opacity .3s" });
      const dot = document.createElement("div"); Object.assign(dot.style, { position: "absolute", left: "9px", top: "9px", width: "4px", height: "4px", borderRadius: "2px", background: "#ffe39a" });
      d.appendChild(dot); document.body.appendChild(d); this.pointer = d;
    }
    const r = this.target()?.getBoundingClientRect();
    this.pointer.style.transform = `translate(${(r?.left ?? 0) + this.px}px, ${(r?.top ?? 0) + this.py}px)`;
  }

  /** A short note at the top of the screen. */
  private say(t: string): void {
    if (typeof document === "undefined") return;
    if (!this.hint) {
      const d = document.createElement("div");
      Object.assign(d.style, { position: "fixed", left: "50%", top: "5%", transform: "translateX(-50%)", maxWidth: "min(92vw, 620px)", padding: "10px 16px", borderRadius: "10px", background: "rgba(20,16,12,0.94)", border: "2px solid #e0c070", color: "#fff4dc", font: `${Math.max(15, Math.round(innerHeight / 45))}px Georgia, serif`, textAlign: "center", zIndex: "60", pointerEvents: "none", transition: "opacity .4s" });
      document.body.appendChild(d); this.hint = d;
    }
    this.hint.textContent = t; this.hint.style.opacity = "1";
    const h = this.hint; clearTimeout((h as unknown as { _t?: number })._t);
    (h as unknown as { _t?: number })._t = window.setTimeout(() => { h.style.opacity = "0"; }, 5000);
  }
}
