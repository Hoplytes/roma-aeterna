// Relief de l'île d'Alkyoné. Coordonnées a (droite de l'écran) et b (fond de l'écran), en mètres ; pas de 50 cm.
import { cl, sm, mx, rng } from './geo.mjs';
export const A0 = -342, B0 = -290, NA = 1368, NB = 1392, PAS = .5; // b de -290 a 406
const P = new Uint8Array(512); { const r = rng(77), l = [...Array(256).keys()]; for (let i = 255; i > 0; i--) { const j = r() * (i + 1) | 0;[l[i], l[j]] = [l[j], l[i]]; } for (let i = 0; i < 512; i++) P[i] = l[i & 255]; }
const vn = (x, y) => { const i = Math.floor(x), j = Math.floor(y); let u = x - i, v = y - j; u = u * u * (3 - 2 * u); v = v * v * (3 - 2 * v); const g = (a, b) => P[P[a & 255] + (b & 255)] / 255; return mx(mx(g(i, j), g(i + 1, j), u), mx(g(i, j + 1), g(i + 1, j + 1), u), v); };
export const fbm = (x, y, o = 4) => { let s = 0, a = .5, n = 0; for (let i = 0; i < o; i++) { s += a * vn(x, y); n += a; a *= .5; x = x * 2.03 + 11.3; y = y * 2.03 + 7.7; } return s / n; };
const rid = (x, y) => { let s = 0, a = .55; for (let i = 0; i < 4; i++) { s += a * (1 - Math.abs(vn(x, y) * 2 - 1)); a *= .5; x = x * 2.1 + 3; y = y * 2.1 + 9; } return s; };
const D = Math.hypot;
export const ACRO = [-58, 48, 46, 21], TERR = [16, 122, 23, 38], SOMMET = [82, 160, 13, 78], GROTTE = [212, 96, 27, 25], CHUTE_ = [140, 146, 16, 46], THEA = [8, 3], ILOT = [-292, 165, 25], AGORA = [-95, -48];
// chemins : points [a, b, hauteur facultative], demi-largeur, nature (0 terre, 1 pavé)
export const CHEMINS = [
  { l: [[12, -183], [2, -165], [-22, -140], [-46, -114], [-68, -88], [-84, -68]], w: 2.2 }, { l: [[-150, -128], [-128, -98], [-108, -68]], w: 2.6, p: 1 },
  { l: [[-112, -30], [-108, -8, 7.5], [-86, -9, 11.5], [-62, -9, 16], [-49, -4, 18.8], [-46, 6, 20.6], [-48, 18, 21]], w: 2.8, p: 1 },
  { l: [[-74, -58], [-45, -62], [-10, -63], [30, -55], [75, -45], [104, -31, 4.4], [132, -29, 4.4], [160, -36], [200, -44], [236, -30], [256, -2]], w: 2.3 },
  { l: [[30, -55], [44, -25], [62, 8], [72, 42, 9.5], [64, 66, 15], [34, 76, 21.5], [4, 86, 28], [-8, 102, 33], [2, 114, 37.6], [14, 120, 38]], w: 2.1 },
  { l: [[26, 128, 38], [46, 122, 43], [66, 112, 49], [92, 114, 55.5], [112, 128, 62], [110, 146, 68.5], [97, 155, 75], [84, 160, 78]], w: 2 },
  { l: [[160, -36], [182, 5, 5.5], [202, 38, 6.5], [209, 62, 7]], w: 2 }, { l: [[-116, -42], [-140, -30], [-152, 0], [-152, 42], [-146, 84]], w: 2 }, { l: [[-152, 0], [-182, 6], [-208, 12]], w: 1.9 },
  { l: [[-152, 42], [-186, 66], [-214, 84], [-229, 92]], w: 1.8 }, { l: [[30, -55], [42, -86], [46, -108]], w: 2 }, { l: [[160, -36], [164, -56]], w: 1.8 }, { l: [[34, 76, 21.5], [-5, 74, 19], [-20, 66, 20.6], [-34, 60, 21]], w: 1.8 }];
export const RIV = [[140, 156, 46.2], [140, 131.5, 45.8], null, [140, 119, 13.4], [149, 96, 10.6], [157, 72, 7.8], [142, 42, 5.2], [120, 12, 3.8], [118, -29, 2.9], [106, -74, 2], [118, -128, 1.1], [134, -170, .35], [137, -187, -.04]];
export const HIPPO = { c: [38, -137], ang: 0.10, L: 35, R: 16, w: 6.5 };
const seg = (a, b, p, r) => { const dx = r[0] - p[0], dy = r[1] - p[1], t = cl(((a - p[0]) * dx + (b - p[1]) * dy) / (dx * dx + dy * dy)); return [D(a - p[0] - dx * t, b - p[1] - dy * t), t]; };
export const hippo = (a, b) => { const c = Math.cos(HIPPO.ang), s = Math.sin(HIPPO.ang), x = a - HIPPO.c[0], y = b - HIPPO.c[1], u = x * c + y * s, v = -x * s + y * c; return Math.abs(D(u - cl(u, -HIPPO.L, HIPPO.L), v) - HIPPO.R); };
export function relief() {
  const H = new Float32Array(NA * NB), S1 = new Uint8Array(NA * NB * 4), S2 = new Uint8Array(NA * NB * 4), at = (a, b) => { const i = cl(Math.round((a - A0) / PAS), 0, NA - 1), j = cl(Math.round((b - B0) / PAS), 0, NB - 1); return H[j * NA + i]; };
  const base = (a, b) => {
    const n = fbm(a * .018 + 5, b * .018 + 9, 4) - .5, n2 = fbm(a * .06, b * .06, 3) - .5; let d = 1 - ((a - 5) / 283) ** 2 - ((b - 2) / 204) ** 2 + n * .62 + n2 * .06;
    d -= .5 * Math.exp(-((D(a - 278, b - 12) / 32) ** 2)) + .3 * Math.exp(-((D(a - 215, b + 158) / 30) ** 2)) + .20 * Math.exp(-((D(a + 252, b - 100) / 26) ** 2));
    const di = 1.25 - D(a - ILOT[0], (b - ILOT[1]) * 1.05) / ILOT[2] + n2 * .5; let h = d > 0 ? 4 * (1 - Math.exp(-d * 13)) + (n + .1) * 7 * sm(.08, .4, d) + n2 * 1.6 * sm(.03, .12, d) : -8 * (1 - Math.exp(d * 5.5));
    const fal = sm(.42, .62, fbm(a * .012 + 40, b * .012, 2)) * sm(-60, 20, b) * (1 - Math.exp(-((D(a + 229, b - 92) / 22) ** 2))) * (1 - Math.exp(-((D(a - 262, b - 5) / 40) ** 2))); h += fal * 9 * sm(.012, .05, d);
    const r = D((a - 78) / 1.12, b - 158), m = Math.exp(-((r / 66) ** 2)); h += sm(0, .06, d) * (m * 62 * (.66 + .62 * rid(a * .021, b * .021)) + 9 * Math.exp(-((r / 118) ** 2)));
    if (di > .55) h = Math.max(h, 3.4 * sm(.55, .85, di) - .6 + n2 * 1.5); return h;
  };
  for (let j = 0; j < NB; j++) for (let i = 0; i < NA; i++) H[j * NA + i] = base(A0 + i * PAS, B0 + j * PAS);
  // plateaux
  const plateau = ([ca, cb, R, h], t, br) => { for (let j = Math.floor((cb - R - 14 - B0) / PAS); j < (cb + R + 14 - B0) / PAS; j++) for (let i = Math.floor((ca - R - 14 - A0) / PAS); i < (ca + R + 14 - A0) / PAS; i++) { const a = A0 + i * PAS, b = B0 + j * PAS, r = D(a - ca, b - cb) + (fbm(a * .07, b * .07, 3) - .5) * br, w = 1 - sm(R, R + t, r), o = j * NA + i; if (w > 0) H[o] = mx(H[o], h + (r > R - 3 ? 0 : 0), w); } };
  plateau(ACRO, 7, 9); plateau(TERR, 8, 6); plateau(SOMMET, 9, 4); plateau(GROTTE, 5, 8); plateau(CHUTE_, 4.5, 4);
  // ville : pente douce ; plaines aplanies
  const doux = (ca, cb, R, f, t = 26) => { for (let j = 0; j < NB; j++) for (let i = 0; i < NA; i++) { const a = A0 + i * PAS, b = B0 + j * PAS, w = 1 - sm(R, R + t, D(a - ca, b - cb)), o = j * NA + i; if (w > 0 && H[o] > -1) H[o] = mx(H[o], f(a, b), w * (b < -8 || ca > -100 ? 1 : sm(12, -8, b))); } };
  doux(-112, -62, 56, (a, b) => 3 + (b + 120) * .032); doux(40, -136, 58, () => 3.1, 14); doux(-208, 16, 22, () => 5.2, 12); doux(-146, 98, 34, (a, b) => 6.6 + (fbm(a * .05, b * .05) - .5) * 2, 18); doux(180, -92, 48, (a, b) => 3.4 + (fbm(a * .03, b * .03) - .5) * 2.4, 16); doux(10, -186, 20, (a, b) => cl((b + 203) * .13, -1.2, 3), 8);
  // théâtre : gradins taillés dans la pente
  { const [ca, cb] = THEA; for (let j = Math.floor((cb - 26 - B0) / PAS); j < (cb + 44 - B0) / PAS; j++) for (let i = Math.floor((ca - 44 - A0) / PAS); i < (ca + 44 - A0) / PAS; i++) { const a = A0 + i * PAS, b = B0 + j * PAS, r = D(a - ca, b - cb), u = b - cb, o = j * NA + i, dv = u > -3 ? 1 : 0, g = dv && r > 8.5 && r < 29 ? 4.4 + (r - 8.5) * .497 : 5.2; if (dv && r > 8.5) { const w = 1 - sm(29, 38, r); H[o] = mx(H[o], Math.min(15.5, g), w); } else { const w = 1 - sm(16, 24, Math.max(Math.abs(a - ca) * .75, Math.abs(u) * 1.15)); H[o] = mx(H[o], 5.2, w); } } }
  // chemins
  const chem = new Float32Array(NA * NB).fill(99), pav = new Uint8Array(NA * NB); for (const c of CHEMINS) {
    const L = c.l.map(p => p.length > 2 ? p : [p[0], p[1], Math.max(1, at(p[0], p[1]))]); const F = new Map(); for (let k = 0; k < L.length - 1; k++) { const p = L[k], r = L[k + 1], R = 9; for (let j = Math.floor((Math.min(p[1], r[1]) - R - B0) / PAS); j < (Math.max(p[1], r[1]) + R - B0) / PAS; j++) for (let i = Math.floor((Math.min(p[0], r[0]) - R - A0) / PAS); i < (Math.max(p[0], r[0]) + R - A0) / PAS; i++) { if (i < 0 || j < 0 || i >= NA || j >= NB) continue; const [d, t] = seg(A0 + i * PAS, B0 + j * PAS, p, r); if (d > R) continue; const o = j * NA + i, e = F.get(o); if (!e || d < e[0]) F.set(o, [d, mx(p[2], r[2], t)]); } }
    const fixe = c.l.some(p => p.length > 2); for (const [o, [d, h]] of F) { const w = 1 - sm(c.w + .4, c.w + (fixe ? 5 : 3), d); H[o] = mx(H[o], h, w * (fixe ? 1 : .55)); if (d < chem[o]) { chem[o] = d - c.w + 2; if (d < c.w + .3) pav[o] = c.p ? 2 : 1; } }
  }
  // rivière : distance minimale à tout le cours, puis creusement en une fois
  const eau = new Float32Array(NA * NB).fill(-99), dr = new Float32Array(NA * NB).fill(99), hr = new Float32Array(NA * NB); for (let k = 0; k < RIV.length - 1; k++) { const p = RIV[k], r = RIV[k + 1]; if (!p || !r) continue; for (let j = Math.floor((Math.min(p[1], r[1]) - 18 - B0) / PAS); j < (Math.max(p[1], r[1]) + 18 - B0) / PAS; j++) for (let i = Math.floor((Math.min(p[0], r[0]) - 18 - A0) / PAS); i < (Math.max(p[0], r[0]) + 18 - A0) / PAS; i++) { const a = A0 + i * PAS, b = B0 + j * PAS, o = j * NA + i; if (k === 0 && b < 131.5 || k === 3 && b > 131) continue; const [d, t] = seg(a, b, p, r), w0 = k === 0 ? 3 : k === 3 ? mx(9, 3.4, sm(0, .5, t)) : 3.4 + (fbm(a * .1, b * .1, 2) - .5) * 1.6; if (d - w0 < dr[o]) { dr[o] = d - w0; hr[o] = mx(p[2], r[2], t); } } }
  for (let o = 0; o < NA * NB; o++) { const d = dr[o]; if (d > 8) continue; const w = 1 - sm(1.2, 8, d); if (H[o] > -.5) H[o] = mx(H[o], mx(hr[o] - 1.3, hr[o] + .35, sm(-.3, 1, d)), w); if (d < 1.4) eau[o] = hr[o]; }
  // port : bassin carré aux quais droits (repère x, z)
  for (let j = 0; j < NB; j++) for (let i = 0; i < NA; i++) { const a = A0 + i * PAS, b = B0 + j * PAS, x = (a + b) * Math.SQRT1_2, z = (a - b) * Math.SQRT1_2, o = j * NA + i; const ins = x < -205 && z > -45; if (ins && x > -330 && z < 44) { const mole = z > 38 && x > -270; H[o] = mole ? 1.7 : Math.min(H[o], mx(-3.6, -8, sm(4, 52, Math.min(-205 - x, z + 45)))); } else if (ins && z < 70 && x > -290) H[o] = Math.min(H[o], -3);  else { const dq = Math.max(x < -205 ? 0 : x + 205, z > -45 ? 0 : -45 - z); if (dq < 16 && x > -290 && z < 44) H[o] = mx(1.7, H[o], sm(7, 16, dq)); } }
  // nature du sol
  for (let j = 0; j < NB; j++) for (let i = 0; i < NA; i++) {
    const o = j * NA + i, a = A0 + i * PAS, b = B0 + j * PAS, h = H[o], w = (fbm(a * .22, b * .22, 2) - .5) * 1.6, x = (a + b) * Math.SQRT1_2, z = (a - b) * Math.SQRT1_2; const R = (v) => cl(Math.round(v * 255), 0, 255);
    S1[o * 4] = pav[o] === 2 ? 0 : R(1 - sm(1.6, 2.6, chem[o] + w)); const dv = D((a + 112) * .92, b + 62) + w * 3; let pa = pav[o] === 2 ? 1 - sm(1.9, 2.4, chem[o]) : 0; pa = Math.max(pa, 1 - sm(47, 53, dv), D(a - ACRO[0], b - ACRO[1]) < 40 ? 1 - sm(33, 39, D(a - ACRO[0], b - ACRO[1]) + w * 3) : 0, 1 - sm(17, 20, D(a - TERR[0], b - TERR[1]) + w), 1 - sm(8, 11, D(a - SOMMET[0], b - SOMMET[1]) + w)); const dq = Math.max(x + 205, -45 - z); if (x > -292 && z < 44 && dq > 0 && dq < 9 + w && !(x < -205 && z > -45) || h === Math.fround(1.7)) pa = 1; S1[o * 4 + 1] = R(pa);
    S1[o * 4 + 2] = R(sm(2.6, 1.3, h + w * .5) * (1 - pa)); const hp = hippo(a, b); S1[o * 4 + 3] = R(1 - sm(5.8, 6.6, hp + w * .3));
    S2[o * 4] = R(Math.max(1 - sm(30, 42, D(a + 146, b - 98) + w * 4), .8 * sm(70, 50, D(a - 78, b - 140)) * sm(62, 40, h))); const ch = (a0, b0, wa, wb) => 1 - sm(-.5, .5, Math.max(Math.abs(a - a0) - wa, Math.abs(b - b0) - wb) + w * .4);
    const uv = (x0, z0, wx, wz) => 1 - sm(-.4, .4, Math.max(Math.abs(x - x0) - wx, Math.abs(z - z0) - wz)); S2[o * 4 + 1] = R(Math.max(...CHAMPS.filter(c => c.t === 'ble').map(c => uv(...c.r)))); S2[o * 4 + 2] = R(Math.max(...CHAMPS.filter(c => c.t !== 'ble').map(c => uv(...c.r)))); S2[o * 4 + 3] = R(cl(eau[o] > -9 ? 1 : 0));
  }
  return { H, S1, S2, chem, eau, at };
}
// champs : [x, z, demi-largeur x, demi-largeur z]
export const CHAMPS = [{ t: 'ble', r: [62, 192, 17, 13] }, { t: 'ble', r: [98, 200, 14, 15] }, { t: 'vigne', r: [120, 164, 16, 9] }, { t: 'vigne', r: [154, 150, 12, 16] }, { t: 'potager', r: [78, 158, 8, 6] }];
