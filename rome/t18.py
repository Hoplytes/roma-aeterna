from tn import *
P=[('planque',5.7,2.7),('atelier',-1.4,-4.5),('taverne',1.8,-4.2),('gare',-11,-8.6),('metro',-10,-2),('cachots',5.9,-7.5),('coeur',-26.5,-26.6),('phosphore',1.5,-12.5),('hypogee',9.3,6.7)]
with sync_playwright() as p:
    b,g=ouvre(p,900,640);g.evaluate("window.__stop=1");g.wait_for_timeout(200);g.evaluate("Object.assign(__n.J.S,{q:4,fin:0,g:'heros'})");g.click('#go')
    for i,(r,x,z) in enumerate(P):
        print(r,g.evaluate("""async([r,x,z])=>{const N=__n,{J,E}=N,s=E.SA[r];J.bloque=0;J.dial=null;J.retour={x:0,z:0};E.ici=r;J.va(s.x+x,s.z+z,0);J.p.y=0;for(let i=0;i<200;i++){if(!N.frame(performance.now(),.001))break;await new Promise(t=>setTimeout(t,20))}J.ens=[];for(let i=0;i<50;i++){J.p.x=s.x+x;J.p.z=s.z+z;N.frame(performance.now(),.016)}return [E.cache,E.cut.toFixed(2)]}""",[r,x,z]));g.screenshot(path=f'/tmp/n{i+1}.png')
    b.close()
grille(9,3);Image.open('/tmp/n.png').resize((1800,1280)).save('/tmp/n.png')
