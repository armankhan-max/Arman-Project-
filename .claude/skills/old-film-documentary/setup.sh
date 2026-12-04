#!/usr/bin/env bash
# One-time setup for a fresh cloud session. Run from the NEW project folder (e.g. videos/<slug>).
# Usage: bash "$SKILL/setup.sh"   (SKILL = path of this skill folder)
set -e
SKILL="$(cd "$(dirname "$0")" && pwd)"
mkdir -p tools plan ai comp sheets frames stock/fsa stock/films fonts tts
cp "$SKILL"/tools/*.py tools/
pip install -q --index-url https://download.pytorch.org/whl/cpu torch 2>&1 | tail -1 || true
pip install -q diffusers transformers accelerate safetensors kokoro-onnx soundfile opencv-python-headless scipy pillow faster-whisper 2>&1 | tail -1 || true
[ -f tts/kokoro-v1.0.onnx ] || curl -sL -o tts/kokoro-v1.0.onnx https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/kokoro-v1.0.onnx
[ -f tts/voices-v1.0.bin ] || curl -sL -o tts/voices-v1.0.bin https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/voices-v1.0.bin
G=https://raw.githubusercontent.com/google/fonts/main/ofl
[ -f fonts/Playfair.ttf ] || curl -sL -o fonts/Playfair.ttf "$G/playfairdisplay/PlayfairDisplay%5Bwght%5D.ttf"
[ -f fonts/Caveat.ttf ] || curl -sL -o fonts/Caveat.ttf "$G/caveat/Caveat%5Bwght%5D.ttf"
python3 - <<'PY'
from huggingface_hub import snapshot_download
snapshot_download('stabilityai/sdxl-turbo', allow_patterns=['*.json','*.txt','text_encoder/*.fp16.safetensors','text_encoder_2/*.fp16.safetensors','unet/*.fp16.safetensors','vae/*.fp16.safetensors','tokenizer*/*','scheduler/*'])
print("sdxl-turbo ready")
PY
ls -la tts fonts
echo SETUP_OK
