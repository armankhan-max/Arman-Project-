# MASTER PROMPT — Zack D Films 3D style + Rick's Clips style (Arman)

> Ye poora text naye Claude Code session me paste karo. Phir bolo:
> - **3D what-if / Zack D Films style:** `/zachdfilms What if ...?` ya "Zack D Films jaisa 3D short bana: &lt;topic&gt;"
> - **Rick's Clips style:** "Rick's Clips jaisa bana: &lt;title&gt;"
>
> Repo: `armankhan-max/Arman-Project-`. Tools/engines in branches:
> - `ccr-68090631-964jrk` → `.claude/skills/zachdfilms/` (+ breakdown, graph, map-route, minimal-graphics, stick-figure)
> - `claude/3d-animation-remotion-setup-ihi0q9` → `jack-d-films-style-animation/` (Blender + Remotion 3D engine, video `final/coins-for-the-dead.mp4`)
> - `ccr-5d20c32a-hv4zyt` → `.claude/skills/ricks-clips-short/` + `airport_short/` engine (video `airport_short/airport_luggage_short.mp4`)
> - `ccr-3a71ac7e-xaavvo` → `toon3d/STYLE_BIBLE.md`, `ccr-737944f3-eps4l7` → `shorts_style/STYLE_BIBLE.md`
> - `ccr-3a7f7530-7ao562` → `video3d/` (glossy macro 3D phone-germs short, Blender)

## 0. Arman ke hard rules (dono styles me)
- Arman Hindi/Hinglish me likhta hai. **Kaam ke dauraan chat me koi text nahi** (credits lagte hain). Na narrate karo, na stills bhejo.
- Sirf title/topic maango (ek chhota sawaal) agar nahi diya; phir poori video bina sawaal ke banao.
- End me sirf **ek finished mp4** SendUserFile se + max ek chhoti line.
- Ek hi video; improve bole to wahi project edit karke re-render, variants nahi.
- Channel name **ARMAN** scene ke andar (sign/shirt/board), watermark nahi.
- Quality high: CRF 17-18, no blur/grain complaints, loudnorm −14 LUFS. No whooshes, minimal soft SFX.

---

# PART A — ZACK D FILMS STYLE (photoreal 3D what-if explainer)

## A1. Skill `/zachdfilms` (Higgsfield Seedance 2.5 se, poora text)

## /zachdfilms: any what-if question as a 3D animated explainer

The user asks a what-if question ("What if the Moon disappeared?", "What if Earth had rings like Saturn?"). You write the
shot, generate it with Seedance 2.5 on Higgsfield at 1080p, put the question on it in the big white-and-yellow explainer
style, and hand back a 5-second vertical MP4 with sound. (Named after the photoreal what-if explainer style it imitates;
not affiliated with any creator.)

`${CLAUDE_SKILL_DIR}` below is this skill's folder (the one this SKILL.md is in). If your environment doesn't fill it in,
use that folder's path. Save everything in the user's current folder, or the folder they name. `<slug>` below means a
short name from the question, like `moon-disappeared`.

### 0. Check you can generate

You need the **Higgsfield connector** (its tools include `generate_video`, `jobs_wait` and `balance`; they may need loading
first). If it isn't there, stop and tell the user how to add it: in the Claude app or on claude.ai, Settings →
Connectors → find Higgsfield → Connect; in Claude Code, connectors added on claude.ai appear when you're signed in with
the same account, or run `claude mcp add --transport http higgsfield https://mcp.higgsfield.ai` and sign in through
`/mcp`. Offer them the prompt you'd use (step 1) so they can paste it into Higgsfield themselves (Seedance 2.5, 9:16,
1080p, 5 s) and come back with the clip for step 4. You also need ffmpeg for step 4 (macOS: `brew install ffmpeg`, or
`python3 -m pip install imageio-ffmpeg`).

### 1. Write the title and the shot

**Title**: the question as two short lines of similar length, separated by `|`, the second ending with the question mark:
`What if the Moon|disappeared?`, `What if Earth had|rings like Saturn?`.

**Prompt**: one dramatic, physically plausible event, shown from start to end in 5 seconds. Fill this recipe:

```
Hyper-realistic 3D animated science explainer, high-end CGI render in the style of viral what-if explainer shorts.
Vertical frame; keep the top fifth of the frame dark, empty sky or space. [WHERE WE ARE: what fills the frame first,
concrete and physical, in one or two sentences.] [THE CHANGE: the one thing that happens, in time order, with what it
does to things around it.] [CAMERA: one simple move: slow push-in, slow orbit, a tracking shot.] Dramatic rim light,
crisp photoreal detail, cinematic. No text, no people, no logos. Sound: [what you'd hear: deep rumble, whoosh,
crackle], no music, no voices.
```

Example ("What if the Moon disappeared?"):

```
Hyper-realistic 3D animated science explainer, high-end CGI render in the style of viral what-if explainer shorts.
Vertical frame; keep the top fifth of the frame dark, empty space. The curved blue horizon of planet Earth glows across
the bottom of the frame with thin atmosphere and white clouds; the full Moon hangs large in the black starry sky above
it, sharply lit by the sun, every crater visible. Glowing orange cracks spread across the Moon's grey surface, then it
bursts apart into thousands of rocky fragments and fine grey dust that drift outward in slow motion and thin out into
nothing, leaving an empty dark sky above the Earth. Slow steady camera push-in toward the Moon. Dramatic rim light,
crisp photoreal detail, cinematic. No text, no people, no logos. Sound: a deep cracking rumble and a slow whoosh of
debris, no music, no voices.
```

Keep people out of the shot (faces and bodies are where generated video looks fake), and keep it to one event.

### 2. Price it, then generate (always 1080p)

1. Price it and check the balance: call `generate_video` with `get_cost: true` and the same params as below (it returns
   the credits, about 80 for 5 s at 1080p), and `balance`. If there aren't enough credits, stop and tell the user (they can
   top up on Higgsfield). Tell the user the cost in one line. Typing /zachdfilms is their go-ahead for one shot; ask first
   only for anything bigger (the three-shot version, a retry).
2. Generate. The tool takes its settings wrapped in `params`, and no project or folder is needed (leave `folder_id` out):

```json
{"params": {"model": "seedance_2_5", "mode": "t2v", "prompt": "<the prompt>", "aspect_ratio": "9:16",
            "resolution": "1080p", "duration": 5, "generate_audio": true}}
```

   Always 1080p for the result (never a 480p draft). The answer lists the job: `{"results": [{"id": "<job id>", "status":
   "pending", ...}]}`. If the tool answers with a question instead (for example whether to use free or unlimited
   generations), put that question to the user and call again with their answer. Don't resubmit after a timeout: reuse the
   job ID it gave you.
3. Wait: call `jobs_wait` with `{"jobs": [{"index": 0, "job_id": "<job id>"}], "timeout_seconds": 15}` and call it again
   while it says `in_progress` (each call waits up to 15 s; a 1080p shot usually takes 2-4 minutes, about 10 calls). When
   the job is `completed`, the video's URL is in its `result_url`.

**Longer version** (only when the user asks for a longer or full explainer, and after they OK three times the cost): three
5-second shots (the setup, the change, the aftermath), each with its own prompt and a caption line of up to ~6 words,
started together with `generate_video_batch` at 1080p and waited for with one `jobs_wait` call listing all three jobs.

### 3. Download

```bash
curl -L -o zach-<slug>-raw.mp4 "<result_url>"
```

### 4. Put the question on it

```bash
python3 "${CLAUDE_SKILL_DIR}/scripts/finish.py" --clip zach-<slug>-raw.mp4 --title "What if the Moon|disappeared?" --out zach-<slug>.mp4
```

It sets the title (white, the second line yellow, heavy outline, over a soft dark band so it reads on bright shots),
keeps Seedance's sound and levels it for phones, and writes 1080x1920 H.264. For three shots:
`--clip a.mp4 --clip b.mp4 --clip c.mp4 --caption "" --caption "Tides would shrink" --caption "Nights go dark"` (one
`--caption` per clip, in order; the title sits on the first clip).

### 5. Check it, then deliver

Look at a frame (`ffmpeg -v error -ss 2 -i zach-<slug>.mp4 -frames:v 1 zach-<slug>-check.png`): the shot shows the
question's event and the title reads cleanly. If the generation missed (wrong event, garbled scene), say so, offer a
rewritten prompt and ask before spending credits on a second try. Then give the user the MP4's path (show it if your
environment can display files) and the Higgsfield job ID. Delete the check image; keep the raw clip only if they want it
(it can be downloaded again from the same URL).

### No downloads here? (for example the Claude app's sandbox)

If you can generate but can't download the video into your workspace (no network access), give the user the video link
and the title text, and tell them the finished version with the title needs Claude Code on a computer.

## A2. Apna 3D engine — Blender + Remotion (`jack-d-films-style-animation/README.md`)
## Jack D Films style animation

Toolkit for 9:16 3D explainer shorts in the style of the reference videos.

### Tools
- **Blender 5.3 (`/opt/bpyenv/bin/python`, `import bpy`)** – modelling, rigging, Cycles renders (denoiser on).
- **Blender 4.0 CLI (`blender -b`)** – fallback; Cycles works only with denoising off.
- **MPFB** – realistic rigged humans (skins, clothes, hair). `from mpfb import enable_mpfb` first. See `blender/human_test.py`.
- **Remotion + Three.js** (`@remotion/three`, r3f, drei, postprocessing) – compositing, captions, audio, final mp4.
- **edge-tts** – voiceover: `SSL_CERT_FILE=/root/.ccr/ca-bundle.crt /opt/bpyenv/bin/edge-tts --proxy "$HTTPS_PROXY" ...`
- **Poly Haven** (api.polyhaven.com / dl.polyhaven.org) – HDRIs, textures.
- Fresh machine: `bash tools/setup.sh`.

### Pipeline
1. Blender script builds scene → renders frames with Cycles (or exports GLB to `public/models/`).
2. Remotion composition plays the frames/GLB, adds captions + audio.
3. `npx remotion render <Id> out/<name>.mp4`

### Style (from 4 reference shorts)
- 1080x1920, 30 fps, ~26–31 s, one idea per video.
- Almost no hard cuts: one continuous camera that flies, orbits, pushes in and whips between subjects; wide-angle lens, close to the subject, POV and low/overhead angles, light motion blur.
- Realistic 3D humans / detailed macro objects, glossy materials, strong saturated colours, clean simple backgrounds (flat sky gradient or lit environment), soft shadows.
- Cutaway/inside views for explanations (skin layers, eye, brain), exaggerated scale.
- Captions: white bold rounded sans (Montserrat/Poppins-like), lowercase-ish, 2–3 words at a time synced to voice, thin dark outline + soft shadow, centred at ~78% height.
- Channel name appears inside the scene (on a shirt / object), not as an overlay.
- Ends on a clear payoff shot.

### setup.sh (fresh machine)
```bash
#!/bin/bash
# One-time tool install for a fresh machine: Blender, Cycles (bpy 5.x), MPFB humans, voiceover.
set -e
cd "$(dirname "$0")/.."
apt-get update
DEBIAN_FRONTEND=noninteractive apt-get install -y --no-install-recommends blender python3-numpy
python3 -m venv /opt/bpyenv
/opt/bpyenv/bin/pip install -q bpy numpy edge-tts
mkdir -p /opt/blender-addons/mpfb /opt/blender-addons/packs
EXT=https://extensions.blender.org/download
curl -sSL -o /opt/blender-addons/mpfb/mpfb.zip \
  "$EXT/sha256:c075b3e9b94b8e5556a5f03f4653602d02ea306de08126e8f55ed6dee28a2dad/add-on-mpfb-v2.0.18.zip"
curl -sSL -o /opt/blender-addons/packs/sys.zip \
  https://files.makehumancommunity.org/asset_packs/makehuman_system_assets/makehuman_system_assets_cc0.zip
/opt/bpyenv/bin/python blender/install_mpfb.py /opt/blender-addons/mpfb/mpfb.zip /opt/blender-addons/packs/sys.zip
npm install
```

### Project CLAUDE.md
## Project notes
- 3D shorts are made in `jack-d-films-style-animation/` — read its README.md first (tools, pipeline, style rules).
- User wants minimal chat text (1–2 lines max, Hinglish); deliver the video file, not explanations.

## A3. Glossy macro 3D short example (`video3d/README.md`)
## "Your phone is dirtier than a toilet seat": 3D animated short

A vertical (1080×1920, 30 fps, 19 s) 3D explainer short in a glossy, macro-close-up style, timed to
the uploaded voiceover.

Output: `phone_germs_3d.mp4` (energetic voice + low background music + SFX, −14 LUFS, with captions)

### Shots (all modelled and animated procedurally in Blender / Cycles)

| # | Time | Line | Shot |
|---|------|------|------|
| 1 | 0.0–2.6 | Your phone can be dirtier than a toilet seat. | Germ-covered phone resting on a toilet seat, camera pulls back |
| 2 | 2.6–4.9 | That's because toilet seats get cleaned, | Spray bottle mists the seat, sponge wipes germs away, sparkles |
| 3 | 4.9–6.6 | …and your phone almost never does. | Low macro push-in on a phone swarming with crawling germs |
| 4 | 6.6–7.8 | Every door handle, | Hand grabs a brass lever handle, germs jump onto the fingers |
| 5 | 7.8–9.0 | every dollar bill, | Hand touches a germy banknote |
| 6 | 9.0–9.9 | every snack | Hand grabs chips from a bowl |
| 7 | 9.9–11.6 | leaves bacteria on your fingers. | Extreme close-up: germs pop up all over a fingertip |
| 8 | 11.6–13.3 | Then you tap your screen, | Finger taps the screen (ripples) and leaves germs behind |
| 9 | 13.3–15.4 | and then, you press it against your face. | Phone pressed to a cheek, pulled away: germs left on the skin |
| 10 | 15.4–19.0 | Wiping it once a day removes most of them. | Microfibre cloth wipes the germs off, screen brightens, sparkles |

### Files

- `lib3d.py`: scene setup, materials (skin, wood, tiles, germs), props (phone, germs with cilia,
  skin-modifier hands with nails and sleeves, sparkles), animation helpers.
- `shots.py`: the 10 shots.
- `assets.py`: phone home screen and generic banknote textures.
- `audio3d.py`: synthesized music (a quirky 112 bpm pluck/marimba groove, ducked about 22 dB under
  the voice) and around 60 timed SFX: whooshes on cuts, germ squelches and bloops, spray, scrubbing,
  door latch, paper rustle, chip crunch, screen taps and ripples, cloth swish, sparkle chimes and a ding.
  It reuses the instruments in `../video/audio.py`.
- `compose.py`: joins the shots, upscales 540×960 renders to 1080×1920, grades the picture, burns in
  word-by-word captions and muxes the audio.
- `audio/voice_energetic.wav`: the voiceover, processed to sound more energetic: 7% faster, pitch
  +0.5 semitone with formants preserved, presence EQ, compression and a light room tone.

### Voice processing

```bash
ffmpeg -i voice.mp3 -af "aresample=48000:resampler=soxr,rubberband=tempo=1.07:pitch=1.03:formant=preserved:transients=crisp,\
highpass=f=75,equalizer=f=180:t=q:w=1:g=2,equalizer=f=350:t=q:w=1.2:g=-2,equalizer=f=3200:t=q:w=1:g=3.5,\
equalizer=f=7500:t=q:w=1.5:g=-1.5,highshelf=f=10000:g=1.5,acompressor=threshold=-20dB:ratio=3.5:attack=5:release=60:makeup=4,\
aecho=0.9:0.9:23|41:0.07|0.04,alimiter=limit=0.89" -ac 1 audio/voice_energetic.wav
```

Word timings (`audio/words.json`) come from sherpa-onnx (Whisper small.en for the text, Zipformer for
the timestamps).

### Re-render

```bash
pip install bpy==5.2.3 numpy scipy pillow   # needs libegl1 on Linux
python assets.py
RES_X=360 RES_Y=640 SAMPLES=8 python run_shot.py s07 --still 30 --out preview/   # one preview frame
./render_all.sh                      # all shots -> frames/ (540x960, 10 spp + denoise)
python audio3d.py --voice audio/voice_energetic.wav --out audio/mix.wav
python compose.py --audio audio/mix.wav --out phone_germs_3d.mp4     # add --no-captions for a clean version
```

---

# PART B — RICK'S CLIPS STYLE (2D ball-head characters in a 3D toon world, vertical story short)

## B1. Project CLAUDE.md
## Arman-Project

For any request to make an animated short "like Rick's Clips" (or a new topic for the channel), load the project skill `.claude/skills/ricks-clips-short/SKILL.md` and reuse the engine in `airport_short/`. The user wants zero chat text while working and one finished mp4 at the end.

## B2. Skill `ricks-clips-short` (poora text)

## Rick's Clips-style short — Arman's standing order

### How the user wants to work (IMPORTANT)
- Trigger: when the user says "Rick's Clips" (or "Rick's Clips jaisa") without a topic, ask ONE short question: the title/topic of the video. As soon as they give a title, build the whole video without further questions.
- The user writes in Hindi/Hinglish. They want NO chat text while working (it costs them credits). Do not narrate, do not send frames or stills. Work silently, keep tool calls lean, then send ONE finished mp4 with SendUserFile and at most one short line.
- Single video only. When asked to improve, edit the existing project and re-render; do not make variants.
- Channel name: **ARMAN** must appear in-world mid-video (signs, boards, banners, liveries), never as a watermark.

### Engine (already built, reuse it)
`airport_short/` is the working engine + the first finished short. Copy it to a new folder per topic and rewrite the story parts.
- `web/char2.js` – characters: white egg/ball head with soft lilac shading + thick outline, pill body with detailed clothing texture (pockets, stitching, buttons, belts, ties, vests), sculpted hair/caps, long black stick legs/arms with real knee/elbow IK, planted-foot gait cycle, contact shadow, 512px drawn faces with expressions: neutral, happy, laugh, smug, bored, sleepy, angry, determined, worried, sad, shock + sweat, tears, blush; `talk` opens the mouth (drive it from `web/talk.json`, the voice envelope, on dialogue lines).
- `web/world.js` + `web/tex.js` – sets built in code with painted procedural textures (terrazzo, wall panels, ceiling tiles, wood, concrete, blocks, carpet, wallpaper, metal), props, signs (`sign()`), planes, carousels, etc. Replace with the new topic's sets but keep the density (5-30 objects per view, readable signs).
- `web/shots_v4.js` – the director. Use LONG continuous takes: `camPath(t, keys)` Catmull-Rom camera that follows characters/objects, glides through doorways/flaps, cranes up to aerials. Only ~6-10 soft 0.3 s dissolves per minute (`shot(..., true)`), no hard cuts, no whips.
- `web/main.js` – renderer: MSAA colour + normal/depth ink lines, bloom, premultiplied DOF, grade, captions (Nunito Black 88px @1920, 8px outside black outline, no shadow, centre 70.6% from top, 4-frame pop 0.8/1.08/1.03/1.0, 1-2 words).
- `render.mjs` – `node render.mjs stills OUT t1 t2…` (SCALE=0.5 env for fast checks), `node render.mjs frames OUT a b 1` (run 3 workers in parallel, ~3.5 s/frame each at 1080x1920 on 4 cores).
- Voice: Kokoro TTS (`kokoro-onnx`, model from huggingface `fastrtc/kokoro-onnx`), narrator `am_puck` speed 1.12; dialogue lines in other voices (`am_fenrir`, `am_michael`). Word times with faster-whisper `small.en` (drop hallucinated words after the last script word). Build `web/captions.json` and `web/talk.json` from them.
- Sound: `audio_mix_v4.py` – soft synthesized music ducked well under the voice, only ~5 gentle effects. NO whooshes (the user found them disturbing).
- Encode: `ffmpeg -framerate 30 -i f%05d.jpg -i mix.wav -c:v libx264 -preset slow -crf 17 -pix_fmt yuv420p -af loudnorm=I=-14:TP=-1.5 -c:a aac -b:a 192k` (keep quality high; the user complained about low quality).

### Feedback already given by the user (always apply)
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

### Style targets (measured from the user's reference shorts)
- Brightness: mean luma ~0.50 (signalstats YAVG ~103-116), pixels below 25% luma ~23% (cast shadows visible everywhere: sunlit interiors, long soft blue/lilac shadows), saturation SATAVG ~21-25.
- Warm sunlight, cool blue-lilac shadows, strong depth-of-field blur on backgrounds, light patches/shafts, slight vignette.
- Camera: always moving and FOLLOWING the subject (push-ins, tracking, orbits, crane to aerial, prop macros that follow the action). Cuts are rare.
- Characters act every line: expression change every 2-3 s, mouth moves on spoken lines, real emotions (laugh with body shake, cry with tears, shock with sweat).
- 9:16 is narrow: one character at 3.4-4.2 m, two side by side need ≥5.5 m; signs/boards ≥6-8 m so text is not cropped.

### Script formula (see references/script.md)
Hook first sentence (bizarre result, ~15 words) → escalation with time steps, one exact number, a short spoken line from a doubter → pivot with "You see," late → execution → ironic twist line. 190-230 words, ~60 s, present tense, words like "So", "But", "Then", "You see", "Luckily", "Wait, what?". Fact-check real topics; say plainly if an anecdote is unverified.

### QA before sending
Render half-res stills at every take's start/middle and view them as one contact sheet; fix cropped characters, camera inside props, wrong focus. After the full render, measure brightness/shadow% vs the targets above.

## B3. references/script.md
## Script

The script drives everything: the shots, the cuts, the world and the sound follow it. Never force it into a fixed number of scenes or a fixed running time.

### Length
Never below 112 words and never above 295 words (the shortest and the longest reference script). The story decides where it lands. Full stories usually run 198 to 295 words, short explainers 112 to 165.

### The five parts, in this order
1. **Hook** (the first sentence or two, about 15 words): a bizarre action, a counterintuitive claim, or a direct "you" scenario ("If you ever..."). The strange result comes first, with no explanation yet.
2. **Escalation:** set up the character or scenario and raise the tension. Use a run of "then... then...", steps of time or size, one exact number or clock time. The hero is doubted or laughed at.
3. **Pivot:** the hidden rule, loophole, mechanism or motive is revealed, usually with "You see". This lands late, at about 70 to 85 percent of the script. An early "You see" in sentence two may set up the world.
4. **Execution:** the trick or rule plays out.
5. **Resolution:** a twist that recasts the story, the explained mechanism, a vivid physical payoff, or an ironic closing line. A question to the viewer only rarely.

### Style
- Sentences of about 12 to 16 words, with very short punches ("Not really.") between long chained sentences. Present tense. Speak to "you" where it fits.
- At least one list of three, one everyday comparison for the hard part ("Ever blown on a bowl of soup?"), and one exact number.
- Short spoken dialogue, one to three lines, is common, usually from a doubter or the antagonist.
- Connectors people actually say: "So", "But", "Then", "You see", "Well,", "Wait, what?". A rhetorical question answered at once with "Well," works. Recurring words: nobody, every, exact, whole.
- The hero is usually just "he" or a role. A short first name or nickname only now and then.
- Plain spoken English like a person telling a story. No AI-sounding words or phrases. Examples to avoid, not a complete list: delve, tapestry, testament, realm, unleash, game-changer, moreover, furthermore, in today's world, let's dive in, buckle up.

### Format
- Plain spoken text in one block. No headings, part labels, scene or camera notes, sound notes, emojis or hashtags.
- Write all numbers as words ("fifty coins", "thirty nine feet"). Captions show them as digits later.
- English only.

### Facts
For a story based on real facts, every fact and number must match SHORT/facts.md. If a number or claim is unclear, or is not true everywhere, word it so it stays true and safe: "almost all" instead of "all", "about" or "roughly" for a figure, or leave the claim out. Do not say what you checked.

### Before showing it
Count the words (112 to 295). Check the five parts, the last line, and that no AI-sounding word slipped in. The wording must be original: never copy or closely follow an existing video's script.

### Layout
Save the script in SHORT/script.md (in one code block). Reply with the script in a copyable block:
````
Script:
```text
<full script>
```
````
If the story is made up, then one line: "This topic and script are made up, not real."
End with a closing in your own natural, professional words that says: if the script is fine, please make the voiceover and send me the audio file; or tell me what to change. Do not name any voice tool.
After a change request, show the whole changed script again with the same ending.

## B3. references/scene-direction.md
## Scene direction: from script to shots

The script decides everything. Shot boundaries follow its sentence and idea changes, so scenes start earlier or later depending on the story. Never use a fixed timeline.

### 1. Shot plan first (SHORT/shots.md, before story.py)
A table, one row per shot, with times from words.json: frames, the words, what we SEE (shot size: wide, medium, close, extreme close-up, insert on a prop, aerial), the place, the light, the camera (see 2), the transition into it, the characters with poses and expressions, effects and the sound cue. Every sentence is illustrated literally; props and animals carry the jokes. Frame 0 is already the hook image.

Shot mix (from the reference shorts, scale with the length):
- About a third of the runtime has no character as the main subject: a macro on a hero prop (a stopwatch, a paint can, a ticket, a bowl, a button, a bullet, a newspaper, a map), an aerial or top-down view, or an empty environment. These inserts carry the story.
- About a fifth of the runtime is close-ups and prop macros, about a third wides and aerials, the rest mediums.
- About 7 different places per 60 s (a new one every 9 s or so) and about 13 palette changes per 60 s (one every 5 s or so). The same set may change palette between scenes (day to sunset to night, a cell that gets repainted).
- Signs, boards and notices with period fonts are part of the set. When time passes, show it with a device (a growing scarf, tally marks, a stopwatch, a calendar, a counter, a thermometer).

### 2. Camera
The camera keeps moving. `render.py` does this by default:
- Every shot of at least one second that is not an aerial gets a slow PUSH-IN (0.08 % of the distance per frame, stopping once the distance has changed ~18%). Use `move: "pull"` when the narration widens the picture (the scale of a scheme, the consequences, the twist that changes the reading of the whole scene, the big-picture ending). Use `move: "locked"` for quick-cut clusters (every shot under one second), comic beats where timing matters, and dialogue holds.
- A NEARBY place is reached by a camera GLIDE, not a cut: `glide: 18-45` frames, with `path: [[x,y,z],...]` through a doorway or around a corner.
- A FAR place gets a short ghost crossfade (`transition: "dissolve"`, 6-9 frames, the old shot shows as a see-through layer) or a hard cut. Whips and flash wipes (`transition: "whip"` or `"flash"`) mark big place or time jumps: at most four in a short.
- Scene changes (cuts plus glides): 1.1 to 2.8 per 10 s. Hard cuts alone at most 2.8 per 10 s. Cuts are not an even beat: in long shorts use a cluster of 3 or 4 quick cuts (0.4-1.0 s each) for a list of three, a reveal or a punchline, between long holds (5-10 s or more).
- Aerial or top-down shots: `{"t": t, **aerial([x, y, z], height=14)}`. About 1 to 5 in a long short.
- Impact kicks (`"kicks": [{"t": .., "amp": 0.06}]`) on hits and crashes. Lens: soft background with `"lens": {"focus": "name", "px": 6-12}` on about a quarter to a half of the shots (QA expects 15-67 % of frames soft or fast-moving; a story with no lens blur and slow cameras fails that check), close-ups where the face or the prop fills the frame.
- Never two moving shots of the same direction back to back in a cluster; never a move on a 0.4-1.0 s shot.

### 3. Build each place
- Palette: `make_palette(S.rand.fork(n), family="teal", accent="amber")` per scene: one dominant colour family chosen for the story's mood (warm amber or orange for comfort and greed, teal or blue for science and calm, red or violet for danger, green or olive for nature, indigo for night and dread) plus one accent on one to three things per frame. Neighbouring scenes differ clearly in hue (at least about 40 degrees).
- Interiors: `build_set()` with connected rooms, then `dress(...)`; add the story's hero props by hand (`prop.*`, `kit.box`, `kit.card`, `kit.panel`). Themes: office, home, kitchen, shop, lab, classroom, workshop, hall. Exteriors: `kit.ground` + `kit.house` rows + `prop.*` street furniture + `kit.tree` / `kit.bush` + `kit.hills`.
- Detail density: every view holds many objects (about 5 to 30), every hero prop has small details (labels, small print, bevels, wear), signs carry readable text. No empty backdrops, no large flat areas of floor or grass. Props have a real shape: a car is not a box and a tree is not a blob. Build vehicles, machines and furniture from several parts with proper proportions.
- Light: strong and readable. `lights.practical()` for visible fixtures, `lights.shaft()` and `lights.patch()` at windows (light shafts, light patches on the floor), `lights.screen()` for glowing displays; at most 4 fixtures with `light=True` in the whole video. Cool against warm contrast. Keep scenes bright (see look.md).
- Readable signs (short words), correct flags and symbols only, nothing under 2 m from the lens unless it is a deliberate foreground prop.

### 4. Characters and animals
- New designs for every video with `make_look` (cream or white egg-shaped head, soft cool shading, capsule body, very long thin legs, thin stick arms, ball hands, big eyes). 3 to 6 clearly different characters per short. Each one has one or two identity features: a hat with a band, a vest, a moustache, a scarf, a belt with a buckle, a cap, an apron, a bow tie, a sash. Never the same face on everyone, no round glasses by default.
- Animals with `S.cast.animal(name, species=...)` in the same flat inked style, never smooth glossy 3D.
- Act every line: a new expression or arm pose every 2-3 s; reactions land 0-3 frames before the word. The engine does the timing: expressions change in 3-5 frames, arm moves 6-12 frames, walk cycle 12-15 frames, idle bob 1-2 px.
- Motion: every character is always slightly alive (breathing bob, blinks, head movement on stressed words); actions wind up, overshoot and settle; impacts get a quick dip, a dust puff and a small kick; something small always moves in the scene (cloth, dust, leaves, drips, water). Walk speed 1.1-1.5 m/s; `place()` moves someone between shots.
- A character must never pass through a gate, wall, door or prop (walk around or through an opening), never come up from below the floor, and never appear inside the frame without a cut, flash or camera move.

### 5. Signature effect
At least one per video, chosen from the story: steam, smoke, dust, splash, sparkle, glowing ring, light shafts, crowd of dots (`S.fx.emit(...)`, `lights.shaft(...)`). Anger gets steam, flames or a ring. Never force an effect the script does not need.

### 6. Timing
- `S.at("Word")`: exact capitalisation is matched first; pass a start time to skip earlier matches (`S.at("So", 26)`). A number can be used by the word the script spells ("fifty") or by its digits.
- The last shot holds to the end of the last word (+0.25 s tail).
- Read every `[rc] ...` line in the `render.py check` / `stills` output (`engine_lines`) and fix them before the full render.

### 7. Staging for the narrow frame (learned from test renders)
- 9:16 is narrow: at 3 m and fov 38 the frame is only about 1.2 m wide. Frame ONE character per shot with `aim(point, dist=3.4-4.2)` and put the other one out of frame or far behind; two characters side by side need `dist` of 5.5 m or more. For signs, boards, calendars, diagrams, and wide hero props, ALWAYS use `aim(point, dist=4.5-6.0)` (or `fov=45`) and `move="locked"` so text and edges are never cropped by push-in. Characters or text cut at the frame edge are the most common fault: look at every still.
- Hold the first camera key at t = 0 on the hook image.

## B3. references/look.md
## Look targets (the fixed RicksClips-Engine style)

Numbers were read from seven reference shorts with tools ("measured") or judged by eye ("est."). The engine is built to hit them; use them to judge stills. The goal is close to the reference style, not an exact match.

### Frame
- 9:16, 30 fps. 1080x1920 by default; 720x1280 for a draft or when the user asks for a faster render. Length follows the voice.

### Characters (est., by eye from stills)
- Head slightly wider than tall, egg-shaped. Almost every head is white or very light cream, including old characters; identity comes from clothes and features, not skin colour (a full-colour head, for example purple, only for rage or a special character). Soft cool lilac shading on the shadow side, a highlight band on top, a very dark outline.
- Face about 22-30 % of the character's height (30-36 % with hair or hat); thin black stick limbs about 14-20 px; solid dot hands; eyes about 56-90 px when the head is big in frame, larger when shocked; very long thin legs ending in short strokes.
- Faces carry emotion: thick slanted eyebrows, half-lid dot eyes and a tiny mouth by default; presets for big ring eyes, clenched teeth, a wink, a wide smile, tongue out, sweat drops, pink cheeks.
- Every character has one or two identity features (a hat with a band, a vest, a bow tie and watch chain, a sash, a chef hat, a uniform cap with a badge, a bonnet, a moustache, a belt with a buckle). Clothes are flat colour with small details: buttons, buckles, pockets, stitching, collars, epaulettes.
- Outline width of characters, props and animals is settings.ink_px on screen at any distance (default 8 at 1080 wide, a starting value). In the reference the line looks thicker in close-ups; here it stays even.

### Props, sets, light
- Hero props are richer than the characters: highlights, glass, metal, liquid, steam, real-looking labels with small print, taped notes, an LED on a scale, a glass shine on a stopwatch. Usually a thin dark outline. Signs are readable, in a period font that fits the setting.
- Sets are dense: floors, railings, numbered doors, lamps, clock towers, bunting, ropes, sails, brick and wood textures, small objects on the ground.
- Strong light: window-bar shadows on the floor, light shafts, a sunset glow, a dark blue storm sky, soft depth blur on backgrounds (est. 6-67 % of frames per video), haze with distance, bloom on lamps, screens, coins and glowing eyes, shadows tinted by the scene colour.
- Each scene: one dominant colour plus one accent, with cool against warm contrast.

### Colour (measured)
- Average brightness YAVG about 116 per video 103-134 (night scenes 70-90, bright scenes up to about 187). Average saturation SATAVG about 33 per video 24-48. The checks allow YAVG 100-135 and SATAVG 22-50. Never let the video get too dark.
- Measured with FFmpeg `signalstats` on the final mp4, averaged over all frames. YAVG = mean 8-bit luma of the Y plane (limited range 16-235, mid grey about 126). SATAVG = mean 8-bit chroma saturation. They are not percentages: HSV saturation in percent reads about 2.3 times higher than SATAVG, and the full-range RGB luma average L relates as YAVG = 16 + 0.859 x L.
- Check a still yourself: `ffmpeg -v error -i still.jpg -vf "scale=out_color_matrix=bt709:out_range=tv,format=yuv420p,signalstats,metadata=print:file=-" -f null -`.
- No pure black areas (captions excepted).

### Effects
- At least one signature effect per video, from the story. Anger gets steam, flames or a ring.

### Kept from the engine
- No shimmer: textures are painted flat colour with drawn detail (no noise), mipmapped; supersampled pen drawing for everything that has an outline; the background blur keeps in-focus lines sharp; the whip smear.
- This renderer is a 2.5D cartoon engine (real perspective floors, walls and boxes, camera-facing inked cards for characters, animals, small props and effects). Judge stills against this file, not against a true 3D render.

## B3. references/captions.md
## Captions

On by default (settings.captions). Built into `render.py` from words.json; nothing to write by hand.
- 1 to 2 words at a time (two short words spoken close together share one caption), each word on screen about as long as it is spoken (about 0.2 s), in sync with the voice.
- Bold rounded sans: Nunito Black, white fill, solid black outline about 8 px at 1080 wide, outside the letters. No shadow, no box.
- Size: lowercase letters about 45 px tall at 1920 high (font size 88 px; x-height range 40-50 px). Everything scales with the video height, so 2K looks the same.
- Position: centred horizontally, caption centre 70.6 % from the TOP of the frame.
- Pop-in over 4 frames (scale 0.8, 1.08, 1.03, then 1.0); the allowed range is 2-6 frames.
- Sentence case with the script's own punctuation (all lowercase only when settings.caption_lowercase is true). Numbers show as digits ("50 coins") because words.json carries the digits in `text`.
- If a character's face would sit in the caption band when a caption starts, that caption moves up to 44 % from the bottom (decided per caption, never mid-word).
- Captions off or lowercase: edit `/tmp/rc/settings.json` (`"captions": false`, `"caption_lowercase": true`).
Check in stills: captions never cover a face and never touch the frame edges (if one word is wider than 86 % of the frame, rephrase).

## B4. Engine: `airport_short/README.md`
## "The Airport That Hid the Wait" — trial animated short (v1)

Vertical 1080×1920, 30 fps, 56.6 s. Flat stick-figure characters (white ball heads, pill bodies, stick limbs)
living inside a 3D toon world — everything built in code with Three.js, rendered headless with Chromium.

### Story (script)
A popular airport anecdote (Houston, retold widely since ~2014; the exact numbers are not officially documented):
too many complaints about slow bags → more handlers → bags in 8 min → complaints continue → bosses time it:
1 min walking, 7 min standing → gates moved far, bags sent to the farthest carousel → 6 min walk → complaints ~0.
Twist: people don't hate waiting, they hate standing still.

### Files
- `web/lib.js` – toon materials, ink outlines, faces with expressions, the stick-figure rig (IK arms/legs), props
- `web/world.js` – the airport: gate, 156 m corridor, baggage hall with 3 carousels, backstage, office, apron, planes
- `web/shots.js` – 23 shots timed to the voice (camera moves, acting, lighting/grade per shot)
- `web/main.js` – renderer: colour pass + normal/depth pass → ink lines, bloom, DOF, grade, grain, captions
- `render.mjs` – Playwright frame renderer (`stills` / `frames` modes)
- `audio/voice.wav` – AI voice-over (Kokoro TTS, voice `am_puck`), `audio/words.json` word timings (Whisper)
- `audio_mix.py` – synthesized score + ~120 timed SFX, ducked under the voice
- `build.sh` – full rebuild → `airport_luggage_short.mp4`

```bash
#!/usr/bin/env bash
# Full pipeline: voice -> captions -> frames -> soundtrack -> final mp4.
# Needs: node + playwright (chromium), ffmpeg, python3 with numpy/scipy (+ kokoro-onnx, faster-whisper for a new voice).
set -euo pipefail
cd "$(dirname "$0")"
FR=${FRAMES_DIR:-./_frames}
mkdir -p "$FR"
JOBS=${JOBS:-3}
N=1698   # 56.6 s at 30 fps
STEP=$(( (N + JOBS - 1) / JOBS ))
for ((i=0; i<JOBS; i++)); do
  a=$((i*STEP)); b=$(( (i+1)*STEP < N ? (i+1)*STEP : N ))
  node render.mjs frames "$FR" $a $b 1 > "$FR/worker$i.log" 2>&1 &
done
wait
python3 audio_mix.py --voice audio/voice.wav --out audio/mix.wav
ffmpeg -y -v error -framerate 30 -i "$FR/f%05d.jpg" -i audio/mix.wav \
  -c:v libx264 -preset slow -crf 19 -pix_fmt yuv420p -movflags +faststart \
  -af loudnorm=I=-14:TP=-1.5 -c:a aac -b:a 192k -ar 48000 -shortest airport_luggage_short.mp4
echo "done -> airport_luggage_short.mp4"
```

## B5. Style bible — "2D character in a 3D world" (toon3d)
## Style bible: "2D character in a 3D world" shorts

Standing reference for every video in this style. Built from a frame-by-frame study
of four reference shorts (Pink Prison Cell, Winning Tickets, Job Nobody Wants in
Japan, Burglar Who Moved Furniture): 2 frames per second over the full length, plus
15 fps on the transitions and a loudness/onset pass on the audio.

**Trigger words:** "2D video in 3D world", "short in this style", "camera movement /
BGM / SFX like the references" all mean: follow this file.

### 1. Format

- 9:16, 1080x1920, 30 fps, 58 to 65 seconds.
- Starts on the first word. No logo, no title card, no fade in.
- Ends on the punchline word. No outro.

### 2. World (3D)

- Real 3D sets with perspective: rooms with floor, walls, ceiling, props you can
  fly around. Simple low-poly shapes.
- Flat cel colours, 2 or 3 tone steps, bold dark ink outline on every object.
- Saturated palette. One strong colour identity per location (pink cell, blue-green
  prison, yellow kitchen, navy office) so the viewer knows where they are instantly.
- Lighting carries mood: hard window light shafts and soft cast shadows on the
  floor by day; deep blue/purple with warm practical lights (lamp, lantern, window,
  flashlight pool) by night.
- Characters cast real shadows onto the 3D floor. This is what glues 2D into 3D.
- Every set carries readable gag props: labels, notes, signs ("DON'T MOVE!",
  "DESK STUFF", "CAREER DEVELOPMENT ROOM"). At least one joke per set that is never
  said out loud.

### 3. Characters (2D)

- Flat 2D drawings standing in the 3D set like cards, always facing camera.
- Big round head, small simple body, thin limbs, thick black outline.
- Face does all the acting: dot eyes, half-lid suspicion, wide panic eyes, closed
  happy arcs, gritted square teeth, small "o" mouth, sweat drops, thick brows.
- Expression changes are instant (1 to 2 frames), never slow morphs.
- Poses are held and snapped, with a small bounce on arrival. Limbs are rubbery.
- Each character has one colour and one identifying item (cap, tie, lanyard).
- **Main character (ours):** round brown head, dark bowl hair with a small tuft,
  thick short brows, round white eyes with black pupils and a highlight, small nose
  curl, teal hoodie with white inner tee and drawstrings, darker pocket, navy
  pants. Bold outline added so he sits in the 3D world. Rig: `src/char.js`.
- Supporting cast uses the same rig with other skin, hair, top colour, and a hat.

### 4. Camera (the most important part)

- **One continuous shot.** The camera never hard-cuts. It travels through the world.
- Rhythm is always **move, settle, move**: a fast eased move of 0.5 to 0.9 s, then
  a 1 to 2.5 s hold. A hold is never frozen: it keeps a slow push in or drift.
- About 22 to 28 camera moves per 60 s. One new picture every 2 to 3 seconds.
- Move types seen in the references:
  - Push in to a detail (label, face, button, clock) on the exact word naming it.
  - Pull out to reveal the wider situation or the joke.
  - Whip pan between two things in the same space, with motion blur.
  - Fly through: door, window, wall, floor, roof, to change location without a cut.
  - Top-down and steep high angles for layouts; low angles for threat or size.
  - Giant scale jumps: room, roof, aerial of the town, and back down.
  - Snap zoom on a shock beat (0.3 s).
- Moves ease in and out. Never linear, never constant speed.
- When a real location change is unavoidable, it is hidden: a 4 to 6 frame
  cross-dissolve inside a fast move, or a wipe by an object crossing the lens.
- Framing: subject sits in the upper-middle. The band around 68 to 72% height is
  kept clear for captions.
- Slight wide-lens feel up close: big foreground objects, strong perspective.

### 5. Visual scripting

- One sentence equals one or two pictures. The picture shows the noun at the
  moment it is spoken.
- Hook in the first 2 seconds: the strangest image of the story, already in motion.
- Show the mechanism, do not tell it: numbers light up, the string is followed
  from finger to bell, the stopwatch fills the frame.
- Exaggerate for comedy: literal visual metaphors, absurd scale, deadpan reactions.
- A reaction face follows each reveal, held about half a second.
- Dialogue lines are acted: mouth flaps on the syllables, with a shrug or point.
- The last shot is the twist, held 1 to 1.5 s, then stop.
- Per shot, decide: what moves in the background, what the character does with
  hands, what the eyes look at, what the one funny prop is.

### 6. Captions

- 1 to 2 words at a time (3 only for short words), in sync with the voice.
- Heavy rounded white sans, thick black outline, soft drop shadow.
- Centred at about 70% of frame height. Sentence case, punctuation kept.
- Each chunk pops in from about 86% to 100% scale in 3 frames. No colour changes,
  no emoji, no boxes.

### 7. Sound

Measured on the references: loudness stays almost constant (voice always present,
under 1% silence), with roughly 3 distinct sound hits per second.

- **Voice:** fast, dry, deadpan male narrator, around 190 to 200 words per minute.
  No pauses longer than about 0.3 s. Loudest element.
- **BGM:** light, sneaky or playful bed (pizzicato, mallets, soft percussion),
  well under the voice. It changes with the story: thins out for the mystery,
  tightens for the escalation, drops out for a beat before the twist.
- **SFX on everything.** Rule: if it moves, it makes a sound.
  - Whoosh on every camera move, pitched up for rises and down for dives.
  - Pop or blip when something appears, a light switches on, eyes snap open.
  - Foley for every action: footsteps, thuds, slams, pours, scratches, clicks.
  - Signature sound of the story object (bell, stopwatch tick, scratch).
  - Ambience per location (night crickets, office hum), muffled when the camera
    goes inside or underground.
- SFX land on the frame of the action, not near it.

### 8. Mistakes to avoid

- Hard cuts or fades to black between shots.
- A static camera, or constant-speed (linear) camera moves.
- A flat 2D background with no perspective, or characters with no floor shadow.
- Characters without outlines, or slow floaty expression changes.
- Full-sentence subtitles, or captions sitting on top of the subject's face.
- Silent moves. Any camera move or action without its sound.
- Empty sets with no gag props.
- Explaining with on-screen text what a picture could show.
- Long holds past 2.5 seconds with nothing new.

### 9. Workflow for a new video

1. Script with word timestamps (voiceover file or timed transcript).
2. Beat sheet: one row per sentence with picture, camera move, expression, prop
   gag, SFX.
3. Build the 3D sets in one connected world so the camera can travel between them.
4. Key the camera first (move, settle, move), then act the characters to the words.
5. Preview stills at every beat, send frames for review, then render.
6. Audio: voice, then SFX on every cue time used by the picture, then BGM under.
7. Push the video to the repo.

### 10. Engine in this folder

- `src/char.js`: the 2D character rig (canvas).
- `src/main.js`: 3D world, camera keys, acting, captions (three.js, toon shading,
  ink outlines, shadows, motion blur on fast moves).
- `render.mjs`: renders frames with headless Chromium.
- `audio.py`: synthesized BGM and SFX on the same cue times.
- Setup: `npm install`, then `node render.mjs --out frames` and
  `python3 audio.py mix.wav`, then join with ffmpeg.

## B6. Style guide — "2D in a 3D world" Shorts (shorts_style)
## Style guide for "2D in a 3D world" Shorts

When Arman says "**2D video in 3D world**", "**short in this style**", "camera movement", "BGM" or "SFX",
**this is the style he means.** Read this file first before writing any script or shot list.

### The reference set

| # | Short | Video | Audio (mp3) | Transcript |
|---|---|---|---|---|
| 1 | The Burglar Who Only Moved Furniture | yes (58.4s) | no | no; script read from on-screen captions |
| 2 | The Pink Prison Cell Experiment | yes (65.2s) | yes | `transcripts/pink_prison.txt` |
| 3 | He Could Spot Winning Tickets Just by Looking | yes (63.3s) | yes | `transcripts/winning_tickets.txt` |
| 4 | The Job Nobody Wants in Japan | yes (60.5s) | yes | **missing**; ask Arman for it |
| 5 | What the Grave Bell Really Meant | no | yes (59.6s) | `transcripts/grave_bell.txt` |
| 6 | Memory shop (Jerry) | no | no | `transcripts/memory_shop.txt` (Arman called it "Transcript 1") |

The video files were uploaded in the chat and are not in the repo.

---

### 1. The script: rules taken from the transcripts

**Length:** 220–230 words for a 60–65s short. **Pace is 3.6–3.8 words per second**, which is fast. (The earlier estimate of "3 w/s" was wrong. A script written at 3 w/s comes out ~20% too long.)

**Tense and voice:** third person, present tense, casual and dry. The narrator tells it like gossip: "the guy next door decides it's probably the wind."

#### Beat structure

| Time | Beat | Device | Examples |
|---|---|---|---|
| 0–2s | **Hook = the strangest fact, stated flatly.** Start in the middle. | Plain statement, no question | "They buried a man alive with a bell tied to his finger." / "They painted the jail cell pink." / "Look at these two scratch cards." |
| 2–12s | **The rule of this world** | **"You see, …"** | "You see, people were so scared of waking up in a coffin…" / "You see, memories are money here." |
| ~12–35s | **Escalation with precise, funny numbers** | Exact numbers make it believable and funny | 1 pint into 1 gallon, exactly 15 minutes, 300 lb of tattoos, 2 seconds, 2:00 a.m., "Three short, one long", 300 trips to the Bahamas, 90% |
| along the way | **Short deadpan quotes from side characters** | One line each, no tags | "You go check." "No, you go check." / "Bodies twitch. He's dead." / "Barbie's going to love it in here." / "Sir, that's impossible." "Okay." |
| ~35s | **The narrator asks the viewer's question out loud** | **"Wait, ___? Well, …"** / "So what does he do?" | "Wait, practiced? Well, he was never dead." / "Wait, what? Well, nobody can explain it." |
| 35–55s | **A second escalation or turn** | "Until one night…", "Instead…", "But that same week…" | Guard forgets the inmate; the wife just sits there |
| last 5s | **Payoff with a twist of meaning** | Often a second **"You see, …"**, then a cold last line | "every debt got buried right along with him. And the house was all hers." / "it only works for 15 minutes." / "Jerry has no idea who this kid is." |

#### Tone
Not just comedy. The comedy is **deadpan irony**, and endings are often **dark or bittersweet** (Grave Bell, Memory Shop). The jokes come from understatement, never from slapstick in the narration.

#### Endings
- Ending on the last word is enough: no outro, no "subscribe".
- Some endings **loop back to the first shot**. Pink Prison: "…does the exact opposite" plays over the rage shot from the start. Lottery: the script cuts off mid-sentence with "from every… store". Burglar: the burglar sits on the same couch as in the opening, with the cat.

---

### 2. Visual format
- 9:16, 30fps. The first frame already shows the story. No logo.
- **The characters are 2D stick figures in a fully 3D-lit set.**
  - Characters: round white head, thick black outline, bean-shaped body, thin line legs, simple expressive faces.
  - Sets: real perspective, soft shadows, light rays through windows, depth.
- **Captions:** 1–2 words at a time, white bold sans with a black outline, centred mid-screen, synced word by word.
- **Each location has one colour.** Night is deep blue with a warm lamp. The climax colour takes over the frame (pink cell). Colour temperature shows the mood changing.

### 3. Camera grammar

**Almost no hard cuts.** Measured: 1 in Burglar, about 4 in Japan.

Scene changes use:
1. **The camera passes through something.** It follows the character through a window or door.
2. **A POV transition**, such as a fisheye peephole with a round vignette.
3. **The camera drops to floor detail and rises again**, e.g. couch leg, slippers, ruler.
4. **A drone pull-out**: from the scene up to an aerial view, then down into the next place.
5. **An object wipe**: a phone, card or ID passes across the lens.
6. **A cross-dissolve during motion**, so it never sits static.

How the camera moves within a shot:
- **It never stops moving.** A slow push-in of 5–10% runs under every sentence.
- **Snap punch-in on the punchline or reaction word**, about 100%→130% in a few frames.
- **Rage or chaos:** push in, shake, red vein and crack effects, a floor crack under the feet.
- **Fisheye or tilted wide shots** when the world has gone wrong.
- **Angle carries meaning:**
  - Low angle means power (cop, boss).
  - Top-down or high angle means helplessness (couple in bed, man in the corner).
- **Macro inserts on props carry the information:** ruler, paint can, number grids, stopwatch, FIRE button, empty inbox.

### 4. Acting and gags
- Small face changes: side-eye, one brow raised, gritted-teeth grimace, a sweat drop, a closed-eye smile.
- **Hold on a deadpan face** after a dumb line. The face is the joke.
- Gags in the props: a "DON'T MOVE" fridge note, a "DESK STUFF" box, a cobweb in the inbox, a cat as silent witness.
- Characters pop in with squash and stretch. Effects: sparkles for "winner", paper bursts, rainbow highlights on numbers.

### 5. Sound

**Measured:**
- Loudness stays flat around −16 dB the whole way.
- Audio starts at 0.1s.
- Something hits every 0.4–0.6s.

**Silence is used only as a comedic beat.** In all four videos the only full drops (about 0.1s) come right before a punchline or turn:
- Japan 13.6s: "Your new job is… nothing."
- Japan 40.1s: "Then one Monday…"
- Lottery 50.3s: "That's impossible."

**BGM:** a low bed under a dominant voice. The Memory Shop transcript marks `[music]` exactly on the emotional beats (rent, "his head is mostly bad days", "Kid, you sell this", "cured", "every happy year"). So **the music swells on emotional words and stays down everywhere else.**

**SFX (inferred from where the hits fall, not confirmed by ear):**
- a whoosh on every camera move
- a pop when a character appears
- tick, click or thud on props

Genre and instruments are not confirmed. Ask Arman, or analyse the mp3 by ear-equivalent tools before claiming.

---

### 6. Deliverable format when Arman gives a topic
1. A script of 220–230 words with the beat structure above. Mark the "You see," and "Wait, ___? Well," beats and the silence beats.
2. A shot table with one row per caption chunk or camera move. Columns:
   - time
   - VO
   - caption
   - set and acting
   - camera (move, start→end framing, easing)
   - effects
   - SFX
   - BGM (bed, swell, duck, or silence)
3. The transition used into every new location (from the list in section 3).
4. If asked, render it with the code pipeline already in this repo (`video/`, `blackhole/`: skia drawing, ffmpeg render, synthesized audio). **Rendering is possible here.** It is not limited to writing prompts.

### 7. Mistakes made earlier; don't repeat them
1. **Pace was guessed at "3 words/sec".** The real pace is 3.6–3.8. Calculate it from the transcripts.
2. **Dialogue was quoted as exact when it was rebuilt from 1–2-word captions** (the cop line in Burglar). Mark anything taken from captions as approximate.
3. **The tone was called "funny".** It is deadpan irony, often with a dark or bittersweet ending.
4. **Key script devices were missed:** the double "You see,", the "Wait, ___? Well," beat, exact numbers, and two-line deadpan exchanges.
5. **Every video was said to loop.** Only some loop; others end on a cold last line.
6. **It was said that rendering is impossible.** This repo already renders 2D videos from code.
7. **Matching which transcript belongs to which video was not checked against the files.** Always map transcript ↔ media and say which ones are missing.

### 8. Lip sync (rule from Arman)
When a character actually says a line in the narration (a quoted or first-person line, or a question they ask), that character's mouth must speak it. The narrator's own lines stay unsynced.
- Phonemes come from forced alignment of the real voiceover (`lipsync.py`, pocketsphinx).
- Phonemes map to 8 mouth shapes: AA, EE, OO, MBP, FV, L, S and rest.
- Each shape forms 40 ms before its sound, mouth opening follows the voice loudness, and the head nods slightly with it.

---

# PART C — Tools / downloads checklist
- **Higgsfield connector** (MCP): `generate_video` (model `seedance_2_5`, 9:16, 1080p, 5 s, audio on), `generate_video_batch`, `jobs_wait`, `balance`.
- **Blender** 5.x (`bpy` in `/opt/bpyenv`), Cycles; **MPFB** humans + MakeHuman CC0 system assets; **Poly Haven** HDRIs/textures/models.
- **Remotion + Three.js** (`@remotion/three`, r3f, drei, postprocessing); **Playwright + Chromium** for headless Three.js frames.
- **Voice:** Kokoro TTS (`kokoro-onnx`, HF `fastrtc/kokoro-onnx`; Rick's: narrator `am_puck` speed 1.22-1.25, dialogue `am_fenrir`/`am_michael`), or `edge-tts`.
- **Word timings:** faster-whisper `small.en` → `words.json` / `captions.json` / `talk.json`.
- **ffmpeg**, numpy, scipy (audio mix), Python 3. Fonts: Nunito Black (Rick's captions), Montserrat/Poppins-like (Zack captions).
- QA: contact sheets of stills, `signalstats` YAVG/SATAVG check, blackdetect/freezedetect.
