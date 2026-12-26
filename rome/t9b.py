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
S.co.carcer={cle:1,r:[0,1,2]};await va('taverne');fr(3);log('  Titus',J.pnj.some(n=>n.n==='Titus Corvus'&&n.ici==='taverne'&&!n.cache));
// mourir dedans
await sors();await va('hypogee');await agit(7,3.4,[0]);fr(120);S.pv=.1;J.blesse?.(5,p.x+1,p.z);for(let i=0;i<420;i++){await w(15);fr(1)}log('mort dedans : ici',E.ici,'pv',S.pv,'mort',!!p.mort,'ens pièce',J.ens.filter(e=>e.piece&&e.pv>0).length,'arène',!!J.pieces.arene,'bloque',J.bloque,p.x.toFixed(0),p.z.toFixed(0));

for(const r of ['banque','pantheon','hypogee','taverne','insula','metro','cachots','cinema','gare']){J.bloque=0;p.mort=0;S.pv=S.max;await va(r);const s=E.SA[r],T=['KeyW','KeyA','KeyS','KeyD','Space','KeyE','ShiftLeft','Tab','KeyR','KeyG','KeyB','KeyM','KeyO','KeyA','Digit1','Escape'];let hors=0,sec=0;for(let i=0;i<260;i++){const k=T[Math.random()*T.length|0],ty=Math.random()<.5?'keydown':'keyup';dispatchEvent(new KeyboardEvent(ty,{code:k,key:k,bubbles:true}));document.dispatchEvent(new KeyboardEvent(ty,{code:k,key:k,bubbles:true}));fr(3);if(i%4==0)await w(5);if(E.ici===r&&(Math.abs(p.x-s.x)>s.W/2+.2||Math.abs(p.z-s.z)>s.D/2+.2))hors++;if(!isFinite(p.x+p.z))sec++;if(J.dial&&Math.random()<.4){const b=[...$('do').children];b.length?b[Math.random()*b.length|0].click():J.dial.suite()}}for(const k of T)dispatchEvent(new KeyboardEvent('keyup',{code:k}));log('touches au hasard',r,'hors',hors,'nan',sec,'ici',E.ici,'bloque',J.bloque,'mode',p.mode);for(let i=0;i<60&&(J.dial||J.bloque);i++){if(J.dial){const b=[...$('do').children];b.length?b[b.length-1].click():J.dial.suite()}else dispatchEvent(new KeyboardEvent('keydown',{code:'Escape',key:'Escape'}));await w(60);fr(1)}log('   ensuite bloque',J.bloque)}}catch(e){log('!!!',e.message,e.stack)}
return o.join('\n')}"""
with sync_playwright() as p:
    b,g=ouvre(p,900,560);g.evaluate("window.__stop=1");g.wait_for_timeout(200);g.evaluate("Object.assign(__n.J.S,{q:7,fin:0,g:'heroine'})");g.click('#go');g.wait_for_timeout(200)
    print(g.evaluate(JS));b.close()
