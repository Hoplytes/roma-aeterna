// Matières calculées : couleur, relief (la normale est inclinée), brillance (sp), lueur (em).
export const MATS = `float h3(vec3 p){p=fract(p*vec3(.1031,.1030,.0973));p+=dot(p,p.yxz+33.33);return fract((p.x+p.y)*p.z);}float h2(vec2 p){return h3(vec3(p,7.13));}
float ns(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h2(i),h2(i+vec2(1,0)),f.x),mix(h2(i+vec2(0,1)),h2(i+vec2(1,1)),f.x),f.y);}
float n3(vec3 p){vec3 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(mix(h3(i),h3(i+vec3(1,0,0)),f.x),mix(h3(i+vec3(0,1,0)),h3(i+vec3(1,1,0)),f.x),f.y),mix(mix(h3(i+vec3(0,0,1)),h3(i+vec3(1,0,1)),f.x),mix(h3(i+vec3(0,1,1)),h3(i+vec3(1,1,1)),f.x),f.y),f.z);}
float fb(vec2 p){return ns(p)*.5+ns(p*2.03+9.)*.27+ns(p*4.1+3.)*.15+ns(p*8.3)*.08;}
// fissure : ligne fine et irrégulière
float fis(vec2 p,float e){float a=abs(ns(p)+.5*ns(p*2.7+4.)-.75);return (1.-smoothstep(0.,e,a))*step(.58,ns(p*.37+20.));}
float bis(float f,float w){return smoothstep(w,0.,f)-smoothstep(1.-w,1.,f);}
// appareil aux longueurs inégales : xy = place, z = numéro, w = distance au joint
vec4 dal(vec2 p,float L,float l){float r=floor(p.y/l),fy=p.y/l-r,dec=h2(vec2(r,3.7))*7.;float x=p.x/L+dec,i=floor(x),c=i+.32*(h2(vec2(i,r))-.5),d=i+1.+.32*(h2(vec2(i+1.,r))-.5);if(x<c){d=c;i-=1.;c=i+.32*(h2(vec2(i,r))-.5);}else if(x>d){i+=1.;c=d;d=i+1.+.32*(h2(vec2(i+1.,r))-.5);}float fx=(x-c)/(d-c);return vec4(fx,fy,h2(vec2(i,r)+.5),min(min(fx,1.-fx)*(d-c)*L,min(fy,1.-fy)*l));}
// carreaux réguliers
vec4 car(vec2 p,vec2 s){vec2 i=floor(p/s),f=p/s-i;return vec4(f,h2(i+.5),min(min(f.x,1.-f.x)*s.x,min(f.y,1.-f.y)*s.y));}
vec3 pave(vec2 p,vec3 base,inout vec2 b){vec4 d=dal(p+vec2(ns(p*.7)-.5,ns(p*.7+8.)-.5)*.10,2.3,1.45);float v=d.z;vec3 c=base*(.87+.20*v);c=mix(c,c*vec3(1.06,.94,.80),step(.70,v)*.9);c=mix(c,c*vec3(.90,.95,1.03),step(v,.16)*.8);c*=.90+.16*ns(p*2.3+v*30.)+.07*(h2(floor(p*22.))-.5);
 float j=1.-smoothstep(.022,.060,d.w);float us=fb(p*.16+3.);float mo=smoothstep(.52,.66,fb(p*.33+50.));c*=1.-.10*smoothstep(.16,.03,d.w);c=mix(c,mix(vec3(.50,.43,.33),vec3(.40,.50,.24),mo),j*.85);c*=1.-.30*fis(p*1.25+v*9.,.024)*step(.72,h2(vec2(v,2.)));if(v>.93)c=mix(c,vec3(.62,.53,.39)*(.85+.3*ns(p*9.)),smoothstep(.02,.12,d.w)*.75);c*=1.-.12*us;b+=vec2(bis(d.x,.05),bis(d.y,.09))*.55+(vec2(h2(vec2(v,1.)),h2(vec2(v,2.)))-.5)*.10;return c;}
vec3 matiere(int m,vec3 p,inout vec3 n,vec3 c,float nuit,inout float em,inout float sp){
 if(m>=32){em=mix(.62,1.,nuit);if(m>=48&&m<56){vec2 g=floor(vec2((p.x+p.z)*4.,p.y*4.));c*=.55+.6*h2(g);}else if(m>=56)em=mix(.25,.85,nuit);return c;}
 bool h=abs(n.y)>.7;vec2 t=normalize(vec2(-n.z,n.x)+vec2(1e-5));float u=dot(p.xz,t);vec2 b=vec2(0.),g0=h?p.xz:vec2(u,p.y);float gr=h2(floor(g0*20.))-.5;vec3 T3=h?vec3(1,0,0):vec3(t.x,0,t.y),B3=h?vec3(0,0,1):normalize(cross(vec3(t.x,0,t.y),n)*(-1.));if(B3.y<0.&&!h)B3=-B3;
 float cou=h?0.:ns(vec2(u*2.6,p.y*.20)),cou2=h?0.:ns(vec2(u*6.,p.y*.33+9.));
 if(m==20){ // béton banché : panneaux, trous de coffrage, coulures
  vec4 d=car(g0+vec2(0.,.3),h?vec2(3.2,3.2):vec2(2.7,1.45));c*=.90+.14*d.z;c*=.90+.16*fb(g0*.7+d.z*9.)+.06*gr;float j=1.-smoothstep(.012,.035,d.w);c*=1.-.30*j;
  if(!h){vec2 q=abs(d.xy-.5)*vec2(2.7,1.45)-vec2(.85,.42);c*=1.-.45*(1.-smoothstep(.03,.055,length(q)));c*=1.-.30*smoothstep(.56,.84,cou)*(.6+.4*cou2);c=mix(c,c*vec3(.86,.80,.66),smoothstep(.62,.86,cou2)*.5);}else{c*=1.-.22*smoothstep(.45,.7,fb(g0*.4+30.));}
  c*=1.-.35*fis(g0*.7,.018);b=vec2(bis(d.x,.02),bis(d.y,.03))*.4;}
 else if(m==4){float v=fb(g0*.5);c*=.95+.09*v;if(!h){c*=1.-.22*smoothstep(.60,.86,cou)*smoothstep(.3,.6,v);float ec=fb(g0*.42+vec2(31.,5.))+.10*ns(g0*4.),tr=smoothstep(.72,.735,ec);if(tr>0.){vec4 d=dal(g0,.52,.19);vec3 br=mix(vec3(.50,.30,.26),vec3(.58,.40,.34),d.z)*(.85+.25*ns(g0*5.));br=mix(br,vec3(.40,.38,.38),1.-smoothstep(.012,.035,d.w));c=mix(c,br,tr);b=vec2(bis(d.x,.1),bis(d.y,.2))*.4*tr;}c*=1.-.28*(smoothstep(.707,.72,ec)-tr);}else c*=.92+.12*ns(p.xz*2.6);c*=1.-.20*fis(g0*.8+3.,.014);c*=1.+.05*gr;}
 else if(m==21){ // fenêtre : allumée si la couleur est vive
  float l=max(c.r,max(c.g,c.b));vec2 k=floor(vec2(u*.55,p.y*.32));float a=h2(k+3.),v=fract(p.y*.32);
  if(l>.42){float x=1.;x*=.80+.35*smoothstep(.1,.9,fract(p.y*.62+.2));if(a<.32)x*=.70+.30*step(.42,fract(p.y*7.));else if(a<.46)x*=.62+.38*smoothstep(.0,.35,abs(fract(u*.8)-.5));else if(a<.56){float q=length(vec2((fract(u*.62)-.5)*2.2,(fract(p.y*.62)-.42)*1.7));x*=mix(.35,1.,smoothstep(.22,.27,q));}x*=.93+.14*ns(g0*3.);vec3 jo=vec3(.10,.13,.20)+c*.25;em=nuit;c=mix(jo,c*x*1.05,nuit);sp=.5*(1.-nuit);}
  else{c=mix(c,vec3(.20,.26,.38),.35);c*=.70+.5*ns(vec2(u*.8+p.y*.5,p.y*.9));sp=.9;}}
 else if(m==22){ // mur-rideau : étages vitrés, montants fins, bureaux allumés par plages
  vec4 d=car(vec2(u,p.y),vec2(1.35,3.3));vec2 id=floor(vec2(u/1.35,p.y/3.3));float et=h2(vec2(id.y,41.)),on=step(.62,h2(vec2(floor(id.x/3.),id.y)+c.r*7.))*step(.30,et)+step(.94,h2(id+5.));float al=step(.80,d.y);vec3 v=mix(c*.45,vec3(.30,.42,.60),.35)*(.65+.5*ns(vec2(u*.25+p.y*.12,p.y*.10)));
  if(h){v=c*.7;}else{vec3 L=mix(vec3(.62,.86,1.),vec3(1.,.82,.55),step(.70,h2(vec2(id.y,floor(id.x/3.)+9.))));float x=on*(1.-al)*smoothstep(.02,.05,d.x)*smoothstep(.98,.95,d.x)*(.55+.45*d.y)*(.75+.35*h2(id));v=mix(v,L*x,x*nuit*.95);em=x*nuit*.85;v=mix(v,c*.55,al);v*=1.-.45*(1.-smoothstep(.02,.055,min(d.x,1.-d.x)*1.35));}c=v;sp=.95;b=vec2(bis(d.x,.05)*.25,(h2(id+2.)-.5)*.10);}
 else if(m==23){ // tôle ondulée
  float k=(h?p.x:u)*3.4*6.2832,f=cos(k);c*=.80+.24*(.5+.5*f);c*=.90+.12*fb(g0*.9)+.05*gr;float ru=smoothstep(.60,.72,fb(g0*vec2(.7,.35)+17.)+.16*cou2);c=mix(c,vec3(.42,.21,.12)*(.7+.5*ns(g0*7.)),ru*.8);if(!h)c*=1.-.22*smoothstep(.6,.9,cou);float j=1.-smoothstep(.0,.03,abs(fract((h?p.z:p.y)/2.6)-.5)*2.6);c*=1.-.3*j;b.x=sin(k)*.65;sp=.35*(1.-ru);}
 else if(m==24){ // asphalte mouillé : grain, rustines, fissures, flaques
  float a=fb(p.xz*.18+5.),v=ns(p.xz*1.3);c*=.86+.22*a+.10*v+.20*(h2(floor(p.xz*22.))-.5);vec4 r=dal(p.xz*.8+vec2(ns(p.xz*.6),0.)*.5,7.,4.5);float ru=step(.80,r.z);c*=1.-.16*ru;c*=1.-.35*ru*(1.-smoothstep(.02,.07,r.w));c*=1.-.16*fis(p.xz*.55,.018)-.08*fis(p.xz*1.3+40.,.02);float fl=smoothstep(.50,.60,ns(p.xz*.42)*.65+ns(p.xz*1.7)*.35);c*=1.-.09*fl;sp=.35+.55*fl;b=(vec2(ns(p.xz*6.),ns(p.xz*6.+9.))-.5)*.22*(1.-fl);}
 else if(m==25){ // trottoir : dalles, joints, chewing-gums
  vec4 d=car(g0,vec2(1.2,1.2));c*=.88+.18*d.z;c*=.90+.14*fb(g0*.8+3.)+.07*gr;c*=1.-.34*(1.-smoothstep(.014,.045,d.w));c*=1.-.25*fis(g0*.9+d.z*7.,.02)*step(.6,d.z);c*=1.-.35*step(.988,h2(floor(g0*6.)));float fl=smoothstep(.54,.64,ns(p.xz*.42)*.65+ns(p.xz*1.7)*.35);if(h)c*=1.-.22*fl;sp=h?.25+.5*fl:.1;b=vec2(bis(d.x,.03),bis(d.y,.03))*.45*(1.-fl*.7);}
 else if(m==26){vec2 q=abs(fract(g0*vec2(3.,3.))-.5);float a=max(q.x,q.y);c*=mix(.32,1.,smoothstep(.30,.36,a));c*=.9+.15*ns(g0*2.);sp=.5;}
 else if(m==27){ // plaques de coque : joints, rivets, usure des bords
  vec4 d=dal(g0,2.6,1.55);c*=.86+.20*d.z;c*=.92+.10*fb(g0*.8)+.04*gr;float j=1.-smoothstep(.012,.035,d.w);c*=1.-.45*j;c*=1.+.18*(smoothstep(.09,.05,d.w)-smoothstep(.05,.03,d.w));vec2 q=vec2(min(d.x,1.-d.x)*2.6,min(d.y,1.-d.y)*1.55)-.16;c*=1.+.35*(1.-smoothstep(.025,.05,length(q)));if(!h)c*=1.-.22*smoothstep(.58,.86,cou);float ru=smoothstep(.70,.78,fb(g0*.6+d.z*20.));c=mix(c,vec3(.36,.19,.12),ru*.55);b=vec2(bis(d.x,.02),bis(d.y,.03))*.5;sp=.6;}
 else if(m==28){vec4 d=car(g0,vec2(.36,.36));c*=.88+.20*d.z;c*=1.-.32*(1.-smoothstep(.012,.03,d.w));sp=.7;b=vec2(bis(d.x,.1),bis(d.y,.1))*.25;}
 else if(m==29){ // parvis : grandes dalles claires, veines, quelques-unes sombres
  vec4 d=dal(p.xz,1.7,.85),e=car(p.xz,vec2(.65,.65));float s=step(.80,d.z);c*=.93+.12*d.z;c=mix(c,c*vec3(.84,.85,.90),s);c*=.93+.10*fb(p.xz*.7+d.z*30.);c*=1.-.10*(1.-smoothstep(.01,.03,e.w))*s;c*=1.-.40*(1.-smoothstep(.015,.045,d.w));sp=.75;b=vec2(bis(d.x,.02),bis(d.y,.02))*.4;}
 else if(m==30){float a=fb(p.xz*.6),d=ns(p.xz*5.);c*=.70+.35*a+.30*d;c=mix(c,vec3(.20,.34,.18),smoothstep(.50,.66,fb(p.xz*.35+9.))*.75);b=(vec2(ns(p.xz*3.),ns(p.xz*3.+7.))-.5)*.7;}
 else if(m==31){float a=fb(g0*.7),d=n3(p*5.);vec3 ro=mix(vec3(.46,.23,.13),vec3(.62,.34,.18),a)*(.65+.55*d);c=mix(ro,c,smoothstep(.52,.60,a+.12*d));c*=1.-.22*smoothstep(.6,.86,cou);sp=.15;b=(vec2(n3(p*4.),n3(p*4.+7.))-.5)*.5;}
 else if(m==2||(m==15&&!h)){vec4 d=dal(g0,h?1.1:1.3,h?.8:.62);float v=d.z;c*=.86+.22*v;c*=1.-.34*(1.-smoothstep(.014,.040,d.w));c*=.93+.12*ns(g0*3.1)+.05*gr;if(!h)c*=1.-.25*smoothstep(.60,.85,cou);b=vec2(bis(d.x,.04),bis(d.y,.08))*.55;}
 else if(m==3){vec2 g2=normalize(n.xz+vec2(1e-5));float s=dot(p.xz,g2)/max(n.y,.3),a=dot(p.xz,vec2(-g2.y,g2.x));vec2 k=vec2(a/.40,s/.58);vec2 id=floor(k);k.y+=.10*(h2(vec2(id.x,1.))-.5);id=floor(k);float v=h2(id),x=fract(k.x),y=fract(k.y);bool cou=x<.42;float r=cou?x/.42*2.-1.:(x-.42)/.58*2.-1.;c*=.80+.36*v;c=mix(c,c*vec3(1.16,.98,.78),step(.80,v));c=mix(c,c*vec3(.74,.70,.74),step(v,.12));vec3 li=mix(vec3(.72,.68,.46),vec3(.52,.55,.42),h2(id+3.));c=mix(c,li,smoothstep(.66,.80,fb(p.xz*.55+11.))*.45*step(.3,ns(p.xz*6.)));c*=cou?1.08:.80;c*=1.-.34*smoothstep(.88,.97,y);c*=1.+.14*smoothstep(.16,.0,y);c*=.95+.10*ns(p.xz*11.)+.05*gr;T3=vec3(-g2.y,0,g2.x);B3=vec3(g2.x,0,g2.y);b=vec2(cou?r*.95:-r*.55,smoothstep(.80,1.,y)*.5);}
 else if(m==15){c=pave(p.xz,c*vec3(1.,.985,.96),b);b*=.8;sp=.55;}
 else if(m==10){float a=atan(n.x,n.z),k=a*20.,f=cos(k);c*=.86+.16*(.5-.5*f);c*=.94+.09*ns(vec2(a*3.,p.y*1.4))+.04*gr;c=mix(c,c*vec3(1.05,.94,.76),smoothstep(.55,.8,ns(vec2(a*1.2,p.y*.5)))*.5);float j=1.-smoothstep(.0,.012,abs(fract(p.y/1.9)-.5)-.0);c*=1.-.30*j;c*=1.-.35*fis(vec2(a*1.4,p.y*.9),.03);b.x=sin(k)*.62;}
 else if(m==17){float a=u/1.15,f=fract(a),i=floor(a);if(h)return c;if(f<.44){float x=fract(f/.44*3.),g=step(.14,abs(x-.5));c*=g>.5?1.08:.55;b.x=bis(x,.3)*.6;}else{c=mod(i,2.)<.5?vec3(.95,.88,.74):vec3(.74,.27,.18);float d=length((vec2(f-.72,fract(p.y*1.0)-.5))*vec2(1.6,1.));c=mix(c,vec3(.96,.76,.32),step(d,.22)-step(d,.12)*.6);c*=1.-.3*step(.27,abs(f-.72));}c*=.92+.12*ns(vec2(u*4.,p.y*4.));}
 else if(m==19){vec2 g=h?p.xz:vec2(u,p.y),i=floor(g/.11),f=fract(g/.11);float v=h2(i);vec2 gc=(i+.5)*.11;float s=step(.5,fract((h?length(gc-floor(gc/8.)*8.-4.):gc.x+gc.y)/1.1));c=mix(c,vec3(.95,.90,.78),s*.75);c*=.84+.28*v;c*=1.-.22*step(.86,max(f.x,f.y));}
 else if(m==5){vec2 g=h?(abs(n.x)>.1?p.zx:p.xz):vec2(u,p.y);float k=g.y/.28,i=floor(k),y=fract(k),v=h2(vec2(i,floor(g.x*.35+i*.37)));c*=.80+.36*v;float gn=ns(vec2(g.x*1.3+i*7.,g.y*22.));c*=.86+.26*gn;c*=1.-.42*step(y,.09);b.y=bis(y,.16)*.5;}
 else if(m==6){float a=n3(p*1.5),d=n3(p*6.),e=n3(p*13.);c*=.74+.30*a+.16*d+.26*smoothstep(.45,.62,e)-.10*step(e,.36);}
 else if(m==8){vec2 a=abs(n.x)>abs(n.z)?p.zy:p.xy;float s=step(.5,fract(a.x/.86));c=mix(c,c*.45+vec3(.05),s*.85);c*=.93+.10*ns(p.xz*4.)+.05*gr;float pl=sin(a.x*7.3)+.5*sin(a.x*15.+p.z*2.);b.x=pl*.13;}
 else if(m==9){em=1.;c*=1.2;}
 else if(m==13){c*=.90+.16*n3(p*6.);c*=1.-.2*smoothstep(.6,.86,cou);sp=.9;}
 else if(m==16){float t=dot(n,normalize(vec3(-.74,.62,.24)))*.5+.5+(n3(p*vec3(9.,2.5,9.))-.5)*.16;float lm=dot(c,vec3(.3,.59,.11));vec3 so=mix(vec3(lm),c,1.05)*vec3(.40,.31,.34),mo=c*vec3(.74,.62,.52),cl=c,ha=mix(c,vec3(1.,.96,.80),.45)*1.12;c=t<.36?so:t<.58?mo:t<.86?cl:ha;float co=smoothstep(.60,.74,n3(vec3(p.x*7.,p.y*.9,p.z*7.)))*step(t,.62);c=mix(c,vec3(.36,.50,.42)*(.7+.4*lm),co*.55);sp=t>.86?.35:0.;}
 else if(m==14){float a=n3(p*vec3(1.1,2.6,1.1)),d=n3(p*4.3);c*=.72+.34*a+.24*d;c*=1.-.28*smoothstep(.05,.0,abs(a-.5));b=(vec2(n3(p*5.),n3(p*5.+7.))-.5)*.9;}
 else if(m==18){float a=ns(p.xz*.5),d=ns(p.xz*2.3);c=mix(vec3(.16,.22,.24),vec3(.05,.17,.22),a)*(.85+.3*d);}
 else if(m==12){float a=ns(vec2(u*3.2,p.y*.35)),d=ns(vec2(u*8.,p.y*.9));c=mix(vec3(.20,.42,.50),vec3(.80,.92,.96),smoothstep(.3,.72,a*.6+d*.4));}
 else c*=.94+.09*n3(p*4.)+.04*gr;
 n=normalize(n+T3*b.x+B3*b.y);return c;}`;
