// Enseignes inventées, dessinées dans une seule texture : 28 rangées de 4 noms, puis 8 emblèmes.
import * as THREE from 'three';
const CATS = [['Café', 'Caveau'], ['Brasserie', 'Brass'], ['Bistrot', ''], ['Boulangerie', ''], ['Pharmacie', ''], ['Tabac Presse', ''], ['Librairie', ''], ['Fleuriste', ''], ['Fromagerie', ''], ['Cave à vins', ''], ['Coiffure', ''], ['Pressing', ''], ['Épicerie fine', ''], ['Boucherie', '']];
const WHO = [['du Marronnier', 'de la Fontaine', 'des Deux Ponts', 'du Vieux Chat', 'des Platanes', 'du Carrefour', 'Chez Odette', 'du Hibou'], ['Lescaut', 'Marchandeau', 'Vauquelin-Roy', 'Petitjean', 'Aubépine', 'Delorme-Lys', 'Castagnier', 'Hirondelle']];
export function signTexture() {
  const c = document.createElement('canvas'); c.width = c.height = 2048; const x = c.getContext('2d'); x.textAlign = 'center'; x.textBaseline = 'middle';
  const F = ['600 44px "Barlow Condensed",sans-serif', 'italic 700 40px Georgia,serif', '700 40px Georgia,serif', '700 42px "Barlow Condensed",sans-serif'], INK = ['#f4e3b0', '#fff7e4', '#e9c46a', '#ffffff'];
  for (let i = 0; i < 112; i++) { const k = i >> 3, w = WHO[k < 3 ? 0 : 1][i & 7], t = w.startsWith('Chez') ? w : `${CATS[k][0]} ${w}`, X = (i & 3) * 512 + 256, Y = (i >> 2) * 64 + 33; x.font = F[i * 7 % 4]; x.fillStyle = INK[i * 5 % 4]; const s = i % 3 === 0 ? t.toUpperCase() : t, m = x.measureText(s).width; x.save(); x.translate(X, Y); x.scale(Math.min(1, 490 / m), 1); x.fillText(s, 0, 0); x.restore(); }
  const ic = (i, f) => { x.save(); x.translate(i * 256 + 128, 1792 + 128); f(); x.restore(); }, disc = (a, b) => { x.fillStyle = b; x.beginPath(); x.arc(0, 0, 118, 0, 7); x.fill(); x.fillStyle = a; x.beginPath(); x.arc(0, 0, 104, 0, 7); x.fill(); };
  ic(0, () => { disc('#5b2416', '#e9c46a'); x.fillStyle = '#f7ead0'; x.beginPath(); x.moveTo(-52, -20); x.lineTo(40, -20); x.quadraticCurveTo(36, 48, -6, 48); x.quadraticCurveTo(-48, 48, -52, -20); x.fill(); x.lineWidth = 12; x.strokeStyle = '#f7ead0'; x.beginPath(); x.arc(44, 4, 20, -1.4, 1.6); x.stroke(); x.fillRect(-64, 56, 116, 9); });
  ic(1, () => { x.fillStyle = '#2bff7a'; x.fillRect(-110, -38, 220, 76); x.fillRect(-38, -110, 76, 220); x.fillStyle = '#04401d'; x.fillRect(-84, -14, 168, 28); x.fillRect(-14, -84, 28, 168); });
  ic(2, () => { x.fillStyle = '#e01b22'; x.beginPath(); x.moveTo(0, -122); x.lineTo(62, 0); x.lineTo(0, 122); x.lineTo(-62, 0); x.fill(); x.fillStyle = '#fff'; x.font = '700 38px "Barlow Condensed",sans-serif'; x.fillText('TABAC', 0, 2); });
  ic(3, () => { disc('#234a35', '#e9c46a'); x.rotate(-.7); x.fillStyle = '#e8b365'; x.beginPath(); x.ellipse(0, 0, 88, 22, 0, 0, 7); x.fill(); x.strokeStyle = '#9a6426'; x.lineWidth = 6; for (let q = -50; q < 60; q += 25) { x.beginPath(); x.moveTo(q - 7, -16); x.lineTo(q + 9, 15); x.stroke(); } });
  ['L', 'F', 'V', 'C'].forEach((l, i) => ic(4 + i, () => { disc(['#1f2f55', '#7a2036', '#3a1f45', '#1d1d20'][i], '#d9c08a'); x.fillStyle = '#f7ead0'; x.font = '700 140px Georgia,serif'; x.fillText(l, 0, 8); }));
  const t = new THREE.CanvasTexture(c); t.anisotropy = 16; t.colorSpace = THREE.SRGBColorSpace; return t;
}
