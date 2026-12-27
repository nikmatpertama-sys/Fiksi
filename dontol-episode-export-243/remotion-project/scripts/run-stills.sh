#!/bin/bash
# QC stills lokal: headless shell + lib nss + font DejaVu (canvas text ikut terender).
cd "$(dirname "$0")/.." || exit 1
export LD_LIBRARY_PATH=/tmp/chromedeps/usr/lib/x86_64-linux-gnu:/tmp/fontroot/usr/lib/x86_64-linux-gnu
export FONTCONFIG_FILE=/tmp/fontroot/fonts.conf
FRAMES="$1"; OUT="$2"; SCALE="${3:-0.5}"; COMP="${4:-Dontol2Anim}"
mkdir -p "$OUT"
exec node scripts/stills-batch.mjs "$FRAMES" "$OUT" "$SCALE" "$COMP"
