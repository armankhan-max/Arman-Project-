---
name: senior-news
description: Make a full 25-30 minute "Senior News" YouTube video for US retirees (taxes, Social Security, Medicare, IRS rule changes) in the hand-drawn whiteboard style, plus a matching thumbnail and title. Use when the user types /senior-news or asks for the next senior-finance video.
---

# /senior-news: video pipeline

The user's channel makes long (25-30 min) explainer videos for American seniors about new money rules
(IRS, Social Security, Medicare, RMDs, 401k/IRA). The user does not want chat text: reply in 5-10 words,
work silently, deliver the finished files. They write in Hindi/Hinglish.

## Style (keep it consistent every video)

- **Look:** white paper board, black marker outlines, watercolor-marker fills in blue / red / green / yellow,
  hand-lettered caps (Kalam Bold). Same look as the user's reference clip.
- **Hand + pen:** on most boards a real hand with a marker draws everything stroke by stroke
  (`pen=True`). Some boards build themselves with no hand (`pen=False`: wipe or pop). Stock-photo
  panels slide in on the white background with a soft shadow, with a yellow-highlighted caption.
- **Motion:** each new board slides in like a moving whiteboard; boards that continue the previous one
  (tables growing row by row, stacked blocks, checklists) keep what is already drawn. Slow push-in zoom.
- **Overlays:** chapter pill top-left ("CHANGE #3 | ..."), red SENIOR NEWS badge bottom-right.
- **Voice:** Kokoro-82M blend 0.65 am_michael + 0.35 am_fenrir, speed 0.94: a calm, distinct
  news-anchor voice. Soft music bed ducked under the voice, marker-scribble SFX, pops and whooshes. -14 LUFS.

## Script rules

1. **Hook first, built on the title's own words.** The first 2-3 lines repeat and explain the title's
   promise (for example "...can now deduct up to $24,700..."), then give the catch, then list what is
   covered, then promise the checklist at the end.
2. ~3,500-4,000 words over ~130 beats, 1-3 sentences each. Numbered "Change #1..#9" sections, worked
   examples with real numbers, a scam warning, a checklist, the key dates, a recap, and a
   "general info, not tax advice" line.
3. **Facts must be real and current.** Search the official releases (IRS Rev. Proc., SSA COLA fact
   sheet, CMS Part B notice, IRS retirement limits notice) before writing. Never invent deadlines,
   "new laws" or urgent orders. Say "roughly" when a figure isn't confirmed.
4. Write numbers in words in the narration (TTS reads them better); the board shows the digits.

## Thumbnail rules (same layout every time, matches the channel's reference thumbnails)

1920x1080 (+1280x720), thin red frame. Top-left: round red SENIOR NEWS avatar + "Senior News" + @SeniorNewsUSA
with a red check badge (this replaces the old "IRS 2027 UPDATE" badge). Below it 4 heavy Anton caps bars:
yellow bar (black text) / black bar (white text) / black bar / yellow bar. Right: a senior face
(AI-generated, not a real person) fading into a white-to-blue gradient. Bottom: white pills with a document / check /
calendar icon and true facts (e.g. "Rev. Proc. 2026-35", "Official 2027 numbers", "Updated Dec 2026").
Run: `python thumbnail.py "NEW $24,700|TAX DEDUCTION|FOR SENIORS 65+|IRS 2027 RULES!" thumb_senior`
**Never use real officials' names, faces, handles or invented tweets/quotes, and no invented Signed/Shares/Views
numbers.** The competitor thumbnails do this, but it impersonates real people and YouTube removes it.

## Title formula

`[AGENCY] Just Released the 2027 [Topic] for Seniors: [Concrete benefit with a real number]`
For example: "IRS Just Released the 2027 Tax Rules: Seniors 65+ Can Now Deduct $24,700".

## How to build (code lives in `senior_news/`)

```bash
cd senior_news
# 1. write beats.py: BEATS = [dict(vo=..., v=(template, kwargs), pen=True/False), ...]
python tts.py --out build/voice            # narration per beat
python render.py plan                      # timing + SFX events -> build/plan.json
python render.py seg 0 33 build/s0.mp4 &   # render in 4 parallel parts
python render.py seg 33 66 build/s1.mp4 &
python render.py seg 66 99 build/s2.mp4 &
python render.py seg 99 130 build/s3.mp4 & wait
python mix.py                              # -> build/mix.wav
python thumbnail.py                        # -> thumbnail_1280x720.png
# concat parts + mux audio (see build.sh)
```

Templates available (templates.py): hero, title, bignum, compare, split, stack, equation, table, calc,
range, bar, stairs, pie, timeline, calendar, checklist, rules, numlist, icons, warning, doc, book,
photo, flow, arrowto, lookback, ceiling, rates, gifts, never, end.
Stock photos: generated locally with SDXL-Turbo (`assets/photos/*.png`), the hand is `assets/hand.png`
(pen tip at 100.75, 127.1).

Deliver: the MP4, the thumbnail, and an UPLOAD.md with the title, description (with chapters) and tags.
