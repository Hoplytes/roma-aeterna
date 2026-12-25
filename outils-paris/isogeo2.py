import numpy as np,json,cv2,subprocess,os
from PIL import Image
from skimage.graph import route_through_array
q=.70710678;O='/home/claude/iso/out2/data/';B2='/home/claude/iso/bake2/';N=4096
R={'r1':(0,8,0,5),'r2':(0,8,5,8),'r3':(8,16,3,8),'r4':(7,16,0,3)}
g=np.zeros((N,N,3),np.uint8);D={'roads':[],'walks':[],'sp':[],'names':{}};ex={};seen=set()
def add(d):
    for k in('roads','walks'):
        for e in d[k]:
            key=k+json.dumps((e['p'][:6]+e['p'][-3:]+[e['w']]) if k=='roads' else e[:6]+e[-3:]+[len(e)])
            if key not in seen:seen.add(key);D[k].append(e)
    for e in d['sp']:
        key='s'+json.dumps(e)
        if key not in seen:seen.add(key);D['sp'].append(e)
    D['names'].update(d['names'])
def addx(x):
    for k,v in x.items():
        l=ex.setdefault(k,[])
        for e in v:
            key=k+f'{e[0]:.0f}_{e[2]:.0f}_{e[0]*2%2:.0f}'
            if key not in seen:seen.add(key);l.append(e)
for n,(i0,i1,j0,j1) in R.items():
    im=np.array(Image.open(B2+f'grid_{n}.png').convert('RGB'));g[j0*512:j1*512,i0*256:i1*256]=im;d=json.load(open(B2+f'data_{n}.json'));add(d);addx(d['ex'])
g[512:3072,7*256:15*256]=np.array(Image.open('/home/claude/iso/bake/grid.png').convert('RGB'));d=json.load(open('/home/claude/iso/bake/data.json'));add(d);addx(json.load(open('/home/claude/iso/bake/props.json'))['ex'])
def cell(x,z):return int((896-((x+20)-(z+30))*q)*2),int((((x+20)+(z+30))*q+1408)*2)
def world(j,i):a=i/2-1408;c=896-j/2;return -20+(a+c)*q,-30+(a-c)*q
def inn(x,z,m=30):j,i=cell(x,z);return m<=j<N-m and m<=i<N-m
h=(g[:,:,0]*256.+g[:,:,1])/100;b=g[:,:,2]
w=((b&2)>0).astype(np.uint8);c=cv2.morphologyEx(w,cv2.MORPH_CLOSE,np.ones((9,9),np.uint8));b[(c>0)&(w==0)&((b&12)==0)&(h<27.6)]|=2
j,i=cell(-12,-28);g=np.frombuffer(subprocess.run(['/home/claude/tools/flood2'],input=g.tobytes(),env={'S':str(j*N+i)},capture_output=True).stdout,np.uint8).reshape(g.shape).copy();b=g[:,:,2];print('atteignable',((b&16)>0).mean(),'libre',((b&3)==0).mean())
Image.fromarray(g).save(O+'grid.webp',lossless=True,quality=70,method=4)
print({k:len(v) for k,v in D.items()});D['iso']={}
json.dump(D,open(O+'data.json','w'),separators=(',',':'))
wb=cv2.morphologyEx((((b&2)>0)|((b&8)>0)).astype(np.uint8),cv2.MORPH_CLOSE,np.ones((9,9),np.uint8));n,l,s,_=cv2.connectedComponentsWithStats(wb);wb=(l==1+np.argmax(s[1:,4])).astype(np.uint8);dw=cv2.distanceTransform(1-wb,cv2.DIST_L2,5)/2
wc=wb.copy()
for x,y,z,a in ex['boat']:
    for t in range(-18,19,3):
        j,i=cell(x-np.sin(a)*t,z-np.cos(a)*t)
        if 0<=j<N and 0<=i<N:cv2.circle(wc,(i,j),9,0,-1)
ws=wc[::8,::8];d=cv2.distanceTransform(ws,cv2.DIST_L2,5)*4;cost=np.where(d<5,1e4,1+60/np.maximum(d,1)**1.3)
im0=np.stack([np.where(b&1,60,150)]*3,-1).astype(np.uint8);im0[(b&2)>0]=(60,110,160);im0[((b&16)==0)&((b&3)==0)]=(200,170,90)
rL=[k for k in range(512) if d[k,1]>8];rR=[k for k in range(512) if d[k,510]>8];print('bords',rL[:1],rL[-1:],rR)
def runs(l):
    o=[]
    for k in l:
        if o and k-o[-1][-1]<3:o[-1].append(k)
        else:o.append([k])
    return [max(r,key=lambda k:0) if 0 else r[len(r)//2] for r in o]
A,Bb=runs(rL),runs(rR);print(A,Bb)
def path(pts):
    o=[]
    for a,c in zip(pts,pts[1:]):r,_=route_through_array(cost,a,c,fully_connected=True,geometric=True);o+=r[(1 if o else 0):]
    p=np.array(o,float)
    for _ in range(25):p[1:-1]=p[1:-1]*.5+(p[:-2]+p[2:])*.25
    p=p[::3];a=np.array([world(j*8+4,i*8+4) for j,i in p]);S=a[0]+(a[0]-a[2])/np.linalg.norm(a[0]-a[2])*80;E=a[-1]+(a[-1]-a[-3])/np.linalg.norm(a[-1]-a[-3])*80;return [[round(float(v),1) for v in k] for k in [S,*a,E]]
def pt(x,z):j,i=cell(x,z);return j//8,i//8
nord=pt(40,-330);sud=pt(-60,10);L0=(A[0],1);Rh=(Bb[0],510);Rl=(Bb[-1],510)
RT=[path([L0,nord,Rh]),path([Rl,nord,L0]),path([L0,sud,Rl])]
old=json.load(open('/home/claude/iso/out/data/vie.json'))
land=cv2.erode((((b&2)==0)&((b&8)==0)).astype(np.uint8),np.ones((5,5),np.uint8));_,LB=cv2.connectedComponents(land,connectivity=4);keep={LB[cell(-95,46)],LB[cell(217,-385)]};free=(b&19)==16;bq=[]
for wk in D['walks']:
    for i in range(0,len(wk)-3,3):
        x,y,z=wk[i:i+3];x2,_,z2=wk[i+3:i+6]
        if y<32.5 or not inn(x,z,40):continue
        jj,ii=cell(x,z)
        if dw[jj,ii]>40:continue
        for t in range(max(1,int(np.hypot(x2-x,z2-z)/2))):
            n=max(1,int(np.hypot(x2-x,z2-z)/2));X=x+(x2-x)*t/n;Z=z+(z2-z)*t/n;best=None
            for a in np.linspace(0,2*np.pi,24,endpoint=False):
                for r in np.arange(1,15,.5):
                    j,i2=cell(X+np.cos(a)*r,Z+np.sin(a)*r)
                    if not(0<=j<N and 0<=i2<N) or b[j,i2]&12:break
                    if h[j,i2]<y-2.8:
                        if best is None or r<best[0]:best=(r,a)
                        break
            if best and best[0]>1.2:
                r,a=best;r-=1;X1=X+np.cos(a)*r;Z1=Z+np.sin(a)*r;j,i2=cell(X1,Z1)
                if dw[j,i2]>26 or not free[j-1:j+2,i2-1:i2+2].all() or LB[j,i2] not in keep:continue
                if all(np.hypot(X1-c[0],Z1-c[2])>4.6 for c in bq[-60:]):bq.append([round(X1,1),round(float(h[j,i2]),1),round(Z1,1),round(float(np.arctan2(-np.cos(a),-np.sin(a))),2)])
tb=[[round(v,1) if n<3 else v for n,v in enumerate(e)] for e in ex['table'] if inn(e[0],e[2])]
json.dump({'at':old['at'],'tables':tb,'book':bq,'boats':RT,'wallace':[e[:3] for e in ex['wallace'] if inn(e[0],e[2])]},open(O+'vie.json','w'),separators=(',',':'));print('tables',len(tb),'bouq',len(bq),[len(r) for r in RT],{f:os.path.getsize(O+f) for f in('vie.json','data.json','grid.webp')})
for k in('metroA','metroB'):
    for e in ex[k]:
        if inn(e[0],e[2]):j,i=cell(e[0],e[2]);print(k,[round(v) for v in e[:3]],'px',i//4,j//4)
for r in RT:
    for p in r:j,i=cell(*p);cv2.circle(im0,(i,j),8,(255,255,255),-1)
for x,y,z,a in bq:j,i=cell(x,z);cv2.circle(im0,(i,j),8,(220,40,40),-1)
for k in('metroA','metroB'):
    for e in ex[k]:j,i=cell(e[0],e[2]);cv2.circle(im0,(i,j),14,(255,0,255),-1)
Image.fromarray(im0).resize((1024,1024)).save('/tmp/geo2.png')
