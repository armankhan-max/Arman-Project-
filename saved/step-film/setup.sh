#!/usr/bin/env bash
# bash setup.sh picture | listen | voice | all     (Linux. macOS and WSL should work but are less tested.)
set -euo pipefail
cd "$(dirname "$0")"; mkdir -p env
command -v ffmpeg >/dev/null || { (command -v apt-get >/dev/null && { sudo -n apt-get update -qq || apt-get update -qq; } && { sudo -n apt-get install -y -qq ffmpeg || apt-get install -y -qq ffmpeg; }) || { echo "Install ffmpeg first"; exit 1; }; }
command -v uv >/dev/null || python3 -m pip install -q --user uv || python3 -m pip install -q --break-system-packages uv
UV="$(command -v uv || echo "$HOME/.local/bin/uv")"
picture() {
  [ -x env/picture/bin/python ] || "$UV" venv -q -p 3.13 env/picture
  "$UV" pip install -q -p env/picture/bin/python -r requirements-picture.txt
  if ! env/picture/bin/python -c "import skia, bpy" 2>/dev/null; then # headless machines lack a few system libraries
    apt-get install -y -qq libegl1 libgl1 libxkbcommon0 libsm6 libice6 libxi6 libxxf86vm1 libxfixes3 libxrender1 2>/dev/null || sudo -n apt-get install -y -qq libegl1 libgl1 libxkbcommon0 libsm6 libice6 libxi6 libxxf86vm1 libxfixes3 libxrender1
    env/picture/bin/python -c "import skia, bpy"
  fi
  env/picture/bin/python unpack.py
  echo "picture ready"
}
voice() { # about 11 GB of models from huggingface.co
  [ -x env/voice/bin/python ] || "$UV" venv -q -p 3.12 env/voice
  "$UV" pip install -q -p env/voice/bin/python --index-strategy unsafe-best-match -r requirements-voice.txt
  HF_HOME="$PWD/env/models" env/voice/bin/python get_models.py
  echo "voice ready"
}
listen() { # reads the person's own recording
  [ -x env/listen/bin/python ] || "$UV" venv -q -p 3.12 env/listen
  "$UV" pip install -q -p env/listen/bin/python faster-whisper==1.2.1 soundfile numpy
  echo "listen ready"
}
case "${1:-all}" in listen) listen;; picture) picture;; voice) voice;; all) picture; listen; voice;; *) echo "picture | listen | voice | all"; exit 1;; esac
