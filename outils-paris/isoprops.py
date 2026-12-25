import sys;sys.path.insert(0,'/home/claude/tools')
from isobake import *
with sync_playwright() as p:
    b,g=page(p);g.set_default_timeout(400000);print('pret',flush=True)
    r=g.evaluate(open('/home/claude/tools/isoprops.js').read())
    for k,v in r['img'].items():save(v,'/home/claude/iso/bake/'+f'x_{k}.png')
    json.dump({'at':r['at'],'ex':r['ex']},open('/home/claude/iso/bake/props.json','w'));print('used',r['used'],{k:len(v) for k,v in r['ex'].items()});b.close()
