from shots3 import *
with sync_playwright() as p:
    b,g=open_(p);g.evaluate("window.__stop=1");g.wait_for_timeout(300);g.click('#go');g.evaluate("__i.G.S.mun={pistolet:99,mitraillette:900,roquettes:20};__i.G.S.inv=99;document.getElementById('toast').style.display='none'")
    def S(n,x,z,k,fr=20,ks=[],js=None,wx=0):
        g.evaluate(f"__i.setK({k});__i.wx({wx})")
        if js:g.evaluate(js)
        r=g.evaluate(GO,[x,z,-.8,fr,ks]);g.wait_for_timeout(900);g.evaluate(GO,[None,0,0,2,ks]);g.wait_for_timeout(100);g.screenshot(path=f'/tmp/w{n}.png')
    S(1,-549,-411,.5);S(2,-905,-868,.5);S(3,-222,14,0);S(4,-707,646,0);S(5,-300,-40,1,40);S(6,-95,40,1,25)
    g.evaluate("()=>{const c=__i.cars.filter(c=>c.ia!=='epave').sort((a,b)=>Math.hypot(a.x-__i.p.x,a.z-__i.p.z)-Math.hypot(b.x-__i.p.x,b.z-__i.p.z))[1];__i.G.explose(c.x,c.y,c.z)}");g.evaluate(GO,[None,0,0,4,[]]);g.screenshot(path='/tmp/w7.png')
    S(8,-60,8,.5,20,[],None,1)
    print(g.evaluate("()=>{window.__stop=0;return new Promise(r=>{let n=0;const t=performance.now();const f=n0=>{__i.frame(n0);n++;performance.now()-t>4000?r((n/4).toFixed(1)+' ips'):requestAnimationFrame(f)};requestAnimationFrame(f)})}"))
    b.close()
grille(8)
