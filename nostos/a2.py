from tn import *
with sync_playwright() as p:
    b,g=ouvre(p);g.evaluate("window.__stop=1");g.wait_for_timeout(200);g.evaluate("window.__n.J.S.q=1");g.click('#go')
    print(g.evaluate("[__n.J.nAtt,Object.entries(__n.J.pts).filter(([k,v])=>!__n.J.atteint(...v)).map(e=>[e[0],e[1],__n.J.libre(...e[1],30)])]"))
    def S(n,x,z,h,fr=30,ks=[]):
        g.evaluate(f"__n.J.hFixe={h};__n.J.S.h={h};__n.E.k=__n.J.kDe({h})");r=g.evaluate(GO,[x,z,2.4,fr,ks]);g.wait_for_timeout(600);g.evaluate(GO,[None,0,0,2,ks]);g.screenshot(path=f'/tmp/n{n}.png');print(n,r)
    def R(n,r,x,z):
        g.evaluate(f"()=>{{const J=__n.J,E=__n.E,s=E.SA['{r}'];J.retour={{x:0,z:0}};E.ici='{r}';J.va(s.x+{x},s.z+{z},0);J.p.y=0}}");g.evaluate(GO,[None,0,0,20,[]]);g.wait_for_timeout(300);g.evaluate(GO,[None,0,0,2,[]]);g.screenshot(path=f'/tmp/n{n}.png')
    S(1,168,-52,8);S(2,60,186,12);S(3,167,22,12);S(4,150,160,18.8);S(5,-97,-24,23);S(6,98,-70,18.8);R(7,'naos',0,8);R(8,'taverne',0,3);R(9,'labyrinthe',2,8);R(10,'adyton',0,2);b.close()
grille(10)
