from shots3 import *
with sync_playwright() as p:
    b,g=open_(p);g.evaluate("window.__stop=1");g.wait_for_timeout(1500);g.screenshot(path='/tmp/w1.png');g.click('#go')
    def S(n,x,z,k,fr=20,ks=[],js=None):
        g.evaluate(f"__i.setK({k})")
        if js:g.evaluate(js)
        r=g.evaluate(GO,[x,z,-.8,fr,ks]);g.wait_for_timeout(900);g.evaluate(GO,[None,0,0,3,[]]);g.screenshot(path=f'/tmp/w{n}.png');print(n,r)
    S(2,-48,-22,.5);S(3,-95,40,.5);S(4,-48,-22,1);S(5,-60,8,0);S(6,-95,40,1,30,[],"()=>{__i.setMode('auto')}");b.close()
grille(6)
