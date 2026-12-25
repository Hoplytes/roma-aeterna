from a3 import *
with sync_playwright() as p:
    b,g=ouvre(p,390,844,has_touch=True,is_mobile=True,device_scale_factor=2);g.wait_for_timeout(500);g.screenshot(path='/tmp/n1.png');g.evaluate("window.__stop=1");g.wait_for_timeout(200);g.evaluate("Object.assign(__n.J.S,{q:2,at:3,ar:3,ap:1,arc:1,egide:1,lum:1})");g.tap('#go');g.evaluate("__n.J.hFixe=18.8;__n.E.k=.5")
    g.evaluate(GO,[-97,-24,2,110,[]]);g.wait_for_timeout(300);g.evaluate(GO,[None,0,0,3,[]]);g.screenshot(path='/tmp/n2.png');va(g,'theatre',0,0);g.evaluate(AGIR);g.wait_for_timeout(300);g.evaluate("__n.J.dial&&__n.J.dial.suite()");g.wait_for_timeout(200);g.screenshot(path='/tmp/n3.png');b.close()
    b,g=ouvre(p,844,390,has_touch=True,is_mobile=True,device_scale_factor=2);g.wait_for_timeout(400);g.screenshot(path='/tmp/n4.png');b.close()
    b,g=ouvre(p,1280,720);g.evaluate("Object.assign(__n.J.S,{q:4,at:3,ar:3,ap:3,arc:1,egide:1,lum:1,max:14,pv:14,x:1,z:1})");g.click('#go');g.evaluate("window.__stop=1;__n.J.hFixe=23;__n.E.k=1")
    F="()=>{window.__stop=0;return new Promise(r=>{let n=0;const t=performance.now();const f=a=>{__n.frame(a);n++;performance.now()-t>4000?(window.__stop=1,r((n/4).toFixed(1)+' ips')):requestAnimationFrame(f)};requestAnimationFrame(f)})}"
    g.evaluate(GO,[-97,-24,2,20,[]]);print('agora nuit',g.evaluate(F));g.evaluate("__n.E.qual=0");print('legers',g.evaluate(F));g.evaluate("__n.E.qual=1")
    # combat réel : égide, arc, sans triche
    va(g,'necropole',9,9);g.evaluate("()=>{const J=__n.J;for(let i=0;i<3;i++)J.cree('sparte',J.p.x-6+i*3,J.p.z-7,{garde:1,vu:1,laisse:60})}");g.evaluate(GO,[None,0,0,26,[]]);g.evaluate("__n.J.attaque();__n.J.relache()");g.evaluate(GO,[None,0,0,3,[]]);g.screenshot(path='/tmp/n5.png');g.evaluate(GO,[None,0,0,30,[]]);g.evaluate("__n.J.egide()");g.evaluate(GO,[None,0,0,5,[]]);g.screenshot(path='/tmp/n6.png');print('pv apres',g.evaluate("[__n.J.S.pv,__n.J.ens.map(e=>e.t+e.pv)]"))
    g.evaluate("__n.J.hFixe=8;__n.E.k=.1");va(g,'sommet');g.evaluate("()=>{const J=__n.J;for(let i=0;i<2;i++)J.cree('harpie',J.p.x-6+i*9,J.p.z-5,{garde:1,vu:1,laisse:60})}");g.evaluate(GO,[None,0,0,30,[]]);g.evaluate("__n.J.arcDebut()");g.evaluate(GO,[None,0,0,20,[]]);g.screenshot(path='/tmp/n7.png')
    va(g,'',0,0) if 0 else None;g.evaluate("()=>{const J=__n.J;J.S.ar=1;J.va(...J.libre(58,178))}");g.evaluate(GO,[None,0,0,70,[]]);g.screenshot(path='/tmp/n8.png');b.close()
W=[Image.open(f'/tmp/n{i}.png').convert('RGB') for i in range(1,9)];o=Image.new('RGB',(2560,1440+1700+0));x=0
for i in(0,1,2):o.paste(W[i],(x,0));x+=W[i].width+10
o=o.crop((0,0,2560,1688+1440));o.paste(W[3].resize((190,88)) if 0 else W[3].crop((0,0,170,780)),(2380,0));y=1688
for k,i in enumerate((4,5,6,7)):o.paste(W[i],((k%2)*1280,y+(k//2)*720))
o.save('/tmp/n.png');W[3].save('/tmp/m4.png')
