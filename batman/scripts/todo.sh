#!/usr/bin/env bash
# Rebuilds every size of both themes. Needs Python 3 (NumPy, Pillow) and rsvg-convert.
set -e
cd "$(dirname "$0")"
for t in perfil sentado; do
    export ESTILO=$t
    FORMATO=21x9 python3 fondo.py "$PWD" "../batman-$t-ultrawide"
    FRENTE4K=1 FORMATO=16x9 python3 fondo.py "$PWD" "../batman-$t-1440p"
    python3 escalar.py "../batman-$t-1440p" "../batman-$t-1080p" 1080
    python3 escalar.py "../batman-$t-1440p" "../batman-$t-4k" 2160 svg/front4k.png
done
