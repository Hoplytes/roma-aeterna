from isotest import *
with sync_playwright() as p:
    b,g=open_(p);g.evaluate("window.__stop=1");g.wait_for_timeout(300);g.click('#go')
    def S(n,x,z,fr=6,ks=[]):print(n,g.evaluate(GO,[x,z,2.4,fr,ks]));g.wait_for_timeout(250);g.screenshot(path=f'/tmp/v{n}.png')
    S(1,-180,-50);S(2,-206,-36,40);g.evaluate("(()=>{const m=__i.V.gens[1];window.G_=[m.x,m.z]})()")
    t=g.evaluate("fetch('data/vie.json').then(r=>r.json()).then(d=>{const c=d.tables.map(a=>[d.tables.filter(b=>Math.hypot(a[0]-b[0],a[2]-b[2])<12).length,a[0],a[2]]).filter(a=>Math.hypot(a[1]+20,a[2]+30)<420).sort((a,b)=>b[0]-a[0]);return c.slice(0,3)})");print(t)
    S(3,t[0][1]+3,t[0][2]+3,30);g.evaluate("__i.setK(1)");S(4,t[0][1]+3,t[0][2]+3,30);b.close()
