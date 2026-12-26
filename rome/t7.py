from t1 import *
import random
with sync_playwright() as p:
    b,g=ouvre(p,844,390,has_touch=True,is_mobile=True,device_scale_factor=2);g.evaluate("window.__stop=1");g.wait_for_timeout(200);g.evaluate("Object.assign(__n.J.S,{q:2,at:3,ar:3,ap:1,egide:1,lum:1,armes:{pistolet:1,fusil:1},chg:{pistolet:12,fusil:30},mun:{pistolet:48,fusil:90}})");g.tap('#go');g.evaluate("0");va(g,'h_marche',3,3);g.evaluate(GO,[None,0,0,10,[]]);g.screenshot(path='/tmp/n1.png');va(g,'phosphore',0,0);g.evaluate(AGIR);g.evaluate("__n.J.dial&&__n.J.dial.suite()");g.wait_for_timeout(200);g.screenshot(path='/tmp/n2.png');b.close();print("mobile ok",flush=True)
    b,g=ouvre(p,1000,560);g.click('[data-g=heroine]');g.click('#go');g.wait_for_timeout(2600);g.screenshot(path='/tmp/n3.png')
    for _ in range(5):g.keyboard.press('e');g.wait_for_timeout(350)
    random.seed(4);t=0
    import time;t0=time.time()
    for k in range(75):
        if k%15==0:print(k,round(time.time()-t0),g.evaluate("[__n.J.bloque,!!__n.J.dial,__n.J.pause,__n.E.ici]"),flush=True)
        m=random.choice(['w','a','s','d','w','d']);n=random.choice(['a','d','w']);g.keyboard.down(m);g.keyboard.down(n)
        if random.random()<.4:g.keyboard.down('Shift')
        g.wait_for_timeout(random.randint(200,600))
        for x in random.sample(['e',' ','j','k','1','2','3','q','r','t','v','g','g','m','Escape'],2):g.keyboard.press(x);g.wait_for_timeout(60)
        for x in(m,n,'Shift'):g.keyboard.up(x)
        if k in(30,60):g.evaluate("(q)=>{Object.assign(__n.J.S,{q:2,at:1,ar:1,ap:1,egide:1,lum:1,armes:{pistolet:1,fusil:1},chg:{pistolet:12,fusil:30},mun:{pistolet:48,fusil:90}});__n.J.va(...__n.J.libre(...__n.J.pts[q]))}",'mamba' if k==30 else 'marche')
    g.keyboard.press('Escape');g.screenshot(path='/tmp/n4.png');print(g.evaluate("[__n.J.S.q,__n.J.S.pv,__n.J.bloque,__n.J.p.x|0,__n.J.p.z|0,__n.E.ici,__n.J.part.length,__n.J.obj.length,__n.J.S.dr]"));b.close();print("mobile ok",flush=True)
o=Image.new('RGB',(2000,1500));o.paste(Image.open('/tmp/n1.png').convert('RGB').resize((990,457)),(0,0));o.paste(Image.open('/tmp/n2.png').convert('RGB').resize((990,457)),(1000,0));o.paste(Image.open('/tmp/n3.png').convert('RGB'),(0,470));o.paste(Image.open('/tmp/n4.png').convert('RGB'),(1000,470));o.crop((0,0,2000,1030)).save('/tmp/n.png')
