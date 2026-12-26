# robot joueur mortel : garde, roulade, frappe dans les ouvertures ; mesure la difficulté
from tn import *
import sys
BOT="""async([t,n,ep,niv,max,opt])=>{const N=__n,J=N.J,S=J.S,p=J.p;Object.assign(S,{epee:ep,max:max,pv:max,amb:S.ambMax,arc:0,...opt});p.en=100;p.act=null;p.mort=0;p.inv=0;p.vise=null;p.garde=p.gv=0;J.ens=[];J.boss=null;J.triche=0;const x0=p.x,z0=p.z;for(let i=0;i<n;i++)J.cree(t,...J.libre(p.x-6+i*3,p.z-7,6),{garde:1,vu:1,laisse:90,hx:p.x,hz:p.z});J.verrou();let f=0,fi=0,bl=0,ro=0,cps=0,wait=0;const rnd=Math.random;const rea=[.34,.24,.16][niv];
while(f<30*150){f++;N.frame(performance.now(),.0333);if(f%200==0)await new Promise(r=>setTimeout(r,0));if(p.mort)break;const l=J.ens.filter(e=>e.pv>0);if(!l.length)break;if(!p.vise)J.verrou();const v=p.vise||l[0],d=Math.hypot(v.x-p.x,v.z-p.z),A=Math.atan2(-(v.x-p.x),-(v.z-p.z));N.stick.x=N.stick.y=0;const va=(a)=>{const dx=-Math.sin(a),dz=-Math.cos(a);N.stick.x=(dx+dz)*.7071;N.stick.y=-(dx-dz)*.7071};
let men=null;for(const e of l){const q=Math.hypot(e.x-p.x,e.z-p.z);if((e.e==='arme'&&(e.arme-e.te)>rea&&q<(e.k?e.k.po+1.6:16)||e.e==='frappe'||e.e==='charge'&&q<9||e.e==='pique')&&!(men&&men.te<e.te))men=e}
if(men){const lourd=men.k&&(men.k.lourd||men.k.tour)||men.e==='charge'&&men.def.boss||men.def.bete;const im=men.e==='arme'?men.te:0;if(niv>0&&lourd&&im<.22&&!p.act&&p.en>5){const a=Math.atan2(-(men.x-p.x),-(men.z-p.z));va(a+1.7);J.roule();ro++}else if(!lourd||niv===0){if(!p.gv){J.gardeOn();bl++}}else J.gardeOff()}
else{J.gardeOff();const bou=v.def.bou&&!(v.etourdi>0);const ouv=v.etourdi>0||v.e==='repos'&&v.te>.35||!bou&&(v.e==='mal'||v.e==='suit'&&v.te>.5)||v.def.bete&&v.e==='suit';if(S.pv<S.max*.38&&S.amb>0&&!p.act&&(d>4||v.etourdi>0||v.e==='repos'))J.boit();else if(d>2.3+v.def.r*.8)va(A);else if(!p.act&&p.en>26&&(ouv||v.def.vol&&v.haut<2)&&rnd()<[.1,.25,.5][niv]){J.attaque();J.relache();cps++}else if(p.act&&p.act.n.startsWith('coup')&&p.en>22&&ouv&&rnd()<.3){J.attaque();J.relache();cps++}else if(p.en<30)va(A+Math.PI)}}
N.stick.x=N.stick.y=0;J.gardeOff();const r=[p.mort?'MORT':'ok',+(f/30).toFixed(0)+'s','pv',+S.pv.toFixed(1)+'/'+max,'fioles',S.amb+'/'+S.ambMax,'ennemi',J.ens.filter(e=>e.pv>0).map(e=>Math.round(e.pv/e.def.pv*100)+'%').join(','),'gardes',bl,'roulades',ro];if(p.mort){await new Promise(r=>setTimeout(r,4200))}J.ens=[];return r.join(' ')}"""
if __name__=='__main__':
  with sync_playwright() as p:
    b,g=ouvre(p,640,400);g.evaluate("window.__stop=1");g.wait_for_timeout(200);g.evaluate("Object.assign(__n.J.S,{q:2,at:3,ar:3,ap:3,herm:['agora']})");g.click('#go');g.evaluate("__n.J.hFixe=12;__n.J.quetes.tick=()=>{};__n.J.meutes.length=0;__n.E.qual=0;window.__sec=1")
    for t,n,ep,mx,o in(('pirate',1,0,10,{}),('pirate',2,0,10,{}),('sparte',3,0,12,{}),('sanglier',2,0,10,{}),('harpie',3,0,12,{}),('capitaine',1,0,10,{}),('erymanthe',1,0,12,{}),('minotaure',1,1,14,{'cuir':1})):
        for niv in(0,1,2):
            r=[]
            for k in range(3):
                g.evaluate("()=>{const J=__n.J;J.va(...J.libre(-60,96))}");g.evaluate(GO,[None,0,0,3,[]]);r.append(g.evaluate(BOT,[t,n,ep,niv,mx,o]))
            print(t,n,['débutant','moyen','bon'][niv],'|',' || '.join(r),flush=True)
    b.close()
