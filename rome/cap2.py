# captures dans le jeu : python3 cap2.py sortie.png x,z,heure | salle:nom ...   (planche 2 colonnes)
import sys,os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from tn import *
from PIL import Image
W,H=1280,720;V=sys.argv[2:];I=[]
GO2="""async([x,z,ici])=>{const N=__n,J=N.J;J.ens=[];if(ici){const s=N.E.SA[ici];J.retour={x:0,z:0};N.E.ici=ici;J.va(s.x+x,s.z+z,0);J.p.y=0}else{N.E.ici=null;J.va(...J.libre(x,z),2.4)}for(let i=0;i<40;i++){N.frame(performance.now(),.033)}for(let i=0;i<90;i++){N.frame(performance.now(),.001);await new Promise(r=>setTimeout(r,20))}}"""
with sync_playwright() as p:
    b,g=ouvre(p,W,H);g.evaluate("window.__stop=1");g.wait_for_timeout(200);g.evaluate("Object.assign(__n.J.S,{q:7,fin:1,egide:1,lum:1,g:'heroine',armes:{pistolet:1,fusil:1},chg:{pistolet:12,fusil:30},mun:{pistolet:48,fusil:90},gun:'fusil',sorti:1})");g.click('#go')
    g.evaluate("()=>{const N=__n;N.J.meutes.length=0;N.E.qual=1;document.getElementById('hud').style.visibility='hidden'}")
    for n,v in enumerate(V):
        if v.startswith('salle:'):
            a=v[6:].split(',');g.evaluate(GO2,[float(a[1]) if len(a)>1 else 0,float(a[2]) if len(a)>2 else 2,a[0]])
        else:
            x,z,m=v.split(',');h,k={'jour':(12,0),'soir':(18.8,.5),'nuit':(23,1)}[m];g.evaluate(f"()=>{{__n.J.hFixe={h};__n.E.k={k}}}");g.evaluate(GO2,[float(x),float(z),None]);g.evaluate(f"()=>{{for(let i=0;i<3;i++){{__n.E.k={k};__n.frame(performance.now(),.02)}}}}")
        g.screenshot(path=f'/tmp/c{n}.png');I.append(Image.open(f'/tmp/c{n}.png').convert('RGB'));print(v,flush=True)
    b.close()
c=2;o=Image.new('RGB',(W*c,H*((len(I)+1)//c)));[o.paste(m,(i%c*W,i//c*H)) for i,m in enumerate(I)];o.save(sys.argv[1])
