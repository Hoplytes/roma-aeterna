from tn import *
W,H=1100,640
with sync_playwright() as p:
    b,g=ouvre(p,W,H);g.evaluate("window.__stop=1");g.wait_for_timeout(200);g.evaluate("Object.assign(__n.J.S,{q:7,pv:14,max:14,g:'heroine',egide:1,lum:1,armes:{pistolet:1,fusil:1,pompe:1},gun:'fusil',chg:{pistolet:12,fusil:3,pompe:2},mun:{pistolet:48,fusil:150,pompe:20},sorti:1})");g.click('#go');n=0
    def snap():
        global n;n+=1;g.screenshot(path=f'/tmp/n{n}.png')
    E=lambda t,s:print(t,g.evaluate(s),flush=True)
    R="const N=__n,J=N.J,p=J.p,E=N.E,fr=n=>{for(let i=0;i<n;i++)N.frame(performance.now(),.033)};"
    g.evaluate("()=>{const J=__n.J;J.meutes.length=0;J.REG.meteo='clair';J.hFixe=23;__n.E.k=1}")
    g.evaluate("window.__sec=1")
    # conduite : capture 1, voiture vers le bas-gauche, gauche+haut -> elle doit remonter la rue
    E('gauche+haut',"()=>{"+R+"const o=[];for(const [x,z,ks,dx,dz] of [[0,78.5,['ArrowLeft','ArrowUp'],-1,0],[0,69.5,['ArrowLeft','ArrowUp'],-1,0],[0,78.5,['ArrowRight','ArrowDown'],1,0],[0,69.5,['ArrowRight','ArrowDown'],1,0],[-42,110,['ArrowRight','ArrowUp'],0,1],[-36,110,['ArrowLeft','ArrowDown'],0,-1],[-80,-29,['ArrowLeft','ArrowUp'],-1,0]]){J.ordre.raz();N.VIE.tr=[];J.va(x,z,Math.atan2(-dx,-dz));p.mode='pied';J.monte('moto');p.vx=dx*12;p.vz=dz*12;const l=[];for(const k of ks)N.K[k]=1;for(let t=0;t<75;t++){fr(1);if(t%25==24)l.push([p.x.toFixed(0),p.z.toFixed(0)].join())}for(const k of ks)N.K[k]=0;const ex=Math.sin(p.a)*-1,ez=-Math.cos(p.a);o.push(ks.join('+')+' '+[x,z]+' -> '+l.join(' ')+' cap '+(ex-ez>.3?'haut':ex-ez<-.3?'bas':'')+(ex+ez>.3?' droite':ex+ez<-.3?' gauche':''))}J.descend();N.VIE.tr=null;J.monture=null;return '\\n'+o.join('\\n')}")
    b.close()
