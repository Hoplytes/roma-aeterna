import sys;sys.path.insert(0,'/home/claude/tools')
from isobake import *
s=open('/home/claude/tools/isosetup.js').read().replace("light(0);return","light(0);return")
with sync_playwright() as p:
    b,g=page(p);g.set_default_timeout(300000)
    for k,v in g.evaluate(open('/home/claude/tools/isosprites.js').read()).items(): save(v,'/home/claude/iso/bake/'+f's_{k}.png')
    b.close()
print('ok')
