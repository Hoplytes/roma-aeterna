from tn import *
import sys
# (point ou x,z ; heure ; k ; fichier ; zoom)
V=[((-39,-6),'jour','r1'),((-39,-6),'nuit','r2'),((-39,136),'jour','r3'),((-114,10),'soir','r5'),((-62,-122),'nuit','r6'),((74,-104),'nuit','r8'),((-62,124),'nuit','r9'),((94,54),'jour','r7')]
sel=sys.argv[1].split(',') if len(sys.argv)>1 else [v[2] for v in V]
W,H=1920,1080
with sync_playwright() as p:
    b,g=ouvre(p,W,H);g.evaluate("window.__stop=1");g.wait_for_timeout(200);g.evaluate("Object.assign(__n.J.S,{q:7,fin:1,arc:1,egide:1,lum:1,g:'heroine',luc2:0})");g.click('#go')
    g.evaluate("()=>{const N=__n;N.J.meutes.length=0;N.E.qual=1;N.J.sansLuc=1;document.getElementById('hud').style.visibility='hidden'}");print('pnj',g.evaluate("__n.J.pnj.length"))
    for (x,z),m,f in V:
        if f not in sel:continue
        h,k,mou,rain={'jour':(12,0,.02,0),'soir':(18.8,.5,.05,0),'nuit':(23,1,.55,0)}[m]
        g.evaluate(f"()=>{{__n.J.hFixe={h};__n.E.k={k};__n.J.pluie=0}}")
        g.evaluate(GO.replace("J.va(...J.libre(x,z),a??2.4)","J.va(...J.libre(x,z),a??2.4)"),[x,z,2.4,50,[]]);g.evaluate(f"()=>{{for(let i=0;i<3;i++){{__n.E.k={k};__n.E.mou={mou};__n.E.rain=0;__n.frame(performance.now(),.02)}}}}")
        g.evaluate("async()=>{for(let i=0;i<160;i++){__n.frame(performance.now(),.001);await new Promise(r=>setTimeout(r,25))}}");g.screenshot(path=f'/tmp/{f}.png');print(f,flush=True)
    b.close()
