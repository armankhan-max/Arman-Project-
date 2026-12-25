# What If You Could Go Back 5 Minutes In Time?

A narrated cartoon: flat 2D puppets inside a baked 3D New York.

| Step | Command (`VIDEO_WORK` = scratch folder) |
|---|---|
| Photo assets | `python src/photo.py` (PolyHaven HDRIs / leaf scans) |
| 3D sets | `python src/sets.py`, then `blender -b -P src/bake.py -- <set dir> <samples> <threads> <scale>` |
| Cars | `blender -b -P src/cars.py -- <sets dir>` |
| Voices | `python src/voices.py`, `python src/tts.py`, check with `python src/voqc.py` |
| Timing | `python src/timeline.py` |
| Check shots | `python src/chk.py`, contact sheet: `python src/prev.py out.png 5 384 shots 0 25` |
| Render | `python src/render.py 4 <0..3> <out dir>` (four processes, resumable) |
| Sound | `python src/mix.py` |

`script.txt` holds the script, `src/shots1.py` and `src/shots2.py` hold the shot list.

## Credits
- Photo textures, HDRIs and leaf scans: Poly Haven (CC0)
- Voices: Chatterbox Turbo (MIT), driven by synthetic Kokoro reference voices. No real person's voice was cloned.
- Music: Kevin MacLeod (incompetech.com), licensed under Creative Commons Attribution 4.0:
  Investigations, Sneaky Snitch, Carefree, Airport Lounge, Hidden Agenda, Fluffing a Duck, Local Forecast - Elevator,
  Heartbreaking, Scheming Weasel (faster version), Marty Gots a Plan, Wallpaper, Long Note Two
- Sound effects: synthesised in `src/mix.py`, `video/audio.py`, `blackhole/audio_bh.py`
