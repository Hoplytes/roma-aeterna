#!/bin/sh
# Remet les sources à la place attendue par les scripts, sans rien écraser.
set -e
ici=$(cd "$(dirname "$0")" && pwd)
place() { if [ -e "$2" ]; then echo "déjà là : $2"; else mkdir -p "$(dirname "$2")"; cp -r "$ici/$1" "$2"; echo "copié : $2"; fi; }
for j in nostos halogene rome voix; do place "$j" "/home/claude/$j"; done
place paname-3d /home/claude/paris; place paname-pixels /home/claude/iso; place outils-paris /home/claude/tools
