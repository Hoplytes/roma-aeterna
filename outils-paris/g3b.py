from shots3 import *
T="""async()=>{const i=__i,G=i.G,S=G.S,log=[],w=(n,ks=[])=>{for(const k of ks)i.keys[k]=1;for(let t=0;t<n;t++){i.sim(.033);i.V.tick(.033,true);G.tick(.033,true)}for(const k of ks)i.keys[k]=0},st=()=>`vie ${S.vie|0} et ${S.et} heat ${S.heat.toFixed(1)} € ${S.eur} gars ${G.gars.length} pol ${i.cars.filter(c=>c.ia==='police').length} corps ${G.corps.length} m ${i.p.m}`;
i.travel(-95,40);w(30);const c=i.cars.filter(c=>!c.ia).sort((a,b)=>Math.hypot(a.x-i.p.x,a.z-i.p.z)-Math.hypot(b.x-i.p.x,b.z-i.p.z))[0];i.p.x=c.x+2;i.p.z=c.z;w(1);log.push(['act2',G.act2]);G.vehiculeTouche();log.push(['monte',i.p.m,i.p.veh?.sp.n]);
let mv=0;for(let k=0;k<12;k++){w(20,['ShiftLeft',['KeyW','KeyD','KeyS','KeyA'][k%4]]);mv=Math.max(mv,Math.abs(i.p.v))}log.push(['conduite vmax',mv.toFixed(1),st(),'veh',i.p.veh?.vie|0]);
// ecraser
for(let k=0;k<5;k++){const q=i.peds.filter(c=>!c.mort)[0];if(!q||i.p.m!=='auto')break;i.p.x=q.x;i.p.z=q.z;i.p.v=9;w(1)}log.push(['ecrase',S.tues,st()]);
w(200);log.push(['6s apres',st()]);if(i.p.m==='auto')G.descend();S.vie=100;log.push(['descend',st()]);w(120);log.push(['4s a pied',st()]);
S.inv=1e9;S.mun={pistolet:200,mitraillette:900,pompe:50,roquettes:20};S.cur=2;for(let k=0;k<300;k++){i.keys.KeyX=1;w(1)}i.keys.KeyX=0;log.push(['10s de tir',st(),'mun',S.mun.mitraillette,'tues',S.tues]);S.cur=4;for(let k=0;k<200;k++){i.keys.KeyX=1;w(1)}i.keys.KeyX=0;log.push(['roquettes',st(),'epaves',i.cars.filter(c=>c.ia==='epave').length]);
w(400);log.push(['13s',st()]);S.inv=0;S.vie=20;let n=0;while(!S.fin&&n++<900)w(1);log.push(['mort apres',(n*.033).toFixed(1),S.fin?.type]);w(130);log.push(['renait',st(),i.p.x|0,i.p.z|0]);
G.calme();G.gars.length=0;w(1);G.crime(1);w(1);n=0;i.p.v=0;while(!S.fin&&n++<1500)w(1);log.push(['arrestation',(n*.033).toFixed(1),S.fin?.type,st()]);w(130);log.push([st()]);return log}"""
with sync_playwright() as p:
    b,g=open_(p);g.evaluate("window.__stop=1");g.wait_for_timeout(300);g.click('#go')
    for l in g.evaluate(T):print(l)
    # captures
    g.evaluate("__i.G.S.mun={pistolet:200,mitraillette:900,pompe:50,roquettes:20};__i.G.S.cur=2;__i.G.S.vie=100;__i.G.crime(8)")
    g.evaluate("__i.G.S.inv=99")
    def S(n,x,z,fr,k=[],a=-.8):
        r=g.evaluate(GO,[x,z,a,fr,k]);print(n,r,g.evaluate("[__i.G.S.et,__i.G.gars.length,__i.G.corps.length]"));g.wait_for_timeout(250);g.screenshot(path=f'/tmp/w{n}.png')
    S(1,-95,58,150);g.evaluate("__i.keys.KeyX=1");S(2,None,0,25);g.evaluate("__i.G.S.cur=4");S(3,None,0,12);S(4,None,0,40);g.evaluate("__i.keys.KeyX=0;__i.setK(1)");S(5,None,0,60)
    g.evaluate("()=>{const i=__i,c=i.cars.filter(c=>c.ia!=='epave')[0];if(c){i.G.monte(c)}}");S(6,None,0,45,['ShiftLeft','KeyD']);b.close()
grille(6)
