# Et si tu pouvais revenir 5 minutes en arrière ?

A narrated French cartoon: flat 2D puppets inside a baked 3D New York. Version 1 (English) is kept in `v1/`.

| Step | Command (`VIDEO_WORK` = scratch folder) |
|---|---|
| Photo assets | `python src/photo.py` (PolyHaven HDRIs / leaf scans) |
| 3D sets | `python src/sets.py`, then `blender -b -P src/bake.py -- <set dir> <samples> <threads> <scale>` |
| Cars | `blender -b -P src/cars.py -- <sets dir>` |
| Narrator + hero voices | `python src/xi.py N 1`, `python src/xi.py YOU 1` (key file path in `XI_KEY_FILE`, never stored here) |
| Other voices | `python src/tts.py <i> <n>`, check all with `python src/voqc.py` |
| Timing | `python src/timeline.py` |
| Check shots | `python src/chk.py`, contact sheet: `python src/prev.py out.png 5 384 shots 0 25` |
| Render | `python src/render.py 4 <0..3> <out dir>` (four processes, resumable) |
| Sound | `python src/mix.py` |
| Final file + captions | `bash src/final.sh` |

`script.txt` holds the script, `src/shots1.py` and `src/shots2.py` the shot list, `src/kit.py` shared props and inserts.
`src/rig.py` draws every body from a code skeleton: collarbones, shoulders, elbows, wrists, knuckles, knees and feet are joints.

## Credits
- Photo textures, HDRIs and leaf scans: Poly Haven (CC0)
- Voices: narrator and hero made with ElevenLabs; all others Chatterbox Multilingual (MIT) driven by synthetic Piper reference voices. No real person's voice was cloned.
- Music: Kevin MacLeod (incompetech.com), licensed under Creative Commons Attribution 4.0:
  Investigations, Sneaky Snitch, Carefree, Airport Lounge, Hidden Agenda, Fluffing a Duck, Local Forecast - Elevator, Heartbreaking,
  Scheming Weasel (faster version), Marty Gots a Plan, Wallpaper, Long Note Two, Volatile Reaction, Prelude and Action, Rising Tide,
  Quirky Dog, Life of Riley, Bossa Antigua
- Sound effects: real recordings by Joseph Sardin, BigSoundBank.com / LaSonotheque.org (CC0)
