# Consignes pour Claude

Ce dépôt contient **Roma Aeterna**, un jeu d'aventure en pixel art isométrique, dans une Rome moderne et sombre. Il se joue dans le navigateur, sans moteur ni bibliothèque externe. Théo dirige le projet ; il est product manager et parle français.

## À lire avant de commencer
| Sujet | Fichier |
| --- | --- |
| Monde, lieux, ambiance | `docs/univers.md` |
| Scénario, personnages, dialogues | `docs/histoire.md` |
| Règles, combat, équilibrage | `docs/gameplay.md` |
| Ce qu'on fait ensuite, et décisions prises | `docs/priorites.md` |

Seul le dossier `rome/` est vivant. `paris/`, `halogene*/`, `nostos*/`, `fusion/`, `paname-*/`, `outils-paris/` et `voix/` sont d'anciens mondes : ne pas y toucher sans demande explicite.

## Qui fait quoi
- **Une discussion de réflexion** (univers, histoire, gameplay) ne modifie que `docs/`. Elle peut montrer des maquettes, jamais changer `rome/`.
- **Un chantier** modifie `rome/`. Un seul chantier à la fois : `jeu.js` et `quetes.js` sont de gros fichiers aux lignes très longues, deux modifications parallèles se gêneraient.
- Une décision de Théo se note aussitôt dans le document concerné, datée. Une idée de Claude reste marquée « proposition » tant que Théo ne l'a pas validée.

## Façon de travailler
- Répondre en français, tutoyer, faire court. Dire ce qui a changé dans le jeu, pas comment.
- Textes du jeu en français, apostrophes typographiques (’), pas de tiret cadratin. Ton sombre et sérieux.
- Ce que Claude ne peut pas juger (sons, difficulté, plaisir de jeu), le dire et demander à Théo d'essayer.
- Pour un changement visible important : maquette, accord de Théo, puis mise en jeu.
- Branche par chantier, puis fusion dans `main` quand Théo a essayé et dit oui.

## Démarrer dans un environnement neuf
```sh
rome/prepare.sh            # relie /home/claude/rome à ce dépôt et installe les outils Python
cd /home/claude/rome
python3 essai.py           # lance le jeu sans écran, marche, entre dans une pièce, capture dans /tmp/essai.png
python3 -m http.server -d out 8000   # pour y jouer dans un navigateur
```
Les images finies (`rome/out/monde/`) sont dans le dépôt : le jeu démarre tout de suite. Les photos brutes (`rome/bake/`) n'y sont pas, elles se recalculent.

## Où est quoi dans `rome/`
| Fichier | Rôle |
| --- | --- |
| `out/index.html` | Interface, menus, styles |
| `out/js/jeu.js` | Déplacements, combat, voiture, carte, menus, boucle de jeu |
| `out/js/quetes.js` | Histoire, quêtes, habitants : la plupart des textes |
| `out/js/pieces.js` | Neuf intérieurs : portes, activités et leurs textes |
| `out/js/police.js` | Passants, sang, avis de recherche, prétoriens |
| `out/js/moteur.js`, `lumiere.js` | Affichage, éclairage, météo |
| `out/js/son.js`, `auto.js`, `musique.js` | Bruitages, moteur de la voiture, musique |
| `out/js/arene.js` | Arène d'essai du nouveau combat, ouverte depuis l'écran titre ; réglages en tête de fichier |
| `src/arene.mjs`, `arene.py` | Images de l'arène : le corps du héros et chaque arme sont des planches séparées |
| `bruits.py` | Bruitages du combat : monte de vrais enregistrements du domaine public dans `out/son/` (sources dans `out/son/SOURCES.txt`) |
| `src/*.mjs` | Modèles de la ville, des pièces et des personnages |
| `cuire.py`, `sprites.py`, `proc.py`, `pj.py` | Fabrication des images |

Refaire les images : tout avec `tout.sh` puis `pieces.sh` (long). Les neuf pièces seules : `python3 pj.py [noms]` puis `python3 proc.py pieces`. Les personnages : `python3 sprites.py`.

## Pièges connus
- Une ligne de JavaScript contient souvent plusieurs instructions : un commentaire `//` au milieu couperait la suite. Utiliser `/* */`.
- La caméra regarde les faces tournées vers −x et +z. L'angle ne change jamais.
- Les intérieurs sont placés à x > 1000 ; `E.ici` donne la pièce en cours.
- `docs/histoire.md` résume `quetes.js` : si l'un change, mettre l'autre à jour.

## Vérifier avant de livrer
| Commande | Vérifie |
| --- | --- |
| `python3 essai.py` | Le jeu démarre, aucune erreur |
| `SEC=1 python3 t1.py` | L'histoire principale jusqu'à la fin. Le robot n'abat pas toujours les aigles de l'aqueduc : si le test s'arrête là, le relancer |
| `SEC=1 python3 t2.py` | Les quêtes annexes et la sauvegarde |
| `SEC=1 python3 t9.py` | Toutes les activités des neuf pièces ; chercher « !!! » |
| `SEC=1 python3 t13.py` | Le voyage rapide vers chaque lieu |
| `python3 c1.py` | La voiture suit la direction appuyée |
| `python3 ta.py` | L'arène d'essai : chaque règle du combat, puis un robot contre chaque adversaire (`SEUL=voyou` pour un seul) |

## Mettre le jeu à jour
Théo joue à la version en ligne, un artefact privé : https://claude.ai/artifact/EM9XhDQh9D6csz1LFKC2KM (identifiant `6c16ef2d-324d-45ec-8cef-42f87d44e2a4`). Un chantier terminé met à jour **ce même artefact**, sans en créer un autre, en n'envoyant que les fichiers changés de `rome/out/`. Puis enregistrer dans Git.
