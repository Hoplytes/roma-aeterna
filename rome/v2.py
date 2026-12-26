from tn import *
import sys
W,H=960,540
with sync_playwright() as p:
    b,g=ouvre(p,W,H);g.evaluate("window.__stop=1");g.wait_for_timeout(200);g.evaluate("Object.assign(__n.J.S,{q:7,pv:14,max:14,g:'heros',armes:{pistolet:1,fusil:1},gun:'fusil',chg:{pistolet:12,fusil:30},mun:{pistolet:48,fusil:150},sorti:1})");g.click('#go')
    n=0
    def snap():
        global n;n+=1;g.screenshot(path=f'/tmp/n{n}.png')
    g.evaluate("()=>{const J=__n.J;J.meutes.length=0;J.REG.meteo='clair';J.triche=1;J.hFixe=12;__n.E.k=0}")
    g.evaluate(GO,[-66,30,0,30,[]])
    # verrouillage : aucun ennemi, des passants autour
    print('verrou',g.evaluate("()=>{const J=__n.J;J.pnj.filter(n=>n.civ).slice(0,3).forEach((n,i)=>{n.x=J.p.x+2+i;n.z=J.p.z-2-i});__n.frame(performance.now(),.033);J.verrou();return [J.p.vise,document.getElementById('toast').className]}"))
    # glaive sur un passant
    print('glaive',g.evaluate("""async()=>{const N=__n,J=N.J,p=J.p;J.S.sorti=0;const n=J.pnj.find(n=>n.civ&&!n.mort&&!n.cache&&Math.hypot(n.x-p.x,n.z-p.z)<8);n.x=p.x+1.6;n.z=p.z;N.souris.t=0;p.a=-Math.PI/2;for(let k=0;k<3&&!n.mort;k++){n.x=p.x+1.6;n.z=p.z;n.fuit=0;p.a=-Math.PI/2;J.attaque();J.relache();for(let i=0;i<24;i++){N.frame(performance.now(),.033)}}return [n.pv,!!n.mort,J.rech.n,J.rech.pts,n.s]}"""))
    for i in range(1):g.evaluate(GO,[None,0,0,24,[]])
    snap()
    r=g.evaluate("""async()=>{const N=__n,J=N.J,p=J.p,l=[];for(let i=0;i<900;i++){N.frame(performance.now(),.033);if(i%60==0)l.push([i/30,J.rech.n,J.ordre.autos.map(c=>c.etat+':'+Math.hypot(c.x-p.x,c.z-p.z).toFixed(0)+'/'+c.v.toFixed(0)).join(' '),J.ens.filter(e=>e.police).map(e=>e.t[0]+Math.hypot(e.x-p.x,e.z-p.z).toFixed(0)).join(' ')].join(' | '));if(i%20==0)await new Promise(r=>setTimeout(r,1));if(J.ens.filter(e=>e.police&&e.e==='frappe').length)break}return l}""");print('\n'.join(r));snap()
    # fusillade : niveau 3 à 5
    for q,(h,k) in((3,(23,1)),(5,(23,1))):
        g.evaluate(f"()=>{{const J=__n.J;J.rech.pts=__n.J.ordre.SEUIL[{q}-1]-1;J.ordre.crime(9);J.hFixe={h};__n.E.k={k};J.REG.meteo='{ 'pluie' if q==3 else 'brume'}'}}")
        g.evaluate(GO,[None,0,0,420,[]]);print(q,g.evaluate("[__n.J.rech.n,__n.J.ordre.autos.map(c=>c.ty+c.etat),__n.J.ens.filter(e=>e.police).map(e=>e.t)]"));snap()
    b.close()
grille(n,2,W,H)
