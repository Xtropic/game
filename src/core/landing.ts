import { TILE, type WorldMap } from "../world/map";

interface Box { ox: number; oy: number; w: number; h: number }

/**
 * Where a saved player should really stand. A place may have been redrawn since the save was made, leaving the spot inside
 * a wall or shut in a corner with no way out: then it's the nearest open ground that leads somewhere, or the map's own start.
 * `ways` are the areas that do something when walked on (x0, y0, x1, y1): the ways out, mostly. Null on the world map, where
 * islands reached only by boat are no mistake: there, standing in something solid is all that counts.
 */
export function landing(map: WorldMap, x: number, y: number, box: Box, ways: readonly (readonly number[])[] | null): { x: number; y: number } {
  const at = (tx: number, ty: number) => ty * map.width + tx, reach = new Set<number>(), todo: [number, number][] = [];
  const see = (tx: number, ty: number) => { if (!map.solidAt(tx, ty) && !reach.has(at(tx, ty))) { reach.add(at(tx, ty)); todo.push([tx, ty]); } };
  for (const [x0, y0, x1, y1] of ways ?? []) for (let ty = y0; ty <= y1; ty++) for (let tx = x0; tx <= x1; tx++) see(tx, ty);
  const sp = map.spawn(); if (!reach.size) see(sp.x, sp.y);
  while (todo.length) { const [tx, ty] = todo.pop()!; see(tx + 1, ty); see(tx - 1, ty); see(tx, ty + 1); see(tx, ty - 1); }
  const stands = (px: number, py: number) => !map.boxBlocked(px + box.ox, py + box.oy, box.w, box.h);
  const fx = Math.floor((x + box.ox + box.w / 2) / TILE), fy = Math.floor((y + box.oy + box.h / 2) / TILE);
  if (stands(x, y) && (!ways || reach.has(at(fx, fy)) || !reach.size)) return { x, y };
  let best = { x: sp.x * TILE + 2, y: sp.y * TILE - 2 }, near = 9; // further off than this, the map's start makes more sense
  for (const n of reach) {
    const tx = n % map.width, ty = Math.floor(n / map.width), d = Math.hypot(tx - fx, ty - fy);
    if (d < near && stands(tx * TILE + 2, ty * TILE - 2)) { near = d; best = { x: tx * TILE + 2, y: ty * TILE - 2 }; }
  }
  return best;
}
