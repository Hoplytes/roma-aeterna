from isotest import *
G="const at=(x,z)=>{i.travel(x,z)};"
with sync_playwright() as p:
    b,g=open_(p);g.evaluate("window.__stop=1");g.wait_for_timeout(300);g.click('#go')
    print(g.evaluate("()=>{const e=__i.V.etat();return JSON.stringify({n:e.n,props:e.props,man:e.man,sap:e.sapin,gens:__i.V.gens.map(g=>[g.id,g.x|0,g.z|0]),m:__i.V.metro.map(m=>[m.n,m.x|0,m.z|0])})}"))
    n=0
    def S(x,z,fr=20,keys=[]):
        global n;n+=1;r=g.evaluate(GO,[x,z,-.8,fr,keys]);g.wait_for_timeout(250);g.screenshot(path=f'/tmp/v{n}.png');return r
    S(-48,-22);S(210,-372)
    q=g.evaluate("(()=>{const g=__i.V.gens[0];return[g.x+2,g.z+2]})()");S(*q)
    q=g.evaluate("(()=>{const t=__i.V.etat();return [t.boats[4].x,t.boats[4].z]})()");g.evaluate("__i.V.etat().boats[4].d=260");S(-95,40)
    g.evaluate("__i.wx(2)");S(-12,-28);S(-300,-40)
    g.evaluate("__i.setK(1)");S(-48,-22);S(-30,340)
    b.close()
