from a3 import *
with sync_playwright() as p:
    b,g=ouvre(p,844,390,has_touch=True,is_mobile=True,device_scale_factor=2);g.evaluate("window.__stop=1");g.wait_for_timeout(200);g.evaluate("Object.assign(__n.J.S,{q:2,at:3,ar:3,ap:1,arc:1,egide:1,lum:1})");g.tap('#go');g.evaluate("__n.J.hFixe=12;__n.E.k=0");va(g,'h_agora',3,3);g.evaluate(GO,[None,0,0,130,[]]);g.screenshot(path='/tmp/n1.png');b.close()
