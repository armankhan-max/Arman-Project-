---
name: video
description: Make a full food-niche documentary YouTube video (Steve Talks Food / Mr. Company style) from just a topic — research, title, script, Kokoro voiceover, code-rendered animations, real product photos, music/SFX, Steve-style thumbnail — then commit, push and send it. Use when the owner types /video <topic> or asks for the next video.
---

# /video <topic>  — make the next channel video end to end

The owner (Arman) gives only a TOPIC (e.g. "candy", "Starbucks", "energy drinks", or nothing).
You do everything else yourself. Read `CLAUDE.md` first — its rules win.

## 0. Behaviour (strict)
- First and only chat line at the start: **"ओके बॉस काम स्टार्ट कर रहा हूँ"**. Then NO text in chat until the end
  (no analysis, no frames, no progress).
- At the end: SendUserFile the HQ video + thumbnail, then reply in Hindi with 1-2 lines only.
- Never spend Higgsfield / AI-generation credits. Everything is code + free assets.
- Commit + push the video folder to the session branch.

## 1. Title (find it yourself)
- Take one of the reference title patterns and change only 1-2 words, food-based, matching the topic:
  - Steve Talks Food: "The Deadliest ___ Ever Sold", "The Most Dangerous ___ Ever Sold", "___ That Were Banned For A Reason"
  - Mr. Company: "___ Is (Finally) Getting What They Deserve...", "The Downfall of ___", "Why ___ Is Dying"
- Alternate the two styles between videos (check the existing folders: deadliest-drinks, subway-finally, deadliest-snacks).
- If no topic is given, pick a food brand/snack/drink story not used yet.
- Use WebSearch to research: real dates, numbers, court cases, recalls, deaths, fines. Only state facts you can
  back up; round or soften ("more than a dozen") when unsure. Avoid photos of private people/minors.

## 2. Setup (fresh container)
```bash
bash engine/setup.sh /tmp/work/<slug>        # copies engine/code, links fonts+geo, downloads Kokoro + u2net (free)
export SCR=/tmp/work/<slug>
```
Keep the work folder in the scratchpad if one is given (use it instead of /tmp/work).

## 3. Script  ($SCR/code/script.py — copy the format from script_example.py)
- ~60-70 beats, 7-10 minutes. Hook first (cold_open + a shocking fact), title card, then chapters / countdown
  (#6 → #1 with `case3d`), outro with a comment question + subscribe (`comment`, `end`).
- Netflix crime-doc narration, short sentences, numbers spelled the way they should be spoken
  ("twenty twenty three", "U S"). Each beat: `b(say, visual_type, **params)`.
- Mix many visual types; never the same type twice in a row.

## 4. Assets — USE REAL PRODUCTS (owner's rule)
- Whenever a product appears in an animation (hero, photo3d, evidence board, case3d background, thumbnail),
  use a REAL product photo: Wikimedia Commons (`code/fetch.py`, it is rate-limited: be patient, run in background
  with `python3 -u`), Wikipedia lead images (`code/wiki.py`), Openverse if reachable.
  Cut the product out with u2net: `python3 code/cutout.py $SCR/rembg/u2net.onnx in.jpg=$SCR/img/<key>_cut.png`
  (crop tightly to the product first; check the result visually, fix hands/background bits).
- Code-drawn 3D props (`code/props.py`) are ONLY a fallback when no usable real photo exists — and then
  make them look like the real product (shape, colours, label), never a generic cup.
- Map photo keys → files in `$SCR/code/imgmap.json`; licences go in `$SCR/img/meta.json` (credits are drawn on screen).
- Archival B-roll: Internet Archive Prelinger collection (public domain) via archive.org advancedsearch +
  `/metadata/<id>`; make a contact sheet with `code/sheet.py` and pick timestamps without title cards.

## 5. Animation — make it BETTER every video (owner's rule)
Engine = `render.py` (base crime-doc scenes) → `render2.py` (Mr. Company light scenes) → `render3.py` (latest).
render3 scene types: `title3, case3d, photo3d, hero, evidence, tags_burst3, counter, paper_spin, email,
kinetic` (+ all older: map_us, map_world, doc, verdict, stamp, stat, stat3, flow, timeline, label, equation,
list, micro, flatline, mugshot, video, comment, end ...). Transitions: glitch (case cards), zoom-blur (stats),
alternating whip pans; dust particles, light leaks, chromatic fringe.
- Each new video add at least 2-3 real upgrades (e.g. smoother easing/motion blur, parallax 2.5D photos with
  u2net foreground/background layers, 3D product turntables from cutouts, animated charts, better text reveals,
  camera moves, richer sound design). Put them in a new `render4.py` (import render3, register only its own
  `sc_*` functions — check `getattr(v,'__module__','')==__name__`), and wire it into build.py/audio.py/test.py.
- Check stills before the full render:
  `python3 code/build.py plan && python3 code/build.py stills all 0.65` → make contact sheets and LOOK at them.
  Quick test of single scenes: `python3 code/test.py 5,6 0.2,0.6,0.9`.

## 6. Build
```bash
python3 code/tts.py $SCR                       # Kokoro am_michael 0.75 + am_onyx 0.25 → vo/*.wav, vo/durs.json
python3 code/build.py video 4                  # segments → seg/ (run in background, ~25-40 min)
python3 code/audio.py                          # voice + synth music + SFX → mix.wav (add SFX for new scene types)
ffmpeg -f concat -safe 0 -i seg/list.txt -i mix.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k \
  -af loudnorm=I=-14:TP=-1.5:LRA=11 -ar 48000 -shortest final_hq.mp4
ffmpeg -i final_hq.mp4 -c:v libx264 -crf 20 -maxrate 6000k -bufsize 12000k -c:a copy -movflags +faststart <Title>_HQ.mp4   # send this
ffmpeg -i final_hq.mp4 -c:v libx264 -crf 23 -maxrate 1600k -bufsize 3200k -c:a copy -movflags +faststart repo.mp4          # commit this (<100MB)
```

## 7. Thumbnail (Steve Talks Food look — see CLAUDE.md)
Dark navy grid + red/magenta glow, ONE big white lowercase word with a full stop ("lethal.", "banned."),
3-4 small grey rotated tags, red hand-drawn arrow at the hero item, REAL product cut-outs (3D-lit look, shadows).
Adapt `code/thumb.py`. Look at the result before sending.

## 8. Deliver
- New repo folder `<slug>/` with `<Title>.mp4` (repo copy), `thumbnail.jpg`, `narration.txt`, `code/`.
- Commit (with the session's attribution lines) and push to the session branch.
- SendUserFile: HQ video + thumbnail. Then 1-2 Hindi lines. If the owner asks, give title / description / tags
  (category: Education).
