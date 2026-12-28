#!/bin/bash
# contact sheet of a finished film: name fps cols
cd /home/claude/px; ffmpeg -y -v error -i out/$1.mp4 -vf "fps=${2:-2},scale=270:-1:flags=neighbor,tile=${3:-8}x${4:-4}" -frames:v 1 /tmp/cs_$1.png; ffprobe -v error -show_entries format=duration,size -of csv=p=0 out/$1.mp4; ffmpeg -v info -i out/$1.mp4 -af volumedetect -f null - 2>&1 | grep -E "mean|max"
