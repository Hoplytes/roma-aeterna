from shots import *
with sync_playwright() as p:
    b,g=open_(p);g.evaluate("window.__stop=1");g.click('#go');g.evaluate("__i.G.S.inv=99;__i.G.S.gilet=100;__i.G.crime(8)")
    print(g.evaluate(GO,[-20,-60,0,260,[]]),g.evaluate("[__i.G.S.et,__i.G.gars.length,__i.cars.filter(c=>c.ia==='police').length]"));g.wait_for_timeout(200);g.screenshot(path='/tmp/w1.png');b.close()
