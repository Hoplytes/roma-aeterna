from tn import *
from PIL import Image,ImageDraw
W,H=960,540
with sync_playwright() as p:
    b,g=ouvre(p,W,H);g.evaluate("window.__stop=1");g.wait_for_timeout(200);g.evaluate("Object.assign(__n.J.S,{q:7,g:'heros',armes:{pistolet:1},chg:{pistolet:12},mun:{pistolet:48},sorti:0})");g.click('#go')
    g.evaluate("document.getElementById('hud').style.visibility='hidden'")
    # cherche des points cachés
    pts=g.evaluate("""async()=>{const N=__n,J=N.J,E=N.E;J.meutes.length=0;J.hFixe=12;E.k=0;J.REG.meteo='clair';const o=[];for(const [x,z] of [[-20,40],[20,60],[-60,60],[60,40],[-10,-80],[20,-80],[-70,-80],[80,-60],[-20,100],[10,40],[-60,20],[40,60],[-100,60],[-60,110]]){N.E.ici=null;J.va(...J.libre(x,z));for(let t=0;t<200;t++){if(!N.frame(performance.now(),.001))break;await new Promise(r=>setTimeout(r,20))}for(let r=0;r<5;r++){const a=J.p.x,c=J.p.z;N.frame(performance.now(),.02);if(E.cache){o.push([a,c]);break}J.va(...J.libre(a-3,c+3))}}return o}""");print(pts)
    I=[]
    for (x,z) in pts[3:4]+pts[6:9]:
        for h,k in((12,0),(23,1))[:1 if x>0 else 2]:
            for v in(0,1,2,3):
                g.evaluate("""async([x,z,h,k,v])=>{const N=__n,J=N.J,E=N.E;E.vue=v;J.hFixe=h;E.k=k;J.va(x,z,2.4);J.ens=[];const c=J.libre(x-2,z-3);J.cree('garde',...c,{vu:0,laisse:.1});for(let i=0;i<200;i++){if(!N.frame(performance.now(),.001))break;await new Promise(r=>setTimeout(r,20))}E.k=k;E.cut=v==3?0:1;for(let i=0;i<14;i++)N.frame(performance.now(),.033);J.bloque=0}""",[x,z,h,k,v]);g.screenshot(path='/tmp/v.png');I.append(Image.open('/tmp/v.png').convert('RGB').crop((180,40,780,500)))
    b.close()
n=len(I)//4;o=Image.new('RGB',(2400,460*n));[o.paste(m,(i%4*600,i//4*460)) for i,m in enumerate(I)];o.resize((1800,345*n)).save('/tmp/v.png')
