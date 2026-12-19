// Pixel people for the explore view: a shared body recoloured per character, standing plus a 4-step walk, 4 facings.
import { drawRows, makeCanvas, pixelTexture } from "./pixel";
import { CanvasSource, Rectangle, Texture } from "pixi.js";
import { GODLEE } from "../edition/edition";
import { bodyOf, type BodyKind } from "./bodies";

export type Facing = "down" | "up" | "left" | "right";
export const FACINGS: Facing[] = ["down", "up", "left", "right"];

export interface Look {
  hair: string; hairLight: string; skin: string; skinShade: string; coat: string; coatShade: string; accent: string; legs: string; boots: string;
  /** Matches the portrait: short (default), braid, bun, bald or a knitted cap; a full beard or a moustache in `beard`'s colour. */
  style?: "short" | "braid" | "bun" | "bald" | "cap"; beardStyle?: "full" | "moustache"; beard?: string; cap?: string;
}

export const LOOKS: Record<string, Look> = {
  // minor speakers, each with their own look to match their portrait
  // recruits who join by their own side scenes (data/story/recruits.json), matching their portraits
  "mags": { hair: "#a8806a", hairLight: "#c8a088", skin: "#e8b498", skinShade: "#c08e74", coat: "#9a3a2a", coatShade: "#742c20", accent: "#e8e0d0", legs: "#4a3a30", boots: "#2a201a", style: "cap", cap: "#c8b088" },
  "merel": { hair: "#d8d0b8", hairLight: "#ece6d4", skin: "#f0d8c8", skinShade: "#c8b0a0", coat: "#2a2430", coatShade: "#1c1822", accent: "#b8b8c8", legs: "#2a2430", boots: "#141018", style: "braid" },
  "tess": { hair: "#2a1e18", hairLight: "#4a3628", skin: "#e0b896", skinShade: "#b89274", coat: "#6a6a6e", coatShade: "#505054", accent: "#c0302a", legs: "#4a4a4e", boots: "#2a2420", style: "cap", cap: "#8a7a6a" },
  "joss": { hair: "#b85a2a", hairLight: "#d47a44", skin: "#e0b494", skinShade: "#b88e72", coat: "#6a4a30", coatShade: "#4e3622", accent: "#c0302a", legs: "#3e342a", boots: "#241c16", beardStyle: "moustache", beard: "#b85a2a" },
  "teo": { hair: "#141012", hairLight: "#2e2a2c", skin: "#a87650", skinShade: "#865a38", coat: "#7a8a70", coatShade: "#5c6a54", accent: "#c8b080", legs: "#4a4a3e", boots: "#2a241c", style: "braid" },
  "isel": { hair: "#f0f0f4", hairLight: "#ffffff", skin: "#c49a78", skinShade: "#9e785a", coat: "#7ab0d8", coatShade: "#5a8eb6", accent: "#d8e4f0", legs: "#5a6a7a", boots: "#3a4450", style: "braid" },
  "dellan": { hair: "#141828", hairLight: "#2a3048", skin: "#c49a78", skinShade: "#9e785a", coat: "#c8b890", coatShade: "#a0906c", accent: "#e8e8e8", legs: "#5a5040", boots: "#2a241c", style: "braid" },
  "agathe": { hair: "#e0c0a8", hairLight: "#f0d4c0", skin: "#f0d8c4", skinShade: "#c8b0a0", coat: "#8a8a86", coatShade: "#6a6a66", accent: "#7ab0d8", legs: "#6a6a66", boots: "#3a3a36", style: "bald" },
  "harl": { hair: "#e8e8e4", hairLight: "#ffffff", skin: "#d8987a", skinShade: "#b0765a", coat: "#c8a040", coatShade: "#9a7a2c", accent: "#5a6a74", legs: "#3e4448", boots: "#24282a", beardStyle: "full", beard: "#f0f0ec" },
  "ysolde": { hair: "#3a2a22", hairLight: "#e8e4dc", skin: "#e8c8b0", skinShade: "#c0a088", coat: "#6a7a8a", coatShade: "#4e5c6a", accent: "#f0ece4", legs: "#4a4a48", boots: "#2a2a28", style: "braid" },
  "tavi": { hair: "#141012", hairLight: "#2e2a2c", skin: "#9a6840", skinShade: "#784e2c", coat: "#b08850", coatShade: "#8a6a3c", accent: "#e8dcc0", legs: "#5a4430", boots: "#3a2a1c", style: "braid" },
  "pim": { hair: "#e0b840", hairLight: "#f0d470", skin: "#f0d0b4", skinShade: "#c8a88e", coat: "#2a8a88", coatShade: "#1e6a68", accent: "#e04a6a", legs: "#3a4448", boots: "#24282a", beardStyle: "moustache", beard: "#d0a830" },
  "grue": { hair: "#e8e0d4", hairLight: "#fff8ec", skin: "#d8b49a", skinShade: "#b08e76", coat: "#7a5a3a", coatShade: "#5c4228", accent: "#c8b060", legs: "#4a3e30", boots: "#2a221a", style: "bald" },
  "mirela": { hair: "#d8d8e0", hairLight: "#f0f0f8", skin: "#e4c2a8", skinShade: "#bc9c84", coat: "#2a3a7a", coatShade: "#1e2a5c", accent: "#e8d070", legs: "#3a3a4a", boots: "#22222a" },
  "teodric": { hair: "#141218", hairLight: "#2e2a34", skin: "#eed8c8", skinShade: "#c6b0a0", coat: "#6a2a5a", coatShade: "#4e1e42", accent: "#e8e0d0", legs: "#2a2228", boots: "#181418", beardStyle: "moustache", beard: "#141218" },
  "bee": { hair: "#1e1612", hairLight: "#3a2e26", skin: "#9a6a48", skinShade: "#784e32", coat: "#3a7ac8", coatShade: "#2a5ea0", accent: "#e8c040", legs: "#4a5a6a", boots: "#2a2a2a", style: "bun" },
  "hobb": { hair: "#a8a8a4", hairLight: "#c8c8c4", skin: "#e0a888", skinShade: "#b8866a", coat: "#7a5a8a", coatShade: "#5c446a", accent: "#e8e0d0", legs: "#4a4038", boots: "#2a221c", style: "cap", cap: "#6a5a4a" },
  "wick": { hair: "#c8a060", hairLight: "#e0bc80", skin: "#e0a080", skinShade: "#b87e62", coat: "#3a6a9a", coatShade: "#2a5078", accent: "#4a7aa0", legs: "#3a4048", boots: "#22262a", beardStyle: "full", beard: "#b89050" },
  "lanto": { hair: "#141012", hairLight: "#2e2a2c", skin: "#c8a07a", skinShade: "#a07c5a", coat: "#2e5a34", coatShade: "#224426", accent: "#8a6a40", legs: "#2e3a2e", boots: "#1e1a16" },
  "rafe": { hair: "#2a1e16", hairLight: "#4a3626", skin: "#d8a888", skinShade: "#b0846a", coat: "#2e5a34", coatShade: "#224426", accent: "#9a9a9a", legs: "#3a3028", boots: "#221a14" },
  "juno": { hair: "#141012", hairLight: "#2e2a2c", skin: "#7a4e30", skinShade: "#5c3820", coat: "#c86a2a", coatShade: "#9a5020", accent: "#6a4a30", legs: "#4a3a2c", boots: "#2a1e14", style: "cap", cap: "#6a4a30" },
  "yew": { hair: "#2a2420", hairLight: "#8a8480", skin: "#c09a74", skinShade: "#9a7856", coat: "#4a7a40", coatShade: "#365c2e", accent: "#a08a5a", legs: "#3a4030", boots: "#22261c", style: "braid" },
  "edda": { hair: "#9a4a24", hairLight: "#ba6a3a", skin: "#ecbc9e", skinShade: "#c4967a", coat: "#5a8a44", coatShade: "#446a32", accent: "#c8b080", legs: "#3e4a32", boots: "#26221a", style: "braid" },
  "tully": { hair: "#e06a2a", hairLight: "#f08a44", skin: "#f0c4a4", skinShade: "#c89e80", coat: "#5a3a24", coatShade: "#42281a", accent: "#c0302a", legs: "#3a2e24", boots: "#201812", style: "bald", beardStyle: "full", beard: "#e06a2a" },
  "greet": { hair: "#7a6a5a", hairLight: "#9a8a78", skin: "#e8c4a6", skinShade: "#c09e84", coat: "#5a7aa8", coatShade: "#445e84", accent: "#d8d0c0", legs: "#4a4a50", boots: "#2a2a2e", style: "cap", cap: "#d8d0c0" },
  "severin": { hair: "#1a1a1e", hairLight: "#8a8a8e", skin: "#ecd8c8", skinShade: "#c4b0a0", coat: "#1e1e22", coatShade: "#141416", accent: "#c8c8d0", legs: "#1e1e22", boots: "#0e0e10" },
  "dunstan": { hair: "#8a8884", hairLight: "#aaa8a4", skin: "#c89a7a", skinShade: "#a07a5c", coat: "#6a6a62", coatShade: "#504e48", accent: "#e8c040", legs: "#3a3a36", boots: "#1e1e1c", style: "cap", cap: "#4a4a44", beardStyle: "full", beard: "#8a8884" },
  "pollard": { hair: "#e8a888", hairLight: "#f0bca0", skin: "#e0a080", skinShade: "#b87e62", coat: "#2a8a7a", coatShade: "#1e6a5c", accent: "#f0f0e8", legs: "#3a3a34", boots: "#22221e", style: "bald", beardStyle: "moustache", beard: "#1a1614" },
  "wystan": { hair: "#6a4a2e", hairLight: "#8a6a48", skin: "#d4a47c", skinShade: "#ac805e", coat: "#8a9098", coatShade: "#6a7078", accent: "#5a5e64", legs: "#5a5e64", boots: "#2a2c30" },
  "cass": { hair: "#2a2420", hairLight: "#4a3e36", skin: "#f0dccc", skinShade: "#c8b4a4", coat: "#8a8a86", coatShade: "#6a6a66", accent: "#e8a840", legs: "#6a6a66", boots: "#3a3a36", style: "cap", cap: "#8a8a86" },
  "kel": { hair: "#d8c8a0", hairLight: "#ece0c0", skin: "#6a4228", skinShade: "#4e2e1a", coat: "#2a9a88", coatShade: "#1e7a6a", accent: "#f0e8d8", legs: "#2a4a48", boots: "#1a2a28", style: "braid" },
  "jessamy": { hair: "#101012", hairLight: "#2a2a2e", skin: "#c49068", skinShade: "#9c6e4c", coat: "#d8a830", coatShade: "#ac8424", accent: "#f0f0ec", legs: "#5a4a34", boots: "#2e261a", style: "bun" },
  "senne": { hair: "#6a5a4a", hairLight: "#c8c8c4", skin: "#9a6840", skinShade: "#784e2c", coat: "#e8902a", coatShade: "#bc7020", accent: "#c0302a", legs: "#5a4430", boots: "#3a2a1c", style: "bald", beardStyle: "full", beard: "#d0d0cc" },
  "linnet": { hair: "#d88a5a", hairLight: "#eaa878", skin: "#f0cdb0", skinShade: "#c8a68e", coat: "#8aa07a", coatShade: "#6a7e5c", accent: "#e8e0d0", legs: "#4a4a40", boots: "#2a2a24", style: "bun" },
  "thal": { hair: "#9a9aa8", hairLight: "#c8c8d4", skin: "#f0dccc", skinShade: "#c8b4a4", coat: "#4a3a6a", coatShade: "#36284e", accent: "#c87a3a", legs: "#2e2a3a", boots: "#1a1822" },
  // the Long Road: recruits met in Hollin (matching their portraits)
  "kit": { hair: "#7a4424", hairLight: "#9a6440", skin: "#d8a47c", skinShade: "#b0825e", coat: "#c0583a", coatShade: "#8e3f29", accent: "#d8b040", legs: "#3a3430", boots: "#5a3a22" },
  "gil": { hair: "#d8c070", hairLight: "#e8d898", skin: "#ecc8a8", skinShade: "#c0a086", coat: "#c8a030", coatShade: "#957622", accent: "#6a6a4a", legs: "#4a4030", boots: "#3a2a1a" },
  "perrine": { hair: "#2a1e18", hairLight: "#4a3a30", skin: "#c89a72", skinShade: "#a07b5b", coat: "#8a1e24", coatShade: "#64151a", accent: "#e0d0b0", legs: "#2a2420", boots: "#1a1410", style: "bun" },
  // the Long Road: recruits met on the way, matching their portraits
  "annet": { hair: "#141418", hairLight: "#2a4a8a", skin: "#e0bc9a", skinShade: "#b3967b", coat: "#5a3a5a", coatShade: "#432b43", accent: "#f0ece4", legs: "#2a2420", boots: "#1a1410" },
  "gully": { hair: "#3a2a1a", hairLight: "#5a4a3a", skin: "#c8946a", skinShade: "#a07453", coat: "#2e4a6a", coatShade: "#22374f", accent: "#d8b040", legs: "#3a3430", boots: "#221a14", style: "cap", cap: "#3a3028" },
  "rue": { hair: "#2a2a2e", hairLight: "#9a9aa0", skin: "#c89a72", skinShade: "#a07b5b", coat: "#2a4a8a", coatShade: "#1f3767", accent: "#c02a2a", legs: "#2a2420", boots: "#1a1410", style: "cap", cap: "#c02a2a" },
  "fairweather": { hair: "#e8e4dc", hairLight: "#f0ece6", skin: "#ecb898", skinShade: "#bc9278", coat: "#6a5a3a", coatShade: "#4f432b", accent: "#c8a060", legs: "#3a3430", boots: "#221a14", style: "cap", cap: "#4a3a2a", beardStyle: "moustache", beard: "#e8e4dc" },
  "gerd": { hair: "#7a7a78", hairLight: "#9a9a98", skin: "#d8b090", skinShade: "#ac8c73", coat: "#6a5a4a", coatShade: "#4f4337", accent: "#e0d8c8", legs: "#3a3430", boots: "#221a14", style: "bald", beardStyle: "full", beard: "#8a8a88" },
  "arvo": { hair: "#8a6a4a", hairLight: "#a88a6a", skin: "#ecc8a8", skinShade: "#bca086", coat: "#5a5a4a", coatShade: "#434337", accent: "#c8c0b0", legs: "#3a3430", boots: "#221a14" },
  "brede": { hair: "#141414", hairLight: "#3a3a3a", skin: "#ecc8b0", skinShade: "#bca08c", coat: "#a02a2a", coatShade: "#781f1f", accent: "#7a7a70", legs: "#4a4a44", boots: "#2a221a", style: "braid" },
  "abel": { hair: "#ece8e0", hairLight: "#f4f2ee", skin: "#c8946a", skinShade: "#a07453", coat: "#b02a2a", coatShade: "#841f1f", accent: "#d8b040", legs: "#3a3430", boots: "#221a14", beardStyle: "moustache", beard: "#ece8e0" },
  "aurel": { hair: "#8a8a88", hairLight: "#aaaaa8", skin: "#e0c0a0", skinShade: "#b39a80", coat: "#1a1a1e", coatShade: "#131316", accent: "#f0ece4", legs: "#2a2420", boots: "#1a1410" },
  "sigrun": { hair: "#e8d090", hairLight: "#f4e4b8", skin: "#f0d0b8", skinShade: "#c0a693", coat: "#3a5a9a", coatShade: "#2b4374", accent: "#c8d0e0", legs: "#8a9aaa", boots: "#4a5260", style: "braid" },
  "ilse": { hair: "#141414", hairLight: "#3a3a3a", skin: "#7a5038", skinShade: "#5c3c2a", coat: "#1e2e5a", coatShade: "#162243", accent: "#f0ece4", legs: "#2a2420", boots: "#1a1410" },
  "ottilie": { hair: "#141414", hairLight: "#3a3a3a", skin: "#b88a62", skinShade: "#90694a", coat: "#1e2e6a", coatShade: "#16224f", accent: "#d8b040", legs: "#2a2a3a", boots: "#1a1410", style: "braid" },
  "vela": { hair: "#ece4c8", hairLight: "#f4eedc", skin: "#c89a72", skinShade: "#a07b5b", coat: "#2a2a2e", coatShade: "#1f1f22", accent: "#8a8a90", legs: "#2a2420", boots: "#1a1410" },
  "kesh": { hair: "#141414", hairLight: "#2a2a2a", skin: "#6a4a32", skinShade: "#503826", coat: "#5a3a22", coatShade: "#432b19", accent: "#a8a8a0", legs: "#3a3430", boots: "#221a14", style: "bald" },
  "imari": { hair: "#141414", hairLight: "#2a2a2a", skin: "#6a4632", skinShade: "#503526", coat: "#2a3a8a", coatShade: "#1f2b67", accent: "#c8c8d0", legs: "#2a2a4a", boots: "#1a1410", style: "bun" },
  "nadra": { hair: "#141414", hairLight: "#2a2a2a", skin: "#a8744e", skinShade: "#86593b", coat: "#c8b080", coatShade: "#968460", accent: "#6a4a2a", legs: "#5a4a3a", boots: "#3a2a1a", style: "cap", cap: "#d8c8a0" },
  "rashid": { hair: "#141414", hairLight: "#2a2a2a", skin: "#b07a50", skinShade: "#8a5e3c", coat: "#c8b080", coatShade: "#968460", accent: "#d8a020", legs: "#5a4a3a", boots: "#3a2a1a", beardStyle: "full", beard: "#1a1414" },
  "khalis": { hair: "#141414", hairLight: "#2a2a2a", skin: "#b07a50", skinShade: "#8a5e3c", coat: "#a01e24", coatShade: "#78161b", accent: "#d8a020", legs: "#3a2a2a", boots: "#1a1410", beardStyle: "moustache", beard: "#141414" },
  "odile": { hair: "#141414", hairLight: "#2a2a2a", skin: "#8a5a3a", skinShade: "#6a442c", coat: "#b01e2a", coatShade: "#84161f", accent: "#d8b040", legs: "#5a2a2a", boots: "#3a1a1a", style: "bun" },
  "esme": { hair: "#c0602a", hairLight: "#d88a5a", skin: "#f4dcc8", skinShade: "#c4b0a0", coat: "#e8dcd0", coatShade: "#c8b0b0", accent: "#d88a9a", legs: "#c8b8b0", boots: "#6a4a3a" },
  "aldous": { hair: "#8a3e1e", hairLight: "#a85e3e", skin: "#ecd4bc", skinShade: "#bca996", coat: "#2a3a2a", coatShade: "#1f2b1f", accent: "#d8b040", legs: "#2a2420", boots: "#1a1410" },
  "nurse": { hair: "#c8b890", hairLight: "#d5c9ab", skin: "#e8c4a4", skinShade: "#b99c83", coat: "#4a6a7a", coatShade: "#374f5b", accent: "#e8e0d0", legs: "#3a3430", boots: "#221a14", style: "bun" },
  "child": { hair: "#3a2618", hairLight: "#6b5c51", skin: "#c8a07a", skinShade: "#a08061", coat: "#8a8a7a", coatShade: "#67675b", accent: "#5a5a50", legs: "#3a3430", boots: "#221a14" },
  "rider": { hair: "#2a1e18", hairLight: "#5f5651", skin: "#d8a882", skinShade: "#ac8668", coat: "#7a5232", coatShade: "#5b3d25", accent: "#3a6a3a", legs: "#3a3430", boots: "#221a14", style: "cap", cap: "#5a3a22" },
  "carter": { hair: "#6a4428", hairLight: "#8f725d", skin: "#d89a78", skinShade: "#ac7b60", coat: "#a08a5a", coatShade: "#786743", accent: "#8a3a2a", legs: "#3a3430", boots: "#221a14", style: "cap", cap: "#5a4a3a" },
  "innkeeper": { hair: "#8a8278", hairLight: "#a7a199", skin: "#dcb090", skinShade: "#b08c73", coat: "#6a4a32", coatShade: "#4f3725", accent: "#e8e0cc", legs: "#3a3430", boots: "#221a14", style: "bald" },
  "factor": { hair: "#9a948a", hairLight: "#b3aea7", skin: "#e0bc9a", skinShade: "#b3967b", coat: "#3e5268", coatShade: "#2e3d4e", accent: "#c9a86a", legs: "#3a3430", boots: "#221a14" },
  "smuggler": { hair: "#1e1a18", hairLight: "#565351", skin: "#a87450", skinShade: "#865c40", coat: "#9a7a3a", coatShade: "#735b2b", accent: "#e0d4b8", legs: "#3a3430", boots: "#221a14", beardStyle: "moustache", beard: "#1e1a18" },
  "davin": { hair: "#e8e4dc", hairLight: "#edeae4", skin: "#dcb090", skinShade: "#b08c73", coat: "#a03a2a", coatShade: "#782b1f", accent: "#e8dcc0", legs: "#3a3430", boots: "#221a14", beardStyle: "full", beard: "#e8e4dc" },
  "warden2": { hair: "#1a1a1a", hairLight: "#535353", skin: "#d8b090", skinShade: "#ac8c73", coat: "#6e757b", coatShade: "#52575c", accent: "#2a2d30", legs: "#3a3430", boots: "#221a14" },
  "runner": { hair: "#8a6a3a", hairLight: "#a78f6b", skin: "#e8c4a0", skinShade: "#b99c80", coat: "#7d6aa0", coatShade: "#5d4f78", accent: "#c9b98a", legs: "#3a3430", boots: "#221a14" },
  "camprunner": { hair: "#1a1410", hairLight: "#534e4b", skin: "#c08a62", skinShade: "#996e4e", coat: "#6a4e34", coatShade: "#4f3a27", accent: "#3e7a4a", legs: "#3a3430", boots: "#221a14", style: "braid" },
  "hm-gatherer": { hair: "#4a3424", hairLight: "#77665a", skin: "#d4a886", skinShade: "#a9866b", coat: "#5a6a3a", coatShade: "#434f2b", accent: "#c8b080", legs: "#3a3430", boots: "#221a14", style: "cap", cap: "#b05a2a" },
  "hm-widow": { hair: "#8a7a6a", hairLight: "#a79b8f", skin: "#e8c4a4", skinShade: "#b99c83", coat: "#7a4a6a", coatShade: "#5b374f", accent: "#e0d0b0", legs: "#3a3430", boots: "#221a14", style: "bun" },
  "hm-boy": { hair: "#2a1e16", hairLight: "#5f5650", skin: "#c89a72", skinShade: "#a07b5b", coat: "#3a5aa0", coatShade: "#2b4378", accent: "#c0a060", legs: "#3a3430", boots: "#221a14" },
  "ds-keeper": { hair: "#5a5550", hairLight: "#837f7b", skin: "#d0a07a", skinShade: "#a68061", coat: "#6a4a2e", coatShade: "#4f3722", accent: "#3a2a1e", legs: "#3a3430", boots: "#221a14", style: "bald", beardStyle: "full", beard: "#8a847c" },
  "ds-seller": { hair: "#c07a3a", hairLight: "#cf9b6b", skin: "#ecc8a8", skinShade: "#bca086", coat: "#2e7070", coatShade: "#225454", accent: "#e0c8a0", legs: "#3a3430", boots: "#221a14", style: "braid" },
  "ds-girl": { hair: "#d0884a", hairLight: "#dba577", skin: "#ecc8a8", skinShade: "#bca086", coat: "#b04a3a", coatShade: "#84372b", accent: "#e0d0a8", legs: "#3a3430", boots: "#221a14" },
  "mf-herder": { hair: "#1e1a18", hairLight: "#565351", skin: "#a87450", skinShade: "#865c40", coat: "#b08a3a", coatShade: "#84672b", accent: "#5a4a30", legs: "#3a3430", boots: "#221a14", beardStyle: "moustache", beard: "#2a2420" },
  "mf-old": { hair: "#e0dcd4", hairLight: "#e7e4de", skin: "#dcb090", skinShade: "#b08c73", coat: "#7a2e2e", coatShade: "#5b2222", accent: "#c8b890", legs: "#3a3430", boots: "#221a14", beardStyle: "full", beard: "#e0dcd4" },
  "kr-smith": { hair: "#2a2420", hairLight: "#5f5a57", skin: "#c89068", skinShade: "#a07353", coat: "#4a3a30", coatShade: "#372b24", accent: "#7a5a3a", legs: "#3a3430", boots: "#221a14", style: "bald", beardStyle: "full", beard: "#1e1a18" },
  "kr-mother": { hair: "#7a3a2a", hairLight: "#9b6b5f", skin: "#e8c4a4", skinShade: "#b99c83", coat: "#b07a7a", coatShade: "#845b5b", accent: "#e0d0b0", legs: "#3a3430", boots: "#221a14", style: "bun" },
  "kr-ferry": { hair: "#141414", hairLight: "#4e4e4e", skin: "#d4a07a", skinShade: "#a98061", coat: "#2e5a3a", coatShade: "#22432b", accent: "#c9a86a", legs: "#3a3430", boots: "#221a14" },
  "rb-ropemaker": { hair: "#a89a7a", hairLight: "#bdb39b", skin: "#e8c8a8", skinShade: "#b9a086", coat: "#3a5a5a", coatShade: "#2b4343", accent: "#b84a3a", legs: "#3a3430", boots: "#221a14", style: "braid" },
  "rb-girl": { hair: "#5a3a22", hairLight: "#836b59", skin: "#e0bb94", skinShade: "#b39576", coat: "#8a5ab0", coatShade: "#674384", accent: "#c9b98a", legs: "#3a3430", boots: "#221a14" },
  "rb-lookout": { hair: "#141010", hairLight: "#4e4b4b", skin: "#8a5a3a", skinShade: "#6e482e", coat: "#2e3e6a", coatShade: "#222e4f", accent: "#c0a060", legs: "#3a3430", boots: "#221a14" },
  "wb-miller": { hair: "#c8c0b0", hairLight: "#d5cfc3", skin: "#e0b090", skinShade: "#b38c73", coat: "#8a6a48", coatShade: "#674f36", accent: "#f0ece0", legs: "#3a3430", boots: "#221a14", style: "bald", beardStyle: "full", beard: "#c8c0b0" },
  "wb-fisher": { hair: "#1e1a18", hairLight: "#565351", skin: "#b07a54", skinShade: "#8c6143", coat: "#5a4a2e", coatShade: "#433722", accent: "#3a5a6a", legs: "#3a3430", boots: "#221a14", style: "cap", cap: "#2a3a4a", beardStyle: "moustache", beard: "#1e1a18" },
  "wb-child": { hair: "#2a1a10", hairLight: "#5f534b", skin: "#e0b890", skinShade: "#b39373", coat: "#9a9a8a", coatShade: "#737367", accent: "#5a5a50", legs: "#3a3430", boots: "#221a14" },
  "dh-host": { hair: "#e0dcd4", hairLight: "#e7e4de", skin: "#dcb090", skinShade: "#b08c73", coat: "#7a2a3a", coatShade: "#5b1f2b", accent: "#e8dcc0", legs: "#3a3430", boots: "#221a14", beardStyle: "full", beard: "#e0dcd4" },
  "dh-drover": { hair: "#141414", hairLight: "#4e4e4e", skin: "#c88a5a", skinShade: "#a06e48", coat: "#8a6a4a", coatShade: "#674f37", accent: "#e0d0b0", legs: "#3a3430", boots: "#221a14", style: "cap", cap: "#2a3a6a" },
  "lb-keeper": { hair: "#c8b890", hairLight: "#d5c9ab", skin: "#e8c8a8", skinShade: "#b9a086", coat: "#2e6060", coatShade: "#224848", accent: "#d0c090", legs: "#3a3430", boots: "#221a14", style: "braid" },
  "lb-farmer": { hair: "#6a4428", hairLight: "#8f725d", skin: "#e0b48e", skinShade: "#b39071", coat: "#8a6a8a", coatShade: "#674f67", accent: "#e0d0b0", legs: "#3a3430", boots: "#221a14", style: "bun" },
  "lb-boy": { hair: "#9a7a4a", hairLight: "#b39b77", skin: "#ecc8a8", skinShade: "#bca086", coat: "#6a4a9a", coatShade: "#4f3773", accent: "#c9b98a", legs: "#3a3430", boots: "#221a14" },
  "woman": { hair: "#d8c8a0", hairLight: "#e1d5b7", skin: "#ecc8a8", skinShade: "#bca086", coat: "#4a6a7a", coatShade: "#374f5b", accent: "#e0d0b8", legs: "#3a3430", boots: "#221a14", style: "bun" },
  rhea: { hair: "#3a2418", hairLight: "#5c3a26", skin: "#e8c0a0", skinShade: "#c09272", coat: "#8e7a5c", coatShade: "#6e5c44", accent: "#c0262a", legs: "#3b2e26", boots: "#221a15", style: "braid" },
  warden: { hair: "#2b2b2b", hairLight: "#8e959b", skin: "#e0b896", skinShade: "#b88e6c", coat: "#7c8389", coatShade: "#5c6268", accent: "#3a3d40", legs: "#3a3d40", boots: "#1e1e1e" },
  elder: { hair: "#dcd6ca", hairLight: "#b9b2a4", skin: "#d7ad88", skinShade: "#ae8462", coat: "#6d5f4e", coatShade: "#504538", accent: "#7a5a48", legs: "#3e352c", boots: "#2a221c" },
  elder2: { hair: "#9a948a", hairLight: "#bdb6aa", skin: "#d4a882", skinShade: "#a87e5e", coat: "#4a5a6a", coatShade: "#38444f", accent: "#7a6a58", legs: "#3e352c", boots: "#2a221c" },
  corran: { hair: "#2a221c", hairLight: "#463a30", skin: "#dcb38e", skinShade: "#b0886a", coat: "#5d6266", coatShade: "#44484b", accent: "#3a3e42", legs: "#2f3235", boots: "#1c1c1c" },
  tamsin: { hair: "#1a1512", hairLight: "#3a3029", skin: "#c99f7a", skinShade: "#a07a58", coat: "#5a6a2e", coatShade: "#444f22", accent: "#a88a5a", legs: "#2e3a33", boots: "#1f1a16", style: "bun" },
  halloran: { hair: "#9a9a98", hairLight: "#c8c8c6", skin: "#cfa985", skinShade: "#a6805f", coat: "#26282c", coatShade: "#1a1c20", accent: "#9a2a24", legs: "#222428", boots: "#121214", beardStyle: "moustache", beard: "#8a8a88" },
  lisle: { hair: "#6a4a32", hairLight: "#8a6648", skin: "#e8c4a4", skinShade: "#c09c80", coat: "#e4e0d8", coatShade: "#bab4a8", accent: "#d0ccc2", legs: "#4a4540", boots: "#2a2622", style: "bun" },
  finch: { hair: "#8a5a26", hairLight: "#b07a38", skin: "#e8c39c", skinShade: "#c09772", coat: "#c09a3a", coatShade: "#9a7a2a", accent: "#e8dcc0", legs: "#4a3a2a", boots: "#2a2018" },
  kid: { hair: "#4a3020", hairLight: "#6a4630", skin: "#e0bb94", skinShade: "#b8916c", coat: "#7d6aa0", coatShade: "#5f4f80", accent: "#c9b98a", legs: "#3e352c", boots: "#2a221c" },
  kid2: { hair: "#c0904a", hairLight: "#d8aa62", skin: "#e8c8a8", skinShade: "#c0a080", coat: "#a05a4a", coatShade: "#7e4538", accent: "#e0d0a8", legs: "#3e352c", boots: "#2a221c" },
  // the prologue's named villagers, matched to their portraits
  maren: { hair: "#e0dcd4", hairLight: "#f4f0ea", skin: "#e6c4a4", skinShade: "#c29c7c", coat: "#8a3e22", coatShade: "#6a2e18", accent: "#2e2a2a", legs: "#3e352c", boots: "#2a221c", style: "bun" },
  rook: { hair: "#c8c4bc", hairLight: "#e8e4dc", skin: "#d4a882", skinShade: "#a87e5e", coat: "#5e4632", coatShade: "#463424", accent: "#4a3a2c", legs: "#3e352c", boots: "#2a221c", style: "bald", beardStyle: "full", beard: "#e8e4dc" },
  oda: { hair: "#e8e4dc", hairLight: "#ffffff", skin: "#a87450", skinShade: "#86583a", coat: "#5a4838", coatShade: "#44362a", accent: "#7a6a52", legs: "#3e352c", boots: "#2a221c", style: "braid" },
  pell: { hair: "#c8a868", hairLight: "#e0c488", skin: "#e8c8a8", skinShade: "#c0a080", coat: "#7a7870", coatShade: "#5e5c56", accent: "#8a8880", legs: "#3e3a34", boots: "#2a221c" },
  sela: { hair: "#2a201a", hairLight: "#443428", skin: "#e8c8a8", skinShade: "#c0a080", coat: "#6a4a30", coatShade: "#4e3624", accent: "#7a5a3a", legs: "#3e352c", boots: "#2a221c" },
  // Hessa, the pilgrim from Millbridge: eight lull rings, a town coat, her hair pinned up
  hessa: { hair: "#6a4a3a", hairLight: "#8a6a52", skin: "#e2bc9a", skinShade: "#ba9476", coat: "#5a6a7a", coatShade: "#44505e", accent: "#a89a80", legs: "#3a3a3a", boots: "#222", style: "bun" },
  // Act I
  brannoc: { hair: "#6a6560", hairLight: "#8a8580", skin: "#d4a888", skinShade: "#ac8466", coat: "#4e5236", coatShade: "#3a3e28", accent: "#4a3e30", legs: "#3a3028", boots: "#221a14", style: "bald", beardStyle: "full", beard: "#8a8580" },
  // Lieutenant Varro: tall, close-cropped grey-streaked hair, the Commons green coat with a red collar
  varro: { hair: "#4a4440", hairLight: "#8a8480", skin: "#c89a74", skinShade: "#a07656", coat: "#2e4a34", coatShade: "#223828", accent: "#a83a2a", legs: "#2a2e2a", boots: "#1a1614" },
  kane: { hair: "#3e3c3a", hairLight: "#8a8886", skin: "#d8b08a", skinShade: "#b08866", coat: "#2e4434", coatShade: "#22332a", accent: "#9a2a24", legs: "#2a2e2a", boots: "#1a1614", beardStyle: "full", beard: "#3e3c3a" },
  ketti: { hair: "#8a3a1e", hairLight: "#b4562e", skin: "#f0cfb2", skinShade: "#d2a88a", coat: "#5a5a36", coatShade: "#44442a", accent: "#9a8a6a", legs: "#3a3228", boots: "#241c16", style: "braid" },
  ferris: { hair: "#1e1a18", hairLight: "#3a3430", skin: "#d8aa80", skinShade: "#b08460", coat: "#3e5a32", coatShade: "#2e4426", accent: "#5a6a3a", legs: "#3a3a2a", boots: "#24221a", style: "cap", cap: "#4a5a34" },
  oren: { hair: "#7a746c", hairLight: "#9a948a", skin: "#d0a884", skinShade: "#a88262", coat: "#3e5274", coatShade: "#2e3e58", accent: "#2a2420", legs: "#4a4238", boots: "#2a241e", beardStyle: "full", beard: "#8a847a" },
  folk: { hair: "#5a3a2a", hairLight: "#7a5a42", skin: "#dcb090", skinShade: "#b48a6c", coat: "#7a6a4a", coatShade: "#5e5038", accent: "#d8ccb0", legs: "#4a3e30", boots: "#2a221a" },
  folk2: { hair: "#c8b890", hairLight: "#e0d4b0", skin: "#e8c4a4", skinShade: "#c09c80", coat: "#4a6a7a", coatShade: "#38525e", accent: "#a84a3a", legs: "#3a3a3a", boots: "#222" },
  reeve: { hair: "#3a3a3a", hairLight: "#5a5a5a", skin: "#d4aa86", skinShade: "#ac8464", coat: "#2a3a5a", coatShade: "#1e2a44", accent: "#c9a86a", legs: "#2a2a30", boots: "#18181c" },
  soldier: { hair: "#4a3020", hairLight: "#6a4630", skin: "#d8b08c", skinShade: "#b08866", coat: "#6a4a3a", coatShade: "#4e362a", accent: "#7a2a2a", legs: "#3a3028", boots: "#221a14" },
  cartwarden: { hair: "#2b2b2b", hairLight: "#8e959b", skin: "#e0b896", skinShade: "#b88e6c", coat: "#6a7076", coatShade: "#4c5258", accent: "#8a2a24", legs: "#34373a", boots: "#1a1a1a" },
  // townsfolk of the open towns (tools/world/towns.py)
  vil1: { hair: "#4a3424", hairLight: "#6a4c34", skin: "#d4a886", skinShade: "#ac8264", coat: "#5a6a3a", coatShade: "#44502c", accent: "#c8b080", legs: "#3a3428", boots: "#241c16", style: "cap", cap: "#8a4a2a" },
  vil2: { hair: "#7a5a3a", hairLight: "#9a7a52", skin: "#e8c4a4", skinShade: "#c09c80", coat: "#8a5a6a", coatShade: "#6a4452", accent: "#e0d0b0", legs: "#3e3430", boots: "#241c16", style: "bun" },
  vil3: { hair: "#2a1e16", hairLight: "#4a3626", skin: "#b88a62", skinShade: "#94684a", coat: "#4a5a7a", coatShade: "#38445e", accent: "#c0a060", legs: "#34302a", boots: "#201812" },
  vil4: { hair: "#5a5550", hairLight: "#7a7570", skin: "#d0a07a", skinShade: "#a87c5a", coat: "#6a4a2e", coatShade: "#4e3622", accent: "#3a2a1e", legs: "#3a3028", boots: "#1e1610", style: "bald", beardStyle: "full", beard: "#6a645e" },
  vil5: { hair: "#a87a3a", hairLight: "#c89a52", skin: "#e8c8a8", skinShade: "#c0a080", coat: "#3a5a5a", coatShade: "#2a4444", accent: "#b84a3a", legs: "#3a3a34", boots: "#221a14", style: "braid" },
  vil6: { hair: "#1e1a18", hairLight: "#3a3430", skin: "#a87450", skinShade: "#86583a", coat: "#7a6a4a", coatShade: "#5e5038", accent: "#d8ccb0", legs: "#3e352c", boots: "#221a14", beardStyle: "moustache", beard: "#1e1a18" },
  vil7: { hair: "#d8d4cc", hairLight: "#f0ece4", skin: "#dcb090", skinShade: "#b48a6c", coat: "#5a3a3a", coatShade: "#442c2c", accent: "#c8b890", legs: "#3a3028", boots: "#201812", style: "short", beardStyle: "full", beard: "#d8d4cc" },
  // Act II, matched to their portraits
  oakes: { hair: "#6a4a30", hairLight: "#8a6a48", skin: "#dcb08c", skinShade: "#b48a6a", coat: "#6a6e72", coatShade: "#4e5256", accent: "#2a2a2c", legs: "#34373a", boots: "#1a1a1a" },
  lyle: { hair: "#c0602a", hairLight: "#e07e3e", skin: "#f0d0b8", skinShade: "#d0ac92", coat: "#6a6a6a", coatShade: "#4e4e4e", accent: "#3e4a2e", legs: "#34373a", boots: "#1a1a1a" },
  dorrit: { hair: "#7a4a2a", hairLight: "#9a6a42", skin: "#ecc8a8", skinShade: "#c8a284", coat: "#e0d6c4", coatShade: "#bcb09a", accent: "#8a7a50", legs: "#4a4034", boots: "#2a221c", style: "bun" },
  hesk: { hair: "#c8c4bc", hairLight: "#e4e0d8", skin: "#c89a74", skinShade: "#a07654", coat: "#6a4a2e", coatShade: "#4e3622", accent: "#4a5a3a", legs: "#3a3028", boots: "#1e1610", style: "cap", cap: "#5a4a36", beardStyle: "full", beard: "#d8d4cc" },
  ume: { hair: "#eeeae2", hairLight: "#ffffff", skin: "#8a5a3a", skinShade: "#6a4228", coat: "#4a6a2e", coatShade: "#384f22", accent: "#c8a050", legs: "#3e352c", boots: "#2a221c", style: "braid" },
  posy: { hair: "#1a1a1e", hairLight: "#34343a", skin: "#ecd6c4", skinShade: "#c8b09e", coat: "#7a7a7a", coatShade: "#5c5c5c", accent: "#5a3a24", legs: "#3a3a3a", boots: "#222" },
  tobin: { hair: "#1e1a18", hairLight: "#3a3430", skin: "#9a6a48", skinShade: "#7a5034", coat: "#4a4238", coatShade: "#36302a", accent: "#5a6a3a", legs: "#34302a", boots: "#1e1610" },
  kid3: { hair: "#2a1a10", hairLight: "#4a3020", skin: "#c8a07a", skinShade: "#a07c5a", coat: "#8a8a7a", coatShade: "#6a6a5c", accent: "#5a5a50", legs: "#3e352c", boots: "#2a221c" },
  // Act III, matched to their portraits
  hallet: { hair: "#8a8a86", hairLight: "#b0b0aa", skin: "#d8ac88", skinShade: "#b08866", coat: "#2e4434", coatShade: "#22332a", accent: "#9aa0a6", legs: "#2a2e2a", boots: "#1a1614", style: "short" },
  fennick: { hair: "#8a7458", hairLight: "#a88e70", skin: "#ecd0b4", skinShade: "#c8aa8e", coat: "#4a4a50", coatShade: "#36363c", accent: "#e8e4dc", legs: "#34343a", boots: "#1e1e22" },
  haldane: { hair: "#eeeae4", hairLight: "#ffffff", skin: "#e0b898", skinShade: "#bc9474", coat: "#26262c", coatShade: "#18181c", accent: "#a8322a", legs: "#26262c", boots: "#18181c", style: "short" },
};
/** Characters you can recruit (and Rhea) are drawn in clear, bright colours; everyone else a little muted,
 *  so the people who can join you stand out in a crowd. */
export type Tone = "vivid" | "plain" | "muted";

// The frames are composed by tools/art/people.py: 16 x 24, [facing][stand, walk 1-4], drawn as palette letters.
import FRAMES from "./peopleFrames.json";

/** A colour moved toward black (f < 1) or white (f > 1). */
function shade(hex: string, f: number): string {
  const n = parseInt(hex.slice(1).padEnd(6, hex.slice(1)), 16), ch = [(n >> 16) & 255, (n >> 8) & 255, n & 255];
  const out = ch.map((c) => Math.round(f < 1 ? c * f : c + (255 - c) * (f - 1)));
  return "#" + out.map((c) => Math.max(0, Math.min(255, c)).toString(16).padStart(2, "0")).join("");
}
function mix(a: string, b: string, t: number): string {
  const p = (h: string) => { const n = parseInt(h.slice(1), 16); return [(n >> 16) & 255, (n >> 8) & 255, n & 255]; };
  const A = p(a), B = p(b);
  return "#" + A.map((c, i) => Math.round(c + (B[i] - c) * t).toString(16).padStart(2, "0")).join("");
}

/** A colour made more (amt > 0) or less (amt < 0) saturated, and a touch lighter when brightened. */
export function saturate(hex: string, amt: number): string {
  const n = parseInt(hex.slice(1).padEnd(6, hex.slice(1)), 16), c = [(n >> 16) & 255, (n >> 8) & 255, n & 255];
  const m = (c[0] + c[1] + c[2]) / 3, lift = amt > 0 ? 1 + amt * 0.18 : 1;
  return "#" + c.map((v) => Math.max(0, Math.min(255, Math.round((m + (v - m) * (1 + amt)) * lift))).toString(16).padStart(2, "0")).join("");
}
const CLOTHES: (keyof Look)[] = ["coat", "coatShade", "accent", "legs", "hair", "hairLight", "cap", "beard"];
function toned(look: Look, tone: Tone): Look {
  if (tone === "plain") return look;
  const out = { ...look } as Record<string, string>;
  for (const k of CLOTHES) if (out[k]) out[k] = saturate(out[k], tone === "vivid" ? 0.85 : -0.4);
  if (tone === "vivid") { out.skin = saturate(look.skin, 0.15); out.skinShade = saturate(look.skinShade, 0.15); }
  return out as unknown as Look;
}
/** The tone a look is drawn in. */
export const toneOf = (id: string, recruitable: Set<string>): Tone => (recruitable.has(id) || id === "rhea" ? "vivid" : id in LOOKS ? "muted" : "plain");
export { bodyOf };

/** Where a person's old 12 x 18 top-left sits inside the 16 x 24 frame, so positions and feet line up as before. */
export const PERSON_ANCHOR = { x: 2 / 16, y: 6 / 24 };

/** A sheet of 5 frames (stand, then a 4-step walk) x 4 facings, as Pixi textures [facing][frame]. */
export function personSheet(look: Look, body: BodyKind = "average", tone: Tone = "plain"): Record<Facing, Texture[]> {
  const W = FRAMES.w, H = FRAMES.h, sets = FRAMES.sets as Record<string, Record<Facing, string[][]>>;
  const set = sets[`${body}|${look.style ?? "short"}|${body === "small" ? "none" : look.beardStyle ?? "none"}`];
  look = toned(look, tone);
  const pal: Record<string, string> = {
    o: mix(shade(look.coatShade, 0.45), "#1a1210", 0.5), h: look.hair, H: look.hairLight, d: shade(look.hair, 0.72), s: look.skin, S: look.skinShade,
    n: mix(look.skinShade, "#a03a30", 0.35), e: "#1a1210", w: "#efe6dc", c: look.coat, C: look.coatShade, k: shade(look.coatShade, 0.8), r: look.accent, R: shade(look.accent, 0.72),
    l: look.legs, L: shade(look.legs, 0.75), b: look.boots, B: shade(look.boots, 1.25),
    f: look.beard ?? shade(look.hair, 0.9), p: look.cap ?? look.accent, P: shade(look.cap ?? look.accent, 0.75),
  };
  const [cv, g] = makeCanvas(W * 5, H * 4);
  FACINGS.forEach((f, fi) => { for (let fr = 0; fr < 5; fr++) drawRows(g, set[f][fr], pal, fr * W, fi * H); });
  const base = pixelTexture(cv);
  const out = {} as Record<Facing, Texture[]>;
  FACINGS.forEach((f, fi) => { out[f] = [0, 1, 2, 3, 4].map((fr) => new Texture({ source: base.source, frame: new Rectangle(fr * W, fi * H, W, H), defaultAnchor: PERSON_ANCHOR })); });
  return out;
}

// Kith and small things on the map. Quadrupeds are 16 x 12, two frames per facing.
export const BEAST: Record<string, { body: string; dark: string; light: string; horn?: string; small?: boolean }> = {
  loftbuck: { body: "#8a7a64", dark: "#5e5242", light: "#b8a88e", horn: "#d8ccb0" },
  foal: { body: "#9a8a72", dark: "#6a5e4c", light: "#c8b89e", small: true },
  reedcat: { body: "#6a6a48", dark: "#44442e", light: "#9a9a6a" },
};
const QUAD = {
  side: [["................", "...........hh...", "..........hbbh..", ".........obbebo.", ".oooooooobbbbo..", "obbbbbbbbbbbo...", "oLbbbbbbbbbbo...", "oLLLLLLLLLLbo...", ".oDoDooooDoDo...", ".oDoD....oDoD...", ".oDoD....oDoD...", "..o.o.....o.o..."],
         ["................", "...........hh...", "..........hbbh..", ".........obbebo.", ".oooooooobbbbo..", "obbbbbbbbbbbo...", "oLbbbbbbbbbbo...", "oLLLLLLLLLLbo...", ".ooDoDooDoDoo...", "..oDoD..oDoD....", "..oD.Do.oD.Do...", "..o...o.o...o..."]],
  down: [["................", "....h......h....", "....hoooooooh...", ".....obbbbbo....", ".....obebebo....", ".....obbbbbo....", "....obbLLbbbo...", "....obLLLLbbo...", "....obLLLLbbo...", "....oDo..oDo....", "....oDo..oDo....", ".....o....o....."],
         ["................", "....h......h....", "....hoooooooh...", ".....obbbbbo....", ".....obebebo....", ".....obbbbbo....", "....obbLLbbbo...", "....obLLLLbbo...", "....obLLLLbbo...", "....oDo..oDo....", ".....o...oDo....", "..........o....."]],
  up: [["................", "....h......h....", "....hoooooooh...", ".....obbbbbo....", ".....obbbbbo....", ".....obbbbbo....", "....obbbbbbbo...", "....obbbbbbbo...", "....obbbbbbbo...", "....oDo..oDo....", "....oDo..oDo....", ".....o....o....."],
       ["................", "....h......h....", "....hoooooooh...", ".....obbbbbo....", ".....obbbbbo....", ".....obbbbbo....", "....obbbbbbbo...", "....obbbbbbbo...", "....obbbbbbbo...", "....oDo..oDo....", "....oDo...o.....", ".....o.........."]],
};
export function beastSheet(kind: string): Record<Facing, Texture[]> {
  const b = BEAST[kind] ?? BEAST.loftbuck, W = 16, H = 12;
  const pal: Record<string, string> = { o: "#1d1612", b: b.body, D: b.dark, L: b.light, e: "#120c0a", h: b.horn ?? b.dark };
  const [cv, g] = makeCanvas(W * 2, H * 4);
  FACINGS.forEach((f, fi) => { for (let fr = 0; fr < 2; fr++) { const rows = f === "left" || f === "right" ? QUAD.side[fr] : QUAD[f][fr]; drawRows(g, rows, pal, fr * W, fi * H, f === "left"); } });
  const base = pixelTexture(cv);
  const out = {} as Record<Facing, Texture[]>;
  FACINGS.forEach((f, fi) => { const fr = [0, 1].map((i) => new Texture({ source: base.source, frame: new Rectangle(i * W, fi * H, W, H) })); out[f] = [fr[0], fr[1], fr[0], fr[1]]; });
  return out;
}
export const isBeast = (look: string): boolean => look in BEAST;
export const beastSmall = (look: string): boolean => !!BEAST[look]?.small;

/** Something small glinting in the grass: a rare find. */
export function glintTexture(): Texture {
  if (GODLEE) { // a soft painted sparkle, not pixels: drawn 8x and shown at the same 12x18 size
    const R = 8, cv = document.createElement("canvas"); cv.width = 12 * R; cv.height = 18 * R;
    const g = cv.getContext("2d")!, cx = 6 * R, cy = 12.5 * R;
    const glow = g.createRadialGradient(cx, cy, 0, cx, cy, 5.5 * R); glow.addColorStop(0, "rgba(255,246,200,0.95)"); glow.addColorStop(0.35, "rgba(255,214,90,0.55)"); glow.addColorStop(1, "rgba(255,200,60,0)");
    g.fillStyle = glow; g.beginPath(); g.arc(cx, cy, 5.5 * R, 0, Math.PI * 2); g.fill();
    g.fillStyle = "#fffdf0"; g.beginPath();
    const L = 5 * R, w = 0.7 * R;
    g.moveTo(cx, cy - L); g.quadraticCurveTo(cx + w, cy - w, cx + L * 0.8, cy); g.quadraticCurveTo(cx + w, cy + w, cx, cy + L * 0.8); g.quadraticCurveTo(cx - w, cy + w, cx - L * 0.8, cy); g.quadraticCurveTo(cx - w, cy - w, cx, cy - L); g.fill();
    return new Texture({ source: new CanvasSource({ resource: cv, resolution: R }) });
  }
  const [cv, g] = makeCanvas(12, 18);
  drawRows(g, ["", "", "", "", "", "", "", "", ".....w......", ".....w......", "...wwywww...", ".....w......", "....oyo.....", "...oyyyo....", "....oyo.....", ".....o......"], { o: "#4a3a1c", w: "#fffbe8", y: "#f0c850" }, 0, 0);
  return pixelTexture(cv);
}

/** A folded page lying on the ground, for the mother's notes. */
export function noteTexture(): Texture {
  const [cv, g] = makeCanvas(12, 18);
  drawRows(g, ["", "", "", "", "", "", "", "", "", "", "..oooooooo..", ".owwwwwwwwo.", ".owlllllwwo.", ".owwwwwwwwo.", ".owllllwwwo.", "..oooooooo.."], { o: "#3a2e24", w: "#efe4c8", l: "#9a8a70" }, 0, 0);
  return pixelTexture(cv);
}
