#!/bin/sh
# frames dir -> tour.gif (640px, 10 fps, under 600 KB, for the README) + tour.mp4 / tour.webm (1280x720). Needs ffmpeg + gifski.
set -e
FR=${1:?frames dir}; OUT=${2:-docs/img}; FPS=${3:-20}
PNG=$(mktemp -d)
ffmpeg -loglevel error -y -framerate "$FPS" -i "$FR/f%04d.jpg" -vf fps=10,scale=640:-1:flags=lanczos "$PNG/f%04d.png"
gifski --fps 10 --width 640 --quality 25 --motion-quality 25 -o "$OUT/tour.gif" "$PNG"/f*.png
ffmpeg -loglevel error -y -framerate "$FPS" -i "$FR/f%04d.jpg" -c:v libx264 -crf 20 -pix_fmt yuv420p -movflags +faststart "$OUT/tour.mp4"
ffmpeg -loglevel error -y -framerate "$FPS" -i "$FR/f%04d.jpg" -c:v libvpx-vp9 -crf 34 -b:v 0 "$OUT/tour.webm"
rm -rf "$PNG"; ls -l "$OUT"/tour.*
