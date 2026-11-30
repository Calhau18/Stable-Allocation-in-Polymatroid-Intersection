#!/bin/bash
# Render slides in parallel (one media dir per scene to avoid cache races).
#   ./render.sh            -> all scenes, 720p (use --quality=h for 1080p; -qh is eaten by manim-slides as -h)
#   ./render.sh -ql        -> all scenes, low quality (fast preview)
#   ./render.sh -ql S19_Run S15_Stability   -> only some scenes
cd "$(dirname "$0")"
Q="--quality=m"
if [[ "$1" == -q* || "$1" == --quality* ]]; then Q="$1"; shift; fi
SCENES="${@:-$(cat scenes.txt)}"
mkdir -p logs
printf "%s\n" $SCENES | xargs -P "$(nproc)" -I{} sh -c \
  "timeout 1800 bin/manim-slides render $Q --media_dir media/{} slides.py {} > logs/{}.log 2>&1 && echo 'ok    {}' || echo 'FAIL  {}  (see logs/{}.log)'"
