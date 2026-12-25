import numpy as np,cv2,json,os,sys
from PIL import Image
B='/home/claude/iso/bake/';O='/home/claude/iso/out/data/';os.makedirs(O,exist_ok=True)
NX,NY,S=8,5,1024;W,H=NX*S,NY*S
def big(m):
    a=np.zeros((H,W,3),np.uint8)
    for j in range(NY):
        for i in range(NX):a[j*S:j*S+S,i*S:i*S+S]=cv2.imread(B+f'c{m}_{i}_{j}.png')[:,:,:3]
    return a
d=big(3).astype(np.uint32);d=(d[:,:,2]<<16|d[:,:,1]<<8|d[:,:,0]).astype(np.float64)/16777215
f=(1+d*8999-4000).astype(np.float32);v=((H/2-(np.arange(H)+.5))/8).astype(np.float32)[:,None]
y=34+v*.8660254-f*.5
bad=d>.9999;y[bad]=34;f=(v*.8660254-(y-34))/.5
water=(np.abs(y-26.8)<.05)
water=cv2.morphologyEx(water.astype(np.uint8),cv2.MORPH_OPEN,np.ones((3,3),np.uint8))>0
print('y',y.min(),y.max(),water.mean())
# silhouettes et occlusion
nb=[np.roll(f,1,0),np.roll(f,-1,0),np.roll(f,1,1),np.roll(f,-1,1)]
j=np.max([n-f for n in nb],0);edge=np.clip((j-2.2)/3,0,1)
in_=np.max([f-n for n in nb],0);cont=np.clip((in_-1.5)/3,0,1)
def ao(y):
    r=np.zeros_like(y)
    for k,w in((9,.5),(41,.5)):r+=w*np.clip((cv2.blur(y,(k,k))-y)/(k*.22),0,1)
    return 1-.42*r
AO=ao(y);AO[water]=1
def look(a,edges=True,sat=1.16,A=None):
    x=a.astype(np.float32)/255
    if A is not None:x*=A[:,:,None]**np.array([.8,.95,1.05],np.float32)
    if edges:x*=(1-.34*edge-.24*cont)[:,:,None]
    g=x@np.array([.11,.59,.3],np.float32);x=g[:,:,None]+(x-g[:,:,None])*sat
    b=cv2.GaussianBlur(x,(0,0),1.1);x=x+(x-b)*.7
    return np.clip(x,0,1)
BAY=np.array([[0,8,2,10],[12,4,14,6],[3,11,1,9],[15,7,13,5]],np.float32)/16-.47
def pal(q,n,name):
    im=Image.fromarray(q[::5,::5].copy()).quantize(n,method=Image.Quantize.MEDIANCUT,kmeans=2)
    P=np.array(im.getpalette()[:n*3]).reshape(-1,3).astype(np.float32)
    l=np.arange(32)*8+4.;c=np.stack(np.meshgrid(l,l,l,indexing='ij'),-1).reshape(-1,3)
    w=np.array([.55,.77,.45]);t=np.concatenate([np.argmin(((c[i:i+2048,None]-P[None])*w)**2 @ np.ones(3),1) for i in range(0,32768,2048)])
    lut=P[t].astype(np.uint8);tot=0
    for J in range(NY):
        for I in range(NX):
            s=np.s_[J*S:J*S+S,I*S:I*S+S];k=(q[s]>>3).astype(np.int32);o=lut[(k[:,:,0]<<10)|(k[:,:,1]<<5)|k[:,:,2]];q[s]=o
            fn=O+f'{name}_{I}_{J}.webp';Image.fromarray(o).save(fn,lossless=True,quality=60,method=4);tot+=os.path.getsize(fn)
    print(name,tot/1e6,'Mo',flush=True);return q
def bands(fn):
    out=np.empty((H,W,3),np.uint8);PAD=64
    for J in range(NY):
        a=max(0,J*S-PAD);b=min(H,J*S+S+PAD);x=fn(a,b)[J*S-a:J*S-a+S]
        x=x+np.tile(BAY,(S//4,W//4))[:,:,None]*.022
        out[J*S:J*S+S]=(np.clip(x,0,1)*255).astype(np.uint8)[:,:,::-1]
    return out
def look2(x,A,e,c,sat):
    if e is not None:x=x*(1-.34*e-.24*c)[:,:,None]
    g=x@np.array([.11,.59,.3],np.float32);x=g[:,:,None]+(x-g[:,:,None])*sat
    return np.clip(x+(x-cv2.GaussianBlur(x,(0,0),1.1))*.7,0,1)
del f,j,in_,nb,d
import gc;gc.collect()
n=big(1);day=big(0)
def night(a,b):
    x=n[a:b].astype(np.float32)/255;hot=np.clip(x-.62,0,1)
    q=cv2.resize(hot,None,fx=.25,fy=.25,interpolation=cv2.INTER_AREA)
    g=cv2.GaussianBlur(q,(0,0),1)*1.6+cv2.GaussianBlur(q,(0,0),3.5)*1.6;g=cv2.resize(g,(x.shape[1],x.shape[0]))
    x=x*1.12+(day[a:b].astype(np.float32)/255)*np.array([.30,.17,.125],np.float32)*AO[a:b,:,None]*.8+g*np.array([.45,.75,1.],np.float32)
    return look2(np.clip(x,0,1),None,edge[a:b],cont[a:b],1.12)
N=bands(night);del n,day;gc.collect();N=pal(N,200,'n')
# hauteur (pas de 5 cm) + eau
h=np.clip(np.round((y-20)*20),0,65535).astype(np.uint16);t=0
im=np.dstack([h>>8,h&255,water.astype(np.uint8)*255]).astype(np.uint8)
for J in range(NY):
    for I in range(NX):
        Image.fromarray(im[J*S:J*S+S,I*S:I*S+S]).save(O+f'h_{I}_{J}.webp',lossless=True,quality=60,method=4);t+=os.path.getsize(O+f'h_{I}_{J}.webp')
print('h',t/1e6)
D=np.empty((H,W,3),np.uint8)
for J in range(NY):
    for I in range(NX):D[J*S:J*S+S,I*S:I*S+S]=np.array(Image.open(O+f'd_{I}_{J}.webp').convert('RGB'))
cv2.imwrite('/tmp/ov_d.jpg',cv2.resize(D[:,:,::-1],None,fx=.25,fy=.25,interpolation=cv2.INTER_AREA));cv2.imwrite('/tmp/ov_n.jpg',cv2.resize(N[:,:,::-1],None,fx=.25,fy=.25,interpolation=cv2.INTER_AREA))
Image.fromarray(cv2.resize(D,(1024,640),interpolation=cv2.INTER_AREA)).save(O+'map.webp',quality=82)
Image.fromarray(np.hstack([D[2300:2620,4200:4760],N[2300:2620,4200:4760]])).resize((2240,640),0).save('/tmp/zoom.png')
Image.open(B+'grid.png').convert('RGB').save(O+'grid.webp',lossless=True,quality=70,method=4);print('grid',os.path.getsize(O+'grid.webp')/1e6)
