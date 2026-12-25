from shots3 import *
T="""async()=>{const i=__i,G=i.G,S=G.S,L=i.L,log=[],w=(n)=>{for(let t=0;t<n;t++){i.sim(.033);i.V.tick(.033,true);G.tick(.033,true)}},zz=ms=>new Promise(r=>setTimeout(r,ms)),act=()=>i.V.etat().act,clic=t=>{const b=[...document.querySelectorAll('#do button')].find(b=>b.textContent.includes(t));if(!b)return 'pas de bouton '+t;b.click();return 'ok'},txt=()=>document.getElementById('toast').textContent;
S.inv=1e9;const visite=async(r,k=0)=>{const d=L.PORTES.filter(d=>d.r===r)[k];i.travel(d.x+1,d.z);i.p.x=d.x;i.p.z=d.z;w(2);const a=act();i.V.agir();await zz(900);w(2);return [a,L.ici]},va=async(u,v)=>{const q=i.SA[L.ici];i.p.x=q.x+u;i.p.z=q.z+v;w(1);const a=act();i.V.agir();await zz(60);return a},sort=async()=>{const q=i.SA[L.ici];i.p.x=q.x;i.p.z=q.z+q.D/2-1.5;w(1);const a=act();i.V.agir();await zz(900);w(2);return [a,L.ici,i.p.x|0,i.p.z|0]};
S.eur=5000;S.vie=30;log.push(await visite('cafe'),await va(-3,-1.8),clic('Croque'),S.vie,await sort());
log.push(await visite('surplus'),await va(-1.8,-.6),clic('pompe'),JSON.stringify(S.mun),await sort());
log.push(await visite('librairie'),await va(-5,2.2),clic('guide'),i.V.guide(),await sort());
log.push(await visite('nef'));S.heat=8;S.et=3;log.push(await va(-24.6,-7),S.et,await sort());G.calme();
log.push(await visite('planque'),await va(3,1.5),await sort());
// missions
const baronne=async()=>{const o=[await visite('cave'),await va(5.5,3.4),document.getElementById('dn').textContent,clic('accepte')];if(o[3]!=='ok')o.push(clic('Compris')+clic('service'));await sort();return o};
log.push(await baronne());let c=S.mis.cibles()[0];i.p.x=c[0]+2;i.p.z=c[1];w(1);G.vehiculeTouche();log.push(['taxi',i.p.m,i.p.veh?.sp.n,S.mis.but]);w(1);i.p.x=G.GARAGE.x;i.p.z=G.GARAGE.z;i.p.v=0;w(2);log.push(['M1',S.hist,S.eur,txt()]);
log.push(await baronne());c=S.mis.cibles();log.push(['canotiers',c.length]);i.travel(-250,-800);w(60);for(const g of G.gars.filter(g=>g.t==='canotier'))G.explose(g.x,g.y,g.z);w(3);log.push(['M2',S.hist,txt()]);G.calme();
log.push(await baronne());log.push(await visite('louvre'),await va(-1.1,-5.4),S.tableau,await sort(),S.et);G.calme();log.push(await visite('cave'),await va(5.5,3.4),document.getElementById('dt').textContent.slice(0,30),clic('service'),S.hist);await sort();
log.push(await baronne());for(const q of S.mis.cibles()){i.p.x=q[0]+5;i.p.z=q[1];const v=i.cars.find(k=>k.fuyard&&k.ia==='fuite');G.explose(v.x,v.y,v.z);w(90)}log.push(['M4',S.hist,S.mis?.but,txt()]);
log.push(await baronne());{let n=0;while(S.mis&&n++<20){const v=i.cars.find(k=>k.fuyard&&k.ia==='fuite');if(v){i.p.x=v.x+12;i.p.z=v.z;G.explose(v.x,v.y,v.z)}w(40)}}log.push(['M5',S.hist,S.eur,txt()]);
return log}"""
with sync_playwright() as p:
    b,g=open_(p);g.evaluate("window.__stop=1");g.wait_for_timeout(300);g.click('#go')
    for l in g.evaluate(T):print(l)
    for n,(r,u,v) in enumerate([('cafe',0,3),('nef',-6,0),('louvre',1,-4),('cave',2,3),('quai',4,1),('planque',0,1)]):
        g.evaluate("([r])=>{__i.G.calme();const d=__i.L.PORTES.find(d=>d.r===r)||{r,n:'Station Cité'};__i.L.entre(d)}",[r]);g.wait_for_timeout(900);g.evaluate("([r,u,v])=>{const q=__i.SA[r];__i.p.x=q.x+u;__i.p.z=q.z+v}",[r,u,v]);g.evaluate(GO,[None,0,0,70,[]]);g.wait_for_timeout(200);g.screenshot(path=f'/tmp/w{n+1}.png');g.evaluate("()=>{const L=__i.L;L.fuit()}")
    b.close()
grille(6)
