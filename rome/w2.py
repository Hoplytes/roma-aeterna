from tn import *
W,H=1100,640
with sync_playwright() as p:
    b,g=ouvre(p,W,H);g.evaluate("window.__stop=1");g.wait_for_timeout(200);g.evaluate("Object.assign(__n.J.S,{q:7,pv:14,max:14,g:'heros',egide:1,armes:{pistolet:1},gun:'pistolet',chg:{pistolet:12},mun:{pistolet:48}})");g.click('#go');n=0
    def snap():
        global n;n+=1;g.screenshot(path=f'/tmp/n{n}.png')
    g.evaluate("()=>{const J=__n.J;J.meutes.length=0;J.triche=1;J.REG.meteo='clair';J.hFixe=23;__n.E.k=1}")
    g.evaluate(GO,[38,-14,0,200,[]]);snap()
    g.evaluate(GO,[24,1,0,30,[]]);g.evaluate("()=>{const J=__n.J,p=J.p;const c=J.pnj.find(n=>n.civ&&!n.sold&&!n.ici&&!n.mort);c.x=p.x+2;c.z=p.z;c.y=p.y;c.erre=0;J.ordre.pres()}");g.evaluate(GO,[None,0,0,8,[]]);g.evaluate("()=>{const J=__n.J,c=J.ordre.pres().find(n=>n.civ&&!n.sold);J.ordre.blessePassant(c,9,0,{})}");g.evaluate(GO,[None,0,0,60,[]]);snap()
    g.evaluate("()=>{const J=__n.J;J.ordre.raz();J.hFixe=12;__n.E.k=0;J.monte('moto')}");g.evaluate(GO,[None,0,0,30,[]]);snap()
    g.evaluate("()=>{const J=__n.J;J.descend();J.dit('Nox','nox',['Je suis l’intelligence des archives. La chouette n’est qu’une image.'])}");g.wait_for_timeout(1500);g.evaluate("()=>{for(let i=0;i<4;i++)__n.frame(performance.now(),.03)}");snap();b.close()
grille(4,2,W,H)
