import sys,os,gzip,struct,json,zlib,base64,math,glob,multiprocessing as mp
sys.path.insert(0,'/home/claude/tools')
import numpy as np, shapely, shapely.geometry as sg, shapely.ops as so, mapbox_earcut as ec, cv2
from shapely.strtree import STRtree
from dec import dec
S='/home/claude/src/ParisGuessr3JS/public/data/'; O='/home/claude/paris/data/'
TS=250; NX,NY=75,41; CH=5
LM=json.load(open(S+'landmarks.json'))
EXC=[sg.Polygon(p).buffer(0) for l in LM if l['id'] in('eiffel','notredame','arc','pyramide','sacrecoeur') for p in l['excl']]
XT=STRtree(EXC)
def raw(k):
    p=S+f'tiles/t_{k[0]}_{k[1]}.bin.gz'
    return p if os.path.exists(p) else None
def polyof(rs,ox=0,oy=0):
    a=[np.asarray(r)+[ox,oy] for r in rs]
    return sg.Polygon(a[0],[h for h in a[1:] if len(h)>2])
def vlayers(X,Y):
    p=S+f'map/v_{X}_{Y}.bin.gz'
    if not os.path.exists(p): return {}
    b=gzip.open(p).read();o=0
    def vi():
        nonlocal o;r=s=0
        while 1:
            c=b[o];o+=1;r|=(c&127)<<s;s+=7
            if c<128:return r
    zz=lambda v:(v>>1)^-(v&1)
    def ring():
        n=vi();x=y=0;q=[]
        for _ in range(n):
            x+=zz(vi());y+=zz(vi());q.append((x/10+X*1000,y/10+Y*1000))
        return q
    out={}
    for l in 'Pgwbf':
        out[l]=[ring() for _ in range(vi())]
    def P(rs):
        ps=sorted([sg.Polygon(r).buffer(0) for r in rs if len(r)>3],key=lambda p:-p.area);acc=[]
        for p in ps:
            for i,a in enumerate(acc):
                if a.contains(p.representative_point()): acc[i]=a.difference(p);break
            else: acc.append(p)
        return so.unary_union(acc) if acc else sg.Polygon()
    return {'g':P(out['g']).buffer(-3).buffer(3),'w':P(out['w'])}
def polys(g):
    if g.is_empty:return []
    if g.geom_type=='Polygon':return [g]
    return [q for x in getattr(g,'geoms',[]) for q in polys(x)]
def prings(p):
    p=sg.polygon.orient(p,1.0)
    return [np.array(r.coords)[:-1] for r in [p.exterior,*p.interiors] if len(r.coords)>3]
def dm(a):return np.clip(np.round(np.asarray(a)*10),-32767,32767).astype('<i2').tobytes()
def wr(rs):
    return struct.pack('<B',len(rs))+b''.join(struct.pack('<H',len(r))+dm(r) for r in rs)
def tri(rs):
    t=ec.triangulate_float64(np.vstack(rs).astype(float),np.cumsum([len(r) for r in rs]).astype(np.uint32))
    return struct.pack('<H',len(t)//3)+np.asarray(t,'<u2').tobytes()
def job(c):
    cx,cy=c
    ks=[(x,y) for y in range(cy*CH,cy*CH+CH) for x in range(cx*CH,cx*CH+CH) if raw((x,y))]
    if not ks:return None
    D={}
    for y in range(cy*CH-1,cy*CH+CH+1):
        for x in range(cx*CH-1,cx*CH+CH+1):
            p=raw((x,y))
            if p:D[(x,y)]=dec(p)
    # quais : le relief garde la hauteur de la rive jusqu'au bord de l'eau
    n=CH+2;bx0,by0=cx*CH-1,cy*CH-1;MH=np.zeros((n*50+1,n*50+1));MW=np.zeros(MH.shape,np.uint8);MK=np.zeros(MH.shape,np.uint8)
    for (x,y),(t,_) in D.items():
        a,b=(y-by0)*50,(x-bx0)*50;MH[a:a+51,b:b+51]=t['h'];MW[a:a+51,b:b+51]|=(t['c']==2).astype(np.uint8);MK[a:a+51,b:b+51]=1
    bad=(cv2.dilate(MW,np.ones((3,3),np.uint8))>0);ok=((~bad)&(MK>0)).astype(np.float64);F=MH*ok
    for _ in range(3):
        s_=cv2.blur(F,(3,3),borderType=cv2.BORDER_CONSTANT);w_=cv2.blur(ok,(3,3),borderType=cv2.BORDER_CONSTANT);new=(ok==0)&(w_>1e-6)&(MK>0);F[new]=s_[new]/w_[new];ok[new]=1
    MF=np.where(ok>0,F,MH).astype(np.float32)
    for _ in range(3): MF=cv2.bilateralFilter(MF,7,.55,2.2)
    MF=cv2.GaussianBlur(MF,(3,3),.6)
    pr=[];src=[]
    for k,(t,_) in D.items():
        prev=False
        for (kd,z0,z1,rs) in t['pr']:
            g=polyof(rs,k[0]*TS,k[1]*TS)
            if not g.is_valid:g2=g.buffer(0)
            else:g2=g
            ex=any(EXC[i].intersection(g2).area>.5*g2.area for i in XT.query(g2))
            if ex: continue
            src.append((k,kd,z0,z1,rs,g2));pr.append(g2)
    st=STRtree(pr);vl={};out={};far=[];hs={}
    for k in ks:
        t,b=D[k];ox,oy=k[0]*TS,k[1]*TS;bx=sg.box(ox,oy,ox+TS,oy+TS)
        H=t['h'];hs[k]=H[::10,::10];a_,b_=(k[1]-by0)*50,(k[0]-bx0)*50;HF=MF[a_:a_+51,b_:b_+51]
        B=bytearray(np.round(HF*100).astype('<u2').tobytes())
        own=[s for s in src if s[0]==k]
        B+=struct.pack('<H',len(own))
        for _,kd,z0,z1,rs,g in own:
            rs=[r for r in rs if len(r)>2]
            B+=struct.pack('<BHH',kd,int(z0*100),int(z1*100))+wr(rs)+tri(rs)
            if kd==0 and g.area>70:
                q=g.minimum_rotated_rectangle
                if q.geom_type!='Polygon':continue
                p=np.array(q.exterior.coords);e=p[1]-p[0];f=p[2]-p[1];w,d=np.hypot(*e),np.hypot(*f);s=math.sqrt(g.area/(w*d))
                c_=g.centroid;far.append((k[0]+k[1]*NX,c_.x*2,c_.y*2,w*s*10,d*s*10,math.atan2(e[1],e[0])*1e4,z0*10,z1*10))
        fo=[src[i] for i in st.query(bx.buffer(3)) if src[i][0]!=k and src[i][1]==0]
        B+=struct.pack('<H',len(fo))
        for kk,_,z0,z1,rs,g in fo:
            B+=struct.pack('<H',int(z1*100))+wr([np.asarray(r)+[(kk[0]-k[0])*TS,(kk[1]-k[1])*TS] for r in rs if len(r)>2])
        # copy tail: roads, curbs, trees, metro  (same record layout)
        o=t['tail'];rd=bytearray(struct.pack('<H',len(t['rd'])))
        for br,cl,w,p,z in t['rd']:
            rd+=struct.pack('<BBH',br|cl<<1,int(w*5),len(p))+dm(p)
            if br: rd+=np.round(z*100).astype('<u2').tobytes()
        B+=rd
        B+=b[o:]
        X,Y=k[0]//4,k[1]//4
        if (X,Y) not in vl:vl[(X,Y)]=vlayers(X,Y)
        v=vl[(X,Y)]
        for l in 'gw':
            ps=[p for p in polys(v[l].intersection(bx).simplify(.3)) if p.area>8] if v else []
            B+=struct.pack('<H',len(ps))
            for p in ps:
                rs=[r-[ox,oy] for r in prings(p)]
                if l=='w':
                    yy,xx=np.mgrid[0:51,0:51]*5.
                    ins=shapely.contains_xy(p,xx.ravel()+ox,yy.ravel()+oy)
                    if ins.any():lv=np.median(H.ravel()[ins])
                    else:
                        r=rs[0];lv=H[np.clip(np.round(r[:,1]/5).astype(int),0,50),np.clip(np.round(r[:,0]/5).astype(int),0,50)].min()
                    if abs(lv-26.8)<1.5:lv=26.8
                    else:lv=round(lv*4)/4-.1
                    B+=struct.pack('<H',int(round(lv*100)))
                B+=wr(rs)
                if l=='w':B+=tri(rs)
        co=zlib.compressobj(9,zlib.DEFLATED,-15);z=co.compress(bytes(B))+co.flush()
        out[f'{k[0]}_{k[1]}']=base64.b64encode(z).decode()
    json.dump(out,open(O+f'c_{cx}_{cy}.json','w'),separators=(',',':'))
    return (cx,cy),list(out),far,hs
if __name__=='__main__':
    cs=[(x,y) for y in range(9) for x in range(15)]
    if len(sys.argv)>1: print(job((7,3))[0]);sys.exit()
    G=np.full((NY*5+1,NX*5+1),30.,np.float32);far=[];tl=[];ch=[]
    with mp.Pool(2) as p:
        for r in p.imap_unordered(job,cs):
            if not r:continue
            ch.append(r[0]);tl+=r[1];far+=r[2]
            for (x,y),h in r[3].items():G[y*5:y*5+6,x*5:x*5+6]=h
    far.sort()
    a=np.array(far)[:,1:]
    json.dump({'n':len(far),'d':base64.b64encode(np.clip(np.round(a),-32767,65535).astype(np.int64).astype('<u2').tobytes()).decode(),
      'h':base64.b64encode(np.round(G*100).astype('<u2').tobytes()).decode()},open(O+'far.json','w'))
    # street names
    b=open(S+'spawns.bin','rb').read();o=4;n,=struct.unpack_from('<i',b,o);o+=4;nm=[]
    for _ in range(n):
        l,=struct.unpack_from('<H',b,o);o+=2;nm.append(b[o:o+l].decode());o+=l
    m,=struct.unpack_from('<i',b,o);o+=4;sp=[]
    for _ in range(m):
        x,y,h,ar,ni=struct.unpack_from('<ffHBH',b,o);o+=13;sp.append([round(x),round(y),ar,ni])
    json.dump({'names':nm,'sp':sp,'tiles':sorted(tl)},open(O+'world.json','w'),separators=(',',':'))
    print(len(tl),len(far),len(ch))
