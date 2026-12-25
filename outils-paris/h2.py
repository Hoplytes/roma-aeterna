from shots3 import *
with sync_playwright() as p:
    b,g=open_(p);g.evaluate("window.__stop=1");g.wait_for_timeout(300);g.click('#go');g.evaluate("__i.G.S.mun={pistolet:99,mitraillette:900,roquettes:20};__i.G.S.inv=99;document.getElementById('toast').style.display='none'")
    def S(n,x,z,k,fr=20,ks=[],js=None,wx=0):
        g.evaluate(f"__i.setK({k});__i.wx({wx})")
        if js:g.evaluate(js)
        r=g.evaluate(GO,[x,z,-.8,fr,ks]);g.wait_for_timeout(700);g.evaluate(GO,[None,0,0,2,ks]);g.wait_for_timeout(100);g.screenshot(path=f'/tmp/w{n}.png')
    S(1,-60,8,1,30,[],None,1);S(2,-150,60,.5,30);S(3,-20,-60,1,150,[],"__i.G.crime(8)");S(4,None,0,1,14,['KeyX'],"__i.G.S.cur=4")
    g.evaluate("__i.G.calme()");S(5,-48,-22,.5,30,[],None,2);g.evaluate("()=>{const d=__i.L.PORTES.find(d=>d.r==='nef');__i.L.entre(d)}");g.wait_for_timeout(900);S(6,None,0,.5,30);b.close()
grille(6)
