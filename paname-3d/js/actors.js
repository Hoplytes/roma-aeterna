// Voitures, personnages et arbres : géométries MIT de Slop New York, matériaux et animation propres à ce jeu.
import * as THREE from 'three';
import { BODY_SPECS, CAR_PARTS, carLayout, buildCarGeometry, buildCarProxyGeometry } from './mit/cars.js';
import { BONE, BIND, buildPersonGeometry } from './mit/person.js';
import { createLeafAtlas, buildTreeGeometries } from './mit/trees.js';
import { U } from './materials.js';
const f = x => { const s = (+x).toFixed(4); return s; };
// ---------------------------------------------------------------- voitures
export const KINDS = [{ s: 'suv', k: [.9, .87, .855] }, { s: 'sedan', k: [.95, .97, .93] }, { s: 'suv', k: [.96, .97, .95] }, { s: 'van', k: [.93, .95, .92] }];
export const pickKind = h => h < .5 ? 0 : h < .74 ? 1 : h < .9 ? 2 : 3;
function planes(pts, m) { const o = []; for (let i = 0; i < pts.length; i++) { const [ax, ay] = pts[i], [bx, by] = pts[(i + 1) % pts.length], l = Math.hypot(bx - ax, by - ay), nx = (by - ay) / l, ny = -(bx - ax) / l; o.push([nx, ny, ax * nx + ay * ny - m[i]]); } return o; }
export function carKind(i) {
  const { s, k } = KINDS[i], sp = BODY_SPECS[s], fix = g => { g = g.clone(); g.rotateY(Math.PI); g.scale(k[0], k[1], k[2]); g.setAttribute('oPos', new THREE.BufferAttribute(g.attributes.position.array.map((v, j) => v / k[j % 3] * (j % 3 === 1 ? 1 : -1)), 3)); g.deleteAttribute('uv'); return g; };
  return { hi: fix(buildCarGeometry(sp)), lo: fix(buildCarProxyGeometry(sp)), mat: carMaterial(sp, false), live: carMaterial(sp, true), len: (sp.zFront - sp.zRear) * k[2] };
}
function carMaterial(sp, live) {
  const L = carLayout(sp), c = sp.cabin, bc = L.belt.cowl, bd = L.belt.deck, rf = L.rail.front, rm = L.rail.mid, rr = L.rail.rear, ge = c.glassEnd ?? c.deck;
  const poly = (p, m, u, v) => planes(p, m).map(q => `${f(q[0])}*${u}+${f(q[1])}*${v}-(${f(q[2])})`).reduce((a, b) => `max(${a},${b})`);
  const side = poly([[c.cowl, bc.y], [c.roofFront, rf.y], [L.rail.roofMid, rm.y], [c.roofRear, rr.y], [ge, L.body(ge).yE - .004]], [.048, .028, .028, .034, .02], 'p.z', 'p.y'), front = poly([[-1, c.cowl], [-1, c.roofFront], [rf.x, c.roofFront], [bc.x, c.cowl]], [0, .042, .058, .048], 'ax', 'p.z'), rear = poly([[-1, c.roofRear], [-1, c.deck], [bd.x, c.deck], [rr.x, c.roofRear]], [0, .045, .062, .048], 'ax', 'p.z');
  const F = sp.front, Rr = sp.rear, fl = F.lamp, rl = Rr.lamp, van = sp.name === 'van', gr = F.grille.outline, gx = Math.max(...gr.map(q => q[0])), gy0 = Math.min(...gr.map(q => q[1])), gy1 = Math.max(...gr.map(q => q[1])), sill = sp.sill[1][1];
  const m = new THREE.MeshStandardMaterial({ roughness: .3, metalness: 0, envMapIntensity: 1.25 });
  m.customProgramCacheKey = () => 'car' + sp.name + live;
  m.onBeforeCompile = s => {
    Object.assign(s.uniforms, U);
    s.vertexShader = s.vertexShader.replace('#include <common>', '#include <common>\nattribute vec3 oPos;attribute float partId;varying vec3 vP,vO;varying float vI;varying vec3 vCol;').replace('#include <begin_vertex>', '#include <begin_vertex>\nvP=oPos;vO=vec3(-normal.x,normal.y,-normal.z);vI=partId;vCol=vec3(1.);\n#ifdef USE_INSTANCING_COLOR\nvCol=instanceColor;\n#endif').replace('#include <color_vertex>', '');
    s.fragmentShader = s.fragmentShader.replace('#include <common>', `#include <common>
varying vec3 vP,vO,vCol;varying float vI;uniform float uNight,uSnow,uWet;uniform vec3 uLO;uniform sampler2D uLG;float rgh=.3;vec3 em=vec3(0.);
float cv(float d,float w){return smoothstep(w*.6,-w*.6,d);}float bn(float d,float h,float w){return smoothstep(h+w*.5,max(0.,h-w*.5),abs(d))*min(1.,2.*h/w+.1);}`)
      .replace('#include <color_fragment>', '').replace('#include <roughnessmap_fragment>', 'float roughnessFactor=rgh;').replace('#include <emissivemap_fragment>', `totalEmissiveRadiance+=em;{vec3 W_=cameraPosition-(vec4(vViewPosition,0.)*viewMatrix).xyz;vec2 l_=texture2D(uLG,(W_.xz-uLO.xy)*uLO.z).rg;totalEmissiveRadiance+=diffuseColor.rgb*vec3(1.,.66,.34)*uNight*1.7*l_.r*exp(-max(0.,W_.y-l_.g-4.)*.22);}`)
      .replace('#include <map_fragment>', `
vec3 p=vP,n=normalize(vO),w=max(fwidth(p),vec3(.0008));float ax=abs(p.x),we=max(w.x,max(w.y,w.z));int id=int(vI+.5);vec3 paint=vCol*.92;vec3 col=paint;float wd=length(vec2(abs(p.z)-${f(sp.wheelZ)},p.y-${f(sp.wheelRadius)}))/${f(sp.wheelRadius)};
vec3 vd=normalize(vViewPosition);float fr=pow(1.-abs(dot(vd,normalize(vNormal))),4.);
if(id==1){
 float ns=smoothstep(.45,.6,abs(n.x));float dS=${side},dF=${front},dR=${rear};
 float g=ns>.5?cv(dS,we):(p.z>${f((c.roofFront + c.roofRear) / 2)}?cv(dF,we):${van ? '0.' : 'cv(dR,we)'});float seal=ns>.5?cv(dS-.02,we):(p.z>0.?cv(dF-.02,we):${van ? '0.' : 'cv(dR-.02,we)'});
 ${c.pillars.map(q => `if(ns>.5)g*=1.-bn(p.z-(${f(q)}),.035,w.z);`).join('')}
 vec3 gl=vec3(.018,.022,.026)+.03*smoothstep(1.4,.8,p.y);float seat=smoothstep(.02,-.02,abs(p.z+.25)-.12)*smoothstep(1.28,1.2,p.y)*.0;
 col=mix(col,vec3(.012),seal);col=mix(col,gl,g);rgh=mix(rgh,.04,g);
}
else if(id==2){col=vec3(.022)*(1.+.4*step(.5,fract(p.x*30.))*step(.93,wd));rgh=.85;if(wd<.66){col=vec3(.45);rgh=.35;}}
else if(id==3){float a=atan(p.y-${f(sp.wheelRadius)},abs(p.z)-${f(sp.wheelZ)});float sp5=smoothstep(.42,.5,abs(fract(a*.7958)-.5)*2.*(.6+.6*wd));col=mix(vec3(.05),vec3(.52,.53,.55),max(max(sp5,smoothstep(.56,.6,wd)),smoothstep(.22,.18,wd)));rgh=.35;}
else if(id==4){col=vec3(.02);rgh=.8;}
else if(id==5){col=n.z<-.6?vec3(.1):paint;}
else{
 float sides=step(.6,abs(n.x));
 ${sp.doors.map(d => `col*=1.-.75*sides*bn(p.z-(${f(d)}),.006,w.z)*step(${f(sill + .1)},p.y);`).join('')}
 ${sp.handles.map(h => `col=mix(col,mix(col*.55,vec3(.6),.25),sides*cv(max(abs(p.z-(${f(h)}))-.085,abs(p.y-${f(sp.shoulder[3][1] * .985)})-.016),we));`).join('')}
 col=mix(col,vec3(.035),cv(p.y-${f(sill + (sp.cladding ? .12 : .05))},w.y));if(p.y<${f(sill + .12)}&&col.r<.06)rgh=.7;
 col*=mix(1.,.35,smoothstep(${f(L.archR + .06)},${f(L.archR)},wd*${f(sp.wheelRadius)})*sides);
 float fz=step(${f(sp.zFront - .42)},p.z),rz=step(p.z,${f(sp.zRear + .3)});
 if(fz>.5){
  col*=1.-.7*bn(p.y-${f(F.hood)},.005,w.y)*(1.-sides);float gd=max(ax-${f(gx)},max(${f(gy0)}-p.y,p.y-${f(gy1)}));float gg=cv(gd,we);col=mix(col,vec3(.5),cv(gd-.014,we)*.8);col=mix(col,vec3(.02)+.10*step(.5,fract(p.y*28.))*smoothstep(.02,.006,w.y),gg);
  ${F.intake ? `col=mix(col,vec3(.018),cv(max(ax-${f(F.intake.outline[2][0])},max(${f(F.intake.outline[0][1])}-p.y,p.y-${f(F.intake.outline[2][1])})),we));` : ''}
  float t=clamp((ax-${f(fl.inner[0])})/${f(fl.outer[0] - fl.inner[0])},0.,1.);float ld=max(${f(fl.inner[0])}-ax,max(mix(${f(fl.inner[1])},${f(fl.outer[1])},t)-p.y,p.y-mix(${f(fl.inner[2])},${f(fl.outer[2])},t)));float lm=cv(ld,we);
  float bulb=smoothstep(.055,.03,length(vec2(ax-${f(fl.inner[0] + (fl.projectors?.[0] ?? .3) * .5)},p.y-${f((fl.inner[1] + fl.inner[2]) / 2)})));col=mix(col,mix(vec3(.30,.32,.34),vec3(.95),bulb),lm);rgh=mix(rgh,.08,lm);${live ? 'em+=lm*(uNight*3.5+.25)*vec3(1.,.93,.78)*(.25+bulb);' : ''}
  float pl=cv(max(ax-.26,abs(p.y-${f(sp.plates[0])})-.055),we);col=mix(col,vec3(.82),pl);col=mix(col,vec3(.03,.1,.45),pl*step(.225,ax));col=mix(col,vec3(.04),pl*step(abs(p.y-${f(sp.plates[0])}),.03)*step(ax,.19)*step(.4,fract(p.x*17.))*smoothstep(.02,.005,w.x));
 }
 if(rz>.5){
  float t=clamp((ax-${f(rl.inner[0])})/${f(rl.outer[0] - rl.inner[0])},0.,1.);float ld=max(${f(rl.inner[0])}-ax,max(mix(${f(rl.inner[1])},${f(rl.outer[1])},t)-p.y,p.y-mix(${f(rl.inner[2])},${f(rl.outer[2])},t)));float lm=cv(ld,we);
  col=mix(col,vec3(.42,.012,.012)*(.7+.5*step(.5,fract(p.y*36.))),lm);rgh=mix(rgh,.1,lm);${live ? 'em+=lm*(uNight*1.3+.06)*vec3(1.,.05,.03);' : ''}
  col*=1.-.7*(1.-sides)*bn(max(ax-${f(Rr.lid[0])},${f(Rr.lid[1])}-p.y),.005,we);col=mix(col,vec3(.025),cv(p.y-${f(sill + .16)},w.y));
  float pl=cv(max(ax-.26,abs(p.y-${f(sp.plates[1])})-.055),we);col=mix(col,vec3(.82),pl);col=mix(col,vec3(.03,.1,.45),pl*step(.225,ax));col=mix(col,vec3(.04),pl*step(abs(p.y-${f(sp.plates[1])}),.03)*step(ax,.19)*step(.4,fract(p.x*17.))*smoothstep(.02,.005,w.x));
 }
}
col*=.72+.28*smoothstep(.15,.7,p.y);col=mix(col,vec3(.86,.89,.94),uSnow*smoothstep(.6,.9,n.y)*(id==1&&col.r<.05?.35:.92));rgh=mix(rgh,rgh*.5,uWet);diffuseColor.rgb=col;`);
  };
  return m;
}
// ---------------------------------------------------------------- personnages
const J = BIND[0], v3 = v => `vec3(${f(v.x)},${f(v.y)},${f(v.z)})`;
const SKIN_GLSL = `
vec3 rX(vec3 p,vec3 j,float a){p-=j;float c=cos(a),s=sin(a);return vec3(p.x,c*p.y-s*p.z,s*p.y+c*p.z)+j;}
vec3 leg(vec3 p,float sd,int b,float ph){vec3 H=vec3(sd*.09,.92,0.),K=vec3(sd*.09,.5,0.),A=vec3(sd*.09,.08,0.);if(ph<-50.){if(b>=1)p=rX(p,K,1.42);return rX(p,H,-1.45);}float th=-sin(ph)*.5+.03,kn=.12+.95*pow(max(0.,cos(ph)),1.6)*1.0;kn*=1.;if(b>=2)p=rX(p,A,-(th+kn)*.75+.25*max(0.,-sin(ph)));if(b>=1)p=rX(p,K,kn);return rX(p,H,th-.12);}
vec3 bone(vec3 p,float b,float ph){int i=int(b+.5);if(i<=2){float t=i==0||ph<-50.?0.:sin(ph)*.06;p.xz=mat2(cos(t),-sin(t),sin(t),cos(t))*p.xz;return p;}
 if(i<=6){bool l=i<=4;float sd=l?1.:-1.;vec3 S=vec3(sd*.185,1.43,-.015),E=vec3(sd*.227,1.133,-.015);if(ph<-50.){if(i==4||i==6)p=rX(p,E,-1.15);return rX(p,S,-.42);}float a=(l?1.:-1.)*sin(ph)*.42;if(i==4||i==6)p=rX(p,E,-.32-.18*max(0.,-a));return rX(p,S,a+.05);}
 bool l=i<=10;int k=l?i-7:i-11;return leg(p,l?1.:-1.,k,l?ph:ph+3.14159);}`;
const LOOK_GLSL = `
int id=int(vPid+.5);vec3 q=vQ;float fy=max(fwidth(q.y),.0005);vec3 col=vTop;rgh=.88;float kind=fract(vSeed*7.);
if(id==0){float hem=.99;float front=smoothstep(.03,.07,q.z);
 if(kind<.45){float op=(q.y-1.24)*.36;float sh=smoothstep(.004,-.004,abs(q.x)-op)*step(1.24,q.y)*front;col=mix(col,vec3(.72,.70,.66)*(.6+.4*fract(vSeed*13.)),sh);col*=1.-.35*smoothstep(.012,.004,abs(abs(q.x)-op-.01))*step(1.24,q.y)*front;col*=1.-.4*smoothstep(.005,.002,abs(q.x))*step(q.y,1.24)*front;}
 else if(kind<.75){col*=1.-.45*smoothstep(.006,.002,abs(q.x))*front;col*=1.-.18*smoothstep(1.45,1.47,q.y);}
 else col*=.93+.07*sin(q.y*400.)*smoothstep(.004,.001,fy);
 col=mix(col,vSk,smoothstep(1.492-.02*front,1.496-.02*front,q.y));col=mix(col,vLeg,smoothstep(hem,hem-.008,q.y));col*=1.-.35*smoothstep(.03,.0,abs(q.y-hem));}
else if(id==1){col=vLeg*(.9+.1*sin(q.y*30.+q.x*40.));col*=1.-.15*smoothstep(.004,.001,abs(abs(q.x)-.155));}
else if(id==2){col=q.y<.022?vec3(.55,.54,.5):mix(vec3(.03),vec3(.6),step(.62,fract(vSeed*23.)));rgh=.55;}
else if(id==3){col*=.95;if(kind>.93)col=mix(col,vSk,smoothstep(.36,.37,vAl));}
else if(id==4){col=vSk;rgh=.6;}
else if(id==5){col=vSk;rgh=.55;float fr=smoothstep(.03,.055,q.z);vec2 e=vec2(abs(q.x)-.031,q.y-1.628);float eR=length(e/vec2(.0125,.0062));float eo=smoothstep(1.,.8,eR)*fr;col=mix(col,vec3(.62,.58,.54),eo);col=mix(col,vec3(.035,.025,.02),smoothstep(.0062,.0045,length(e))*eo);col*=1.-.5*smoothstep(1.7,1.1,eR)*(1.-eo)*step(0.,e.y)*fr;
 col=mix(col,vHair*.7,smoothstep(.0042,.002,abs(q.y-1.6465+pow(abs(abs(q.x)-.032)*7.,2.)*.06))*smoothstep(.022,.016,abs(abs(q.x)-.033))*fr*.85);col=mix(col,col*vec3(.86,.5,.47),smoothstep(.0062,.004,abs(q.y-1.566))*smoothstep(.024,.018,abs(q.x))*fr*.8);col*=1.+.10*smoothstep(.03,.0,length(vec2(abs(q.x)-.045,q.y-1.592)))*fr*vec3(1.,-.2,-.3);}
else{col=vHair*(.8+.35*sin(q.x*300.+q.y*60.)*smoothstep(.004,.001,fy));rgh=.6;}
float cr=0.;if(id<=1||id==3){float a=sin(q.y*62.+sin(q.x*38.+vSeed*20.)*2.2)*sin(q.y*23.+q.z*30.);cr=a*.055*smoothstep(.006,.002,fy);}col*=1.+cr;diffuseColor.rgb=col;`;
export function personMaterial(posed) {
  const m = new THREE.MeshStandardMaterial({ envMapIntensity: .35 });
  m.userData.uB = { value: Array.from({ length: 15 }, () => new THREE.Matrix4()) }; m.userData.look = { uTop: { value: new THREE.Color(0x1c3352) }, uLeg: { value: new THREE.Color(0x2c3440) }, uSkn: { value: new THREE.Color(0xc68c68) }, uHair: { value: new THREE.Color(0x2a1a10) } };
  m.customProgramCacheKey = () => 'pers' + posed;
  const vert = s => {
    s.vertexShader = s.vertexShader.replace('#include <common>', `#include <common>
attribute vec4 skin;attribute vec3 extra,femaleDelta,hairDelta;varying vec3 vQ,vTop,vLeg,vSk,vHair;varying float vPid,vSeed,vAl;${posed ? 'uniform mat4 uB[15];uniform vec3 uTop,uLeg,uSkn,uHair;vec3 bone(vec3 p,float b,float ph){return (uB[int(b+.5)]*vec4(p,1.)).xyz;}' : 'attribute vec3 aTop,aLeg,aHair;attribute vec4 aSk;' + SKIN_GLSL}`)
      .replace('#include <beginnormal_vertex>', `${posed ? 'vec3 bp=position;float ph=0.;vSeed=.03;vTop=uTop;vLeg=uLeg;vSk=uSkn;vHair=uHair;' : 'float ph=aSk.w,sd=fract(instanceMatrix[3].x*0.+aLeg.r*37.+aTop.g*91.);float fem=step(.5,fract(sd*3.));vSeed=sd;vec3 bp=position+femaleDelta*fem+hairDelta*fem;vTop=aTop;vLeg=aLeg;vSk=aSk.rgb;vHair=aHair;'}
vec3 bn=bp+normal*.01;vec3 b0=mix(bone(bp,skin.x,ph),bone(bp,skin.y,ph),skin.z),b1=mix(bone(bn,skin.x,ph),bone(bn,skin.y,ph),skin.z);vec3 objectNormal=normalize(b1-b0);`)
      .replace('#include <begin_vertex>', `vec3 transformed=b0;${posed ? '' : 'transformed.y-=.018*(1.-cos(2.*ph))*.5+.01;if(ph<-50.)transformed.y-=.40;'}transformed.xz*=-1.;vQ=bp;vPid=skin.w;vAl=extra.z;`).replace('#include <defaultnormal_vertex>', 'objectNormal.xz*=-1.;\n#include <defaultnormal_vertex>');
  };
  m.onBeforeCompile = s => { Object.assign(s.uniforms, U, { uB: m.userData.uB }, m.userData.look); vert(s); s.fragmentShader = s.fragmentShader.replace('#include <common>', '#include <common>\nvarying vec3 vQ,vTop,vLeg,vSk,vHair;varying float vPid,vSeed,vAl;float rgh=.8;uniform float uNight;uniform vec3 uLO;uniform sampler2D uLG;').replace('#include <emissivemap_fragment>', `{vec3 W_=cameraPosition-(vec4(vViewPosition,0.)*viewMatrix).xyz;vec2 l_=texture2D(uLG,(W_.xz-uLO.xy)*uLO.z).rg;totalEmissiveRadiance+=diffuseColor.rgb*vec3(1.,.66,.34)*uNight*1.7*l_.r*exp(-max(0.,W_.y-l_.g-4.)*.22);}`).replace('#include <map_fragment>', LOOK_GLSL).replace('#include <roughnessmap_fragment>', 'float roughnessFactor=rgh;'); };
  m.userData.depth = new THREE.MeshDepthMaterial(); m.userData.depth.customProgramCacheKey = () => 'persd' + posed; m.userData.depth.onBeforeCompile = s => { Object.assign(s.uniforms, { uB: m.userData.uB }, m.userData.look); s.vertexShader = s.vertexShader.replace('#include <common>', '#include <common>\nattribute vec4 skin;attribute vec3 femaleDelta,hairDelta;' + (posed ? 'uniform mat4 uB[15];vec3 bone(vec3 p,float b,float ph){return (uB[int(b+.5)]*vec4(p,1.)).xyz;}' : 'attribute vec4 aSk;' + SKIN_GLSL)).replace('#include <begin_vertex>', `float ph=${posed ? '0.' : 'aSk.w'};vec3 transformed=mix(bone(position,skin.x,ph),bone(position,skin.y,ph),skin.z);${posed ? '' : 'if(ph<-50.)transformed.y-=.40;'}transformed.xz*=-1.;`); };
  return m;
}
export const personGeo = d => buildPersonGeometry(d).clone();
// personnage du joueur : squelette calculé ici (repère du corps : avant = +z)
export class Hero {
  constructor(helmet) {
    const m = personMaterial(true); this.mat = m; this.uB = m.userData.uB.value; this.g = new THREE.Group(); const me = new THREE.Mesh(personGeo(1), m); me.customDepthMaterial = m.userData.depth; me.castShadow = me.receiveShadow = true; me.frustumCulled = false; this.g.add(me); this.root = new THREE.Vector3(); this.a = {};
    this.head = new THREE.Group(); this.head.matrixAutoUpdate = false; const flip = new THREE.Group(); flip.rotation.y = Math.PI; flip.add(this.head); this.g.add(flip);
    if (helmet) { const g = new THREE.SphereGeometry(.118, 28, 14, 0, 6.2832, 0, 1.62).scale(.9, 1.02, 1.22).translate(0, 1.672, -.008), h = new THREE.Mesh(g, new THREE.MeshStandardMaterial({ color: 0xe9e4d6, roughness: .35, side: THREE.DoubleSide })); h.castShadow = true; this.head.add(h); for (const x of [-.045, 0, .045]) { const s = new THREE.Mesh(new THREE.CapsuleGeometry(.006, .12, 3, 6).rotateX(Math.PI / 2).translate(x, 1.784 - Math.abs(x) * .28, -.01), new THREE.MeshStandardMaterial({ color: 0x23262a })); this.head.add(s); } }
  }
  // angles autour de x ; b : os, p : parent
  set(o) {
    const M = this.uB, T = new THREE.Matrix4(), R = new THREE.Matrix4(), put = (b, p, rx, rz = 0, ry = 0) => { const j = J[b]; R.makeRotationFromEuler(new THREE.Euler(rx, ry, rz)); M[b].makeTranslation(j.x, j.y, j.z).multiply(R).multiply(T.makeTranslation(-j.x, -j.y, -j.z)); if (p >= 0) M[b].premultiply(M[p]); else M[b].premultiply(T.makeTranslation(this.root.x, this.root.y, this.root.z)); };
    put(0, -1, o.pelvis || 0); put(1, 0, o.chest || 0, 0, o.twist || 0); put(2, 1, o.head || 0); [[3, 4, 'L', 1], [5, 6, 'R', -1]].forEach(([u, w, k, s]) => { put(u, 1, o['ua' + k] || 0, s * (o.ab || 0)); put(w, u, o['fa' + k] || 0, s * (o.fb || 0)); }); [[7, 'L'], [11, 'R']].forEach(([b, k]) => { put(b, 0, o['th' + k] || 0); put(b + 1, b, o['kn' + k] || 0); put(b + 2, b + 1, o['an' + k] || 0); put(b + 3, b + 2, 0); });
    this.head.matrix.copy(M[2]); this.head.matrixWorldNeedsUpdate = true;
  }
  // angles d'une chaîne à deux os dans le plan yz vers la cible (dy, dz) ; plie vers l'avant (k=1) ou l'arrière
  static ik(dy, dz, a, b, k) { const d = Math.min(a + b - .002, Math.max(.1, Math.hypot(dy, dz))), A = Math.acos((a * a + d * d - b * b) / (2 * a * d)), B = Math.PI - Math.acos((a * a + b * b - d * d) / (2 * a * b)), base = -Math.atan2(dz, -dy); return [base - k * A, k * B]; }
}
// ---------------------------------------------------------------- arbres
export class Forest {
  constructor(scene) {
    const { texture, tileMeters } = createLeafAtlas(); this.mat = treeMaterial(texture); this.dep = new THREE.MeshDepthMaterial({ side: THREE.DoubleSide }); this.dep.onBeforeCompile = s => { Object.assign(s.uniforms, { uAt: { value: texture } }); s.vertexShader = s.vertexShader.replace('#include <common>', '#include <common>\nattribute vec4 aTree;varying float vF;varying vec2 vU;').replace('#include <begin_vertex>', '#include <begin_vertex>\nvF=aTree.x;vU=uv;'); s.fragmentShader = s.fragmentShader.replace('#include <common>', '#include <common>\nvarying float vF;varying vec2 vU;uniform sampler2D uAt;').replace('#include <map_fragment>', 'if(vF>.5&&texture2D(uAt,vU).a<.5)discard;'); };
    this.kinds = []; for (const s of [0, 1, 2]) for (const v of [0, 1]) { const g = buildTreeGeometries(s, v, tileMeters), H = g[0].boundingBox.max.y, W = (g[0].boundingBox.max.x - g[0].boundingBox.min.x + g[0].boundingBox.max.z - g[0].boundingBox.min.z) / 2; this.kinds.push({ H, W, m: g.map((q, l) => { const n = [700, 2600, 5200][l], me = new THREE.InstancedMesh(q, this.mat, n); me.instanceColor = new THREE.InstancedBufferAttribute(new Float32Array(n * 3), 3); me.customDepthMaterial = this.dep; me.castShadow = l < 2; me.receiveShadow = l < 2; me.frustumCulled = false; me.count = 0; me.cap = n; scene.add(me); return me; }) }); }
    this.list = new Map(); this.x = 1e9; this.z = 0; this.dirty = true;
  }
  add(k, l) { this.list.set(k, l); this.dirty = true; } drop(k) { this.list.delete(k); this.dirty = true; }
  update(x, z, lq) {
    if (!this.dirty && Math.hypot(x - this.x, z - this.z) < 9) return; this.x = x; this.z = z; this.dirty = false; const [n0, n1] = [[14, 70], [36, 150], [62, 230], [105, 380]][lq]; for (const k of this.kinds) for (const m of k.m) m.count = 0;
    for (const l of this.list.values()) for (const t of l) { const d = Math.hypot(t.x - x, t.z - z), K = this.kinds[t.k]; let q = d < n0 ? 0 : d < n1 ? 1 : 2; while (q < 2 && K.m[q].count >= K.m[q].cap) q++; const m = K.m[q]; if (m.count >= m.cap) continue; m.instanceMatrix.array.set(t.m, m.count * 16); m.instanceColor.array.set(t.c, m.count * 3); m.count++; }
    for (const k of this.kinds) for (const m of k.m) { m.instanceMatrix.needsUpdate = m.instanceColor.needsUpdate = true; m.visible = m.count > 0; }
  }
}
function treeMaterial(at) {
  const m = new THREE.MeshStandardMaterial({ side: THREE.DoubleSide, envMapIntensity: .3, alphaToCoverage: true });
  m.onBeforeCompile = s => {
    Object.assign(s.uniforms, U, { uAt: { value: at } });
    s.vertexShader = s.vertexShader.replace('#include <common>', '#include <common>\nattribute vec4 aTree;varying vec4 vT;varying vec2 vU;varying vec3 vC;varying float vR;uniform float uTime;').replace('#include <begin_vertex>', `#include <begin_vertex>
vT=aTree;vU=uv;vC=instanceColor;vR=fract(sin(instanceMatrix[3].x*12.9+instanceMatrix[3].z*78.2)*43758.5);float ph=vR*6.283,g=sin(uTime*.5-(instanceMatrix[3].x*.8+instanceMatrix[3].z*.6)*.045)*.5+.5;g=g*g*.7+.3;float hh=position.y/11.;transformed.x+=hh*hh*g*.16*(.55+.45*sin(uTime*.85+ph));transformed.y+=sin(uTime*2.1+position.x*.9+position.z*.7+ph)*.05*aTree.z*g;transformed+=normal*sin(uTime*7.+aTree.w*37.+position.y*2.)*.025*aTree.x*aTree.z;`).replace('#include <color_vertex>', '');
    s.fragmentShader = s.fragmentShader.replace('#include <common>', '#include <common>\nvarying vec4 vT;varying vec2 vU;varying vec3 vC;varying float vR;uniform sampler2D uAt;uniform float uAA;uniform vec3 uSunD,uLO;uniform sampler2D uLG;uniform float uNight,uSnow;float h2(vec2 p){p=fract(p*vec2(.1031,.1030));p+=dot(p,p.yx+33.33);return fract((p.x+p.y)*p.x*7.13+p.y*3.7);}float nz(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h2(i),h2(i+vec2(1,0)),f.x),mix(h2(i+vec2(0,1)),h2(i+vec2(1,1)),f.x),f.y);}')
      .replace('#include <color_fragment>', '').replace('#include <map_fragment>', `vec4 lf=texture2D(uAt,vU);bool leaf=vT.x>.5;if(leaf){if(uSnow>.5&&fract(vT.w*17.31)<.5)discard;float a=(lf.a-.5)/max(fwidth(lf.a),.02)+.5;if(a<mix(.5,.05,uAA))discard;diffuseColor.a=clamp(a,0.,1.);
vec3 b=mix(vC,vec3(.27,.155,.06),uSnow*.85)*lf.r*1.45;b=mix(b,vec3(dot(b,vec3(.35,.6,.05))),.22);b=mix(b,b*vec3(1.25,1.08,.5),smoothstep(.62,1.,lf.g)*.55);b=mix(b,b*vec3(.8,.92,1.05),smoothstep(.38,0.,lf.g)*.45);diffuseColor.rgb=mix(b,vec3(.068,.044,.026),lf.b)*(.4+.6*vT.y);}
else{if(!gl_FrontFacing)discard;diffuseColor.a=1.;float n2=nz(vU*vec2(3.2,1.9)*2.+vR*31.);vec3 b=mix(vec3(.13,.115,.08),vec3(.33,.30,.21),smoothstep(.5,.62,n2));b=mix(b,vec3(.07,.05,.032),smoothstep(.34,.24,n2));diffuseColor.rgb=b*(.55+.45*vT.y)*(.85+.3*nz(vU*30.));}`)
      .replace('#include <normal_fragment_begin>', 'vec3 normal=normalize(vNormal);vec3 nonPerturbedNormal=normal;{vec3 N_=normalize((vec4(normal,0.)*viewMatrix).xyz);diffuseColor.rgb=mix(diffuseColor.rgb,vec3(.86,.89,.94),uSnow*smoothstep(.45,.85,N_.y)*(leaf?.8:.6)*smoothstep(.2,.7,vR*.3+vT.y));}')
      .replace('#include <emissivemap_fragment>', 'if(leaf){vec3 L=normalize((viewMatrix*vec4(uSunD,0.)).xyz);float bk=pow(max(0.,dot(normalize(vViewPosition),-L)),3.)*.9+.18;totalEmissiveRadiance+=mix(vC,vec3(.27,.155,.06),uSnow*.85)*vec3(1.05,1.1,.5)*lf.r*vT.y*bk*.38*(1.-uNight)*(1.-lf.b);}{vec3 W_=cameraPosition-(vec4(vViewPosition,0.)*viewMatrix).xyz;vec2 l_=texture2D(uLG,(W_.xz-uLO.xy)*uLO.z).rg;totalEmissiveRadiance+=diffuseColor.rgb*vec3(1.,.66,.34)*uNight*1.3*l_.r*exp(-max(0.,W_.y-l_.g-4.)*.22);}');
  };
  return m;
}
