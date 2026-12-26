import json,sys;from PIL import Image
at=json.load(open('/home/claude/nostos2/out/data/sprites.json'));import glob
P=[Image.open(f).convert('RGBA') for f in sorted(glob.glob('/home/claude/nostos2/out/data/sprites_?.png'))]
def c(n,an,i,d):
    a=at[n];o=((a['an'][an][0]+i)*a['nd']+d)*6;x,y,w,h,ax,ay=a['fr'][o:o+6];return P[a['p']].crop((x,y,x+w,y+h)),ax,ay
def planche(rows,W=1000,z=2,out='/tmp/sp.png'):
    H=sum(r[0] for r in rows);o=Image.new('RGBA',(W,H),(150,170,110,255));y=0
    for h,pas,l in rows:
        x=pas//2+10
        for e in l:
            s,ax,ay=c(*e);o.paste(s,(x-ax,y+h-26-ay),s);x+=pas
        y+=h
    o.resize((W*z,H*z),0).convert('RGB').save(out)
if __name__=='__main__':
    planche([(72,66,[('heros','coup',i,10) for i in range(8)]+[('heroine','garde',0,d) for d in(6,8,10,4,14)]),(72,66,[('heroine','coup2',i,10) for i in range(8)]+[('heros','impact',0,10),('heros','brise',0,10)]),(80,66,[('heros','coup3',i,10) for i in range(8)]+[('heros','boit',i,6) for i in range(4)]),(84,66,[('heroine','lourd',i,10) for i in range(10)]),(72,66,[('heros','gmarche',i,8) for i in range(0,8,2)]+[('heros','idle',0,d) for d in(6,10,12)]+[('hoplite','idle',0,3),('sparte','garde',0,3),('sparte','gmarche',2,5),('sparte','coup',4,5)]),(130,120,[('minotaure','lourd',i,5) for i in(0,3,5,6)]+[('minotaure','coup',4,5),('capitaine','lourd',5,5),('capitaine','etourdi',0,3)])])
