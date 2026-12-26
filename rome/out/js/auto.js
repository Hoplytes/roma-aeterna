// Le moteur de la voiture, calculé cylindre par cylindre : bouffées d'échappement, ligne d'échappement qui résonne, silencieux.
// Quatre boucles à quatre régimes, fondues entre elles : le timbre reste celui d'une mécanique au lieu de monter comme une sirène.
export const REGIMES = [850, 1500, 2500, 3900];
const TAU = 6.283185307;
export function boucle(tr, S, graine = 1) {
  let g = graine * 7919 + tr | 0; const R = () => ((g = Math.imul(g ^ g >>> 15, 0x2c1b3c6d) + 0x9e3779b9 | 0) >>> 0) / 4294967296;
  const f = tr / 120, cyc = Math.round(2.4 * f), N = Math.round(cyc / f * S), out = new Float32Array(N); // f : cycles (deux tours) par seconde
  // chaque cylindre a son caractère, chaque explosion son petit écart : c'est ce qui évite le son de synthétiseur
  const cy = [0, 1, 2, 3].map(() => [1 + (R() - .5) * .22, (R() - .5) * .012]), ex = Array.from({ length: cyc * 4 }, () => [1 + (R() - .5) * .3, (R() - .5) * .01]);
  const bl = new Float32Array(N); { let l = 0; for (let i = 0; i < N; i++) { l += ((R() * 2 - 1) - l) * .42; bl[i] = l; } }
  const ligne = d => { const b = new Float32Array(Math.max(2, d * S | 0)); let i = 0; return { l: () => b[i], e: v => { b[i] = v; i = (i + 1) % b.length; } }; };
  const tube = ligne(.0118), col = [.0021, .0026, .0033, .0040].map(ligne), sil = [.00083, .00117, .00151, .00193].map(ligne); let lt = 0, a1 = 0, a2 = 0, bas = 0, dc = 0, gr = 0; const lc = [0, 0, 0, 0], k1 = 1 - Math.exp(-TAU * 1500 / S), k2 = 1 - Math.exp(-TAU * 95 / S), k3 = 1 - Math.exp(-TAU * Math.max(240, f * 11) / S);
  for (let tour = 0; tour < 2; tour++) for (let i = 0; i < N; i++) { // premier passage : la ligne se remplit ; second : la boucle se referme sans couture
    const ph = i / N * cyc; let s = 0, adm = 0, bloc = 0;
    for (let c = 0; c < 4; c++) {
      const u = ph + c / 4, n = (Math.floor(u) * 4 + c) % ex.length; let t = u - Math.floor(u) + cy[c][1] + ex[n][1]; if (t < 0) t += 1; const A = cy[c][0] * ex[n][0];
      const souffle = t < .34 ? (1 - Math.exp(-t * 90)) * Math.exp(-t * 15) : 0, e = souffle * A * (1 + .55 * bl[i]) * 1.6 - (t > .06 && t < .3 ? .16 * Math.sin((t - .06) / .24 * Math.PI) : 0);
      const r = col[c].l(); lc[c] += (r - lc[c]) * .35; const v = e - lc[c] * .52; col[c].e(v); s += v;
      if (t > .36 && t < .62) adm += Math.sin((t - .36) / .26 * Math.PI) * bl[(i * 3) % N]; bloc += t < .12 ? Math.sin(t / .12 * Math.PI) * A : 0;
    }
    const r = tube.l(); lt += (r - lt) * .30; const v = s * .5 - lt * .58; tube.e(v); let m = 0; for (const q of sil) { const w = v + q.l() * .34; q.e(w); m += w; }
    a1 += (m * .25 - a1) * k1; a2 += (a1 - a2) * k1; bas += (bloc - bas) * k2; const x = a2 * 1.5 + bas * .55 + adm * .07; dc += (x - dc) * .0016; if (tour) { gr += ((x - dc) - gr) * k3; out[i] = Math.tanh(((x - dc) - gr) * 2.6 + gr * .42); }
  }
  let e = 0; for (const v of out) e += v * v; e = .2 / Math.sqrt(e / N); for (let i = 0; i < N; i++) out[i] = Math.max(-1, Math.min(1, out[i] * e)); return out;
}
// Boîte automatique imaginaire : la voiture du jeu accélère bien plus vite qu'une vraie, l'oreille suit donc une vitesse un peu lissée.
const MONTE = [5.2, 10.5, 16.8], RAPP = [640, 318, 205, 122], clamp = (x, a, b) => Math.max(a, Math.min(b, x));
export class Moteur {
  constructor(a, sortie, blanc, brun) {
    this.a = a; this.tr = 0; this.on = 0; this.va = 0; this.r = 0; this.ch = 0; this.pas = 0; this.elan = 0; this.der = 0;
    const g = this.g = a.createGain(), f = this.f = a.createBiquadFilter(), p = this.pan = a.createStereoPanner ? a.createStereoPanner() : a.createGain(); g.gain.value = 0; f.type = 'lowpass'; f.frequency.value = 700; f.Q.value = .4; f.connect(g).connect(p).connect(sortie);
    this.b = REGIMES.map(tr => { const d = boucle(tr, a.sampleRate), u = a.createBuffer(1, d.length, a.sampleRate); u.copyToChannel(d, 0); const s = a.createBufferSource(), k = a.createGain(); s.buffer = u; s.loop = true; k.gain.value = 0; s.connect(k).connect(f); s.start(); return { s, k, tr, u }; });
    const bande = (u, type, fr, q, o) => { const s = a.createBufferSource(), k = a.createBiquadFilter(), n = a.createGain(); s.buffer = u; s.loop = true; k.type = type; k.frequency.value = fr; k.Q.value = q; n.gain.value = 0; s.connect(k).connect(n).connect(o); s.start(); return { f: k.frequency, g: n.gain }; };
    this.route = bande(brun, 'bandpass', 420, .5, sortie); this.eau = bande(blanc, 'bandpass', 3200, .4, sortie); this.pneu = bande(blanc, 'bandpass', 940, 9, sortie); this.pneu2 = bande(blanc, 'bandpass', 1420, 12, sortie);
    // une voiture qui passe : le même moteur, au loin, et surtout ses pneus
    const q = this.pp = a.createStereoPanner ? a.createStereoPanner() : a.createGain(); q.connect(sortie); this.pr = bande(brun, 'bandpass', 620, .45, q); { const s = a.createBufferSource(), k = a.createGain(), l = a.createBiquadFilter(); s.buffer = this.b[1].u; s.loop = true; l.type = 'lowpass'; l.frequency.value = 420; k.gain.value = 0; s.connect(l).connect(k).connect(q); s.start(0, .7); this.pm = { r: s.playbackRate, g: k.gain }; }
  }
  demarre() { if (!this.on) { this.tr = 260; this.elan = .5; } this.on = 1; }
  silence() { const t = this.a.currentTime; for (const g of [this.g.gain, this.route.g, this.eau.g, this.pneu.g, this.pneu2.g, this.pr.g, this.pm.g]) g.setTargetAtTime(0, t, .06); }
  // o : null si aucun moteur ne tourne près du joueur ; sinon { v, gaz, gl, mou, g, pan, moi }
  tick(dt, o, passe) {
    const t = this.a.currentTime, s = (p, v, k = .05) => p.setTargetAtTime(v, t, k); if (o && !this.on) this.demarre(); if (!o) this.on = 0;
    const v = o ? o.v : 0; this.va += (v - this.va) * Math.min(1, dt * (v > this.va ? 1.7 : 4.5)); this.elan = Math.max(0, this.elan - dt); if (this.pas > 0) this.pas -= dt;
    if (this.r < 3 && this.va > MONTE[this.r] * (v - this.va < 1 ? .78 : 1)) { /* à allure stable, on passe le rapport plus tôt et le moteur se calme */ this.r++; this.pas = .2; } else if (this.r > 0 && this.va < MONTE[this.r - 1] * .72) this.r--;
    const gaz = o ? this.pas > 0 ? .05 : o.gaz ? (v - this.va > 1 ? 1 : .42) : 0 : 0; this.ch += (gaz - this.ch) * Math.min(1, dt * 7); this.der = this.der * .96 + (Math.random() - .5) * .006;
    const but = o ? Math.max(850 + (o.gaz && v < 2 ? 500 : 0), RAPP[this.r] * this.va + 300, this.elan > .12 ? 1900 : 0) : 120; this.tr += (but - this.tr) * Math.min(1, dt * (o ? this.elan > 0 ? 9 : 7 : 5)); const tr = clamp(this.tr * (1 + this.der), 300, 5200);
    for (let i = 0; i < 4; i++) { const b = this.b[i], a = REGIMES[i - 1], z = REGIMES[i + 1]; let w = 1; if (tr < b.tr && a) w = clamp((tr - a) / (b.tr - a) * 1.6 - .3, 0, 1); else if (tr > b.tr && z) w = 1 - clamp((tr - b.tr) / (z - b.tr) * 1.6 - .3, 0, 1); s(b.k.gain, Math.sin(w * Math.PI / 2), .03); s(b.s.playbackRate, tr / b.tr, .03); }
    s(this.f.frequency, 420 + tr * .22 + this.ch * 1100, .05); s(this.g.gain, o ? (.26 + this.ch * .26 + tr * .000022) * (o.g ?? 1) : 0, o ? .07 : .16); if (this.pan.pan) s(this.pan.pan, o?.pan || 0);
    const moi = o?.moi ? 1 : 0; s(this.route.g, moi * Math.min(.30, v * .0135), .12); s(this.route.f, 260 + v * 24, .12); s(this.eau.g, moi * (o?.mou || 0) * Math.min(.07, v * .0034), .15);
    const gl = moi * clamp(((o?.gl || 0) - 5) / 12, 0, 1); s(this.pneu.g, gl * .34, gl ? .04 : .09); s(this.pneu2.g, gl * .16, gl ? .04 : .09); s(this.pneu.f, 860 + v * 8 + Math.random() * 40, .06);
    s(this.pr.g, passe ? passe.g * .30 : 0, .15); s(this.pr.f, passe ? 420 + passe.v * 30 : 500, .2); s(this.pm.g, passe ? passe.g * .16 : 0, .15); s(this.pm.r, passe ? passe.r : 1, .15); if (this.pp.pan) s(this.pp.pan, passe?.pan || 0, .1);
  }
}
