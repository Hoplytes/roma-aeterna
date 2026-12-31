# arène d'essai : ouvre l'arène depuis l'écran titre, vérifie chaque règle du combat, puis fait jouer un robot contre chaque adversaire.
# « python3 ta.py » ; avec CAP=1, captures dans /tmp/ar_*.png
from tn import *
import os
CAP=os.environ.get('CAP')
REGLES="""()=>{const A=__ar,p=A.p,M=A.M,EQ=A.EQ,r={};window.__fixe=.0166;const pas=n=>{for(let i=0;i<n;i++)A.image(performance.now())},seul=(k,d=1.9)=>{A.lanceCombat(A.COMBATS.find(c=>c.k===k));const e=M.ens[0];p.x=2685;p.z=2238;e.x=p.x;e.z=p.z-d;e.a=Math.PI;p.a=0;p.vise=e;e.te=99;return e},pv=e=>+(e.def.pv-e.pv).toFixed(1);
for(const [d,g,x] of [['glaive','ecu',0],['masse','ecu',0],['glaive','glaive',0],['glaive','masse',0],['glaive','ecu',1],['masse','ecu',1]]){Object.assign(EQ,{d,g,deux:x});let e=seul('voyou');A.presse('d');A.lache('d');pas(60);const a=pv(e);e=seul('voyou');A.presse('d');pas(110);A.lache('d');const b=pv(e);let c=null;if(g!=='ecu'){e=seul('voyou');A.presse('g');A.lache('g');pas(60);c=pv(e)}r[d+'+'+g+(x?' à deux mains':'')]={leger:a,lourd:b,gauche:c}}
Object.assign(EQ,{d:'glaive',g:'ecu',deux:0});
let e=seul('voyou');const frap=(e,t)=>{e.e='arme';e.k=e.def.atq[0];e.te=e.arme=t;e.hit=0;e.lueur=0};
frap(e,.4);A.presse('g');pas(50);r.bloque=[p.pv,Math.round(p.en),A.ST.bloques];A.lache('g');
e=seul('voyou');frap(e,.4);while(e.e==='arme')pas(1);pas(1);A.presse('g');pas(14);r.parade=[A.ST.parades,e.etourdi>0,p.pv];A.lache('g');pas(4);A.presse('d');A.lache('d');pas(60);r.critique=[A.ST.critiques,pv(e)];
e=seul('voyou',1.6);e.a=0;pas(1);e.a=0;A.presse('d');A.lache('d');pas(60);r.dos=[A.ST.critiques,pv(e)];
e=seul('voyou');frap(e,.4);pas(20);A.ordre('roule');pas(40);r.roulade=[p.pv,A.ST.recus];
e=seul('pretorien');e.te=99;for(let i=0;i<4;i++){A.presse('d');A.lache('d');pas(34)}r.presse=[A.ST.punis,pv(e),p.act?.n];
e=seul('arbaletrier',8);e.te=0;let n=0;while(e.e!=='tire'&&n++<300)pas(1);pas(40);r.trait=[p.pv,n];
e=seul('arbaletrier',8);e.te=0;n=0;while(!A.bal.length&&n++<300)pas(1);while(A.bal.length&&Math.hypot(A.bal[0].x-p.x,A.bal[0].z-p.z)>1.8)pas(1);A.presse('g');pas(50);r.renvoi=[A.ST.parades,pv(e),p.pv];A.lache('g');
Object.assign(EQ,{d:'glaive',g:'ecu',deux:1});e=seul('voyou');frap(e,.4);A.presse('g');pas(50);r.garde2=[+p.pv.toFixed(1),Math.round(p.en),A.ST.bloques];A.lache('g');
e=seul('voyou');frap(e,.4);while(e.e==='arme')pas(1);pas(1);A.presse('g');pas(14);r.garde2_au_bon_moment=[A.ST.parades,A.ST.bloques,e.etourdi>0];A.lache('g');
for(const x of [0,1]){EQ.deux=x;e=seul('voyou',6);p.en=40;p.enT=0;A.presse('g');pas(120);const a=p.en;A.lache('g');pas(30);r['endurance_en_garde'+(x?'_deux_mains':'')]=[a,p.en>a]}
EQ.deux=0;EQ.dos=1;for(const k of ['voyou','pretorien','arbaletrier']){e=seul(k,3);e.a=0;pas(90);const calme=e.e;p.vise=e;p.z=e.z+1.8;A.presse('d');A.lache('d');pas(60);r['de_dos_'+k]=[calme,A.ST.critiques,pv(e),e.e]}
e=seul('voyou',3);e.a=Math.PI;pas(2);r.vue_de_face=e.e;e=seul('voyou',3);e.a=0;p.v=6;A.ordre('roule');pas(3);r.bruit=e.e;EQ.dos=0;return r}"""
# robot : verrouille, bloque ou esquive ce qu'il voit venir après un temps de réaction, frappe quand c'est ouvert ; adresse entre 0 et 1
ROBOT="""([k,d,g,x,ad,graines])=>{const A=__ar,p=A.p,M=A.M,o=[];window.__fixe=.033;const son0=0;for(let s=0;s<graines;s++){Object.assign(A.EQ,{d,g,deux:x,dos:0});A.lanceCombat(A.COMBATS.find(c=>c.k===k));let t=0,garde=0;while(t<150&&!A.fin){t+=.033;const E=M.ens.filter(e=>e.pv>0),D=e=>Math.hypot(e.x-p.x,e.z-p.z);if(!E.length)break;const v=E.sort((a,b)=>D(a)-D(b))[0];if(p.vise!==v)p.vise=v;const dang=E.find(e=>(e.e==='arme'&&e.te<.22&&D(e)<e.k.po+1)||(e.e==='vise'&&e.te<.05))||A.bal.find(b=>!b.renvoi&&Math.hypot(b.x-p.x,b.z-p.z)<7);
 if(dang&&!dang.jug){dang.jug=1;dang.ok=Math.random()<ad;setTimeout(()=>{},0)}for(const e of E)if(!['arme','vise','frappe'].includes(e.e))e.jug=0;
 for(const c in A.K)A.K[c]=0;const pg=(x||g==='ecu');if(dang&&dang.ok){if(pg&&p.en>30){if(!garde){A.presse('g');garde=1}}else if(!p.act)A.ordre('roule')}else{if(garde){A.lache('g');garde=0}if(p.pv<45&&p.posca&&D(v)>4)A.ordre('boit');else if(D(v)>2.2+(v.def.r)){A.K.KeyW=0;const a=Math.atan2(-(v.x-p.x),-(v.z-p.z)),X=(-Math.sin(a)-Math.cos(a)),Y=(-Math.sin(a)+Math.cos(a));if(X>.4)A.K.KeyD=1;if(X<-.4)A.K.KeyA=1;if(Y>.4)A.K.KeyW=1;if(Y<-.4)A.K.KeyS=1;if(D(v)>6)A.K.ShiftLeft=1}else if(p.en>35&&!(v.presse>=2&&v.pt>0&&['suit','pare'].includes(v.e)&&!(v.etourdi>0))&&Math.random()<.35){A.presse('d');A.lache('d')}}A.image(performance.now())}A.lache('g');o.push([M.gagne&&!p.mort?1:p.mort?0:-1,+t.toFixed(0),Math.round(p.pv),A.ST.parades,A.ST.recus])}return o}"""
with sync_playwright() as p:
    b,g=ouvre(p,1280,720);er=[];g.on('pageerror',lambda e:er.append(str(e)));g.click('#i-ar');g.wait_for_function('window.__ar',timeout=30000);g.wait_for_timeout(600)
    if CAP:g.screenshot(path='/tmp/ar_menu.png')
    g.evaluate('window.__stop=1;window.__sec=1');g.wait_for_timeout(100);r=g.evaluate(REGLES)
    for k,v in r.items():print(k,v)
    for k in ('voyou','bande','pretorien','arbaletrier','trois'):
        for a in (('glaive','ecu',0),('masse','ecu',1)):
            for ad in (.55,.85):
                if os.environ.get('SEUL') and k not in os.environ['SEUL']:continue
                o=g.evaluate(ROBOT,[k,*a,ad,6]);print(k,a,ad,'gagnés',sum(x[0]==1 for x in o),'/',len(o),'durée',sorted(x[1] for x in o)[3],'pv',[x[2] for x in o],'bloqué' if any(x[0]==-1 for x in o) else '')
    if CAP:
        g.evaluate('window.__sec=0');SC="([k,d,g,x,js,n])=>{Object.assign(__ar.EQ,{d,g,deux:x});__ar.lanceCombat(__ar.COMBATS.find(c=>c.k===k));window.__fixe=.0166;const p=__ar.p,M=__ar.M,e=M.ens[0];eval(js);for(let i=0;i<n;i++)__ar.image(performance.now())}"
        for i,c in enumerate([['trois','glaive','ecu',0,"p.vise=M.ens[1]",70],['voyou','masse','ecu',1,"e.x=p.x-1.4;e.z=p.z-1.2;e.te=9;p.vise=e;__ar.presse('d');__ar.lache('d')",36],['bande','glaive','glaive',0,"e.x=p.x-1.4;e.z=p.z-1.2;e.te=9;p.vise=e;__ar.presse('g');__ar.lache('g')",26],['arbaletrier','masse','ecu',0,"e.te=0;p.vise=e;__ar.presse('g')",75]]):
            g.evaluate(SC,c);g.wait_for_timeout(50);g.screenshot(path=f'/tmp/ar_{i}.png')
    print('TOUT VA BIEN' if not er else er);b.close()
