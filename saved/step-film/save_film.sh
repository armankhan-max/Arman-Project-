#!/usr/bin/env bash
# bash save_film.sh NAME          keep the work in the repository (small: script, shots, voices as ogg, own sets)
# bash save_film.sh NAME restore  bring it back on a new machine
set -euo pipefail
cd "$(dirname "$0")"; N="${1:?name}"; F="$PWD/films/$N"; D="${SAVE_DIR:-$PWD/saved}/$N"
if [ "${2:-}" = restore ]; then
  bash setup.sh picture; [ -e "$F" ] || bash new_film.sh "$N"
  for d in notes shots anim sets; do cp -r "$D/$d/." "$F/$d/"; done
  cp "$D"/tts/*.py "$F/tts/"; cp -r "$D/tts/anchor/." "$F/tts/anchor/"; [ -e "$D/tts/tweaks.json" ] && cp "$D/tts/tweaks.json" "$F/tts/"
  mkdir -p "$F/tts/takes"; cp "$D"/lines/*.json "$F/tts/takes/" 2>/dev/null || true; [ -e "$D/lines.json" ] && cp "$D/lines.json" "$F/vo/"
  for o in "$D"/vo/*.ogg; do [ -e "$o" ] && ffmpeg -v error -y -i "$o" "$F/vo/$(basename "${o%.ogg}").wav"; done
  for p in "$D"/plates/*; do [ -e "$p" ] && cp "$p" "$F/plates/"; done; echo "$F restored"
else
  mkdir -p "$D"/{vo,lines,plates,tts}; for d in notes shots anim sets; do rm -rf "$D/$d"; cp -r "$F/$d" "$D/$d"; done
  cp "$F"/tts/*.py "$D/tts/"; cp -r "$F/tts/anchor" "$D/tts/"; [ -e "$F/tts/tweaks.json" ] && cp "$F/tts/tweaks.json" "$D/tts/"
  cp "$F"/tts/takes/*.line.json "$D/lines/" 2>/dev/null || true; [ -e "$F/vo/lines.json" ] && cp "$F/vo/lines.json" "$D/"
  for w in "$F"/vo/*.wav; do [ -e "$w" ] && ffmpeg -v error -y -i "$w" -c:a libvorbis -q:a 7 "$D/vo/$(basename "${w%.wav}").ogg"; done
  find "$F/plates" -type f -exec cp {} "$D/plates/" \; ; find "$D" -name __pycache__ -prune -exec rm -rf {} +; du -sh "$D"
fi
