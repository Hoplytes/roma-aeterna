from t1 import *
with sync_playwright() as p:
    b,g=ouvre(p,960,540);g.evaluate("window.__stop=1");g.wait_for_timeout(200);g.evaluate("Object.assign(__n.J.S,{q:7,fin:1,at:3,ar:3,ap:3})");g.click('#go');va(g,'zenith');g.evaluate("__n.J.ens=[];__n.J.meutes.length=0");g.keyboard.press('g');g.evaluate(GO,[None,0,0,90,[]]);g.keyboard.press('g');g.evaluate(GO,[None,0,0,30,['KeyW']]);g.wait_for_timeout(1900);print(g.evaluate(DIAL,0),g.evaluate("[__n.J.S.luc2,__n.J.p.mode]"));g.evaluate(GO,[None,0,0,20,[]]);print(g.evaluate("!!__n.J.luc"));b.close()
