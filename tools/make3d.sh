#!/bin/bash
# Build one episode in the 3D toon look.  Usage: tools/make3d.sh s2e24   (run from repo root)
# Needs: bash tools/setup.sh, pip install bpy (Blender as a python module), episodes/<ep>/shots.py in the 3D schema (see engine3d/README.md)
set -e
EP=$1; ROOT=$(pwd); W=$ROOT/work/$EP; O=$ROOT/out/$EP
mkdir -p $W $O
cp engine/tts.py engine/tl.py engine/sound.py $W/
cp engine3d/*.py $W/
cp episodes/$EP/shots.py $W/
cd $W
python3 tts.py && python3 tl.py
python3 render3d.py 2>&1 | grep -vE "CUEW|^Fra:|Sample|Synchroniz|Updating|Loading|Freestyle" || true
python3 comp3d.py
python3 sound.py
ffmpeg -y -loglevel error -i video_noaudio.mp4 -i mix.wav -c:v copy -af loudnorm=I=-14:TP=-1.5:LRA=11 -c:a aac -b:a 128k -ar 48000 -shortest -movflags +faststart $O/video.mp4
cp captions.srt $O/captions.srt
ls -la $O
