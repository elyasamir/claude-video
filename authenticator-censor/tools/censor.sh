#!/bin/bash
# Blur the three account-name labels in Google Authenticator while it is
# full screen (0-37.13s), then blur the whole frame through the app switcher (37.13-45.15s).
# usage: tools/censor.sh input.mp4 output.mp4
set -e
IN="$1"; OUT="$2"; T1=37.13; T2=45.15
B="boxblur=16:8"
ffmpeg -v error -stats -y -i "$IN" -filter_complex "\
[0:v]split=4[m][a][b][c];\
[a]crop=270:72:622:571,$B[ab];\
[b]crop=1066:70:62:868,$B[bb];\
[c]crop=270:72:622:1161,$B[cb];\
[m][ab]overlay=622:571:enable='lt(t,$T1)'[v1];\
[v1][bb]overlay=62:868:enable='lt(t,$T1)'[v2];\
[v2][cb]overlay=622:1161:enable='lt(t,$T1)',gblur=sigma=45:enable='between(t,$T1,$T2)',format=yuv420p[v]" \
 -map "[v]" -map 0:a? -c:v libx264 -preset medium -crf 20 -c:a copy -movflags +faststart "$OUT"
