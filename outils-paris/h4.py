from shots3 import *
with sync_playwright() as p:
    b,g=open_(p);g.evaluate("window.__stop=1");g.wait_for_timeout(300);g.click('#go');g.evaluate("document.getElementById('toast').style.display='none'")
    def S(n,x,z,k,wx=0):
        g.evaluate(f"__i.setK({k});__i.wx({wx})")
        g.evaluate(GO,[x,z,-.8,20,[]]);g.wait_for_timeout(900);g.evaluate(GO,[None,0,0,2,[]]);g.wait_for_timeout(100);g.screenshot(path=f'/tmp/w{n}.png')
    S(1,-95,40,1);S(2,-60,8,.5);S(3,-549,-411,.5);S(4,-222,14,0)
    F="()=>{window.__stop=0;return new Promise(r=>{let n=0;const t=performance.now();const f=a=>{__i.frame(a);n++;performance.now()-t>4000?r((n/4).toFixed(1)+' ips'):requestAnimationFrame(f)};requestAnimationFrame(f)})}"
    print('max',g.evaluate(F));g.evaluate("window.__stop=1;document.getElementById('b-q').click()");print(g.evaluate("document.getElementById('b-q').textContent"),g.evaluate(F))
    b.close()
grille(4)
