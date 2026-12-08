# Channel notes (Arman) — read before making any video

## How the owner wants to work
- Reply in Hindi. At the start write only: "ओके बॉस काम स्टार्ट कर रहा हूँ". Then NO text in chat until the end.
- Don't post analysis, frames or progress in chat. At the end: send the final video (and thumbnail) + 1-2 lines only.
- Commit + push the final video, thumbnail and code to the session branch.
- Credits are low: don't spend Higgsfield/AI-generation credits. Build everything with code (Python/PIL/numpy/ffmpeg), free stock/archival footage (Internet Archive Prelinger = public domain), Wikimedia Commons photos (credit them on screen), Kokoro TTS voiceover (HF/GitHub model, runs locally).

## Content rules
- Niche: FOOD (food brands, fast food, snacks, drinks).
- Reference channels: "Steve Talks Food" (Deadliest ... Ever Sold, dark crime/countdown style) and "Mr. Company" (Brand Is (Finally) Getting What They Deserve..., brand-collapse story).
- Titles: take a reference title and change only 1-2 words (new angle), keep it food-based.
- Script: Netflix-style crime / documentary narration, facts with dates and numbers, hook first, ends with comment question + subscribe.
- Editing: dark crime-doc look (grain, vignette, caution tape, case cards, stamps, maps, charts, document/newspaper inserts, kinetic text), mixed with Mr. Company style (clean floating rounded photo cards, charts, article screenshots with yellow highlight). Keep improving quality every video.

## THUMBNAIL RULE (important — always)
Thumbnail must be 100% in the **Mr. Company** style:
- Light grey/white soft gradient background, no dark colours.
- Short 2-3 word sentence-case line at the top in big black bold sans (e.g. "it's Finally over", "it Sucks now", "they're too Greedy", "Nobody Eats"),
  with the key word(s) underlined by a thick RED line.
- Centre: clean cut-out product hero composite of the brand (cup + main item + fries/sides, brand packaging), soft drop shadow,
  often a gold crown / small brand prop. Nothing else, no stamps, no clutter.

## Pipeline (code lives in each video folder under code/)
script.py (beats: narration + visual) -> tts.py (Kokoro, am_michael 0.75 + am_onyx 0.25) -> build.py video (PIL frames -> ffmpeg segments) -> audio.py (voice + synthesized music/sfx) -> ffmpeg concat + loudnorm -14 LUFS.
