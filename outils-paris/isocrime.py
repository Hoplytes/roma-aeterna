import sys;sys.path.insert(0,'/home/claude/tools')
import isobake
from isobake import *
isobake.SETUP=isobake.SETUP.replace('g.city.radius=900','g.city.radius=160')
with sync_playwright() as p:
    b,g=page(p);g.set_default_timeout(600000);print('pret',flush=True)
    r=g.evaluate(open('/home/claude/tools/isocrime.js').read())
    for k,v in r['img'].items():save(v,'/home/claude/iso/bake/'+f'y_{k}.png')
    json.dump({'at':r['at'],'rooms':r['rooms']},open('/home/claude/iso/bake/crime.json','w'));print('used',r['used'],{k:(v['nx'],v['nz'],v['g'].count('0')) for k,v in r['rooms'].items()});b.close()
