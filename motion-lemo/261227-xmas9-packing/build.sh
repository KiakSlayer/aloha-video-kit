#!/bin/sh
# Aloha Montage: one-command build of a film from content.json.
# reading check -> sound events -> picture -> score and foley -> master (-14 LUFS, grain 3) -> poster.
# Needs a page server and headless Chrome: run it through
#   bash kit.sh film build <this folder>
set -e
HERE=$(cd "$(dirname "$0")" && pwd)
LIB=${LIB:-$HOME/lemo-opuscar}
export LIB
[ -f "$LIB/core/render/video.mjs" ] || { echo "set LIB to the Lemo-Opuscar library folder"; exit 1; }
PY="$LIB/.venv/bin/python"
OUT=${OUT:-$HERE/out}
NAME=${NAME:-film}
mkdir -p "$OUT"
for l in vsco2ce vcsl; do [ -d "$LIB/core/audio/instruments/$l" ] || (cd "$LIB" && sh tools/fetch.sh instruments $l); done
cd "$LIB"
node core/render/readcheck.mjs "$HERE" --size 1080x1920 --step 0.05
node core/render/events.mjs "$HERE" --size 1080x1920
node core/render/video.mjs "$HERE" --size 1080x1920 --fps 30 --workers ${WORKERS:-4} --out "$HERE/out/video.mp4"
"$PY" "$HERE/audio/mix.py"
sh core/render/mux.sh "$HERE/out/video.mp4" "$HERE/out/mix.wav" "$OUT/$NAME.mp4" 30 3
node core/render/still.mjs "$HERE" 11.5 --size 1080x1920 --prefix poster_ --out "$HERE/stills"
cp "$HERE/stills/poster_11.5.jpg" "$OUT/$NAME.jpg"
echo "done: $OUT/$NAME.mp4"
