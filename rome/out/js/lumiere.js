// Lumière et atmosphère : reflets dans l'eau et les flaques, lampes et phares, nuages, brume, halo lumineux, effet maquette.
// Tout part de l'image basse résolution et de sa profondeur, qui suffisent à retrouver la position de chaque pixel.
export function creeLumiere(gl, prog, vaoQ, K) {
  const { HASH, OX, OY, C3, S } = K, V = 'in vec2 a;out vec2 v;void main(){v=a;gl_Position=vec4(a*2.-1.,0.,1.);}', NL = 28;
  const ATM = 'vec3 tri(vec3 a,vec3 b,vec3 c,float k){return k<.5?mix(a,b,k*2.):mix(b,c,k*2.-1.);}';
  const comp = prog(V, `in vec2 v;out vec4 c;uniform sampler2D X;uniform highp sampler2D Z;uniform vec2 r,cam;uniform float k,t,rain,snow,ded,qual,mou,brume,hx,hz,loin;uniform int nl;uniform vec4 Lp[${NL}],Lc[${NL}],Ld[${NL}];${HASH}${ATM}
float h3_(vec2 q){vec3 p=fract(vec3(q,7.13)*vec3(.1031,.1030,.0973));p+=dot(p,p.yxz+33.33);return fract((p.x+p.y)*p.z);}float nf(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h3_(i),h3_(i+vec2(1,0)),f.x),mix(h3_(i+vec2(0,1)),h3_(i+vec2(1,1)),f.x),f.y);}
float prof(ivec2 i){return texelFetch(Z,i,0).r*2600.-1300.;}
float haut(vec2 w,float f){return (${OY}.-w.y)/${S}.*${C3}-f*.5;}
vec3 monde(vec2 w,float y){float a=(w.x-${OX}.)/${S}.,b=((${OY}.-w.y)/${S}.-y*${C3})*2.;return vec3((a+b)*.70710678,y,(a-b)*.70710678);}
// reflet : on remonte l'écran jusqu'au premier point assez haut pour se mirer ici
vec4 miroir(ivec2 p,vec2 w,float y0,float dx,float L){for(float s=2.;s<L;s+=s<24.?1.:s<90.?2.:s<180.?4.:7.){ivec2 q=p+ivec2(int(dx*min(1.,s/30.)),int(s));if(q.y>=int(r.y)||q.x<0||q.x>=int(r.x))break;float h=haut(w+vec2(float(q.x-p.x),-s),prof(q))-y0;if(h<=.25)continue;float g=2.*h*${(S * C3).toFixed(4)}-s;if(g<-1.5||g>=16.)continue;vec4 e=texelFetch(X,q,0);if(e.a<.5&&h<.6)continue;vec3 a=texelFetch(X,clamp(q+ivec2(1,1),ivec2(0),ivec2(r)-1),0).rgb,b=texelFetch(X,clamp(q-ivec2(1,-2),ivec2(0),ivec2(r)-1),0).rgb;return vec4(e.rgb*.5+(a+b)*.25,1.-smoothstep(L*.5,L*.98,s));}return vec4(0.);}
void main(){ivec2 p=ivec2(gl_FragCoord.xy);vec2 w=floor(cam)+vec2(float(p.x),r.y-1.-float(p.y))+.5;vec4 x=texelFetch(X,p,0);float f=texelFetch(Z,p,0).r>.9995?(haut(w,0.)+20.)*2.:prof(p),y=haut(w,f);vec3 col=x.rgb,P=monde(w,y);float lu=dot(col,vec3(.3,.6,.1));
if(qual>.5){
 float eau=step(x.a,.5);
 if(eau>.5){float o=sin(w.y*.33+t*2.1+sin(w.x*.03+t)*2.)+sin(w.y*.14-t*1.3+w.x*.012);vec4 m=miroir(p,w,y,o*2.2,480.);vec3 ciel=tri(vec3(.30,.66,.80),vec3(.98,.54,.50),vec3(.04,.05,.12),k);float fr=v.y*.35;ciel=mix(ciel,tri(vec3(.55,.74,.82),vec3(.42,.36,.70),vec3(.08,.10,.24),k),fr);vec3 R=mix(ciel,m.rgb*mix(vec3(.80,.92,.95),vec3(1.1),k),m.a);float force=mix(.26,.36,smoothstep(.2,.6,k))+.12*o*.25;float pr=clamp(x.a/.45,0.,1.);force*=mix(mix(.35,.75,k),1.,pr);col=mix(col,R,clamp(force*mix(.55,1.,max(m.a,smoothstep(.1,.5,k))),0.,.8)*(1.-smoothstep(.55,.8,lu)));}
 else if(mou>.05&&lu<.75){ivec2 q=p-ivec2(0,3);float y2=haut(w+vec2(0.,3.),prof(q));if(abs(y2-y)<.09){ // sol mouillé : flaques nettes, chaussée luisante
 float n=nf(P.xz*.42)*.65+nf(P.xz*1.7)*.35,fl=smoothstep(.50,.60,n);float gr=h2(floor(w*.5));float o=(gr-.5)*mix(10.,3.4,fl)+(h2(floor(w*.5)+floor(t*9.))-.5)*1.6*rain;vec4 m=miroir(p,w,y,o,mix(210.,400.,fl));vec3 ciel=tri(vec3(.55,.62,.68),vec3(.62,.44,.44),vec3(.06,.05,.12),k);vec3 R=mix(ciel,m.rgb*mix(1.,1.25,k),m.a);float fo=mix(mix(.10,.24,k)*(.6+.8*gr),.44,fl)*mou*mix(.45,1.,max(m.a,1.-k))*(1.-.55*ded);col=mix(col*mix(1.,.90,fl*mou),R,fo*(1.-smoothstep(.4,.75,lu)));}}
 // ombres des nuages
 if(k<.8&&eau<.5&&ded<.5){float n=ns(P.xz*.011+vec2(t*.016,t*.007)+y*.004)*.65+ns(P.xz*.031+vec2(t*.026,0.))*.35;float o=smoothstep(.50,.66,n)*(1.-rain)*(1.-snow*.7)*(1.-smoothstep(.55,.8,k));col*=mix(vec3(1.),mix(vec3(.70,.76,.90),vec3(.74,.66,.82),smoothstep(0.,.5,k)),o*.85);}
}
// lampes
vec3 add=vec3(0.);for(int i=0;i<nl;i++){vec3 d=Lp[i].xyz-P;float R=Lp[i].w,l2=dot(d,d);if(l2>R*R)continue;float l=sqrt(l2),at=pow(1.-l/R,2.);if(Ld[i].w>-1.){vec3 u=-d/max(l,.01);float c0=dot(normalize(u.xz+vec2(1e-4)),Ld[i].xz);at*=smoothstep(Ld[i].w,Ld[i].w+.10,c0)*smoothstep(.0,2.,l)*1.5;}add+=Lc[i].rgb*at;}
add=add/(1.+.45*max(add.r,max(add.g,add.b)));col+=(col*(1.9-1.2*smoothstep(.35,.9,lu))+.04)*add;
// rayons de soleil rasants
if(ded<.5&&qual>.5&&k<.85){float sj=smoothstep(.12,.42,k)*(1.-smoothstep(.62,.85,k)),u=dot(w,vec2(-.42,.90)),z=dot(w,vec2(.90,.42)),r_=smoothstep(.50,.82,ns(vec2(u*.011,t*.035))*.65+ns(vec2(u*.036,t*.06+9.))*.35)*smoothstep(.25,.7,ns(vec2(z*.0032+t*.01,u*.004)));col+=mix(vec3(1.,.97,.84)*.035,vec3(1.,.66,.32)*.17,sj)*r_*(1.-rain);}
// brume
if(ded<.5){float b=smoothstep(7.,-1.,y)*(.35+.65*ns(P.xz*.03+vec2(t*.05,t*.02)));float gn=ns(P.xz*.012+4.)*.7+ns(P.xz*.04)*.3;vec3 nu=mix(vec3(.05,.24,.36),vec3(.36,.09,.34),smoothstep(.35,.65,gn));float vo=smoothstep(.40,.85,ns(P.xz*.045+vec2(t*.06,-t*.04))*.6+ns(P.xz*.13+vec2(-t*.05,t*.09))*.4);vec3 hz=tri(vec3(.72,.80,.88),vec3(.98,.60,.44),nu,k);col=mix(col,hz,(b*.10+.02+.16*vo*smoothstep(.55,1.,k))*(.7+.5*rain));}
if(brume>.004){float n=ns(P.xz*.045+vec2(t*.10,-t*.05))*.6+ns(P.xz*.13+vec2(-t*.09,t*.12))*.4;float l=mix(1.,smoothstep(5.,26.,length((P.xz-vec2(hx,hz)))),loin*.82);float a=(.30+.62*smoothstep(.25,.75,n))*l*mix(1.,.62,smoothstep(6.,20.,y));a=floor(a*14.+h2(floor(w))*.9)/14.;vec3 bc=tri(vec3(.66,.69,.72),vec3(.60,.47,.44),vec3(.15,.16,.21),k)+add*.42;col=mix(col,bc,clamp(a*brume,0.,.88));}
c=vec4(col,1.);}`);
  const clair = prog(V, 'in vec2 v;out vec4 c;uniform sampler2D X;uniform float s;void main(){vec3 x=texture(X,v).rgb;float l=max(x.r,max(x.g,x.b));c=vec4(x*smoothstep(s,s+.28,l),1.);}');
  const flou = prog(V, 'in vec2 v;out vec4 c;uniform sampler2D X;uniform vec2 d;void main(){vec3 s=texture(X,v).rgb*.1964;s+=(texture(X,v+d*1.4118).rgb+texture(X,v-d*1.4118).rgb)*.2969;s+=(texture(X,v+d*3.2941).rgb+texture(X,v-d*3.2941).rgb)*.0945;s+=(texture(X,v+d*5.1765).rgb+texture(X,v-d*5.1765).rgb)*.0104;c=vec4(s,1.);}');
  const vao = vaoQ(comp), va2 = vaoQ(clair), va3 = vaoQ(flou); let W = 0, H = 0, T = [];
  const cible = (w, h, lin) => { const t = gl.createTexture(), f = gl.createFramebuffer(); gl.bindTexture(gl.TEXTURE_2D, t); gl.texStorage2D(gl.TEXTURE_2D, 1, gl.RGBA8, w, h); for (const e of [gl.TEXTURE_MIN_FILTER, gl.TEXTURE_MAG_FILTER]) gl.texParameteri(gl.TEXTURE_2D, e, lin ? gl.LINEAR : gl.NEAREST); for (const e of [gl.TEXTURE_WRAP_S, gl.TEXTURE_WRAP_T]) gl.texParameteri(gl.TEXTURE_2D, e, gl.CLAMP_TO_EDGE); gl.bindFramebuffer(gl.FRAMEBUFFER, f); gl.framebufferTexture2D(gl.FRAMEBUFFER, gl.COLOR_ATTACHMENT0, gl.TEXTURE_2D, t, 0); return { t, f, w, h }; };
  const passe = (p, v, d, tx) => { gl.useProgram(p.p); gl.bindVertexArray(v); gl.bindFramebuffer(gl.FRAMEBUFFER, d.f); gl.viewport(0, 0, d.w, d.h); gl.activeTexture(gl.TEXTURE0); gl.bindTexture(gl.TEXTURE_2D, tx); gl.uniform1i(p.u.X, 0); }, tire = () => gl.drawArrays(gl.TRIANGLE_STRIP, 0, 4);
  const lp = new Float32Array(NL * 4), lc = new Float32Array(NL * 4), ld = new Float32Array(NL * 4);
  return {
    NL, taille(w, h) { if (w === W && h === H) return; for (const c of T) { gl.deleteTexture(c.t); gl.deleteFramebuffer(c.f); } W = w; H = h; const a = w >> 1, b = h >> 1, d = w >> 2, e = h >> 2; T = [cible(w, h, true), cible(a, b, true), cible(a, b, true), cible(d, e, true), cible(d, e, true), cible(a, b, true), cible(a, b, true)]; },
    // lampes : [x, y, z, rayon, r, g, b, dx, dz, cos] ; renvoie les textures à composer
    calcule(X, Z, e, L) {
      const n = Math.min(NL, L.length); for (let i = 0; i < n; i++) { const l = L[i]; lp.set([l[0], l[1], l[2], l[3]], i * 4); lc.set([l[4], l[5], l[6], 0], i * 4); ld.set([l[7] || 0, 0, l[8] || 0, l[9] ?? -2], i * 4); }
      gl.disable(gl.DEPTH_TEST); gl.disable(gl.BLEND); passe(comp, vao, T[0], X); gl.activeTexture(gl.TEXTURE1); gl.bindTexture(gl.TEXTURE_2D, Z); const u = comp.u; gl.uniform1i(u.Z, 1); gl.uniform2f(u.r, W, H); gl.uniform2f(u.cam, e.cx, e.cy); for (const q of ['k', 't', 'rain', 'snow', 'ded', 'qual', 'mou', 'brume', 'hx', 'hz', 'loin']) gl.uniform1f(u[q], e[q]); gl.uniform1i(u.nl, n); if (n) { gl.uniform4fv(u['Lp[0]'], lp); gl.uniform4fv(u['Lc[0]'], lc); gl.uniform4fv(u['Ld[0]'], ld); } tire();
      if (e.qual > .5) { passe(clair, va2, T[1], T[0].t); gl.uniform1f(clair.u.s, e.seuil); tire(); const g = (a, b, s) => { passe(flou, va3, T[b], T[a].t); gl.uniform2f(flou.u.d, s / T[a].w, 0); tire(); passe(flou, va3, T[a], T[b].t); gl.uniform2f(flou.u.d, 0, s / T[a].h); tire(); }; g(1, 2, 1); passe(flou, va3, T[3], T[1].t); gl.uniform2f(flou.u.d, 1 / T[1].w, 0); tire(); g(3, 4, 1.1); g(3, 4, 1.9); passe(flou, va3, T[5], T[0].t); gl.uniform2f(flou.u.d, 1 / W, 0); tire(); g(5, 6, 1); }
      return [T[0].t, T[1].t, T[3].t, T[5].t];
    },
  };
}
