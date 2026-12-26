# essai rapide : le jeu démarre, le héros marche, entre dans une pièce et ressort ; capture dans /tmp/essai.png
from tn import *
with sync_playwright() as p:
    b,g=ouvre(p,1280,720);er=[];g.on('pageerror',lambda e:er.append(str(e)));g.evaluate("window.__stop=1");g.wait_for_timeout(200);g.click('#go')
    g.evaluate("async()=>{for(let i=0;i<150;i++){__n.frame(performance.now(),.033);__n.J.dial?.suite();await new Promise(r=>setTimeout(r,12))}}")
    a=g.evaluate(GO,[-70,0,2.4,1,[]]);c=g.evaluate(GO,[None,0,0,60,['KeyD']]);print('marche',a[:2],'→',c[:2]);g.screenshot(path='/tmp/essai.png')
    d=g.evaluate("""async()=>{const N=__n,J=N.J,d=J.portes.find(d=>d.r==='gare');J.ens=[];J.va(d.x,d.z,0);for(let i=0;i<3;i++)N.frame(performance.now(),.033);N.cherche()?.f();for(let i=0;i<90;i++){await new Promise(r=>setTimeout(r,20));N.frame(performance.now(),.033)}const l=N.E.ici;await J.sort();return [l,N.E.ici,J.bloque]}""");print('pièce',d)
    ok=not er and a[:2]!=c[:2] and d[0]=='gare' and d[1] is None and d[2]==0;print('TOUT VA BIEN' if ok else 'PROBLÈME',er);b.close();sys.exit(not ok)
