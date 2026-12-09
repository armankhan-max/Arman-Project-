#!/bin/bash
# Set up a work folder for one video.  Usage:  bash engine/setup.sh <workdir>
# Copies the engine code, links fonts + map data, downloads the free models once
# (Kokoro TTS + u2net cutout) into engine/.models (git-ignored), installs python deps if missing.
set -e
E=$(cd "$(dirname "$0")" && pwd)
W=${1:?usage: setup.sh <workdir>}
mkdir -p "$W"/{code,img,broll,vo,seg,stills,dl}
cp -n "$E"/code/*.py "$W"/code/ 2>/dev/null || true
[ -f "$W/code/imgmap.json" ] || echo '{}' > "$W/code/imgmap.json"
ln -sfn "$E/fonts" "$W/fonts"; ln -sfn "$E/geo" "$W/geo"
M="$E/.models"; mkdir -p "$M"
dl() { [ -s "$M/$1" ] || curl -sL --retry 4 -o "$M/$1" "$2"; }
dl kokoro-v1.0.onnx https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/kokoro-v1.0.onnx
dl voices-v1.0.bin  https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/voices-v1.0.bin
dl u2net.onnx       https://huggingface.co/tomjackson2023/rembg/resolve/main/u2net.onnx
ln -sfn "$M" "$W/tts"; ln -sfn "$M" "$W/rembg"
python3 -c "import kokoro_onnx, onnxruntime, soundfile, scipy, PIL, numpy" 2>/dev/null || pip install -q kokoro-onnx onnxruntime soundfile scipy pillow numpy
command -v ffmpeg >/dev/null || (apt-get install -y ffmpeg >/dev/null 2>&1 || echo "WARNING: ffmpeg missing")
echo "ready: $W   (export SCR=$W)"
