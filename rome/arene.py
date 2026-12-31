# planches de l'arène d'essai : corps du héros, couches d'armes, ennemis. « python3 arene.py [poses ou ennemis] » refait tout, ou seulement ce qui est nommé,
# puis range le tout dans out/monde/arene_*.webp et arene.json. Quatre navigateurs en parallèle.
import sys,json,time,numpy as np;sys.path.insert(0,'/home/claude/rome')
from concurrent.futures import ProcessPoolExecutor
from cuire import *;from PIL import Image
ND=16;ENN=['voyou','voyou2','pretorien','arbaletrier']
def lot(l):
    with sync_playwright() as p:
        b,g=page(p,'arene.html');g.wait_for_function('window.AR')
        for k in l:g.evaluate(f"AR.ennemi('{k}')" if k in ENN else f"AR.heros('{k}',{ND})")
        b.close()
def couleurs(a):
    # même traitement que sprites.py
    m=a[:,:,3]>0;em=a[:,:,3]==160;x=a[:,:,:3].astype(np.float32)/255;l=x@np.array([.3,.59,.11],np.float32);x=l[:,:,None]+(x-l[:,:,None])*1.10;x=np.clip(x+(x-.5)*.12,0,1);u=(x*255).astype(np.uint8);q=Image.fromarray(u[m].reshape(-1,1,3)).quantize(255,method=Image.Quantize.MEDIANCUT,kmeans=1);pal=np.array(q.getpalette()[:765],np.uint8).reshape(-1,3);w=np.zeros_like(a);w[...,:3][m]=pal[np.array(q).ravel()];w[...,3]=m*255;w[em,3]=160;return w
if __name__=='__main__':
    t=time.time()
    with sync_playwright() as p:
        b,g=page(p,'arene.html');g.wait_for_function('window.AR');T,noms,(BW,BH)=g.evaluate('[AR.tailles,AR.planches,AR.boite]');b.close()
    T={**{k:n*6 for k,n in T.items()},**{k:90 for k in ENN}};faire=sys.argv[1:] or list(T);L=[[0,[]] for _ in range(4)]
    for k in sorted(faire,key=lambda k:-T[k]):e=min(L,key=lambda e:e[0]);e[0]+=T[k];e[1].append(k)
    with ProcessPoolExecutor(4) as x:list(x.map(lot,[e[1] for e in L if e[1]]))
    print('photos',round(time.time()-t),'s',flush=True)
    F={n:{'an':{},'nd':0,'l':[]} for n in noms}
    for k in T:
        J=json.load(open(O+f'ar_{k}.json'));D=np.fromfile(O+f'ar_{k}.bin',np.uint8);o=0
        for n,d in J.items():
            f=F[n];f['nd']=d['nd'];r=len(f['l'])//d['nd']
            for a,(i,c) in d['an'].items():f['an'][a]=[r+i,c]
            for w,h,ax,ay in d['l']:f['l'].append((w,h,ax,ay,D[o:o+w*h*4].reshape(h,w,4)));o+=w*h*4
    P=[];at=[];y0=4096
    for n in noms:
        l=F[n]['l'];fr=[None]*len(l);essais=0
        while True:
            if y0>=4096 or essais:P.append(np.zeros((4096,4096,4),np.uint8));at.append({});y0=0
            x=0;y=y0;hl=0;pos=[]
            for i in sorted(range(len(l)),key=lambda i:-l[i][1]):
                w,h=l[i][:2]
                if x+w+1>4096:x=0;y+=hl;hl=0
                pos.append((i,x,y));x+=w+1;hl=max(hl,h+1)
            if y+hl<=4096:break
            essais+=1;assert essais<2,n
        for i,x,yy in pos:w,h,ax,ay,c=l[i];P[-1][yy:yy+h,x:x+w]=c;fr[i]=[x,yy,w,h,ax,ay]
        y0=y+hl;at[-1][n]={'w':BW,'h':BH,'nd':F[n]['nd'],'an':F[n]['an'],'fr':sum(fr,[])};print(n,len(l),'page',len(P)-1,y0)
    for i,a in enumerate(P):a=a[:int(np.nonzero(a[...,3].any(1))[0][-1])+2];Image.fromarray(couleurs(a)).save(f'out/monde/arene_{i}.webp',lossless=True,quality=80,method=4)
    json.dump(at,open('out/monde/arene.json','w'),separators=(',',':'));print(round(time.time()-t),'s')
