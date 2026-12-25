from shots import *
with sync_playwright() as p:
    b,g=open_(p);g.evaluate("window.__stop=1");g.wait_for_timeout(300);g.click('#go')
    def S(n,x,z,fr=20,k=[]):
        r=g.evaluate(GO,[x,z,-.8,fr,k]);print(n,r[:3]);g.wait_for_timeout(250);g.screenshot(path=f'/tmp/w{n}.png')
    W=lambda a,b:g.evaluate(f"(()=>{{const q=.70710678,a={a}/2-1408,c=896-{b}/2;return[-20+(a+c)*q,-30+(a-c)*q]}})()")
    S(1,*W(1420,1590),2);S(2,*W(1500,1890),2);S(3,*W(2100,1320),2);S(4,*W(2190,1530),2);S(5,*W(200,2270),2);S(6,*W(355,2580),2);b.close()
grille(6)
