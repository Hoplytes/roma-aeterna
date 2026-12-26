import base64,io,sys,numpy as np;from cuire import *;from PIL import Image
L=sys.argv[1].split(',');dirs=[int(e) for e in sys.argv[2].split(',')];z=int(sys.argv[3]);fr=int(sys.argv[4]) if len(sys.argv)>4 else 0;cw,ch=(int(e) for e in (sys.argv[5] if len(sys.argv)>5 else '90,110').split(','))
with sync_playwright() as p:
    b,g=page(p,'sprites.html');g.evaluate("async()=>{const K=await import('./src/kit.mjs');await K.police();window.D_=DEFS()}");R=[]
    for n in L:
        row=[]
        if not g.evaluate('n=>!!D_[n]',n):print('absent',n);continue
        for d in dirs:
            w,h,a=g.evaluate("([n,d,f])=>{const q=D_[n],k=20/12,w=Math.ceil(q.w*k),h=Math.ceil(q.h*k),r=PHOTO(G=>q.f(G,Math.min(f,q.n-1),d%q.nd),w,h,Math.ceil(q.ax*k),Math.ceil(q.ay*k));let s='';for(let i=0;i<r.length;i+=8192)s+=String.fromCharCode(...r.subarray(i,i+8192));return [w,h,btoa(s)]}",[n,d,fr])
            im=np.frombuffer(base64.b64decode(a),np.uint8).reshape(h,w,4);ys,xs=np.where(im[:,:,3]>0);im=im[ys.min():ys.max()+1,xs.min():xs.max()+1];h,w=im.shape[:2];c=np.full((ch,cw,3),(150,142,128),np.uint8);y0=max(0,ch-4-h);x0=max(0,(cw-w)//2);im=im[:ch,:cw];h,w=im.shape[:2];y0=min(y0,ch-h);x0=min(x0,cw-w);m=im[:,:,3:]>0;c[y0:y0+h,x0:x0+w]=np.where(m,im[:,:,:3],c[y0:y0+h,x0:x0+w]);row.append(c)
        R.append(np.hstack(row))
    b.close()
nc=int(sys.argv[6]) if len(sys.argv)>6 else 1
while len(R)%nc:R.append(R[0]*0)
im=Image.fromarray(np.vstack([np.hstack(R[i:i+nc]) for i in range(0,len(R),nc)]));im.resize((im.width*z,im.height*z),0).save('/tmp/v.png');print(im.size)
