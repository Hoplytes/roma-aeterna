async()=>{
 const g=__g,T=await import('three'),{U}=await import('/js/materials.js');window.T=T;window.UU=U;const R=g.R;
 window.ISO={cx:-20,cz:-30,cy:34,S:8};
 g.options.v={...g.options.v,sh:4096,aa:4,ao:0,bloom:0,dist:900,trees:3,life:0,det:1,refl:0,fx:0};g.options.mode='perso';g.options.apply();g.mirror.on=false;g.farS.l.castShadow=false;g.farS.l.visible=false;g.life.nc=g.life.np=0;
 g.city.radius=900;g.city.detail=9999;g.S.x=ISO.cx;g.S.z=ISO.cz;
 for(let i=0;i<1500;i++){g.city.update(ISO.cx,ISO.cz,4);if(!g.city.pending&&g.city.tiles.size&&[...g.city.tiles.values()].every(t=>t.fm||t.fineBusy===false))break;await new Promise(r=>setTimeout(r,60))}
 const vis=g.scene.children.filter(o=>o.isGroup||g.city.forest.kinds.some(k=>k.m.includes(o)));
 g.scene.fog.density=0;for(const m of g.city.farM)m.visible=false;
 const cam=window.CAM=new T.OrthographicCamera(-64,64,64,-64,1,9000);const c=Math.cos(Math.PI/6),q=Math.SQRT1_2;window.F=new T.Vector3(q*c,-.5,-q*c);window.RT_=new T.Vector3(q,0,q);window.UP=new T.Vector3(q*.5,c,-q*.5);
 window.place=(u,v,w,h)=>{const C=new T.Vector3(ISO.cx,ISO.cy,ISO.cz).addScaledVector(RT_,u).addScaledVector(UP,v);cam.left=-w/2;cam.right=w/2;cam.top=h/2;cam.bottom=-h/2;cam.position.copy(C).addScaledVector(F,-4000);cam.up.set(0,1,0);cam.lookAt(C);cam.updateProjectionMatrix();cam.updateMatrixWorld();return C};
 window.light=(n)=>{g.setHour(n?22.3:15);const az=262*Math.PI/180,el=47*Math.PI/180,d=new T.Vector3(Math.sin(az)*Math.cos(el),Math.sin(el),-Math.cos(az)*Math.cos(el));window.SD=d;U.uSunD.value.copy(d);g.city.mHalo.opacity=0;if(!n){g.sun.intensity*=1.05}g.scene.fog.density=0;g.city.lampMap.k='';g.city.lampMap.update(g.city.tiles,ISO.cx,ISO.cz,n?1:0);window.EXP=R.toneMappingExposure};
 const sky=g.scene.children.find(o=>o.material&&o.material.uniforms&&o.material.uniforms.uTop);sky.visible=false;
 for(const m of [...g.life.mc,...g.life.mp])m.visible=false;
 window.cv=document.createElement('canvas');
 const dm=new T.ShaderMaterial({uniforms:{t:{value:null}},vertexShader:'varying vec2 v;void main(){v=uv;gl_Position=vec4(position.xy,0.,1.);}',fragmentShader:'varying vec2 v;uniform highp sampler2D t;void main(){float d=texture2D(t,v).r*16777215.;gl_FragColor=vec4(floor(d/65536.),floor(mod(d,65536.)/256.),mod(d,256.),255.)/255.;}',depthTest:false,toneMapped:false});
 const ds=new T.Scene();const dq=new T.Mesh(new T.PlaneGeometry(2,2),dm);dq.frustumCulled=false;ds.add(dq);
 const grab=(rt,w,h)=>{const b=new Uint8Array(w*h*4);R.readRenderTargetPixels(rt,0,0,w,h,b);cv.width=w;cv.height=h;const x=cv.getContext('2d'),I=x.createImageData(w,h);for(let j=0;j<h;j++)I.data.set(b.subarray((h-1-j)*w*4,(h-j)*w*4),j*w*4);for(let i=3;i<I.data.length;i+=4)I.data[i]=255;x.putImageData(I,0,0);return cv.toDataURL('image/png')};
 // rendu couleur d'une vue (scène quelconque) vers un PNG
 window.shot=(sc,w,h,aa,wantD,alpha)=>{
  const s=new T.WebGLRenderTarget(w,h,{type:T.HalfFloatType,samples:aa,depthTexture:new T.DepthTexture(w,h,T.UnsignedIntType)});R.setPixelRatio(1);R.setRenderTarget(s);R.setClearColor(0,0);R.clear();R.render(sc,cam);
  const o=new T.WebGLRenderTarget(w,h);let d;if(wantD){dm.uniforms.t.value=s.depthTexture;R.setRenderTarget(o);R.render(ds,g.post.cam);d=grab(o,w,h)}
  const f=g.post.mF.uniforms;o.texture.colorSpace=T.SRGBColorSpace;f.t.value=s.texture;f.o.value=g.post.white??=(()=>{const t=new T.DataTexture(new Uint8Array([255,255,255,255]),1,1);t.needsUpdate=true;return t})();f.d.value=s.depthTexture;f.wt.value=0;f.hk.value=0;f.ry.value=0;f.bl.value=0;f.nt.value=0;f.ex.value=EXP;let c;if(!wantD||alpha){g.post.pass(g.post.mF,o);c=grab(o,w,h)}
  s.depthTexture.dispose();s.dispose();o.dispose();R.setRenderTarget(null);return [c,d]};
 window.hideB=h=>{U.uHide.value=h?1:0;for(const k of g.city.forest.kinds)for(const m of k.m)m.visible=!h&&m.count>0;for(const t of g.city.tiles.values())t.trees.visible=!h};
 window.chunk=(i,j,NX,NY,mode)=>{ // mode 0 jour, 1 nuit, 2 sol, 3 profondeur
  const W=1024,m=W/ISO.S,u=(i-NX/2+.5)*m,v=(NY/2-j-.5)*m,C=place(u,v,m,m);
  const k=(C.y-34)/.5;const gx=C.x+F.x*k,gz=C.z+F.z*k; // point au sol visé
  g.city.forest.dirty=true;g.city.forest.x=1e9;g.city.forest.update(gx,gz,3);hideB(mode===2);
  const sc=g.sun.shadow.camera;sc.left=sc.bottom=-190;sc.right=sc.top=190;sc.updateProjectionMatrix();g.sun.target.position.set(gx,34,gz);g.sun.position.set(gx,34,gz).addScaledVector(SD,450);g.sun.target.updateMatrixWorld();
  const r=shot(g.scene,W,W,mode===3?0:4,mode===3);hideB(false);return mode===3?r[1]:r[0]};
 light(0);return [g.city.tiles.size]
}
