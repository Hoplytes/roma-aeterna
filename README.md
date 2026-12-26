# Roma Aeterna, et les autres mondes en pixels

**Pour travailler sur le jeu** : consignes dans [CLAUDE.md](CLAUDE.md), puis [univers](docs/univers.md), [histoire](docs/histoire.md), [gameplay](docs/gameplay.md) et [priorités](docs/priorites.md).

Jeux d'aventure en pixel art isométrique, jouables dans le navigateur, sans bibliothèque ni moteur externe.

| Dossier | Contenu | État |
| --- | --- | --- |
| `rome/` | **« Roma Aeterna »**, le jeu en cours : histoire sombre, armes à feu, voiture, tram | En cours |
| `paris/` | « Le Dernier Levain » : Paris, combats à la baguette | Terminé |
| `halogene/` | Ville cyberpunk, « Trente ans de pluie. Une seule livraison. » | Terminé |
| `nostos/` | Île de la Grèce antique | Terminé |
| `fusion/` | « Les Portes du temps » : le menu qui relie les quatre mondes | En pause |
| `voix3/` | Fabrication des voix avec Chatterbox (français, latin, grec) | |
| `paname-pixels/` | Paris en 2D isométrique, façon GTA à l'ancienne | Terminé, gardé tel quel |
| `paname-3d/` | Première balade dans Paris, en 3D, et ses données | Archive |
| `outils-paris/` | Scripts de fabrication des deux premiers Paris | Archive |
| `voix/` | Premières voix (Piper) et essais Chatterbox | Archive |

## Comment ça marche
Dans `nostos/`, `halogene/`, `rome/` et `paris/` :

- `src/` décrit la ville, les personnages et les matières en JavaScript ;
- `cuire.py` photographie la ville par morceaux, `sprites.py` les personnages ;
- `proc.py` transforme ces photos en pixel art et remplit `out/monde/` ;
- `out/` est le jeu lui-même : `index.html`, `js/`, `font/`, `voix/`.

Les images de `rome/out/monde/` sont dans le dépôt : Roma Aeterna démarre tout de suite. Celles des autres mondes n'y sont pas, elles se recalculent, et ces jeux ne démarrent pas sans elles.

## Roma Aeterna
- Les textes sont dans `rome/out/js/quetes.js` et `rome/out/js/pieces.js`.
- Les voix sont coupées (`VOIX = 0` dans `rome/out/js/son.js`) en attendant que l'histoire soit validée. Elles seront en latin seulement.
- L'ancienne version (« Roma 2026 », avec ses voix) est dans l'historique, au commit `f94683c`.
- `fusion/assemble.sh` recopie le dossier `rome` : pour refaire les Portes du temps telles quelles, partir de ce même commit.

## Refaire un monde
Les scripts attendent les dossiers dans `/home/claude`. `./restaure.sh` les y copie sans rien écraser.

```sh
pip install playwright numpy opencv-python-headless pillow
playwright install chromium
./restaure.sh
cd /home/claude/halogene
python3 cuire.py grille && python3 sprites.py
python3 cuire.py nuit,sol,id 40 64 0 1          # intérieurs
python3 cuire.py jour,soir,nuit,sol,id 0 9 0 6  # ville
python3 proc.py
python3 -m http.server -d out 8000
```

- Halogène a besoin de la police Noto Sans CJK JP pour ses enseignes japonaises.
- `paris/` reprend le moteur de Rome : `outils/pj.py` et `outils/pq.py` fabriquent ses fichiers `out/js/` à partir de ceux de `rome/`.
- Dans `fusion/`, Halogène et Nostos ont des personnages redessinés (dossiers `halogene2/` et `nostos2/`) ; les deux jeux d'origine ne changent pas.
- `fusion/assemble.sh` copie les quatre mondes dans `fusion/out/`.
- Les voix demandent les modèles Piper `upmc` et `siwis` ; les enregistrements sont déjà dans `out/voix/`.

## Voix
`voix3/extrait.mjs` relève toutes les répliques d'un jeu, `prend.py <jeu> <langue>` les enregistre avec Chatterbox Multilingual (MIT) et réécoute chaque prise avec Whisper, `monte.py` ajoute les effets et range les mp3 dans `out/voix/`. Les voix de référence viennent du corpus CML-TTS (CC BY 4.0). Il faut Python 3.11, `chatterbox-tts==0.1.7` et une copie de github.com/resemble-ai/chatterbox.

## Licences
Voir `out/LICENSE.txt` dans chaque jeu : les voix et les polices ont leurs propres licences.
