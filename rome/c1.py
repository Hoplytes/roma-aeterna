from tn import *
with sync_playwright() as p:
    b,g=ouvre(p,960,540);g.evaluate("window.__stop=1;window.__sec=1");g.wait_for_timeout(200);g.evaluate("Object.assign(__n.J.S,{q:7})");g.click('#go')
    print(g.evaluate("""()=>{const N=__n,J=N.J,p=J.p,o=[],fr=n=>{for(let i=0;i<n;i++)N.frame(performance.now(),.0333)};J.meutes.length=0;
    const T=[['Up'],['Down'],['Left'],['Right'],['Left','Up'],['Right','Up'],['Left','Down'],['Right','Down']];
    for(const [nom,x,z] of [['place',-66,52],['rue',0,78.5]])for(const ks of T){N.VIE.tr=[];N.VIE.tm.forEach(m=>m.x=-400);J.va(...J.libre(x,z),2.4);p.mode='pied';J.monte('moto');fr(2);const x0=p.x,z0=p.z;for(const k of ks)N.K['Arrow'+k]=1;let t0=null;for(let t=0;t<24;t++){fr(1);if(t0===null&&p.v>4)t0=t}for(const k of ks)N.K['Arrow'+k]=0;const u=p.x-x0+p.z-z0,b=p.x-x0-p.z+z0,d=Math.hypot(u,b);o.push(nom+' '+ks.join('+')+' : écran '+(u/d).toFixed(2)+' ; '+(b/d).toFixed(2)+'  '+d.toFixed(1)+' m, départ '+(t0===null?'-':(t0*33)+' ms'))}
    // demi-tour à pleine vitesse
    J.va(...J.libre(-60,52),2.4);p.mode='pied';J.monte('moto');N.K.ArrowRight=1;fr(30);const v0=p.v;N.K.ArrowRight=0;N.K.ArrowLeft=1;let t=0;const q=()=>p.vx+p.vz;while(q()>-4&&t<60){fr(1);t++}N.K.ArrowLeft=0;o.push('demi-tour depuis '+v0.toFixed(0)+' m/s : '+t*33+' ms');return o.join('\\n')}"""));b.close()
