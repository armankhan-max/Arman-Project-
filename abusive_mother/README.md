# What If You Swapped Bodies With an Abusive Mother? (German)

German title: *Was wäre, wenn du mit deiner gewalttätigen Mutter den Körper tauschen würdest?*

An 11-minute "What if" cartoon made in the TOI / Miko style. The narration is second-person ("du"), told
by the female lead (Lea). It uses character voices, rigged characters with physics, a dynamic camera, and
synth music and SFX. Everything is made with free tools: skia-python, edge-tts, numpy/scipy and ffmpeg.

| File | What it is |
|---|---|
| `src/script.py` | German script (151 lines: scene, speaker, text, pause) and voice casting |
| `src/tts.py` | edge-tts voice-over with word timings: writes `voice.wav` and `lines.json` |
| `src/core.py` | drawing helpers, easing and the camera |
| `src/rig.py` | character rig: FK spine, 2-bone IK limbs, verlet hair/earring/string physics, faces, lip-sync |
| `src/sets.py` | painted sets (rooms, office, school, kitchen…) |
| `src/ui.py` | TOI-style speech boxes, phone screens, diary, spreadsheet and other motion graphics |
| `src/stage.py` | shot staging: camera moves, shakes, DOF, grades, transitions |
| `src/shots_a.py`, `src/shots_b.py` | every shot of the film, timed to the voice-over word boundaries |
| `src/render.py` | `stills` contact sheets and parallel `full` renders (video only) |
| `src/audio_mix.py` | music cues, ~150 synthesized SFX, ambience and ducking (uses `video/audio.py`) |
| `captions_de.srt` | German subtitles |

Build:

```
export VIDEO_WORK=/path/to/work
python3 src/tts.py
python3 src/audio_mix.py $VIDEO_WORK/build/mix.wav      # then 2-pass loudnorm to -14 LUFS
python3 src/render.py full $VIDEO_WORK/build/video_noaudio.mp4 4
```
