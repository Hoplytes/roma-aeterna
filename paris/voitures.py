import base64,io,numpy as np;from cuire import *;from PIL import Image
with sync_playwright() as p:
    b,g=page(p,'sprites.html');g.evaluate("async()=>{const K=await import('./src/kit.mjs');await K.police();window.D_=DEFS()}")
    R=[]
    for n in ['auto0','auto2','auto3','auto4','auto6','auto8','vespa0']:
        row=[]
        for d in(2,6,10,14):
            w,h,a=g.evaluate("([n,d])=>{const q=D_[n],k=20/12,w=Math.ceil(q.w*k),h=Math.ceil(q.h*k),r=PHOTO(G=>q.f(G,0,d),w,h,Math.ceil(q.ax*k),Math.ceil(q.ay*k));let s='';for(let i=0;i<r.length;i+=8192)s+=String.fromCharCode(...r.subarray(i,i+8192));return [w,h,btoa(s)]}",[n,d])
            im=np.frombuffer(base64.b64decode(a),np.uint8).reshape(h,w,4);c=np.full((130,150,3),(120,118,112),np.uint8);y,x=min(130,h),min(150,w);m=im[:y,:x,3:]>0;c[:y,:x]=np.where(m,im[:y,:x,:3],c[:y,:x]);row.append(c)
        R.append(np.hstack(row))
    b.close()
im=Image.fromarray(np.vstack([np.hstack([R[i],R[i+1] if i+1<len(R) else R[i]*0]) for i in range(0,len(R),2)]));im.resize((im.width*3//2,im.height*3//2),0).save('/tmp/v.png')
