---
name: ricks-clips-short
description: Make a Rick's Clips-style vertical animated story short (stick-figure ball-head characters living in a code-built 3D toon world, continuous following camera, word captions, AI voice) from just a topic. Use when the user (Arman) gives a topic and says "Rick's Clips jaisa bana" / "make it like Rick's Clips" / asks for a new short or a fix to one.
---

# Rick's Clips-style short — Arman's standing order

## How the user wants to work (IMPORTANT)
- Trigger: when the user says "Rick's Clips" (or "Rick's Clips jaisa") without a topic, ask ONE short question: the title/topic of the video. As soon as they give a title, build the whole video without further questions.
- The user writes in Hindi/Hinglish. They want NO chat text while working (it costs them credits). Do not narrate, do not send frames or stills. Work silently, keep tool calls lean, then send ONE finished mp4 with SendUserFile and at most one short line.
- Single video only. When asked to improve, edit the existing project and re-render; do not make variants.
- Channel name: **ARMAN** must appear in-world mid-video (signs, boards, banners, liveries), never as a watermark.

## Engine (already built, reuse it)
`airport_short/` is the working engine + the first finished short. Copy it to a new folder per topic and rewrite the story parts.
- `web/char2.js` – characters: white egg/ball head with soft lilac shading + thick outline, pill body with detailed clothing texture (pockets, stitching, buttons, belts, ties, vests), sculpted hair/caps, long black stick legs/arms with real knee/elbow IK, planted-foot gait cycle, contact shadow, 512px drawn faces with expressions: neutral, happy, laugh, smug, bored, sleepy, angry, determined, worried, sad, shock + sweat, tears, blush; `talk` opens the mouth (drive it from `web/talk.json`, the voice envelope, on dialogue lines).
- `web/world.js` + `web/tex.js` – sets built in code with painted procedural textures (terrazzo, wall panels, ceiling tiles, wood, concrete, blocks, carpet, wallpaper, metal), props, signs (`sign()`), planes, carousels, etc. Replace with the new topic's sets but keep the density (5-30 objects per view, readable signs).
- `web/shots_v4.js` – the director. Use LONG continuous takes: `camPath(t, keys)` Catmull-Rom camera that follows characters/objects, glides through doorways/flaps, cranes up to aerials. Only ~6-10 soft 0.3 s dissolves per minute (`shot(..., true)`), no hard cuts, no whips.
- `web/main.js` – renderer: MSAA colour + normal/depth ink lines, bloom, premultiplied DOF, grade, captions (Nunito Black 88px @1920, 8px outside black outline, no shadow, centre 70.6% from top, 4-frame pop 0.8/1.08/1.03/1.0, 1-2 words).
- `render.mjs` – `node render.mjs stills OUT t1 t2…` (SCALE=0.5 env for fast checks), `node render.mjs frames OUT a b 1` (run 3 workers in parallel, ~3.5 s/frame each at 1080x1920 on 4 cores).
- Voice: Kokoro TTS (`kokoro-onnx`, model from huggingface `fastrtc/kokoro-onnx`), narrator `am_puck` speed 1.12; dialogue lines in other voices (`am_fenrir`, `am_michael`). Word times with faster-whisper `small.en` (drop hallucinated words after the last script word). Build `web/captions.json` and `web/talk.json` from them.
- Sound: `audio_mix_v4.py` – soft synthesized music ducked well under the voice, only ~5 gentle effects. NO whooshes (the user found them disturbing).
- Encode: `ffmpeg -framerate 30 -i f%05d.jpg -i mix.wav -c:v libx264 -preset slow -crf 17 -pix_fmt yuv420p -af loudnorm=I=-14:TP=-1.5 -c:a aac -b:a 192k` (keep quality high; the user complained about low quality).

## Feedback already given by the user (always apply)
- NO depth-of-field blur, no film grain; crisp, high-quality frames (encode CRF 17-18).
- Thick solid black outline around every character (head, body, hair, hats); black stick limbs and ball hands.
- Faces must feel human, not robotic: eye saccades, head micro-motion, nods/brow lifts on speech, reaction "takes" (quick head-back + squash) on surprises, animated forehead sweat drops for tension, tears for crying, laugh with body shake. Mouth moves on every spoken line (talk.json envelope), gestures while talking.
- Hands really hold objects (use `handsWorld` to put the hand on the exact grip point); objects have follow-through (bag wobble, papers flutter, flaps swing).
- The story must be 100% clear with the sound OFF: in-world clocks, stopwatches, counters (e.g. COMPLAINTS TODAY 1,284 → 3), boards ("8 MIN"), signs ("6 MIN WALK"), thought bubble with a lightbulb for ideas, map/aerial for plans.
- Voice: energetic and fast (~230 wpm, Kokoro speed 1.22, short gaps, "!" on punchy lines, EQ presence boost + compression). Re-time existing choreography to a new voice with `web/warp.json` (old→new word-start anchors) instead of re-animating.
- Very few cuts; camera follows the action (the user liked the v4 camera). Minimal soft sound effects, no whooshes.
- Long journeys = ONE continuous aerial follow shot with the subject held in the same screen spot (screen-up along the walking direction), a big in-world timer counting up over them, then the camera lands at the destination. Never cut in the middle of a journey.
- Time passing = camera LOCKED, subject stays in place, only the world changes (sun sweeps to sunset, shadows rotate, people sit on bags / lie down / fall asleep, clocks spin) — like the burglar reference's bedroom and couch time-lapses.
- Script: short and dopamine-paced (~40-45 s, ~165-175 words, ~233 wpm, Kokoro speed 1.25, gaps 0.14-0.25 s), every line a new image, punchy one-liners with "!" and "?!".

## Style targets (measured from the user's reference shorts)
- Brightness: mean luma ~0.50 (signalstats YAVG ~103-116), pixels below 25% luma ~23% (cast shadows visible everywhere: sunlit interiors, long soft blue/lilac shadows), saturation SATAVG ~21-25.
- Warm sunlight, cool blue-lilac shadows, strong depth-of-field blur on backgrounds, light patches/shafts, slight vignette.
- Camera: always moving and FOLLOWING the subject (push-ins, tracking, orbits, crane to aerial, prop macros that follow the action). Cuts are rare.
- Characters act every line: expression change every 2-3 s, mouth moves on spoken lines, real emotions (laugh with body shake, cry with tears, shock with sweat).
- 9:16 is narrow: one character at 3.4-4.2 m, two side by side need ≥5.5 m; signs/boards ≥6-8 m so text is not cropped.

## Script formula (see references/script.md)
Hook first sentence (bizarre result, ~15 words) → escalation with time steps, one exact number, a short spoken line from a doubter → pivot with "You see," late → execution → ironic twist line. 190-230 words, ~60 s, present tense, words like "So", "But", "Then", "You see", "Luckily", "Wait, what?". Fact-check real topics; say plainly if an anecdote is unverified.

## QA before sending
Render half-res stills at every take's start/middle and view them as one contact sheet; fix cropped characters, camera inside props, wrong focus. After the full render, measure brightness/shadow% vs the targets above.
