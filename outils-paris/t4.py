from isotest import *
R="""async()=>{const i=window.__i,o=[];// trajets diriges : suivre les rues jusqu'a chaque lieu, glouton
for(const m of['velo','auto'])for(const l of i.PL){i.setMode(m);i.travel(l.x,l.z);const d=Math.round(Math.hypot(i.p.x-l.x,i.p.z-l.z));let best=0;for(const k of['KeyW','KeyA','KeyS','KeyD']){i.travel(l.x,l.z);const a=i.p.x,b=i.p.z;i.keys[k]=1;for(let t=0;t<120;t++)i.sim(.033);i.keys[k]=0;best=Math.max(best,Math.hypot(i.p.x-a,i.p.z-b))}o.push([m,l.n,d,Math.round(best)])}
let t=performance.now();for(let k=0;k<200;k++)i.sim(.016);o.push('ms/sim '+((performance.now()-t)/200).toFixed(2));return o}"""
with sync_playwright() as p:
    b,g=open_(p);g.evaluate("window.__stop=1");g.wait_for_timeout(300);g.screenshot(path='/tmp/i0.png');g.click('#go')
    for r in g.evaluate(R):print(r)
    g.evaluate("__i.setMode('velo');__i.openMap(true)");g.screenshot(path='/tmp/i1.png');g.evaluate("__i.openMap(false)")
    q=g.evaluate("[__i.PL.at(-1).x,__i.PL.at(-1).z]");g.evaluate(GO,[*q,-.8,40,['KeyS']]);g.screenshot(path='/tmp/i2.png')
    g.evaluate("__i.setK(.5)");g.evaluate(GO,[-40,-60,-.8,20,[]]);g.screenshot(path='/tmp/i3.png')
    g.evaluate("__i.setK(1);__i.setMode('auto')");g.evaluate(GO,[-90,42,-1.6,20,['KeyD']]);g.screenshot(path='/tmp/i4.png');b.close()
    b,g=open_(p,390,844,has_touch=True,is_mobile=True,device_scale_factor=2);g.evaluate("window.__stop=1");g.screenshot(path='/tmp/m0.png');g.tap('#go');g.evaluate(GO,[-95,40,0,20,[]]);g.evaluate("__i.mission()");g.evaluate(GO,[None,0,0,3,[]]);g.wait_for_timeout(400);g.screenshot(path='/tmp/m1.png');b.close()
