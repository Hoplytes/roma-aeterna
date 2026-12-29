// Arène d'essai : une arme dans chaque main, contre un voyou, un prétorien et un arbalétrier.
// Module à part, chargé seulement depuis l'écran titre : il ne touche ni à la partie en cours, ni aux sauvegardes.
// Tous les réglages du combat sont en tête de fichier (ARMES, GESTES, ENNEMIS, REGLES).
import { E, SP, NL, px, py, clamp, wrap, store, touch, D2, rnd, fl, dessine, vise, sous, resize, ajoutePage } from './moteur.js';
import { son } from './son.js';
const sin = Math.sin, cos = Math.cos, PI2 = Math.PI * 2, ang = (dx, dz) => Math.atan2(-dx, -dz), $ = i => document.getElementById(i);

// ================= réglages =================
export const REGLES = {
  pv: 100, endurance: 100, regain: 46, attente: .55, attenteVide: 1.1,
  marche: 4.3, course: 7.2, cible: 3.8, garde: 2.6,
  roulade: { d: .60, cout: 21, v: 11.8, inv: [.04, .60] },
  parade: .18, etourdiParade: 2.1, posca: 3, soin: 45,
};
// dg dégâts, eq choc (ce qui brise la garde et l'équilibre), cout endurance, d durée en secondes, po allonge en mètres
export const ARMES = {
  glaive: { n: 'Glaive', dg: 14, eq: 1, cout: 15, d: .68, po: 2.6, lourd: { dg: 31, eq: 3, cout: 32, d: 1.26 }, crit: 3.8, traine: [.86, .88, .94] },
  masse: { n: 'Masse', dg: 20, eq: 2.4, cout: 27, d: 1.06, po: 2.45, lourd: { dg: 45, eq: 6, cout: 42, d: 1.62 }, crit: 2.6, traine: [1, .82, .6] },
  ecu: { n: 'Bouclier', bloc: .85, fuite: 0 },
};
const DEUX = { dg: 1.25, eq: 1.35, cout: 1.2, d: 1.08, po: .2, bloc: 1.55, fuite: .45 };
// hit : part du geste où l'arme touche ; el : élan [début, fin, vitesse]
const LEGER = { hit: [.46, .64], el: [.36, .60, 5.2], arc: 1.3 }, LOURD = { hit: [.53, .68], el: [.46, .62, 8.5], arc: .9, lourd: 1 };
const GESTES = { coup: LEGER, coup2: LEGER, coup3: { ...LEGER, dg: 1.4, eq: 1.5, d: 1.18, arc: .95 }, lourd: LOURD, gcoup: LEGER, gcoup2: LEGER, glourd: LOURD, dcoup: LEGER, dcoup2: LEGER, dlourd: LOURD };
const SUITE = { coup: 'coup2', coup2: 'coup3', gcoup: 'gcoup2', dcoup: 'dcoup2' }, FIN = .72;
const atq = (n, po, arme, dg, o) => ({ n, po, arme, frappe: .20, repos: .85, dg, av: 5, p: 1, ...o });
// arme : durée de l'élan, le temps qu'a le joueur pour réagir
export const ENNEMIS = {
  voyou: { s: 'voyou', n: 'Voyou à la barre', pv: 62, v: 3.5, r: .42, eq: 2.6, atq: [atq('coup', 2.4, .60, 14), atq('coup', 2.4, .58, 12, { p: .5, suite: ['coup2'] }), atq('lourd', 2.7, 1.0, 26, { repos: 1.3, av: 7, p: .5, lourd: 1 })] },
  dague: { s: 'voyou2', n: 'Voyou à la dague', pv: 46, v: 4.2, r: .40, eq: 1.9, atq: [atq('coup', 2.0, .42, 9, { suite: ['coup2'], av: 6.5 }), atq('coup2', 2.0, .42, 9, { av: 6.5 })] },
  pretorien: { s: 'pretorien', n: 'Prétorien', pv: 130, v: 2.7, r: .48, eq: 8, armure: 1, pare: 1, atq: [atq('coup', 2.6, .66, 19, { suite: ['coup2'], repos: 1.05 }), atq('coup', 2.6, .66, 19, { repos: .95 }), atq('lourd', 2.9, 1.08, 34, { repos: 1.45, av: 7, p: .6, lourd: 1 }), atq('estoc', 3.7, .74, 22, { repos: 1.15, av: 12, p: .6 })] },
  arbaletrier: { s: 'arbaletrier', n: 'Arbalétrier', pv: 42, v: 3.4, r: .40, eq: 1.6, tir: { po: 17, arme: 1.05, fige: .20, v: 27, dg: 24, rech: 2.3 }, atq: [atq('coup', 2.0, .50, 8, { kb: 11, repos: 1.1 })] },
};
export const COMBATS = [
  { k: 'voyou', n: 'Un voyou', l: ['voyou'], d: 'Pour prendre les commandes en main.' },
  { k: 'bande', n: 'Trois voyous', l: ['voyou', 'dague', 'voyou'], d: 'Faibles seuls, dangereux ensemble.' },
  { k: 'pretorien', n: 'Le prétorien', l: ['pretorien'], d: 'Il pare et punit les coups trop pressés.' },
  { k: 'arbaletrier', n: 'L’arbalétrier', l: ['arbaletrier'], d: 'Redoutable de loin, fragile de près.' },
  { k: 'trois', n: 'Les trois ensemble', l: ['voyou', 'pretorien', 'arbaletrier'], d: 'Le vrai test.' },
];

// ================= état =================
let J = null, on = false, SA = null, page = 0, combat = null, fin = 0, tl = 0, snap = true, arret = 0, charge_ = null;
const DR = ['glaive', 'masse'], GA = ['ecu', 'glaive', 'masse', null];
const p = { x: 0, y: 0, z: 0, a: 0, r: .35, mode: 'pied' }, EQ = Object.assign({ d: 'glaive', g: 'ecu', deux: 0, dos: 0 }, store.get('arene', {}));
if (!DR.includes(EQ.d)) EQ.d = 'glaive'; if (!GA.includes(EQ.g)) EQ.g = 'ecu';
const M = { S: { q: 0 }, p, ens: [], play: true, pause: false, boss: null, dial: null, course: null, monture: null, VIE: null };
let bal = [], parts = [], taches = [], tenu = { d: 0, g: 0 }, tenuT = { d: 0, g: 0 }, ST = {}, T = 0;
const souris = { x: 0, y: 0, t: 0 }, K = () => J.K;
const part = (x, y, z, vx, vy, vz, t, r, c, doux = 0, g = 0) => { if (parts.length < 360) parts.push({ x, y, z, vx, vy, vz, t, T: t, r, c, doux, g }); };
const poussiere = (o, n) => { for (let i = 0; i < n; i++) part(o.x + (rnd() - .5) * .8, .15, o.z + (rnd() - .5) * .8, (rnd() - .5) * 2, .8 + rnd(), (rnd() - .5) * 2, .45 + rnd() * .3, 3 + rnd() * 3, [.58, .50, .42]); };
const eclats = (x, y, z, n, c) => { for (let i = 0; i < n; i++) { const a = rnd() * PI2, v = 3 + rnd() * 6; part(x, y, z, sin(a) * v, 2 + rnd() * 4, cos(a) * v, .22 + rnd() * .2, 1.4, c, 0, 14); } };
const onde = (x, z, c, R) => parts.push({ onde: 1, x, y: 0, z, c, R, t: .5, T: .5 });
const sang = (e, a, n) => { for (let i = 0; i < n; i++) { const b = a + (rnd() - .5) * 1.1, v = 2 + rnd() * 5; part(e.x, 1.2 + rnd() * .5, e.z, -sin(b) * v, 1 + rnd() * 3, -cos(b) * v, .35 + rnd() * .25, 1.3 + rnd() * .8, [.45, .03, .04], 0, 13); } const d = .4 + rnd() * .9; if (taches.length > 110) taches.shift(); taches.push([e.x - sin(a) * d + (rnd() - .5) * .5, e.z - cos(a) * d + (rnd() - .5) * .5, 1.5 + rnd() * 3 + n * .15]); };
// bruitages : plusieurs prises superposées ; o.x, o.z situent le son
const bruit = (n, o, sinon) => son.coup(n, o) || sinon?.(), ici = (e, g = 1, o) => ({ x: e.x, z: e.z, g, ...o });
// l'éclair du choc, bref et blanc, puis la caméra poussée dans le sens du coup
const eclair = (x, y, z, r, c = [1, .9, .7]) => { for (const [t, k, d] of [[.06, .42, 1], [.045, .16, 0]]) { part(x, y, z, 0, 0, 0, t, r * k, c, d); parts[parts.length - 1].reel = 1; } };
const pousseCam = (a, v) => { const X = (-sin(a) - cos(a)) * .7, Y = (sin(a) - cos(a)) * .35; E.choc[0] = X * v; E.choc[1] = Y * v; };
// giclée : un jet dans le sens du coup, dont les gouttes tachent le sol
const jet = (e, a, n, v0 = 5) => { for (let i = 0; i < n; i++) { const b = a + (rnd() - .5) * .55, v = v0 * (.35 + rnd() * .9); part(e.x, 1.1 + rnd() * .6, e.z, -sin(b) * v, 1.5 + rnd() * 3.4, -cos(b) * v, .9, 1.2 + rnd() * 1.4, [.50, .02, .03], 0, 13); parts[parts.length - 1].goutte = 1; } };
const secoue = v => { E.secousse = Math.max(E.secousse, v); }, freine = v => { arret = Math.max(arret, v); }, tremble = (o, v) => { o.tr = o.tr0 = Math.max(arret, .09); o.tv = v; };
// ---- déplacements : on glisse le long des murs
const mur = (x, z) => !!(fl(x, z) & 1) || Math.abs(x - SA.x) > SA.W / 2 - .4 || Math.abs(z - SA.z) > SA.D / 2 - .4;
const va = (o, a, d) => { const N = Math.max(1, Math.ceil(Math.abs(d) / .2)); let bouge = true; for (let i = 0; i < N; i++) { const dx = -sin(a) * d / N, dz = -cos(a) * d / N, r = o.r || o.def.r, libre = (x, z) => !mur(x + Math.sign(dx) * r * .7, z + Math.sign(dz) * r * .7) && !mur(x, z); if (libre(o.x + dx, o.z + dz)) { o.x += dx; o.z += dz; } else if (Math.abs(dx) > 1e-4 && libre(o.x + dx, o.z)) o.x += dx; else if (Math.abs(dz) > 1e-4 && libre(o.x, o.z + dz)) o.z += dz; else bouge = false; } return bouge; };
const recul = (o, dt, f) => { if (!o.kx && !o.kz) return; const v = D2(o.kx, o.kz); va(o, ang(o.kx, o.kz), v * dt); const k = 1 - Math.min(1, dt * f); o.kx *= k; o.kz *= k; if (v < .3) o.kx = o.kz = 0; };
const pousse = (o, a, v) => { o.kx = -sin(a) * v; o.kz = -cos(a) * v; };

// ================= héros =================
const vers = e => ang(e.x - p.x, e.z - p.z), dist = e => D2(e.x - p.x, e.z - p.z), vifs = () => M.ens.filter(e => e.pv > 0);
const armeG = () => EQ.deux ? null : EQ.g, bouclier = () => armeG() === 'ecu', peutGarde = () => EQ.deux || bouclier();
const depense = c => { p.en = Math.max(0, p.en - c); p.enT = p.en <= 0 ? REGLES.attenteVide : REGLES.attente; };
const fini = () => { const A = p.act; if (!A) return true; const u = A.t / A.d; return A.k ? u >= FIN : A.n === 'roulade' ? u >= .84 : /impact/.test(A.n) ? A.t > .16 : false; };
const agit = (n, d, o) => { p.act = { n, d, t: 0, vus: new Set(), ...o }; return p.act; };
const versSouris = () => { if (touch || souris.t <= 0) return null; const [x, z] = sous(souris.x, souris.y, .8); return ang(x - p.x, z - p.z); };
const pres = (a, R, c) => { let m = null, s0 = 1e9; for (const e of vifs()) { const d = dist(e), w = Math.abs(wrap(vers(e) - a)); if (d > R || w > c) continue; if (d + w * 5 < s0) { s0 = d + w * 5; m = e; } } return m; };
const oriente = () => { if (p.vise) return vers(p.vise); const s = versSouris(), a = s ?? J.dirV()?.[0] ?? p.a, c = pres(a, 4.6, s === null ? 1 : .45); return c ? vers(c) : a; };
// coup critique : ennemi étourdi par une parade ou un choc, ou pris de dos quand on le verrouille
const proie = () => { const e = p.vise || pres(p.a, 2.6, .9); if (!e || e.pv <= 0 || dist(e) > 2.6) return null; if (e.etourdi > 0 && e.ouvert) return [e, 'face']; if (p.vise === e && e.e !== 'frappe' && Math.abs(wrap(e.a - vers(e))) < .8) return [e, 'dos']; return null; };
function frappe(m) {
  const arme = m === 'd' ? EQ.d : armeG(); if (!arme || arme === 'ecu') return;
  if (p.en <= 0) return son.vide(); const W = ARMES[arme], q = m === 'd' && proie();
  if (q) { const [e, sens] = q; p.a = vers(e); agit('estoc', .95, { crit: e, sens, w: arme, main: 'd' }); p.inv = .95; e.fige = .62; depense(W.cout); son.leve(); return; }
  const pre = m === 'g' ? 'g' : EQ.deux ? 'd' : '', av = p.dern, suite = T - (p.tc ?? -9) < 1.2 && av?.main === m && av?.deux === EQ.deux, n = suite && SUITE[av.n] || pre + 'coup';
  p.a = oriente(); lance(n, m, arme); p.dern = { n, main: m, deux: EQ.deux };
}
function lance(n, m, arme) { const W = ARMES[arme], G = GESTES[n], w = G.lourd ? W.lourd : W, x = EQ.deux && m === 'd' ? DEUX : { dg: 1, eq: 1, cout: 1, d: 1, po: 0 }; agit(n, w.d * x.d * (G.d || 1), { k: G, w: arme, main: m, dg: w.dg * x.dg * (G.dg || 1), eq: w.eq * x.eq * (G.eq || 1), po: W.po + x.po }); depense(w.cout * x.cout); p.tc = T; }
function roule() { if (p.en <= 0) return son.vide(); const d = J.dirV(), a = d ? d[0] : p.vise ? vers(p.vise) + Math.PI : p.a + Math.PI; agit('roulade', REGLES.roulade.d, { a }); p.a = a; p.dern = null; depense(REGLES.roulade.cout); son.roulade(); poussiere(p, 5); ST.roulades++; }
function boit() { if (!p.posca) return dit('Plus de posca'); if (p.pv >= REGLES.pv) return; agit('boit', 1.2); }
const ORDRES = { d: () => frappe('d'), g: () => frappe('g'), roule, boit };
const ordre = n => { if (page || p.mort || fin) return; if (!fini()) { p.tampon = { n, t: .42 }; return; } p.tampon = null; ORDRES[n](); };
const presse = m => { if (page) return; tenu[m] = 1; tenuT[m] = T; if (m === 'g' && peutGarde()) { p.gv = 1; return; } if (m === 'g' && !armeG()) return; ordre(m); }, lache = m => { tenu[m] = 0; if (m === 'g') p.gv = 0; };
const verrou = () => { if (page) return; if (p.vise) { p.vise = null; return son.clic(); } const a = versSouris() ?? p.a, l = vifs().sort((e, f) => dist(e) + Math.abs(wrap(vers(e) - a)) * 3.5 - dist(f) - Math.abs(wrap(vers(f) - a)) * 3.5); if (l[0]) { p.vise = l[0]; son.vise(); } };
const autre = s => { const l = vifs().sort((e, f) => vers(e) - vers(f)); if (!p.vise || l.length < 2) return p.vise || verrou(); p.vise = l[(l.indexOf(p.vise) + s + l.length) % l.length]; son.vise(); };
const change = m => { if (page || p.act && !fini()) return; if (m === 'd') EQ.d = DR[(DR.indexOf(EQ.d) + 1) % DR.length]; else if (m === 'g') { EQ.g = GA[(GA.indexOf(EQ.g) + 1) % GA.length]; EQ.deux = 0; } else EQ.deux = EQ.deux ? 0 : 1; p.gv = 0; p.dern = null; garde_(); son.arme(1); hud(1); };
const garde_ = () => store.set('arene', EQ);

function heros(dt) {
  p.inv = Math.max(0, p.inv - dt); recul(p, dt, 8); p.enT -= dt;
  if (p.enT <= 0 && !p.act?.k && !p.garde) p.en = Math.min(REGLES.endurance, p.en + dt * REGLES.regain); /* rien ne remonte tant qu'on se protège */
  if (p.vise && p.vise.pv <= 0) p.vise = null; if (p.tampon && (p.tampon.t -= dt) <= 0) p.tampon = null;
  const A = p.act; if (A) {
    A.t += dt; const u = A.t / A.d, k = A.k;
    if (k) {
      // bouton gardé enfoncé : le coup léger devient un coup lourd, qu'on peut retenir un instant
      if (!k.lourd && tenu[A.main] && A.t > .2 && u < k.hit[0] && T - tenuT[A.main] > .2 && p.en > 0) { const a = p.a, W = ARMES[A.w]; p.en = Math.min(REGLES.endurance, p.en + W.cout); lance((A.main === 'g' ? 'g' : EQ.deux ? 'd' : '') + 'lourd', A.main, A.w); p.act.t = .24; p.a = a; p.dern = null; son.tend(); return; }
      if (k.lourd && tenu[A.main] && u > .42 && u < .5 && (A.charge = (A.charge || 0) + dt) < .7) { A.t -= dt; if (rnd() < dt * 26) part(p.x + (rnd() - .5) * 1.6, .3 + rnd() * 2, p.z + (rnd() - .5) * 1.6, 0, 1.4, 0, .4, 2.4, [1, .85, .45], 1); }
      if (u < k.hit[0]) p.a += wrap(oriente() - p.a) * Math.min(1, dt * 6);
      if (u > k.el[0] && u < k.el[1] && !vifs().some(e => dist(e) < 1.15 + e.def.r && Math.abs(wrap(vers(e) - p.a)) < .8)) va(p, p.a, dt * k.el[2]);
      if (A.t > A.d * k.hit[0] - (k.lourd ? .15 : .09) && !A.son) { A.son = 1; bruit(A.w === 'masse' ? 'airM' : k.lourd ? 'airL' : 'air', { g: k.lourd ? 1.1 : .8 }, () => son.epee(k.lourd || A.w === 'masse')); if (k.lourd) son.baisse(.35); }
      if (u > k.hit[0] && u < k.hit[1]) for (const e of vifs()) { if (A.vus.has(e)) continue; const d = dist(e), w = Math.abs(wrap(vers(e) - p.a)); if (d < A.po + e.def.r && w < (d < 1.4 ? 1.9 : k.arc)) { A.vus.add(e); touche(e, A.dg * (1 + (A.charge || 0) * .5), vers(e), { lourd: k.lourd, eq: A.eq, masse: A.w === 'masse', main: 1 }); if (p.act !== A) return; } }
      if (k.lourd && u > k.hit[0] + .05 && !A.sol) { A.sol = 1; poussiere({ x: p.x - sin(p.a) * 1.6, z: p.z - cos(p.a) * 1.6 }, 8); secoue(.35); }
    } else if (A.crit) {
      const e = A.crit, but = 1.25 + e.def.r; p.a = vers(e); if (u < .45 && dist(e) > but) va(p, p.a, Math.min(dt * 7, dist(e) - but));
      if (u > .46 && !A.fait) { A.fait = 1; const W = ARMES[A.w]; ST.critiques++; const M_ = A.w === 'masse'; bruit(M_ ? 'ecrase' : 'perce', ici(e, 1.25, { rv: .3 }), () => son.critique(e.x, e.z)); son.baisse(.12); touche(e, W.dg * W.crit * (EQ.deux ? DEUX.dg : 1), p.a, { crit: 1, eq: 0, lourd: 1, masse: M_ }); dit(A.sens === 'dos' ? 'Coup dans le dos' : 'Coup critique'); }
      if (u > .70 && A.fait && !A.sorti) { A.sorti = 1; if (A.w !== 'masse') bruit('arrache', ici(e, 1)); jet(e, p.a + Math.PI, 16, 4); jet(e, p.a, 12, 5); taches.push([e.x, e.z, 7]); secoue(.3); }
    } else if (A.n === 'roulade') { p.a = A.a; const R = REGLES.roulade; if (u > R.inv[0] && u < R.inv[1]) p.inv = Math.max(p.inv, .04); va(p, p.a, dt * R.v * (u < .7 ? 1 - u * .35 : (1 - u) * 1.4)); }
    else if (A.n === 'boit') { if (u > .62 && !A.bu) { A.bu = 1; p.posca--; p.pv = Math.min(REGLES.pv, p.pv + REGLES.soin); son.boit(); for (let i = 0; i < 10; i++) part(p.x + (rnd() - .5) * 1.2, rnd() * 2, p.z + (rnd() - .5) * 1.2, 0, 1.5, 0, .7, 2, [.6, .95, .5], 1); } const d = J.dirV(); if (d) { p.a += wrap(d[0] - p.a) * Math.min(1, dt * 5); va(p, d[0], dt * 1.6); } }
    if (p.tampon && fini()) { const n = p.tampon.n; p.tampon = null; ORDRES[n](); if (p.act !== A) return; }
    if (A.t >= A.d && !p.mort) p.act = null; else { p.v *= .8; p.garde = /impact/.test(A.n) && p.gv ? 1 : 0; return; }
  }
  if (p.mort) return;
  const g = p.gv && peutGarde() ? 1 : 0; if (g && !p.garde) { p.gt = T; son.leve(); } p.garde = g;
  const d = J.dirV(), k = K(), court = (k.ShiftLeft || k.ShiftRight || touch && d && d[1] > .92) && d && p.en > 0 && !p.garde && !(p.essouf > T);
  if (court && p.v > 5) { p.en -= dt * 13; p.enT = .4; if (p.en <= 0) { p.en = 0; p.essouf = T + 1.2; p.enT = 1; } }
  const va_ = p.vise && !court ? vers(p.vise) : null, max = (p.garde ? REGLES.garde : court ? REGLES.course : p.vise ? REGLES.cible : REGLES.marche) * (d ? 1 + .34 * Math.abs(-sin(d[0]) + cos(d[0])) ** 1.5 * .595 : 1);
  if (va_ !== null) p.a += wrap(va_ - p.a) * Math.min(1, dt * 14); else if (p.garde && !touch && versSouris() !== null) p.a += wrap(versSouris() - p.a) * Math.min(1, dt * 12); else if (d) p.a += wrap(d[0] - p.a) * Math.min(1, dt * (p.garde ? 8 : 20));
  if (d) { p.v += clamp(max * d[1] - p.v, -36 * dt, 34 * dt); va(p, d[0], p.v * dt); p.rec = Math.abs(wrap(d[0] - p.a)) > 1.7 ? -1 : 1; } else p.v = Math.max(0, p.v - 34 * dt);
  p.ph += p.v * dt * (p.rec || 1); if (p.v > 6 && rnd() < dt * 7) poussiere(p, 1);
}

// ================= coups donnés et reçus =================
const etourdit = (e, t) => { e.etourdi = Math.max(e.etourdi || 0, t); e.e = 'suit'; e.te = .3; e.k = null; e.suite = null; e.eq_ = 0; e.ouvert = 1; e.presse = 0; son.etourdi(e.x, e.z); };
const pare = e => e.def.pare && !(e.etourdi > 0) && ['suit', 'pare'].includes(e.e);
// ennemi de dos : il ne sait pas qu'on est là, jusqu'à un coup, un passage devant lui ou une course trop près
const alerte = () => { for (const e of vifs()) if (e.e === 'guet') { e.e = 'suit'; e.te = .45 + rnd() * .4; e.bar = 2; } };
function touche(e, dg, a, o) {
  if (e.pv <= 0) return; alerte(); const face = Math.abs(wrap(e.a - (a + Math.PI))) < 1.2, bx = e.x - sin(e.a) * .6, bz = e.z - cos(e.a) * .6;
  if (!o.crit && face && pare(e)) {
    if (e.presse >= 2 && !o.lourd) { // trop pressé : il pare et riposte
      e.presse = 0; ST.punis++; bruit('parade', ici(e, 1.1, { rv: .4 }), () => son.parade()); son.baisse(.3); eclair(bx, 1.4, bz, 26); pousseCam(a + Math.PI, 5); eclats(bx, 1.4, bz, 18, [1, .95, .7]); onde(e.x, e.z, [1, .5, .3], 2.6); freine(.12); secoue(.5); agit('brise', .85); p.tampon = null; p.garde = 0; pousse(p, a + Math.PI, 3); dit('Il a paré : trop pressé'); attaque(e, { ...e.def.atq.find(k => k.n === 'estoc'), arme: .42 }); return; }
    e.presse = (e.presse || 0) + 1; e.pt = 1.25; e.eq_ = (e.eq_ || 0) + o.eq * (o.lourd ? 1.25 : .6); e.pv = Math.max(1, e.pv - dg * (o.masse ? .3 : .08)); e.bar = 5; bruit(o.lourd || o.masse ? 'blocL' : 'bloc', ici(e, .95, { rv: .28 }), () => son.bloc(e.x, e.z, o.lourd)); eclats(bx, 1.4, bz, o.lourd ? 16 : 9, [1, .9, .6]); eclair(bx, 1.4, bz, o.lourd ? 22 : 13); freine(.05); tremble(e, .05); pousseCam(a, o.lourd ? 4 : 1.5); pousse(e, a, o.lourd ? 5 : 2);
    if (e.eq_ >= e.def.eq) { etourdit(e, 1.9); bruit('brise', ici(e, 1.15, { rv: .35 }), () => son.brise_(e.x, e.z)); son.baisse(.25); secoue(.6); dit('Garde brisée'); } else { e.e = 'pare'; e.te = .30; if (e.presse >= 2) { e.eclat = .28; son.vise(); } } return; }
  if (e.etourdi > 0 && e.ouvert && !o.crit) dg *= 1.25;
  e.pv -= dg; ST.donnes++; e.flash = .05; e.bar = 5; const L = o.lourd; freine(o.crit ? .17 : L ? .13 : o.masse ? .09 : .065); secoue(o.crit ? .8 : L ? .6 : o.masse ? .28 : .16); pousse(e, a, o.crit ? 3 : L ? 8 : o.masse ? 5 : 3.5); eclats(e.x, 1.4, e.z, L ? 10 : 5, e.def.armure ? [1, .8, .45] : [.52, .05, .05]); sang(e, a, L ? 14 : 8); jet(e, a, o.crit ? 22 : L ? 16 : 5, L ? 7.5 : 5);
  /* ce qu'on touche et avec quoi : chair, os ou métal, tranchant ou contondant */
  if (!o.crit || !o.main && o.trait) bruit((o.masse ? 'masse' : 'lame') + (L ? 'L' : ''), ici(e, L ? 1.35 : 1.25), () => son.impact(e.x, e.z, e.def.armure, L || o.masse));
  if (e.def.armure) bruit('armure', ici(e, o.crit ? .45 : L ? .85 : .7));
  eclair(e.x - sin(a) * -.35, 1.4, e.z - cos(a) * -.35, o.crit ? 34 : L ? 28 : o.masse ? 18 : 14); tremble(e, o.crit ? .16 : L ? .13 : o.masse ? .09 : .06); if (o.main) tremble(p, .025); pousseCam(a, o.crit ? 9 : L ? 7 : o.masse ? 3.5 : 2); if (L) son.baisse(.3);
  if (e.pv > 0 && (L || rnd() < .55)) bruit('cri', ici(e, .5, { q: .05, r: e.voix ||= .86 + rnd() * .2 }));
  if (e.pv <= 0) { e.pv = 0; e.e = 'mort'; e.te = 0; e.etourdi = 0; bruit('agonie', ici(e, .6, { q: .06, r: .88 + rnd() * .16 }), () => son.meurt('humain', e.x, e.z)); bruit('corps', ici(e, 1, { q: .55 })); if (e.def.armure) bruit('mailles', ici(e, .6, { q: .56 })); taches.push([e.x, e.z, 9]); jet(e, a, L ? 20 : 10, L ? 8 : 5); if (L) pousse(e, a, 11); freine(vifs().length ? .16 : .32); /* le dernier coup se savoure */ if (p.vise === e) p.vise = vifs().sort((x, y) => dist(x) - dist(y))[0] || null; if (!vifs().length) termine(1); return; }
  if (o.crit) { e.etourdi = 0; e.ouvert = 0; e.fige = .25; e.e = 'mal'; e.te = .7; return; }
  e.eq_ = (e.eq_ || 0) + o.eq; if (e.eq_ >= e.def.eq && !(e.etourdi > 0)) return etourdit(e, 1.5);
  /* l'armure lourde encaisse sans broncher ; les autres sont interrompus, sauf au moment même de frapper */
  if (!(e.etourdi > 0) && !e.def.armure && e.e !== 'frappe' && !(e.e === 'arme' && e.te < .13)) { e.serie = T - (e.st ?? -9) < 1.4 ? (e.serie || 0) + 1 : 1; e.st = T; e.k = null; e.suite = null; if (e.serie > 2) { e.serie = 0; e.e = 'bond'; e.te = .34; } else { e.e = 'mal'; e.te = L ? .55 : .38; } }
}
function blesse(dg, a, o = {}) { // a : direction du coup ; o.src : l'assaillant
  if (p.inv > 0 || p.mort || fin) { if (p.act?.n === 'roulade') ST.esquives++; return 0; } const face = Math.abs(wrap(p.a - (a + Math.PI))) < 1.25, e = o.src, B = EQ.deux ? DEUX : ARMES.ecu, bx = p.x - sin(p.a) * .7, bz = p.z - cos(p.a) * .7;
  if (p.garde && face) {
    if (!EQ.deux && T - p.gt < REGLES.parade) { /* seul le bouclier pare */ ST.parades++; bruit('parade', { g: 1.25, rv: .45 }, () => son.parade()); son.baisse(.15); eclair(bx, 1.4, bz, 32); if (e && !o.trait) tremble(e, .09); pousseCam(a, 5); eclats(bx, 1.4, bz, 18, [1, .95, .7]); onde(p.x, p.z, [1, .95, .7], 3.2); freine(.16); secoue(.5); p.inv = .25; if (e && !o.trait) etourdit(e, REGLES.etourdiParade); dit('Parade'); return 2; }
    depense(dg * B.bloc * (o.lourd ? 1.2 : 1)); if (B.fuite) p.pv -= dg * B.fuite; pousse(p, a, o.lourd ? 7 : 3.5); secoue(o.lourd ? .5 : .28); freine(.05); eclats(bx, 1.3, bz, 8, [1, .85, .55]); p.inv = .1; ST.bloques++;
    if (p.en <= 0) { agit('brise', 1.1); p.garde = 0; p.tampon = null; bruit('brise', { g: 1.15, rv: .3 }, () => son.brise_()); son.baisse(.25); dit('Garde brisée'); } else { agit(EQ.deux ? 'dimpact' : 'impact', .28); bruit((EQ.deux ? 'bloc' : 'ecu') + (o.lourd ? 'L' : ''), { g: 1, rv: .22 }, () => son.bloc(undefined, undefined, o.lourd)); eclair(bx, 1.3, bz, o.lourd ? 22 : 14); tremble(p, o.lourd ? .09 : .05); pousseCam(a, o.lourd ? 6 : 3); } if (p.pv <= 0) meurt(); return 1; }
  p.pv -= dg; ST.recus++; p.inv = .55; E.mal = .8; secoue(o.lourd ? .9 : .5); freine(.08); pousse(p, a, o.kb ?? (o.lourd ? 9 : 5)); sang(p, a, 8); p.tampon = null; jet(p, a, o.lourd ? 12 : 6, 5); bruit((e && !o.trait && e.t !== 'pretorien' && e.t !== 'dague' ? 'masse' : 'lame') + (o.lourd ? 'L' : ''), { g: o.lourd ? 1.2 : 1 }, () => son.aie()); if (p.pv > 0) bruit('livia', { g: .55, q: .05 }); son.baisse(o.lourd ? .2 : .45); eclair(p.x, 1.4, p.z, o.lourd ? 26 : 15, [1, .6, .5]); tremble(p, o.lourd ? .13 : .07); pousseCam(a, o.lourd ? 8 : 4); if (p.pv <= 0) return meurt(); if (!(p.act?.k?.lourd && p.act.t / p.act.d > .35)) { agit('mal', .40); p.dern = null; } return 0;
}
function meurt() { p.pv = 0; p.mort = 1; p.vise = null; p.garde = 0; agit('chute', .8); bruit('livia', { g: .6, r: .85 }); bruit('corps', { g: 1.1, q: .5 }); son.mort(); termine(0); return 0; }

// ================= ennemis =================
const attaque = (e, k) => { e.e = 'arme'; e.k = k; e.te = e.arme = k.arme; e.lueur = 0; e.hit = 0; };
const choisit = (e, D) => { const l = e.def.atq.filter(k => D < k.po + 1.1); let t = l.reduce((s, k) => s + k.p, 0) * rnd(); for (const k of l) if ((t -= k.p) <= 0) return k; return l[0]; };
const degage = e => { const n = Math.ceil(dist(e)), a = ang(p.x - e.x, p.z - e.z); for (let i = 1; i < n; i++) { const x = e.x - sin(a) * i, z = e.z - cos(a) * i; if (mur(x, z) || M.ens.some(o => o !== e && o.pv > 0 && D2(o.x - x, o.z - z) < .8)) return false; } return true; };
function ennemis(dt) {
  const V = vifs(), att = V.filter(e => !e.def.tir && ['arme', 'frappe'].includes(e.e)).length;
  M.ens = M.ens.filter(e => {
    const d = e.def, dx = p.x - e.x, dz = p.z - e.z, D = D2(dx, dz), A = ang(dx, dz); e.te -= dt; e.bouge = 0; for (const k of ['bar', 'eclat']) e[k] = Math.max(0, (e[k] || 0) - dt); e.eq_ = Math.max(0, (e.eq_ || 0) - dt * .5); if ((e.pt = (e.pt || 0) - dt) <= 0) e.presse = 0;
    recul(e, dt, 7); if (e.e === 'mort') { e.te += dt * 2; return true; }
    for (const o of V) if (o !== e) { const u = e.x - o.x, w = e.z - o.z, l = D2(u, w), m = d.r + o.def.r + .5; if (l < m && l > .01) va(e, ang(u, w), dt * 2); } { const m = d.r + .42; if (D < m && D > .01 && p.act?.n !== 'roulade') { va(e, A + Math.PI, (m - D) * .6); va(p, A, (m - D) * .4); } }
    if (e.fige > 0) { e.fige -= dt; return true; } if (e.etourdi > 0) { if ((e.etourdi -= dt) <= 0) { e.ouvert = 0; e.te = .3; } return true; }
    const tourne = (a, k) => { e.a += wrap(a - e.a) * Math.min(1, dt * k); }, marche = (a, v) => { e.bouge = v; e.ph += v * dt * (Math.abs(wrap(a - e.a)) > 1.7 ? -1 : 1); return va(e, a, v * dt); };
    if (e.e === 'mal' || e.e === 'pare') { if (e.te <= 0) { const v = e.e === 'pare'; e.e = 'suit'; e.te = v ? .7 + rnd() * .5 : .15 + rnd() * .3; if (v && e.presse < 2 && D < 3 && rnd() < .18) attaque(e, d.atq[0]); } return true; }
    if (e.e === 'bond') { e.bouge = 6; e.ph -= dt * 7; va(e, A + Math.PI, dt * 8.5); if (rnd() < dt * 20) poussiere(e, 1); if (e.te <= 0) { e.e = 'suit'; e.te = .25 + rnd() * .3; } return true; }
    if (p.mort || fin) { e.e = 'suit'; return true; }
    if (e.e === 'guet') { if (D < 7 && Math.abs(wrap(A - e.a)) < 1.1 || D < 4.5 && (p.v > 5 || p.act?.n === 'roulade')) { alerte(); son.vise(); dit('Repérée'); } return true; }
    if (e.e === 'vise') { const t = d.tir; if (e.te > t.fige) tourne(ang(p.x - e.x + (p.wx || 0) * .12, p.z - e.z + (p.wz || 0) * .12), 9); else if (!e.lueur) { e.lueur = 1; e.eclat = .2; } if (e.te <= 0) { bal.push({ x: e.x - sin(e.a) * .8, z: e.z - cos(e.a) * .8, y: 1.35, a: e.a, v: t.v, t: 1.6, dg: t.dg, src: e }); bruit('corde', ici(e, 1.1), () => son.bruit(2400, .05, .9, 0, { type: 'highpass' })); e.e = 'tire'; e.te = .28; } return true; }
    if (e.e === 'tire') { if (e.te <= 0) { e.e = 'rech'; e.te = d.tir.rech; } return true; }
    if (e.e === 'rech') { if (e.te <= 0) { e.e = 'suit'; e.te = .25; e.arme_ = 1; } return true; }
    if (e.e === 'arme') { const k = e.k; tourne(A, e.te > e.arme * .3 ? 5 : 1.1); if (!e.lueur && e.te < .2) { e.lueur = 1; e.eclat = .2; } if (e.te > e.arme * .5 && D > k.po) marche(A, d.v * .8); if (e.te <= 0) { e.e = 'frappe'; e.te = k.frappe; bruit(k.lourd ? 'airL' : e.t === 'voyou' ? 'airM' : 'air', ici(e, .8), () => son.epee(k.lourd, e.x, e.z)); } return true; }
    if (e.e === 'frappe') { const k = e.k; if (D > .85 + d.r) marche(e.a, k.av); if (!e.hit && e.te < k.frappe * .6) { e.hit = 1; if (D < k.po + .3 && Math.abs(wrap(A - e.a)) < (k.lourd || k.n === 'estoc' ? .6 : 1.1)) { blesse(k.dg, A, { src: e, lourd: k.lourd, kb: k.kb }); if (e.e !== 'frappe') return true; } if (k.lourd) { poussiere({ x: e.x - sin(e.a) * 1.5, z: e.z - cos(e.a) * 1.5 }, 5); secoue(.25); son.mur(e.x, e.z); } }
      if (e.te <= 0) { const n = k.suite?.[0]; if (n && D < k.po + 1.6) attaque(e, { ...k, n, arme: d.armure ? .46 : .32, suite: null }); else { e.e = 'repos'; e.te = e.rep = k.repos; } } return true; }
    if (e.e === 'repos') { if (e.te < e.rep * .4) tourne(A, 3); if (e.te <= 0) { e.e = 'suit'; e.te = (d.armure ? .35 : .5) + rnd() * .8; } return true; }
    // approche, tour de garde, tir
    e.e = 'suit'; tourne(A, 7); const s = e.sens ||= rnd() < .5 ? 1 : -1;
    if (d.tir) { if (D < 2.2 && e.te <= 0 && !(e.coude > T)) { e.coude = T + 3.6; attaque(e, d.atq[0]); return true; } if (e.te <= 0 && D > 3.2 && D < d.tir.po && degage(e)) { e.e = 'vise'; e.te = e.arme = d.tir.arme; e.lueur = 0; son.leve(); return true; } const c = D < 5 ? 2.75 : D > 11 ? .3 : 1.6; if (!marche(A + s * c, d.v * (D < 5 ? 1.25 : .65))) e.sens = -s; if (D < 5) e.a = A + s * c; return true; }
    const pm = d.atq[0].po, tour = att < 1 || att < 2 && V.length > 2 && rnd() < dt * .6; if (e.te <= 0 && tour && D < (d.armure && rnd() < dt * 2 ? 4.2 : pm + .7)) { attaque(e, choisit(e, D) || d.atq[0]); return true; }
    if (tour && e.te <= 0 || D > 5.5) { if (D > pm * .72) marche(A, d.v * (D > 7 ? 1.35 : 1)); } else { const but = d.armure ? 3 : 3.8; if (!marche(A + s * (D > but + .6 ? .8 : D < but - .6 ? 2.3 : 1.5), d.v * .55)) e.sens = -s; }
    return true;
  });
}
function traits(dt) { bal = bal.filter(b => { b.t -= dt; for (let i = 0; i < 4; i++) { b.x -= sin(b.a) * b.v * dt / 4; b.z -= cos(b.a) * b.v * dt / 4; if (mur(b.x, b.z)) { eclats(b.x, b.y, b.z, 4, [.9, .8, .6]); son.impactF(b.x, b.z); return false; } if (b.renvoi) { for (const e of vifs()) if (D2(e.x - b.x, e.z - b.z) < e.def.r + .45) { touche(e, b.dg, b.a, { eq: 2, crit: 1, trait: 1 }); return false; } } else if (!p.mort && D2(p.x - b.x, p.z - b.z) < .55) { if (p.act?.n === 'roulade' && p.inv > 0) { if (!b.vu) { b.vu = 1; ST.esquives++; } continue; } const r = blesse(b.dg, b.a, { src: b.src, trait: 1, kb: 4 }); if (r === 2) { b.renvoi = 1; b.t = 1.5; const s = b.src?.pv > 0 ? b.src : pres(p.a, 18, 1.2); b.a = s ? vers(s) : p.a; b.v *= 1.2; return true; } return false; } } return b.t > 0; }); }

// ================= dessin =================
const pose = () => { const A = p.act, w8 = v => ((Math.floor(p.ph * v) % 8) + 8) % 8, dx = EQ.deux ? 'd' : ''; if (A) return [A.n, Math.min(.99, A.n === 'chute' ? A.t / .7 : A.t / A.d)]; if (p.garde) return [dx + (p.v > .3 ? 'gmarche' : 'garde'), p.v > .3 ? w8(2.2) : Math.floor(T * 1.8) % 2]; if (p.v > 5.8) return ['course', w8(1.55)]; if (p.v > .3) return [dx + 'marche', w8(1.9)]; return [dx + 'idle', Math.floor(T * (EQ.deux ? 1.6 : 3)) % (EQ.deux ? 2 : 4)]; };
// pendant l'arrêt du choc, qui frappe et qui reçoit vibrent sur place, de moins en moins
let nIm = 0; const decale = o => o.tr > 0 ? (nIm & 2 ? 1 : -1) * o.tv * (.35 + .65 * o.tr / o.tr0) : 0;
// le corps, puis les armes par-dessus ; la main la plus proche de la caméra se dessine en dernier
function dessineHeros(o = {}) { const [n, i] = pose(), t_ = decale(p), G = armeG(), droiteDevant = -cos(p.a) - sin(p.a) > 0, l = [EQ.d + '_d', G && G + '_g']; if (!droiteDevant) l.reverse(); for (const s of ['corps', ...l]) if (s && E.at[s]?.an[n]) SP(s, n, i, p.a, p.x + t_, 0, p.z + t_, o); }
const poseE = e => { const d = e.def, w8 = ((Math.floor(e.ph * 1.9) % 8) + 8) % 8, deux = Math.floor(T * 2 + e.hx) % 2; if (e.e === 'mort') return ['chute', Math.min(.99, e.te / .9)]; if (e.etourdi > 0) return ['etourdi', Math.floor(T * 3) % 2]; if (e.e === 'guet' && !(e.fige > 0)) return ['idle', deux]; if (e.fige > 0) return ['mal', 0]; if (e.e === 'mal') return ['mal', 0]; if (e.e === 'pare') return ['tient', e.te > .15 ? 1 : 0]; if (e.e === 'vise') return ['vise', deux]; if (e.e === 'tire') return ['tire', e.te > .18 ? 0 : 1]; if (e.e === 'rech') return ['rech', clamp(1 - e.te / d.tir.rech, 0, .99)]; if (e.e === 'arme') return [e.k.n, Math.min(.40, (1 - e.te / e.arme) * .52)]; if (e.e === 'frappe') return [e.k.n, Math.min(.72, .46 + (1 - e.te / e.k.frappe) * .26)]; if (e.e === 'repos' && e.k && e.te > e.rep * .4) return [e.k.n, Math.min(.99, .72 + (1 - e.te / e.rep) * .45)]; if (e.bouge) return [d.pare ? 'tmarche' : d.tir && dist(e) > 5 ? 'vmarche' : e.bouge > 4.4 && E.at[d.s].an.course ? 'course' : 'marche', w8]; return [d.pare ? 'tient' : d.tir ? 'vise' : 'idle', deux]; };
const SCENE = {
  ombres(sh) {
    for (const [x, z, r] of taches) sh(x, 0, z, r, r * .5, .26, .03, .04, .55);
    for (const e of M.ens) { const r = e.def.r * 13; sh(e.x, 0, e.z, r + 2, r * .5 + 1, .05, .05, .12, .3); if (e.e === 'arme' && e.k.lourd) { const f = 1 - Math.max(0, e.te) / e.arme, w = e.k.po; sh(e.x - sin(e.a) * w * .6, 0, e.z - cos(e.a) * w * .6, w * 5, w * 2.5, .95, .16, .08, .1 + .24 * f); } if (e.e === 'vise') for (let i = 2; i < 14; i++) sh(e.x - sin(e.a) * i * 1.2, 0, e.z - cos(e.a) * i * 1.2, 1.8, 1, 1, .2, .12, (.15 + .5 * (1 - Math.max(0, e.te) / e.arme)) * (1 - i / 16)); }
    sh(p.x, 0, p.z, 7, 3.6, .05, .05, .12, .3); },
  sprites() { for (const e of M.ens) { const [n, i] = poseE(e), t_ = decale(e); SP(e.def.s, n, i, e.a, e.x + t_, 0, e.z + t_, { flash: e.flash > 0 }); } },
  silhouettes() { dessineHeros({ lum: [1, .78, .32], sansOmbre: 1 }); },
  heros() { if (p.inv > 0 && p.act?.n === 'mal' && Math.floor(T * 16) % 2) return; dessineHeros({ ex: .3 }); },
  fx(f, doux) {
    for (const o of parts) { if (o.onde) { if (!doux) continue; const u = 1 - o.t / o.T, R = o.R * Math.sqrt(u); for (let i = 0; i < 26; i++) { const a = i / 26 * PI2; f(o.x + sin(a) * R, .5, o.z + cos(a) * R, 7, 5, ...o.c, .6 * (1 - u)); } continue; } if (!!o.doux !== doux) continue; const u = o.t / o.T; f(o.x, Math.max(.05, o.y), o.z, o.r * (.5 + .5 * u), o.r * (.5 + .5 * u), ...o.c, Math.min(1, u * 1.6) * (doux ? .5 : .85)); }
    if (doux) for (const e of M.ens) { if (e.eclat > 0) { const x = e.x - sin(e.a) * .5, z = e.z - cos(e.a) * .5, h = e.e === 'vise' ? 1.5 : 2.3, r = 45 * e.eclat; f(x, h, z, r, 2, 1, 1, .9, .95); f(x, h, z, 2, r, 1, 1, .9, .95); } if (e.etourdi > 0) for (let i = 0; i < 3; i++) { const a = T * 5 + i * 2.09; f(e.x + sin(a) * .7, 2.75, e.z + cos(a) * .7, 2.6, 2.6, 1, .9, .3, .9); } }
    for (const b of bal) for (let i = 0; i < 6; i++) f(b.x + sin(b.a) * i * .13, b.y, b.z + cos(b.a) * i * .13, doux ? 2.4 : .9, doux ? 2 : .8, ...(doux ? b.renvoi ? [.5, .9, 1] : [1, .7, .4] : i < 2 ? [.9, .93, 1] : [.62, .45, .28]), doux ? .22 : 1);
    if (doux) for (const [x, y, z, , r, g, b] of feux) for (let i = 0; i < 4; i++) { const u = (T * 1.5 + i * .25 + x) % 1; f(x + sin(T * 7 + i * 2 + x) * .11, y - .32 + u * 1.36, z, 8.5 * (1 - u * .72), 10 * (1 - u * .6), r, g * (1.15 - u * .75), b * (1 - u * .7), .62 * (1 - u * .8)); } },
  rubans(f) {
    const lame = (o, n, u, R, L, co) => { const v = (u - .44) / .2; if (v < 0 || v > 1.75) return; const P = [], g = n[0] === 'g', b = n.replace(/^[gd](?=coup|lourd)/, ''), haut = b === 'coup3' || b === 'lourd' || n === 'dcoup', cote = (b === 'coup2' ? -1 : 1) * (g ? -1 : 1); for (let i = 0; i < 18; i++) { const t = Math.min(1, v) - i * .052; if (t < 0) break; const a = o.a + (haut ? .12 * cote : cote * (-1.45 + 2.9 * t)), at = r => { const ro = haut ? r * sin(.25 + t * 1.35) : r; return [o.x - sin(a) * ro, haut ? 2.8 * cos(t * 1.45) * (r / R) + .35 : 1.35 + (r / R - .7) * .3, o.z - cos(a) * ro]; }; P.push([at(R), at(R * (L ? .42 : .55))]); } if (P.length > 1) f(P, co, (L ? 1 : .8) * clamp((1.75 - v) / .75, 0, 1)); };
    const A = p.act; if (A?.k) lame(p, A.n, A.t / A.d * .44 / A.k.hit[0], A.po * .9, A.k.lourd, A.k.lourd ? [1, .6, .35] : ARMES[A.w].traine); for (const e of M.ens) if (e.e === 'frappe' && e.k.n !== 'estoc') lame(e, e.k.n, .44 + (1 - e.te / e.k.frappe) * .26, e.k.po * .92, e.k.lourd, e.k.lourd ? [1, .5, .3] : [.8, .8, .85]); },
  reperes() { const L = [1, 1, 1]; for (const e of vifs()) { if (p.vise === e) SP('rep', 'cible', 0, 0, e.x, 0, e.z, { dy: -19, lum: L }); if (e.bar > 0 || p.vise === e) SP('rep', 'j' + clamp(Math.ceil(e.pv / e.def.pv * 16), 1, 16), 0, 0, e.x, 0, e.z, { dy: -42, lum: L }); } },
  lampes() { const l = [[p.x, 2, p.z, 8, .16, .16, .22]]; for (const [x, y, z, r, a, b, c] of feux) { const v = .2 * (.8 + .2 * sin(T * 9 + x * 3)); l.push([x, y, z, r, a * v, b * v, c * v]); } return l.slice(0, NL); },
};
let feux = [];

// ================= interface =================
const CSS = `#ar{position:fixed;inset:0;pointer-events:none;z-index:4}#ar>*{position:absolute}#ar button,#ar-m{pointer-events:auto}#ar-e{left:16px;top:14px;display:grid;gap:8px}#ar-pv{width:240px}#ar-pv i{background:#ffc8b0;transition:width .5s}#ar-pv b{background:var(--rose);box-shadow:inset 0 4px 0 #f0705a}#ar-en{width:200px;height:13px}#ar-en b{background:#4c9a4a;box-shadow:inset 0 3px 0 #92d67c}
#ar-a{left:16px;bottom:16px;display:flex;gap:6px}#ar-a button{display:grid;grid-template-columns:auto 1fr;gap:2px 8px;align-items:center;min-height:56px;padding:6px 12px;background:#241014e8;text-align:left;font-size:22px}#ar-a small{grid-column:1/3;font-size:17px;color:var(--gris)}#ar-a kbd{font-size:17px;padding:2px 6px 3px;box-shadow:none}.touch #ar-a kbd{display:none}#ar-a .off{opacity:.5}
#ar-i{right:16px;bottom:16px;max-width:min(520px,44vw);text-align:right;font-size:20px;line-height:1.15;text-shadow:0 2px 0 #000b}.touch #ar-i{display:none}#ar-t{left:0;right:0;top:20%;text-align:center;font-size:34px;color:#ffe2a0;text-shadow:0 3px 0 #000b;opacity:0;transition:opacity .2s}#ar-t.on{opacity:1}#ar-b{right:14px;top:14px}
#ar-m{inset:0;display:grid;place-items:center;background:#0c0608b0;padding:12px;overflow:auto}#ar-m>.vase{width:min(860px,100%)}#ar-m .corps{padding:14px 24px 20px}#ar-m h2{margin:0;font:400 48px/.95 Jersey25,Jersey15,monospace;color:var(--cyan)}#ar-m h3{margin:14px 0 6px;font:400 25px/1 Jersey15,monospace;color:var(--cyan)}#ar-m .l{display:grid;grid-template-columns:repeat(auto-fit,minmax(150px,1fr));gap:8px}#ar-m .l button{min-height:54px;padding:6px 12px;font-size:23px}#ar-m .l small{display:block;font-size:17px;line-height:1.05;color:var(--gris);margin-top:3px}#ar-m button[aria-pressed=true]{background:#7a2228;border-color:var(--rose);color:#fff}#ar-m button.fort{background:var(--rose);border-color:var(--rose);color:#fff4e0}#ar-m .bas{display:flex;gap:10px;margin-top:16px;flex-wrap:wrap}#ar-m p{margin:6px 0 0;color:var(--os);font-size:22px;max-width:none}
#ar-m dl{margin:0;display:grid;grid-template-columns:repeat(auto-fit,minmax(340px,1fr));gap:4px 22px;font-size:21px}#ar-m dl div{display:grid;grid-template-columns:128px 1fr;gap:10px;align-items:center;padding:3px 0}#ar-m dt,#ar-m dd{margin:0}#ar-m kbd{font-size:19px}
.arene #hud>*:not(#stick):not(#tactile),.arene #intro{display:none!important}@media(max-width:700px){#ar-m dl{grid-template-columns:1fr}#ar-a button{font-size:18px;padding:4px 8px}#ar-a small{font-size:14px}}.touch #ar-a{bottom:auto;top:78px;display:grid;grid-template-columns:repeat(2,auto)}@media(max-height:560px){.touch #ar-a button{min-height:44px;font-size:18px;padding:3px 8px}.touch #ar-a small{display:none}}`;
let R = null, msgT = 0; const dit = t => { const m = $('ar-t'); m.textContent = t; m.classList.add('on'); msgT = .9; };
const bouton = (t, s, f, o = {}) => { const b = document.createElement('button'); b.textContent = t; if (s) { const e = document.createElement('small'); e.textContent = s; b.append(e); } if (o.on !== undefined) b.setAttribute('aria-pressed', !!o.on); if (o.c) b.className = o.c; b.onclick = f; return b; };
let vuH = ''; function hud(force) {
  $('ar-pv').firstChild.style.width = $('ar-pv').lastChild.style.width = p.pv / REGLES.pv * 100 + '%'; $('ar-en').firstChild.style.width = p.en / REGLES.endurance * 100 + '%';
  const c = [EQ.d, EQ.g, EQ.deux, p.posca].join(); if (!force && c === vuH) return; vuH = c;
  const mets = (i, k, t, s, off) => { const b = $(i); b.innerHTML = '<kbd></kbd><span></span><small></small>'; b.children[0].textContent = k; b.children[1].textContent = t; b.children[2].textContent = s; b.classList.toggle('off', !!off); };
  mets('ar-g', '2', EQ.g ? ARMES[EQ.g].n : 'Rien', 'Main gauche', EQ.deux); mets('ar-d', '1', ARMES[EQ.d].n, 'Main droite'); mets('ar-2', 'A', EQ.deux ? 'À deux mains' : 'À une main', 'Prise'); mets('ar-p', 'H', 'Posca : ' + p.posca, 'Soin', !p.posca);
  $('ar-i').textContent = `Clic gauche : ${ARMES[EQ.d].n.toLowerCase()}, maintenir pour un coup lourd · Clic droit : ${EQ.deux ? 'garde' : EQ.g === 'ecu' ? 'bouclier' : EQ.g ? ARMES[EQ.g].n.toLowerCase() + ' de la main gauche' : 'rien'} · Espace : roulade · Tab : verrouiller · Échap : menu`;
}
const TOUCHES = [['Z Q S D', 'Se déplacer, Maj pour courir'], ['Clic gauche', 'Main droite. Maintenir : coup lourd'], ['Clic droit', 'Bouclier, ou deuxième arme. À deux mains : garde avec l’arme'], ['Espace', 'Roulade, invincible au début'], ['Tab ou F', 'Verrouiller un ennemi'], ['X ou molette', 'Changer de cible'], ['1 et 2', 'Changer d’arme, main droite et main gauche'], ['A', 'Tenir l’arme de droite à deux mains'], ['H', 'Boire la posca'], ['R', 'Recommencer le combat']];
const CONSEILS = 'Lève le bouclier juste avant l’impact pour parer : l’ennemi s’ouvre, frappe-le pour un coup critique. Verrouille un ennemi et passe dans son dos : même effet. À deux mains, l’arme protège mal et ne pare pas. L’endurance ne remonte jamais pendant que tu te protèges. Contre le prétorien, deux coups de suite au plus : quand sa lame brille, attends ou frappe lourd.';
function menu(v, bilan) {
  page = v; M.pause = !!v; const m = $('ar-m'); m.hidden = !v; if (!v) { E.canvas.focus(); return; } for (const k in K()) K()[k] = 0; lache('d'); lache('g');
  const c = m.querySelector('.corps'), h = (n, t) => { const e = document.createElement(n); e.textContent = t; return e; }, liste = l => { const d = document.createElement('div'); d.className = 'l'; d.append(...l); return d; };
  const arme = (m_, l) => liste(l.map(k => bouton(k ? ARMES[k].n : 'Rien', '', () => { EQ[m_] = k; if (m_ === 'g') EQ.deux = 0; garde_(); hud(1); menu(1, bilan); }, { on: EQ[m_] === k && !(m_ === 'g' && EQ.deux) })));
  const dl = document.createElement('dl'); for (const [k, t] of TOUCHES) { const d = document.createElement('div'), a = document.createElement('dt'), b = h('kbd', k); a.append(b); d.append(a, h('dd', t)); dl.append(d); }
  const bas = document.createElement('div'); bas.className = 'bas'; if (combat && !fin) bas.append(bouton('Reprendre', '', () => menu(0), { c: 'fort' })); bas.append(bouton('Retour à l’écran titre', '', quitte));
  c.replaceChildren(h('h2', bilan ? bilan.t : 'Arène d’essai'), ...(bilan ? [h('p', bilan.d)] : []), h('h3', 'Au début du combat'), liste([[0, 'De face', 'Il t’attend.'], [1, 'De dos', 'Il ne t’a pas vue : approche sans courir.']].map(([k, n, d]) => bouton(n, d, () => { EQ.dos = k; garde_(); menu(1, bilan); }, { on: +!!EQ.dos === k }))), h('h3', bilan ? 'Rejouer, ou changer d’adversaire' : 'Adversaire'), liste(COMBATS.map(k => bouton(k.n, k.d, () => lanceCombat(k), { on: k === combat }))), h('h3', 'Main droite'), arme('d', DR), h('h3', 'Main gauche'), arme('g', GA), ...(touch ? [] : [h('h3', 'Touches'), dl]), h('p', CONSEILS), bas); m.scrollTop = 0; (c.querySelector('.l button[aria-pressed=true]') || c.querySelector('.l button')).focus({ preventScroll: true });
}
const place = () => { Object.assign(p, { x: SA.x + 3.2, z: SA.z + 2.6, y: 0, v: 0, ph: 0, act: null, inv: 0, pv: REGLES.pv, en: REGLES.endurance, enT: 0, garde: 0, gv: 0, gt: -9, kx: 0, kz: 0, vise: null, tampon: null, dern: null, posca: REGLES.posca, mort: 0, essouf: 0 }); p.a = ang(-1, -1); };
function lanceCombat(k) {
  combat = k; fin = 0; place(); bal = []; parts = []; taches = []; ST = { t: 0, donnes: 0, recus: 0, parades: 0, bloques: 0, esquives: 0, critiques: 0, roulades: 0, punis: 0 }; const n = k.l.length; M.ens = k.l.map((t, i) => { const a = ang(-1, -1) + (i - (n - 1) / 2) * .75, D = ENNEMIS[t].tir ? 6.5 : 4.4, x = SA.x - sin(a) * D, z = SA.z - cos(a) * D, d = ENNEMIS[t]; return { t, def: d, x, z, y: 0, haut: 0, vu: 1, a: ang(p.x - x, p.z - z) + (EQ.dos ? Math.PI : 0), pv: d.pv, ph: rnd() * 8, e: EQ.dos ? 'guet' : 'suit', te: 1.1 + i * .5 + rnd() * .4, hx: rnd() * 9 }; });
  snap = true; hud(1); menu(0); dit(k.n);
}
const termine = gagne => { fin = gagne ? 1.7 : 2.0; M.gagne = gagne; };
const bilan = () => { const s = ST, t = Math.floor(s.t), pl = (n, a, b) => `${n} ${n > 1 ? b : a}`; menu(1, { t: M.gagne ? 'Victoire' : 'Tu es tombée', d: `${combat.n}, en ${Math.floor(t / 60) ? Math.floor(t / 60) + ' min ' : ''}${t % 60} s. ${pl(s.recus, 'coup reçu', 'coups reçus')}, ${pl(s.parades, 'parade', 'parades')}, ${pl(s.critiques, 'coup critique', 'coups critiques')}.` }); };

// ================= boucle et entrées =================
function image(now) {
  if (!on) return; const fixe = window.__fixe; let dt = fixe ?? clamp((now - tl) / 1000, .001, .05); tl = now; const vrai = dt; if (arret > 0) { arret -= dt; dt *= .06; } souris.t -= vrai;
  nIm++; for (const o of [p, ...M.ens]) { if (o.tr > 0) o.tr -= vrai; if (o.flash > 0) o.flash -= vrai; } { const k = Math.exp(-vrai * 13); E.choc[0] *= k; E.choc[1] *= k; } E.secousse = Math.max(0, E.secousse - vrai * 2.6); E.mal = Math.max(0, E.mal - vrai * 2.2); if (msgT > 0 && (msgT -= vrai) <= 0) $('ar-t').classList.remove('on');
  E.T0 += dt; if (!page) { T += dt; J.T = T; if (!fin) ST.t += dt; const x0 = p.x, z0 = p.z, n = Math.ceil(dt / .02) || 1; for (let i = 0; i < n; i++) { heros(dt / n); ennemis(dt / n); traits(dt / n); } if (dt > 0) { p.wx = (p.x - x0) / dt; p.wz = (p.z - z0) / dt; } const dv = arret > 0 ? vrai * .45 : dt; /* pendant l'arrêt, le sang et les éclats continuent de jaillir */ parts = parts.filter(o => { const dt = dv; o.t -= o.reel ? vrai : dt; if (!o.onde) { o.x += o.vx * dt; o.y += o.vy * dt; o.z += o.vz * dt; o.vy -= o.g * dt; if (o.goutte && o.y <= .05) { if (rnd() < .45) { if (taches.length > 110) taches.shift(); taches.push([o.x, o.z, 1.2 + rnd() * 2]); } return false; } } return o.t > 0; }); if (fin > 0 && (fin -= vrai) <= 0) { fin = 0; const g = combat; bilan(); combat = g; fin = -1; } }
  const a = px(SA.x, SA.z), b = py(SA.x, 0, SA.z) - 40; let tx = px(p.x, p.z), ty = py(p.x, 0, p.z) - 20; if (p.vise) { tx += clamp((px(p.vise.x, p.vise.z) - tx) * .5, -E.VW * .22, E.VW * .22); ty += clamp((py(p.vise.x, 0, p.vise.z) - 20 - ty) * .5, -E.VH * .18, E.VH * .18); } tx = a + (tx - a) * .8; ty = b + (ty - b) * .8; vise(tx, ty, snap ? 1 : Math.min(1, vrai * 4)); snap = false; E.zf = 1;
  if (!window.__sec) dessine(p, SCENE); hud(); son.tick(vrai, M, E, fl, () => 0, K());
}
let nAp = 0; const F_ = { Space: () => ordre('roule'), KeyJ: () => presse('d'), KeyK: () => presse('g'), Tab: verrou, KeyF: verrou, KeyX: () => autre(1), Digit1: () => change('d'), Digit2: () => change('g'), KeyQ: () => change(2), KeyH: () => ordre('boit'), KeyR: () => combat && lanceCombat(combat) };
const EV = [
  [window, 'keydown', e => { if (e.ctrlKey || e.metaKey || e.altKey) return; if (e.key === 'Escape') { e.preventDefault(); if (combat && !fin) menu(page ? 0 : 1); return; } if (page) return; if (/^(Arrow|Space|Tab)/.test(e.code)) e.preventDefault(); if (e.repeat) return; K()[e.code] = ++nAp; F_[e.code]?.(); }],
  [window, 'keyup', e => { if (e.code === 'KeyJ') lache('d'); if (e.code === 'KeyK') lache('g'); }], [window, 'blur', () => { lache('d'); lache('g'); }],
  [E.canvas, 'pointermove', e => { if (e.pointerType === 'mouse') { souris.x = e.clientX; souris.y = e.clientY; souris.t = 4; } }],
  [E.canvas, 'pointerdown', e => { if (e.pointerType !== 'mouse') return; souris.x = e.clientX; souris.y = e.clientY; souris.t = 4; E.canvas.focus(); if (e.button === 0) presse('d'); if (e.button === 2) presse('g'); if (e.button === 1) { e.preventDefault(); verrou(); } }],
  [window, 'pointerup', e => { if (e.pointerType !== 'mouse') return; if (e.button === 0) lache('d'); if (e.button === 2) lache('g'); }], [window, 'contextmenu', e => e.preventDefault()],
  [E.canvas, 'wheel', e => { if (!p.vise) return; e.preventDefault(); e.stopImmediatePropagation(); if (T - (EV.w || 0) > .2) { EV.w = T; autre(e.deltaY < 0 ? -1 : 1); } }, { capture: true, passive: false }],
];
function tactile() { const ap = (i, a, b) => { const e = $(i); e.onpointerdown = v => { v.preventDefault(); e.setPointerCapture(v.pointerId); a(); }; e.onpointerup = e.onpointercancel = b || null; }; ap('t-ep', () => presse('d'), () => lache('d')); ap('t-bo', () => presse('g'), () => lache('g')); ap('t-ro', () => ordre('roule')); ap('t-ci', verrou); $('t-bo').textContent = 'Gauche'; $('t-ep').textContent = 'Droite'; }
function quitte() { location.reload(); }
export async function ouvre(jeu) {
  J = jeu; SA = E.SA.hypogee; if (!E.at.corps) { charge_ ??= (async () => { const at = await (await fetch('monde/arene.json')).json(); for (let i = 0; i < at.length; i++) { const r = await fetch(`monde/arene_${i}.webp`); if (!r.ok) throw Error('arene_' + i); ajoutePage(await createImageBitmap(await r.blob(), { colorSpaceConversion: 'none', premultiplyAlpha: 'none' }), at[i]); } })(); await charge_; }
  feux = E.monde.lum.filter(l => Math.abs(l[0] - SA.x) < 20 && Math.abs(l[2] - SA.z) < 20); const st = document.createElement('style'); st.textContent = CSS; document.head.append(st);
  R = document.createElement('div'); R.id = 'ar'; R.innerHTML = '<div id="ar-e"><div id="ar-pv" class="jauge" role="img" aria-label="Vie"><i></i><b></b></div><div id="ar-en" class="jauge" role="img" aria-label="Endurance"><b></b></div></div><div id="ar-a"><button id="ar-g"></button><button id="ar-d"></button><button id="ar-2"></button><button id="ar-p"></button></div><div id="ar-i"></div><div id="ar-t" role="status"></div><button id="ar-b">Menu</button><section id="ar-m" role="dialog" aria-modal="true" aria-label="Arène d’essai" hidden><div class="vase"><div class="corps"></div></div></section>'; document.body.append(R);
  $('ar-g').onclick = () => { change('g'); E.canvas.focus(); }; $('ar-d').onclick = () => { change('d'); E.canvas.focus(); }; $('ar-2').onclick = () => { change(2); E.canvas.focus(); }; $('ar-p').onclick = () => { ordre('boit'); E.canvas.focus(); }; $('ar-b').onclick = () => combat && !fin && menu(1);
  document.body.classList.add('arene'); document.body.dataset.m = 'pied'; $('hud').hidden = false; $('intro').hidden = true; for (const [o, n, f, x] of EV) o.addEventListener(n, f, x); if (touch) tactile();
  E.ici = 'hypogee'; resize(); on = true; place(); son.init(); son.regle(); son.banque(); tl = performance.now(); snap = true; hud(1); menu(1); J.arene = image; window.__ar = { p, M, EQ, K: K(), image, lanceCombat, COMBATS, presse, lache, ordre, verrou, change, menu, get ST() { return ST; }, get bal() { return bal; }, get T() { return T; }, get fin() { return fin; }, get page() { return page; } };
}
