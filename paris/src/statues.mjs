import { M } from './geo.mjs'; import { humain, STYLES } from './figures.mjs';
export const statue = G => { G.push().s(3.4).ry(Math.PI); humain(G, { peau: 0xc8a850, torse: 0xc8a850, tun: 0xc8a850, jupe: .5, mono: 0xd0b060, mm: M.METAL }, { bd: [2.3, .3, .2], bg: [.3, .3, .4] }); G.pop(); };
