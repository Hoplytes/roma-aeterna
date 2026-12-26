from tn import *
P=[[-90,-121],[-82.5,-121],[-126,15],[-122,19]]
with sync_playwright() as p:
    b,g=ouvre(p,1280,720);g.evaluate("window.__stop=1");g.wait_for_timeout(200);g.evaluate("Object.assign(__n.J.S,{q:7,fin:0,g:'heroine',dr:5000})");g.click('#go')
    print(g.evaluate("__n.J.obj.filter(o=>o.act&&o.x<1000&&(typeof o.act=='function'?1:/station/.test(o.act))).map(o=>[+o.x.toFixed(1),+o.z.toFixed(1),o.ra,String(o.act).slice(0,60)])"))
    for i,d in enumerate(P):print(d,g.evaluate(GO,[*d,2.4,50,[]]),g.evaluate("[document.getElementById('act').textContent,document.getElementById('act').hidden]"));g.screenshot(path=f'/tmp/n{i+1}.png')
    b.close()
grille(4,2);Image.open('/tmp/n.png').resize((1600,900)).save('/tmp/n.png')
