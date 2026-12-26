from tn import *
W,H=960,540
with sync_playwright() as p:
    b,g=ouvre(p,W,H);g.evaluate("window.__stop=1");g.wait_for_timeout(200);g.evaluate("Object.assign(__n.J.S,{q:7,pv:14,max:14,g:'heroine',armes:{pistolet:1,fusil:1},gun:'fusil',chg:{pistolet:12,fusil:30},mun:{pistolet:48,fusil:150},sorti:1})");g.click('#go');n=0
    def snap():
        global n;n+=1;g.screenshot(path=f'/tmp/n{n}.png')
    g.evaluate("()=>{const J=__n.J;J.meutes.length=0;J.triche=1}")
    def sc(x,z,h,k,m,js,f=60):
        g.evaluate(f"()=>{{const J=__n.J;J.hFixe={h};__n.E.k={k};J.REG.meteo='{m}'}}");g.evaluate(GO,[x,z,0,150,[]]);g.evaluate(js);g.evaluate(GO,[None,0,0,f,[]]);snap()
    K="()=>{const J=__n.J,p=J.p;J.pnj.filter(n=>n.civ&&!n.cache&&!n.mort).sort((a,b)=>Math.hypot(a.x-p.x,a.z-p.z)-Math.hypot(b.x-p.x,b.z-p.z)).slice(0,4).forEach((n,i)=>{const c=J.libre(p.x+2+i*2,p.z-1-i*1.5);n.x=c[0];n.z=c[1];J.ordre.blessePassant(n,9,i*1.3,{kb:5})})}"
    sc(-66,30,12,0,'clair',K,40)
    sc(-30,-14,18.8,.5,'brume',"()=>{const J=__n.J;J.ordre.crime(34)}",330)
    sc(60,60,23,1,'brume',"()=>0",10)
    # voiture de la garde détruite, sous l'orage
    g.evaluate("__n.J.ordre.raz()");sc(-39,20,23,1,'orage',"()=>{const J=__n.J;J.ordre.crime(34)}",300);g.evaluate("()=>{const a=__n.J.ordre.autos;if(a[0])__n.J.ordre.abime(a[0],99)}");g.evaluate(GO,[None,0,0,12,[]]);n-=1;snap()
    g.evaluate("__n.J.menu('options')");g.evaluate("document.getElementById('menu').scrollTop=9999");snap();g.evaluate("document.getElementById('menu').scrollTop=330");snap();b.close()
grille(n,2,W,H)
