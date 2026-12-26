#!/bin/bash
# Prépare un environnement neuf : relie /home/claude/rome à ce dossier et installe les outils de fabrication et d'essai.
ici=$(cd "$(dirname "$0")" && pwd)
if [ "$ici" != /home/claude/rome ] && [ ! -e /home/claude/rome ]; then mkdir -p /home/claude && ln -s "$ici" /home/claude/rome && echo "relié : /home/claude/rome"; fi
python3 -c 'import playwright, numpy, cv2, PIL' 2>/dev/null || pip install --break-system-packages -q playwright numpy opencv-python-headless pillow
python3 - <<'P' || playwright install --with-deps chromium
from playwright.sync_api import sync_playwright
with sync_playwright() as p: p.chromium.launch().close()
P
echo prêt
