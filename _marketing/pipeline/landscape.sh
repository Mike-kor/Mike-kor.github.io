#!/usr/bin/env bash
# 세로 트레일러(1080x1920) → 가로 1920x1080 판: 흐린 배경 + 가운데 세로 화면. 소리는 그대로.
#   bash _marketing/pipeline/landscape.sh in.mp4 out.mp4
set -euo pipefail
ffmpeg -v error -y -i "$1" -filter_complex \
  "[0:v]scale=1920:1080:force_original_aspect_ratio=increase,crop=1920:1080,boxblur=30:2,eq=brightness=-0.25[b];[0:v]scale=-2:1080[f];[b][f]overlay=(W-w)/2:0" \
  -c:v libx264 -crf 20 -preset medium -pix_fmt yuv420p -c:a copy -movflags +faststart "$2"
