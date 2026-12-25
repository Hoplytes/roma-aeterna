import sys,time;from cuire import *;import numpy as np;from PIL import Image
# t.py quoi i0 i1 j0 j1 [x0 y0 x1 y1 zoom]
q=sys.argv[1];i0,i1,j0,j1=map(int,sys.argv[2:6])
with sync_playwright() as p:
    t=time.time();b,g=page(p);print(g.evaluate('C.prepare()'),round(time.time()-t,1),flush=True)
    for j in range(j0,j1):
        for i in range(i0,i1):g.evaluate(f"C.envoie({i},{j},'{q}')")
    print('lampes max',g.evaluate('C.maxL()'),round(time.time()-t,1));b.close()
L=[np.hstack([np.fromfile(f'bake/{q}_{i}_{j}',np.uint8).reshape(1024,1024,4)[::-1,:,:3] for i in range(i0,i1)]) for j in range(j0,j1)]
im=Image.fromarray(np.vstack(L))
if len(sys.argv)>6:
    im=im.crop(tuple(map(int,sys.argv[6:10])));z=float(sys.argv[10]) if len(sys.argv)>10 else 1;im=im.resize((int(im.width*z),int(im.height*z)),0 if z>=1 else Image.LANCZOS)
im.save('/tmp/t.png')
