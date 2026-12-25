import numpy as np,cv2,json,sys
sys.path.insert(0,'.')
import isoproc4 as P4,isoproc3 as P3
o=[];rng=np.random.default_rng(5)
for j in range(8):
    for i in range(16):
        d=P4.src('d',i,j).astype(int);y,f=P3.height(np.pad(P4.src('z',i,j),((64,64),(64,64),(0,0)),'edge'),j);y=y[64:-64,64:-64];f=f[64:-64,64:-64]
        m=(d[:,:,2]>120)&(d[:,:,1]<d[:,:,2]*.62)&(d[:,:,0]<d[:,:,2]*.42)&(y>44);seen={}
        for Y,X in zip(*np.where(m)):seen.setdefault((Y//56,X//56),(X,Y))
        for (a,b),(X,Y) in seen.items():
            if rng.random()<.42:o.append([int(X+i*1024),int(Y+j*1024),round(float(f[Y,X]),1)])
json.dump(o,open('/home/claude/iso/out3/data/chem.json','w'),separators=(',',':'));print(len(o))
