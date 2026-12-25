// Constructeur de géométrie partagé par les tuiles et les monuments.
// Chaque sommet porte : position, normale, uv en mètres, info = (longueur, hauteur, graine, style).
export const S = { HAUSS: 0, PLASTER: 1, MODERN: 2, BRICK: 3, BLANK: 4, MANSARD: 5, ZINC: 6, STONE: 7, RAIL: 8, AWNING: 9, CHIM: 10, POT: 11, QUAY: 12, BRIDGE: 13, CURB: 15, DECK: 16, GRAVEL: 17, WALK: 18, DORMER: 20, LATTICE: 21, IRON: 22, GLASS: 23, WHITE: 24, GOLD: 25, SLATE: 26, OFFICE: 27, COPPER: 28, PALAIS: 31, SIGN: 33, TRIM: 34 };
export class GB {
  constructor(n = 4096) { this.n = 0; this.m = 0; this.cap = n; this.p = new Float32Array(n * 3); this.q = new Float32Array(n * 3); this.u = new Float32Array(n * 2); this.f = new Float32Array(n * 4); this.i = new Uint32Array(n * 2); }
  grow(v, k) {
    if (this.n + v > this.cap) { const c = this.cap = Math.max(this.cap * 2, this.n + v); for (const [a, s] of [['p', 3], ['q', 3], ['u', 2], ['f', 4]]) { const b = new Float32Array(c * s); b.set(this[a]); this[a] = b; } }
    if (this.m + k > this.i.length) { const b = new Uint32Array(Math.max(this.i.length * 2, this.m + k)); b.set(this.i); this.i = b; }
  }
  v(x, y, z, nx, ny, nz, u, v, L, H, s, st) {
    const n = this.n++, a = n * 3, b = n * 2, c = n * 4;
    this.p[a] = x; this.p[a + 1] = y; this.p[a + 2] = z; this.q[a] = nx; this.q[a + 1] = ny; this.q[a + 2] = nz;
    this.u[b] = u; this.u[b + 1] = v; this.f[c] = L; this.f[c + 1] = H; this.f[c + 2] = s; this.f[c + 3] = st; return n;
  }
  // quadrilatère a,b,c,d (sens trigonométrique vu de l'extérieur)
  quad(a, b, c, d, st, s = 0, L, H, uv) {
    this.grow(4, 6);
    const e = [b[0] - a[0], b[1] - a[1], b[2] - a[2]], g = [d[0] - a[0], d[1] - a[1], d[2] - a[2]];
    let x = e[1] * g[2] - e[2] * g[1], y = e[2] * g[0] - e[0] * g[2], z = e[0] * g[1] - e[1] * g[0];
    if (!x && !y && !z) { const h = [c[0] - a[0], c[1] - a[1], c[2] - a[2]]; x = e[1] * h[2] - e[2] * h[1]; y = e[2] * h[0] - e[0] * h[2]; z = e[0] * h[1] - e[1] * h[0]; }
    const l = Math.hypot(x, y, z) || 1; x /= l; y /= l; z /= l;
    L ??= Math.hypot(...e); H ??= Math.hypot(...g);
    const t = uv || [0, 0, L, 0, L, H, 0, H];
    const n = this.v(...a, x, y, z, t[0], t[1], L, H, s, st); this.v(...b, x, y, z, t[2], t[3], L, H, s, st); this.v(...c, x, y, z, t[4], t[5], L, H, s, st); this.v(...d, x, y, z, t[6], t[7], L, H, s, st);
    const i = this.i, m = this.m; i[m] = n; i[m + 1] = n + 1; i[m + 2] = n + 2; i[m + 3] = n; i[m + 4] = n + 2; i[m + 5] = n + 3; this.m += 6;
  }
  // boîte orientée : centre bas (x,y,z), dimensions w (axe ux,uz), h, d
  box(x, y, z, w, h, d, ux, uz, st, s = 0, top = st, bottom = false) {
    const a = w / 2, b = d / 2, P = (i, j, k) => [x + ux * a * i - uz * b * k, y + h * j, z + uz * a * i + ux * b * k];
    this.quad(P(-1, 0, 1), P(1, 0, 1), P(1, 1, 1), P(-1, 1, 1), st, s); this.quad(P(1, 0, -1), P(-1, 0, -1), P(-1, 1, -1), P(1, 1, -1), st, s);
    this.quad(P(1, 0, 1), P(1, 0, -1), P(1, 1, -1), P(1, 1, 1), st, s); this.quad(P(-1, 0, -1), P(-1, 0, 1), P(-1, 1, 1), P(-1, 1, -1), st, s);
    this.quad(P(-1, 1, 1), P(1, 1, 1), P(1, 1, -1), P(-1, 1, -1), top, s);
    if (bottom) this.quad(P(-1, 0, -1), P(1, 0, -1), P(1, 0, 1), P(-1, 0, 1), st, s);
  }
  // surface de révolution : profil [[rayon, y], ...]
  lathe(x, y, z, prof, seg, st, s = 0, a0 = 0) {
    for (let k = 0; k < prof.length - 1; k++) {
      const [r0, y0] = prof[k], [r1, y1] = prof[k + 1], sl = Math.hypot(r1 - r0, y1 - y0) || 1, ny = (r0 - r1) / sl, nr = (y1 - y0) / sl, R = Math.max(r0, r1) * 6.283;
      this.grow((seg + 1) * 2, seg * 6); const b = this.n;
      for (let i = 0; i <= seg; i++) { const t = a0 + i / seg * Math.PI * 2, c = Math.cos(t), n = Math.sin(t); this.v(x + c * r0, y + y0, z + n * r0, c * nr, ny, n * nr, -i / seg * R, y0, R, y1, s, st); this.v(x + c * r1, y + y1, z + n * r1, c * nr, ny, n * nr, -i / seg * R, y1, R, y1, s, st); }
      for (let i = 0; i < seg; i++) { const o = b + i * 2, I = this.i; let m = this.m; I[m++] = o; I[m++] = o + 1; I[m++] = o + 2; I[m++] = o + 2; I[m++] = o + 1; I[m++] = o + 3; this.m = m; }
    }
  }
  done() { return { p: this.p.slice(0, this.n * 3), q: this.q.slice(0, this.n * 3), u: this.u.slice(0, this.n * 2), f: this.f.slice(0, this.n * 4), i: this.i.slice(0, this.m) }; }
}
