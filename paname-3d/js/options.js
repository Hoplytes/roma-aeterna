// Réglages graphiques : préréglages, réglages fins, mode automatique et compteur d'images par seconde.
import { U } from './materials.js';
const $ = i => document.getElementById(i), dpr = () => window.devicePixelRatio || 1;
const NAMES = { bas: 'Bas', moyen: 'Moyen', eleve: 'Élevé', ultra: 'Ultra' }, ORDER = ['bas', 'moyen', 'eleve', 'ultra'];
// px : pixels de rendu par pixel CSS visés par le préréglage
const PRE = {
  bas: { px: .75, sh: 1024, ao: 0, bloom: 0, dist: 350, life: .35, aa: 0, trees: 0, det: 0, refl: 0, fx: 0 },
  moyen: { px: 1, sh: 2048, ao: 14, bloom: 1, dist: 480, life: .65, aa: 2, trees: 1, det: 0, refl: 0, fx: 1 },
  eleve: { px: 1.5, sh: 4096, ao: 14, bloom: 1, dist: 620, life: 1, aa: 4, trees: 2, det: 1, refl: 1, fx: 1 },
  ultra: { px: 2, sh: 8192, ao: 28, bloom: 1, dist: 1100, life: 1.35, aa: 8, trees: 3, det: 1, refl: 1, fx: 1 },
};
const preset = n => { const { px, ...o } = PRE[n], d = dpr(), t = n === 'ultra' ? Math.max(1.5, Math.min(d, px)) : Math.min(d, px); return { ...o, res: Math.round(t / d * 20) * 5 }; };
const FIELDS = ['res', 'sh', 'aa', 'ao', 'bloom', 'dist', 'trees', 'life', 'det', 'refl', 'fx'];
export class Options {
  constructor({ setWeather, farS, mirror, R, sun, post, city, life, touch, resize, load, save, toast, closed }) {
    $('o-meteo').onchange = e => setWeather(e.target.value); Object.assign(this, { farS, mirror, R, sun, post, city, life, resize, save, toast, closed });
    const s = load('options', null) || {}; this.mode = s.mode === 'perso' || s.mode === 'auto' || PRE[s.mode] ? s.mode : 'auto'; this.level = touch ? 'moyen' : 'eleve'; if (this.mode === 'auto' && PRE[s.level]) this.level = s.level;
    this.v = { ...preset(PRE[this.mode] ? this.mode : this.level) }; if (this.mode === 'perso') for (const f of FIELDS) if (Number.isFinite(s.v?.[f])) this.v[f] = s.v[f];
    this.fps = !!s.fps; this.scale = 1; this.good = 0; this.peak = !!s.peak; this.acc = []; this.n = 0; this.t = 0; this.open = false;
    document.querySelectorAll('[name=preset]').forEach(r => r.onchange = () => this.choose(r.value));
    for (const f of FIELDS) $('o-' + f).addEventListener(f === 'res' ? 'change' : 'input', () => { this.v[f] = +$('o-' + f).value; this.mode = 'perso'; this.scale = 1; this.apply(); });
    $('o-res').addEventListener('input', () => $('o-resv').textContent = $('o-res').value + ' %');
    $('o-fps').onchange = e => { this.fps = e.target.checked; this.sync(); this.store(); };
    $('o-close').onclick = () => this.toggle(false); for (const b of document.querySelectorAll('[data-options]')) b.onclick = () => this.toggle();
    this.apply();
  }
  choose(m) { this.mode = m; this.scale = 1; if (m === 'auto') { this.peak = false; this.good = 0; this.v = preset(this.level); } else if (PRE[m]) this.v = preset(m); this.apply(); }
  store() { this.save('options', { mode: this.mode, level: this.level, peak: this.peak, v: this.v, fps: this.fps }); }
  apply() {
    const v = this.v, { R, sun, post, city, life } = this, max = R.capabilities.maxTextureSize;
    this.ratio = Math.max(.35, Math.min(3, dpr() * v.res / 100 * this.scale)); R.setPixelRatio(this.ratio); this.resize();
    const on = v.sh > 0, sz = Math.min(v.sh, max); if (sun.castShadow !== on) sun.castShadow = on;
    if (on && sun.shadow.mapSize.x !== sz) { sun.shadow.mapSize.set(sz, sz); sun.shadow.map?.dispose(); sun.shadow.map = null; } sun.shadow.normalBias = sz < 2048 ? .16 : sz < 4096 ? .1 : .06;
    post.set(v); const fs = on && v.sh >= 2048; if (this.farS.l.castShadow !== fs) { this.farS.l.castShadow = this.farS.l.visible = fs; this.farS.p.set(1e9, 0, 0); } this.mirror.on = !!v.refl; city.fineOn = !!v.det; U.uAA.value = v.aa ? 1 : 0; city.radiusSet = v.dist; city.detail = v.dist * .53; city.lod = v.trees; city.forest.dirty = true; life.nc = Math.min(58, Math.round(42 * v.life)); life.np = Math.min(210, Math.round(150 * v.life)); life.trim();
    this.acc = []; this.sync(); this.store();
  }
  sync() {
    document.querySelectorAll('[name=preset]').forEach(r => r.checked = r.value === this.mode); $('o-perso').hidden = this.mode !== 'perso'; $('o-auto').hidden = this.mode !== 'auto'; $('o-auto').textContent = `Niveau choisi pour ton appareil : ${NAMES[this.level]}. Il monte si ta machine a de la marge et baisse sous 40 images par seconde.`;
    for (const f of FIELDS) $('o-' + f).value = this.v[f]; $('o-resv').textContent = this.v.res + ' %'; $('o-fps').checked = this.fps; $('fps').hidden = !this.fps;
  }
  toggle(o = !this.open) { this.open = o; $('options').hidden = !o; if (o) { this.sync(); $('options').scrollTop = 0; document.querySelector('[name=preset]:checked')?.focus(); $('o-close').focus({ preventScroll: true }); } else this.closed(); }
  // appelé à chaque image avec la durée réelle de la précédente (ms) ; stable : la ville est chargée et le joueur est en jeu
  tick(ms, stable) {
    this.n++; this.t += ms; if (this.t > 500) { const f = Math.round(this.n * 1000 / this.t), s = `${f} images/s`; if (this.fps) $('fps').textContent = s; if (this.open) $('o-live').textContent = `${s} · ${this.post.w} × ${this.post.h} pixels`; this.n = this.t = 0; }
    if (this.mode !== 'auto' || !stable || document.hidden || ms > 400) { this.acc.length = 0; return; }
    this.acc.push(ms); if (this.acc.length < 120) return; const m = this.acc.sort((a, b) => a - b)[60]; this.acc = []; const i = ORDER.indexOf(this.level);
    if (m < 17.6) { if (++this.good >= 3 && i < 3 && !this.peak) { this.good = 0; this.level = ORDER[i + 1]; this.v = preset(this.level); this.apply(); this.toast(`Ta machine a de la marge : graphismes en ${NAMES[this.level]}.`); } return; } this.good = 0; if (m < 25) return; this.peak = true; if (i > 0) { this.level = ORDER[i - 1]; this.v = preset(this.level); this.apply(); this.toast(`Graphismes réglés sur ${NAMES[this.level]} pour rester fluide.`); } else if (this.scale > .6) { this.scale *= .85; this.apply(); }
  }
}
