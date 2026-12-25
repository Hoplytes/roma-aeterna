import numpy as np,json,cv2
from PIL import Image
from skimage.graph import route_through_array
q=.70710678;O='/home/claude/iso/out/data/'
g=np.array(Image.open(O+'grid.webp').convert('RGB'));h=(g[:,:,0]*256.+g[:,:,1])/100;b=g[:,:,2]
def cell(x,z):return int((640-((x+20)-(z+30))*q)*2),int((((x+20)+(z+30))*q+512)*2)
def world(j,i):a=i/2-512;c=640-j/2;return -20+(a+c)*q,-30+(a-c)*q
P=json.load(open('/home/claude/iso/bake/props.json'));ex=P['ex']
wat=((b&2)>0)|((b&8)>0);wat=wat&(h<60)
w=((b&2)>0).astype(np.uint8);wb=cv2.morphologyEx((((b&2)>0)|((b&8)>0)).astype(np.uint8),cv2.MORPH_CLOSE,np.ones((9,9),np.uint8))
n,l,st,_=cv2.connectedComponentsWithStats(wb);k=1+np.argmax(st[1:,4]);wb=(l==k).astype(np.uint8)
for x,y,z,a in ex['boat']:
    for t in range(-18,19,3):
        j,i=cell(x-np.sin(a)*t,z-np.cos(a)*t)
        if 0<=j<2560 and 0<=i<2048:cv2.circle(wb,(i,j),9,0,-1)
s=4;ws=wb[::s,::s];d=cv2.distanceTransform(ws.copy(),cv2.DIST_L2,5)*2 # metres
cost=np.where(d<5,1e4,1+60/np.maximum(d,1)**1.3)
L=[j for j in range(ws.shape[0]) if d[j,1]>4];Rr=[j for j in range(ws.shape[0]) if d[j,-2]>4];print('gauche',L[:2],L[-2:],'droite',Rr[:2],Rr[-2:],ws.shape)
Image.fromarray((np.clip(d*6,0,255)).astype(np.uint8)).save('/tmp/riv.png')
np.save('/tmp/cost.npy',cost)
dw=cv2.distanceTransform(1-wb,cv2.DIST_L2,5)/2
# bouquinistes : parapets des quais hauts
D=json.load(open(O+'data.json'));bq=[];free=(b&19)==16
land=cv2.erode((((b&2)==0)&((b&8)==0)).astype(np.uint8),np.ones((5,5),np.uint8));_,LB,ls,_=cv2.connectedComponentsWithStats(land,connectivity=4);keep=set((1+np.argsort(-ls[1:,4])[:2]).tolist());print('rives',keep,sorted(ls[1:,4])[-5:])
for wk in D['walks']:
    for i in range(0,len(wk)-3,3):
        x,y,z=wk[i:i+3];x2,_,z2=wk[i+3:i+6];n=max(1,int(np.hypot(x2-x,z2-z)/2))
        for t in range(n):
            X=x+(x2-x)*t/n;Z=z+(z2-z)*t/n;best=None
            for a in np.linspace(0,2*np.pi,24,endpoint=False):
                for r in np.arange(1,15,.5):
                    j,i2=cell(X+np.cos(a)*r,Z+np.sin(a)*r)
                    if not(0<=j<2560 and 0<=i2<2048):break
                    if b[j,i2]&12:break
                    if h[j,i2]<y-2.8:
                        if best is None or r<best[0]:best=(r,a)
                        break
            if best and best[0]>1.2 and y>33:
                r,a=best;r-=1.0;X1=X+np.cos(a)*r;Z1=Z+np.sin(a)*r;j,i2=cell(X1,Z1)
                if dw[j,i2]>26:continue
                if not free[j-1:j+2,i2-1:i2+2].all() or LB[j,i2] not in {LB[cell(-95,46)],LB[cell(217,-385)]}:continue
                if all(np.hypot(X1-c[0],Z1-c[2])>4.6 for c in bq):bq.append([round(X1,1),round(float(h[j,i2]),1),round(Z1,1),round(float(np.arctan2(-np.cos(a),-np.sin(a))+0),2)]) # avant (-z) tourne vers l'eau
print('bouquinistes',len(bq))
json.dump(bq,open('/tmp/bq.json','w'))
im=np.stack([np.where(b&1,60,150)]*3,-1).astype(np.uint8);im[(b&2)>0]=(60,110,160)
for x,y,z,a in bq:j,i=cell(x,z);cv2.circle(im,(i,j),6,(220,40,40),-1)
for x,y,z,a in ex['table']:
    j,i=cell(x,z)
    if 0<j<2560 and 0<i<2048:cv2.circle(im,(i,j),4,(240,200,0),-1)
im0=im

# trajets de croisiere
def smooth(p):
    p=np.array(p,float)
    for _ in range(60):p[1:-1]=p[1:-1]*.5+(p[:-2]+p[2:])*.25
    return p
def path(pts):
    o=[]
    for a,c in zip(pts,pts[1:]):r,_=route_through_array(cost,a,c,fully_connected=True,geometric=True);o+=r[(1 if o else 0):]
    o=smooth(o)
    o=o[::6];w=[world(j*4+2,i*4+2) for j,i in o]
    a=np.array(w);A=a[0]+(a[0]-a[2])/np.linalg.norm(a[0]-a[2])*70;B=a[-1]+(a[-1]-a[-3])/np.linalg.norm(a[-1]-a[-3])*70
    return [[round(float(v),1) for v in p] for p in [A,*a,B]]
top=int(np.argmax(d[:,1]*(np.arange(640)<330)));low=int(np.argmax(d[:,1]*(np.arange(640)>340)));re=int(np.argmax(d[:,-2]*(np.arange(640)<180)));rl=int(np.argmax(d[:,-2]*(np.arange(640)>200)))
R1=[path([(top,1),(re,510)]),path([(rl,510),(top,1)]),path([(low,1),(rl,510)])];print([len(r) for r in R1])
free2=free
tb=[e for e in ex['table'] if 20<cell(e[0],e[2])[0]<2540 and 20<cell(e[0],e[2])[1]<2028]
wl=[e[:3] for e in ex['wallace'] if 20<cell(e[0],e[2])[0]<2540 and 20<cell(e[0],e[2])[1]<2028]
A={}
for k,v in P['at'].items():A[k]=[v['w'],v['h'],v['ax'],v['ay'],v['f']]
json.dump({'at':A,'tables':[[round(v,1) if n<3 else v for n,v in enumerate(e)] for e in tb],'book':bq,'boats':R1,'wallace':wl},open(O+'vie.json','w'),separators=(',',':'))
import os;print(os.path.getsize(O+'vie.json'),len(bq),len(tb))
im=Image.open('/home/claude/iso/bake/x_props.png').convert('RGBA').crop((0,0,2048,256))
from PIL import ImageEnhance
def punch(im,c=1.12,s=1.18):a=im.getchannel('A');r=ImageEnhance.Color(im.convert('RGB')).enhance(s);r=ImageEnhance.Brightness(r).enhance(.93);r=ImageEnhance.Contrast(r).enhance(c);r.putalpha(a);return r
punch(im).save(O+'x_props.png');punch(Image.open('/home/claude/iso/bake/x_boat.png').convert('RGBA'),1.05,1.1).save(O+'x_boat.png')
for r in R1:
    for p in r:
        j,i=cell(*p);cv2.circle(im0,(i,j),5,(255,255,255),-1)
Image.fromarray(im0).resize((1024,1280)).save('/tmp/geo.png')
