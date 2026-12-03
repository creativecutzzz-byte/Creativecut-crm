#!/usr/bin/env bash
# Package the creative-cut-instagram-studio skill as a self-contained zip (SKILL.md + scripts + templates + assets + examples).
set -euo pipefail
cd "$(dirname "$0")/.."
OUT=exports/creative-cut-instagram-studio.zip; STAGE=$(mktemp -d)/creative-cut-instagram-studio
mkdir -p "$STAGE" exports
cp -r skill/creative-cut-instagram-studio/. "$STAGE/"
mkdir -p "$STAGE/scripts" && cp scripts/{run_month.py,build.py,render.js,harvest_youtube.py,analyze.py,channel_baseline.py,shortlist_csv.py,contact_sheet.py,queries.txt} "$STAGE/scripts/"
cp -r templates assets DESIGN-SYSTEM.md "$STAGE/"
rm -f "$OUT"; (cd "$(dirname "$STAGE")" && zip -qr - creative-cut-instagram-studio) > "$OUT"
echo "$OUT ($(du -h "$OUT" | cut -f1))"
