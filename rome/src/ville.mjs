// Roma, 2026 : un quartier témoin. x monte vers le fond à droite, z descend vers la droite.
import { q } from './geo.mjs';
export const A0 = -240, B0 = -262, NA = 960, NB = 1004, PAS = .5, P = 40, R = 13, V = 7, L = 104, Y0 = 4, Y1 = 12;
export const canal = (x, z) => x < 40 && Math.abs(z) > 9 && Math.abs(z) < 17 && !(x > -45 && x < -33);
export const sol = (x, z) => x >= 70 || x >= 58 && Math.abs(z) >= 15 ? Y1 : x >= 58 ? Y0 + (x - 58) / 12 * (Y1 - Y0) : Y0;
export const lieu = (x, z) => Math.abs(x) <= L && Math.abs(z) <= L ? { k: 'b' } : 0;
export const ab = (x, z) => [(x + z) * q, (x - z) * q], xz = (a, b) => [(a + b) * q, (a - b) * q];
