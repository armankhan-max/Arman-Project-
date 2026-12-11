# OBSIDIAN FILES: production kit

Everything needed to make a new episode in the same style and the same voice.
When the request is simply "make the next OBSIDIAN FILES video", follow this runbook.

```
obsidian_files/
  CHANNEL.md              name, description, keywords, look & sound rules
  channel_config.json     voice (Kokoro am_michael @1.12), palette, fonts, size
  branding/               logo, profile picture, banner, watermark
  transcripts/            reference transcripts (style study only, never re-used)
  docs/STYLE_GUIDE.md     how the reference channel edits, and how we adapt it
  pipeline/               the tools (below)
  videos/epNN_slug/       one folder per episode
```

## Pipeline

| Step | Command (run inside the episode folder) | Output |
|---|---|---|
| 1. Script | write `script_epNN.py` (copy ep01 as template): `BEATS` = (narration, shot), `SAY` pronunciations, `TITLE`, `TAGS`, `SOURCES` | |
| 2. Voice | `python ../../pipeline/tts.py .` | `voice.wav`, `timeline.json` |
| 3. Satellite | `python ../../pipeline/sat.py assets/sat name=lat,lon,zoom[,night] ...` | `assets/sat/*.jpg` |
| 4. 3D | `blender -b --factory-startup -P ../../pipeline/blender_scenes.py -- assets/renders [names]` | `assets/renders/*.png` |
| 5. Picture | `python ../../pipeline/render_episode.py . --out video_noaudio.mp4 --jobs 4` | silent 1080p30 video |
| 6. Sound | `python ../../pipeline/soundtrack.py .` | `mix.wav` (voice + score + SFX) |
| 7. Final | `ffmpeg -i video_noaudio.mp4 -i mix.wav -map 0:v -map 1:a -c:v copy -af loudnorm=I=-14:TP=-1.5:LRA=11 -c:a aac -b:a 192k -movflags +faststart FINAL.mp4` | upload file |
| 8. Pack | `python ../../pipeline/upload_pack.py .` and `python ../../pipeline/branding.py thumb .` | captions, description, chapters, thumbnails |

Preview any moment: `python ../../pipeline/render_episode.py . --still 123.4 frame.png`

Setup on a fresh machine: `pip install kokoro-onnx soundfile scipy skia-python pillow numpy huggingface_hub`,
`apt-get install libegl1 espeak-ng fonts-bebas-neue fonts-ibm-plex fonts-courier-prime fonts-dkg-handwriting blender`,
then download `onnx-community/Kokoro-82M-v1.0-ONNX` (`onnx/model.onnx` + `voices/am_michael.bin`) into `pipeline/models/`
(`voices.npz` is built from the `.bin` files, see `tts.py` notes) and Natural Earth `ne_10m_admin_0_countries.geojson` there too.

## Shot vocabulary (`S(bg, *fg, tag=, date=)`)
- **bg:** `"sat:name"`, `"night:name"`, `"render:name"`, `"dark"`, `"paper"`, or `MAP(view, hl=[ISO3], marks=[(label, lon, lat, 'o'|'r'|'x')], routes=[([(lon,lat)...], label)], rings=[(lon, lat, km)], flash=(lon, lat))`
- **fg:** `H(lines.., sub=)` headline · `STAT(label, num, unit, note)` counting number · `Q(text, hl=[phrases], src=)` paper quote with highlighter · `TL((date, text)..)` timeline · `L(items.., title=)` list · `CH(num, title)` chapter card · `DOC(head, lines, stamp=, hl=)` typed document · `CMP(lt, litems, rt, ritems)` side by side · `K("grid", cells=)` · `K("hand", lines=)` · `K("depth")`, `K("dial")`, `K("section")` diagrams · `K("subscribe")` · `K("title")` · `K("end")`
- A beat whose text is a number is a silent hold (chapter cards, title card).

## Picking the next topic (same niche, new angle)
Pick a story with: a secret site or covert deal + a documented paper trail + a live news hook.
Good next files: Fordow before and after the bombs · the missing 440 kg of uranium · North Korea's Yongbyon ·
Pakistan's A.Q. Khan network · South Africa's six bombs it dismantled · the Vela flash on its own · Saudi Arabia's
missile bases · the Strait of Hormuz playbook. Keep the title formula: *[Actor] [did/said X]. [Twist / what happens next].*

## Starting a new chat (owner's workflow)
Open a new Claude Code chat on this repo (`armankhan-max/Arman-Project-`, branch `claude/youtube-channel-video-editing-wluabc`),
then run: `/episode <topic>`. `CLAUDE.md` at the repo root loads the standing rules automatically.
First thing in a new chat: `bash obsidian_files/setup.sh` (installs tools, downloads the voice model and map data).

## Standing rules (owner, 2026-12)
1. **Real products only.** Any product, device or object in an animation/3D scene must be the real thing (true shape,
   labels, materials), researched first. No generic placeholder boxes.
2. **Better animation every episode.** Continuous camera motion, real lighting, detailed materials, animated reveals,
   no static holds. Ep01 is the minimum bar, not the target.
3. **Thumbnails** use `pipeline/thumbs_v2.py` (reference style: real image, white line + red box line, thin red arrow, red ellipse).
4. The title is chosen by Claude from the topic using the channel formula. No video is made until a topic is given.
