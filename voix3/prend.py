# enregistre les voix d'un jeu : prend.py rome fr | rome la | paris2 fr | halogene fr | nostos fr | nostos el
import sys,os,json,re,hashlib,time,warnings,logging,contextlib;warnings.filterwarnings('ignore');logging.disable(logging.WARNING)
JEU,LG=sys.argv[1:3];os.chdir('/home/claude/voix3');os.makedirs('wav',exist_ok=True)
F='4193 7601 1406 4482 9834 5790 2114 2223 2216 296 1770 928 7142 4724 8128 4937'.split()
# personnage : voix, intensité, fidélité, hauteur, effets (e écho, g grain)
C={'rome':{'rufus':('4193',.75,.45),'nox':('10179',.6,.5),'flavia':('12080',.6,.5),'mamba':('5207',.8,.4),'valeria':('5830',.75,.45),'egeria':('7762',.65,.45),'maximus':('1406',.75,.4),'goliath':('7601',.7,.4,.80,.35),'seraphin':('4482',.7,.45,1,.12),'tonio':('9834',.85,.4),'recit':('928',.5,.5,1,.08),'cornelia':('6318',.85,.4),'scorpus':('2223',.8,.4),'gaulois':('1770',.75,.45),'pasquin':('7601',.65,.45,1,.25),'aurelia':('10177',.55,.5),'vulca':('579',.7,.45),'legion':('2114',.6,.5),'jean':('8128',.6,.5),'jeanne':('2465',.65,.5),'costume':('296',.6,.5),'tailleur':('12205',.55,.5),'estivale':('12977',.7,.45),'touriste':('4937',.75,.45),'supporter':('2216',.9,.4),'livreur':('7142',.65,.5),'nonna':('2154',.8,.4),'ado':('3267',.7,.45),'jean2':('5790',.55,.5),'jeanne2':('10087',.6,.5),'costume2':('4724',.5,.5),'estivale2':('577',.6,.5),'jean3':('8128',.6,.5),'jeanne3':('1591',.6,.5),'toge':('1406',.6,.45),'matrona':('7400',.6,.5),'enfant_r':('10179',.85,.4,1.13),'vipere':('2216',.9,.35)},
'paris2':{'gustave':('7601',.75,.4),'miette':('10179',.75,.45,1.10),'colette':('6318',.6,.5),'mamba':('1770',.4,.5),'ursule':('5207',.75,.45),'modeste':('9834',.85,.4),'lulu':('5830',.8,.4),'goliath':('4193',.6,.4,.78,.35),'seraphin':('2223',.65,.45,1,.14),'recit':('928',.5,.5,1,.08),'ponceau':('3267',.9,.4),'firmin':('2216',.8,.45),'lucette':('12977',.75,.45),'suzanne':('10177',.75,.45),'jeansol':('4482',.55,.5),'anatole':('1406',.7,.45),'vulca':('579',.7,.45),'mariniere':('2465',.65,.5),'beret':('5790',.6,.5),'trench':('2114',.5,.5),'chic':('12205',.5,.5),'velo':('577',.7,.45),'robe':('7762',.65,.5),'dandy':('4937',.65,.5),'bobo':('8128',.6,.5),'mamie':('2154',.75,.45),'etud':('1591',.65,.5),'flic':('4724',.5,.5),'jean2':('7142',.55,.5),'jeanne3':('10087',.55,.5),'costume':('296',.55,.5),'touriste':('4937',.8,.4),'estivale2':('7400',.6,.5),'enfant_r':('10179',.85,.4,1.13),'tireur':('2223',.9,.35)},
'halogene':{'ferraille':('4193',.7,.5),'luciole':('10179',.6,.5,1.06,.10),'pixel':('3267',.75,.45),'mamba':('5207',.95,.35),'vapeur':('579',.65,.45),'seve':('12080',.55,.5),'strobo':('9834',.85,.4),'goliath':('7601',.7,.4,.78,.35),'seraphin':('1406',.75,.4,1,.22),'recit':('928',.5,.5,1,.1),'ohana':('5830',.85,.4),'turbo':('2216',.9,.4),'bouillon':('4482',.65,.45),'lola':('7762',.55,.5,1,.30),'rivet':('5476',.6,.5),'cadre':('4937',.6,.5),'vigile':('2114',.5,.5),'androide':('10087',.35,.6,1,.14),'salarie':('8128',.55,.5),'salariee':('2465',.6,.5),'punk':('2223',.85,.4),'encapuche':('7142',.5,.5),'imper':('12205',.5,.5),'moine':('5790',.4,.5,1,.15),'vieux':('1770',.65,.5),'habitue':('4724',.6,.5),'fetarde':('6318',.85,.4),'gamin':('10179',.85,.4,1.10),'gamine':('10179',.75,.45,1.18),'vipere':('2223',.95,.35)},
'nostos':{'pecheur':('7601',.7,.45),'pretresse':('10177',.55,.5),'capitaine':('2114',.8,.4),'oracle':('12205',.45,.5,1,.28),'ariane':('12080',.6,.45),'minotaure':('4193',.7,.4,.76,.3),'berger':('1770',.75,.45),'marchande':('5830',.8,.4),'taverniere':('6318',.75,.45),'acteur':('1406',.95,.35),'ombre':('928',.4,.5,1,.35),'forgeron':('9834',.7,.45),'recit':('4482',.5,.5,1,.08),'hoplite':('2216',.65,.5),'paysan':('5790',.6,.5),'citoyen':('8128',.6,.5),'philosophe':('4724',.5,.5),'sphinx':('7762',.6,.45,.92,.3),'citoyenne':('2465',.6,.5),'porteuse':('10087',.6,.5),'enfant':('10179',.85,.4,1.10),'fillette':('10179',.75,.45,1.18),'marchand':('2223',.75,.45),'musicien':('4937',.7,.45),'pirate':('2216',.95,.35),'artemis':('5207',.55,.45,1,.18),'poseidon':('4193',.7,.4,.88,.3)}}[JEU]
EG={'rome':'pasquin','paris2':'jeansol','halogene':'androide','nostos':'sphinx'}[JEU];HOMME='928';FEMME='2465'
CRIS={'rome':[['vipere',t] for t in('La bourse ou la bourse !','Ça sent l’arène, par ici !','Un affranchi, ça se dépouille !','Joli bouclier. Il est à moi.','Tu t’es trompé de quartier !')]+[['mamba','Personne ne touche au Peuple.']],'paris2':[['tireur',t] for t in('Et le pourboire ?','La terrasse est fermée !','Vous aviez réservé ?','On ne mange pas son propre pain ici !','L’addition !')]}.get(JEU,[])
def liste():
    d=json.load(open(JEU+'.json'));L=[[EG if v=='EG' else v,t] for v,t in d['L']]+CRIS
    old={'halogene':'/home/claude/voix/liste_h.json','nostos':'/home/claude/voix/liste.json'}.get(JEU)
    if old:
        vus={tuple(x) for x in L};L+=[x for x in json.load(open(old)) if tuple(x) not in vus]
    return [[v,t] for v,t in L if not t.startswith('(')],d['FIN']
CH='zéro un deux trois quatre cinq six sept huit neuf dix onze douze treize quatorze quinze seize'.split()
def fr(t):
    t=t.replace('’',"'").replace('« ','').replace(' »','').replace('«','').replace('»','').replace('…','...').replace('-218','moins deux cent dix-huit').replace('VII bis','sept bis').replace('guichet IX','guichet neuf').replace('VIe heure','sixième heure').replace('XII heures','douze heures').replace('l’an 390',"l'an trois cent quatre-vingt-dix").replace("l'an 390","l'an trois cent quatre-vingt-dix").replace('2026','deux mille vingt-six').replace(' ET ',' et ').replace('avec G.','avec G.').replace('QUOI ?','Quoi ?').replace('Le SEL ?','Le sel ?').replace("J'ENTENDS RIEN","J'entends rien").replace('OUI, MOI AUSSI','Oui, moi aussi').replace('Bzzt','bzit').replace('RENDRE','rendre').replace('QUI OSE ?','Qui ose ?').replace(' cr.',' crédits').replace('LED','lède').replace('calcio','caltcho')
    t=re.sub(r'\bMA\b','ma',t);t=re.sub(r'\b(\d+)\b',lambda m:CH[int(m[1])] if int(m[1])<17 else m[1],t);t=re.sub(r'^(\.\.\.)\s*','',t);t=re.sub(r'\s+',' ',t).strip();return t[0].upper()+t[1:]
def la(t): # prononciation d'église, écrite à l'italienne
    t=t.replace('â','a');
    for a,b in [('ae','e'),('àe','è'),('aè','è'),('oe','e'),('Ae','E'),('ph','f'),('Ph','F'),('th','t'),('Th','T'),('rh','r'),('ch','c'),('Ch','C'),('y','i'),('Y','I'),('x','cs'),('X','Cs'),('h','')]:t=t.replace(a,b)
    t=re.sub(r'(?<![sxt])t(i|ì)(?=[aeouàèòù])',r'z\1',t);t=re.sub(r'\bH(\w)',lambda m:m[1].upper(),t);return re.sub(r'(^|[.!?] )([a-zàèìòù])',lambda m:m[1]+m[2].upper(),t)
def travail():
    L,FIN=liste();W=[] # (clé affichée, voix perso, langue, texte lu)
    if LG=='la':
        T=dict(l.rstrip('\n').split('|',1) for l in open('latin.txt') if '|' in l);R=json.load(open('rome.json'))['L']
        for i,(v,t) in enumerate(R):
            q=T.get(str(i))
            if not q:
                j=next((k for k,(w,u) in enumerate(R) if str(k) in T and w==v and u.replace('trouvée','trouvé').replace('droite','droit')==t.replace('trouvée','trouvé').replace('droite','droit')),None);q=T.get(str(j))
                if q and v=='aurelia':q=q.replace('recta','rectus')
            if q:W.append((t,EG if v=='EG' else v,'it',la(q)))
        F=[(FIN[i],la(T[f'F{i}']),'it') for i in range(3)]
        W+=[(t,v,'it',la(q)) for (v,t),q in zip(CRIS,['Pecùniam aut pecùniam!','Harènam òleo!','Libertum spoliàre licet!','Pulchrum scutum. Meum est!','In regiòne erravìsti!','Nemo Pòpulum tangit.'])]
    elif LG=='el':
        sys.path.insert(0,'/home/claude/voix');import grec;T=grec.table();W=[(t,v,'el',T[t]) for v,t in L if t in T];F=[(t,T[t],'el') for t in FIN if t in T]
    else:W=[(t,v,'fr',fr(t)) for v,t in L];F=[(t,fr(t),'fr') for t in FIN]
    # les répliques de la fin, une voix d'homme et une voix de femme, partagées par les passants
    pas=[v for v in C if any(k==v for _,k,_,_ in W)] if F else [];F2=[(t,s,lg,q) for t,q,lg in F for s in('H','F')]
    # une prise par texte lu et par personnage ; deux affichages au même son n'en font qu'une
    return W,F2
def cle(v,lg,q,c):return hashlib.md5(repr((c[0],c[1],c[2],lg,q.replace('ée ','é ').replace('ée.','é.') if lg=='fr' else q)).encode()).hexdigest()
def perso(v):c=C.get(v) or (HOMME,.55,.5);return tuple(c)+(1,0)[len(c)-3:] if len(c)<5 else c
if __name__=='__main__':
    W,F2=travail();todo={}
    for t,v,lg,q in W:c=perso(v);todo.setdefault(cle(v,lg,q,c),(c,lg,q))
    for t,s,lg,q in F2:c=(HOMME if s=='H' else FEMME,.65,.5,1,0);todo.setdefault(cle(s,lg,q,c),(c,lg,q))
    n=sum(len(x[2]) for x in todo.values());print(JEU,LG,len(W),'répliques',len(todo),'prises',n,'signes',flush=True)
    if len(sys.argv)>3 and sys.argv[3]=='voir':
        for c,lg,q in list(todo.values())[:400]:print(c[0],lg,q)
        sys.exit()
    sys.path.insert(0,'/home/claude/voix2');import torch,soundfile as sf,numpy as np,copy,difflib,unicodedata,glob;from dit import ref;from leger import charge_leger as charge;import sherpa_onnx as so;from scipy.signal import resample_poly
    d=glob.glob('/home/claude/voix/asr/*')[0]+'/';f=lambda k:[x for x in glob.glob(d+f'*{k}*.onnx') if 'int8' in x][0];wl={'it':'la'}.get(LG and {'fr':'fr','la':'it','el':'el'}[LG],{'fr':'fr','la':'la','el':'el'}[LG])
    rec=so.OfflineRecognizer.from_whisper(encoder=f('encoder'),decoder=f('decoder'),tokens=glob.glob(d+'*tokens.txt')[0],language=wl,task='transcribe',num_threads=2)
    nz=lambda t:re.sub(r'\W+',' ',''.join(ch for ch in unicodedata.normalize('NFD',t.lower().replace('œ','oe')) if not unicodedata.combining(ch))).strip()
    def note(x,q):
        s=rec.create_stream();s.accept_waveform(16000,resample_poly(x,2,3).astype(np.float32));rec.decode_stream(s);return difflib.SequenceMatcher(None,nz(q).replace(' ',''),nz(s.result.text).replace(' ','')).ratio()
    from groupe import jetons,son
    m=charge();T0=time.time();sec=0;faits=0;conds={};f0=m.s3gen.flow.decoder.forward
    m.s3gen.flow.decoder.forward=lambda *a,**k:f0(*a,**{**k,'n_timesteps':8})
    def cond(v,ex):
        if (v,ex) not in conds:
            m.prepare_conditionals(ref(v),exaggeration=ex);c=m.conds;g=c.gen;n=min(110,g['prompt_token'].shape[1]);g['prompt_token']=g['prompt_token'][:,-n:];g['prompt_feat']=g['prompt_feat'][:,-2*n:];g['prompt_token_len']=torch.tensor([n]);conds[(v,ex)]=c
        return conds[(v,ex)]
    file=[(k,c,lg,q) for k,(c,lg,q) in todo.items() if not os.path.exists(f'wav/{k}.wav')];mieux={};B=8;seuil=.80 if LG=='fr' else .62
    for tour in range(3):
        file.sort(key=lambda e:len(e[3]));suite=[]
        for b in range(0,len(file),B):
            lot=file[b:b+B];R=jetons(m,[(q,lg,cond(c[0],c[1]),c[2] if LG=='fr' else .3,.8 if tour==0 else .65) for k,c,lg,q in lot],11+tour*7+b,mx=90+int(max(len(q) for _,_,_,q in lot)*4.2))
            for (k,c,lg,q),t in zip(lot,R):
                x=son(m,t,cond(c[0],c[1]));a=np.where(abs(x)>.012)[0];x=x[max(0,a[0]-600):a[-1]+1400] if len(a) else x;v=len(q)/(len(x)/m.sr);sc=note(x,q)-(.25 if v<7 or v>27 else 0)
                if k not in mieux or sc>mieux[k][0]:mieux[k]=(sc,x)
                if sc>=seuil or tour==2:sf.write(f'wav/{k}.wav',mieux[k][1],m.sr);sec+=len(mieux[k][1])/m.sr;faits+=1
                else:suite.append((k,c,lg,q))
            import ctypes,gc;gc.collect();ctypes.CDLL('libc.so.6').malloc_trim(0)
            print('tour',tour+1,'|',faits,'/',len(todo),'|',round(sec),'s de voix en',round(time.time()-T0),'s | à refaire',len(suite),'|',round(mieux[lot[-1][0]][0],2),lot[-1][3][:60],flush=True)
        file=suite
        if not file:break
    print('moyenne',round(float(np.mean([v[0] for v in mieux.values()])),3) if mieux else '','| les plus faibles :',flush=True)
    for k,(sc,_) in sorted(mieux.items(),key=lambda e:e[1][0])[:8]:print(' ',round(sc,2),todo[k][0][0],todo[k][2][:90],flush=True)
    print('FINI',flush=True)
