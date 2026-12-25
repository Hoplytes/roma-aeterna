from tn import *
GO6="""async([n,ks])=>{const N=window.__n;for(const k of ks||[])N.K[k]=1;for(let t=0;t<n;t++){N.frame(performance.now(),.033);if(t%20==19)await new Promise(r=>setTimeout(r,1))}for(const k of ks||[])N.K[k]=0}"""
with sync_playwright() as p:
    b,g=ouvre(p);g.evaluate("window.__stop=1");g.wait_for_timeout(200);g.evaluate("Object.assign(__n.J.S,{q:2,at:1})");g.click('#go');g.evaluate("__n.J.hFixe=12;__n.E.k=0")
    P=lambda n:g.screenshot(path=f'/tmp/n{n}.png')
    g.evaluate(GO,[-14,-60,2.4,10,[]]);g.evaluate("()=>{const J=__n.J;for(let i=0;i<2;i++)J.cree(i?'pirate':'sparte',J.p.x-7+i*5,J.p.z-5,{garde:1,vu:1,laisse:60});J.verrou()}");g.evaluate(GO6,[14,[]]);P(1)
    g.evaluate("__n.J.gardeOn()");g.evaluate("async()=>{let t=0;while(t++<200&&!(__n.J.p.act&&__n.J.p.act.n==='impact'))__n.frame(performance.now(),.033);__n.frame(performance.now(),.02)}");P(2);print(g.evaluate("[__n.J.p.act&&__n.J.p.act.n,__n.J.p.en,__n.J.S.pv]"))
    g.evaluate("__n.J.gardeOff();__n.J.p.act=null;__n.J.p.en=100;__n.J.attaque()");g.evaluate(GO6,[17,[]]);print(g.evaluate("[__n.J.p.act.n,__n.J.p.act.t/__n.J.p.act.d]"));P(3);g.evaluate(GO6,[14,[]]);print(g.evaluate("[__n.J.p.act&&__n.J.p.act.n,__n.J.p.act&&__n.J.p.act.t/__n.J.p.act.d,__n.J.p.en]"));P(4);b.close()
grille(4)
