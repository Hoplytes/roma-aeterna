from isotest import *
with sync_playwright() as p:
    b,g=open_(p);g.evaluate("window.__stop=1");g.wait_for_timeout(300);g.click('#go')
    print(g.evaluate("""()=>{const i=__i,V=i.V,E=()=>V.etat(),m=V.gens[3],w=n=>{for(let t=0;t<n;t++)i.sim(.02),V.tick(.02,true)},v=()=>{i.travel(m.x-1.5,m.z+1);w(2);const a=E().act;V.agir();document.querySelector('#do button').click();return a+JSON.stringify(E().q.pigeons)},o=[];o.push(v());i.travel(-12,-28);let tours=0;for(;tours<4000&&E().q.pigeons.n<5;tours++){const f=E().fl.filter(f=>!f.v).sort((a,b)=>Math.hypot(a.x-i.p.x,a.z-i.p.z)-Math.hypot(b.x-i.p.x,b.z-i.p.z))[0];if(f){const a=Math.atan2(-(f.x-i.p.x),-(f.z-i.p.z));i.p.a=a;i.p.v=7}w(1)}o.push(tours*.02+' s',v());
    // sauvegarde
    return o}"""))
    g.reload();g.wait_for_function("!document.getElementById('go').disabled",timeout=60000);print(g.evaluate("JSON.stringify([__i.V.etat().q.pigeons,__i.V.teinte])"));g.wait_for_timeout(500)
    print(g.evaluate("()=>{document.getElementById('go').click();return new Promise(r=>{let n=0,t=performance.now();const f=()=>{n++;performance.now()-t>3000?r(n/3):requestAnimationFrame(f)};f()})}"),'ips logiciel');b.close()
