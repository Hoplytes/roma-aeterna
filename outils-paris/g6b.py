from shots3 import *
import random
random.seed(11)
Q="""()=>{const i=__i,V=i.V,G=i.G,log=[],w=n=>{for(let t=0;t<n;t++){i.sim(.02);V.tick(.02,true);G.tick(.02,true)}},b=()=>document.querySelector('#do button').click(),voir=id=>{const g=V.gens.find(g=>g.id===id);i.travel(g.x-1.5,g.z+1);i.p.x=g.x-1.2;i.p.z=g.z+.8;w(2);const a=V.etat().act;V.agir();if(!document.getElementById('dial').hidden)b();return a+' '+V.etat().q[id].s};
i.setMode('pied');return [];log.push(voir('livres'));for(const o of V.PAGES){i.travel(o.x,o.z);w(3)}log.push(voir('livres'));log.push(voir('pain'));for(let k=0;k<3;k++){const j=i.job;i.p.x=j.x;i.p.z=j.z;i.hud(.02)}log.push(voir('pain'),G.S.eur);
i.setMode('velo');i.travel(-95,62);let m=0;for(const k of['KeyD','KeyW','KeyA']){i.keys[k]=1;for(let t=0;t<90;t++){w(1);m=Math.max(m,i.p.v)}i.keys[k]=0}log.push('velo vmax '+m.toFixed(1));
i.p.x=i.L.PORTES[0].x;i.p.z=i.L.PORTES[0].z;return log}"""
with sync_playwright() as p:
    b,g=open_(p);g.evaluate("window.__stop=1");g.click('#go2');print(g.evaluate(Q));b.close()
    b,g=open_(p);g.click('#go');g.wait_for_timeout(500);g.evaluate("__i.G.S.gilet=100;__i.G.S.cur=2;__i.G.S.mun={pistolet:90,mitraillette:300,pompe:30,roquettes:6}")
    K=['w','a','s','d'];stats=[]
    for t in range(110):
        k=random.choice(K);g.keyboard.down(k)
        if random.random()<.3:g.keyboard.down('Shift')
        g.mouse.move(random.randint(250,900),random.randint(120,560))
        if random.random()<.8:g.mouse.down();g.wait_for_timeout(200);g.mouse.up()
        if random.random()<.28:g.keyboard.press('f')
        if random.random()<.12:g.keyboard.press('r')
        if random.random()<.06:g.keyboard.press('e')
        if random.random()<.05:g.keyboard.press('Escape')
        g.wait_for_timeout(random.randint(100,600));g.keyboard.up(k);g.keyboard.up('Shift')
        if t%10==9:stats.append(g.evaluate("(()=>{const S=__i.G.S;return [__i.p.m,S.et,S.vie|0,S.tues,__i.G.gars.length,__i.G.corps.length,S.eur,__i.L.ici]})()"))
        if t in(35,60,85,105):g.screenshot(path=f'/tmp/w{(35,60,85,105).index(t)+1}.png')
    for s in stats:print(s)
    b.close()
grille(4)
