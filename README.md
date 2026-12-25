# Roma Aeterna, et les autres mondes en pixels

Jeux d'aventure en pixel art isométrique, jouables dans le navigateur, sans bibliothèque ni moteur externe.

| Dossier | Contenu | État |
| --- | --- | --- |
| `rome/` | Rome en 2026, dans un empire qui n'est jamais tombé | Maquette d'un quartier (images dans `rome/maquettes/`) |
| `halogene/` | Ville cyberpunk, « Trente ans de pluie. Une seule livraison. » | Terminé |
| `nostos/` | Île de la Grèce antique | Terminé |
| `paname-pixels/` | Paris en 2D isométrique, façon GTA à l'ancienne | Terminé, sera remplacé par une carte plus petite |
| `paname-3d/` | Première balade dans Paris, en 3D, et ses données | Terminé |
| `outils-paris/` | Scripts de fabrication des deux Paris | Archive |
| `voix/` | Répliques et scripts d'enregistrement des voix | |

## Comment ça marche
Dans `nostos/`, `halogene/` et `rome/` :

- `src/` décrit la ville, les personnages et les matières en JavaScript ;
- `cuire.py` photographie la ville par morceaux, `sprites.py` les personnages ;
- `proc.py` transforme ces photos en pixel art et remplit `out/monde/` ;
- `out/` est le jeu lui-même : `index.html`, `js/`, `font/`, `voix/`.

Les images de `out/monde/` ne sont **pas** dans le dépôt : elles sont lourdes et se recalculent.
Sans elles, le jeu ne démarre pas.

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
- `rome/` réutilise les intérieurs d'Halogène, et sa version actuelle n'a ni quêtes ni combats.
- Les voix demandent les modèles Piper `upmc` et `siwis` ; les enregistrements sont déjà dans `out/voix/`.

## Nouvelles voix (essai)
`voix/chatterbox/` contient les essais avec Chatterbox Multilingual V3 (MIT) : `tele.py` télécharge le modèle et 35 voix de référence françaises (CML-TTS, CC BY 4.0), `lot.py` enregistre, `juge.py` relit les prises. Il faut Python 3.11, `chatterbox-tts==0.1.7` et une copie de github.com/resemble-ai/chatterbox dans `gh/`.

## Licences
Voir `out/LICENSE.txt` dans chaque jeu : les voix et les polices ont leurs propres licences.
