# "The Airport That Hid the Wait" — trial animated short (v1)

Vertical 1080×1920, 30 fps, 56.6 s. Flat stick-figure characters (white ball heads, pill bodies, stick limbs)
living inside a 3D toon world — everything built in code with Three.js, rendered headless with Chromium.

## Story (script)
A popular airport anecdote (Houston, retold widely since ~2014; the exact numbers are not officially documented):
too many complaints about slow bags → more handlers → bags in 8 min → complaints continue → bosses time it:
1 min walking, 7 min standing → gates moved far, bags sent to the farthest carousel → 6 min walk → complaints ~0.
Twist: people don't hate waiting, they hate standing still.

## Files
- `web/lib.js` – toon materials, ink outlines, faces with expressions, the stick-figure rig (IK arms/legs), props
- `web/world.js` – the airport: gate, 156 m corridor, baggage hall with 3 carousels, backstage, office, apron, planes
- `web/shots.js` – 23 shots timed to the voice (camera moves, acting, lighting/grade per shot)
- `web/main.js` – renderer: colour pass + normal/depth pass → ink lines, bloom, DOF, grade, grain, captions
- `render.mjs` – Playwright frame renderer (`stills` / `frames` modes)
- `audio/voice.wav` – AI voice-over (Kokoro TTS, voice `am_puck`), `audio/words.json` word timings (Whisper)
- `audio_mix.py` – synthesized score + ~120 timed SFX, ducked under the voice
- `build.sh` – full rebuild → `airport_luggage_short.mp4`
