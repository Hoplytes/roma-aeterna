// Les Portes du temps : ce qui relie les quatre mondes. Chargé par chacun, à côté de son propre jeu.
const MONDES = { nostos: ['Nostos', 'l’île d’Alkyoné'], paris: ['Paris', 'un matin sans pain'], rome: ['Rome', 'l’Empire en 2026'], halogene: ['Halogène', 'la ville sous la pluie'] };
const ici = document.currentScript?.dataset.monde ?? new URL(import.meta.url).searchParams.get('m'), dehors = window.parent !== window, direct = /[?&]d=1/.test(location.search);
const lit = () => { try { return JSON.parse(localStorage.getItem('portes')) ?? {}; } catch { return {}; } }, ecrit = d => { try { localStorage.setItem('portes', JSON.stringify(d)); } catch { } };
// options communes : le volume, l'image et le zoom suivent d'un monde à l'autre
const PRE = { nostos: 'nostos-', paris: 'paris2-', rome: 'rome-', halogene: 'halogene-' }, COMMUN = ['volg', 'volm', 'volv', 'vole', 'zoom', 'qual', 'fps'];
const partage = () => { try { const o = lit().opt ?? {}; for (const k of COMMUN) { const v = localStorage.getItem(PRE[ici] + k); if (v !== null) o[k] = v; } const d = lit(); d.opt = o; ecrit(d); } catch { } };
const part = m => { const N = window.__n; if (N?.J.play && !N.J.course) N.J.sauve(); partage(); N.J.son?.tais?.(); if (direct) location.href = '../index.html' + (m ? '#' + m : ''); else window.parent.postMessage({ porte: m ?? '' }, '*'); };
if ((dehors || direct) && MONDES[ici]) {
  const attend = setInterval(() => {
    const N = window.__n; if (!N?.J.quetes || !N.E.monde) return; clearInterval(attend); const { J, E } = N;
    // le menu pause gagne une ligne
    const b = document.createElement('button'); b.id = 'm-porte'; b.textContent = 'Changer d’époque'; b.onclick = () => part(); document.getElementById('m-opt').before(b);
    const c = document.createElement('button'); c.id = 'i-porte'; c.textContent = 'Les quatre portes'; c.onclick = () => part(); document.getElementById('i-opt').after(c);
    // la porte, près du départ
    const D = J.pts.depart, [x, z] = J.libre(D[0] - 5, D[1] + 4, 12), autres = Object.keys(MONDES).filter(m => m !== ici);
    J.objet(null, x, z, { fixe: 1, sansOmbre: 1, ra: 2.8, prio: 2, act: () => 'Ouvrir la porte du temps', async f() { const d = lit(), r = await J.dit('', null, d.dit ? 'La porte bourdonne. Derrière, on entend une autre ville.' : ['Il y a un cercle de lumière au sol. L’air y est plus tiède, et il sent autre chose qu’ici.', 'Quatre villes se touchent à cet endroit. Quelqu’un a oublié de refermer.'], [...autres.map(m => `${MONDES[m][0]}, ${MONDES[m][1]}`), 'Rester ici']); d.dit = 1; ecrit(d); if (autres[r]) part(autres[r]); } });
    // cercle de lumière, étincelles, lueur la nuit, point sur la mini-carte
    let t = 0; setInterval(() => { if (!J.play || J.pause || E.ici || document.hidden) return; if (Math.hypot(J.p.x - x, J.p.z - z) > 46) return; const y = hauteur(x, z), c = t % 2 ? [.45, .85, 1] : [1, .8, .4]; if (t % 3 === 0) J.onde(x, y, z, c, 2.8); const a = t * .9; for (const k of [0, 2.1, 4.2]) J.etincelles(x + Math.sin(a + k) * 1.5, y + .3 + (t % 5) * .5, z + Math.cos(a + k) * 1.5, 2, c); t++; }, 260);
    const Q = J.quetes, la = Q.lampes?.bind(Q), re = Q.reperes?.bind(Q); Q.lampes = l => { la?.(l); if (!E.ici && Math.hypot(J.p.x - x, J.p.z - z) < 60) l.push([x, hauteur(x, z) + 1.2, z, 7, .30, .55, .75]); }; Q.reperes = () => [...(re?.() ?? []), [x, z, '#8cd8ff', 3]];
    const hauteur = (u, v) => window.__h?.(u, v) ?? HY; const HY = (() => { const o = J.objet(null, x, z, { fixe: 1, sansOmbre: 1 }); o.fini = 1; return o.y; })();
    // souvenirs : chaque histoire terminée ailleurs rend plus fort ici
    setInterval(() => { if (!J.play || J.bloque) return; const d = lit(), S = J.S; d.fin ??= {}; if (S.fin && !d.fin[ici]) { d.fin[ici] = 1; ecrit(d); } S.souv ??= []; for (const m of autres) if (d.fin[m] && !S.souv.includes(m)) { S.souv.push(m); S.max += 2; S.pv = S.max; J.sauve(); J.gros(`Souvenir de ${MONDES[m][0]}`, 'Ta vie maximale augmente'); break; } }, 4000);
  }, 200);
  addEventListener('message', e => { if (e.data === 'pause') window.__n?.J.menu?.('pause'); });
}
