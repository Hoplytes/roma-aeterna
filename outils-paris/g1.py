from shots import *
with sync_playwright() as p:
    b,g=open_(p);g.evaluate("window.__stop=1");g.wait_for_timeout(300);g.screenshot(path='/tmp/w1.png')
    g.click('#go');print(g.evaluate("JSON.stringify({p:__i.L.PORTES.map(d=>[d.n,d.x|0,d.z|0]),m:__i.V.metro.length,pk:__i.G.pick.length,g:__i.G.GARAGE,gens:__i.V.gens.map(x=>[x.id,x.x|0,x.z|0])})"))
    def S(n,x,z,fr=20,k=[]):
        print(n,g.evaluate(GO,[x,z,-.8,fr,k]));g.wait_for_timeout(250);g.screenshot(path=f'/tmp/w{n}.png')
    S(2,-95,62,40);S(3,-905,-868);S(4,-549,-411)
    def W(a,b):
        return g.evaluate(f"(()=>{{const q=.70710678,a={a}/2-1408,c=896-{b}/2;return[-20+(a+c)*q,-30+(a-c)*q]}})()")
    S(5,*W(2150,1500));S(6,*W(1440,1850));S(7,-845,560);S(8,215,-800);b.close()
grille(8)
