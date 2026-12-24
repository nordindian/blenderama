#!/bin/bash
# final.sh FRAMES_DIR MIX.wav OUT.mp4 : 12 pictures a second -> 1080x1920, with the early subscribe pop-up (5.0-7.3 s)
H=$(dirname "$(realpath "$0")")
ffmpeg -v error -y -framerate 12 -i "$1/%04d.png" -loop 1 -framerate 12 -i "$H/pill.png" -i "$2" -filter_complex "[0]scale=1080:1920:flags=lanczos,unsharp=5:5:0.5:5:5:0[b];[1]format=rgba[p];[b][p]overlay=x=(W-w)/2:y='1290+if(lt(t,5.35),900*pow(max(0,1-(t-5)/0.3),2)-60*sin(3.14*clip((t-5)/0.35,0,1)),0)':enable='between(t,5.0,7.34)':shortest=1:format=gbrp,fps=24,scale=out_color_matrix=bt709:out_range=tv,format=yuv420p[v]" -map "[v]" -map 2:a -c:v libx264 -preset slow -crf 17 -color_primaries bt709 -color_trc bt709 -colorspace bt709 -c:a aac -b:a 192k -ar 48000 -movflags +faststart -t 46.25 "$3"
