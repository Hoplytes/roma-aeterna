import { build } from './tile.js';
const buffers = (o, s = new Set()) => { if (o && o.buffer instanceof ArrayBuffer) s.add(o.buffer); else if (o && typeof o === 'object') Object.values(o).forEach(v => buffers(v, s)); return s; };
onmessage = async e => { const { id, d, x, y, w } = e.data; try { const r = await build(d, x, y, w); postMessage({ id, r, fine: w }, [...buffers(r)]); } catch (err) { postMessage({ id, fine: w, err: String(err) }); } };
