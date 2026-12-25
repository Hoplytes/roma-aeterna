import {BODY_SPECS,buildCarGeometry,buildCarProxyGeometry} from '/home/claude/paris/js/mit/cars.js';
import {buildPersonGeometry} from '/home/claude/paris/js/mit/person.js';
import {buildTreeGeometries} from '/home/claude/paris/js/mit/trees.js';
const T=g=>(g.index?g.index.count:g.attributes.position.count)/3|0;
for(const k in BODY_SPECS){const g=buildCarGeometry(BODY_SPECS[k]);console.log(k,T(g),T(buildCarProxyGeometry(BODY_SPECS[k])),Object.entries(g.attributes).map(([a,b])=>a+b.itemSize).join())}
for(const d of [0,1]){const g=buildPersonGeometry(d);g.computeBoundingBox();console.log('p',d,T(g),Object.entries(g.attributes).map(([a,b])=>a+b.itemSize).join(),g.boundingBox)}
for(const s of [0,1,2]){for(const g of buildTreeGeometries(s,0,[1.6,1.6,1.6,3])){g.computeBoundingBox();console.log('t',s,T(g),Object.entries(g.attributes).map(([a,b])=>a+b.itemSize).join(),g.boundingBox.min.toArray().map(x=>+x.toFixed(1)),g.boundingBox.max.toArray().map(x=>+x.toFixed(1)))}}
