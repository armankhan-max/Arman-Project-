# How Inflation Is More Terrifying Than Debt: how it was made

All of it is code. No stock footage, no paid tools.

| Step | File | Output |
|---|---|---|
| Script (41 scenes, ~2,800 words, 11 chapters) | `script.py` | narration and on-screen captions |
| Voice (Kokoro-82M TTS, `af_heart`, word timestamps) | `tts.py` | `build/voice.wav`, `build/timeline.json` |
| Style kit (neon line art, icons, charts, text) | `gfx.py`, `kit.py` | |
| Scenes, timed to spoken words | `scenes1.py` … `scenes4.py`, `engine.py` | |
| Video render (skia, 1920×1080, 30 fps, 4 workers) | `render.py` | `build/video_voice.mp4` |
| Music + SFX (synthesised, ducked under voice) | `audio.py` | `build/mix.wav` |
| Logo, banner, thumbnails | `branding.py` | `branding/` |
| Subtitles + chapters | `make_kit.py` | `release/` |

Rebuild everything:

```bash
python tts.py
python render.py --audio build/voice.wav --out build/video_voice.mp4 --jobs 4
python audio.py
ffmpeg -i build/video_voice.mp4 -i build/mix.wav -map 0:v -map 1:a -c:v copy \
  -af loudnorm=I=-14:TP=-1 -c:a aac -b:a 192k -movflags +faststart how_inflation_is_more_terrifying_than_debt.mp4
python branding.py branding
python make_kit.py
```

Preview single frames: `python still.py OUTDIR sceneid:seconds ...`

Colour code used throughout: gold = money / buying power, cyan = debt, red = inflation, pink = prices, purple = history, green = growth.
