# photographie seulement les nouvelles pièces : python3 pj.py [noms]
import sys,time
from cuire import *
N=['banque','pantheon','hypogee','taverne','insula','metro','cachots','cinema','gare'];Q_=sys.argv[1:] or N
with sync_playwright() as p:
    t=time.time();b,g=page(p);print(g.evaluate('C.prepare()'),round(time.time()-t,1),flush=True)
    for n in Q_:
        for q in('nuit','sol','id'):g.evaluate(f"C.envoie({64+4*N.index(n)},0,'{q}')")
        print(n,round(time.time()-t,1),flush=True)
    g.evaluate('C.grille()');b.close()
