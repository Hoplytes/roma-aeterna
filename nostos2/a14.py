from tn import *
with sync_playwright() as p:
    b,g=ouvre(p);g.evaluate('Object.assign(__n.J.S,{q:2,at:1,arc:1,egide:1,lum:1})');g.click('#go');g.wait_for_timeout(2500);g.keyboard.press('g');g.wait_for_timeout(4500);g.keyboard.press('g');g.keyboard.down('w');g.keyboard.down('Shift');g.wait_for_timeout(1500);g.screenshot(path='/tmp/n1.png');print('v',g.evaluate("[__n.J.p.v,__n.J.p.mode]"));g.keyboard.up('w');g.keyboard.up('Shift')
    g.click('#s-chev');print(g.evaluate("__n.J.p.mode"));g.wait_for_timeout(500);g.screenshot(path='/tmp/n2.png');g.keyboard.press('Escape');g.click('#m-opt');g.click('#m-tou');g.wait_for_timeout(300);g.screenshot(path='/tmp/n3.png')
    g.keyboard.press('Escape');g.keyboard.press('Escape');g.keyboard.press('Escape')
    g.evaluate("()=>{const J=__n.J;J.va(...J.libre(...J.pts.port))}");g.wait_for_timeout(300);g.keyboard.press('g');g.wait_for_timeout(1600);g.screenshot(path='/tmp/n4.png');b.close()
grille(4)
