// Roma, 2026 : carte de 320 m. x monte vers le fond à droite, z descend vers la droite.
import { q } from './geo.mjs';
export const A0 = -240, B0 = -262, NA = 960, NB = 1004, PAS = .5, P = 40, R = 13, V = 7, L = 160, Y0 = 4, Y1 = 12, YQ = 1.4;
const m = (a, b, t) => a + (b - a) * Math.min(1, Math.max(0, t));
export const RAMPES = [[-36.5, -22], [67, 82]]; // descentes vers les quais
export const canal = (x, z) => x < 40 && x > -107.5 && Math.abs(z) > 9 && Math.abs(z) < 17 && !(x > -45 && x < -33);
export const bassin = (x, z) => x > -153 && x < -126 && z > -62 && z < 62;
export const sol = (x, z) => { if (x >= 70 || x >= 58 && Math.abs(z) >= 15) return Y1; if (x >= 58) return Y0 + (x - 58) / 12 * (Y1 - Y0); if (z > -100 && z < 104) { if (x < -104) return YQ; if (x < -92) for (const [a, b] of RAMPES) if (z > a && z < b) return m(YQ, Y0, (x + 104) / 12); if (x < -96 && Math.abs(z) < 9) return m(YQ, Y0, (x + 104) / 8); } return Y0; };
export const lieu = (x, z) => Math.abs(x) <= L && Math.abs(z) <= L && !bassin(x, z) ? { k: 'b' } : 0;
export const ab = (x, z) => [(x + z) * q, (x - z) * q], xz = (a, b) => [(a + b) * q, (a - b) * q];
// circulation : voies à sens unique, les bouts sont des tunnels
export const ROUTES = [
  [[58, -114.5], [-42, -114.5], [-42, 78.5], [58, 78.5]], [[58, 69.5], [-36, 69.5], [-36, -105.5], [58, -105.5]],
  [[58, -33.5], [-90, -33.5], [-116, -33.5], [-116, 78.5], [-90, 78.5], [58, 78.5]], [[58, 69.5], [-90, 69.5], [-111, 69.5], [-111, -24.5], [-90, -24.5], [58, -24.5]],
  [[58, 132.5], [-36, 132.5], [-36, -105.5], [58, -105.5]], [[58, -114.5], [-42, -114.5], [-42, 141.5], [58, 141.5]]];
