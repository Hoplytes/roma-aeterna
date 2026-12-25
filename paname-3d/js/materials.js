import * as THREE from 'three';
export const U = { uTime: { value: 0 }, uWet: { value: 0 }, uSnow: { value: 0 }, uCloud: { value: 0 }, uLG: { value: null }, uLO: { value: new THREE.Vector3(0, 0, 1) }, uRefl: { value: null }, uReflOn: { value: 0 }, uReflM: { value: new THREE.Matrix4() }, uSigns: { value: null }, uAA: { value: 1 }, uNight: { value: 0 }, uSky: { value: new THREE.Color(0x9fc4e8) }, uMask: { value: null }, uSunD: { value: new THREE.Vector3(0, 1, 0) } };
const NOISE = `
float h1(float n){return fract(sin(n*91.345)*47453.5453);}
float h2(vec2 p){p=fract(p*vec2(.1031,.1030));p+=dot(p,p.yx+33.33);return fract((p.x+p.y)*p.x*7.13+p.y*3.7);}
float ns(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h2(i),h2(i+vec2(1,0)),f.x),mix(h2(i+vec2(0,1)),h2(i+vec2(1,1)),f.x),f.y);}
float bx(vec2 p,vec2 c,vec2 h,vec2 w){vec2 d=abs(p-c)-h;vec2 s=smoothstep(w*.7,-w*.7,d);return s.x*s.y;}
float ln(float x,float w,float f){return smoothstep(w+f,max(w-f,0.),abs(x))*min(1.,w/max(f,1e-4)+.12);}`;
const CITY = `
vec2 q=vUvm;float L=vInfo.x,H=vInfo.y,sd=vInfo.z;int st=int(vInfo.w+.5);int bs=int(L+.5);if(st<=4||st==9||st==27||st==31||st==34)sd=floor(sd*4.+.5)*.25+.01;vec2 fw=fwidth(q)+1e-4;float af=max(fw.x,fw.y);
vec3 col=vec3(.8);float gl=0.,lit=0.;rgh=.88;
vec3 V0=vW-cameraPosition,nn=normalize(vNw);if(dot(nn,V0)>0.)nn=-nn;vec3 T0=vec3(nn.z,0.,-nn.x);float vn=max(.12*length(V0),-dot(V0,nn));vec2 pv=vec2(dot(V0,T0),V0.y)/vn;pv=clamp(pv,-6.,6.);float sn=dot(uSunD,nn);vec2 ps=vec2(dot(uSunD,T0),uSunD.y)/max(sn,.12);
bool pal=st==31;if(pal)st=0;float FL=3.15;
float s=h1(floor(sd)+.37),s2=h1(floor(sd)*1.7+3.1),street=step(.2,fract(sd)),shopK=step(.45,fract(sd));
if(st<=3||st==27||st==29){
  vec3 wall,frame=vec3(.86,.84,.8);float ww=.56,wh=1.08,wy=1.34,bay=2.45,G=4.;
  if(st==0){wall=mix(vec3(.80,.715,.56),vec3(.74,.69,.60),s);wall=mix(wall,vec3(.86,.80,.68),s2*.6);}
  if(pal){wall=mix(vec3(.80,.73,.60),vec3(.74,.69,.60),s);bay=4.6;ww=.82;wh=1.62;G=6.;FL=6.2;street=0.;s=.7;s2=.9;}
  if(st==1){wall=s<.4?vec3(.84,.80,.72):s<.6?vec3(.82,.74,.60):s<.8?vec3(.76,.72,.67):vec3(.85,.77,.70);ww=.5;wh=.85;wy=1.55;bay=2.8;}
  else if(st==2){wall=s<.5?vec3(.78,.77,.74):s<.8?vec3(.70,.66,.60):vec3(.62,.63,.64);ww=1.05;wh=.8;wy=1.6;bay=3.1;frame=vec3(.35);}
  else if(st==3){wall=mix(vec3(.58,.33,.23),vec3(.68,.47,.34),s);bay=2.7;ww=.62;wh=.9;wy=1.5;float r=floor(q.y/.075);float mo=max(ln(fract(q.y/.075)-.5+.5*0.,.08,fw.y/.075),ln(fract(q.x/.23+.5*mod(r,2.))-.5,.03,fw.x/.23));wall=mix(wall*(.9+.2*h2(vec2(floor(q.x/.23+.5*mod(r,2.)),r))),vec3(.7,.64,.56),mo*.4*smoothstep(.06,.0,af));}
  else if(st==27){wall=s<.5?vec3(.55,.58,.6):vec3(.72,.72,.7);ww=1.3;wh=1.25;wy=1.6;bay=2.9;frame=vec3(.25);}
  else {wall=vec3(.80,.74,.62);bay=4.6;}
  float grime=ns(q*.35+sd*7.)*.6+ns(vec2(q.x*2.2,q.y*.18)+sd)*.4;wall*=.86+.22*grime;wall*=mix(.8,1.,smoothstep(0.,2.5,q.y));
  float n=max(1.,floor(L/bay));float bw=L/n;float bi=floor(q.x/bw);float bu=q.x-(bi+.5)*bw;
  if(st==29){ // gothique
    float p=abs(bu)/(.2*bw),yy=(q.y-H*.18)/(H*.62);float arch=smoothstep(.02,-.02,p-sqrt(max(0.,1.-pow(max(0.,(yy-.62)/.38),1.6))))*step(0.,yy)*step(yy,1.);
    col=wall*(1.-.25*ln(fract(q.y/.55)-.5,.02,fw.y/.55)*smoothstep(.3,.05,af));float tr=ln(bu,.08,fw.x);col=mix(col,mix(vec3(.10,.12,.17),wall*.8,tr),arch);col=mix(col,wall*1.1,smoothstep(.80,.82,abs(bu)/(bw*.5)));col*=1.-.35*ln(abs(bu)/(bw*.5)-.79,.02,fw.x/bw*2.);col*=1.-.3*ln(q.y-H*.88,.12,fw.y);gl=arch*(1.-tr);lit=gl*.35;
  }else{
  float nf=max(1.,floor((H-G)/FL+.5)),fh=(H-G)/nf;if(H<6.){nf=1.;fh=H;G=0.;}
  float rust=ln(fract(q.y/.52)-.5,.022,fw.y/.52)*smoothstep(.25,.04,af);
  if(q.y<G){ // rez-de-chaussée
    float shop=shopK;if(st==27)shop=1.;
    if(shop>.5){float sw=L/max(1.,floor(L/5.2)),si=floor(q.x/sw),su=q.x-si*sw,k=h1(si*5.1+floor(sd)*1.3),k2=h1(si*2.3+floor(sd)*4.1);
      vec3 pc=k<.18?vec3(.10,.22,.17):k<.34?vec3(.12,.16,.30):k<.50?vec3(.38,.09,.09):k<.62?vec3(.10):k<.75?vec3(.45,.33,.20):k<.88?vec3(.18,.30,.36):vec3(.74,.70,.62);
      float dw=k2<.5?sw*.24:sw*.76;vec2 o=vec2(su,q.y);
      float vit=bx(o,vec2(sw*.5,1.62),vec2(sw*.5-.34,1.1),fw)*(1.-smoothstep(.1-fw.x,.1+fw.x,.62-abs(su-dw))*smoothstep(.06+fw.x,.0,abs(abs(su-dw)-.56)));
      float base=step(q.y,.62)*step(.52,abs(su-dw));vit*=1.-base;
      vec2 o1=o+pv*.16;float g=vit*bx(o1,vec2(sw*.5,1.62),vec2(sw*.5-.34,1.12),fw);
      col=pc*(.8+.25*ns(q*2.));float pn=bx(vec2(fract(su/.8),q.y),vec2(.5,.36),vec2(.36,.17),vec2(fw.x/.8,fw.y));col*=1.+.22*pn;col*=1.-.4*(bx(vec2(fract(su/.8),q.y),vec2(.5,.36),vec2(.42,.23),vec2(fw.x/.8,fw.y))-pn);
      col*=1.-.55*vit*(1.-g);
      vec2 o2=o+pv*1.1;float cell=floor(o2.x*1.6),row=floor(o2.y*2.2);float it=h2(vec2(cell+si*7.,row+floor(sd)));vec3 inn=mix(vec3(.20,.15,.10),vec3(.50,.38,.24),smoothstep(0.,2.6,o2.y))*(.5+.6*ns(o2*vec2(.8,1.3)+si*9.));
      inn=mix(inn,mix(vec3(.6,.45,.28),.35+.5*vec3(h1(it*9.),h1(it*17.),h1(it*31.)),.55),step(.45,it)*bx(fract(vec2(o2.x*1.6,o2.y*2.2)),vec2(.5,.36),vec2(.34,.3),vec2(.06))*step(o2.y,1.7)*.75);
      col=mix(col,inn,g);gl=g*.8;litE+=g*step(.15,k2)*uNight*inn*inn*vec3(1.25,.98,.66)*2.6;
      col=mix(col,pc*.7,bx(vec2(abs(su-dw),q.y),vec2(.56,1.4),vec2(.035,1.3),fw));
      float sg=bx(o,vec2(sw*.5,3.16),vec2(sw*.5-.16,.26),fw);col=mix(col,pc*1.15+.015,sg);col*=1.-.5*bx(o,vec2(sw*.5,2.83),vec2(sw*.5-.1,.06),fw);col*=1.+.35*bx(o,vec2(sw*.5,3.47),vec2(sw*.5-.1,.05),fw);
      float n1=4.+floor(k*7.),lt=(su-sw*.5)/.19+n1*.5,li=floor(lt);vec2 lp=vec2(fract(lt),(q.y-3.06)/.2);float ch=h2(vec2(li,floor(sd)+si*3.));float in1=step(0.,li)*step(li,n1-1.)*step(0.,lp.y)*step(lp.y,1.)*step(.08,ch);
      float gy=max(step(abs(lp.x-.24),.10),max(step(.3,ch)*step(abs(lp.y-.9),.11),max(step(.45,h1(ch*7.))*step(abs(lp.y-.5),.1),max(step(.5,h1(ch*13.))*step(abs(lp.y-.1),.11),step(.55,h1(ch*21.))*step(abs(lp.x-.74),.1)))))*step(.1,lp.x)*step(lp.x,.88);
      
      col=mix(col,wall,smoothstep(3.56-fw.y,3.56+fw.y,q.y));
    }else{col=wall*(1.-.34*rust)*(1.+.05*step(.5,fract(q.y/.52)));float door=step(.5,street)*step(abs(bi-floor(n*.5)),.1);
      if(door>.5){float arch=1.8+sqrt(max(0.,1.15-bu*bu))*1.05;float d=step(abs(bu),1.05)*smoothstep(arch+fw.y,arch-fw.y,q.y);vec2 o1=vec2(bu,q.y)+pv*.35;float a2=1.8+sqrt(max(0.,1.15-o1.x*o1.x))*1.05;float in1=d*step(abs(o1.x),1.05)*smoothstep(a2+fw.y,a2-fw.y,o1.y);
        vec3 dc=s2<.4?vec3(.10,.20,.16):s2<.7?vec3(.13,.19,.32):vec3(.36,.21,.13);dc*=.75+.35*bx(vec2(abs(o1.x),fract(o1.y*.75)),vec2(.5,.5),vec2(.33,.36),fw);dc*=1.-.7*ln(o1.x,.015,fw.x);
        col=mix(col,wall*1.1,step(abs(bu),1.3)*smoothstep(arch+.3,arch+.28,q.y)*(1.-d));col=mix(col,wall*.62,d);col=mix(col,dc,in1);}
      else{float w=bx(vec2(bu,q.y),vec2(0.,1.95),vec2(.55,1.05),fw);vec2 o1=vec2(bu,q.y)+pv*.24;float g=w*bx(o1,vec2(0.,1.95),vec2(.55,1.05),fw);float m=max(ln(o1.x,.035,fw.x),max(ln(o1.y-2.25,.03,fw.y),step(.48,abs(o1.x))));float bar=ln(fract(bu/.14)-.5,.10,fw.x/.14);
        col=mix(col,wall*1.08,bx(vec2(bu,q.y),vec2(0.,1.98),vec2(.72,1.24),fw)*(1.-w));col=mix(col,wall*.55,w);col=mix(col,mix(vec3(.13,.14,.15),frame,m),g);gl=g*(1.-m);lit=gl*(1.-bar)*step(.6,h1(bi*3.+floor(sd)));col=mix(col,vec3(.05),bar*w*smoothstep(.12,.04,af)*.9);gl*=1.-bar;}}
    col*=mix(.72,1.,smoothstep(0.,.5,q.y));
  }else{
    float yy=q.y-G,f=min(floor(yy/fh),nf-1.),v=yy-f*fh;float id=h2(vec2(bi+floor(sd)*13.,f*7.+3.));
    float hh=wh*(st==0?(f>nf-1.5?.8:f>.5&&f<1.5?1.08:1.):1.);float cy=st==0?.2+hh:wy;vec2 o=vec2(bu,v);
    float arc=st==0&&s>.55&&f<nf-1.5?.10*(1.-pow(bu/ww,2.)):0.;
    float w=bx(o,vec2(0.,cy),vec2(ww,hh+arc),fw);float D=st==27||st==2?.12:.30;vec2 o1=o+pv*D;float in1=w*bx(o1,vec2(0.,cy),vec2(ww,hh+arc),fw);
    float tr=bx(o,vec2(0.,cy+.05),vec2(ww+.19,hh+.22+arc),fw);
    col=wall*(1.-(f<1.5?.30:.0)*rust);
    float sun1=step(.06,sn);
    if(st!=2&&st!=27){
      col=mix(col,wall*1.10,tr);col*=1.-.38*(ln(abs(bu)-ww-.19,.012,fw.x)*step(abs(v-cy),hh+.2)+ln(abs(bu)-ww-.10,.008,fw.x)*step(abs(v-cy),hh)*.6)*smoothstep(.12,.03,af);
      if(st==0){float ped=bx(o,vec2(0.,cy+hh+arc+.36),vec2(ww+.30,.075),fw);col=mix(col,wall*1.17,ped);float sl=clamp(.2*ps.y,.05,.9);col*=1.-.42*sun1*bx(o+vec2(ps.x*.12,0.),vec2(0.,cy+hh+arc+.285-sl*.5),vec2(ww+.28,sl*.5),fw*2.)*(1.-w);col*=1.-.3*bx(o,vec2(0.,cy+hh+arc+.265),vec2(ww+.28,.03),fw);
        float con=bx(vec2(abs(bu),v),vec2(ww+.2,cy+hh+arc+.16),vec2(.06,.14),fw);col*=1.-.22*con;
        float pil=step(.6,s2)*step(1.5,f)*smoothstep(.0,.02,abs(bu)-(bw*.5-.17));col=mix(col,wall*1.07,pil);col*=1.-.3*pil*ln(abs(bu)-bw*.5+.17,.012,fw.x);}
      col=mix(col,wall*1.13,ln(v-.02,.09,fw.y));col*=1.-.4*bx(vec2(0.,v),vec2(0.,fh-.10-clamp(.1*ps.y,.03,.4)*.5*sun1),vec2(9.,clamp(.1*ps.y,.03,.4)*.5*sun1+.015),fw);
      col*=1.-.16*smoothstep(.6,0.,cy-hh-v)*step(v,cy-hh)*step(abs(bu),ww+.1)*ns(vec2(q.x*9.,q.y*.6));
    }else{col=mix(col,wall*.8,ln(v-.03,.06,fw.y));col*=1.-.25*ln(bu-bw*.5,.02,fw.x);}
    // embrasure : côtés éclairés différemment, puis menuiserie et vitre en retrait
    vec3 rev=wall*(o1.y>cy+hh+arc?.42:o1.y<cy-hh?1.05:.72);col=mix(col,rev,w);
    vec2 oz=o1;float m=max(ln(oz.x,.042,fw.x),max(ln(abs(oz.x)-ww+.03,.045,fw.x),max(ln(oz.y-cy-hh*.42,.028,fw.y),max(ln(oz.y-cy-hh-arc+.03,.04,fw.y),st==0||st==1?max(ln(oz.y-cy+hh*.32,.014,fw.y),ln(oz.y-cy+hh-.30,.30,fw.y)*step(.55,s)*step(st==0?0.:2.,1.)):0.))));if(st==27)m=max(ln(oz.x,.03,fw.x),ln(abs(oz.x)-ww+.02,.03,fw.x));
    vec2 o2=o+pv*(D+1.7);float dep=smoothstep(2.6,.2,abs(o2.x)*.6+abs(o2.y-cy)*.7);hb-=rust*.006*(1.-w);vec3 inn=mix(vec3(.05,.055,.065),vec3(.20,.18,.155),dep*(.35+.65*id));
    vec2 oc=o+pv*(D+.16);float cu=step(.38,id)*smoothstep(.0,.03,abs(oc.x)/ww-(.45+.5*fract(id*7.)));vec3 cuc=mix(vec3(.66,.63,.57),vec3(.52,.47,.42),fract(id*19.))*(.72+.28*sin(oc.x*52.+id*9.));if(id>.86)cu=max(cu,step(cy-hh*.1,oc.y)*.9);inn=mix(inn,cuc,cu*.85);
    float sh=bx(o1+ps*D,vec2(0.,cy),vec2(ww+.05,hh+arc+.05),fw+.02);float dk=mix(mix(.5,1.,sh),1.,1.-sun1);
    col=mix(col,mix(inn,frame,m)*mix(1.,dk,.85),in1);gl=in1*(1.-m);lit=gl*step(.50,h1(id*77.+3.))*(.45+cu*.8+dep*.5);
    if(st==1&&s2>.3){vec3 sc=s2<.55?vec3(.80,.79,.74):s2<.75?vec3(.55,.62,.65):vec3(.46,.51,.44);float hx=ww+.31;float shu=bx(vec2(abs(bu),v),vec2(hx,cy),vec2(.27,hh+.02),fw)*(1.-w);float sl=fract(v/.075);vec3 c2=sc*mix(1.,.62+.5*sl,smoothstep(.06,.02,fw.y));c2*=1.-.4*max(ln(abs(abs(bu)-hx)-.24,.012,fw.x),ln(abs(v-cy)-hh+.02,.015,fw.y));col=mix(col,c2,shu);col*=1.-.3*sun1*bx(vec2(abs(bu),v)+vec2(0.,.05),vec2(hx,cy),vec2(.3,hh+.05),fw)*(1.-shu)*(1.-tr);}
    if(st==0||st==1){float bal=pal?0.:st==0?(1.-(step(.5,f)*step(f,1.5)+step(nf-1.5,f))):1.;float r=bx(o,vec2(0.,st==0?.62:cy-hh+.40),vec2(ww+.02,.42),fw)*bal,ry=v-(st==0?.2:cy-hh);float sm=smoothstep(.09,.03,af);
      float ir=max(ln(fract(bu/.115)-.5,.11,fw.x/.115),max(ln(ry-.82,.032,fw.y),max(ln(ry-.08,.02,fw.y),max(ln(ry-.66,.014,fw.y),ln(length(vec2(fract(bu/.23)-.5,(ry-.74)/.23))-.30,.07,af*4.)*step(.66,ry)))));ir=mix(.36,ir,sm);col=mix(col,vec3(.055,.06,.065),r*ir*.95);lit*=1.-r*ir;gl*=1.-r*ir;}
  }}
  col*=mix(1.,.80,smoothstep(1.3,.2,H-q.y)*step(6.,H));
}
else if(st==4){float g=ns(q*.5+sd)*.5+ns(vec2(q.x*1.4,q.y*.12)+sd*3.)*.5;col=mix(vec3(.66,.61,.53),vec3(.78,.74,.67),s)*(.72+.42*g);}
else if(st==5||st==6){float se=ln(fract(q.x/.62)-.5,.035,fw.x/.62)*smoothstep(.35,.08,af);float a=fract(sd*7.);vec3 z=a<.72?mix(vec3(.40,.45,.50),vec3(.52,.56,.60),fract(sd*31.)):mix(vec3(.24,.25,.29),vec3(.31,.31,.34),a);col=z*1.08*(.80+.22*ns(q*.45+sd*9.)+.14*ns(vec2(q.x*3.,q.y*.5)))*(1.-.30*se)*(1.+.12*ln(fract(q.x/.62)-.44,.02,fw.x/.62))*(1.-.18*ln(fract(q.y/2.2)-.5,.008,fw.y/2.2));rgh=.42;}
else if(st==7){vec2 c=vec2(q.x/1.3+.5*mod(floor(q.y/.55),2.),q.y/.55);float j=max(ln(fract(c.x)-.5,.012,fw.x),ln(fract(c.y)-.5,.03,fw.y*1.8))*smoothstep(.3,.05,af)*step(1.2,H);col=mix(vec3(.80,.73,.60),vec3(.76,.72,.65),fract(sd*7.))*(.9+.07*ns(q*.4)+.05*ns(q*2.3))*(.97+.05*h2(floor(c)))*(1.-.2*j);}
else if(st==8){float b=ln(fract(q.x/.125)-.5,.13,fw.x/.125);float ring=ln(length(vec2(fract(q.x/.5)-.5,(q.y-.45)/.5))-.36,.05,af*2.);float a=max(max(b,ring),max(ln(q.y-.9,.045,fw.y),ln(q.y-.06,.03,fw.y)));a=max(a,ln(q.y-.72,.012,fw.y));a=mix(a,.36,smoothstep(.05,.13,af));if(a<mix(.4,.06,uAA))discard;alp=a;col=vec3(.05,.055,.06);rgh=.55;}
else if(st==9){vec3 a=s2<.3?vec3(.52,.07,.08):s2<.5?vec3(.06,.23,.16):s2<.7?vec3(.10,.15,.32):s2<.85?vec3(.75,.55,.18):vec3(.70,.66,.58);col=s<.5?mix(a,vec3(.86,.83,.75),step(.5,fract(q.x/.5))):a;}
else if(st==10){col=mix(vec3(.60,.42,.31),vec3(.70,.62,.51),fract(sd*17.))*(.8+.3*ns(q*3.));}
else if(st==11){col=vec3(.66,.31,.18);}
else if(st==12||st==13){vec2 c=vec2(q.x/1.1+.5*mod(floor(q.y/.45),2.),q.y/.45);if(st==13)c=vec2(vW.x+vW.z,vW.y)/vec2(1.2,.5);float j=max(ln(fract(c.x)-.5,.02,fw.x),ln(fract(c.y)-.5,.04,fw.y*2.2));col=mix(vec3(.60,.56,.48),vec3(.72,.67,.57),h2(floor(c+.5)))*(1.-.35*j*smoothstep(.3,.05,af));if(st==12)col*=mix(vec3(.45,.5,.4),vec3(1.),smoothstep(.6,2.2,q.y));}
else if(st==15){float j=ln(fract((vW.x+vW.z)*.8)-.5,.01,fw.x*.8);col=vec3(.70,.68,.64)*(.86+.14*ns(vW.xz*4.)+.1*ns(vW.xz*31.))*(1.-.4*j*smoothstep(.1,.02,af));}
else if(st==16){col=vec3(.285,.283,.282)*(.86+.12*ns(vW.xz*.35)+.1*ns(vW.xz*3.1)+.12*(h2(floor(vW.xz*70.))-.5)*smoothstep(.1,.012,af));}
else if(st==17){col=vec3(.52,.50,.46)*(.8+.35*ns(q*1.7));}
else if(st==18){col=vec3(.545,.535,.515)*(.90+.10*ns(vW.xz*.35)+.07*ns(vW.xz*3.1)+.07*(h2(floor(vW.xz*70.))-.5)*smoothstep(.1,.012,af));}
else if(st==20){float w=bx(q,vec2(L*.5,H*.5-.05),vec2(L*.33,H*.4),fw);float m=ln(q.x-L*.5,.04,fw.x);col=mix(vec3(.62,.63,.63),mix(vec3(.10,.12,.15),vec3(.85),m),w);gl=w*(1.-m);lit=gl*step(.55,h1(floor(sd*500.+.5)*.37));}
else if(st==21){float d=min(abs(fract(q.x+q.y)-.5),abs(fract(q.x-q.y)-.5));float e=min(q.x,1.-q.x);float a=max(max(step(.42,d)*0.+step(d,.075),step(e,.085)),step(abs(fract(q.y)-.5),.0)+step(fract(q.y),.05));a=mix(a,.5,smoothstep(.1,.25,af));if(a<mix(.45,.1,uAA))discard;alp=a;col=vec3(.40,.285,.185);rgh=.65;}
else if(st==22){col=vec3(.40,.285,.185);rgh=.6;}
else if(st==23){vec2 c=q/vec2(1.9,1.9);float j=max(ln(fract(c.x+c.y)-.5,.03,af),ln(fract(c.x-c.y)-.5,.03,af));col=mix(vec3(.30,.38,.44),vec3(.75),j);gl=1.-j;lit=gl*.6;}
else if(st==24){col=vec3(.90,.88,.83)*(.88+.14*ns(q*.6));}
else if(st==25){col=vec3(.95,.66,.20);rgh=.3;}
else if(st==26){col=vec3(.27,.29,.33)*(.85+.25*ns(q*vec2(2.,.6)));rgh=.6;}
else if(st==28){col=vec3(.27,.42,.36)*(.85+.25*ns(q));}
else if(st==30){col=vec3(.62,.07,.06);}
else if(st==33){vec4 sg=texture2D(uSigns,q);float a=(sg.a-.5)/max(fwidth(sg.a),.02)+.5;if(af>.004)a=sg.a*1.3;if(a<mix(.5,.08,uAA))discard;alp=clamp(a,0.,1.);col=sqrt(max(sg.rgb/max(sg.a,.01),0.));litE+=sg.rgb*(uNight*L*1.1+.12*step(2.,L));rgh=.5;}
else if(st==34){vec3 wall=bs==0?mix(mix(vec3(.80,.715,.56),vec3(.74,.69,.60),s),vec3(.86,.80,.68),s2*.6):bs==1?(s<.4?vec3(.84,.80,.72):s<.6?vec3(.82,.74,.60):s<.8?vec3(.76,.72,.67):vec3(.85,.77,.70)):vec3(.80,.74,.62);col=wall*1.10*(.90+.10*ns(vW.xz*3.+vW.y*2.)+.05*ns(vW.xz*17.+vW.y*13.));}
if(st<=4||st==7||st==12||st==13||st==29||st==31||st==34){float fd=smoothstep(.03,.004,af);hb+=(ns(q*23.+vW.xz*3.)*.0022+ns(q*7.)*.003)*fd;}
{float up=smoothstep(.35,.75,vNw.y);col=mix(col,vec3(.93,.95,.98),uSnow*up*smoothstep(.1,.4,ns(vW.xz*.7)+.25)*(st==33||st==8?0.:1.));col*=1.-uWet*(st==15||st==16||st==18?.24:.08);if(st==15||st==16||st==18||st==6||st==5)rgh=mix(rgh,.28,uWet);}
diffuseColor.rgb=col*col*.96;diffuseColor.a=alp;
if(gl>.01){vec3 vd=normalize(-V0);float fr=pow(1.-max(0.,dot(vd,nn)),4.);vec3 rr=reflect(-vd,nn);float ty=rr.y+.10*(ns(rr.xz*5.+floor(q*.4)*3.)-.5)+.05*h1(floor(q.x*.4)+floor(q.y*.32)*7.);vec3 rf=mix(vec3(.30,.27,.22)*(.4+.6*max(uSky.b,.1)),uSky*1.15,smoothstep(.10,.30,ty));diffuseColor.rgb*=1.-gl*.35;litE+=rf*gl*(.10+.75*fr)*(1.-uNight*.9);rgh=mix(rgh,.35,gl);}
vec3 warm=mix(vec3(1.,.62,.26),vec3(1.,.80,.52),s2);litE+=lit*uNight*warm*(.9+.7*s)*(.75+.5*ns(q*1.3));
if(st!=33){vec2 l_=texture2D(uLG,(vW.xz+nn.xz*1.6-uLO.xy)*uLO.z).rg;litE+=diffuseColor.rgb*(1.-gl)*vec3(1.,.66,.34)*vec3(1.,1.06,1.18)*uNight*1.35*l_.r*exp(-max(0.,vW.y-l_.g-3.5)*.19);}if(st==21||st==22)litE+=uNight*vec3(1.,.56,.17)*.55;if(st==7||st==24||st==29||st==25||st==13)litE+=uNight*diffuseColor.rgb*vec3(1.,.72,.42)*(st==7?.05:.45);
`;
export function cityMaterial() {
  const m = new THREE.MeshStandardMaterial({ side: THREE.DoubleSide, metalness: 0, envMapIntensity: .3, alphaToCoverage: true });
  m.onBeforeCompile = s => {
    Object.assign(s.uniforms, U);
    s.vertexShader = s.vertexShader.replace('#include <common>', '#include <common>\nattribute vec2 uvm;attribute vec4 info;varying vec2 vUvm;varying vec4 vInfo;varying vec3 vW,vNw;').replace('#include <begin_vertex>', '#include <begin_vertex>\nvUvm=uvm;vInfo=info;vW=(modelMatrix*vec4(position,1.)).xyz;vNw=mat3(modelMatrix)*normal;');
    s.fragmentShader = s.fragmentShader.replace('#include <common>', '#include <common>\nvarying vec2 vUvm;varying vec4 vInfo;varying vec3 vW,vNw;uniform float uNight,uAA,uWet,uSnow;uniform vec3 uSky,uSunD,uLO;uniform sampler2D uLG,uSigns;float hb=0.;float rgh=.9,alp=1.;vec3 litE=vec3(0.);' + NOISE)
      .replace('#include <map_fragment>', CITY).replace('#include <roughnessmap_fragment>', 'float roughnessFactor=rgh;').replace('#include <emissivemap_fragment>', 'totalEmissiveRadiance+=litE;').replace('#include <normal_fragment_maps>', '{vec3 sx=dFdx(vViewPosition),sy=dFdy(vViewPosition);vec3 r1=cross(sy,normal),r2=cross(normal,sx);float dt=dot(sx,r1);vec3 gd=sign(dt)*(dFdx(hb)*r1+dFdy(hb)*r2);normal=normalize(abs(dt)*normal-gd);}');
  };
  return m;
}
export function groundMaterial(tex) {
  const m = new THREE.MeshStandardMaterial({ roughness: .95, envMapIntensity: .12 });
  m.onBeforeCompile = s => {
    Object.assign(s.uniforms, U, { uSdf: { value: tex } });
    s.vertexShader = s.vertexShader.replace('#include <common>', '#include <common>\nvarying vec3 vW;varying vec2 vL;varying float vNy;').replace('#include <begin_vertex>', '#include <begin_vertex>\nvNy=normal.y;vW=(modelMatrix*vec4(position,1.)).xyz;vL=vec2(position.x,-position.z);');
    s.fragmentShader = s.fragmentShader.replace('#include <common>', '#include <common>\nvarying vec3 vW;varying vec2 vL;varying float vNy;uniform sampler2D uSdf,uLG;uniform vec3 uLO;uniform float uNight,uWet,uSnow,uTime;float rgG=.95,mir=0.,hb=0.;' + NOISE).replace('#include <map_fragment>', `
vec4 S=(texture2D(uSdf,(vL*2.044+.5)/512.)*255.-128.)/15.5;float af=fwidth(vL.x)+fwidth(vL.y)+1e-4;
if(S.z<0.)discard;
float n=ns(vW.xz*.35),n2=ns(vW.xz*3.1),n3=ns(vW.xz*23.),n4=h2(floor(vW.xz*70.));float cl=smoothstep(.10,.012,af),cm=smoothstep(.35,.05,af);float hb=0.;
// pavés de granit des places et des caniveaux
vec2 pc=vW.xz/vec2(.20,.14);pc.x+=.5*mod(floor(pc.y),2.);vec2 pf=fract(pc)-.5;float pj=max(smoothstep(.36,.47,abs(pf.x)),smoothstep(.33,.46,abs(pf.y)));float pid=h2(floor(pc));vec3 sett=mix(vec3(.47,.45,.42),vec3(.62,.585,.53),pid)*(.92+.12*n3);sett*=1.-.42*pj*cl;sett=mix(vec3(.52,.49,.45),sett,cm);
vec2 dl=vW.xz/vec2(.9,.6);dl.x+=.5*mod(floor(dl.y),2.);float dj=max(ln(fract(dl.x)-.5,.008,af*1.1),ln(fract(dl.y)-.5,.012,af*1.6));vec3 slab=mix(vec3(.66,.62,.55),vec3(.74,.70,.63),h2(floor(dl+.5)))*(.93+.09*n2+.05*n3*cl);slab*=1.-.35*dj*cm;
float pk=smoothstep(.42,.5,ns(vW.xz*.011+7.));vec3 pl=mix(slab,sett,pk);
vec3 wk=vec3(.545,.535,.515)*(.90+.10*n+.07*n2+.07*(n4-.5)*cl);wk*=1.-.05*smoothstep(.5,.7,ns(vW.xz*.7+3.))-.25*ln(fract(vW.x*.16+vW.z*.11)-.5,.002,af*.3)*cm;
vec3 col=mix(wk,pl,smoothstep(6.4,7.,S.x));
vec3 gr=mix(vec3(.24,.32,.13),vec3(.37,.43,.18),n*.6+.4*ns(vW.xz*.09))*(.80+.22*n2+.28*(ns(vW.xz*vec2(46.,17.))-.5)*cl+.25*(n3-.5)*cm);gr=mix(gr,vec3(.42,.38,.24),smoothstep(.62,.8,ns(vW.xz*.6+11.))*.35);
vec3 sand=vec3(.70,.62,.49)*(.90+.10*n2+.10*(n4-.5)*cl+.06*n);
float gk=smoothstep(.10,-.10,S.y+(n2-.5)*.18);col=mix(col,sand,smoothstep(1.7,1.5,S.y)*smoothstep(2.6,3.2,S.x));col=mix(col,gr,gk);
float slo=smoothstep(.86,.74,vNy)*step(.2,S.x);if(slo>.01){vec2 wq=vec2(vW.x+vW.z,vW.y)/vec2(.9,.42);wq.x+=.5*mod(floor(wq.y),2.);float wj=max(ln(fract(wq.x)-.5,.02,af),ln(fract(wq.y)-.5,.04,af*2.));vec3 ws=mix(vec3(.58,.53,.45),vec3(.72,.67,.57),h2(floor(wq+.5)))*(.88+.2*n2)*(1.-.35*wj*cm);col=mix(col,ws,slo);}
// chaussée
vec3 rd=vec3(.285,.283,.282)*(.90+.12*n+.08*n2)*(1.+.30*(n4-.5)*cl+.10*(n3-.5)*cm);
float pt=smoothstep(.60,.612,ns(floor(vW.xz*vec2(.9,.35))*.37+vW.xz*.05));rd=mix(rd,rd*.84,pt*.6);float ck=ns(vW.xz*1.1+n2*1.4);rd*=1.-.22*smoothstep(.010,.0,abs(ck-.5))*step(.62,ns(vW.xz*.07+5.))*cm;
rd*=1.-.16*exp(-pow((S.x+1.9)*1.6,2.))+.0;
vec2 mh=fract(vW.xz/vec2(19.,23.))-.5;mh*=vec2(19.,23.);float md=length(mh-vec2(h2(floor(vW.xz/vec2(19.,23.)))*6.,2.));rd=mix(rd,vec3(.20,.195,.19)*(1.+.5*step(.5,fract(mh.x*9.))*step(.5,fract(mh.y*9.))*cl),smoothstep(.36,.34,md));rd*=1.-.5*ln(md-.36,.02,af);
rd=mix(rd,sett*.86,smoothstep(-.42,-.40,S.x));
float e=max(af*.6,.02);float rk=smoothstep(e,-e,S.x);col=mix(col,rd,rk);
col=mix(col,vec3(.70,.68,.64)*(.9+.1*n3),smoothstep(.34,.32,S.x)*(1.-rk)*.9);
col*=mix(.55,1.,smoothstep(-.2,1.6,S.w));
hb=(n4*.0022*(.4+rk)+n3*.002)*smoothstep(.02,.003,af);
if(uWet>.01){float hard=1.-gk;float pud=smoothstep(.55,.63,ns(vW.xz*.21+3.)*.6+ns(vW.xz*.9)*.25+.16*exp(-pow((S.x+.75)*2.2,2.))*1.2)*hard;col*=1.-uWet*(.30+.12*pud)*mix(.5,1.,hard);rgG=mix(rgG,mix(.42,.05,pud),uWet*hard);mir=uWet*hard*mix(.12,.85,pud)*smoothstep(-.1,.3,vNy);hb*=1.-pud;vec2 rp=vW.xz*2.3;vec2 ri=floor(rp);vec2 ro=vec2(h2(ri),h2(ri+7.))*.6+.2;float rt_=fract(uTime*1.3+h2(ri+3.));float rd_=length(fract(rp)-ro);hb+=pud*.004*sin((rd_-rt_*.45)*60.)*smoothstep(.07,.0,abs(rd_-rt_*.45))*(1.-rt_);}
if(uSnow>.01){float tr=smoothstep(.25,.6,ns(vW.xz*vec2(.9,.9))*.5+ns(vW.xz*5.)*.3+.28*exp(-pow((S.x+.4)*1.4,2.)));float am=mix(mix(.86,1.,tr),mix(.38,.62,tr)+.30*exp(-pow((S.x+.3)*1.3,2.)),rk);am=mix(am,1.,gk);vec3 sw=mix(vec3(.86,.89,.94),vec3(.97,.98,1.),n2);sw=mix(sw,sw*vec3(.72,.71,.70),rk*.55);col=mix(col,sw,uSnow*am*smoothstep(-.1,.5,S.w));rgG=mix(rgG,.75,uSnow);hb+=uSnow*n2*.02*smoothstep(.1,.01,af);}
diffuseColor.rgb=col*col;`).replace('#include <emissivemap_fragment>','if(uNight>.01)totalEmissiveRadiance+=diffuseColor.rgb*vec3(1.,.66,.34)*vec3(1.,1.06,1.18)*uNight*1.6*texture2D(uLG,(vW.xz-uLO.xy)*uLO.z).r;').replace('#include <roughnessmap_fragment>','float roughnessFactor=rgG;').replace('#include <normal_fragment_maps>', '{vec3 sx=dFdx(vViewPosition),sy=dFdy(vViewPosition);vec3 r1=cross(sy,normal),r2=cross(normal,sx);float dt=dot(sx,r1);vec3 gd=sign(dt)*(dFdx(hb)*r1+dFdy(hb)*r2);normal=normalize(abs(dt)*normal-gd);}').replace('#include <dithering_fragment>', '#include <dithering_fragment>\ngl_FragColor.a=1.-mir;');
  };
  m.customProgramCacheKey = () => 'ground';
  return m;
}
export function waterMaterial() {
  const m = new THREE.MeshStandardMaterial({ color: 0x2c4a45, roughness: .08, metalness: .25, envMapIntensity: 1.15 });
  m.onBeforeCompile = s => {
    Object.assign(s.uniforms, U);
    s.vertexShader = s.vertexShader.replace('#include <common>', '#include <common>\nvarying vec3 vW;').replace('#include <begin_vertex>', '#include <begin_vertex>\nvW=(modelMatrix*vec4(position,1.)).xyz;');
    s.fragmentShader = s.fragmentShader.replace('#include <common>', '#include <common>\nvarying vec3 vW;uniform float uTime,uReflOn,uNight;uniform sampler2D uRefl;uniform mat4 uReflM;vec3 wnG=vec3(0.,1.,0.);' + NOISE).replace('#include <lights_fragment_end>', `#include <lights_fragment_end>
if(uReflOn>.5&&abs(vW.y-26.8)<.3){vec3 V=normalize(cameraPosition-vW);float D=length(cameraPosition-vW);vec4 rc=uReflM*vec4(vW,1.);vec2 ru=rc.xy/rc.w+wnG.xz*vec2(.10,.22)*clamp(8./D+.35,0.,1.);vec3 rf=vec3(0.);for(int i=-2;i<=2;i++)rf+=texture2D(uRefl,clamp(ru+vec2(0.,float(i)*.0045),.002,.998)).rgb;rf*=.2;float F=.05+.95*pow(1.-max(0.,dot(V,normalize(mix(vec3(0.,1.,0.),wnG,.6)))),4.);F=clamp(F*1.15+.10,0.,.92);reflectedLight.indirectSpecular*=.08;reflectedLight.indirectDiffuse*=1.-F*.8;reflectedLight.directDiffuse*=1.-F*.8;reflectedLight.indirectSpecular+=rf*F;}`).replace('#include <normal_fragment_maps>', `
{vec2 p=vW.xz;float t=uTime;float f=1./(1.+fwidth(p.x)*3.+fwidth(p.y)*3.);
#define WV(o) (ns((p+o)*.55+vec2(t*.5,t*.22))+.5*ns((p+o)*1.7-vec2(t*.7,-t*.5))+.25*ns((p+o)*4.1+t))
float a=WV(vec2(0.)),b=WV(vec2(.12,0.)),d=WV(vec2(0.,.12));vec3 wn=normalize(vec3((a-b)*1.1*f,1.,(a-d)*1.1*f));wnG=wn;normal=normalize((viewMatrix*vec4(wn,0.)).xyz);}`);
  };
  return m;
}
export function farGroundMaterial(map) {
  const m = new THREE.MeshLambertMaterial({ map });
  m.onBeforeCompile = s => {
    Object.assign(s.uniforms, U);
    s.vertexShader = s.vertexShader.replace('#include <common>', '#include <common>\nvarying vec2 vM;').replace('#include <begin_vertex>', '#include <begin_vertex>\nvM=uv;');
    s.fragmentShader = s.fragmentShader.replace('#include <common>', '#include <common>\nvarying vec2 vM;uniform sampler2D uMask;uniform float uNight,uSnow;').replace('#include <map_fragment>', 'if(texture2D(uMask,vM).r>.5)discard;\n#include <map_fragment>\ndiffuseColor.rgb*=.55;diffuseColor.rgb=mix(diffuseColor.rgb,vec3(.055,.075,.07),smoothstep(1.25,1.8,diffuseColor.b/max(diffuseColor.r,.001)));diffuseColor.rgb=mix(diffuseColor.rgb,vec3(.6,.62,.66),uSnow*.7);').replace('#include <emissivemap_fragment>', 'totalEmissiveRadiance+=uNight*vec3(1.,.6,.25)*pow(max(0.,texture2D(map,vM).r-.55),1.5)*.9;');
  };
  return m;
}
export function farBuildingMaterial() {
  const m = new THREE.MeshLambertMaterial();
  m.onBeforeCompile = s => {
    Object.assign(s.uniforms, U);
    s.vertexShader = s.vertexShader.replace('#include <common>', '#include <common>\nattribute vec4 aC;attribute vec3 aD;uniform sampler2D uMask;varying vec3 vB;varying vec3 vQ;')
      .replace('#include <beginnormal_vertex>', 'float ca=cos(aD.z),sa=sin(aD.z);vec3 objectNormal=vec3(normal.x*ca+normal.z*sa,normal.y,-normal.x*sa+normal.z*ca);')
      .replace('#include <begin_vertex>', `vec2 k=vec2(position.x*aD.x,-position.z*aD.y);vec2 r=vec2(k.x*ca-k.y*sa,k.x*sa+k.y*ca);
float hd=texture2D(uMask,aC.xy/vec2(18750.,10250.)).r;float hh=aC.w-aC.z;vec3 transformed=vec3(aC.x+r.x,mix(aC.z-1.,aC.w+.0,position.y),-(aC.y+r.y));if(hd>.5)transformed=vec3(0.,-999.,0.);
vB=vec3(fract(aC.x*.137+aC.y*.271),normal.y,hh);vQ=vec3(position.x*aD.x+position.z*aD.y,position.y*hh,0.);`);
    s.fragmentShader = s.fragmentShader.replace('#include <common>', '#include <common>\nvarying vec3 vB,vQ;uniform float uNight,uSnow;' + NOISE).replace('#include <map_fragment>', `
vec3 w=vB.z>33.?vec3(.62,.64,.66):vB.x<.7?mix(vec3(.80,.72,.58),vec3(.76,.71,.63),vB.x):vB.x<.82?vec3(.60,.40,.30):vec3(.76,.75,.72);
vec2 c=vQ.xy/vec2(2.5,3.15);vec2 f=fwidth(c);float wi=smoothstep(.27,.22,abs(fract(c.x)-.5))*smoothstep(.36,.3,abs(fract(c.y)-.5));wi=mix(wi,.3,smoothstep(.25,.7,max(f.x,f.y)));
vec3 ro=vB.x<.8?mix(vec3(.44,.48,.53),vec3(.55,.58,.61),fract(vB.x*9.)):vec3(.50,.47,.43);float top=step(.5,vB.y);
ro=mix(ro,vec3(.92,.94,.97),uSnow*.9);vec3 col=mix(mix(w*.93,vec3(.2,.21,.23),wi*.8),ro,top);diffuseColor.rgb=col*col;`).replace('#include <emissivemap_fragment>', 'totalEmissiveRadiance+=(1.-top)*uNight*wi*step(.55,h2(floor(c)+floor(vB.x*99.)))*vec3(1.,.66,.32)*.9;');
  };
  return m;
}
export function skyMaterial() {
  return new THREE.ShaderMaterial({ side: THREE.BackSide, depthWrite: false, depthTest: false, fog: false, uniforms: { ...U, uSun: { value: new THREE.Vector3(0, 1, 0) }, uTop: { value: new THREE.Color() }, uHor: { value: new THREE.Color() }, uGlow: { value: new THREE.Color() } },
    vertexShader: 'varying vec3 d;void main(){d=position;gl_Position=projectionMatrix*vec4(mat3(viewMatrix)*position,1.);gl_Position.z=gl_Position.w*.99999;}',
    fragmentShader: `varying vec3 d;uniform vec3 uSun,uTop,uHor,uGlow;uniform float uTime,uNight,uCloud;${NOISE}
float fb(vec2 p){return ns(p)*.5+ns(p*2.1+7.)*.27+ns(p*4.3+3.)*.15+ns(p*9.1)*.08;}
void main(){vec3 v=normalize(d);float y=max(v.y,0.);vec3 c=mix(uHor,uTop,pow(smoothstep(0.,.75,y),.6));float s=max(dot(v,uSun),0.);c+=uGlow*(pow(s,6.)*.28+pow(s,60.)*.5);c+=vec3(1.,.93,.8)*smoothstep(.9997,.9999,s)*9.*(1.-uNight)*(1.-uCloud);
if(v.y>.01){vec2 p=v.xz/(v.y+.12)*1.5+uTime*.004;float n=fb(p);float k=smoothstep(.5,.78,n)*smoothstep(.01,.2,v.y);float sh=smoothstep(.5,.95,fb(p+uSun.xz*.12));vec3 cc=mix(vec3(1.02),uHor*.8,sh*.6)*mix(vec3(1.),uGlow+.35,.45);c=mix(c,mix(cc,vec3(.05,.055,.085),uNight),k*.75);
{vec3 oc=mix(vec3(.50,.54,.59),vec3(.74,.77,.80),smoothstep(.25,.8,fb(p*.8)))*mix(1.,.05,uNight)*mix(vec3(1.),uHor*1.1+.1,.35);c=mix(c,oc,uCloud*.97);}
float st=step(.9975,h2(floor(v.xz/(v.y+.35)*230.)));c+=st*uNight*(1.-k)*(1.-uCloud)*.7*smoothstep(.1,.4,v.y);}
gl_FragColor=vec4(c,1.);
#include <tonemapping_fragment>
#include <colorspace_fragment>
}` });
}

export function propMaterial(extra = {}) {
  const m = new THREE.MeshStandardMaterial({ vertexColors: true, roughness: .55, metalness: .1, envMapIntensity: .7, ...extra });
  m.onBeforeCompile = s => { Object.assign(s.uniforms, U); s.fragmentShader = s.fragmentShader.replace('#include <common>', '#include <common>\nuniform float uNight,uSnow;uniform vec3 uLO;uniform sampler2D uLG;').replace('#include <normal_fragment_maps>', '#include <normal_fragment_maps>\n{vec3 N_=normalize((vec4(normal,0.)*viewMatrix).xyz);diffuseColor.rgb=mix(diffuseColor.rgb,vec3(.86,.89,.94),uSnow*smoothstep(.45,.85,N_.y)*.95);}').replace('#include <emissivemap_fragment>', '{vec3 W_=cameraPosition-(vec4(vViewPosition,0.)*viewMatrix).xyz;vec2 l_=texture2D(uLG,(W_.xz-uLO.xy)*uLO.z).rg;totalEmissiveRadiance+=diffuseColor.rgb*vec3(1.,.66,.34)*uNight*1.7*l_.r*exp(-max(0.,W_.y-l_.g-4.)*.22);}'); };
  return m;
}
