# Channel notes (Arman) — read before making any video

## How the owner wants to work
- Reply in Hindi. At the start write only: "ओके बॉस काम स्टार्ट कर रहा हूँ". Then NO text in chat until the end.
- Don't post analysis, frames or progress in chat. At the end: send the final video (and thumbnail) + 1-2 lines only.
- Commit + push the final video, thumbnail and code to the session branch.
- Credits are low: don't spend Higgsfield/AI-generation credits. Build everything with code (Python/PIL/numpy/ffmpeg), free stock/archival footage (Internet Archive Prelinger = public domain), Wikimedia Commons photos (credit them on screen), Kokoro TTS voiceover (HF/GitHub model, runs locally).

## How to start a new video
- The owner types `/video <topic>` (skill in .claude/skills/video/SKILL.md). Find the title, facts and script yourself.
- Engine code + fonts + map data live in `engine/`; `bash engine/setup.sh <workdir>` prepares everything in a fresh container.

## Owner's standing rules (latest)
- In animations always use REAL products (real photos, cut out with u2net). Code-drawn props only as a last fallback, made to look like the real product.
- Make the animations better with every video (new effects, smoother motion, better 3D/parallax), never reuse the old look unchanged.

## Content rules
- Niche: FOOD (food brands, fast food, snacks, drinks).
- Reference channels: "Steve Talks Food" (Deadliest ... Ever Sold, dark crime/countdown style) and "Mr. Company" (Brand Is (Finally) Getting What They Deserve..., brand-collapse story).
- Titles: take a reference title and change only 1-2 words (new angle), keep it food-based.
- Script: Netflix-style crime / documentary narration, facts with dates and numbers, hook first, ends with comment question + subscribe.
- Editing: dark crime-doc look (grain, vignette, caution tape, case cards, stamps, maps, charts, document/newspaper inserts, kinetic text), mixed with Mr. Company style (clean floating rounded photo cards, charts, article screenshots with yellow highlight). Keep improving quality every video.

## THUMBNAIL RULE (important — always, latest owner instruction wins)
Owner's latest choice: **Steve Talks Food look** for background + text, products must look 3D/realistic (never flat 2D).
- Background: dark navy/purple with a faint square grid, warm red/magenta glow behind the products, dark vignette.
- Text: ONE big white bold lowercase word with a full stop at the top (e.g. "poison.", "banned.", "radioactive.", "stale."), soft shadow.
- 3-4 small grey rotated label tags in the corners ("toxic?", "illegal", "fake tuna?"...), a hand-drawn red arrow pointing at the hero item.
- Centre: real cut-out product photos (u2net background removal) + code-rendered 3D-lit props (cup, crown, cookies...) with shadows.
- Earlier option (if asked): Mr. Company style = light grey bg, black sentence-case line with red underline under the key word.
- See subway-finally/code/thumb_steve.py (current) and thumb3d.py (light version).

## Pipeline (latest engine in engine/code, each video folder keeps its own code/ copy)
script.py (beats: narration + visual) -> tts.py (Kokoro, am_michael 0.75 + am_onyx 0.25) -> build.py video (PIL frames -> ffmpeg segments) -> audio.py (voice + synthesized music/sfx) -> ffmpeg concat + loudnorm -14 LUFS.
