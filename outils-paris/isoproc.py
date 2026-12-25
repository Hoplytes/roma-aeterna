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
def pal(x,n,name,mask=None,dith=.022):
    x=x+np.tile(BAY,(H//4,W//4))[:,:,None]*dith
    q=(np.clip(x,0,1)*255).astype(np.uint8)[:,:,::-1]
    im=Image.fromarray(q[::5,::5].copy()).quantize(n,method=Image.Quantize.MEDIANCUT,kmeans=2)
    P=np.array(im.getpalette()[:n*3]).reshape(-1,3).astype(np.float32)
    # table 5 bits -> couleur la plus proche
    l=np.arange(32)*8+4.;c=np.stack(np.meshgrid(l,l,l,indexing='ij'),-1).reshape(-1,3)
    w=np.array([.55,.77,.45]);T=np.concatenate([np.argmin(((c[i:i+4096,None]-P[None])*w)**2 @ np.ones(3),1) for i in range(0,32768,4096)])
    k=q>>3;idx=T[(k[:,:,0].astype(np.int32)<<10)|(k[:,:,1].astype(np.int32)<<5)|k[:,:,2]]
    out=P[idx].astype(np.uint8);tot=0
    for J in range(NY):
        for I in range(NX):
            s=np.s_[J*S:J*S+S,I*S:I*S+S];o=out[s]
            if mask is not None:o=np.dstack([o*mask[s][:,:,None],mask[s].astype(np.uint8)*255])
            Image.fromarray(o).save(O+f'{name}_{I}_{J}.webp',lossless=True,quality=60,method=4);tot+=os.path.getsize(O+f'{name}_{I}_{J}.webp')
    print(name,tot/1e6,'Mo',flush=True);return out
day=big(0);D=pal(look(day,A=AO),200,'d')
gnd=big(2);diff=(np.abs(gnd.astype(int)-day).max(2)>14);diff=cv2.dilate(cv2.morphologyEx(diff.astype(np.uint8),cv2.MORPH_OPEN,np.ones((2,2),np.uint8)),np.ones((3,3),np.uint8))>0
G=look(gnd,False);
pal(G,96,'g',diff);del gnd
n=big(1);x=n.astype(np.float32)/255
hot=np.clip(x-.62,0,1);gl=cv2.GaussianBlur(hot,(0,0),4)*1.6+cv2.GaussianBlur(hot,(0,0),14)*1.6
moon=(day.astype(np.float32)/255)*np.array([.30,.17,.125],np.float32)*AO[:,:,None]
x=np.maximum(x*1.12,0)+moon*.8+gl*np.array([.45,.75,1.],np.float32)
N=pal(look(x*255,sat=1.12),200,'n')
# hauteur (pas de 5 cm) + eau
h=np.clip(np.round((y-20)*20),0,65535).astype(np.uint16);t=0
im=np.dstack([h>>8,h&255,water.astype(np.uint8)*255]).astype(np.uint8)
for J in range(NY):
    for I in range(NX):
        Image.fromarray(im[J*S:J*S+S,I*S:I*S+S]).save(O+f'h_{I}_{J}.webp',lossless=True,quality=60,method=4);t+=os.path.getsize(O+f'h_{I}_{J}.webp')
print('h',t/1e6)
cv2.imwrite('/tmp/ov_d.jpg',cv2.resize(D[:,:,::-1],None,fx=.25,fy=.25,interpolation=cv2.INTER_AREA));cv2.imwrite('/tmp/ov_n.jpg',cv2.resize(N[:,:,::-1],None,fx=.25,fy=.25,interpolation=cv2.INTER_AREA))
Image.fromarray(cv2.resize(D,(1024,640),interpolation=cv2.INTER_AREA)).save(O+'map.webp',quality=82)
Image.fromarray(np.hstack([D[2300:2620,4200:4760],N[2300:2620,4200:4760]])).resize((2240,640),0).save('/tmp/zoom.png')
Image.open(B+'grid.png').convert('RGB').save(O+'grid.webp',lossless=True,quality=70,method=4);print('grid',os.path.getsize(O+'grid.webp')/1e6)
