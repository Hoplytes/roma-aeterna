#!/bin/bash
# assemble les quatre mondes dans fusion/out
cd /home/claude/fusion/out
for p in nostos2:nostos paris2:paris rome:rome halogene2:halogene; do s=/home/claude/${p%%:*}/out; m=${p##*:}; mkdir -p $m; rsync -a --delete $s/ $m/ 2>/dev/null || { rm -rf $m; cp -r $s $m; }
 sed -i 's#for (const o of J.obj) if (o.act \&\& !o.fini) { const d = D2(o.x - p.x, o.z - p.z);#for (const o of J.obj) if (o.act \&\& !o.fini) { const d = D2(o.x - p.x, o.z - p.z) - (o.prio || 0);#' $m/js/jeu.js; grep -c 'o.prio' $m/js/jeu.js
 sed -i "s#<script type=\"module\" src=\"js/jeu.js\"></script>#<script>try{parent.postMessage({ici:1},\"*\")}catch{}</script><script type=\"module\" src=\"js/jeu.js\"></script><script type=\"module\" src=\"../js/epoque.js?m=$m\"></script>#" $m/index.html; grep -c epoque.js $m/index.html; done
# 256 Mo au plus : le grec et le latin sont un peu plus comprimés ici
rsync -a --delete /home/claude/voix3/leger_el/ nostos/voix/el/ || { rm -rf nostos/voix/el; cp -r /home/claude/voix3/leger_el nostos/voix/el; }; rsync -a --delete /home/claude/voix3/leger_la/ rome/voix/la/ 2>/dev/null || { rm -rf rome/voix/la; cp -r /home/claude/voix3/leger_la rome/voix/la; }
(cd /home/claude/fusion && python3 groupe_voix.py)
du -sh .; find . -type f | wc -l
