#!/bin/sh
# README stills: the 1280x720 captures -> 880 px WebP (the README's display width), plus the PyTorch poster. Needs cwebp.
# usage: tools/media.sh   (writes docs/img/*.webp; the PNG masters stay, other tools read them)
set -e
cd "$(dirname "$0")/.."
for f in hero-dark hero-light layers-dark layers-light rules-dark; do
  cwebp -quiet -q 88 -m 6 -sharp_yuv -resize 880 0 docs/img/$f.png -o docs/img/$f.webp
done
cwebp -quiet -q 88 -m 6 -sharp_yuv -resize 880 0 examples/pytorch/rings-dark.png -o docs/img/poster-pytorch.webp
ls -l docs/img/*.webp
