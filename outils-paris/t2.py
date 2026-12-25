from isotest import *
with sync_playwright() as p:
    b,g=open_(p);g.evaluate("window.__stop=1");g.wait_for_timeout(300);g.screenshot(path='/tmp/i0.png');g.click('#go')
    g.evaluate("__i.openMap(true)");g.screenshot(path='/tmp/im.png');g.evaluate("__i.openMap(false)")
    print(g.evaluate(GO,[-12,-28,-.8,60,['KeyD']]));g.screenshot(path='/tmp/i1.png')
    g.evaluate("__i.setMode('pied')");print(g.evaluate(GO,[-170,20,0,60,['KeyA']]));g.screenshot(path='/tmp/i2.png')
    g.evaluate("__i.setMode('auto');__i.setRain()");print(g.evaluate(GO,[-100,40,-1.6,60,['KeyD','KeyW']]));g.screenshot(path='/tmp/i3.png')
    g.evaluate("__i.setK(1);__i.setRain();__i.setMode('velo')");print(g.evaluate(GO,[-60,60,-.8,20,[]]));g.screenshot(path='/tmp/i4.png')
    b.close()
