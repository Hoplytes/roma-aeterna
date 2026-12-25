from isotest import *
import time
SIM="""async()=>{const i=window.__i,o=[];for(const m of['velo','pied','auto']){i.setMode(m);i.travel(-95,40);let stuck=0,far=0,wet=0,x0=i.p.x,z0=i.p.z,mx=0;let ks=['KeyW','KeyA','KeyS','KeyD'],t0=0;for(let t=0;t<900;t++){if(t%45===0){for(const k of ks)i.keys[k]=0;i.keys[ks[Math.random()*4|0]]=1;i.keys[ks[Math.random()*4|0]]=1}const a=i.p.x,b=i.p.z;i.sim(.033);const d=Math.hypot(i.p.x-a,i.p.z-b);if(d<.005)stuck++;if(d>5)wet++;mx=Math.max(mx,Math.hypot(i.p.x-x0,i.p.z-z0))}for(const k of ks)i.keys[k]=0;o.push([m,stuck,wet,Math.round(mx),i.cars.length,i.peds.length,i.cars.filter(c=>c.v<.3).length])}return o}"""
with sync_playwright() as p:
    b,g=open_(p);g.evaluate("window.__stop=1");g.wait_for_timeout(300);g.screenshot(path='/tmp/i0.png');g.click('#go')
    print(g.evaluate(SIM))
    g.evaluate("__i.openMap(true)");g.screenshot(path='/tmp/im.png');g.evaluate("__i.openMap(false)")
    g.evaluate("__i.setMode('velo')")
    for n,xz in((1,'Hôtel de Ville'),(2,'Panthéon')):
        q=g.evaluate("n=>{const l=__i.PL.find(e=>e.n===n);return[l.x,l.z]}",xz);print(xz,g.evaluate(GO,[*q,-.8,30,[]]));g.screenshot(path=f'/tmp/i{n}.png')
    g.evaluate("__i.mission();__i.setK(.4)");q=g.evaluate("__i.job?[__i.job.x+6,__i.job.z+3]:[-95,40]");print(g.evaluate(GO,[*q,0,40,[]]));g.screenshot(path='/tmp/i3.png')
    # trajet jusqu'au point : livraison validee
    g.evaluate("async()=>{const j=__i.job;__i.p.x=j.x;__i.p.z=j.z;__i.sim(.03);__i.frame(performance.now(),.03)}");print(g.evaluate("[__i.job&&__i.job.c,document.getElementById('toast').textContent]"))
    g.evaluate("()=>{const l=__i.PL.find(e=>e.n==='Square Viviani');__i.setK(0);__i.travel(l.x,l.z)}");g.evaluate(GO,[None,0,0,20,[]]);g.screenshot(path='/tmp/i4.png');b.close()
    b,g=open_(p,390,844,has_touch=True,is_mobile=True,device_scale_factor=2);g.evaluate("window.__stop=1");g.screenshot(path='/tmp/m0.png');g.tap('#go');g.evaluate(GO,[-95,40,0,20,[]]);g.evaluate("__i.mission()");g.evaluate(GO,[None,0,0,3,[]]);g.screenshot(path='/tmp/m1.png');b.close()
