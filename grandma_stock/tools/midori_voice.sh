#!/usr/bin/env bash
# MIDORI voice preset (user-approved, car-wash video). Same voice every time.
#   bash tools/midori_voice.sh script.txt out_dir
# -> out_dir/vo.wav (tight pauses) + out_dir/transcript.{txt,json}
# Voice: Kokoro-82M jf_gongitsune (Japanese woman speaking English), speed 0.95,
# sentence gap 0.12 s, paragraph gap 0.3 s, long silences squeezed to 0.25 s.
# In project.py use: SPD = 1.0, VOICE_LUFS = -13.5 (mixlib adds the light reverb).
set -e
KIT="$(cd "$(dirname "$0")/.." && pwd)"
mkdir -p "$2"
python3 "$KIT/tools/tts_kokoro.py" "$1" "$2/vo_raw.wav" jf_gongitsune 0.95
ffmpeg -v error -y -i "$2/vo_raw.wav" -af "silenceremove=stop_periods=-1:stop_duration=0.4:stop_threshold=-45dB:stop_silence=0.25" "$2/vo.wav"
python3 "$KIT/tools/transcribe.py" "$2/vo.wav" "$2"
