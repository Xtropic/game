// God Lee build: the hero slot ("rhea") and the bonded partner ("ash") wear Lee's and Charlee's looks, on the map
// and in battle. Paintings, when there are any, come from public-godlee/ instead. Does nothing in The Lull.
import { GODLEE } from "./edition";
import { BEAST, LOOKS } from "../art/people";
import { CAST, LOOK_TOP } from "../battle/art";
import { BODIES } from "../art/bodies";

/** Lee (from Mathew's photos, stylised): 13, ordinary height, spiky dirty-blond hair, blue-grey eyes, brown tweed flat cap,
 *  charcoal hoodie with a gold trim, dark trousers. */
export const LEE = { hair: "#b89660", hairLight: "#dcc08a", skin: "#f4d2b8", skinShade: "#d0a88e", coat: "#34343c", coatShade: "#24242a", accent: "#f2a630", legs: "#2c2e38", boots: "#1e1e24", cap: "#6a4a2c" };

/** Puddlebrook's people: bright, sunny colours (placeholders until the photos and portraits come). */
const TOWN: Record<string, Partial<typeof LEE> & { style?: "short" | "braid" | "bun" | "bald" | "cap"; beardStyle?: "full" | "moustache"; beard?: string; cap?: string }> = {
  jude: { hair: "#d8601e", hairLight: "#f0843a", coat: "#d02a2a", coatShade: "#a01e1e", accent: "#f0e060", legs: "#2a2e4a" },
  loughlan: { hair: "#c8a070", hairLight: "#e0c090", coat: "#f4f4f0", coatShade: "#d4d4cc", accent: "#8ac4e8", legs: "#f4f4f0", style: "cap", cap: "#8ac4e8" },
  // Orla and Daddy, from Mathew's photos (stylised): Orla long wavy blonde, Daddy short ginger, clean-shaven, bottle-green jacket
  mum: { hair: "#e8cf8e", hairLight: "#f6e6b8", coat: "#8ab0c8", coatShade: "#6a90a8", accent: "#ffffff", legs: "#3a4a5a", style: "braid" },
  dad: { hair: "#c8642a", hairLight: "#e08a48", coat: "#1e4a34", coatShade: "#143626", accent: "#f2f2ec", legs: "#22242a" },
  mayor: { hair: "#d8d8d0", hairLight: "#f0f0ea", coat: "#a02a40", coatShade: "#7a1e30", accent: "#f2c640", legs: "#2a2a34", beardStyle: "moustache", beard: "#e0e0d8", style: "bald" },
  baker: { hair: "#c8a070", hairLight: "#e0bc90", coat: "#f0e8d8", coatShade: "#c8beac", accent: "#e88a8a", legs: "#6a5a4a", style: "bun" },
  fisher: { hair: "#e8e8e4", hairLight: "#ffffff", coat: "#e0a030", coatShade: "#b07c20", accent: "#2a4a6a", legs: "#3a4a5a", beardStyle: "full", beard: "#f0f0ec", style: "cap", cap: "#2a4a6a" },
  mo: { hair: "#1a1412", hairLight: "#3a2e28", coat: "#f0a020", coatShade: "#c07c14", accent: "#6a2ac8", legs: "#3a3a5a", style: "braid" },
  pottle: { hair: "#2a2420", hairLight: "#4a3e36", coat: "#e8c428", coatShade: "#b8981c", accent: "#2a8a4a", legs: "#2a5a3a", style: "cap", cap: "#2a8a4a" },
  bertram: { hair: "#8a3a1a", hairLight: "#b05a2a", coat: "#2a8a8a", coatShade: "#1e6a6a", accent: "#f2d040", legs: "#3a2e28", beardStyle: "full", beard: "#8a3a1a", style: "bald" },
  kid: { hair: "#e8c060", hairLight: "#f8dc90", coat: "#e86aa0", coatShade: "#c04a80", accent: "#ffffff", legs: "#5a6aa0", style: "braid" },
};
const SKIN = { skin: "#f0caa8", skinShade: "#cc9e80", boots: "#2a2a30" };

export function applyEditionLooks(): void {
  if (!GODLEE) return;
  for (const [id, l] of Object.entries(TOWN)) LOOKS[id] = { ...LEE, ...SKIN, style: "short", ...l } as (typeof LOOKS)[string];
  Object.assign(BODIES, { jude: "small", loughlan: "small", mum: "slim", dad: "broad", mayor: "heavy", baker: "short", fisher: "average", mo: "small", kid: "small", pottle: "tall", bertram: "huge" });
  Object.assign(LOOKS.rhea, LEE, { style: "cap" });
  Object.assign(CAST.rhea, { skin: LEE.skin, skinS: LEE.skinShade, hair: LEE.hair, hairL: LEE.hairLight, coat: LEE.coat, coatS: LEE.coatShade,
    pants: LEE.legs, boot: LEE.boots, eye: "#5a86b0", style: "cap", cap: LEE.cap, scarf: LEE.accent, weapon: "none", lash: false });
  BODIES.rhea = "average";
  // God Lee: the same boy, cap blown off, hair gone gold and spiky, eyes lit (battle look "godlee", used while transformed)
  CAST.godlee = { ...CAST.rhea, style: "short", hair: "#ffd23a", hairL: "#fff4a8", eye: "#ffe680", scarf: "#fff4a8" };
  BODIES.godlee = "average";
  // Blaze and God Lee wear their own outfits (Draw Things paintings glspark/glblaze/glgod): gold-plated hoodie, ember coat and goggles, white-and-gold robe
  CAST.glspark = { ...CAST.godlee };
  CAST.glblaze = { ...CAST.godlee, coat: "#a8321a", coatS: "#7a2010", pants: "#8a2a14" };
  CAST.glgod = { ...CAST.godlee, hair: "#fff4c8", coat: "#f4ecd8", coatS: "#d8ccb0", pants: "#efe6d0", boot: "#e8dcc0" };
  BODIES.glspark = BODIES.glblaze = BODIES.glgod = "average";
  // the Gloom Armada: grey armour that drinks colour, a purple sash
  CAST.scout = { skin: "#e6c8b0", skinS: "#c4a48c", hair: "#2b2b30", hairL: "#4a4a52", coat: "#6a6e78", coatS: "#4e525a", pants: "#3a3c44", boot: "#1e1e24", eye: "#7a6a9a", style: "helm", scarf: "#6a3a9a", weapon: "staff", long: true };
  CAST.skarra = { skin: "#ecd2c0", skinS: "#c8ac98", hair: "#d8dce4", hairL: "#f4f6fa", coat: "#545862", coatS: "#3c4048", pants: "#2c2e36", boot: "#16161c", eye: "#8a5ac8", style: "braid", scarf: "#7a3ab0", weapon: "staff", long: true };
  BODIES.skarra = "tall";
  LOOK_TOP.scout = LOOK_TOP.warden; LOOK_TOP.skarra = Math.round((LOOK_TOP.warden ?? 51) * 1.08); LOOK_TOP.rhea = Math.round((LOOK_TOP.warden ?? 51) * 0.9); LOOK_TOP.godlee = LOOK_TOP.glspark = LOOK_TOP.glblaze = LOOK_TOP.glgod = LOOK_TOP.rhea;
  BEAST.ash = { body: "#e8bf6c", dark: "#c98f3e", light: "#fbf1dc", horn: "#b07a34" }; // Charlee (from his photo, golden in real life): golden coat, deeper gold floppy ears and back, white muzzle and paws
}

