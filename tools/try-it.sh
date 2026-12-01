#!/bin/sh
# The README "try it" GIF: init, build and open on a copy of examples/sample, typed in a terminal, ending on the page.
# usage: tools/try-it.sh [out.gif]   (needs Python 3.11+ as $PYTHON, node >= 22, Chrome, gifski)
set -e
ROOT=$(cd "$(dirname "$0")/.." && pwd); OUT=${1:-$ROOT/docs/img/try-it.gif}; PY=${PYTHON:-python3}; FPS=12
TMP=$(cd "$(mktemp -d)" && pwd -P); P=$TMP/project; mkdir "$P"; cp -R "$ROOT/examples/sample/crumb" "$P/"
cd "$P"
run() { PYTHONPATH="$ROOT" "$PY" -m code_strata "$@" 2>&1 | sed "s#$P/##g"; }
run init . > "$TMP/init.txt"
run build . > "$TMP/build.txt"
TRY_IT_DIR=$TMP node "$ROOT/tools/record.mjs" "$P/strata.html" "$TMP/frames" "$FPS" "$ROOT/tools/story-try-it.mjs"
ffmpeg -loglevel error -y -i "$TMP/frames/f%04d.jpg" -vf scale=880:-1:flags=lanczos "$TMP/frames/p%04d.png"
gifski --fps "$FPS" --width 880 --quality 90 --motion-quality 100 -o "$OUT" "$TMP"/frames/p*.png
rm -rf "$TMP"; ls -l "$OUT"
