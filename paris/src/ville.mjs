// Paris, en plus petit : carte de 320 m. x monte vers le fond à droite, z descend vers la droite. La Seine coule entre les deux rives.
import { q } from './geo.mjs';
export const A0 = -240, B0 = -262, NA = 960, NB = 1004, PAS = .5, P = 40, R = 13, V = 7, L = 160, Y0 = 4, YB = 1.4, YS = [4, 9, 15, 21];
const m = (a, b, t) => a + (b - a) * Math.min(1, Math.max(0, t));
export const ILE = [-72, 44, 18, 46], CANAL = [96, 108, 56, 160], BERGES = [[-158, -119], [-101, -47], [-31, 62], [78, 158]];
export const seine = (x, z) => z > 9 && z < 56 && !(x > ILE[0] && x < ILE[1] && z > ILE[2] && z < ILE[3]), canalE = (x, z) => x > CANAL[0] && x < CANAL[1] && z >= 56;
export const canal = () => false;
export const MARCHES = [[70, 78, -60, -50, 0], [86, 94, -82, -72, 1], [100, 108, -114, -102, 2]];
export const niveau = (x, z) => x >= 108 && z < -66 ? 3 : x >= 94 && z < -44 ? 2 : x >= 78 && z < -28 ? 1 : 0;
export const sol = (x, z) => { for (const [a, b, c, d, n] of MARCHES) if (x > a && x < b && z > c && z < d) return m(YS[n], YS[n + 1], (x - a) / (b - a)); if (z < 4 || z > 9) return YS[niveau(x, z)]; for (const [a, b] of BERGES) if (x > a && x < b) return m(Y0, YB, (x - a) / 7); return Y0; };
export const lieu = (x, z) => Math.abs(x) <= L && Math.abs(z) <= L && !seine(x, z) && !canalE(x, z) ? { k: 'b' } : 0;
export const ab = (x, z) => [(x + z) * q, (x - z) * q], xz = (a, b) => [(a + b) * q, (a - b) * q];
const F = l => [...l, l[0], l[1]];
export const ROUTES = [F([[-75, -82], [-113.5, -82], [-113.5, 113.5], [-36, 113.5], [-36, -82]]), F([[-75, -74], [-42, -74], [-42, 106.5], [-106.5, 106.5], [-106.5, -74]]), F([[10, 0], [67, 0], [67, 60], [-36, 60], [-36, 0]]), F([[10, -6], [-42, -6], [-42, 66], [73, 66], [73, -6]]), F([[10, 113.5], [73, 113.5], [73, 60], [-42, 60], [-42, 113.5]]), F([[10, 106.5], [-36, 106.5], [-36, 66], [67, 66], [67, 106.5]]), [[78, -82], [-42, -82], [-42, 66], [73, 66], [73, -6], [-36, -6], [-36, -74], [78, -74]]].map((l, i) => i < 6 ? l.slice(0, -1) : l);
