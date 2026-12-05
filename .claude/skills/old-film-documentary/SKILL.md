---
name: old-film-documentary
description: Make a full 40-60 minute old-photo (sepia, 1880s-1950s) historical-mystery documentary video from just a TITLE, in the style of the "Sealed Century" YouTube channel (e.g. "A Giant Skeleton Was Found 52 Feet Under a Nebraska Cornfield in 1927: Something Was Still Buried With Him"). Writes the script, makes the voiceover (same Kokoro am_michael voice every time), downloads public-domain archive photos and films, generates old-style AI images, adds pinned-tag / depth-chart / title-card / detective pin-board overlays, renders 16:9 with film grain and push-in/pan motion, and delivers ONE phone-safe MP4 plus a thumbnail. Use whenever the user gives a title like this, says "giant wala video", "Sealed Century style", "old film documentary", "vaisa hi video bana do", or asks for the next video in this series.
---

# Old-film documentary (giant / sealed-century style)

Two finished examples live in this repo: `giant/` (Giant Skeleton, Nebraska 1927, 47 min) and `mailtrain/` (Mail Train, Kansas 1934, 43 min). Copy their approach exactly.

## How the user wants you to behave (important)
- The user writes in Hindi/Hinglish. Reply in short Hindi. **Almost no text.** First reply: one line like "OK boss, काम शुरू कर रहा हूँ।" Then just work. Short status lines only when needed.
- If the user gives only a channel/topic (no exact title), first propose 3 titles (copy a Sealed Century title, change 1-3 words, keep "N Feet Under a <State> <Field> in <Year>: <hook>") and wait for the pick. If a title is given, start immediately.
- Deliver **one single video**. Never send parts. Send 2 frames + thumbnail first, then the video.
- Voice: **always** Kokoro `am_michael`, speed `0.92`, en-us. Never change it.
- Length: 45-50 min of audio = about 7,500 words of narration.
- Audience is older people: calm, clear, warm storytelling, short sentences, concrete details, dates, names.
- The story is fiction. Keep it believable (real historical backdrop is fine, e.g. the 1873 Easter blizzard), but say in the description that it is a dramatized fictional story with AI images. Do not drop that line.
- Be economical with credits: do not open more contact sheets than needed (about 6-8 images total to review), do not re-read files, run long steps in the background and wait with long timeouts.

## Pipeline (A to Z)
Work in a new folder `videos/<slug>/` (or top-level `<slug>/` like `giant/`). `SKILL=.claude/skills/old-film-documentary`.

1. **Setup** (about 5 min): `cd <slug> && bash ../$SKILL/setup.sh` (adjust the relative path). This copies tools and downloads the CPU torch build, SDXL-Turbo, the Kokoro voice, and fonts.

2. **Script**: write `plan/script1.txt` ... `plan/script4.txt` (sorted names; TTS reads `plan/script*.txt` in order). One line per beat:
   `pool | narration sentence(s) | optional overlay`
   - Overlays: `tag:Small line/BIG LINE` (pinned paper tag), `depth:52` (depth chart, labeled "Cornfield"; edit the label in `tools/overlay.py` for other settings), `title:Place, State/Season Year` (chapter title card).
   - `board | ...` = full-screen detective cork board with photos, notes and red string (built in step 5). Use it 5-7 times at "lay out the evidence" moments.
   - `black |` (empty text) = chapter break, 1.3 s black.
   - Structure (see `examples/script1-4.txt`): cold-open hook (the find, the number, the mystery, "four records") → subscribe + "get comfortable" → setting and family → the dig, foot by foot with depth overlays → the find → backstory (decades earlier) → authorities, scientist, notebook → crowds, newspapers, rich men from the East, theft attempt, pastor sermon, doubters → the dead man's own last notebook entries (emotional core) → decision/court → burial → what became of each record/person → "lay the four records side by side" → closing questions + CTA.
   - Check word count: `cat plan/script*.txt | grep -v '^#' | awk -F'|' '{print $2}' | wc -w` → aim for 7,300-7,800.

3. **Voice**: `nohup python3 tools/tts.py > tts.log 2>&1 &` (about 25 min; writes `voice.wav` and `plan/timeline.json`). Then the music bed and mix:
   `python3 tools/audio.py voice.wav bed.wav && ffmpeg -y -i voice.wav -i bed.wav -filter_complex "[0:a]aresample=48000,pan=stereo|c0=c0|c1=c0[v];[v][1:a]amix=inputs=2:normalize=0,loudnorm=I=-14:TP=-1.5:LRA=11[o]" -map "[o]" -ar 48000 mix.wav`

4. **Visuals** (start these in parallel with writing the script; the AI step runs best after the TTS step):
   - **Archive photos** (public domain, Library of Congress FSA/OWI 1935-45 black and white): write `tools/q.txt` (`tag|query`, about 35 queries; see `examples/stock_queries_*.txt`), split into 4 and run `tools/loc.py get stock/fsa <tag> "<query>" 30` in 4 parallel loops (same as the earlier sessions). Then `python3 tools/autocrop.py stock/fsa stock/fsa_c` (removes negative borders and handwritten numbers). Review with `COLS=12 TW=150 TH=105 python3 tools/sheet6.py sheets/x.jpg stock/fsa_c/<tag>_*.jpg` (2-3 sheets) and pick names.
   - **Archive films** (Prelinger, public domain): `python3 -I tools/iafetch.py <archive.org id>` into `stock/films/`. Good ones: `0884_Plow_that_Broke_the_Plains_The_16_30_36_10` (plains, farmers 168-250 s, 440-470 s), `0234_Wheat_Farmer_The_05_58_43_00` (farm life, dinner 388-410 s), `0925_Miracle_of_Corn_Growth_The_12_00_02_11` (cornfields 106-215 s), `6108_Mail_A_Story_of_the_United_States_Postal_Service_The_01_17_13_00`, `6136_One_Hundred_Years_of_Railroad_Development_01_33_49_15` (crop top 25%), `back_to_the_farm` (1910s farm 25-80 s, 106-176 s). Use `tools/filmsheet.py film.mp4 10 sheets/film_x` to find usable seconds and avoid any title cards with text.
   - **AI images** (local SDXL-Turbo, about 12 s each, bf16 on CPU): write `ai/shots.json` (`[{"id","p","n":3}]`, about 55 prompts; see `examples/ai_prompts_giant.json`). Include the people (portraits), key objects, the find, the scenes from decades earlier, crowd and reporters, burial, and `thumb`/`thumb2` thumbnail scenes. Run `cd ai && nohup python3 ../tools/gen.py shots.json . > gen.log 2>&1 &`. Review once with a sheet and delete bad ones (modern machines, wrong era, weird faces).
   - **Pin boards**: `python3 tools/board.py comp/board_1.png 1 "ai/a.png;ai/b.png;ai/c.png;ai/d.png" "Note 1;Note 2;Note 3"`. Make 6 boards with different photos and notes; they are used in order on `board` lines.

5. **Pools**: write `plan/pools.py` mapping every pool name used in the script to sources: `A("aiprefix")` for AI images, `FS("tag_07", ...)` for cropped FSA photos, `V(film, t0, t1)` for film clips. See `examples/pools_giant.py`. Every pool should have 3+ sources so nothing repeats. Keep the `dark` and `black` pools.

6. **Build and preview**: `python3 tools/build_edl.py` (must print `missing {}`), then preview 3-4 frames with `python3 tools/render.py plan/edl.json /tmp/x.png --still <sec>`.

7. **Render** (about 60-75 min for 47 min of video on 4 CPUs):
   `nohup bash -c 'python3 tools/render.py plan/edl.json render_parts --jobs 4 && cd render_parts && ffmpeg -y -f concat -safe 0 -i list.txt -c copy video_only.mp4 && cd .. && ffmpeg -y -i render_parts/video_only.mp4 -i mix.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -shortest -movflags +faststart <slug>_FULL.mp4 && echo RENDER_OK' > render.log 2>&1 &`
   ("Broken pipe" lines in the log are harmless.)

8. **Thumbnail** (the style the user likes): `cp $SKILL/fonts_anton.ttf . && python3 tools/thumb_style.py ai/<scariest-find>.png ai/<main-man-portrait>.png ai/<setting>.png "WHAT WAS IN" "HIS ARMS?" thumbnail_1920x1080.jpg`. This gives the inset with the orange frame top-left (use an image from the video), a big white line plus an orange line of curiosity text drawn from the script, the main character on the right, and a film finish so it does not look AI.

9. **Deliver** (phone-safe: the user's app shows "failed" for files over about 90 MB):
   `ffmpeg -y -i <slug>_FULL.mp4 -vf "scale=854:480,hqdn3d=3:3:5:5" -c:v libx264 -preset slow -profile:v main -b:v 160k -maxrate 210k -bufsize 400k -c:a aac -b:a 40k -ac 1 -movflags +faststart <Title_Words>_FINAL.mp4` → about 70 MB for 47 min.
   Send 2 frames + the thumbnail (SendUserFile), then the FINAL mp4. Delete `render_parts/`. Commit the folder (a `.gitignore` excludes stock/ai/comp/sheets/wav/FULL) and push to the session branch.

10. If asked: give the title, description (story summary, "four records" line, subscribe line, fiction + AI disclaimer, 4-5 hashtags), about 20 comma-separated tags, and Category: Education.

## Gotchas learned
- Wikimedia Commons rate-limits (429). Use the LoC FSA collection (`tools/loc.py` already targets it) and Internet Archive instead.
- SDXL in fp32 runs out of memory (16 GB). `gen.py` uses bf16. Do not run two SDXL processes at once.
- TTS and SDXL at the same time both slow down a lot. Run TTS first or let SDXL wait.
- Check AI images for anachronisms (steel oil derricks, modern excavators, modern banknotes) and remove them from pools.
- Stills are rendered as grayscale + sepia LUT. Only overlays and pin boards keep color.
