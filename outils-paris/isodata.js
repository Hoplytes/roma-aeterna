async()=>{
 const g=__g,C=g.city,q=Math.SQRT1_2,W=2048,H=2560,c=document.createElement('canvas');c.width=W;c.height=H;const x=c.getContext('2d'),I=x.createImageData(W,H),D=I.data;
 const inv=(X,Z)=>{const a=((X-ISO.cx)+(Z-ISO.cz))*q,b=((X-ISO.cx)-(Z-ISO.cz))*q;return[(a+512)*2,(640-b)*2]};
 for(let j=0;j<H;j++)for(let i=0;i<W;i++){const a=(i+.5)/2-512,b=640-(j+.5)/2,X=ISO.cx+(a+b)*q,Z=ISO.cz+(a-b)*q,G=C.ground(X,Z,999),r=C.roof(X,Z),h=Math.max(0,Math.min(65535,Math.round(G.h*100))),o=(j*W+i)*4;D[o]=h>>8;D[o+1]=h&255;D[o+2]=(r>G.h+.9?1:0)|(G.water?2:0)|(G.road||G.bridge?4:0)|(G.bridge?8:0);D[o+3]=255}
 for(const t of C.tiles.values())for(let i=0;i<t.cars.length;i+=5){const X=t.g.position.x+t.cars[i],Z=t.g.position.z+t.cars[i+2],a=t.cars[i+3];for(let l=-1.9;l<=1.9;l+=.3)for(let w=-.75;w<=.75;w+=.3){const[p,r]=inv(X-Math.sin(a)*l+Math.cos(a)*w,Z-Math.cos(a)*l-Math.sin(a)*w),k=((r|0)*W+(p|0))*4;if(p>=0&&r>=0&&p<W&&r<H)D[k+2]|=1}}
 x.putImageData(I,0,0);const inR=(X,Z)=>{const[p,r]=inv(X,Z);return p>-40&&r>-40&&p<W+40&&r<H+40},f=v=>Math.round(v*10)/10,roads=[],walks=[];
 for(const t of C.tiles.values()){for(const r of t.roads){if(r.w<4.5||r.n<3)continue;const a=[];let ok=0;for(let i=0;i<r.n;i++){a.push(f(r.p[i*3]),f(r.p[i*3+1]),f(r.p[i*3+2]));ok|=inR(r.p[i*3],r.p[i*3+2])}if(ok)roads.push({w:f(r.w),c:r.c,p:a})}
  for(const w of t.walks){const a=[];let ok=0;for(let i=0;i<w.length;i+=3){const X=t.g.position.x+w[i],Z=t.g.position.z-w[i+1];a.push(f(X),f(w[i+2]),f(Z));ok|=inR(X,Z)}if(ok)walks.push(a)}}
 const sp=C.sp.map(s=>[s[0]-9400,4450-s[1],s[2],s[3]]).filter(s=>inR(s[0],s[1])),names={};for(const s of sp)names[s[3]]=C.names[s[3]];
 return{img:c.toDataURL(),json:{iso:ISO,roads,walks,sp,names}}}
