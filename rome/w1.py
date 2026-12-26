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
    E('gauche+haut',"()=>{"+R+"const o=[];for(const [x,z,ks,dx,dz] of [[0,74,['ArrowLeft','ArrowUp'],-1,0],[0,74,['ArrowRight','ArrowDown'],1,0],[0,74,['ArrowUp'],-1,0],[-39,110,['ArrowRight','ArrowUp'],0,1],[-39,110,['ArrowLeft','ArrowDown'],0,-1],[-26,74,['ArrowLeft','ArrowUp'],-1,0]]){J.ordre.raz();N.VIE.tr=[];J.va(x,z,Math.atan2(-dx,-dz));p.mode='pied';J.monte('moto');p.vx=dx*12;p.vz=dz*12;const l=[];for(const k of ks)N.K[k]=1;for(let t=0;t<75;t++){fr(1);if(t%25==24)l.push([p.x.toFixed(0),p.z.toFixed(0)].join())}for(const k of ks)N.K[k]=0;const ex=Math.sin(p.a)*-1,ez=-Math.cos(p.a);o.push(ks.join('+')+' '+[x,z]+' -> '+l.join(' ')+' cap '+(ex-ez>.3?'haut':ex-ez<-.3?'bas':'')+(ex+ez>.3?' droite':ex+ez<-.3?' gauche':''))}J.descend();N.VIE.tr=null;J.monture=null;return '\\n'+o.join('\\n')}")
    # gardes rouges
    E('gardes',"async()=>{"+R+"J.triche=1;J.va(...J.libre(24,1));fr(20);const q=J.pnj.filter(n=>n.sold&&!n.ici&&Math.hypot(n.x-p.x,n.z-p.z)<12).length;const c=J.pnj.find(n=>n.civ&&!n.sold&&!n.ici&&!n.mort);c.x=p.x+2;c.z=p.z;fr(6);J.ordre.blessePassant(c,1,0,{});const l=[q,J.rech.n,J.ens.map(e=>e.t)];let t=0,fra=0;for(;t<150;t++){fr(1);if(J.ens.some(e=>e.t==='legionnaire'&&e.e==='frappe'))fra++}l.push('frappes',fra);J.va(...J.libre(-10,-80));for(t=0;t<1500&&J.rech.n;t++)fr(1);fr(300);l.push('après',J.rech.n,J.pnj.filter(n=>n.parti).length,J.ens.length);return l}")
    # viaduc
    E('viaduc',"()=>{"+R+"J.va(...J.libre(40,-14));fr(60);const l=N.VIE.tr.filter(c=>c.x>46);return [l.length,Math.max(...l.map(c=>c.y))]}")
    E('mission',"()=>{"+R+"J.mission();fr(10);const a=document.getElementById('obj').hidden;J.mission();fr(10);return [a,document.getElementById('obj').hidden]}")
    E('objets',"()=>{"+R+"const o=[J.objet_()];J.objSuiv();o.push(J.objet_());J.objSuiv();o.push(J.objet_());J.objSuiv();return o}")
    g.evaluate("window.__sec=0")
    g.evaluate("__n.J.ordre.raz();__n.J.S.sorti=1")
    g.evaluate(GO,[-66,30,0,30,[]])
    for f in(.2,.45,.62,.86):
        g.evaluate("(f)=>{const N=__n,J=N.J;J.p.rech=0;J.S.chg.fusil=3;J.p.a=2.4;J.recharge();const d=J.ARMES.fusil.rech;while(1-J.p.rech/d<f)N.frame(performance.now(),.03)}",f);snap()
    g.evaluate("__n.J.p.rech=0");snap()
    g.evaluate("__n.J.menu('equip')");snap();b.close()
from PIL import Image
o=Image.new('RGB',(1800,1240))
for i in range(4):o.paste(Image.open(f'/tmp/n{i+1}.png').convert('RGB').crop((450,220,600,370)).resize((450,450),0),(i*450,0))
o.paste(Image.open('/tmp/n5.png').convert('RGB').resize((900,524)),(0,460));o.paste(Image.open('/tmp/n6.png').convert('RGB').resize((900,524)),(900,460));o.save('/tmp/n.png')
