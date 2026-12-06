# AI Channel: guide for making every new video

This folder is the whole channel: the style, the title formula, the script rules and the code that
turns a script into a finished, fully edited video (voice-over, animation, subtitles, music, SFX, thumbnail,
upload kit). Start any new chat with: **"Read ai-channel/CHANNEL_GUIDE.md and make the next video."**

---

## 1. What the channel is

- **Niche:** AI future + money. Main subject is **AI**. **Finance** angles raise RPM (money, savings, rent,
  pensions, jobs, investing) and curiosity. The **future year** (2030, 2037, 2050…) is the hook: future
  videos perform best on the reference channel ("Your Life in 2050…" 293K, "A Day in 2037…" 102K).
- **Tone:** the reference channel is hopeful ("if we get AI right"). We are its **dark mirror**: scary,
  curious, a little unsettling, but **honest**. Every real-world claim is sourced. The scary part is the
  *scenario*, never invented facts. Every video ends with agency: it isn't settled, here's what decides it.
- **Format:** 8–10 minutes (over 8:00 for mid-roll ads), second-person narration ("You wake up…"),
  one ordinary day in the future, hour by hour, with "Back in the twenties…" real-fact cards.

## 2. Title formula (how titles are made)

Take a proven title from the reference channel and **change 1–2 words** so it becomes **AI + money + scary**.
Numbers can change too. Keep the future year.

| Reference title (views)                          | Our version                                         |
|--------------------------------------------------|-----------------------------------------------------|
| Your Life in 2050 If We Get AI Right (293K)      | **Your Money in 2050 If We Get AI Wrong** ✅ ep01    |
| The First Generation That Won't Grow Old (144K)  | The First Generation That Will Never Retire         |
| A Day in 2037 With Superintelligence (102K)      | Your Bank Account in 2037 With Superintelligence    |
| AI Is Taking Jobs in This Order (91K)            | AI Is Taking Your Money in This Order               |
| The Singularity Was Predicted for This Friday    | The Crash Was Predicted for This Friday             |
| Superhuman AI Is Coming Next Year                | The AI Recession Is Coming Next Year                |
| AI Will End Capitalism (55K)                     | AI Will End Your Savings                            |
| Sam Altman Says Everything Will Get Cheap        | Sam Altman Says Your Salary Will Get Cheap          |
| Why Elon Says Saving Money Is Pointless          | Why Your Savings Will Be Worthless by 2040          |
| AI Progress Is Going Vertical                    | Rent Is Going Vertical (and AI Is Why)              |
| MIT's 12 Possible Endings for AI                 | 12 Ways AI Could Take Your Money                    |

Thumbnail text = 2–4 words max, the scariest part of the title ("YOUR MONEY IN 2050", "AI ATE YOUR SAVINGS").

## 3. Script rules

1. **Cold open (first 15 s):** say the title as the first line, then "Odds are, you'll live to see it."
   then a 3-beat twist ("Superintelligence came. It worked perfectly. Just not for you.").
2. **Personal object callback:** one object from today that a grandchild finds strange (ep01: a wallet).
   Open with it, close with it.
3. **Hour-by-hour chapters** ("MONDAY · 9:00 AM / PART 3 · …"). Each chapter = one money topic.
4. **"Back in the twenties…" cards:** 1–2 per chapter, real and sourced, written into `SOURCES` in the
   upload kit. Never invent a quote. Paraphrase and say who/when.
5. **Short sentences.** One idea per line. Lines are the subtitles. 135–150 lines ≈ 8 minutes.
6. **Mid-roll subscribe** around 5:00 and again at the end ("This channel exists so that…").
7. **Ending:** "But here's the thing. It isn't 2050. It's now." Then what still decides it (learn / own / vote),
   then the object callback as the last image.
8. Pronunciation: in `script.py` write `(display, tts)` pairs for years and numbers
   (`("in 2050", "in twenty fifty")`, `("AI", "A.I.")` only where the TTS stumbles). `|p=0.8` sets a pause.

## 4. Visual style (all drawn in code, so it's ours and copyright-free)

- Flat storybook illustration, soft gradients, film grain, vignette, slow push-in on every shot.
- **Sets:** perspective street with houses (`town.street`), wide town with the data centre on the hill
  (`town.wide_town`), living room (`town.room`), two towns across a river (`town.river`), navy data board
  (`gfx.navy_board`).
- **Characters:** *You* (2050, grey hair, rust coat, cane) and *your grandson* (teal jacket, orange beanie).
  Crowd people are muted colours.
- **Colour = meaning:** cold blue windows/screens = the machines; **red** = danger/loss; **gold** = money and
  owners; cream paper cards = facts from the twenties.
- **Chrome:** HUD top-left (day/time + part), white subtitles bottom centre, cards slide up, stamps
  ("OUTBID", "PERMANENT") slam in with a thud.
- Fonts: Anton (thumbnails/numbers), Playfair Display (headlines/quotes), Inter (UI/subtitles). OFL licensed,
  in `engine/fonts/`.

## 5. Sound

- Voice: **Kokoro TTS** (open source, Apache-2.0, offline), voice `am_michael`, speed 0.96.
- Music and SFX are synthesized in code (`engine/synth.py`): no samples, no copyright claims.
  Score follows emotion (dread → pulse → heavy drone → music box → digital → dusk → silence → hope).
- Music sits ~15–18 dB under the voice and ducks while he speaks; master to −14 LUFS.

## 6. How to make the next video (step by step)

```bash
# 0) one-time setup in a fresh machine
pip install skia-python scipy numpy soundfile kokoro-onnx faster-whisper
apt-get install -y libegl1 libgl1          # skia needs these
mkdir -p ai-channel/engine/models && cd ai-channel/engine/models
curl -LO https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/kokoro-v1.0.onnx
curl -LO https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/voices-v1.0.bin
cd ../..

# 1) copy the last episode as a template
cp -r ep01_money_2050_ai_wrong ep02_<slug> && rm -rf ep02_<slug>/build ep02_<slug>/*.mp4

# 2) write ep02_<slug>/script.py (scenes + lines), then make the voice + timeline
python engine/tts.py ep02_<slug>

# 3) write ep02_<slug>/scenes.py (one function per scene id; reuse sets/props from engine/)
python engine/render.py ep02_<slug> --contact 6 --out /tmp/contact.png   # check the whole video fast
python engine/render.py ep02_<slug> --still 42.0                           # check one frame

# 4) render, score, mix
python engine/render.py ep02_<slug> --jobs 4                # -> build/video_silent.mp4
python ep02_<slug>/sound.py                                 # -> build/mix_raw.wav
ffmpeg -i ep02_<slug>/build/mix_raw.wav -af loudnorm=I=-14:TP=-1.5:LRA=11 -ar 48000 ep02_<slug>/build/mix.wav
ffmpeg -i ep02_<slug>/build/video_silent.mp4 -i ep02_<slug>/build/mix.wav -map 0:v -map 1:a \
       -c:v copy -c:a aac -b:a 192k -movflags +faststart ep02_<slug>/<title>.mp4

# 5) captions, thumbnail, upload kit
python engine/captions.py ep02_<slug>
python ep02_<slug>/thumbnail.py
# write ep02_<slug>/YOUTUBE_UPLOAD.md (titles, description with chapters + sources, tags)
```

Keep the committed .mp4 under 100 MB (GitHub limit): re-encode with `-crf 24` if needed.

## 7. Folder map

```
ai-channel/
  CHANNEL_GUIDE.md          ← this file
  engine/                   ← shared code for every episode
    gfx.py                  drawing kit (shapes, text, people, cards, icons, HUD, subtitles, grain)
    town.py                 reusable sets (street, wide town + data centre, room, river)
    render.py               frame renderer (camera, transitions, HUD, subtitles), parallel encode
    tts.py                  Kokoro narration + timeline.json
    synth.py                synth instruments, SFX, music helpers
    captions.py             .srt from the timeline
    fonts/                  Anton, Playfair Display, Inter (OFL)
    models/                 Kokoro model files (git-ignored, download once)
  ep01_money_2050_ai_wrong/ ← Episode 01 (finished)
    script.py  scenes.py  sound.py  thumbnail.py
    your_money_in_2050_if_we_get_ai_wrong.mp4
    thumbnail_*.png  captions_en.srt  YOUTUBE_UPLOAD.md
```

## 8. Next episode ideas (ready to script)

1. **AI Is Taking Your Money in This Order**: rank 10 money things AI eats first (fees, wages, rent, insurance…).
2. **Your Bank Account in 2037 With Superintelligence**: a day of AI banking: agents that spend, loans in 0.3 s, the overdraft that negotiates back.
3. **The First Generation That Will Never Retire**: pensions, longevity and AI; ends with what still decides it.
4. **Why Your Savings Will Be Worthless by 2040**: cash vs owning, inflation of scarce things (land, power, compute).
5. **12 Ways AI Could Take Your Money**: an MIT-style list format, each with a "back in the twenties" card.
