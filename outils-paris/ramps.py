import numpy as np,cv2,json,io,os,struct,subprocess
from PIL import Image
q=.70710678;O='/home/claude/iso/out2/data/';N=4096;OX,OY=11264,3584
g=np.array(Image.open(O+'grid.webp').convert('RGB'));h=(g[:,:,0]*256.+g[:,:,1])/100;b=g[:,:,2]
m=(((b&8)>0)&((b&16)==0)).astype(np.uint8);n,l,s,c=cv2.connectedComponentsWithStats(m)
tiles={}
def split(p):
    B=open(p,'rb').read();o=[];i=0
    while i<len(B):k=struct.unpack('<I',B[i+4:i+8])[0]+8;o.append(np.array(Image.open(io.BytesIO(B[i:i+k])).convert('RGBA')));i+=k
    return o
def tile(i,j):
    if (i,j) not in tiles:tiles[i,j]=split(O+f'c{i}_{j}.webp')
    return tiles[i,j]
def px(x,y):  # pixel plein cadre
    i,j=x>>10,y>>10;return tile(i,j),y&1023,x&1023
rng=np.random.default_rng(3);R=[]
for k in range(1,n):
    if s[k,4]<400:continue
    ys,xs=np.where(l==k);p=np.stack([xs,ys],1).astype(float);mu=p.mean(0);u=np.linalg.svd(p-mu,full_matrices=False)[2][0];w=np.array([-u[1],u[0]]);T=(p-mu)@u;V=(p-mu)@w
    for sg in(-1,1):
        U=u*sg;L=(T*sg).max();P=lambda t,v=0:(int(round(mu[1]+U[1]*t+w[1]*v)),int(round(mu[0]+U[0]*t+w[0]*v)))
        pr=lambda t:np.median([h[P(t,v)] for v in(-6,-3,0,3,6)])
        t0=L-3;ref=pr(L*.55)
        while pr(t0)<ref-1.6 and t0>L*.6:t0-=1
        t1=L+4
        while t1<L+90 and not(all(abs(pr(t1+d)-pr(t1))<.35 for d in(4,8,12)) and pr(t1)>33):t1+=1
        
        if pr(t0)<pr(t1)-1.5:
            while pr(t0)<pr(t1)-.4 and t0>-L*.8:t0-=1
        near=(T*sg>L-30);half=np.percentile(np.abs(V[near]-np.median(V[near])),96)-1;vm=np.median(V[near]);h0,h1=pr(t0),pr(t1);print('rampe',k,sg,'de',round(h0,1),'a',round(h1,1),'longueur',(t1-t0)/2,'m demi-largeur',half/2);R.append((mu,U,w,vm,half,t0,t1,h0,h1))
# couleurs relevees sur le tablier
for mu,U,w,vm,half,t0,t1,h0,h1 in R:
    st=.22;ts=np.arange(t0,t1+st,st);vs=np.arange(-half,half+st,st);f=lambda t:h0+(h1-h0)*(lambda e:e*e*(3-2*e))(np.clip((t-t0)/(t1-t0),0,1))
    TT,VV=np.meshgrid(ts,vs,indexing='ij');X=mu[0]+U[0]*TT+w[0]*(VV+vm);Y=mu[1]+U[1]*TT+w[1]*(VV+vm);H=f(TT);a=X/2-1408;cc=896-Y/2
    bord=(np.abs(VV)>half-5.5)
    # murs lateraux d'abord : du sol a la rampe
    G0=h[np.clip(np.round(Y).astype(int),0,N-1),np.clip(np.round(X).astype(int),0,N-1)]
    def pose(A,C,HH,col,noc):
        P1=np.floor(OX+8*A).astype(int);P2=np.floor(OY-8*(C*.5+(HH-34)*.8660254)).astype(int)
        for x,y,z,cd,cn in zip(P1.ravel(),P2.ravel(),HH.ravel(),col.reshape(-1,3),noc.reshape(-1,3)):
            t,r,qx=px(x,y);yy=(int(t[3][r,qx,0])*256+int(t[3][r,qx,1]))*.05+20
            if yy>z+2.2:  # un arbre ou un immeuble passe devant
                if t[2][r,qx,3]:t[2][r,qx,:3]=cd
                continue
            t[0][r,qx,:3]=cd;t[1][r,qx,:3]=cn;t[2][r,qx]=(0,0,0,0);v=int(round((z-20)*20));t[3][r,qx]=(v>>8,v&255,0,255)
    for e in(0,-1):
        for dz in np.arange(0,1,.02):
            HH=G0[:,e]+(H[:,e]-G0[:,e])*dz;ok=H[:,e]-G0[:,e]>.4
            if ok.any():
                br=(np.floor(HH[ok]*2.2)%2);cd=np.array([196,176,138])-br[:,None]*14+rng.integers(-6,6,(ok.sum(),1));pose(a[ok,e],cc[ok,e],HH[ok],cd.clip(0,255).astype(np.uint8),(cd*[.42,.36,.36]).astype(np.uint8))
    cd=np.where(bord[:,:,None],np.array([182,172,154]),np.array([92,86,84]))+rng.integers(-5,6,TT.shape+(1,));arete=(np.abs(np.abs(VV)-(half-5.5))<.35)|(np.abs(VV)>half-.4);cd=np.where(arete[:,:,None],np.array([214,204,184]),cd);pose(a,cc,H,cd.clip(0,255).astype(np.uint8),(cd*[.40,.36,.42]).astype(np.uint8))
    for y,x,z in zip(np.round(Y).astype(int).ravel(),np.round(X).astype(int).ravel(),H.ravel()):v=int(round(z*100));g[y,x,0]=v>>8;g[y,x,1]=v&255;g[y,x,2]=(int(g[y,x,2])&252)|12
b=g[:,:,2];b&=np.uint8(239)
def cell(x,z):return int((896-((x+20)-(z+30))*q)*2),int((((x+20)+(z+30))*q+1408)*2)
j,i=cell(-12,-28);g=np.frombuffer(subprocess.run(['./flood2'],input=g.tobytes(),env={'S':str(j*N+i)},capture_output=True).stdout,np.uint8).reshape(g.shape).copy();h=(g[:,:,0]*256.+g[:,:,1])/100;b=g[:,:,2]
m=(((b&8)>0)&((b&16)==0)).astype(np.uint8);n,l,s,c=cv2.connectedComponentsWithStats(m);print('ponts encore coupes',[x.tolist() for x in s[1:] if x[4]>400])
Image.fromarray(g).save(O+'grid.webp',lossless=True,quality=70,method=4)
def enc(a):o=io.BytesIO();Image.fromarray(a).save(o,'WEBP',lossless=True,quality=75,method=4,exact=True);return o.getvalue()
for (i,j),t in tiles.items():open(O+f'c{i}_{j}.webp','wb').write(enc(t[0][:,:,:3])+enc(t[1][:,:,:3])+enc(t[2])+enc(t[3][:,:,:3]))
print('tuiles',sorted(tiles))
D=json.load(open(O+'data.json'));nb=0
for arr in [r['p'] for r in D['roads']]+D['walks']:
    for k in range(0,len(arr),3):
        jj,ii=cell(arr[k],arr[k+2])
        if 0<=jj<N and 0<=ii<N and b[jj,ii]&8 and abs(h[jj,ii]-arr[k+1])>.25 and h[jj,ii]>33:arr[k+1]=round(float(h[jj,ii]),1);nb+=1
json.dump(D,open(O+'data.json','w'),separators=(',',':'));print('points recales',nb)
