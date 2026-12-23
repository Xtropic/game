/** Towns and cities: people are drawn smaller beside the houses and the camera comes closer, so Lee is the same size on
 *  the screen, the buildings tower over him, and a town never fits in one view (Mathew 2026-12-22). */
export const TOWN = { people: 0.8, tilesHigh: 7.2 };
export const isTown = (id: string): boolean =>
  /^gl-(puddlebrook|lighthouse|harbour|cloudspire|clanghammer|sunmarch|garden|tidewhistle|emberglen|frostmoor|greyvillage|terraces|lowerworks|(cs|ch|sm|hg|tw|eg|fm)-.+)$/.test(id);
