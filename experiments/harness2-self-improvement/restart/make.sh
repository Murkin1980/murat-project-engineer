#!/bin/sh
set -eu
ffmpeg -nostdin -v error -f lavfi -i 'testsrc2=size=832x480:rate=16:duration=1' -c:v libx264 -threads 2 -preset veryfast -pix_fmt yuv420p -an -n clip.mp4
