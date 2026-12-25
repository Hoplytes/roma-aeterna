import sys;sys.path.insert(0,'/home/claude/tools')
from prep import *
# 4 m/px, drawn at 2x tiles then reduced
W,H=NX*250//2,NY*250//2
im=np.full((H,W,3),(196,204,210),np.uint8) # BGR
def px(a):a=np.asarray(a,float);return np.stack([a[:,0]/2,H-a[:,1]/2],1)
f=lambda a:np.round(px(a)*16).astype(np.int32)
for (X,Y) in [(x,y) for x in range(19) for y in range(11)]:
    v=vlayers(X,Y)
    if not v:continue
    for l,c in(('g',(92,138,108)),('w',(140,112,72))):
        for p in polys(v[l]): cv2.fillPoly(im,[f(r) for r in prings(p)],c,cv2.LINE_AA,4)
rd=[]
for y in range(NY):
    for x in range(NX):
        if not raw((x,y)):continue
        t,_=dec(raw((x,y)));o=np.array([x*250,y*250])
        for kd,z0,z1,rs in t['pr']:
            if kd==0:cv2.fillPoly(im,[f(r+o) for r in rs if len(r)>2],(150,165,176),cv2.LINE_AA,4)
        rd+=[(cl,w,p+o) for br,cl,w,p,z in t['rd']]
rd.sort(key=lambda r:r[0])
for cl,w,p in rd: cv2.polylines(im,[f(p)],False,[(232,238,240),(200,232,244),(150,214,246)][min(cl,2)],max(1,round(w/2)),cv2.LINE_AA,4)
im=cv2.resize(im,(4096,round(4096*H/W)),interpolation=cv2.INTER_AREA)
cv2.imwrite(O+'map.jpg',im,[cv2.IMWRITE_JPEG_QUALITY,80]);print(im.shape)
c=im[1250:1700,1800:2400];cv2.imwrite('/tmp/crop.png',c)
