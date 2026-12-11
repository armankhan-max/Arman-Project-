#!/usr/bin/env bash
# One-time setup on a fresh machine (run from obsidian_files/): installs tools and downloads voice + map data.
set -e
apt-get update -qq
apt-get install -y -qq libegl1 espeak-ng ffmpeg blender fonts-bebas-neue fonts-ibm-plex fonts-courier-prime || true
pip install -q kokoro-onnx soundfile scipy skia-python pillow numpy huggingface_hub
python3 pipeline/setup_models.py
echo "ready"
