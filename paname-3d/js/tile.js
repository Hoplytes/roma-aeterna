// Transforme une tuile compacte de 250 m en géométrie 3D (exécuté dans un worker).
import { GB, S } from './geo.js';
const N = 512, T = 250, K = (N - 1) / T, RNG = 8;
const hash = (a, b) => { const t = Math.sin(a * 127.1 + b * 311.7) * 43758.5453; return t - Math.floor(t); };
async function inflate(s) {
  const b = atob(s), u = new Uint8Array(b.length); for (let i = 0; i < u.length; i++) u[i] = b.charCodeAt(i);
  return new Response(new Blob([u]).stream().pipeThrough(new DecompressionStream('deflate-raw'))).arrayBuffer();
}
// remplissage pair-impair d'un polygone sur la grille N x N
function fill(rings, cb) {
  let y0 = 1e9, y1 = -1e9; for (const r of rings) for (let i = 1; i < r.length; i += 2) { y0 = Math.min(y0, r[i]); y1 = Math.max(y1, r[i]); }
  for (let j = Math.max(0, Math.ceil(y0 * K)); j <= Math.min(N - 1, Math.floor(y1 * K)); j++) {
    const y = j / K, xs = [];
    for (const r of rings) for (let i = 0, k = r.length - 2; i < r.length; k = i, i += 2) { const a = r[k + 1], b = r[i + 1]; if ((a > y) !== (b > y)) xs.push(r[k] + (y - a) / (b - a) * (r[i] - r[k])); }
    xs.sort((a, b) => a - b);
    for (let i = 0; i + 1 < xs.length; i += 2) { const p = Math.max(0, Math.ceil(xs[i] * K)), q = Math.min(N - 1, Math.floor(xs[i + 1] * K)); if (q >= p) cb(j * N + p, j * N + q); }
  }
}
// distance non signée minimale aux segments
function splat(D, x0, y0, x1, y1, off, rng) {
  const pad = off + rng, a = Math.max(0, Math.ceil((Math.min(x0, x1) - pad) * K)), b = Math.min(N - 1, Math.floor((Math.max(x0, x1) + pad) * K)), c = Math.max(0, Math.ceil((Math.min(y0, y1) - pad) * K)), d = Math.min(N - 1, Math.floor((Math.max(y0, y1) + pad) * K));
  const ex = x1 - x0, ey = y1 - y0, l = ex * ex + ey * ey || 1e-9;
  for (let j = c; j <= d; j++) { const py = j / K - y0; for (let i = a; i <= b; i++) { const px = i / K - x0; let t = (px * ex + py * ey) / l; t = t < 0 ? 0 : t > 1 ? 1 : t; const u = px - ex * t, v = py - ey * t, e = Math.sqrt(u * u + v * v) - off, o = j * N + i; if (e < D[o]) D[o] = e; } }
}
function polySDF(polys, rng) {
  const D = new Float32Array(N * N).fill(rng), I = new Uint8Array(N * N);
  for (const p of polys) { fill(p, (a, b) => I.fill(1, a, b + 1)); for (const r of p) for (let i = 0, k = r.length - 2; i < r.length; k = i, i += 2) splat(D, r[k], r[k + 1], r[i], r[i + 1], 0, rng); }
  for (let i = 0; i < D.length; i++) if (I[i]) D[i] = -D[i];
  return D;
}
export async function build(b64, kx, ky, want = 0) {
  const buf = await inflate(b64), dv = new DataView(buf); let o = 0;
  const u8 = () => dv.getUint8(o++), u16 = () => (o += 2, dv.getUint16(o - 2, true)), i16 = () => (o += 2, dv.getInt16(o - 2, true)), i32 = () => (o += 4, dv.getInt32(o - 4, true));
  const pts = n => { const a = new Float32Array(n * 2); for (let i = 0; i < a.length; i++) a[i] = i16() / 10; return a; };
  const rings = () => { const n = u8(), r = []; for (let i = 0; i < n; i++) r.push(pts(u16())); return r; };
  const tris = () => { const n = u16() * 3, a = new Uint16Array(n); for (let i = 0; i < n; i++) a[i] = u16(); return a; };
  const H = new Float32Array(51 * 51); for (let i = 0; i < H.length; i++) H[i] = u16() / 100;
  const own = []; for (let n = u16(); n--;) { const kind = u8(), z0 = u16() / 100, z1 = u16() / 100, r = rings(), t = tris(); own.push({ kind, z0, z1, r, t }); }
  const occ = []; for (let n = u16(); n--;) { const z1 = u16() / 100; occ.push({ z1, r: rings() }); }
  const roads = []; for (let n = u16(); n--;) { const f = u8(), w = u8() / 5, m = u16(), p = pts(m); let z = null; if (f & 1) { z = new Float32Array(m); for (let i = 0; i < m; i++) z[i] = u16() / 100; } roads.push({ br: f & 1, c: f >> 1, w, p, z }); }
  const curbs = []; for (let n = i32(); n--;) curbs.push(pts(u16()));
  const trees = []; for (let n = i32(); n--;) { const x = i16() / 10, y = i16() / 10, h = u8() / 4, t = u8(), c = u8() * 4, d = u8() / 10; trees.push(x, y, h, t, c, d); }
  const metro = []; for (let n = i32(); n--;) metro.push(i16() / 10, i16() / 10, u8() / 256 * Math.PI * 2, u8());
  const green = []; for (let n = u16(); n--;) green.push(rings());
  const water = []; for (let n = u16(); n--;) { const l = u16() / 100, r = rings(); water.push({ l, r, t: tris() }); }

  const hAt = (x, y) => { const fx = Math.min(49.999, Math.max(0, x / 5)), fy = Math.min(49.999, Math.max(0, y / 5)), i = fx | 0, j = fy | 0, a = fx - i, b = fy - j, k = j * 51 + i; return (H[k] * (1 - a) + H[k + 1] * a) * (1 - b) + (H[k + 51] * (1 - a) + H[k + 52] * a) * b; };
  // ---- champs de distance
  const R = new Float32Array(N * N).fill(RNG);
  for (const r of roads) if (!r.br) for (let i = 0; i + 3 < r.p.length; i += 2) splat(R, r.p[i], r.p[i + 1], r.p[i + 2], r.p[i + 3], r.w / 2, RNG);
  const G = polySDF(green, 4), W = polySDF(water.map(w => w.r), 4);
  const foot = [...own.filter(p => !p.kind).map(p => p.r), ...occ.map(p => p.r)], A = polySDF(foot, 4);
  const sdf = new Uint8Array(N * N * 4), e8 = d => Math.max(0, Math.min(255, Math.round(128 + d * 15.5)));
  for (let i = 0; i < N * N; i++) { sdf[i * 4] = e8(R[i]); sdf[i * 4 + 1] = e8(G[i]); sdf[i * 4 + 2] = e8(W[i]); sdf[i * 4 + 3] = e8(A[i]); }
  const hm = new Uint16Array(N * N);
  for (const p of [...occ, ...own]) { const v = Math.round(p.z1 * 10); fill(p.r, (a, b) => { for (let i = a; i <= b; i++) if (hm[i] < v) hm[i] = v; }); }
  const at = (F, x, y) => { const i = Math.round(x * K), j = Math.round(y * K); return i < 0 || j < 0 || i >= N || j >= N ? NaN : F[j * N + i]; };
  const inT = (x, y) => x >= 0 && y >= 0 && x < T && y < T;

  const g = new GB(60000), dg = new GB(30000), glows = [], tables = [], seats = [], racks = [], pots = [], bins = [], feux = [], misc = [], boats = [], grates = [], wx = kx * T, wy = ky * T;
  // ---- bâtiments
  for (let bi = 0; bi < own.length; bi++) {
    const b = own[bi], r0 = b.r[0], seed = hash(wx + r0[0], wy + r0[1]), hgt = b.z1 - b.z0 - .6, flat = new Float32Array(b.r.reduce((s, r) => s + r.length, 0));
    let k = 0; for (const r of b.r) { flat.set(r, k); k += r.length; }
    if (!b.kind) {
      const attic = own[bi + 1]?.kind === 1, s2 = hash(seed * 91, 7);
      let ar = 0; for (let i = 0, j = r0.length - 2; i < r0.length; j = i, i += 2) ar += r0[j] * r0[i + 1] - r0[i] * r0[j + 1]; ar = Math.abs(ar / 2);
      const mx_ = wx + 125, my_ = wy + 125, vil = Math.hypot(mx_ - 8900, my_ - 8150) < 620 || Math.hypot(mx_ - 9540, my_ - 1612) < 420 || Math.hypot(mx_ - 10250, my_ - 5100) < 520, cen = Math.hypot(wx + 125 - 8700, wy + 125 - 5200) < 3300, st = cen && hgt < 45 && hgt > 11 && ar > 2600 ? S.PALAIS : cen && hgt < 45 && hgt > 9 && !vil && (ar > 1400 || s2 > (attic ? .8 : .45)) ? S.HAUSS : vil && hgt < 24 && hgt > 5 && s2 < .8 ? S.PLASTER : hgt > 33 ? S.OFFICE : hgt < 6 ? S.PLASTER : attic ? (hgt > 11 ? (s2 < .72 ? S.HAUSS : s2 < .92 ? S.PLASTER : S.BRICK) : S.PLASTER) : s2 < .3 ? S.HAUSS : s2 < .62 ? S.PLASTER : s2 < .78 ? S.BRICK : S.MODERN;
      const nf = Math.max(1, Math.round((hgt - 4) / 3.15)), fh = (hgt - 4) / nf;
      for (const r of b.r) for (let i = 0; i < r.length; i += 2) {
        const j = (i + 2) % r.length, x0 = r[i], y0 = r[i + 1], x1 = r[j], y1 = r[j + 1], ex = x1 - x0, ey = y1 - y0, L = Math.hypot(ex, ey); if (L < .05) continue;
        const ux = ex / L, uy = ey / L, nx = uy, ny = -ux, mx = (x0 + x1) / 2, my = (y0 + y1) / 2;
        const nb = at(hm, mx + nx * .9, my + ny * .9) / 10, party = nb > 0 && L > 1.5, rd = at(R, mx + nx * 3, my + ny * 3), street = !party && rd < 5.5;
        const sty = party && st !== S.PALAIS ? S.BLANK : st, sd = Math.floor(seed * 997) + (street ? (st !== S.OFFICE && st !== S.PALAIS && L > 4.2 && hgt > 7 && hash(seed * 53, 11) > .3 ? .5 : .25) : 0), shopF = sd % 1 === .5;
        if (party && nb > b.z1 + .2) continue;
        const P = (t, d, y) => [x0 + ux * t + nx * d, y, -(y0 + uy * t + ny * d)];
        g.quad(P(0, 0, b.z0), P(L, 0, b.z0), P(L, 0, b.z1), P(0, 0, b.z1), sty, sd, L, hgt, [0, -.6, L, -.6, L, hgt, 0, hgt]);
        if (!party && L > 3 && hgt > 7 && st !== S.OFFICE && st !== S.MODERN) { // corniche
          const c = .38, y = b.z1; g.quad(P(-.2, 0, y - .75), P(L + .2, 0, y - .75), P(L + .2, c, y - .3), P(-.2, c, y - .3), S.STONE, seed); g.quad(P(-.2, c, y - .3), P(L + .2, c, y - .3), P(L + .2, c, y + .04), P(-.2, c, y + .04), S.STONE, seed); g.quad(P(-.2, c, y + .04), P(L + .2, c, y + .04), P(L + .2, 0, y + .04), P(-.2, 0, y + .04), S.ZINC, seed);
        }
        if (street && st === S.HAUSS && L > 5 && nf >= 3) for (const f of [1, nf - 1]) { // balcons filants
          const y = b.z0 + .6 + 4 + fh * f, a = .35, e = L - .35, d = .62;
          g.quad(P(a, d, y - .2), P(e, d, y - .2), P(e, d, y), P(a, d, y), S.STONE, seed); g.quad(P(a, d, y), P(e, d, y), P(e, 0, y), P(a, 0, y), S.STONE, seed); g.quad(P(a, 0, y - .2), P(e, 0, y - .2), P(e, d, y - .2), P(a, d, y - .2), S.STONE, seed);
          g.quad(P(a, d - .05, y), P(e, d - .05, y), P(e, d - .05, y + .95), P(a, d - .05, y + .95), S.RAIL, seed);
        }
        if (shopF) { // devantures : enseignes, terrasses, lumière
          const ns_ = Math.max(1, Math.floor(L / 5.2)), sw = L / ns_, y0_ = b.z0 + .6;
          for (let q = 0; q < ns_; q++) { const h = hash(wx + x0 + q * 3.1, wy + y0), id = Math.floor(h * 112), cat = id >> 3, c = (q + .5) * sw, hw = Math.min(sw / 2 - .3, 1.75), u0 = (id & 3) / 4, v1 = 1 - (id >> 2) / 32, uv = [u0, v1 - 1 / 32, u0 + .25, v1 - 1 / 32, u0 + .25, v1, u0, v1];
            const sq = (A, B, C, D, uv, e) => g.quad(A, B, C, D, S.SIGN, 0, e, 1, uv);
            sq(P(c - hw, .06, y0_ + 2.95), P(c + hw, .06, y0_ + 2.95), P(c + hw, .06, y0_ + 2.95 + hw / 4), P(c - hw, .06, y0_ + 2.95 + hw / 4), uv, .5);
            const ic = cat < 3 ? 0 : cat === 4 ? 1 : cat === 5 ? 2 : cat === 3 ? 3 : h * 977 % 1 < .4 ? 4 + (cat & 3) : -1;
            if (ic >= 0) { const iu = [ic / 8, 0, ic / 8 + .125, 0, ic / 8 + .125, .125, ic / 8, .125], t = q * sw + .25, z = y0_ + 3.05, e = ic === 1 || ic === 2 ? 4 : .8; sq(P(t, .18, z), P(t, .88, z), P(t, .88, z + .7), P(t, .18, z + .7), iu, e); sq(P(t - .05, .88, z), P(t - .05, .18, z), P(t - .05, .18, z + .7), P(t - .05, .88, z + .7), iu, e); }
            const gp = P(c, 1.6, y0_); if (inT(gp[0], -gp[2])) glows.push(gp[0], gp[1], gp[2]);
            if (cat < 3) for (const [d, rr] of [[1.15, .9], [2.65, 2.4]]) for (let t = q * sw + .8; t < (q + 1) * sw - .6; t += 1.5) { const [X, , Z] = P(t, d, 0), [X2, , Z2] = P(t, d + 1.5, 0); if (!inT(X, -Z) || !(at(R, X2, -Z2) > 1) || !(at(A, X, -Z) > .55)) continue; const y = hAt(X, -Z), a = Math.atan2(-nx, ny); tables.push(X, y, Z, a); for (const s of [-.32, .32]) if (hash(X * 7 + s, Z) < .42) { const [sx, , sz] = P(t + s, d - .62, 0); seats.push(sx, y, sz, a); } }
          }
        }
        if (want && street && (st === S.HAUSS || st === S.PLASTER || st === S.BRICK) && hgt > 7 && L > 2.4) { // encadrements en relief
          const bay = st === S.HAUSS ? 2.45 : st === S.PLASTER ? 2.8 : 2.7, n = Math.max(1, Math.floor(L / bay)), bw = L / n, ww = st === S.HAUSS ? .56 : st === S.PLASTER ? .5 : .62, wh = st === S.HAUSS ? 1.08 : st === S.PLASTER ? .85 : .9, fT = (A, B, C, D) => dg.quad(A, B, C, D, S.TRIM, sd, st);
          for (let f = 0; f < nf; f++) { const hh = wh * (st === S.HAUSS ? f > nf - 1.5 ? .8 : f === 1 ? 1.08 : 1 : 1), cy = st === S.HAUSS ? .2 + hh : st === S.PLASTER ? 1.55 : 1.5, y = b.z0 + .6 + 4 + f * fh, lo = y + cy - hh, hi = y + cy + hh + (st === S.HAUSS ? .11 : .03);
            const bnd = (yy, h, d) => { fT(P(0, d, yy), P(L, d, yy), P(L, d, yy + h), P(0, d, yy + h)); fT(P(0, d, yy + h), P(L, d, yy + h), P(L, 0, yy + h), P(0, 0, yy + h)); fT(P(0, 0, yy), P(L, 0, yy), P(L, d, yy), P(0, d, yy)); }; if (f === 0) bnd(y - .16, .24, .16); else if (st === S.HAUSS) bnd(y - .05, .12, .07);
            for (let q = 0; q < n; q++) { const c = (q + .5) * bw, bx = (a, e, y0_, y1_, d) => { fT(P(a, d, y0_), P(e, d, y0_), P(e, d, y1_), P(a, d, y1_)); fT(P(a, d, y1_), P(e, d, y1_), P(e, 0, y1_), P(a, 0, y1_)); fT(P(a, 0, y0_), P(e, 0, y0_), P(e, d, y0_), P(a, d, y0_)); fT(P(e, d, y0_), P(e, 0, y0_), P(e, 0, y1_), P(e, d, y1_)); fT(P(a, 0, y0_), P(a, d, y0_), P(a, d, y1_), P(a, 0, y1_)); };
              bx(c - ww - .17, c - ww - .01, lo, hi, .055); bx(c + ww + .01, c + ww + .17, lo, hi, .055); if (st === S.HAUSS) { bx(c - ww - .34, c + ww + .34, hi + .12, hi + .30, .24); bx(c - ww - .30, c - ww - .17, hi - .22, hi + .12, .15); bx(c + ww + .17, c + ww + .30, hi - .22, hi + .12, .15); } else bx(c - ww - .2, c + ww + .2, hi, hi + .13, .09); if (!(st === S.HAUSS && (f === 1 || f === nf - 1))) bx(c - ww - .16, c + ww + .16, lo - .12, lo, .15);
            }
          }
        }
        if (shopF && hash(seed * 31, i) < .6) { const ns_ = Math.max(1, Math.floor(L / 5.2)), sw = L / ns_, k_ = Math.floor(hash(seed, i) * ns_), y = b.z0 + .6 + 2.50, a = k_ * sw + .25, e = (k_ + 1) * sw - .25; g.quad(P(a, 1.35, y - .16), P(e, 1.35, y - .16), P(e, .05, y + .35), P(a, .05, y + .35), S.AWNING, sd); g.quad(P(a, 1.35, y - .36), P(e, 1.35, y - .36), P(e, 1.35, y - .16), P(a, 1.35, y - .16), S.AWNING, sd); }
        if (party && st !== S.PALAIS && L > 5 && hgt > 8 && hgt < 32) { // souches de cheminées et mitrons
          const top = attic ? own[bi + 1].z1 : b.z1, w = Math.min(L * .55, 2 + seed * 3), c = P(L * (.35 + .3 * seed), -.45, b.z1 - .2), h = top - b.z1 + 1.5;
          g.box(...c, w, h, .55, ux, -uy, S.CHIM, seed); const m = Math.floor(w / .5);
          for (let q = 0; q < m; q++) { const t = (q + .5) / m * w - w / 2; g.box(c[0] + ux * t, c[1] + h, c[2] - uy * t, .24, .5, .24, ux, -uy, S.POT, seed); }
        }
      }
      if (!attic || hgt > 0) roof(b, flat, attic ? S.ZINC : st === S.OFFICE || st === S.MODERN ? S.GRAVEL : seed < .75 ? S.ZINC : S.GRAVEL, seed);
    } else {
      const ah = b.z1 - b.z0, out = Math.min(1.45, ah * .5);
      for (const r of b.r) {
        const m = r.length / 2, bx = new Float32Array(r.length);
        for (let i = 0; i < m; i++) { const p = (i + m - 1) % m, q = (i + 1) % m; let ax = r[i * 2] - r[p * 2], ay = r[i * 2 + 1] - r[p * 2 + 1], cx = r[q * 2] - r[i * 2], cy = r[q * 2 + 1] - r[i * 2 + 1]; const la = Math.hypot(ax, ay) || 1, lc = Math.hypot(cx, cy) || 1; ax /= la; ay /= la; cx /= lc; cy /= lc; const nx = ay + cy, ny = -ax - cx, d = Math.max(.5, 1 + ax * cx + ay * cy); bx[i * 2] = r[i * 2] + nx / d * out; bx[i * 2 + 1] = r[i * 2 + 1] + ny / d * out; }
        for (let i = 0; i < m; i++) {
          const q = (i + 1) % m, x0 = r[i * 2], y0 = r[i * 2 + 1], x1 = r[q * 2], y1 = r[q * 2 + 1], L = Math.hypot(x1 - x0, y1 - y0); if (L < .05) continue;
          g.quad([bx[i * 2], b.z0, -bx[i * 2 + 1]], [bx[q * 2], b.z0, -bx[q * 2 + 1]], [x1, b.z1, -y1], [x0, b.z1, -y0], S.MANSARD, seed);
          if (L > 3 && ah > 2) { // lucarnes
            const ux = (x1 - x0) / L, uy = (y1 - y0) / L, nx = uy, ny = -ux, n = Math.floor(L / 3), hh = Math.min(1.9, ah * .72);
            const pw = at(hm, (x0 + x1) / 2 + nx * 2.6, (y0 + y1) / 2 + ny * 2.6) / 10; if (pw > b.z0 - 1) continue;
            for (let e = 0; e < n; e++) { const t = (e + .5) * L / n, d1 = out * .82, P = (s, d, y) => [x0 + ux * (t + s) + nx * d, b.z0 + y, -(y0 + uy * (t + s) + ny * d)], w = .62, y0_ = .25, y1_ = y0_ + hh;
              g.quad(P(-w, d1, y0_), P(w, d1, y0_), P(w, d1, y1_), P(-w, d1, y1_), S.DORMER, seed + e * .137); g.quad(P(w, d1, y0_), P(w, -.1, y0_), P(w, -.1, y1_), P(w, d1, y1_), S.ZINC, seed); g.quad(P(-w, -.1, y0_), P(-w, d1, y0_), P(-w, d1, y1_), P(-w, -.1, y1_), S.ZINC, seed); g.quad(P(-w - .1, d1 + .1, y1_), P(w + .1, d1 + .1, y1_), P(w + .1, -.1, y1_ + .12), P(-w - .1, -.1, y1_ + .12), S.ZINC, seed); }
          }
        }
      }
      roof(b, flat, S.ZINC, seed);
    }
  }
  function roof(b, flat, st, seed) { flatPoly(flat, b.t, b.z1, st, seed, g); }
  function flatPoly(f, t, y, st, seed, G2) {
    const n = f.length / 2; G2.grow(n, t.length); const base = G2.n;
    for (let i = 0; i < n; i++) G2.v(f[i * 2], y, -f[i * 2 + 1], 0, 1, 0, f[i * 2] + wx % 1000, f[i * 2 + 1] + wy % 1000, 9, 9, seed, st);
    for (let i = 0; i < t.length; i += 3) { const a = t[i], b = t[i + 1], c = t[i + 2], s = (f[b * 2] - f[a * 2]) * (f[c * 2 + 1] - f[a * 2 + 1]) - (f[b * 2 + 1] - f[a * 2 + 1]) * (f[c * 2] - f[a * 2]); G2.i[G2.m++] = base + a; G2.i[G2.m++] = base + (s > 0 ? b : c); G2.i[G2.m++] = base + (s > 0 ? c : b); }
  }
  if (want) return { fine: dg.done() };
  // ---- eau et murs de quai
  const wg = new GB(256);
  for (const w of water) {
    const fl = new Float32Array(w.r.reduce((s, r) => s + r.length, 0)); let k = 0; for (const r of w.r) { fl.set(r, k); k += r.length; }
    flatPoly(fl, w.t, w.l, 0, 0, wg);
    for (const r of w.r) for (let i = 0; i < r.length; i += 2) {
      const j = (i + 2) % r.length, x0 = r[i], y0 = r[i + 1], x1 = r[j], y1 = r[j + 1], e = v => v < .15 ? 1 : v > T - .15 ? 2 : 0;
      if ((e(x0) && e(x0) === e(x1)) || (e(y0) && e(y0) === e(y1))) continue;
      const L = Math.hypot(x1 - x0, y1 - y0), n = Math.max(1, Math.ceil(L / 2.5));
      if (L > 20 && Math.abs(w.l - 26.8) < .1) for (let k = 0; k < Math.max(1, Math.floor(L / 44)); k++) { const t = (k + .5) / Math.max(1, Math.floor(L / 44)), ux = (x1 - x0) / L, uy = (y1 - y0) / L; for (const sg of [1, -1]) { const nx = -uy * sg, ny = ux * sg, X = x0 + (x1 - x0) * t + nx * 3.5, Y = y0 + (y1 - y0) * t + ny * 3.5, h = hash(X + wx, Y + wy), far = [-16, 0, 16].every(s => at(W, X + ux * s + nx * 4, Y + uy * s + ny * 4) < -2.5 && at(W, X + ux * s - nx * 1.2, Y + uy * s - ny * 1.2) < -.8); if (far && h < .6 && inT(X, Y)) boats.push(X, w.l, -Y, Math.atan2(-ux, uy), h / .6); } }
      for (let q = 0; q < n; q++) { const a = q / n, b = (q + 1) / n, ax = x0 + (x1 - x0) * a, ay = y0 + (y1 - y0) * a, bx = x0 + (x1 - x0) * b, by = y0 + (y1 - y0) * b, ha = Math.max(hAt(ax, ay), w.l + .1) + .02, hb = Math.max(hAt(bx, by), w.l + .1) + .02; g.quad([bx, w.l - 1, -by], [ax, w.l - 1, -ay], [ax, ha, -ay], [bx, hb, -by], S.QUAY, .3, L, 5, [b * L, 0, a * L, 0, a * L, ha - w.l, b * L, hb - w.l]); }
    }
  }
  // ---- ponts
  const brs = roads.filter(r => r.br), bridges = [];
  const other = (x, y, z, me, m) => brs.some(b => { if (b === me) return false; for (let i = 0; i < b.p.length; i += 2) if (Math.abs(b.z[i / 2] - z) < 1.2 && Math.hypot(b.p[i] - x, b.p[i + 1] - y) < b.w / 2 + m) return true; return false; });
  for (const b of brs) {
    const n = b.p.length / 2, side = b.c === 2 && b.w < 8 ? .8 : b.w >= 5 ? 2.4 : .8, hw = b.w / 2, ow = hw + side, dx = b.p[n * 2 - 2] - b.p[0], dy = b.p[n * 2 - 1] - b.p[1], dl = Math.hypot(dx, dy) || 1;
    b.hw = ow; bridges.push(b.w, ow, n, ...[...Array(n)].flatMap((_, i) => [b.p[i * 2], b.p[i * 2 + 1], b.z[i]]));
    const nor = i => { const p = Math.max(0, i - 1), q = Math.min(n - 1, i + 1), x = b.p[q * 2] - b.p[p * 2], y = b.p[q * 2 + 1] - b.p[p * 2 + 1], l = Math.hypot(x, y) || 1; return [-y / l, x / l]; };
    for (let i = 0; i < n - 1; i++) {
      const mx = (b.p[i * 2] + b.p[i * 2 + 2]) / 2, my = (b.p[i * 2 + 1] + b.p[i * 2 + 3]) / 2; if (!inT(mx, my)) continue;
      const n0 = nor(i), n1 = nor(i + 1), wd = at(W, mx, my), over = wd < 2, lev = water.length ? water[0].l : 0, sub = over ? 4 : 1;
      for (let q = 0; q < sub; q++) {
        const V = t => { const l = (a, c) => a + (c - a) * t, x = l(b.p[i * 2], b.p[i * 2 + 2]), y = l(b.p[i * 2 + 1], b.p[i * 2 + 3]), z = l(b.z[i], b.z[i + 1]) + .05, nx = l(n0[0], n1[0]), ny = l(n0[1], n1[1]); let bot = z - 1.1; if (over) { const s = ((x + wx) * dx + (y + wy) * dy) / dl, a = Math.abs(2 * (s / 29 - Math.floor(s / 29)) - 1); bot = z - 1.1 - Math.max(0, z - lev + .6) * Math.min(1, 1.12 * (1 - Math.sqrt(Math.max(0, 1 - a * a)))); } return { s: d => [x + nx * d, y + ny * d], z, bot }; };
        const a = V(q / sub), c = V((q + 1) / sub), p = (v, d, y) => { const s = v.s(d); return [s[0], y, -s[1]]; };
        g.quad(p(a, -hw, a.z), p(c, -hw, c.z), p(c, hw, c.z), p(a, hw, a.z), S.DECK, 0);
        for (const sg of [1, -1]) {
          const m0 = a.s(sg * (ow - .2)), Q = (A, B, C, D, st) => sg > 0 ? g.quad(A, B, C, D, st, .4) : g.quad(B, A, D, C, st, .4);
          if (other(m0[0], m0[1], a.z, b, .3)) { continue; }
          const h = .14, y = v => v.z + h;
          Q(p(a, sg * hw, a.z), p(c, sg * hw, c.z), p(c, sg * hw, y(c)), p(a, sg * hw, y(a)), S.CURB);
          Q(p(a, sg * hw, y(a)), p(c, sg * hw, y(c)), p(c, sg * ow, y(c)), p(a, sg * ow, y(a)), S.WALK);
          Q(p(c, sg * ow, c.bot), p(a, sg * ow, a.bot), p(a, sg * ow, a.z + 1), p(c, sg * ow, c.z + 1), S.BRIDGE);
          Q(p(a, sg * (ow - .3), a.z), p(c, sg * (ow - .3), c.z), p(c, sg * (ow - .3), c.z + 1), p(a, sg * (ow - .3), a.z + 1), S.BRIDGE);
          Q(p(a, sg * (ow - .36), a.z + 1), p(c, sg * (ow - .36), c.z + 1), p(c, sg * (ow + .08), c.z + 1), p(a, sg * (ow + .08), a.z + 1), S.STONE);
        }
        g.quad(p(a, ow, a.bot), p(c, ow, c.bot), p(c, -ow, c.bot), p(a, -ow, a.bot), S.BRIDGE, .4);
      }
    }
  }
  // ---- bordures de trottoir, réverbères, mobilier
  const nearBr = (x, y) => brs.some(b => { for (let i = 0; i < b.p.length; i += 2) if (Math.hypot(b.p[i] - x, b.p[i + 1] - y) < b.hw + 1) return true; return false; });
  const lamps = [], props = [], walks = [];
  for (const c of curbs) {
    let run = 9 + hash(c[0], c[1]) * 20, wp = [], cum_ = 0, rk_ = -50;
    for (let i = 0; i + 3 < c.length; i += 2) {
      const x0 = c[i], y0 = c[i + 1], x1 = c[i + 2], y1 = c[i + 3], L = Math.hypot(x1 - x0, y1 - y0); if (L < .02) continue;
      const mx = (x0 + x1) / 2, my = (y0 + y1) / 2; let nx = -(y1 - y0) / L, ny = (x1 - x0) / L, d = at(R, mx + nx, my + ny); if (Number.isNaN(d)) d = -at(R, mx - nx, my - ny); const flip = !(d > 0); if (flip) { nx = -nx; ny = -ny; }
      if (brs.length && nearBr(mx, my)) continue;
      const P = (x, y, dd, h) => [x + nx * dd, hAt(x + nx * dd, y + ny * dd) + h, -(y + ny * dd)], hh = .13;
      const a = P(x0, y0, 0, -.05), b = P(x1, y1, 0, -.05), e = P(x1, y1, 0, hh), f = P(x0, y0, 0, hh), k2 = P(x1, y1, .32, hh), l2 = P(x0, y0, .32, hh), m2 = P(x1, y1, .7, 0), n2 = P(x0, y0, .7, 0);
      if (flip) { g.quad(a, b, e, f, S.CURB); g.quad(f, e, k2, l2, S.CURB); g.quad(l2, k2, m2, n2, S.WALK); } else { g.quad(b, a, f, e, S.CURB); g.quad(e, f, l2, k2, S.CURB); g.quad(k2, l2, n2, m2, S.WALK); }
      const free = (x, y) => !(at(W, x, y) < .8) && at(A, x, y) > .7 && at(R, x, y) > .4;
      const wx1 = mx + nx * 2, wy1 = my + ny * 2; if (free(wx1, wy1)) wp.push(wx1, wy1, hAt(wx1, wy1)); else { if (wp.length > 11) walks.push(wp); wp = []; }
      run += L; if (run > 27) { const x = mx + nx * .75, y = my + ny * .75; if (inT(x, y) && free(x, y)) { run = 0; lamps.push(x, hAt(x, y), -y, Math.atan2(nx, -ny)); const q = hash(x + wx, y + wy), x2 = x + (x1 - x0) / L * 6, y2 = y + (y1 - y0) / L * 6; if (q < .3 && inT(x2, y2) && free(x2, y2)) props.push(x2 + nx * .6, hAt(x2, y2), -(y2 + ny * .6), Math.atan2(nx, -ny), q < .05 ? 1 : 0); else if (q < .62 && inT(x2, y2) && free(x2, y2)) bins.push(x2, hAt(x2, y2), -y2, 0); const x3 = x - (x1 - x0) / L * 5 + nx * 1.7, y3 = y - (y1 - y0) / L * 5 + ny * 1.7; if (inT(x3, y3) && !(at(W, x3, y3) < 2) && at(A, x3, y3) > 3.2 && at(R, x3, y3) > 1.6) { if (q > .955) misc.push(x3, hAt(x3, y3), -y3, Math.atan2(nx, -ny), 0); else if (q > .92) misc.push(x3, hAt(x3, y3), -y3, 0, 1); else if (q > .87) misc.push(x3 - nx, hAt(x3, y3), -(y3 - ny), Math.atan2(nx, -ny), 2); } } }
      cum_ += L; { const zone = hash(Math.floor((c[0] + wx) / 3) + Math.floor(cum_ / 16), c[1]); for (let s = 0; s < L; s += 1.7) { const x = x0 + (x1 - x0) / L * s + nx * .5, y = y0 + (y1 - y0) / L * s + ny * .5; if (zone < .34 && inT(x, y) && free(x, y) && at(R, x, y) < 1.2) pots.push(x, hAt(x, y), -y, 0); }
        if (zone > .9 && cum_ - rk_ > 45) { let ok = 0; for (let q = 0; q < 6; q++) { const s = q * .72 - 1.8 + L / 2, x = x0 + (x1 - x0) / L * s + nx * 1.55, y = y0 + (y1 - y0) / L * s + ny * 1.55; if (inT(x, y) && at(A, x, y) > 1.6 && at(R, x, y) > .9 && !(at(W, x, y) < 1.5)) { racks.push(x, hAt(x, y), -y, Math.atan2(nx, -ny)); ok = 1; } } if (ok) rk_ = cum_; } }
    }
    if (wp.length > 11) walks.push(wp);
  }
  // ---- marquages, passages piétons, voitures garées
  const mk = new GB(8000), cars = [], nodes = new Map(), nk = (x, y) => Math.round(x) + '_' + Math.round(y);
  const gr = roads.filter(r => !r.br);
  for (const r of gr) for (const e of [0, r.p.length - 2]) { const k = nk(r.p[e], r.p[e + 1]); (nodes.get(k) || nodes.set(k, []).get(k)).push(r.w); }
  const mark = (x, y, ux, uy, l, w) => { if (!inT(x, y)) return; const P = (a, b) => { const X = x + ux * a - uy * b, Y = y + uy * a + ux * b; return [X, hAt(X, Y) + .035, -Y]; }; mk.quad(P(-l / 2, -w / 2), P(l / 2, -w / 2), P(l / 2, w / 2), P(-l / 2, w / 2), 0, 0); };
  for (const r of gr) {
    const n = r.p.length / 2, cum = [0]; for (let i = 1; i < n; i++) cum.push(cum[i - 1] + Math.hypot(r.p[i * 2] - r.p[i * 2 - 2], r.p[i * 2 + 1] - r.p[i * 2 - 1])); const L = cum[n - 1]; if (L < 14) continue;
    const pos = s => { let i = 1; while (i < n - 1 && cum[i] < s) i++; const l = cum[i] - cum[i - 1] || 1, t = (s - cum[i - 1]) / l, dx = r.p[i * 2] - r.p[i * 2 - 2], dy = r.p[i * 2 + 1] - r.p[i * 2 - 1]; return [r.p[i * 2 - 2] + dx * t, r.p[i * 2 - 1] + dy * t, dx / l, dy / l]; };
    const ends = [0, 0]; [0, 1].forEach(e => { const j = e ? n * 2 - 2 : 0, ws = nodes.get(nk(r.p[j], r.p[j + 1])); if (ws.length > 2) { const d = Math.max(...ws) / 2 + 2.6; ends[e] = d + 3; if (r.w >= 4 && L > 2 * d + 8) { const [x, y, ux, uy] = pos(e ? L - d : d); for (let q = -r.w / 2 + .6; q < r.w / 2 - .3; q += 1) mark(x - uy * q, y + ux * q, ux, uy, 2.6, .5); if (r.w >= 6 && ws.length > 3) { const [X0, Y0, vx, vy] = pos(e ? L - d - 1.9 : d + 1.9), sg = e ? -1 : 1, q = sg * (r.w / 2 + .55), X = X0 - vy * q, Y = Y0 + vx * q, tx = e ? vx : -vx, ty = e ? vy : -vy; if (inT(X, Y) && at(R, X, Y) > .2) feux.push(X, hAt(X, Y), -Y, Math.atan2(tx, -ty), Math.abs(vx) > .7 ? 1 : 0); } } } });
    if (r.w >= 7.5) { const lanes = r.w >= 13 ? [-r.w / 4, 0, r.w / 4] : [0]; for (let s = ends[0] + 3; s < L - ends[1] - 3; s += 5) { const [x, y, ux, uy] = pos(s); for (const q of lanes) mark(x - uy * q, y + ux * q, ux, uy, 2, .13); } }
    if (r.w >= 5 && r.c < 2) for (const sd of r.w >= 7.5 ? [1, -1] : [1]) for (let s = ends[0] + 5; s < L - ends[1] - 4; s += 5.6) { const [x, y, ux, uy] = pos(s), q = sd * (r.w / 2 - 1.05), X = x - uy * q, Y = y + ux * q, h = hash(X + wx, Y + wy); if (h < .62 && inT(X, Y) && at(R, X, Y) > -1.7 && !(at(W, X, Y) < 2)) cars.push(X, hAt(X, Y), -Y, Math.atan2(-ux * sd, uy * sd), h / .62); }
  }
  // ---- normales du terrain
  const TN = new Float32Array(51 * 51 * 3); for (let j = 0; j < 51; j++) for (let i = 0; i < 51; i++) { const q = (a, b) => H[Math.max(0, Math.min(50, b)) * 51 + Math.max(0, Math.min(50, a))], dx = (q(i + 1, j) - q(i - 1, j)) / 10, dy = (q(i, j + 1) - q(i, j - 1)) / 10, l = Math.hypot(dx, 1, dy), k = (j * 51 + i) * 3; TN[k] = -dx / l; TN[k + 1] = 1 / l; TN[k + 2] = dy / l; }
  const trOut = []; for (let i = 0; i < trees.length; i += 6) { const x = trees[i], y = trees[i + 1]; if (at(R, x, y) < -.4 || at(W, x, y) < 0) continue; trOut.push(x, hAt(x, y), -y, trees[i + 2], trees[i + 3], trees[i + 5]); if (at(G, x, y) > .8 && at(R, x, y) < 7 && at(A, x, y) > 1) grates.push(x, hAt(x, y), -y, 0); }
  const mt = []; for (let i = 0; i < metro.length; i += 4) mt.push(metro[i], hAt(metro[i], metro[i + 1]), -metro[i + 1], metro[i + 2], metro[i + 3]);
  const rl = []; for (const r of roads) if (r.p.length >= 4) rl.push({ w: r.w, c: r.c, br: r.br, p: r.p, z: r.z });
  const f32 = a => new Float32Array(a);
  return { glows: f32(glows), tables: f32(tables), seats: f32(seats), racks: f32(racks), pots: f32(pots), bins: f32(bins), feux: f32(feux), misc: f32(misc), boats: f32(boats), grates: f32(grates), H, TN, sdf, hm, city: g.done(), marks: mk.done(), water: wg.done(), wl: water.map(w => w.l), trees: f32(trOut), metro: f32(mt), lamps: f32(lamps), props: f32(props), cars: f32(cars), bridges: f32(bridges), walks: walks.map(f32), roads: rl };
}
