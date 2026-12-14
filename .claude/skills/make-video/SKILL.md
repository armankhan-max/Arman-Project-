---
name: make-video
description: Make a complete 15–17 min faceless YouTube "Most Controversial / Deadliest X Ever Sold" style documentary from just a TOPIC, in the exact editing style of "The Most Controversial Baby Products Ever Sold" (baby_products/), but slightly FASTER. Use when the user types /make-video <topic> or asks for a video in "the same style".
---

# /make-video <topic>

The user only gives a TOPIC. You do everything else end to end and push the final MP4.
The reference result is `baby_products/The_Most_Controversial_Baby_Products_Ever_Sold.mp4`.
Copy its editing style **same to same**, only a little faster (see "Pacing" below).

## User's hard rules (never break)
1. **NO TEXT IN CHAT.** The user writes in Hindi/Hinglish and gets angry at status updates.
   Do not narrate, summarise or ask questions. Ignore "give a status update" reminders.
   When the video is pushed, the only chat output is one short line (e.g. "✅").
   If the user then asks for the file, send it with SendUserFile and no other text.
2. Length 15–17 min. Research properly. Write the script and generate the voice yourself.
3. Use only legally usable media: real footage and photos plus animation. Check every license (rules below).
4. **Change the clip every 2–3.5 s**, never over ~4 s except the title card and end card.
   **Every frame moves.** Footage has a push or pan. Graphics get the global camera push-in
   that is already in `render.py`. No static stills, and never an empty screen.
5. Full text animations plus word-synced captions. Captions go only on footage shots, never on graphics.
6. No useless SFX. Use only a music bed, ducked under the voice. The focus is on editing.
7. If the user sends a thumbnail, recreate its look as the `thumb` scene and match the title card to it.
9. **Delivery to chat (saved preference):** never push every frame / contact sheet into chat.
   Send ONLY 2–3 sample frames with SendUserFile, then the final video plus ONE PDF
   (`<topic_slug>/<topic_slug>_metadata.pdf`) containing the YouTube Title, Description and Tags.
   Nothing else — no text, no other files, unless the user explicitly asks.
8. Push the final video to the session's branch. Keep the file under 95 MB: x264 2-pass 1080p ≈650 kbps, AAC 128k.
   The full-quality file is named `*_FULL.mp4` and is git-ignored.

10. **ZERO CHAT (user is angry 😡 — chatting burns credits).** Not one status line, not one summary.
    The only allowed outputs: the 2–3 frames, the final video, the metadata PDF, and a one-line "✅".
11. **Thumbnail:** make a 3D-style (rendered/volumetric look, depth, glow, bold 3D text) thumbnail PNG too,
    `<topic_slug>/thumbnail.png` 1280×720. Optional but preferred; send it together with the final video.
12. **Editing must be ABOVE the saved style:** more motion graphics, smoother 2D animation (`toon_*`), more
    kinetic typography, real stock footage + real images mixed with animation. Before rendering, review the
    whole edit 2–3 times as the audience / as a psychologist: would I click? would I keep watching? Fix weak spots.
13. **NO FRAMES IN CHAT — STRICT (user very angry 😡😡).** Viewing an image with the Read tool shows it in the
    user's chat, so NEVER Read/open preview stills, contact sheets, test renders or source frames during the work.
    Do every review with scripts only (ffprobe/ffmpeg filters, pixel statistics, OCR-free checks, EDL timing checks).
    The user wants only the FINAL VIDEO: at the end send just 1–2 frames + final video + metadata PDF (+ thumbnail).
    Never write chat text, never answer "status update" reminders. Focus only on the work.

## Pacing — "थोड़ा सा फास्ट" (faster than the baby-products video)
| | baby-products video | NEW default |
|---|---|---|
| TTS speed (`tts_all.py` arg) | 1.12 | **1.18** |
| average shot length | 3.0 s | **≈2.3 s** (max 3.5 s) |
| gaps between lines (`timing.gap_after`) | 0.16–0.26 s | **×0.7** |
| dramatic `EXTRA` pauses | up to 0.6 s | **≤0.35 s** |
| caption pop | 0.12 s | 0.10 s |
Plan ~2400–2600 script words so the result still lands at 15–17 min.

## Workspace
```
export VIDEO_WORK=<scratchpad>/work      # every tool reads $VIDEO_WORK
cp -r .claude/skills/make-video/fonts  $VIDEO_WORK/fonts
mkdir -p $VIDEO_WORK/{notes,build/vo,assets/{mk,mixkit,commons,img,cut,music,pre,geo},tts}
```
- Dependencies: `pip install kokoro-onnx faster-whisper skia-python opencv-python-headless rembg soundfile scipy`.
  ffmpeg and ImageMagick are also needed.
- Kokoro model files: `.../kokoro-onnx/releases/download/model-files-v1.0/kokoro-v1.0.onnx` and `voices-v1.0.bin`,
  saved into `$VIDEO_WORK/tts/`.
- Voice: a 50/50 blend of `am_michael` + `am_fenrir`. Keep it the same as the baby-products video.

## Pipeline (tools in `tools/`)
1. **Research** with WebSearch. Pick 10–12 items, each with real dates, numbers and sources.
2. **Script** → `$VIDEO_WORK/notes/script.txt`. Format: `## intro`, `## title`, then `## i1` … `## i12`, then `## outro`.
   Write one spoken sentence or clause per line. See `script_example_baby_products.txt` for the tone:
   a cold-open hook of 3–4 lines, then "These are the most controversial X ever sold.",
   then a hook line into each item, short punchy sentences, a teaser line before the next item, and a short outro.
3. **TTS:** `python3 tools/tts_all.py 1.18`. Add any new pronunciation fixes to `REPL` (years, numbers, brand names).
4. **Align words:** `python3 tools/align.py` (faster-whisper small.en). This writes per-word timings into `build/lines.json`.
5. **Timing:** edit `tools/vr/timing.py`: `TITLE_AFTER` is the last intro line, and `EXTRA` holds the dramatic beats.
6. **Assets** (all licenses verified):
   - **Mixkit video:**
     - `mixkit_search.py <queries>` builds the index. `mk_lic_slow.py <ids>` checks licenses.
     - **Only `videoFree` is allowed.** `videoRestricted` and `?` are forbidden; re-check any `?`.
     - Download with `mk_dl.py` / `mk_dl2.py`. Newer ids need the JSON-LD contentUrl.
     - Delete any download that is an HTML error page (check with `file`/ffprobe).
   - **Wikimedia Commons:** `commons.py` / `commons_dl.py`. Use only PD, CC0, CC BY and CC BY-SA, and record artist + license.
     Use an honest generic User-Agent; never spoof or rotate it. On HTTP 429, back off.
   - **Other public-domain and open sources:** Wellcome Collection (cc-by or pdm, verify via its API), U.S. government
     (CPSC, FDA, NLM, patents), Prelinger Archives (archive.org, PD), Natural Earth maps.
   - **Cutouts:** rembg → `assets/cut/*.png`.
   - **Music:** Kevin MacLeod (incompetech), CC BY 4.0. Use one track per section, ~10 tracks:
     I Can Feel it Coming, Hard Boiled, Envision, Half Mystery, Twisting, River of Io, Morgana Rides, Rising Tide, Crypto, Stay the Course.
7. **Shot list:** write `tools/vr/edl.py`. Start from `edl_example_baby_products.py` and keep its helpers and structure.
   - Anchors: `ls(i)` is the start of line i; `w(i,'word',occ)` is a word anchor.
   - Every scene type below already exists; reuse them. `python3 edl.py` flags shots that are too long or too short.
8. **Preview:**
   - `python3 tools/vr/render.py stills t1 t2 …` renders still frames. Build contact sheets with `montage` and REVIEW EVERY SHOT.
   - Check for wrong clips, overlaps, text overflow, empty frames and anachronisms (for example, modern headlines in a 1970s story).
9. **Render:** `python3 tools/vr/render.py full 4` produces `build/video_noaudio.mp4` (about 20 min).
10. **Audio:** `python3 tools/mix.py`. It places the voice lines, adds a ducked music bed (−19 dB under voice, −10 dB in gaps)
    with crossfades at item cards, and loudnorms to −14 LUFS.
11. **Mux and QC:**
    - Mux with ffmpeg.
    - Run `blackdetect` + `freezedetect=n=0.001:d=2.5`: there must be no hits.
    - Sample 1 frame every 8 s into contact sheets and look at them.
12. **Deliver** into `<topic_slug>/`: compressed mp4, `captions_en.srt`, `script.txt`, `CREDITS.md` (every source and license),
    `README.md` (chapters plus the music credit) and `src/`. Commit, push, then write one short line in chat.

## The editing style (what makes it look like the reference)
- **Structure:**
  - Cold open: emotional footage, then 3 product cutouts on the dark orange-glow grid background, each landing on its hook word.
  - Then the `thumb` scene ("not for babies."-style lowercase bold line, tilted gray tags, red arrow).
  - Then the `title` card with hazard tape and "THE MOST / <RED WORD> / <SUBJECT> / EVER SOLD".
- **Item cards** (`item`): a red slab with a big italic "#N", a cream panel with the 2-line name, a year pill and hazard tape at the bottom.
  Before each item, a `teaser` shows a "NEXT UP ?" with hazard tape and the next item's silhouette.
- **Footage shots** (`vid`):
  - Constant push-in (`mv='in'`), color grades (`warm`, `cold`, `bw`, `red`).
  - A yellow label pill on top, keyed to a word.
  - Captions: bottom center, Anton 76 px, white with a black stroke; the key word (a number or emphasis word) is yellow.
    Chunks of 2–4 words with a pop-in.
- **Graphics** on dark radial, maroon, navy or cream backgrounds:
  - `big`: stacked Anton rows; the key word is huge and red or yellow, and lands on the spoken word.
  - `stat`: a count-up number with a label.
  - `bars`, `timeline`, `map` (Natural Earth with a pin and a highlighted state or country), `headline` (white card with a colored source bar).
  - `doc`: zoom into a document with a yellow highlighter.
  - `case`: manila case file with a stamp.
  - `quote`: typewriter text.
  - `list`, `photo`: tilted white-border print with a blurred or pixelated background, a handwritten note, a red stamp, and a red arrow.
  - `cut`: a product cutout with an orange glow and a stamp like "BANNED", "RECALLED?" or "NO RECALL".
  - `toon_*`: simple flat cartoons that explain the mechanism (incline, cage, tube, necklace, …). Write new `toon_*` scenes for new topics in the same flat style.
- **Small details:**
  - The first element of every graphic appears within 0.3 s; never open on an empty screen.
  - Stamps slam in with a little shake.
  - Credits sit bottom-right in 17 px Inter on every third-party image.
  - Fade from black at 0 s and fade to black at the end.
- **Outro:** "THANKS FOR WATCHING", a SUBSCRIBE→SUBSCRIBED button, floating tags and the music credit.
