#!/bin/sh
# Source FR : /home/claude/src/index.fr.html (à éditer). Tout le reste est généré.
set -e
cp /home/claude/src/index.fr.html /home/claude/ph-repo/index.html
python3 /home/claude/tr_nl.py
python3 /home/claude/tr_uk.py
python3 /home/claude/build_oeuvres.py
