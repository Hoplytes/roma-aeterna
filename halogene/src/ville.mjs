// Plan d'Halogène : damier de pâtés de maisons (40 m), terrasses, canal. a vers la droite de l'écran, b vers le fond.
import { q } from './geo.mjs';
export const A0 = -240, B0 = -262, NA = 960, NB = 1004, PAS = .5, P = 40, R = 13, V = 7; // pas, demi-pâté, demi-rue
const L = { 6: [[-4, 'serre'], [-2, 'haute'], [0, 'tour'], [2, 'haute'], [4, 'colomb']], 5: [[-5, 'serre'], [-3, 'antenne'], [-1, 'parvis'], [1, 'parvis'], [3, 'haute'], [5, 'colomb']], 4: [[-6, 'serre'], [-4, 'jardin'], [-2, 'haute'], [0, 'parvis'], [2, 'haute'], [4, 'colomb'], [6, 'colomb']], 3: [[-5, 'jardin'], [-3, 'serre'], [-1, 'neon'], [1, 'neon'], [3, 'neon'], [5, 'usine']], 2: [[-6, 'empile'], [-4, 'empile'], [-2, 'neon'], [0, 'neon'], [2, 'neon'], [4, 'usine'], [6, 'usine']], 1: [[-5, 'empile'], [-3, 'empile'], [-1, 'phosphore'], [1, 'zenith'], [3, 'neon'], [5, 'broyeur']], 0: [[-6, 'empile'], [-4, 'empile'], [-2, 'marche'], [0, 'neon'], [2, 'neon'], [4, 'usine'], [6, 'usine']], '-1': [[-5, 'mamba'], [-3, 'empile'], [-1, 'marche'], [1, 'atelier'], [3, 'bas'], [5, 'usine']], '-2': [[-6, 'empile'], [-4, 'empile'], [-2, 'halle'], [0, 'halle'], [2, 'bas'], [4, 'dock'], [6, 'dock']], '-3': [[-5, 'empile'], [-3, 'bas'], [-1, 'bas'], [1, 'bas'], [3, 'dock'], [5, 'dock']], '-4': [[-4, 'dock'], [-2, 'bas'], [0, 'bas'], [2, 'dock'], [4, 'dock']], '-5': [[-3, 'dock'], [-1, 'dock'], [1, 'dock'], [3, 'dock']], '-6': [[-2, 'casse'], [0, 'casse'], [2, 'dock']] };
export const BLOCS = new Map(); for (const d in L) for (const [s, t] of L[d]) BLOCS.set((s + +d) / 2 + ',' + (s - +d) / 2, { t, s, d: +d, i: (s + +d) / 2, j: (s - +d) / 2, x: 20 * (s + +d), z: 20 * (s - +d) });
export const bloc = (i, j) => BLOCS.get(i + ',' + j), bsd = (s, d) => bloc((s + d) / 2, (s - d) / 2);
// hauteur des carrefours : le carrefour (i, j) est en (40 i + 20, 40 j + 20)
export const niveau = d => d <= -5 ? 1.7 : d <= -2 ? 5.5 : d <= 1 ? 10.5 : d <= 3 ? 16 : 22, noeud = (i, j) => niveau(i - j);
const t_ = f => Math.max(0, Math.min(1, (f - V) / (2 * R)));
export const sol = (x, z) => { const i = Math.floor((x - 20) / P), j = Math.floor((z - 20) / P), u = t_(x - 20 - P * i), v = t_(z - 20 - P * j), a = noeud(i, j), b = noeud(i + 1, j), c = noeud(i, j + 1), d = noeud(i + 1, j + 1); return (a * (1 - u) + b * u) * (1 - v) + (c * (1 - u) + d * u) * v; };
// canal : remplace deux rues, x = 20 (de z = -60 à la mer) et z = -60 (de x = 20 à la mer)
export const CX = 20, CZ = -60, canalX = (i, j) => i === 0 && j >= -1 && j <= 4, canalZ = (i, j) => j === -2 && i <= 0 && i >= -4;
export const ab = (x, z) => [(x + z) * q, (x - z) * q], xz = (a, b) => [(a + b) * q, (a - b) * q];
// nature d'un point : b pâté, rx rue le long de x (bande en z), rz rue le long de z, n carrefour, 0 mer
export function lieu(x, z) {
  const i = Math.floor((x + 20) / P), j = Math.floor((z + 20) / P), u = x - P * i, v = z - P * j, U = Math.abs(u) <= R, W = Math.abs(v) <= R;
  if (U && W) return bloc(i, j) ? { k: 'b', i, j, u, v } : 0; const i1 = U ? i : u > 0 ? i : i - 1, j1 = W ? j : v > 0 ? j : j - 1;
  if (W) return bloc(i1 + 1, j) ? { k: 'rz', i: i1, j, u: x - P * i1 - 20, v } : 0; if (U) return bloc(i, j1) ? { k: 'rx', i, j: j1, u: z - P * j1 - 20, v: u } : 0;
  return bloc(i1 + 1, j1) || bloc(i1 + 1, j1 + 1) || bloc(i1, j1) ? { k: 'n', i: i1, j: j1, u: x - P * i1 - 20, v: z - P * j1 - 20 } : 0;
}
