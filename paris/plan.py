import sys,numpy as np,os
from PIL import Image
q=sys.argv[1];x0,y0,x1,y1=map(int,sys.argv[2:6]);z=float(sys.argv[6]);o=sys.argv[7]
M=np.zeros((y1-y0,x1-x0,3),np.uint8)
for j in range(6):
    for i in range(9):
        X,Y=i*1024,j*1024
        a,b,c,d=max(x0,X),max(y0,Y),min(x1,X+1024),min(y1,Y+1024)
        if a>=c or b>=d or not os.path.exists(f'bake/{q}_{i}_{j}'):continue
        t=np.fromfile(f'bake/{q}_{i}_{j}',np.uint8).reshape(1024,1024,4)[::-1,:,:3];M[b-y0:d-y0,a-x0:c-x0]=t[b-Y:d-Y,a-X:c-X]
m=Image.fromarray(M);m.resize((int(m.width*z),int(m.height*z)),Image.LANCZOS if z<1 else 0).save(o)
