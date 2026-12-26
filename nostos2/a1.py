from tn import *
with sync_playwright() as p:
    b,g=ouvre(p);g.wait_for_timeout(800);g.screenshot(path='/tmp/n1.png');g.evaluate("window.__stop=1");g.wait_for_timeout(200);g.evaluate("window.__n.J.S.q=1");g.click('#go')
    print(g.evaluate("[__n.J.nAtt,Object.entries(__n.J.pts).filter(([k,v])=>!__n.J.atteint(...v)).map(e=>e[0])]"))
    def S(n,x,z,h,fr=30,ks=[]):
        g.evaluate(f"__n.J.hFixe={h};__n.J.S.h={h};__n.E.k=__n.J.kDe({h})");r=g.evaluate(GO,[x,z,2.4,fr,ks]);g.wait_for_timeout(500);g.evaluate(GO,[None,0,0,2,ks]);g.screenshot(path=f'/tmp/n{n}.png');print(n,r)
    S(2,-124,138,8);S(3,-97,-24,12);S(4,-22,-60,18.8);S(5,-198,-14,18.8);S(6,-36,-160,23);b.close()
grille(6)
