from tn import *
JS=r"""async()=>{const N=__n,J=N.J,E=N.E,S=J.S,p=J.p,o=[],w=t=>new Promise(r=>setTimeout(r,t)),log=(...a)=>o.push(a.join(' '));
const fr=(n,d=.033)=>{for(let i=0;i<n;i++)N.frame(performance.now(),d)};
let toasts=[];const T0=J.toast,G0=J.gros;J.toast=(...a)=>{toasts.push('T:'+a[0]);return T0(...a)};J.gros=(...a)=>{toasts.push('G:'+a.join(' / '));return G0(...a)};
const $=i=>document.getElementById(i);
// agit : va au point local, choisit l'action, répond avec la liste
const agit=async(x,z,rep=[],attendu)=>{const s=E.SA[E.ici];J.va(s.x+x,s.z+z,0);p.y=0;fr(2);const c=N.cherche();const l=c?.l;if(attendu&&l!==attendu)log('   !!! attendu',attendu,'trouvé',l);if(!c)return log('   rien ici',x,z);let fini=0,calme=0,txt=[];Promise.resolve(c.f()).then(()=>fini=1,e=>{fini=1;log('!!! ERREUR',e.message,e.stack.slice(0,200))});for(let t=0;t<900&&!(fini&&calme>8);t++){calme=J.dial||J.bloque?0:calme+1;await w(12);fr(1,.02);if(J.dial){const b=[...$('do').children];if(b.length){const k=rep.length?rep.shift():b.length-1;txt.push('['+b[k].textContent+']');b[k].click()}else{J.dial.suite();if(!J.dial?.choix||1)txt.push($('dt').textContent.slice(0,0))}}}
 if(!fini)log('   !!! pas fini',l);log(' ',l,txt.filter(Boolean).join(' '),'| dr',S.dr,'pv',S.pv.toFixed(1),toasts.join(' ; '));toasts=[];};
const tue=()=>{for(const e of J.ens)if(e.pv>0&&e.x>1000){let k=0;while(e.pv>0&&k++<60)J.touche?J.touche(e,60):(e.pv=0)}};
const va=async r=>{const d=J.portes.find(d=>d.r===r);E.ici=null;p.mode='pied';J.va(d.x,d.z,0);fr(3);const c=N.cherche();let f=0;c.f().then?.(()=>f=1);for(let i=0;i<100&&!f;i++){await w(20);fr(1)}log('=='+r,c.l,'→',E.ici,'bloque',J.bloque)};
const sors=async()=>{const s=E.SA[E.ici];J.va(s.x,s.z+s.D/2-1.4,0);fr(2);const c=N.cherche();if(c?.l!=='Sortir')log('   !!! sortie :',c?.l);await J.sort();fr(3);log('  dehors',p.x.toFixed(0),p.z.toFixed(0),'ens',J.ens.filter(e=>e.piece).length,'rech',J.rech.n,'bloque',J.bloque);J.rech.n=0;J.rech.c=0};
S.dr=500;S.pv=S.max;for(let i=0;i<60;i++){fr(1);await w(15);if(J.dial)J.dial.suite()}log('début bloque',J.bloque,p.mode);try{
await va('banque');await agit(-4.8,-1.2,[0],'Parler au guichetier');log('  bq',S.bq);await agit(-4.8,-1.2,[1],'Parler au guichetier');await agit(7.2,-5.4,[0],'Forcer le coffre');log('  gardes',J.ens.filter(e=>e.pv>0&&e.x>1000).length,'rech',J.rech.n,JSON.stringify(J.rech).slice(0,120));fr(200);log('  après 6 s pv',S.pv.toFixed(1),'mort',!!p.mort);S.pv=S.max;await sors();
J.ens=J.ens.filter(e=>!e.piece);
await va('pantheon');for(const[x,z]of[[-7,-7.6],[4,-7.6],[7.6,-5.4],[7.6,5.4]])await agit(x,z,[0]);S.pv=2;fr(300);log('  Vesta pv',S.pv.toFixed(2),'reste',J.benit?.t.toFixed(0),$('benit').textContent,$('benit').hidden);await agit(-3.6,-2,[]);await agit(0,1.6+1.8,[]);J.benit.t=.01;fr(2);log('  fin',J.benit);S.pv=S.max;await sors();
await va('hypogee');await agit(-4.4,-7,[]);await agit(7,3.4,[0]);for(let v=0;v<5;v++){fr(150);const n=J.ens.filter(e=>e.pv>0&&e.x>1000).length;S.pv=S.max;p.mort=0;for(const e of J.ens)if(e.x>1000)e.pv=0;fr(6);log('  vague',v+1,'ennemis',n,'record',S.co.arene?.best,'dr',S.dr,toasts.join(' ; '));toasts=[]}await w(3000);log('  ',toasts.join(' ; '),'fioles',S.ambMax);toasts=[];await sors();
await va('taverne');await agit(-3.4,-1.6,[0]);await agit(-3.4,-1.6,[1]);for(let i=0;i<3;i++)await agit(3.6,.9,[0,i%2]);await sors();
await va('insula');S.h=22;await agit(-2.6,-.4,[0],'Dormir');log('  heure',S.h);await agit(2.6,-.6,[]);S.ch=[0,1,2,3,4];await agit(2.6,-.6,[]);await agit(3,3,[]);await agit(1.8,-1.2,[]);await agit(1.8,-1.2,[]);J.rech.n=1;await agit(-2.6,-.4,[0]);J.rech.n=0;await sors();
await va('metro');S.amb=0;await agit(11,4,[]);S.herm=[];await agit(-7.6,-1.2,[]);S.herm=['colisee'];await agit(-7.6,-1.2,[]);fr(2);log('  carte ouverte',!$('carte')?.hidden,J.bloque);J.fermeCarte?.();log('  après',J.bloque);if(J.bloque)J.bloque=0;await sors();
S.q=7;await va('cachots');await agit(-7.6,-4.6,[]);await agit(7,-1.6,[0],'Prendre les clés');log('  gardes',J.ens.filter(e=>e.pv>0&&e.x>1000).length);for(const e of J.ens)if(e.x>1000)e.pv=0;J.engage=0;fr(4);const mx=S.max;for(const x of[-7.6,-2.8,2])await agit(x,-4.6,[],'Ouvrir la cellule');log('  max',mx,'→',S.max);await agit(-6.4,3,[]);await agit(1,3,[]);await sors();
await va('cinema');await agit(0,4,[],'S’asseoir et regarder');log('  cam',J.vueCam,document.body.className);await agit(-7.6,5.4,[],'Ramasser une clé');log('  consigne',JSON.stringify(S.co.consigne));await sors();
await va('gare');await agit(15,.6,[],'Ouvrir la consigne 41');await agit(-3,-6.6,[],'Lire le tableau');await agit(10.6,-4,[0]);await agit(8.4,2.4,[]);await sors();
await va('taverne');log('  Titus',J.pnj.some(n=>n.n==='Titus Corvus'&&n.ici==='taverne'&&!n.cache));
// mourir dedans
await sors();await va('hypogee');await agit(7,3.4,[0]);fr(120);S.pv=.1;J.blesse?.(5,p.x+1,p.z);for(let i=0;i<200;i++){await w(15);fr(1)}log('mort dedans : ici',E.ici,'pv',S.pv,'mort',!!p.mort,'ens pièce',J.ens.filter(e=>e.piece&&e.pv>0).length,'arène',!!J.pieces.arene,'bloque',J.bloque,p.x.toFixed(0),p.z.toFixed(0));
}catch(e){log('!!!',e.message,e.stack)}return o.join('\n')}"""
with sync_playwright() as p:
    b,g=ouvre(p,900,560);g.evaluate("window.__stop=1");g.wait_for_timeout(200);g.evaluate("Object.assign(__n.J.S,{q:7,fin:0,g:'heroine'})");g.click('#go');g.wait_for_timeout(200)
    print(g.evaluate(JS));b.close()
