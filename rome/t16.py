import sys
from tn import *
V='/tmp/moteur_av5.js' if len(sys.argv)>1 else None
with sync_playwright() as p:
    b,g=ouvre(p,900,640)
    if V:
        g.route('**/moteur.js*',lambda r:r.fulfill(body=open(V).read(),content_type='text/javascript'));g.reload();g.wait_for_function("!document.getElementById('go').disabled",timeout=90000)
    g.evaluate("window.__stop=1");g.wait_for_timeout(200);g.evaluate("Object.assign(__n.J.S,{q:4,fin:0,g:'heros'})");g.click('#go')
    r=g.evaluate("""async()=>{const N=__n,{J,E,bloque}=N,o=[];const f=async n=>{for(let i=0;i<n;i++){N.frame(performance.now(),.033);if(i%5==0)await new Promise(r=>setTimeout(r,1))}};for(let i=0;i<40;i++){J.dial?.suite();await f(1)}
window.__sec=0;for(const r of Object.keys(E.SA)){const s=E.SA[r];J.bloque=0;J.retour={x:0,z:0};E.ici=r;J.ens=[];J.va(s.x,s.z+s.D/2-2,0);for(let i=0;i<200;i++){if(!N.frame(performance.now(),.001))break;await new Promise(t=>setTimeout(t,20))}let c=0,n=0,ex=null;const L=[];for(let u=-s.W/2+.6;u<s.W/2;u+=.9)for(let v=-s.D/2+.5;v<s.D/2;v+=.9)if(!bloque(s.x+u,s.z+v,0))L.push([u,v]);const P=L.filter((_,i)=>i%Math.ceil(L.length/50)==0);for(const[u,v]of P){J.p.x=s.x+u;J.p.z=s.z+v;J.p.y=0;J.ens=[];N.frame(performance.now(),.001);N.frame(performance.now(),.001);n++;if(E.cache){c++;ex=ex&&ex[1]<v?ex:[u,v]}}o.push([r,c+'/'+n,ex&&ex.map(x=>+x.toFixed(1))])}return o}""");
    for l in r:print(*l)
    b.close()
