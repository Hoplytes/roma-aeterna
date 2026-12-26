from tn import *
F="""async([n])=>{const N=__n;for(let t=0;t<n;t++){N.frame(performance.now(),.033);if(t%5==4)await new Promise(r=>setTimeout(r,1))}}"""
with sync_playwright() as p:
    b,g=ouvre(p,1280,720);errs=[];g.on('pageerror',lambda e:errs.append(str(e)));g.evaluate("window.__stop=1");g.wait_for_timeout(200);g.evaluate("Object.assign(__n.J.S,{q:2,at:1,arc:1,egide:1,lum:1})");g.click('#go');g.evaluate("__n.J.quetes.tick=()=>{};__n.E.qual=1;__n.J.triche=1;__n.J.hFixe=12;__n.E.k=0;__n.J.meutes.length=0")
    pt=g.evaluate("__n.J.pts.ferme");g.evaluate(GO,[pt[0]+18,pt[1]-26,2.4,10,[]]);P=lambda n:g.screenshot(path=f'/tmp/n{n}.png')
    g.evaluate("()=>{const J=__n.J;for(let i=0;i<2;i++)J.cree('pirate',...J.libre(J.p.x-5+i*4,J.p.z-4,5),{garde:1,vu:1,laisse:60});J.verrou()}");g.evaluate(F,[12]);g.evaluate("__n.J.attaque();__n.J.relache()")
    for i in range(40):
        g.evaluate(F,[1]);u=g.evaluate("__n.J.p.act&&__n.J.p.act.t/__n.J.p.act.d")
        if u and u>.42:break
    P(1);g.evaluate("__n.J.p.act=null;__n.J.p.en=100;__n.J.attaque()")
    for i in range(60):
        g.evaluate(F,[1]);u=g.evaluate("__n.J.p.act&&__n.J.p.act.n=='lourd'&&__n.J.p.act.t/__n.J.p.act.d")
        if u and u>.38:g.evaluate("__n.J.relache()")
        if u and u>.60:break
    P(2)
    g.evaluate("()=>{const J=__n.J;J.ens=[];J.p.vise=null;J.p.act=null;J.orage=1;__n.E.rain=1}");g.evaluate(F,[30]);P(3)
    g.evaluate("()=>{const J=__n.J;J.orage=0;__n.E.rain=0;J.hFixe=18.8;__n.E.k=.5;const b=J.cree('erymanthe',...J.libre(J.p.x-7,J.p.z-7,6),{garde:1,vu:1,laisse:60});J.boss=b}");g.evaluate(F,[34]);P(4);g.wait_for_timeout(2200);g.evaluate(F,[20]);P(5)
    g.evaluate("()=>{const J=__n.J;J.ens=[];J.boss=null;J.siffle()}");g.evaluate(F,[60]);g.evaluate("__n.J.siffle()");g.evaluate("__n.K.KeyA=1");g.evaluate(F,[40]);P(6);print(errs,g.evaluate("[__n.J.p.mode,__n.J.p.v,__n.E.nbHerbe,__n.J.VIE.ai.length,__n.J.VIE.pa.length]"));b.close()
grille(6,3)
