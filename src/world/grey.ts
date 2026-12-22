import { ColorMatrixFilter, type Container } from "pixi.js";

/** People the grey has taken, in Greyford and in the Gloam. Lee, his friends and anyone passing through keep their colour. */
const TAKEN = new Set(["hetty", "hettymum", "grey1", "grey2", "gloam-grey1", "gloam-grey2", "in-grey1", "in-grey2", "in-grey3", "in-grey4"]);
const washed = (): ColorMatrixFilter => new ColorMatrixFilter({ resolution: "inherit" });

/** Greyford has gone the colour of ash until Lee cracks the needle; then the colour seeps back over a few seconds.
 *  Hetty gave hers away, so she stays grey until he shares his. */
export class Grey {
  private map = ""; private k = 0; private hetty = 0; private land = washed(); private her = washed();
  update(map: string, flags: Record<string, unknown>, dt: number, land: Container[], people: { id: string; view: Container }[]): void {
    const gloam = map === "gl-gloam", greyford = map === "gl-greyvillage" || map.startsWith("gl-in-grey"); if (!gloam && !greyford) { this.map = map; return; }
    const to = gloam || flags.light === "ash" ? 1 : 0, hers = to || !flags.glHettyDone ? 1 : 0, step = map === this.map ? dt / 5 : 1; this.map = map;
    this.k += Math.max(-step, Math.min(step, to - this.k)); this.hetty += Math.max(-step, Math.min(step, hers - this.hetty));
    this.land.saturate(-this.k * 0.94, false); this.her.saturate(-this.hetty * 0.94, false);
    const put = (o: Container, f: ColorMatrixFilter, on: boolean): void => { if (on !== !!o.filters?.length) o.filters = on ? [f] : []; };
    if (greyford) for (const o of land) put(o, this.land, this.k > 0);
    for (const p of people) if (TAKEN.has(p.id)) { const own = p.id === "hetty"; put(p.view, own ? this.her : this.land, (own ? this.hetty : this.k) > 0); }
  }
}
