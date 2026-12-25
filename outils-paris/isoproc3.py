# traitement par tuile (16x8), palettes communes
import numpy as np,cv2,json,os,sys,io,glob
from PIL import Image
from concurrent.futures import ProcessPoolExecutor
cv2.setNumThreads(1)
A='/home/claude/iso/bake/';B='/home/claude/iso/bake2/';O='/home/claude/iso/out2/data/';os.makedirs(O,exist_ok=True)
NX,NY,S,P,OY=16,8,1024,64,3584
def src(m,i,j):
    f=A+f'c{m}_{i-7}_{j-1}.png' if 7<=i<15 and 1<=j<6 else B+f'c{m}_{i}_{j}.png'
    return cv2.imread(f)[:,:,:3]
def pad(m,i,j,near=False):
    o=np.zeros((S+2*P,S+2*P,3),np.uint8);ok=np.zeros(o.shape[:2],bool)
    for dj in(-1,0,1):
        for di in(-1,0,1):
            a,b=i+di,j+dj
            if not(0<=a<NX and 0<=b<NY):continue
            t=src(m,a,b);ys=slice(max(0,P+dj*S),min(S+2*P,P+dj*S+S));xs=slice(max(0,P+di*S),min(S+2*P,P+di*S+S));o[ys,xs]=t[ys.start-P-dj*S:ys.stop-P-dj*S,xs.start-P-di*S:xs.stop-P-di*S];ok[ys,xs]=True
    if not ok.all():
        r=np.where(ok.any(1))[0];c=np.where(ok.any(0))[0];o=cv2.copyMakeBorder(o[r[0]:r[-1]+1,c[0]:c[-1]+1],r[0],S+2*P-1-r[-1],c[0],S+2*P-1-c[-1],cv2.BORDER_REPLICATE)
    return o
BAY=np.array([[0,8,2,10],[12,4,14,6],[3,11,1,9],[15,7,13,5]],np.float32)/16-.47;BA=np.tile(BAY,(S//4,S//4))[:,:,None]*.022
W_=np.array([.11,.59,.3],np.float32)
def look(x,sat):
    g=x@W_;x=g[:,:,None]+(x-g[:,:,None])*sat;return np.clip(x+(x-cv2.GaussianBlur(x,(0,0),1.1))*.7,0,1)
def height(d,j):
    d=d.astype(np.uint32);d=(d[:,:,2]<<16|d[:,:,1]<<8|d[:,:,0]).astype(np.float64)/16777215;f=(1+d*8999-4000).astype(np.float32)
    v=((OY-(np.arange(-P,S+P)+j*S+.5))/8).astype(np.float32)[:,None];y=34+v*.8660254-f*.5;bad=d>.9999;y[bad]=26.8;return y,(v*.8660254-(y-34))/.5
def prep(i,j):
    y,f=height(pad(3,i,j),j);water=cv2.morphologyEx((np.abs(y-26.8)<.05).astype(np.uint8),cv2.MORPH_OPEN,np.ones((3,3),np.uint8))>0
    nb=[np.roll(f,1,0),np.roll(f,-1,0),np.roll(f,1,1),np.roll(f,-1,1)];e=np.clip((np.max([n-f for n in nb],0)-2.2)/3,0,1);c=np.clip((np.max([f-n for n in nb],0)-1.5)/3,0,1);r=np.zeros_like(y)
    for k,w in((9,.5),(41,.5)):r+=w*np.clip((cv2.blur(y,(k,k))-y)/(k*.22),0,1)
    ao=1-.42*r;ao[water]=1;ed=(1-.34*e-.24*c)[:,:,None];day=pad(0,i,j);x=day.astype(np.float32)/255
    D=look(x*ao[:,:,None]**np.array([.8,.95,1.05],np.float32)*ed,1.16)[P:-P,P:-P]
    n=pad(1,i,j).astype(np.float32)/255;hot=np.clip(n-.62,0,1);q=cv2.resize(hot,None,fx=.25,fy=.25,interpolation=cv2.INTER_AREA);g=cv2.resize(cv2.GaussianBlur(q,(0,0),1)*1.6+cv2.GaussianBlur(q,(0,0),3.5)*1.6,(n.shape[1],n.shape[0]))
    n=n*1.12+x*np.array([.30,.17,.125],np.float32)*ao[:,:,None]*.8+g*np.array([.45,.75,1.],np.float32);N=look(np.clip(n,0,1)*ed,1.12)[P:-P,P:-P]
    gd=src(2,i,j);dd=day[P:-P,P:-P];m=(np.abs(gd.astype(int)-dd).max(2)>14).astype(np.uint8);m=cv2.dilate(cv2.morphologyEx(m,cv2.MORPH_OPEN,np.ones((2,2),np.uint8)),np.ones((3,3),np.uint8));G=look(gd.astype(np.float32)/255,1.16)
    q8=lambda x:(np.clip(x+BA,0,1)*255).astype(np.uint8)[:,:,::-1]
    y=y[P:-P,P:-P];w=water[P:-P,P:-P];tr=dd.max(2)
    # trous et nappes d'eau mal placees
    d8=dd[:,:,::-1].astype(int);v=(y<27.4)&(tr<30);t=(y>26.85)&(y<30.5)&(d8[:,:,1]>d8[:,:,0]+30)&(d8[:,:,2]>d8[:,:,0]+30)&(np.abs(d8[:,:,1]-d8[:,:,2])<24);t=cv2.morphologyEx(t.astype(np.uint8),cv2.MORPH_OPEN,np.ones((9,9),np.uint8))>0;z=cv2.dilate(cv2.morphologyEx((v|t).astype(np.uint8),cv2.MORPH_OPEN,np.ones((3,3),np.uint8)),np.ones((3,3),np.uint8))>0;z&=y<31;w=w|z;y=np.where(z,26.8,y)
    return q8(D),q8(N),q8(G),m,y,w
def lut(px,n):
    im=Image.fromarray(px).quantize(n,method=Image.Quantize.MEDIANCUT,kmeans=2);Pl=np.array(im.getpalette()[:n*3]).reshape(-1,3).astype(np.float32);l=np.arange(32)*8+4.;c=np.stack(np.meshgrid(l,l,l,indexing='ij'),-1).reshape(-1,3);w=np.array([.55,.77,.45])
    return Pl[np.concatenate([np.argmin(((c[i:i+2048,None]-Pl[None])*w)**2@np.ones(3),1) for i in range(0,32768,2048)])].astype(np.uint8)
def ap(L,q):k=(q>>3).astype(np.int32);return L[(k[:,:,0]<<10)|(k[:,:,1]<<5)|k[:,:,2]]
def enc(a):o=io.BytesIO();Image.fromarray(a).save(o,'WEBP',lossless=True,quality=75,method=4);return o.getvalue()
def sample(a):
    d,n,g,m,_,_=prep(*a);return d[::9,::9],n[::9,::9],g[::9,::9]
def run(a):
    (i,j),L=a;d,n,g,m,y,w=prep(i,j);h=np.clip(np.round((y-20)*20),0,65535).astype(np.uint16)
    D=ap(L[0],d);b=enc(D)+enc(ap(L[1],n))+enc(np.dstack([ap(L[2],g)*m[:,:,None],m*255]))+enc(np.dstack([h>>8,h&255,w.astype(np.uint8)*255]).astype(np.uint8))
    open(O+f'c{i}_{j}.webp','wb').write(b);return i,j,len(b),cv2.resize(D,(128,128),interpolation=cv2.INTER_AREA)
if __name__=='__main__':
    al=[(i,j) for j in range(NY) for i in range(NX)]
    with ProcessPoolExecutor(2) as ex:
        s=list(ex.map(sample,al[::5]));L=[lut(np.vstack([x[k] for x in s]),n) for k,n in((0,220),(1,220),(2,96))];print('palettes',flush=True);M=np.zeros((1024,2048,3),np.uint8);tot=0
        for i,j,n,t in ex.map(run,[(a,L) for a in al]):M[j*128:j*128+128,i*128:i*128+128]=t;tot+=n
        Image.fromarray(M).save(O+'map.webp',quality=82);print('total',tot/1e6)
