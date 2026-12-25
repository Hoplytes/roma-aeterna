import {BODY_SPECS,buildCarGeometry,carLayout} from '/home/claude/paris/js/mit/cars.js';
for(const k of ['suv','van']){const sp=BODY_SPECS[k],g=buildCarGeometry(sp),p=g.attributes.position,n=g.attributes.normal,q=g.attributes.partId,b={};for(let i=0;i<p.count;i++){const id=q.getX(i);if(id>1)continue;const z=Math.round(p.getZ(i)*4)/4;if(Math.abs(p.getX(i))<.4&&n.getY(i)>.1){const K=id+':'+z;(b[K]??=[]).push(+p.getY(i).toFixed(2))}}
console.log(k,Object.entries(b).map(([a,l])=>a+'@'+Math.min(...l)+'-'+Math.max(...l)).join(' '));const L=carLayout(sp);console.log(L.belt,L.rail)}
