// God Lee build: every Pixi text passes through skin() as it is set, so engine UI written for The Lull
// ("Rhea", "Ash", "Thornwick", "kith") reads in God Lee's words. Does nothing in The Lull.
import { Text } from "pixi.js";
import { GODLEE, skin } from "./edition";

export function skinAllText(): void {
  if (!GODLEE) return;
  const proto = Object.getPrototypeOf(Text.prototype) as object; // AbstractText, which owns the text accessor
  const d = Object.getOwnPropertyDescriptor(proto, "text");
  if (!d?.set || !d.get) return;
  const set = d.set;
  Object.defineProperty(proto, "text", { ...d, set(this: unknown, v: unknown) { set.call(this, typeof v === "string" ? skin(v) : v); } });
}
