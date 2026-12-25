from tn import *
import sys
with sync_playwright() as p:
    b,g=ouvre(p,1600,900);g.evaluate("window.__stop=1");g.wait_for_timeout(200);g.evaluate("Object.assign(__n.J.S,{q:2,at:1,arc:1,egide:1,lum:1})");g.click('#go');g.evaluate("__n.J.quetes.tick=()=>{};__n.E.qual=1")
    n=0
    L=eval(sys.argv[1])
    for h,x in L:
        g.evaluate("h=>{__n.J.hFixe=h;__n.E.k=__n.J.kDe(h);__n.J.meutes.length=0}",h);
        if x.startswith('@'):g.evaluate("async x=>{const N=__n,s=N.E.SA[x];N.J.retour={x:0,z:0};N.E.ici=x;N.J.ens=[];N.J.va(s.x,s.z+s.D/2-4,0);N.J.p.y=0}",x[1:]);g.evaluate(GO,[None,0,0,40,[]]);n+=1;g.screenshot(path=f'/tmp/n{n}.png');continue
        pt=g.evaluate("k=>__n.J.pts[k]",x);g.evaluate(GO,[pt[0],pt[1],2.4,40,[]]);n+=1;g.screenshot(path=f'/tmp/n{n}.png')
    print(g.evaluate("[__n.E.Z,__n.E.VW,__n.E.nbHerbe]"));b.close()
grille(n,3 if n>4 else 2,1600,900)
