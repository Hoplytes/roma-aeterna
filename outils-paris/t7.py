from isotest import *
with sync_playwright() as p:
    b,g=open_(p);g.evaluate("window.__stop=1");g.wait_for_timeout(300);g.click('#go')
    def S(n,x,z,fr=6,ks=[]):print(n,g.evaluate(GO,[x,z,2.4,fr,ks]));g.wait_for_timeout(250);g.screenshot(path=f'/tmp/v{n}.png')
    B="""([i,x,z])=>{const t=__i.V.etat(),B=t.boats[i];let best=null;for(let d=0;d<B.L.at(-1);d+=4){B.d=d;__i.V.tick(.001,false);const e=Math.hypot(B.x-x,B.z-z);if(!best||e<best[0])best=[e,d]}B.d=best[1]-6;B.a=null;return [best,B.x,B.z]}"""
    S(1,-180,-50,2)
    g.evaluate("__i.setK(1);__i.V.feu=30");S(2,120,-280,190)
    g.evaluate("__i.setK(.45);__i.V.feu=0;__i.wx(2)");S(3,40,-40,30)
    g.evaluate("__i.setK(0);__i.wx(0)");t=g.evaluate("(()=>{let s=[...fetchT];return s})()") if 0 else None
    S(4,-206,-36,30)
    b.close()
