from isotest import *
Q="""async()=>{const i=__i,V=i.V,log=[],E=()=>V.etat(),wait=n=>{for(let t=0;t<n;t++)i.sim(.02),V.tick(.02,true)},b=()=>document.querySelector('#do button').click(),go=o=>{i.travel(o.x,o.z)},voir=id=>{const g=V.gens.find(g=>g.id===id);i.travel(g.x+1.5,g.z+1);wait(2);const a=E().act;V.agir();const vis=!document.getElementById('dial').hidden;const t=document.getElementById('dt').textContent;if(vis)b();return [a,vis,t.slice(0,30)]},st=id=>JSON.stringify(E().q[id]);
i.setMode('pied');
for(const id of['livres','noel']){log.push(voir(id));for(const o of id==='livres'?V.PAGES:V.CADO){go(o);wait(3)}log.push(id+st(id));log.push(voir(id)+st(id))}
log.push(voir('chat'));{const c=E().cat;go({x:c.x+7,z:c.z});i.setMode('velo');i.p.v=5;wait(3);const mv=c.v;for(let k=0;k<200;k++)V.tick(.02,true);i.setMode('pied');i.p.v=0;i.p.x=c.x+1.5;i.p.z=c.z;wait(2);log.push(['chat fuit',mv,E().act]);V.agir();wait(20)}log.push(voir('chat')+st('chat'));
log.push(voir('photo'));for(const n of['Notre-Dame','Hôtel de Ville','Sainte-Chapelle','Panthéon']){go(i.PL.find(l=>l.n===n));wait(2);log.push(E().act);V.agir()}log.push(voir('photo')+st('photo'));
log.push(voir('pigeons'));go(i.PL[0]);for(let k=0;k<400&&E().q.pigeons.n<5;k++){wait(3);const f=E().fl.find(f=>!f.v);if(f){i.p.x=f.x;i.p.z=f.z;i.p.v=3;V.tick(.02,true)}}log.push(voir('pigeons')+st('pigeons'));
log.push(voir('toile'));go(i.PL.find(l=>l.n==='Pont Saint-Louis'));wait(3);log.push('jour '+st('toile'));i.setK(1);wait(3);log.push(voir('toile')+st('toile'));
i.setK(0);log.push(voir('voleur'));i.setMode('velo');{const v=E().voleur;log.push(['voleur',!!v]);let far=0,x0=v.x,z0=v.z,ok=0;for(let k=0;k<3000&&E().voleur;k++){V.tick(.02,true);far=Math.max(far,Math.hypot(v.x-x0,v.z-z0));if(i.blocked&&0)ok++}log.push(['parcours',far|0]);if(E().voleur){i.p.x=v.x;i.p.z=v.z;wait(2)}}log.push(voir('voleur')+st('voleur'));
log.push(voir('pain'));for(let k=0;k<3;k++){const j=i.job;i.p.x=j.x;i.p.z=j.z;i.hud(.02)}log.push(st('pain'));log.push(voir('pain')+st('pain'));
for(const o of V.CROI){go(o);wait(2)}log.push(E().crois);return log}"""
with sync_playwright() as p:
    b,g=open_(p);g.evaluate("window.__stop=1");g.wait_for_timeout(300);g.click('#go')
    for l in g.evaluate(Q):print(l)
    g.evaluate("__i.setK(1)");print(g.evaluate(GO,[-60,-50,-.8,60,[]]));g.wait_for_timeout(300);g.screenshot(path='/tmp/v1.png')
    g.keyboard.press('c');g.wait_for_timeout(200);g.screenshot(path='/tmp/v2.png');g.keyboard.press('Escape');g.evaluate("__i.V.feu=0;__i.setK(0)")
    g.evaluate("""()=>{const t=__i.V.etat(),m=__i.V.metro[1];let best=0,B=t.boats[4];for(let d=0;d<900;d+=5){B.d=d;__i.V.tick(.001,false);const e=Math.hypot(B.x+100,B.z-10);if(!best||e<best[0])best=[e,d]}B.d=best[1];B.a=null}""")
    g.evaluate(GO,[-95,40,-.8,15,[]]);g.evaluate(GO,[-105,38,2.5,1,[]]);g.wait_for_timeout(300);g.screenshot(path='/tmp/v3.png')
    m=g.evaluate("[__i.V.metro[1].x,__i.V.metro[1].z]");g.evaluate(GO,[*m,0,5,[]]);g.keyboard.press('e');g.wait_for_timeout(200);g.screenshot(path='/tmp/v4.png')
    g.click('#do button:nth-child(5)');g.wait_for_timeout(1400);print(g.evaluate("[__i.p.x,__i.p.z,__i.V.bloque]"));b.close()
    b,g=open_(p,390,844,has_touch=True,is_mobile=True,device_scale_factor=2);g.evaluate("window.__stop=1");g.screenshot(path='/tmp/m0.png');g.tap('#go')
    q=g.evaluate("[__i.V.gens[1].x+1.5,__i.V.gens[1].z+1]");g.evaluate(GO,[*q,0,20,[]]);g.wait_for_timeout(300);g.screenshot(path='/tmp/m1.png');g.tap('#act');g.wait_for_timeout(200);g.screenshot(path='/tmp/m2.png');b.close()
