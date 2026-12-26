from tn import *
with sync_playwright() as p:
    b,g=ouvre(p,1280,720);g.evaluate("window.__stop=1");g.wait_for_timeout(200);g.evaluate("Object.assign(__n.J.S,{q:7,fin:0,g:'heroine',dr:300,ch:[0,1,2,3,4,5]});");g.click('#go');n=0
    def vue(r,x,z,js='',fr=60,dial=0):
        global n;n+=1
        print(r,g.evaluate("""async([r,x,z,js,fr])=>{const N=__n,J=N.J,E=N.E,s=E.SA[r];J.bloque=0;J.dial=null;J.retour={x:0,z:0};E.ici=r;J.va(s.x+x,s.z+z,0);J.p.y=0;for(let i=0;i<160;i++){if(!N.frame(performance.now(),.001))break;await new Promise(t=>setTimeout(t,25))}for(let i=0;i<20;i++)N.frame(performance.now(),.033);if(js==='E'){N.cherche()?.f()}else if(js)eval(js);for(let i=0;i<fr;i++){N.frame(performance.now(),.033);if(i%6==0)await new Promise(t=>setTimeout(t,20))}await new Promise(t=>setTimeout(t,1500));N.frame(performance.now(),.01);return N.cherche()?.l}""",[r,x,z,js,fr]));g.screenshot(path=f'/tmp/n{n}.png')
    vue('pantheon',-7,-7.2,'E',80)
    vue('taverne',3.6,1,'E',20)
    g.evaluate("document.querySelector('#do').lastElementChild?.click()");g.wait_for_timeout(300)
    vue('hypogee',0,1,"J.cree('vipere',s.x-3,s.z,{vu:1,e:'suit',y:0});J.cree('garde',s.x+3.4,s.z-1,{vu:1,e:'suit',y:0});J.cree('molosse',s.x,s.z-4,{vu:1,e:'suit',y:0})",34)
    g.evaluate("__n.J.ens=[]");vue('cachots',7,-1.4,'',10);vue('gare',15,.8,'',10);vue('insula',2.6,-.6,'',10)
    vue('cinema',0,4,'E',50);g.evaluate("document.querySelector('#do').lastElementChild?.click();for(let i=0;i<9;i++)__n.J.dial?.suite()");g.wait_for_timeout(300);g.evaluate("__n.J.S.herm=['colisee',__n.J.HERMES[3].k]");vue('metro',-7.6,-1.4,'E',20);b.close()
from PIL import Image
grille(8,2);Image.open('/tmp/n.png').resize((1600,1800)).save('/tmp/n.png')
