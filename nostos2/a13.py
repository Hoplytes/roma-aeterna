from tn import *
import json
with sync_playwright() as p:
    b,g=ouvre(p);P=lambda n:g.screenshot(path=f'/tmp/n{n}.png')
    g.evaluate("()=>{const o=AudioBufferSourceNode.prototype.start;window.__v=[];AudioBufferSourceNode.prototype.start=function(...a){if(this.buffer&&!this.loop&&this.buffer.duration!==2.2)window.__v.push(+this.buffer.duration.toFixed(2));return o.apply(this,a)}}")
    g.evaluate('Object.assign(__n.J.S,{q:2,at:1,arc:1,egide:1,lum:1})');g.click('#go');g.wait_for_timeout(3000)
    g.keyboard.press('g');g.wait_for_timeout(900);P(1);g.wait_for_timeout(4000);print('arrive',g.evaluate("[__n.J.monture&&__n.J.monture.va,__n.J.S.xan,Math.hypot(__n.J.monture.x-__n.J.p.x,__n.J.monture.z-__n.J.p.z)]"));P(2)
    g.keyboard.press('g');g.wait_for_timeout(200);print('monte',g.evaluate("__n.J.p.mode"));g.keyboard.down('z');g.keyboard.down('Shift');g.wait_for_timeout(2500);print('vitesse',g.evaluate("__n.J.p.v"));P(3);g.keyboard.up('z');g.keyboard.up('Shift');g.keyboard.press('g');print('descend',g.evaluate("__n.J.p.mode"))
    g.evaluate("window.__stop=1");g.wait_for_timeout(200)
    r=g.evaluate("""async()=>{const N=__n,J=N.J,R=[];J.hFixe=12;const L=Object.entries(J.pts).filter(([k,v])=>Array.isArray(v)&&v.length>=2&&typeof v[0]=='number'&&Math.abs(v[0])<400&&!/ariane$|naos|taverne|forge$|barque/.test(k));for(const [k,v] of L){N.E.ici=null;J.p.mode='pied';J.p.act=null;J.boss=null;J.ens=[];J.triche=1;const f=J.libre(v[0],v[1],12);J.va(...f);J.monture=null;while(J.dial)J.dial.suite();J.bloque=0;J.siffle();const m0=J.monture;if(!m0){R.push([k,'AUCUN']);continue}const d0=Math.hypot(m0.x-J.p.x,m0.z-J.p.z);let t=0,tele=0,px=m0.x,pz=m0.z;while(J.monture&&J.monture.va&&t<400){t++;N.J.ens=[];N.frame(performance.now(),.033);if(J.monture){if(Math.hypot(J.monture.x-px,J.monture.z-pz)>2.5)tele++;px=J.monture.x;pz=J.monture.z}}
      let libre=0;J.p.mode='pied';J.p.act=null;J.siffle();const x=J.p.x,z=J.p.z;for(let k2=0;k2<4;k2++){N.K.KeyW=N.K.KeyA=N.K.KeyS=N.K.KeyD=0;N.K[['KeyW','KeyA','KeyS','KeyD'][k2]]=1;for(let i=0;i<30;i++){N.frame(performance.now(),.033);libre=Math.max(libre,Math.hypot(J.p.x-x,J.p.z-z))}}for(const c in N.K)N.K[c]=0;R.push([k,+d0.toFixed(0),+(t*.033).toFixed(1),tele,J.p.mode,+libre.toFixed(0)]);await new Promise(r=>setTimeout(r,1))}return R}""")
    print(len(r),'lieux');print([x for x in r if x[1]=='AUCUN' or x[2]>5 or x[3] or x[4]!='cheval' or x[5]<4]);print(r[:12])
    g.evaluate("()=>{const J=__n.J;J.descend();J.monture=null;__n.E.ici=null;__n.J.triche=0;window.__v.length=0}")
    # langue
    g.evaluate("location.reload()");g.wait_for_timeout(1500);g.wait_for_function("window.__n&&!document.getElementById('go').disabled",timeout=90000)
    g.evaluate("()=>{const o=AudioBufferSourceNode.prototype.start;window.__v=[];AudioBufferSourceNode.prototype.start=function(...a){if(this.buffer&&!this.loop&&Math.abs(this.buffer.duration-2.2)>.001)window.__v.push(+this.buffer.duration.toFixed(2));return o.apply(this,a)}}")
    req=[];g.on('request',lambda q:req.append(q.url.split('/voix/')[-1]) if '/voix/' in q.url else 0)
    g.evaluate('Object.assign(__n.J.S,{q:2,at:1})');g.click('#go');g.wait_for_timeout(2500);g.keyboard.press('Escape');g.click('#m-opt');g.click('#o-l button:nth-child(2)');g.wait_for_timeout(2500);P(4);print('essai grec',g.evaluate("window.__v"),[q for q in req if q.startswith('el/')][:3],g.evaluate("localStorage['nostos-langue']"))
    g.keyboard.press('Escape');g.keyboard.press('Escape');g.wait_for_timeout(5000)
    for v,t in(('oracle','Je vois… un sommet. Des plumes. Un nid qui joue faux.'),('poseidon','Que la mer s’ouvre.')):
        el=json.load(open('out/voix/el/index.json'))[v+'|'+t][2];g.evaluate("([v,t])=>{window.__v.length=0;__n.J.dit('x',v,t)}",[v,t]);g.wait_for_timeout(900);print(v,'attendu',el,'joue',g.evaluate("window.__v"));[ (g.keyboard.press('e'),g.wait_for_timeout(200)) for _ in range(3)]
    b.close()
    b,g=ouvre(p,390,844,has_touch=True,is_mobile=True,device_scale_factor=2);g.evaluate('Object.assign(__n.J.S,{q:2,at:1,arc:1,egide:1,lum:1})');g.tap('#go');g.wait_for_timeout(4000);g.tap('#s-chev');g.wait_for_timeout(4500);g.screenshot(path='/tmp/m1.png');b.close()
grille(4)
