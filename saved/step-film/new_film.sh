#!/usr/bin/env bash
# bash new_film.sh my-film            -> films/my-film, ready for a new story
# bash new_film.sh demo --part1       -> with the shots of Glass Girl part 1, to study
set -euo pipefail
cd "$(dirname "$0")"; F="films/${1:?name}"; [ -e "$F" ] && { echo "$F exists"; exit 1; }
mkdir -p "$F"/{shots,notes,vo,build/a,build/b,build/la}; cp -r studio/anim studio/sets studio/tts "$F/"
R="$PWD/studio"; mkdir "$F/plates"; ln -s "$R"/plates/*.png "$R"/plates/*.json "$F/plates/"; ln -s "$R/sfx" "$R/music" "$F/"
ln -s "$PWD/env/models" "$F/tts/hf"
cp studio/kit/*.py "$F/shots/"; ln -s "$R/look" "$F/look"
if [ -n "${2:-}" ]; then # --part3: copy the shots and script of an example part
  P="example/${2#--}"; cp "$P"/*.py "$F/shots/"; cp "$P"/{script.txt,cues.json,pauses.json} "$F/notes/"
else
  printf '# id | SPEAKER | acting note | line\n' > "$F/notes/script.txt"
  printf '{"_start":0.3,"_same":0.1,"_change":0.16,"_section":0.6,"_tail":3.0}\n' > "$F/notes/pauses.json"
  echo 1.1 > "$F/notes/pace.txt"
  printf '{"bed":-3.5,"duck":-7.5,"music":[],"ambience":[]}\n' > "$F/notes/cues.json"
fi
echo "$F ready"
