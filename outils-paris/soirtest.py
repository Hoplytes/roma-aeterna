import sys;sys.path.insert(0,'/home/claude/tools')
import isobake
from isobake import *
isobake.SETUP=isobake.SETUP.replace('g.city.radius=900','g.city.radius=330')
LUM="""([h,az,el,sm,sc,hm,hc,gc,ev,ex,nt])=>{const g=__g;light(0);g.setHour(h);const A=az*Math.PI/180,E=el*Math.PI/180,d=new T.Vector3(Math.sin(A)*Math.cos(E),Math.sin(E),-Math.cos(A)*Math.cos(E));window.SD=d;UU.uSunD.value.copy(d);g.scene.fog.density=0;g.city.mHalo.opacity=0;if(nt!==null)UU.uNight.value=nt;g.city.lampMap.k='';g.city.lampMap.update(g.city.tiles,window.LX??ISO.cx,window.LZ??ISO.cz,nt===0?0:Math.max(.02,UU.uNight.value));const he=g.scene.children.find(o=>o.isHemisphereLight);g.sun.intensity=sm;g.sun.color.set(sc);he.intensity=hm;he.color.set(hc);he.groundColor.set(gc);window.E0??=g.scene.environmentIntensity;g.scene.environmentIntensity=ev;window.EXP=ex;return [E0,UU.uNight.value]}"""
if __name__=='__main__':
  with sync_playwright() as p:
    b,g=page(p);g.set_default_timeout(300000);print('pret',flush=True)
    print(g.evaluate("()=>{const he=__g.scene.children.find(o=>o.isHemisphereLight);light(0);return [__g.sun.intensity,__g.sun.color.getHexString(),he.intensity,he.color.getHexString(),__g.scene.environmentIntensity,EXP,__g.scene.children.filter(o=>o.isLight).length]}"))
    for n,a in enumerate([(19.6,283,15,7,'#ff8a3c',.55,'#8f8fd8','#5a4660',.25,2.3,.45),(19.6,283,15,9,'#ff7a38',.35,'#7a80e0','#4a3a60',.15,2.3,.6),(15,262,47,5.2,'#fff0d6',.75,'#a8c4ff','#8a7a66',.3,2.1,0),(15,262,47,5.6,'#ffeccb',.5,'#9dbcff','#8a7a66',.2,2.2,0)]):
        print(g.evaluate(LUM,list(a)));save(g.evaluate("()=>chunk(4,2,8,5,0)"),f'/tmp/soir{n}.png')
    b.close()
  from PIL import Image
  o=Image.new('RGB',(2048,1366))
  for n in range(4):o.paste(Image.open(f'/tmp/soir{n}.png').convert('RGB').crop((0,170,1024,853)),(n%2*1024,n//2*683))
  o.save('/tmp/so.png')
