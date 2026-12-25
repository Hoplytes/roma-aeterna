# version 2 du traitement : aplats propres, arêtes éclairées, contours colorés, couches jour / soir / nuit
import numpy as np,cv2,json,os,sys,io,struct
from PIL import Image
from concurrent.futures import ProcessPoolExecutor
import isoproc3 as P3
from isoproc3 import NX,NY,S,P,OY,A,B,enc,ap,lut,W_
cv2.setNumThreads(1)
B5='/home/claude/iso/bake5/';O='/home/claude/iso/out3/data/';O2='/home/claude/iso/out2/data/'
def src(t,i,j):
    if t in('n','z'):
        m={'n':1,'z':3}[t];return cv2.imread(A+f'c{m}_{i-7}_{j-1}.png' if 7<=i<15 and 1<=j<6 else B+f'c{m}_{i}_{j}.png')[:,:,:3]
    return cv2.imread(B5+f'{t}_{i}_{j}.png')[:,:,:3]
def pad(t,i,j):
    P3.src=lambda m,a,b:src(t,a,b);return P3.pad(0,i,j)
def lisse(u,veg):
    b=cv2.bilateralFilter(u,5,26,2.2);b=cv2.bilateralFilter(b,5,20,2);f=u.astype(np.float32);g=b.astype(np.float32);k=np.where(veg,.62,.28)[:,:,None].astype(np.float32);return (g+(f-g)*k)/255
def prep(i,j,soir=True):
    y,f=P3.height(pad('z',i,j),j);wat=cv2.morphologyEx((np.abs(y-26.8)<.05).astype(np.uint8),cv2.MORPH_OPEN,np.ones((3,3),np.uint8))>0
    up,dn,le,ri=np.roll(f,1,0),np.roll(f,-1,0),np.roll(f,1,1),np.roll(f,-1,1)
    # bord du volume le plus proche : arete eclairee (haut, gauche) ; pixel juste derriere : contour
    haut=np.clip((up-f-1.6)/2,0,1);gau=np.clip((le-f-1.6)/2,0,1);der=np.clip((f-np.minimum(np.minimum(up,dn),np.minimum(le,ri))-1.6)/2.6,0,1)
    dy=np.roll(y,1,0)-y;mur=(dy>.12)&(dy<.17);plat=np.abs(dy)<.1;corn=(np.roll(mur,-1,0)|np.roll(mur,-2,0))&~mur&(y>36.5)&(der<.2);corn=corn.astype(np.float32)
    r=np.zeros_like(y)
    for k,w in((7,.4),(19,.3),(55,.3)):r+=w*np.clip((cv2.blur(y,(k,k))-y)/(k*.22),0,1)
    ao=1-.44*r;ao[wat]=1;day=pad('d',i,j);d8=day.astype(int);veg=(d8[:,:,1]>d8[:,:,2]*1.03)&(d8[:,:,1]>d8[:,:,0]*1.25)
    vd=cv2.blur(veg.astype(np.float32),(7,7));bv=vd>.22;bord=np.maximum(np.maximum(up,dn),np.maximum(le,ri))-f>1.2;trou=(vd>.06)&~veg&(bord|(vd>.45))&(y>30.5);haut=np.where(bv,haut*.12,haut);gau=np.where(bv,0,gau);corn=np.where(bv,0,corn);der=np.where(bv,der*.55,der)
    net=(1-cv2.dilate(((der>.08)|(bv&(vd<.9))).astype(np.uint8),np.ones((5,5),np.uint8)).astype(np.float32))[:,:,None]
    rel=(1+.30*haut+.16*gau+.13*corn)[:,:,None]
    def fait(u,cont,oc,ac,ton):
        if trou.any():
            vf=veg.astype(np.float32);md=cv2.blur(u.astype(np.float32)*vf[:,:,None],(5,5))/np.maximum(cv2.blur(vf,(5,5)),.02)[:,:,None];md[cv2.blur(vf,(5,5))<.03]=40;u=u.copy();u[trou]=np.clip(md[trou]*.78,0,255).astype(np.uint8)
        x=lisse(u,veg);x=x*ao[:,:,None]**np.array(ac,np.float32);x=x*rel;x=x*(1-der[:,:,None]*(1-np.array(oc,np.float32)))
        l=x@W_;c=l[:,:,None];x=c+(x-c)*ton[0];s=np.clip(l,0,1)[:,:,None];x=x*(ton[1]+(ton[2]-ton[1])*s)  # ombres froides, lumieres chaudes
        x=np.clip(x,0,1.2);x=x+(x-.5)*cont*(1-np.abs(2*np.clip(x,0,1)-1));b=cv2.GaussianBlur(x,(0,0),.9);return np.clip(x+(x-b)*.45*net,0,1)
    v=lambda b,g,r:np.array([b,g,r],np.float32)
    D=fait(day,.16,(.80,.62,.52),(.75,.95,1.1),(1.16,v(1.12,1.0,.93),v(.97,1.02,1.045)))
    Sx=fait(pad('s',i,j),.10,(.82,.58,.55),(.7,1,1.05),(1.08,v(1.20,1.06,1.05),v(.95,1.085,1.045))) if soir else None
    n=pad('n',i,j);dd=lisse(day,veg);nx=lisse(n,veg);hot=np.clip(nx-.6,0,1);nx=nx*1.1+dd*np.array([.30,.165,.12],np.float32)*ao[:,:,None]*.85+cv2.GaussianBlur(hot,(0,0),3)*np.array([.35,.6,.8],np.float32);N=fait((np.clip(nx,0,1)*255).astype(np.uint8),.08,(.75,.6,.55),(.8,1,1),(1.12,v(1.1,1,.98),v(.96,1.02,1.05)))
    c=np.s_[P:-P,P:-P];gd=src('g',i,j);dc=day[c];m=(np.abs(gd.astype(int)-dc).max(2)>14).astype(np.uint8);m=cv2.dilate(cv2.morphologyEx(m,cv2.MORPH_OPEN,np.ones((2,2),np.uint8)),np.ones((3,3),np.uint8));G=lisse(gd,np.zeros((S,S),bool));l=(G@W_)[:,:,None];G=l+(G-l)*1.16;G=np.clip(G*(v(1.12,1,.93)+(v(.97,1.02,1.045)-v(1.12,1,.93))*l),0,1)
    BA=P3.BA*.35;q8=lambda x:(np.clip(x+BA,0,1)*255).astype(np.uint8)[:,:,::-1]
    return q8(D[c]),(q8(Sx[c]) if soir else None),q8(N[c]),q8(G),m
def split(p):
    b=open(p,'rb').read();o=[];i=0
    while i<len(b):n=struct.unpack('<I',b[i+4:i+8])[0]+8;o.append(b[i:i+n]);i+=n
    return o
def sample(a):d,s,n,g,m=prep(*a);return d[::9,::9],s[::9,::9],n[::9,::9],g[::9,::9]
RAMP={(0,4),(1,4),(1,5),(5,3),(8,2),(8,3),(14,1),(15,1)}
def run(a):
    (i,j),L=a;d,s,n,g,m=prep(i,j);D,Q,N,G=ap(L[0],d),ap(L[1],s),ap(L[2],n),np.dstack([ap(L[3],g)*m[:,:,None],m*255]);old=split(O2+f'c{i}_{j}.webp')
    if (i,j) in RAMP:  # rampes d'acces aux ponts : la hauteur livree differe du rendu brut, on y garde le revetement deja peint
        h=np.array(Image.open(io.BytesIO(old[3])).convert('RGB'));y=(h[:,:,0]*256.+h[:,:,1])*.05+20;y0=P3.height(np.pad(src('z',i,j),((P,P),(P,P),(0,0)),'edge'),j)[0][P:-P,P:-P];od=np.array(Image.open(io.BytesIO(old[0])).convert('RGB'));on=np.array(Image.open(io.BytesIO(old[1])).convert('RGB'))
        r=(np.abs(y-y0)>.35)&(h[:,:,2]<128)&(y>27.5);r=cv2.dilate(cv2.morphologyEx(r.astype(np.uint8),cv2.MORPH_OPEN,np.ones((2,2),np.uint8)),np.ones((2,2),np.uint8))>0;r2=np.all(np.abs(od.astype(int)-np.array(Image.open(io.BytesIO(old[0])).convert('RGB')))<1,2)&r
        D[r2]=od[r2];N[r2]=on[r2];Q[r2]=np.clip(od[r2]*np.array([.98,.72,.66]),0,255).astype(np.uint8);G[r2]=0
    open(O+f'c{i}_{j}.webp','wb').write(enc(D)+enc(N)+enc(G)+old[3]);e=enc(Q);open(O+f's{i}_{j}.webp','wb').write(e);return i,j,os.path.getsize(O+f'c{i}_{j}.webp'),len(e),cv2.resize(D,(128,128),interpolation=cv2.INTER_AREA)
if __name__=='__main__':
    os.makedirs(O,exist_ok=True)
    if sys.argv[1:]==['mini']:
        al=[(i,j) for j in(2,3,4) for i in range(9,13)]
        with ProcessPoolExecutor(2) as ex:
            s=list(ex.map(sample,al[::3]));L=[lut(np.vstack([x[k] for x in s]),n) for k,n in((0,250),(1,250),(2,250),(3,128))]
            for x in ex.map(run,[(a,L) for a in al]):print(x[:4])
        sys.exit()
    if sys.argv[1:]==['test']:
        o=[]
        for a in[(11,3),(11,4)]:
            d,s,n,g,m=prep(*a);o.append(np.hstack([d[200:840],s[200:840],n[200:840]]))
        Image.fromarray(np.vstack(o)).save('/tmp/t4.png');sys.exit()
    al=[(i,j) for j in range(NY) for i in range(NX)]
    with ProcessPoolExecutor(2) as ex:
        s=list(ex.map(sample,al[::5]));L=[lut(np.vstack([x[k] for x in s]),n) for k,n in((0,250),(1,250),(2,250),(3,128))];print('palettes',flush=True);M=np.zeros((1024,2048,3),np.uint8);T=U=0
        for i,j,a,b,t in ex.map(run,[(a,L) for a in al]):M[j*128:j*128+128,i*128:i*128+128]=t;T+=a;U+=b
        Image.fromarray(M).save(O+'map.webp',quality=84);print('total',T/1e6,'soir',U/1e6)
