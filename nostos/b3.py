from tn import *
F="""async([n])=>{const N=__n;for(let t=0;t<n;t++){N.frame(performance.now(),.033);if(t%5==4)await new Promise(r=>setTimeout(r,1))}}"""
with sync_playwright() as p:
    b,g=ouvre(p,1280,720);g.evaluate("window.__stop=1");g.wait_for_timeout(200);g.evaluate("Object.assign(__n.J.S,{q:2,at:1,arc:1,egide:1,lum:1})");g.click('#go');g.evaluate("__n.J.quetes.tick=()=>{};__n.E.qual=1;__n.J.triche=1;__n.J.hFixe=12;__n.E.k=0;__n.J.meutes.length=0")
    pt=g.evaluate("__n.J.pts.depart");g.evaluate(GO,[pt[0]-6,pt[1]-9,2.4,10,[]]);n=0
    g.evaluate("()=>{const J=__n.J;J.cree('sparte',...J.libre(J.p.x-3,J.p.z-1,5),{garde:1,vu:1,laisse:60});J.verrou()}");g.evaluate(F,[10])
    for nom,u0 in(('coup',.50),('coup2',.52),('lourd',.60),('coup3',.55)):
        g.evaluate("([n])=>{const J=__n.J;J.p.act=null;J.p.en=100;J.arret=0;J.ens.forEach(e=>{e.pv=9;e.e='suit';e.te=2});if(n=='garde'){J.gardeOn()}else{J.gardeOff();J.attaque();J.relache();J.p.act.n=n;}}",[nom])
        for i in range(60):
            g.evaluate(F,[1]);u=g.evaluate("__n.J.p.act?__n.J.p.act.t/__n.J.p.act.d:1")
            if u>=u0+.05:break
        n+=1;g.screenshot(path=f'/tmp/n{n}.png',clip={'x':400,'y':160,'width':480,'height':360})
    print(g.evaluate("[__n.J.p.y,__n.J.p.x,__n.J.p.z,JSON.stringify(__n.J.p.act&&__n.J.p.act.k)]"));print(g.evaluate("(async()=>{const m=await import('./js/moteur.js');return m.hAt(__n.J.p.x,__n.J.p.z)})()"));b.close()
o=Image.new('RGB',(1920,360));[o.paste(Image.open(f'/tmp/n{i+1}.png'),(i*480,0)) for i in range(4)];o.save('/tmp/g.png')
