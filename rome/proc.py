# passage en pixel art : aplats propres, arêtes éclairées, contours colorés, palettes communes
import numpy as np,cv2,os,sys,io,struct
from PIL import Image
from concurrent.futures import ProcessPoolExecutor
cv2.setNumThreads(1);B='/home/claude/rome/bake/';O='/home/claude/rome/out/monde/';NX,NY,S,P,OY,PX=9,6,1024,64,3700,20;C3=.8660254
W_=np.array([.3,.59,.11],np.float32);BAY=np.array([[0,8,2,10],[12,4,14,6],[3,11,1,9],[15,7,13,5]],np.float32)/16-.47;BA=np.tile(BAY,(S//4,S//4))[:,:,None]*.009
def src(q,i,j):return np.fromfile(B+f'{q}_{i}_{j}',np.uint8).reshape(S,S,4)[::-1]
def pad(q,i,j):
    if i in(56,57):
        t=np.hstack([src(q,56,0),src(q,57,0)]);t=cv2.copyMakeBorder(t,P,P,P,P,cv2.BORDER_REPLICATE);return t[:,(i-56)*S:(i-56)*S+S+2*P]
    if i>=40:return cv2.copyMakeBorder(src(q,i,j),P,P,P,P,cv2.BORDER_REPLICATE)
    o=np.zeros((S+2*P,S+2*P,4),np.uint8);x=np.zeros((S*3 if 0 else 1,1));ok=np.zeros(o.shape[:2],bool)
    for dj in(-1,0,1):
        for di in(-1,0,1):
            a,b=i+di,j+dj
            if not(0<=a<NX and 0<=b<NY):continue
            t=src(q,a,b);ys=slice(max(0,P+dj*S),min(S+2*P,P+dj*S+S));xs=slice(max(0,P+di*S),min(S+2*P,P+di*S+S));o[ys,xs]=t[ys.start-P-dj*S:ys.stop-P-dj*S,xs.start-P-di*S:xs.stop-P-di*S];ok[ys,xs]=True
    if not ok.all():
        r=np.where(ok.any(1))[0];c=np.where(ok.any(0))[0];o=cv2.copyMakeBorder(o[r[0]:r[-1]+1,c[0]:c[-1]+1],r[0],S+2*P-1-r[-1],c[0],S+2*P-1-c[-1],cv2.BORDER_REPLICATE)
    return o
def lisse(u,veg):
    b=cv2.bilateralFilter(u,5,22,2.0);f=u.astype(np.float32);g=b.astype(np.float32);k=np.where(veg,.75,.42)[:,:,None].astype(np.float32);return (g+(f-g)*k)/255
v3=lambda r,g,b:np.array([r,g,b],np.float32)
def prep(i,j):
    ded=i>=40;d=pad('id',i,j);mat=d[:,:,3];y=(d[:,:,0]*256.+d[:,:,1]).astype(np.float32)/200-20;vide=mat==0
    v=((OY-(np.arange(-P,S+P)+j*S+.5))/PX).astype(np.float32)[:,None];f=(v*C3-y)*2
    wat=(mat==11)|(mat==18);chu=mat==12;veg=mat==6;neo=(mat>=32)&(mat<64)
    up,dn,le,ri=np.roll(f,1,0),np.roll(f,-1,0),np.roll(f,1,1),np.roll(f,-1,1)
    haut=np.clip((up-f-1.1)/1.6,0,1);gau=np.clip((le-f-1.1)/1.6,0,1);der=np.clip((f-np.minimum(np.minimum(up,dn),np.minimum(le,ri))-1.1)/2.0,0,1)
    for a in(haut,gau,der):a[wat|chu|neo]*=.0 if a is not der else .35
    haut=np.where(veg,haut*.35,haut);gau=np.where(veg,gau*.2,gau);der=np.where(veg,der*.8,der);sil=np.clip((f-np.roll(veg,1,0)*0-np.minimum(up,le)-.35)/.8,0,1)*veg*.5
    r=np.zeros_like(y);y2=np.where(vide,cv2.blur(y,(3,3)),y)
    for k,w in((15,.4),(41,.32),(119,.28)):r+=w*np.clip((cv2.blur(y2,(k,k))-y2)/(k*.087),0,1)
    ao=1-.14*r;ao[wat|neo]=1;ao=np.where(veg,ao*.5+.5,ao);net=(1-cv2.dilate((der>.08).astype(np.uint8),np.ones((3,3),np.uint8)).astype(np.float32))[:,:,None]
    rel=(1+.26*haut+.13*gau)[:,:,None];m=np.zeros_like(der)[:,:,None]
    def fait(u,cont,oc,ac,ton):
        x=lisse(u[:,:,:3],veg);x=x*ao[:,:,None]**np.array(ac,np.float32)*rel;x=x*(1-m*(1-np.array(oc,np.float32)));l=(x@W_)[:,:,None];x=l+(x-l)*ton[0];s=np.clip(l,0,1);x=x*(ton[1]+(ton[2]-ton[1])*s);x=np.clip(x,0,1.15);x=x+(x-.5)*cont*(1-np.abs(2*np.clip(x,0,1)-1));b=cv2.GaussianBlur(x,(0,0),.9);return np.clip(x+(x-b)*.35*net,0,1)
    c=np.s_[P:-P,P:-P];n=pad('nuit',i,j)
    if ded:N=fait(n,.10,(.55,.45,.55),(1,1,.9),(1.14,v3(1.0,.98,1.06),v3(1.03,1.0,.99)));D=Q=N;ref=n
    else:
        ref=pad('jour',i,j);D=fait(ref,.20,(.50,.52,.66),(1.05,.95,.8),(1.12,v3(.93,.98,1.14),v3(1.15,1.06,.90)));Q=fait(pad('soir',i,j),.12,(.55,.50,.72),(1,1,.75),(1.06,v3(.98,1.0,1.14),v3(1.05,1.0,.92)));N=fait(n,.12,(.5,.55,.7),(1,1,.9),(1.12,v3(.64,.82,1.02),v3(1.0,.74,.50)))
    gd=src('sol',i,j)[:,:,:3];dc=n[c][:,:,:3];g=(np.abs(gd.astype(int)-dc).max(2)>9).astype(np.uint8);g=cv2.dilate(cv2.morphologyEx(g,cv2.MORPH_OPEN,np.ones((2,2),np.uint8)),np.ones((3,3),np.uint8));G=lisse(gd,np.zeros((S,S),bool))
    q8=lambda x:(np.clip(x+BA,0,1)*255).astype(np.uint8)
    if i==60:
        X,Y=np.meshgrid(np.arange(S)+.5,np.arange(S)+.5);e=np.minimum(np.minimum(X,S-X),np.minimum(Y,S-Y));k=np.clip((e-18)/150,0,1);k=np.clip(k*k*(3-2*k)+BA[:,:,0]*9,0,1)[:,:,None]*1.;vd=np.array([5,3,13],np.float32)/255;N=N.copy();N[c]=vd+(N[c]-vd)*k;D=Q=N;G=vd+(G-vd)*k
    return q8(D[c]),q8(Q[c]),q8(N[c]),q8(G),g,y[c],np.where(wat[c],160+(d[:,:,2][c]*.37).astype(int),np.where(chu[c],128,np.where(neo[c],np.where(mat[c]<48,64+mat[c],np.where(mat[c]<56,64+mat[c],120)),0))).astype(np.uint8),(veg[c]*64).astype(np.uint8)
def lut(px,n):
    im=Image.fromarray(px).quantize(n,method=Image.Quantize.MEDIANCUT,kmeans=2);Pl=np.array(im.getpalette()[:n*3]).reshape(-1,3).astype(np.float32);l=np.arange(32)*8+4.;c=np.stack(np.meshgrid(l,l,l,indexing='ij'),-1).reshape(-1,3);w=np.array([.55,.77,.45])
    return Pl[np.concatenate([np.argmin(((c[i:i+2048,None]-Pl[None])*w)**2@np.ones(3),1) for i in range(0,32768,2048)])].astype(np.uint8)
def ap(L,q):k=(q>>3).astype(np.int32);return L[(k[:,:,0]<<10)|(k[:,:,1]<<5)|k[:,:,2]]
def enc(a):o=io.BytesIO();Image.fromarray(a).save(o,'WEBP',lossless=True,quality=70,method=4);return o.getvalue()
def sample(a):d,s,n,g,_,_,_,_=prep(*a);return d[::7,::7].reshape(-1,1,3),s[::7,::7].reshape(-1,1,3),n[::7,::7].reshape(-1,1,3),g[::9,::9].reshape(-1,1,3)
NOMS=['phosphore','nouilles','atelier','planque','coeur','sommet','banque','pantheon','hypogee','taverne','insula','metro','cachots','cinema','gare']
def moy(x):return cv2.GaussianBlur(cv2.resize(x,(64,64),interpolation=cv2.INTER_AREA).astype(np.float32),(0,0),1.1)
def lumi(D,Q,N,neo):
    a,b,c=moy(D),moy(Q),moy(np.where(neo[:,:,None],(N*.55).astype(np.uint8),N));ni=np.clip((c+5)/(a*.62+26)*1.05,0,1.6)/1.6;so=np.clip((b+6)/(a+14)*1.15,.26,1.7)/1.7;l=a.mean(2);sl=(b[:,:,0]-b[:,:,2])/(b.mean(2)+1);z=np.dstack([np.clip((l-60)/60,0,1),np.clip((sl-.1)*2.6,0,1),np.zeros((64,64))]);return (np.hstack([ni,so,z])*255).astype(np.uint8)
def run(a):
    (i,j),L=a;d,s,n,g,m,y,w,veg=prep(i,j);h=np.clip(np.round((y+20)*200),0,65535).astype(np.uint16);D,Q,N=ap(L[0],d),ap(L[1],s),ap(L[2],n);G=np.dstack([ap(L[3],g)*m[:,:,None],m*255]);w=np.maximum(w,veg*(w==0))
    nom=f'c{i}_{j}.webp' if i<40 else f'int_{NOMS[(i-40)//4]}{"_b" if i%4 else ""}.webp';b=enc(N)+enc(G)+enc(np.dstack([h>>8,h&255,w]).astype(np.uint8))+enc(lumi(D,Q,N,(w>=96)&(w<121)))
    if i<40:b+=enc(D)+enc(Q)
    open(O+nom,'wb').write(b);return i,j,len(b),cv2.resize(D if i<40 else N,(256,256),interpolation=cv2.INTER_AREA)
def fin():
    g=np.fromfile(B+'grille',np.uint8).reshape(1004,960,3);Image.fromarray(g).save(O+'grille.webp',lossless=True)
    import shutil;shutil.copy(B+'monde.json',O+'monde.json');h=np.fromfile(B+'herbes.bin',np.uint8);u=np.concatenate([np.array([len(h)&255,len(h)>>8&255,len(h)>>16],np.uint8),h]);k=-(-len(u)//(512*3));u=np.pad(u,(0,k*512*3-len(u)));Image.fromarray(u.reshape(k,512,3)).save(O+'herbes.webp',lossless=True)
if __name__=='__main__':
    if sys.argv[1:2]==['fin']:fin();sys.exit()
    al=[(i,j) for j in range(NY) for i in range(NX)];ro=[(40+4*k,0) for k in range(6)]+[(57,0)]
    if sys.argv[1:2]==['pieces']: # nouvelles pièces seulement : une palette par groupe de trois
        with ProcessPoolExecutor(2) as ex:
            for g in range(3):
                grp=[(64+4*(g*3+k),0) for k in range(3)];s=list(ex.map(sample,grp));L=[lut(np.vstack([x[k] for x in s]),n) for k,n in((0,253),(1,253),(2,254),(3,220))]
                for i,j,n,t in ex.map(run,[(a,L) for a in grp]):print(NOMS[(i-40)//4],n)
        import shutil;shutil.copy(B+'monde.json',O+'monde.json');sys.exit()
    if sys.argv[1:2]==['test']:
        o=[]
        for a in[tuple(map(int,x.split(','))) for x in sys.argv[2:]]:d,s,n,*_=prep(*a);o.append(np.hstack([x[200:840,100:740] for x in(d,s,n)]))
        Image.fromarray(np.vstack(o)).save('/tmp/t4.png');sys.exit()
    with ProcessPoolExecutor(2) as ex:
        T=0;M=np.zeros((1365,2048,3),np.uint8);import cv2 as cv
        for grp in(al,ro):
            s=list(ex.map(sample,grp[::2] if grp is al else grp));L=[lut(np.vstack([x[k] for x in s]),n) for k,n in((0,253),(1,253),(2,254),(3,220))]
            for i,j,n,t in ex.map(run,[(a,L) for a in grp]):
                T+=n
                if i<40:e=2048/9;y0,y1,x0,x1=round(j*e),min(1365,round(j*e+e)),round(i*e),round(i*e+e);M[y0:y1,x0:x1]=cv.resize(t,(x1-x0,y1-y0),interpolation=cv.INTER_AREA)
        print('total Mo',T/1e6)
    M=np.clip(((M/255.)**1.0)*255*1.0,0,255).astype(np.uint8);Image.fromarray(M).save(O+'map.webp',quality=88)
    fin()
