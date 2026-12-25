// Rendu final : occlusion ambiante, halo lumineux, étalonnage. Une seule passe de scène, le reste à basse résolution.
import * as THREE from 'three';
const Q = 'varying vec2 v;void main(){v=uv;gl_Position=vec4(position.xy,0.,1.);}';
export class Post {
  constructor(R) {
    this.R = R; const hf = { type: THREE.HalfFloatType, depthBuffer: false }; this.s = new THREE.WebGLRenderTarget(4, 4, { type: THREE.HalfFloatType, samples: 4, depthTexture: new THREE.DepthTexture(4, 4, THREE.UnsignedIntType) }); this.a = new THREE.WebGLRenderTarget(4, 4, { depthBuffer: false }); this.b = new THREE.WebGLRenderTarget(4, 4, { depthBuffer: false }); this.g = [0, 1, 2, 3].map(() => new THREE.WebGLRenderTarget(4, 4, hf));
    this.cam = new THREE.OrthographicCamera(-1, 1, 1, -1, 0, 1); this.q = new THREE.Mesh(new THREE.PlaneGeometry(2, 2)); this.sc = new THREE.Scene(); this.sc.add(this.q); this.q.frustumCulled = false; this.ao = true;
    const M = (u, f) => new THREE.ShaderMaterial({ uniforms: Object.fromEntries(Object.entries(u).map(([k, x]) => [k, { value: x }])), vertexShader: Q, fragmentShader: 'varying vec2 v;' + f, depthTest: false, depthWrite: false, toneMapped: false });
    this.mA = M({ d: this.s.depthTexture, P: new THREE.Matrix4(), I: new THREE.Matrix4(), r: new THREE.Vector2() }, `uniform highp sampler2D d;uniform mat4 P,I;uniform vec2 r;
vec3 pos(vec2 u){float z=texture2D(d,u).r;vec4 p=I*vec4(vec3(u,z)*2.-1.,1.);return p.xyz/p.w;}
void main(){float z=texture2D(d,v).r;if(z>.99999){gl_FragColor=vec4(1.);return;}vec3 p=pos(v);if(-p.z>420.){gl_FragColor=vec4(1.);return;}
vec3 dx=pos(v+vec2(r.x,0.))-p,ex=p-pos(v-vec2(r.x,0.)),dy=pos(v+vec2(0.,r.y))-p,ey=p-pos(v-vec2(0.,r.y));dx=abs(dx.z)<abs(ex.z)?dx:ex;dy=abs(dy.z)<abs(ey.z)?dy:ey;vec3 n=normalize(cross(dx,dy));
float R=clamp(-p.z*.05,.55,3.2),a=fract(52.98*fract(dot(floor(v/r),vec2(.0671,.00583))))*6.283,o=0.;float px=P[1][1]*R/-p.z*.5;
for(int i=0;i<NS;i++){float t=(float(i)+.5)/float(NS);float an=a+float(i)*2.39996;vec2 u=v+vec2(cos(an)*r.y/r.x*-0.+cos(an)*r.x/r.y,sin(an))*sqrt(t)*px;vec3 s=pos(u)-p;float l=length(s);o+=max(0.,dot(n,s)/max(l,.001)-.08)*smoothstep(R*1.6,R*.4,l);}
o=1.-o/float(NS)*1.9;gl_FragColor=vec4(vec3(clamp(mix(o,1.,smoothstep(260.,420.,-p.z)),0.,1.)),1.);}`);
    this.mA.defines = { NS: 14 }; this.bloom = true;
    this.mB = M({ t: null, d: this.s.depthTexture, k: new THREE.Vector2(), nf: new THREE.Vector2(.15, 14000) }, 'uniform sampler2D t;uniform highp sampler2D d;uniform vec2 k,nf;float L(vec2 u){float z=texture2D(d,u).r*2.-1.;return 2.*nf.x*nf.y/(nf.y+nf.x-z*(nf.y-nf.x));}void main(){float c=L(v),s=0.,w=0.;for(int i=-3;i<=3;i++){vec2 u=v+k*float(i);float q=exp(-abs(L(u)-c)/(c*.02+.05))*exp(-float(i*i)*.12);s+=texture2D(t,u).r*q;w+=q;}gl_FragColor=vec4(vec3(s/w),1.);}');
    this.mD = M({ t: null, r: new THREE.Vector2(), th: 0 }, 'uniform sampler2D t;uniform vec2 r;uniform float th;void main(){vec3 s=vec3(0.);for(int x=-1;x<=1;x+=2)for(int y=-1;y<=1;y+=2)s+=min(texture2D(t,v+vec2(x,y)*r).rgb,vec3(12.));s*=.25;if(th>0.){float l=max(s.r,max(s.g,s.b));s*=smoothstep(th,th*2.2,l);}gl_FragColor=vec4(s,1.);}');
    this.ry = new THREE.WebGLRenderTarget(4, 4, hf);
    this.mR = M({ d: this.s.depthTexture, t: this.s.texture, sp: new THREE.Vector3() }, `uniform highp sampler2D d;uniform sampler2D t;uniform vec3 sp;void main(){vec2 D=(sp.xy-v)*.9/40.;vec2 u=v+D*fract(52.98*fract(dot(gl_FragCoord.xy,vec2(.0671,.00583))));float w=1.;vec3 s=vec3(0.);for(int i=0;i<40;i++){if(u.x>0.&&u.y>0.&&u.x<1.&&u.y<1.&&texture2D(d,u).r>.99999){float g=exp(-pow(distance(u,sp.xy)*2.6,2.)*2.);s+=min(texture2D(t,u).rgb,vec3(3.))*w*g;}w*=.965;u+=D;}gl_FragColor=vec4(s/40.*sp.z,1.);}`);
    this.mF = M({ t: this.s.texture, o: this.b.texture, g0: null, g1: null, g2: null, ex: 1, nt: 0, bl: 1, d: this.s.depthTexture, P: new THREE.Matrix4(), I: new THREE.Matrix4(), W: new THREE.Matrix4(), rays: this.ry.texture, ry: 0, hz: new THREE.Color(), sd: new THREE.Vector3(), hk: 0, wt: 0, sk: new THREE.Color(), tm: 0 }, `uniform sampler2D t,o,g0,g1,g2;uniform float ex,nt,bl,ry,hk,wt,tm;uniform highp sampler2D d;uniform sampler2D rays;uniform mat4 P,I,W;uniform vec3 hz,sd,sk;vec3 vp(vec2 u){vec4 p=I*vec4(vec3(u,texture2D(d,u).r)*2.-1.,1.);return p.xyz/p.w;}
float hs(vec2 p){p=fract(p*vec2(.1031,.1030));p+=dot(p,p.yx+33.33);return fract((p.x+p.y)*p.x*7.13+p.y*3.7);}float nz(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(hs(i),hs(i+vec2(1,0)),f.x),mix(hs(i+vec2(0,1)),hs(i+vec2(1,1)),f.x),f.y);}
vec3 agx(vec3 c){const mat3 A=mat3(.856627153315983,.137318972929847,.11189821299995,.0951212405381588,.761241990602591,.0767994186031903,.0482516061458583,.101439036467562,.811302368396859);c=A*max(c,1e-6);c=clamp((log2(c)+10.4)/(10.4+4.2),0.,1.);vec3 x=c*c,y=x*x;c=15.5*y*x-40.14*y*c+31.96*y-6.868*x*c+.4298*x+.1191*c-.00232;
c=pow(max(vec3(0.),c),vec3(1.24));float l=dot(c,vec3(.2126,.7152,.0722));c=l+(c-l)*1.26;const mat3 B=mat3(1.1271005818144368,-.1413297634984383,-.14132976349843826,-.11060664309660323,1.157823702216272,-.11060664309660294,-.016493938717834573,-.016493938717834257,1.2519364065950405);return pow(max(vec3(0.),B*c),vec3(2.2));}
void main(){vec4 T=texture2D(t,v);vec3 c=T.rgb;float a=texture2D(o,v).r;float z0=texture2D(d,v).r;
if(wt>.5&&T.a<.985&&z0<.99999){vec3 p=vp(v);vec3 wp=(W*vec4(p,1.)).xyz;vec2 q=wp.xz*3.;vec3 n=normalize(vec3(nz(q+tm)-.5,34.,nz(q+9.-tm)-.5));n=normalize((vec4(n,0.)*W).xyz);vec3 e=normalize(p),r=reflect(e,n);float s=.15+.12*hs(gl_FragCoord.xy),hit=0.;vec2 u=v;vec3 q3;float st=.16;
for(int i=0;i<44;i++){s+=st;st*=1.10;q3=p+r*s;vec4 h=P*vec4(q3,1.);if(h.w<=0.)break;u=h.xy/h.w*.5+.5;if(u.x<0.||u.x>1.||u.y<0.||u.y>1.)break;float g=vp(u).z-q3.z;if(g>.02&&g<st*2.2+.12){hit=1.;break;}}
if(hit>.5){float b=s,k=s-st;for(int i=0;i<5;i++){float m=(b+k)*.5;q3=p+r*m;vec4 h=P*vec4(q3,1.);vec2 u2=h.xy/h.w*.5+.5;if(vp(u2).z-q3.z>.02){b=m;u=u2;}else k=m;}vec2 f=smoothstep(.0,.08,u)*smoothstep(1.,.92,u);hit*=f.x*f.y;}
vec3 rf=mix(sk,min(texture2D(t,u).rgb,vec3(6.)),hit);float F=.09+.85*pow(1.-max(0.,dot(-e,n)),3.);c=mix(c,rf,(1.-T.a)*clamp(F*1.25,0.,.95));}
{vec3 p=vp(v);float L=z0>.99999?6000.:length(p);vec3 w=normalize(mat3(W)*p);float g=max(0.,dot(w,sd));c+=hz*(pow(g,5.)*.55+.05)*(1.-exp(-L*hk));}
c+=texture2D(rays,v).rgb*ry;float l=dot(c,vec3(.3,.6,.1));c*=mix(vec3(1.),pow(vec3(a),vec3(1.35,1.42,1.5)),1.-smoothstep(1.2,4.,l)*.6);
vec3 g=texture2D(g0,v).rgb*.5+texture2D(g1,v).rgb*.35+texture2D(g2,v).rgb*.3;c+=g*mix(.05,.16,nt)*bl;c*=ex;c=agx(c);
c=mix(c*vec3(.985,1.,1.03),c*vec3(1.03,1.,.965),smoothstep(.02,.5,l*ex));vec2 q=v-.5;c*=1.-dot(q,q)*.32;gl_FragColor=vec4(c,1.);
#include <colorspace_fragment>
gl_FragColor.rgb+=(fract(52.98*fract(dot(gl_FragCoord.xy,vec2(.0671,.00583))))-.5)/255.;}`);
  }
  set({ ao, bloom, aa, fx }) {
    this.fx = !!fx;
    this.ao = ao > 0; if (ao && this.mA.defines.NS !== ao) { this.mA.defines.NS = ao; this.mA.needsUpdate = true; } this.bloom = !!bloom; this.mF.uniforms.bl.value = bloom ? 1 : 0;
    const n = Math.min(aa, this.R.capabilities.maxSamples); if (this.s.samples !== n) { this.s.dispose(); this.s.samples = n; }
  }
  size(w, h) { this.s.setSize(w, h); const a = w >> 1, b = h >> 1; this.a.setSize(a, b); this.b.setSize(a, b); this.g.forEach((g, i) => g.setSize(Math.max(2, w >> (i + 2)), Math.max(2, h >> (i + 2)))); this.ry.setSize(Math.max(2, w >> 1), Math.max(2, h >> 1)); this.w = w; this.h = h; }
  pass(m, t) { this.q.material = m; this.R.setRenderTarget(t); this.R.render(this.sc, this.cam); }
  render(scene, cam, night, X = {}) {
    const R = this.R, u = m => m.uniforms; if (X.mirror) X.mirror.render(R, scene, cam, X.tiles); R.setRenderTarget(this.s); R.render(scene, cam); this.info = { t: R.info.render.triangles, c: R.info.render.calls };
    if (this.ao) { u(this.mA).P.value.copy(cam.projectionMatrix); u(this.mA).I.value.copy(cam.projectionMatrixInverse); u(this.mA).r.value.set(2 / this.w, 2 / this.h); this.pass(this.mA, this.a); u(this.mB).t.value = this.a.texture; u(this.mB).k.value.set(2 / this.w, 0); this.pass(this.mB, this.b); u(this.mB).t.value = this.b.texture; u(this.mB).k.value.set(0, 2 / this.h); this.pass(this.mB, this.a); } u(this.mF).o.value = this.ao ? this.a.texture : this.white ??= (() => { const t = new THREE.DataTexture(new Uint8Array([255, 255, 255, 255]), 1, 1); t.needsUpdate = true; return t; })();
    { const f = u(this.mF); f.P.value.copy(cam.projectionMatrix); f.I.value.copy(cam.projectionMatrixInverse); f.W.value.copy(cam.matrixWorld); f.wt.value = this.fx && X.wet ? 1 : 0; f.tm.value = X.time % 100; f.hk.value = this.fx ? X.hk : 0; if (X.sky) f.sk.value.copy(X.sky); f.ry.value = 0;
      if (X.sun) { f.sd.value.copy(X.sun); f.hz.value.copy(X.sunC); const s = X.sun.clone().multiplyScalar(5000).add(cam.position).project(cam), q = cam.getWorldDirection(new THREE.Vector3()).dot(X.sun); if (this.fx && q > .15 && X.ray > .01 && Math.abs(s.x) < 1.6 && Math.abs(s.y) < 1.6) { u(this.mR).sp.value.set(s.x * .5 + .5, s.y * .5 + .5, X.ray * Math.min(1, (q - .15) * 3)); this.pass(this.mR, this.ry); f.ry.value = 1; } } }
    let p = this.s.texture; if (this.bloom) this.g.forEach((g, i) => { u(this.mD).t.value = p; const s = i ? 2 ** (i + 1) : 1; u(this.mD).r.value.set(s / this.w, s / this.h).multiplyScalar(1.1); u(this.mD).th.value = i ? 0 : 1.6 - night * .9; this.pass(this.mD, g); p = g.texture; });
    u(this.mF).g0.value = this.g[1].texture; u(this.mF).g1.value = this.g[2].texture; u(this.mF).g2.value = this.g[3].texture; u(this.mF).nt.value = night; u(this.mF).ex.value = R.toneMappingExposure; this.pass(this.mF, null);
  }
}
