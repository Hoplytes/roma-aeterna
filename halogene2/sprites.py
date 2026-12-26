import sys,json,time,numpy as np;sys.path.insert(0,'/home/claude/halogene2')
from cuire import *;from PIL import Image
with sync_playwright() as p:
    t=time.time();b,g=page(p,'sprites.html');k,H=g.evaluate('SP.tout()');print(k,H,round(time.time()-t,1));b.close()
for i,h in enumerate(H):
    a=np.fromfile(f'bake/sprites_{i}',np.uint8).reshape(h,4096,4);m=a[:,:,3]>0;em=a[:,:,3]==160;x=a[:,:,:3].astype(np.float32)/255;l=x@np.array([.3,.59,.11],np.float32);x=l[:,:,None]+(x-l[:,:,None])*1.10;x=np.clip(x+(x-.5)*.12,0,1);u=(x*255).astype(np.uint8);q=Image.fromarray(u[m].reshape(-1,1,3)).quantize(255,method=Image.Quantize.MEDIANCUT,kmeans=1);pal=q.getpalette()[:765];ix=np.zeros((h,4096),np.uint8);ix[m]=np.array(q).ravel()+1;o=Image.fromarray(ix,'P');o.putpalette([0,0,0]+pal);w=np.zeros((h,4096,4),np.uint8);w[...,:3][m]=np.array(pal,np.uint8).reshape(-1,3)[ix[m]-1];w[...,3]=m*255;w[em,3]=160;Image.fromarray(w).save(f'out/monde/sprites_{i}.webp',lossless=True,quality=80,method=4);
json.dump(json.load(open('bake/sprites.json')),open('out/monde/sprites.json','w'),separators=(',',':'))
