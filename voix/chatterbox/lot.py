from dit import *
import json
# nom, langue, voix, réplique affichée, texte lu, intensité, fidélité
L=[('ferraille','fr','4193',"Ah, ça respire ! Je t’avais rangé dans le bac « à réparer ». J’ai bien fait.","Ah, ça respire ! Je t'avais rangé dans le bac à réparer... J'ai bien fait.",.7,.5),
('luciole','fr','10179',"Il faut que je te dise un truc. Pour lancer l’aube, je dois y aller en entier. Toutes mes quatre lignes et demie.","Il faut que je te dise un truc. Pour lancer l'aube, je dois y aller en entier. Toutes mes quatre lignes et demie.",.6,.5),
('seraphin','fr','1406',"Le soleil était gratuit. Tu imagines le manque à gagner ?","Le soleil était gratuit ! Tu imagines... le manque à gagner ?",.8,.4),
('mamba','fr','5207',"Personne ne touche à ma clé.","Personne ne touche à ma clé !",.95,.35),
('ohana','fr','5830',"Quatre chats ! Quatre, et pas un pour prévenir les autres qu’on mange.","Quatre chats ! Quatre ! Et pas un pour prévenir les autres qu'on mange !",.85,.4),
('el_neree','el','7601',"Αναπνέεις! Η θάλασσα σε ξέβρασε μαζί με τις σανίδες του καραβιού σου.","Αναπνέεις! Η θάλασσα σε ξέβρασε μαζί με τις σανίδες του καραβιού σου.",.7,.2),
('el_ariane','el','12080',"Υφαίνω. Είναι μακρύ, είναι κόκκινο, και δεν παραπονιέται ποτέ.","Υφαίνω. Είναι μακρύ, είναι κόκκινο, και δεν παραπονιέται ποτέ.",.6,.2),
('la_legion','it','1406',"Consiste! Hac transire non licet.","Consìste! Ac transìre non lìcet!",.85,.2),
('la_tram','it','2465',"Linea prima. Proxima statio: Colosseum.","Lìnea prima. Pròcsima stazio: Colossèum.",.4,.3),
('la_marche','it','5207',"Panis recens! Panis calidus! Denario uno!","Panis rècens! Panis càlidus! Denàrio uno!",.9,.2),
('la_senateur','it','4193',"Roma numquam cecidit. Tu autem cades.","Roma nùmquam cècidit. Tu àutem... cades!",.75,.2)]
if __name__=='__main__':
    os.makedirs('test',exist_ok=True);m=charge();R=json.load(open('test/r.json')) if os.path.exists('test/r.json') else {}
    for g in(1,2):
        for n,la,v,_,t,ex,cf in L:
            f=f'test/{n}_{g}.wav'
            if os.path.exists(f):continue
            t0=time.time();x,sr=dit(m,t,la,v,ex,cf,.8,g*7);sf.write(f,x,sr);print(n,g,round(len(x)/sr,1),'s en',round(time.time()-t0),flush=True)
    print('FINI',flush=True)
