from shots import *
with sync_playwright() as p:
    b,g=open_(p);g.evaluate("window.__stop=1");g.wait_for_timeout(300);g.click('#go')
    def S(n,x,z,fr=20,k=[]):
        r=g.evaluate(GO,[x,z,2.4,fr,k]);g.wait_for_timeout(250);g.screenshot(path=f'/tmp/w{n}.png');return r
    S(1,-222,14);g.evaluate("__i.openMap(true)");g.wait_for_timeout(200);g.screenshot(path='/tmp/w2.png');g.evaluate("__i.openMap(false)")
    g.evaluate("()=>{const d=__i.L.PORTES.find(d=>d.r==='surplus');__i.L.entre(d)}");g.wait_for_timeout(900);g.evaluate("()=>{const q=__i.SA.surplus;__i.p.x=q.x-1.8;__i.p.z=q.z-.4}");S(3,None,0,40);g.keyboard.press('e');g.wait_for_timeout(200);g.screenshot(path='/tmp/w3.png');g.keyboard.press('Escape');g.evaluate("__i.L.fuit()")
    g.click('#b-o');g.click('#b-m');g.wait_for_timeout(300);S(4,-60,185);print(g.evaluate("[__i.son.mus,document.getElementById('b-m').textContent,__i.son.x?.state]"))
    # vraie boucle et images par seconde
    print(g.evaluate("()=>{window.__stop=0;return new Promise(r=>{let n=0;const t=performance.now();const f=n0=>{__i.frame(n0);n++;performance.now()-t>4000?r((n/4).toFixed(1)+' ips'):requestAnimationFrame(f)};requestAnimationFrame(f)})}"));b.close()
    b,g=open_(p);g.evaluate("window.__stop=1");g.click('#go2');S(5,-95,62,30);print(g.evaluate("[__i.p.m,__i.G.S.on,document.getElementById('arme').hidden]"));g.evaluate("__i.keys.Space=1;__i.keys.KeyX=1");S(6,None,0,20);print(g.evaluate("[__i.G.S.et,__i.G.corps.length]"));b.close()
    b,g=open_(p,390,844,has_touch=True,is_mobile=True,device_scale_factor=2);g.evaluate("window.__stop=1");g.screenshot(path='/tmp/m0.png');g.tap('#go');g.evaluate(GO,[-95,55,0,40,[]]);g.evaluate("__i.G.crime(4)");c=g.evaluate("()=>{const c=__i.cars.find(c=>!c.ia);__i.p.x=c.x+2.4;__i.p.z=c.z;return 1}");g.evaluate(GO,[None,0,0,4,[]]);g.wait_for_timeout(300);g.screenshot(path='/tmp/m1.png');g.evaluate("()=>{const q=__i.L.PORTES[1];__i.p.x=q.x;__i.p.z=q.z}");g.evaluate(GO,[None,0,0,4,[]]);g.tap('#act');g.wait_for_timeout(900);g.evaluate(GO,[None,0,0,20,[]]);g.wait_for_timeout(200);g.screenshot(path='/tmp/m2.png');b.close()
grille(6)
o=Image.new('RGB',(1180,844))
for n in range(3):o.paste(Image.open(f'/tmp/m{n}.png').convert('RGB').resize((390,844)),(n*395,0))
o.save('/tmp/m.png')
