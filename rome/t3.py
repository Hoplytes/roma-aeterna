# la fin, en temps réel et affichée
from tn import *
import time
with sync_playwright() as p:
    b,g=ouvre(p,960,540);g.evaluate("Object.assign(__n.J.S,{q:6,at:3,ar:3,ap:3,arc:1,egide:1,lum:1,g:'heroine'})");g.click('#go');g.evaluate("()=>{const N=__n,s=N.E.SA.sommet;N.J.retour={x:0,z:0};N.E.ici='sommet';N.J.va(s.x+2.2,s.z-7,0);N.J.p.y=0;N.J.ens=[]}");g.wait_for_timeout(4000);g.screenshot(path='/tmp/n1.png');g.keyboard.press('e');n=1;t0=time.time();
    while time.time()-t0<150 and n<16:
        g.wait_for_timeout(2600);s=g.evaluate("[__n.J.S.fin,!!__n.J.dial,document.getElementById('do').children.length,document.getElementById('generique').hidden,__n.E.k,__n.J.S.h]")
        if s[0] or n<3:n+=1;g.screenshot(path=f'/tmp/n{n}.png');print(n,s,flush=True)
        if not s[3]:break
        if s[1]:g.keyboard.press('Enter') if s[2] else g.keyboard.press('e')
    g.click('#gf');g.wait_for_timeout(3000);n+=1;g.screenshot(path=f'/tmp/n{n}.png');g.keyboard.press('g');g.wait_for_timeout(1500);g.keyboard.press('g');g.wait_for_timeout(4500)
    for _ in range(10):
        if g.evaluate("!!__n.J.dial"):n+=0;g.screenshot(path=f'/tmp/n{n+1}.png');g.keyboard.press('e')
        g.wait_for_timeout(1200)
    n+=1;print(g.evaluate("[__n.J.S.luc2,!!__n.J.luc,__n.J.p.mode]"));b.close()
grille(n,3,960,540)
