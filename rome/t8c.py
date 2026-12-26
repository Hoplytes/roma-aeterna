import sys
from tn import *
P=[[-86,-121],[-122,15],[66,99],[-52,121],[124,-23.5],[113.4,-34],[28,30.5],[118,-14],[104,-30]]
with sync_playwright() as p:
    b,g=ouvre(p,1280,720);g.evaluate("window.__stop=1");g.wait_for_timeout(200);g.evaluate("Object.assign(__n.J.S,{q:7,fin:0,g:'heroine',dr:5000})");g.click('#go')
    for i,d in enumerate(P):print(d,g.evaluate(GO,[*d,2.4,50,[]]),g.evaluate("document.getElementById('act').textContent"));g.screenshot(path=f'/tmp/n{i+1}.png')
    b.close()
grille(9,3);Image.open('/tmp/n.png').resize((1920,1080)).save('/tmp/n.png')
