from isotest import *
with sync_playwright() as p:
    b,g=open_(p);g.evaluate("window.__stop=1");g.wait_for_timeout(1500);g.screenshot(path='/tmp/i0.png')
    g.click('#go')
    for n,a in(('1',[-95,40,0,40,['KeyW','KeyD']]),('2',[-170,20,0,60,['KeyD']]),('3',[-9,-6,0,30,[]])):
        print(g.evaluate(GO,a));g.screenshot(path=f'/tmp/i{n}.png')
    g.evaluate("__i.setK(1)");print(g.evaluate(GO,[-330,-40,0,30,[]]));g.screenshot(path='/tmp/i4.png')
    b.close()
