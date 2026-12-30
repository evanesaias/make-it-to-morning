#!/bin/sh
# Run once in a fresh workspace, from anywhere. Puts the kit at /home/claude/studio.
set -e
HERE=$(cd "$(dirname "$0")" && pwd)
[ -e /home/claude/studio ] || ln -s "$HERE" /home/claude/studio
pip install --break-system-packages --root-user-action=ignore -q kokoro-onnx soundfile cairocffi pocketsphinx opencv-python-headless scipy numpy
pip install --break-system-packages --root-user-action=ignore -q pyworld || echo 'no pyworld: whispered() in sound_cave.py will not work'
mkdir -p ~/.fonts /home/claude/models/kokoro "$HERE/out/v" && cp "$HERE"/fonts/*.ttf ~/.fonts/ && fc-cache -f
cd /home/claude/models/kokoro
for f in kokoro-v1.0.onnx voices-v1.0.bin; do [ -s $f ] || curl -sSL --fail -o $f "https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/$f"; done
echo ready
