# How this video was made

Everything is made by code in this folder. No Higgsfield, no stock footage, no real person's voice was cloned.

| Step | Files in `source/` |
|---|---|
| Script | `script.txt` → `parse.py` → `lines.json` |
| Voices (12 characters) | `mkrefs.py` blends Kokoro voices into 12 original reference voices, `gen.py` acts the lines with Chatterbox, `scream.py` makes the screams |
| Voice check and polish | `qc.py` (Whisper reads every take), `force.json` (picked takes), `vc.py` (tone, tempo, effects) |
| Timing | `al.py` (word times) → `tl.py` → `timeline.json` |
| Animation | `src/` (three.js): `rig.js` bones and hands, `actor.js` acting, `sets.js` props, `scenes.js` scenes and camera, `main.js` light and grade |
| Render | `drv.mjs`, `render.py` |
| Music, effects, mix | `mix.py` (uses `../../video/audio.py` and `../../blackhole/audio_bh.py`) |
| Captions | `srt.py` |

## Render it again
In `source/`: `npm install`, then `python3 render.py 3` (needs Playwright with Chromium, and ffmpeg; about 1.5 hours on 4 cores).
The segments land in `seg/`; join them with `ffmpeg -f concat -i seg/list.txt`.
The voice takes are not in the repo, so a new sound mix needs the voice steps first.
