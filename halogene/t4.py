from t1 import *
with sync_playwright() as p:
    b,g=ouvre(p,960,540);g.evaluate("window.__stop=1");g.wait_for_timeout(200);g.evaluate("Object.assign(__n.J.S,{q:2,at:1,arc:1,egide:1,lum:1});__n.J.S.co.lola.e=1");g.click('#go');g.evaluate("()=>{const J=__n.J;J.triche=1;J.va(...J.libre(J.pts.columbarium[0]+3,J.pts.columbarium[1]+3))}")
    for i in range(3):
        print('vigiles',g.evaluate(TUE,40),g.evaluate("[__n.J.S.co.lola.n,__n.J.p.x,__n.J.p.z,__n.J.p.mode,__n.J.pts.columbarium,JSON.stringify(__n.J.ens.filter(e=>e.pv>0).map(e=>[e.t,e.e,e.x,e.z,e.pv,e.vu,e.garde,__n.J.atteint(e.x,e.z)]))]"))
    g.evaluate("window.__sec=0");g.evaluate(GO,[None,0,0,5,[]]);g.screenshot(path='/tmp/n1.png')
    va(g,'zenith');g.evaluate("__n.J.ens=[];__n.J.meutes.length=0");g.keyboard.press('g');g.evaluate(GO,[None,0,0,90,[]]);print('moto',g.evaluate("[__n.J.p.mode,JSON.stringify(__n.J.monture&&[__n.J.monture.x-__n.J.p.x,__n.J.monture.z-__n.J.p.z])]"));g.keyboard.press('g');g.evaluate(GO,[None,0,0,50,['KeyW','ShiftLeft']]);print(g.evaluate("[__n.J.p.mode,__n.J.p.v]"));g.screenshot(path='/tmp/n2.png');b.close()
