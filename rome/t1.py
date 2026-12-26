# joue la quête principale : dialogues, boss (héros protégé), récompenses
from tn import *
DIAL="""async(c)=>{const J=__n.J;let n=0,l=[];const t0=performance.now();while(performance.now()-t0<40000){__n.frame(performance.now(),.05);await new Promise(r=>setTimeout(r,8));if(J.dial){n=0;const b=document.getElementById('do').children;if(b.length){l.push('choix:'+[...b].map(e=>e.textContent).join('/'));b[Math.min(c||0,b.length-1)].click()}else{J.dial.suite()}}else if(!J.bloque&&++n>25)break}return [J.S.q,J.S.at,J.S.ar,J.S.ap,J.S.max,J.S.dr,J.bloque,l.join(' | ')]}"""
AGIR="""()=>{const N=__n,J=N.J;for(let i=0;i<8;i++)N.frame(performance.now(),.033);const b=document.getElementById('act');const t=b.hidden?null:b.textContent;J.agir();return t}"""
TUE="""async(q)=>{const N=__n,J=N.J,p=J.p;let t=0,mx=0;const dead0=J.S.q+'/'+J.S.ar+'/'+J.S.at;while(t<q*30){t++;J.p.en=100;N.frame(performance.now(),.033);if(t%12==11)await new Promise(r=>setTimeout(r,0));const l=J.ens.filter(e=>e.pv>0&&(e.garde||e.vu));mx=Math.max(mx,l.length);if(!l.length&&t>60)break;const e=l.sort((a,b)=>Math.hypot(a.x-p.x,a.z-p.z)-Math.hypot(b.x-p.x,b.z-p.z))[0];if(e){const d=Math.hypot(e.x-p.x,e.z-p.z);p.a=Math.atan2(-(e.x-p.x),-(e.z-p.z));if(d>2.4){const u=(e.x-p.x+e.z-p.z)*.7071/d,b=(e.x-p.x-e.z+p.z)*.7071/d;N.stick.x=u;N.stick.y=-b}else{N.stick.x=N.stick.y=0}if(d<3.4+e.def.r&&t%9==0){N.souris.t=0;J.attaque();J.relache()}}}N.stick.x=N.stick.y=0;for(let i=0;i<90;i++){N.frame(performance.now(),.033)}return ['duree',(t/30).toFixed(1),'max',mx,'reste',J.ens.filter(e=>e.pv>0).map(e=>e.t+e.pv),'pv',J.S.pv]}"""
def va(g,k,dx=0,dz=0,ici=None):
    if ici:g.evaluate(f"()=>{{const J=__n.J,s=__n.E.SA['{ici}'];J.retour={{x:J.p.x,z:J.p.z}};__n.E.ici='{ici}';J.va(s.x+{dx},s.z+{dz},0);J.p.y=0;J.ens=[]}}")
    else:g.evaluate(f"()=>{{const J=__n.J;__n.E.ici=null;J.va(...J.libre(J.pts['{k}'][0]+{dx},J.pts['{k}'][1]+{dz},12))}}")
    g.evaluate("async()=>{for(let t=0;t<120;t++){if(!__n.frame(performance.now(),.001))break;await new Promise(r=>setTimeout(r,25))}for(let i=0;i<10;i++)__n.frame(performance.now(),.033)}")
if __name__=='__main__':
  import sys
  G=sys.argv[1] if len(sys.argv)>1 else 'heros'
  with sync_playwright() as p:
    b,g=ouvre(p,960,540);g.evaluate("window.__stop=1");g.wait_for_timeout(200);g.evaluate(f"__n.J.S.g='{G}'");g.click('#go');st=lambda:g.evaluate("(({q,at,ar,ap,pv,max,dr,fin})=>[q,at,ar,ap,pv,max,dr,fin])(__n.J.S)");N=[0]
    def P():N[0]+=1;g.evaluate("window.__sec=0;for(let i=0;i<3;i++)__n.frame(performance.now(),.01)");g.screenshot(path=f'/tmp/n{N[0]}.png');g.evaluate("window.__sec=1")
    def pnj(n):
        g.evaluate(f"()=>{{const J=__n.J,n=J.pnj.find(n=>n.n==='{n}');__n.E.ici=n.ici||null;if(n.ici)J.retour={{x:0,z:0}};J.ens=[];const s=n.ici&&__n.E.SA[n.ici];const c=n.ici?[n.x,n.z+1.6+(n.loin||0)]:J.libre(n.x+1,n.z+1,4);J.va(...c);if(n.ici)J.p.y=0}}");g.evaluate("async()=>{for(let t=0;t<120;t++){if(!__n.frame(performance.now(),.001))break;await new Promise(r=>setTimeout(r,25))}for(let i=0;i<10;i++)__n.frame(performance.now(),.033)}")
    A=lambda:print(g.evaluate(AGIR),g.evaluate(DIAL,0),st(),flush=True)
    g.wait_for_timeout(1700);print('reveil',g.evaluate(DIAL,0));pnj('Rufus');A();P();pnj('Flavia');A();P()
    g.evaluate("__n.J.triche=1");va(g,'mamba',0,6);print('mamba',g.evaluate(TUE,5));P();print(g.evaluate(TUE,150));print(g.evaluate("()=>{const s=__n.J.pts.mamba,o=__n.J.obj.filter(o=>o.k==='coffre'&&Math.hypot(o.x-s[0],o.z-s[1])<17&&o.act()==='Ouvrir le coffre').sort((a,b)=>Math.hypot(a.x-s[0]-10,a.z-s[1]+5)-Math.hypot(b.x-s[0]-10,b.z-s[1]+5))[0];__n.J.va(o.x+.8,o.z+.8);return[o.x-s[0],o.z-s[1]]}"));A();pnj('Flavia');A()
    pnj('la centurionne Valeria');A();va(g,'broyeur');print('broyeur',g.evaluate(TUE,4));P();print(g.evaluate(TUE,150));pnj('la centurionne Valeria');A()
    pnj('Egeria');A();g.evaluate("()=>{const J=__n.J;__n.E.ici=null;J.va(52,-128)}");g.evaluate(GO,[52,-126,0,6,[]]);print('drones',g.evaluate(TUE,3));P();print(g.evaluate(TUE,200));va(g,'coffreA');A();pnj('Egeria');A()
    pnj('le sénateur Maximus');A();P();va(g,'tour');print(g.evaluate(AGIR));g.wait_for_timeout(1000);print('ici',g.evaluate("[__n.E.ici,__n.J.p.x-__n.E.SA.coeur.x,__n.J.p.z-__n.E.SA.coeur.z,__n.J.chemin&&__n.J.chemin(__n.J.p.x,__n.J.p.z).length]"));g.evaluate(GO,[None,0,0,20,[]]);P()
    g.evaluate("()=>{const s=__n.E.SA.coeur;__n.J.va(s.x+.5,s.z+7)}");g.evaluate("async()=>{for(let i=0;i<6;i++)__n.frame(performance.now(),.033)}");g.wait_for_timeout(2900);print('goliath',g.evaluate(TUE,5));P();print(g.evaluate(TUE,200));g.wait_for_timeout(1900);print(g.evaluate(DIAL,0),st())
    g.evaluate("()=>{const s=__n.E.SA.coeur;__n.J.va(s.x,s.z-4)}");print(g.evaluate(AGIR));g.wait_for_timeout(900);print(g.evaluate("[__n.E.ici,__n.J.bloque]"));g.evaluate(DIAL,0);g.wait_for_timeout(1200);g.evaluate("async()=>{for(let i=0;i<4;i++)__n.frame(performance.now(),.033)}");g.wait_for_timeout(1200);print(g.evaluate(DIAL,0));print('seraphin',g.evaluate(TUE,6));P();print(g.evaluate(TUE,250),st());g.wait_for_timeout(2300);print(g.evaluate(DIAL,0),st(),g.evaluate("document.getElementById('obj').textContent"))
    g.evaluate("()=>{const s=__n.E.SA.sommet;__n.J.va(s.x,s.z-7.2)}");print(g.evaluate(AGIR))
    ph=0
    r=g.evaluate("""async()=>{const CHX="""+(sys.argv[2] if len(sys.argv)>2 else '0')+""",J=__n.J;window.__ph=[];const t0=performance.now();let l=[],s=0,u=0;while(performance.now()-t0<60000){__n.frame(performance.now(),.033);await new Promise(r=>setTimeout(r,16));if(J.dial){const b=document.getElementById('do').children;if(b.length){l.push([...b].map(e=>e.textContent).join('/'));b[Math.min(CHX,b.length-1)].click()}else if(++s%6==0)J.dial.suite()}else if(!document.getElementById('generique').hidden)break;if(J.S.fin&&performance.now()-t0>u+2500&&__ph.length<7){u=performance.now()-t0;__n.frame(performance.now(),.001);__ph.push(__n.E.canvas.toDataURL('image/jpeg',.8))}}return [l,(performance.now()-t0)/1000]}""");print(r,st());P()
    import base64
    for i,x in enumerate(g.evaluate("__ph")):open(f'/tmp/a{i}.jpg','wb').write(base64.b64decode(x.split(',')[1]))
    g.click('#gf');pnj('Rufus');A();g.keyboard.press('g');g.evaluate(DIAL,0);print('luc2',g.evaluate("[__n.J.S.luc2,!!__n.J.luc,__n.J.p.mode]"));P();b.close()
  grille(N[0],3,960,540)
