import sys
from tn import *
import json
V='/tmp/moteur_av5.js' if len(sys.argv)>1 else None; T='av' if V else 'ap'
with sync_playwright() as p:
    b,g=ouvre(p,900,640)
    if V:
        g.context.route('**/moteur.js*',lambda r:r.fulfill(body=open(V).read(),content_type='text/javascript'));g.reload();g.wait_for_function("!document.getElementById('go').disabled",timeout=90000)
    g.evaluate("window.__stop=1");g.wait_for_timeout(200);g.evaluate("Object.assign(__n.J.S,{q:4,fin:0,g:'heros'})");g.click('#go')
    r=g.evaluate("""async()=>{const N=__n,{J,E,bloque}=N,o=[];const f=async n=>{for(let i=0;i<n;i++){N.frame(performance.now(),.033);if(i%5==0)await new Promise(r=>setTimeout(r,1))}};for(let i=0;i<40;i++){J.dial?.suite();await f(1)}
for(const r of ['planque','atelier','insula','taverne','nouilles']){const s=E.SA[r];J.bloque=0;J.retour={x:0,z:0};E.ici=r;J.va(s.x,s.z,0);for(let i=0;i<200;i++){if(!N.frame(performance.now(),.001))break;await new Promise(t=>setTimeout(t,20))}window.__sec=1;let n=0;const L=[];for(let u=-s.W/2+.3;u<s.W/2;u+=.22)for(let v=-s.D/2+.3;v<s.D/2;v+=.22)if(!bloque(s.x+u,s.z+v,0))L.push([u,v]);window.__sec=0;const bord=L.filter(([u,v])=>v<-s.D/2+3||u>s.W/2-3),P=bord.filter((_,i)=>i%Math.ceil(bord.length/110)==0);const h=[];for(const[u,v]of P){J.p.x=s.x+u;J.p.z=s.z+v;J.p.y=0;J.ens=[];N.frame(performance.now(),.001);n++;if(E.cache)h.push([+u.toFixed(1),+v.toFixed(1)])}o.push([r,s.W,s.D,h.length+'/'+n,JSON.stringify(h.slice(0,8))])}return o}""");
    for l in r:print(*l)
    if len(sys.argv)>2:
        x,z=float(sys.argv[2]),float(sys.argv[3])
    else:x,z=json.loads(r[0][4])[0] if json.loads(r[0][4]) else (-1,-3)
    import json as _j
    g.evaluate("""async([x,z])=>{const N=__n,{J,E}=N,s=E.SA.planque;E.ici='planque';J.va(s.x+x,s.z+z,0);J.p.y=0;for(let i=0;i<60;i++){N.frame(performance.now(),.016);await new Promise(t=>setTimeout(t,10))}}""",[x,z]);print('vue',x,z);g.screenshot(path=f'/tmp/{T}.png');b.close()
