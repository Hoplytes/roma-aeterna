# déplacements : direction à l'écran et temps de réponse, à pied et en voiture
from tn import *
import sys
JS="""async([ks,mode,x,z,avant])=>{const N=__n,J=N.J,p=J.p,q=Math.SQRT1_2;N.E.ici=null;J.ens=[];J.meutes.length=0;for(const k in N.K)N.K[k]=0;J.va(...J.libre(x,z),2.4);if(mode){J.monte('moto');J.monture=null}else{p.mode='pied';p.r=.35}
const pas=(n)=>{for(let i=0;i<n;i++)N.frame(performance.now(),.0333)};for(const k of avant||[])N.K[k]=1;if(avant)pas(24);for(const k in N.K)N.K[k]=0;for(const k of ks)N.K[k]=1;const x0=p.x,z0=p.z;let t90=null;const but=N.dirV()[0];for(let i=0;i<36;i++){const a=p.x,b=p.z;N.frame(performance.now(),.0333);const d=Math.atan2(-(p.x-a),-(p.z-b)),w=Math.abs(Math.atan2(Math.sin(d-(mode?J.dansRue(but):but)),Math.cos(d-(mode?J.dansRue(but):but))));if(t90===null&&w<.26)t90=(i+1)*33}
const dx=p.x-x0,dz=p.z-z0;for(const k in N.K)N.K[k]=0;return [ks.map(k=>k.slice(-1)).join('+'),'écran',+(((dx+dz)*q)).toFixed(1),+(((dx-dz)*q*.5)).toFixed(1),'réponse',t90,'ms, v',+p.v.toFixed(1)]}"""
with sync_playwright() as p:
    b,g=ouvre(p,960,540);g.evaluate("window.__stop=1;window.__sec=1");g.wait_for_timeout(200);g.evaluate("__n.J.S.q=2;__n.J.S.at=3");g.click('#go');g.wait_for_timeout(1500)
    for mode,x,z in((0,-66,30),(1,-70,0),(1,-20,-33.5)):
        print('--',mode,x,z)
        for ks in(['KeyD'],['KeyW'],['KeyA'],['KeyS'],['KeyW','KeyD'],['KeyS','KeyA'],['KeyW','KeyA'],['KeyS','KeyD']):print(*g.evaluate(JS,[ks,mode,x,z,None]))
        print('demi-tour',*g.evaluate(JS,[['KeyS','KeyA'],mode,x,z,['KeyW','KeyD']]),'| virage',*g.evaluate(JS,[['KeyS','KeyD'],mode,x,z,['KeyW','KeyD']]))
    b.close()
