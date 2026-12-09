// God Lee build: the hero slot ("rhea") and the bonded partner ("ash") wear Lee's and Charlee's looks, on the map
// and in battle. Paintings, when there are any, come from public-godlee/ instead. Does nothing in The Lull.
import { GODLEE } from "./edition";
import { BEAST, LOOKS } from "../art/people";
import { CAST, LOOK_TOP } from "../battle/art";
import { BODIES } from "../art/bodies";

/** Lee: an ordinary-sized kid (not the smallest; he just thinks first), messy brown hair, orange hoodie with a gold trim, blue jeans. (Until his photo says otherwise.) */
export const LEE = { hair: "#4a2e1c", hairLight: "#7a5232", skin: "#f0caa8", skinShade: "#cc9e80", coat: "#e8742a", coatShade: "#b85a1e", accent: "#f2c640", legs: "#3a5a8a", boots: "#2a2a30" };

/** Puddlebrook's people: bright, sunny colours (placeholders until the photos and portraits come). */
const TOWN: Record<string, Partial<typeof LEE> & { style?: "short" | "braid" | "bun" | "bald" | "cap"; beardStyle?: "full" | "moustache"; beard?: string; cap?: string }> = {
  jude: { hair: "#6a4428", hairLight: "#8e6040", coat: "#2a8a5a", coatShade: "#1e6a44", accent: "#f0e060", legs: "#3a4a6a" },
  loughlan: { hair: "#a8622a", hairLight: "#c88044", coat: "#c83a3a", coatShade: "#9a2a2a", accent: "#40a0e0", legs: "#4a4a5a", style: "cap", cap: "#2a6ac8" },
  mum: { hair: "#5a3420", hairLight: "#7a4a30", coat: "#7a5ab0", coatShade: "#5c4290", accent: "#f0d0e0", legs: "#4a3a5a", style: "bun" },
  dad: { hair: "#3a2818", hairLight: "#5a4028", coat: "#3a6aa0", coatShade: "#2a5080", accent: "#e8c060", legs: "#3a3a42", beardStyle: "full", beard: "#3a2818" },
  mayor: { hair: "#d8d8d0", hairLight: "#f0f0ea", coat: "#a02a40", coatShade: "#7a1e30", accent: "#f2c640", legs: "#2a2a34", beardStyle: "moustache", beard: "#e0e0d8", style: "bald" },
  baker: { hair: "#c8a070", hairLight: "#e0bc90", coat: "#f0e8d8", coatShade: "#c8beac", accent: "#e88a8a", legs: "#6a5a4a", style: "bun" },
  fisher: { hair: "#e8e8e4", hairLight: "#ffffff", coat: "#e0a030", coatShade: "#b07c20", accent: "#2a4a6a", legs: "#3a4a5a", beardStyle: "full", beard: "#f0f0ec", style: "cap", cap: "#2a4a6a" },
  mo: { hair: "#1a1412", hairLight: "#3a2e28", coat: "#f0a020", coatShade: "#c07c14", accent: "#6a2ac8", legs: "#3a3a5a", style: "braid" },
  pottle: { hair: "#2a2420", hairLight: "#4a3e36", coat: "#e8c428", coatShade: "#b8981c", accent: "#2a8a4a", legs: "#2a5a3a", style: "cap", cap: "#2a8a4a" },
  kid: { hair: "#e8c060", hairLight: "#f8dc90", coat: "#e86aa0", coatShade: "#c04a80", accent: "#ffffff", legs: "#5a6aa0", style: "braid" },
};
const SKIN = { skin: "#f0caa8", skinShade: "#cc9e80", boots: "#2a2a30" };

export function applyEditionLooks(): void {
  if (!GODLEE) return;
  for (const [id, l] of Object.entries(TOWN)) LOOKS[id] = { ...LEE, ...SKIN, style: "short", ...l } as (typeof LOOKS)[string];
  Object.assign(BODIES, { jude: "small", loughlan: "small", mum: "slim", dad: "broad", mayor: "heavy", baker: "short", fisher: "average", mo: "small", kid: "small", pottle: "tall" });
  Object.assign(LOOKS.rhea, LEE, { style: "short" });
  Object.assign(CAST.rhea, { skin: LEE.skin, skinS: LEE.skinShade, hair: LEE.hair, hairL: LEE.hairLight, coat: LEE.coat, coatS: LEE.coatShade,
    pants: LEE.legs, boot: LEE.boots, eye: "#4a7ab0", style: "short", scarf: LEE.accent, weapon: "none", lash: false });
  BODIES.rhea = "average";
  // God Lee: the same boy with his hair gone gold and his eyes lit (battle look "godlee", used while transformed)
  CAST.godlee = { ...CAST.rhea, hair: "#ffd23a", hairL: "#fff4a8", eye: "#ffe680", scarf: "#fff4a8" };
  BODIES.godlee = "average";
  // the Gloom Armada: grey armour that drinks colour, a purple sash
  CAST.scout = { skin: "#e6c8b0", skinS: "#c4a48c", hair: "#2b2b30", hairL: "#4a4a52", coat: "#6a6e78", coatS: "#4e525a", pants: "#3a3c44", boot: "#1e1e24", eye: "#7a6a9a", style: "helm", scarf: "#6a3a9a", weapon: "staff", long: true };
  CAST.skarra = { skin: "#ecd2c0", skinS: "#c8ac98", hair: "#d8dce4", hairL: "#f4f6fa", coat: "#545862", coatS: "#3c4048", pants: "#2c2e36", boot: "#16161c", eye: "#8a5ac8", style: "braid", scarf: "#7a3ab0", weapon: "staff", long: true };
  BODIES.skarra = "tall";
  LOOK_TOP.scout = LOOK_TOP.warden; LOOK_TOP.skarra = Math.round((LOOK_TOP.warden ?? 51) * 1.08); LOOK_TOP.rhea = Math.round((LOOK_TOP.warden ?? 51) * 0.9); LOOK_TOP.godlee = LOOK_TOP.rhea;
  BEAST.ash = { body: "#e0a858", dark: "#b07a3a", light: "#f6e2b8", horn: "#7a4a26" }; // Charlee on the flat map: golden, dark floppy ears
}

