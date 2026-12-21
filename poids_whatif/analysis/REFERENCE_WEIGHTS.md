# REFERENCE_WEIGHTS — look / camera / animation measurements (numeric only)

Reference: `weights.mp4` ("What If You Wore 1,000-Pound Weights for 10 Years", 640x360, 30 fps, 891.8 s).
Ours: `french_whatif/output/preview_v3_20s.mp4` (1080p, 25 fps, 20.2 s, only 9 shots, so treat our numbers as indicative).
Both measured with the same pipeline (all frames at 160x90, Farneback flow, robust similarity camera fit).
Speeds are fps-independent: pan in % of frame width/s, tilt in % of height/s, zoom in % scale/s.
Data: `analysis/ref_shots.json` (563 ref shots + `ours_preview_v3` block). Scripts: `scratchpad/poids/work/analyst/measure.py`, `ink.py`, `inkw2.py`.

## 1. Side by side (reference vs ours)

| Metric | Reference | Ours v3 | Gap |
|---|---|---|---|
| Cuts / min | **37.8** (27–47 per minute) | 23.7 | cut more |
| Shot length mean / median | **1.58 / 1.17 s** | 2.23 / 2.40 s | shorter |
| Shots < 1 s | **41 %** (12 % < 0.5 s) | 11 % | add quick inserts/reactions |
| Shot length p10 / p90 / max | 0.47 / 3.19 / 9.1 s | 0.98 / 3.33 / 3.4 s | add a few 5–9 s holds |
| Static-camera screen time | **19 %** | 70 % | far too static |
| Push-in time / shots | **56 % / 61 %** | 22 % / 22 % | push more |
| Push-in speed (median, p25–p75) | **4.8 %/s** (2.7–8.1) | 3.2 %/s (2.8–3.5) | faster, more varied |
| Pull-out time / median speed | 5.5 % / −7.4 %/s | 7.8 % / −14 %/s | slower pulls |
| Pan + tilt time (median speed) | **9.7 %** (5.9 %/s) | 0 % | add pans/tilts |
| Whip shots / min | **1.2** (3.2 % of shots) | 0 | add whips |
| Shake shots / min | **2.2** (5.7 % of shots) | 0 | add shakes |
| Impact jolts in shot / min (strong >25 %w/s) | **10.1 (6.5)**, median amp 30 %w/s | 0 | add hit shakes |
| Handheld-jitter shots (screen time) | 9.8 % | 0 % | add subtle handheld |
| Camera jitter, median per shot | 0.83 %w/s | 0.09 %w/s | ~9x calmer than ref |
| Mean abs zoom / pan / tilt rate | 4.6 / 1.7 / 1.8 %/s | 2.5 / 0.17 / 0.21 %/s | |
| In-frame motion energy mean / median | 6.3 / 2.2 %w/s | 5.6 / 1.7 %w/s | close |
| Motion energy p90 / peak (p99 of p90) | 14.7 / 158 %w/s | 17.0 / 100 %w/s | ref peaks harder |
| Shot motion energy p25/50/75/90 | 1.8 / 4.0 / 8.7 / 17.8 | 1.5 / 4.8 / 6.3 / 9.3 | ref has more big-action shots |
| Moving pixels (independent >1 px/f) | 7.4 % | 7.6 % | OK |
| Motion jerk (mean abs change / mean, lower = smoother) | 0.26 | 0.16 | ours is smoother (fine) |
| Held / duplicate in-shot frames | 10.9 % (runs ~2 f) | 20.4 % (runs ~5 f) | too many dead holds |
| Animating on twos | none | none | OK |
| Freeze moments / min (time) | 2.0 (4.0 %), median 0.83 s | 3.0 (2.6 %), 0.52 s | OK |
| Flash-frame cuts | 7 in 15 min (+8 two-black-frame stingers) | 1 in 20 s | flash cuts are rare in ref |
| Mean luma Y (0–255) | **116** (per shot p25–p75 99–138) | 98 (89–109) | ours ~16 % darker |
| Mean saturation HSV-S (0–255) | **84** (63–102) | 125 (99–138) | ours ~50 % too saturated |
| Centre / edge luma ratio | **1.10** (p25–p75 0.95–1.29) | 1.26 (1.08–1.61) | ours vignettes more |
| Frames with edge darker than centre | 65 % | 81 % | |
| Dark px Y<50 / near-black L*<10 | **13.5 % / 4.1 %** | 31 % / 10.7 % | ours crushes blacks |
| Bright px Y>200 | 9.3 % | 5.1 % | ref has more light areas |
| Contrast (L* std / p5–p95) | 17.7 / 57 | 21.7 / 67 | ours harsher |
| Shadow hue, Lab a*/b* of L* 15–45 px | **+9.1 / −5.5 (violet)** | +10.8 / +6.8 (warm brown) | shadows must go violet |
| Highlight hue, Lab a*/b* of L*>75 px | **+4.0 / +7.3 (warm cream)** | −0.9 / +1.6 (neutral) | warm the light |
| Outline width (≈2·area/perimeter) | **3.4 px @360p = 0.95 % of H (~10 px @1080p)** | 4.6 px = 1.29 % H (~14 px) | ~25 % too thick |
| Outline colour (Lab) | **L 18, a +9.5, b −5.3 (dark plum)** | L 13, a +9.7, b +1.1 (near-black) | lift and tint the ink |
| Ink coverage (dark-line px) | 3.4 % | 4.5 % | |
| Edge density (Canny at 160x90) | 0.140 | 0.088 | ref sets have more detail |

## 2. Reference cut pacing
- 562 cuts: 535 hard (95 %), 12 fast 2-frame transitions, 8 "dark stinger" transitions (2 near-black frames, then a bright frame, then the new shot:
  23.1, 100.0, 183.7, 394.0, 480.6, 682.7, 740.5, 773.7 s, about once every 1.5–2 min, which reads as a section transition), and 7 white flash-frame cuts (6.5, 350.6, 825.3, 842.9–844.9 s).
- Shot-length histogram: <0.5 s 68 | 0.5–1 s 161 | 1–2 s 185 | 2–3 s 81 | 3–5 s 54 | ≥5 s 14.
- Rhythm: 43 % of consecutive shots differ in length by more than 2x (short-short-long pattern, not metronomic). 43 % of consecutive shots keep the same camera class.
- Montage bursts (≥4 shots each <0.7 s): 8 in 15 min. The biggest is 17 shots in 6.1 s at 607.6 s; others at 19.5, 99.3, 204.7, 388.7, 395.7, 687.1, 842.9 s.
- Cuts/min by minute: 38 46 33 36 34 39 47 29 27 33 46 47 34 41 37.
- Longest holds (5–9 s) are static or slow push/pull shots at 125, 274, 433, 532, 854, 885 s, used for "breathing" moments.

## 3. Reference camera language
- Screen-time mix: push-in 56.3 %, static 19.4 %, whip 5.6 %, pull-out 5.5 %, shake 3.5 %, pan-L 3.3 %, tilt-up 3.2 %, pan-R 1.7 %, tilt-down 1.5 %.
- The default shot is a slow push-in at 2.7–8 %/s with a varying rate (rate coefficient of variation 0.52, so eased rather than linear).
  Over a 1.2 s shot that is a 3–10 % scale change. 81 % of screen time has a moving camera.
- Pans and tilts are moderate (median 5.9 %/s). Whips peak above 94 % of frame width per second for 2 or more frames.
- Shake: 31 whole shots, plus about 150 short in-shot jolts (2–5 frames, median 30 %w/s, p90 62 %w/s) on impacts and stomps.
  The 360p compression inflates these counts slightly, but impacts clearly get a camera kick.

## 4. Reference look per minute (Y = Rec.709 luma 0–255, S = HSV saturation)
| min | cuts | Y | S | centre/edge | top-3 palette (share) |
|---|---|---|---|---|---|
| 0 | 38 | 131 | 85 | 1.03 | #7f6f4f .31 #a7a2a5 .23 #3c3d50 .21 |
| 1 | 46 | 123 | 68 | 1.02 | #6d635b .30 #423948 .24 #ababb0 .19 |
| 2 | 33 | 120 | 82 | 1.22 | #9e7b73 .29 #745553 .22 #4c3137 .22 |
| 3 | 36 | 98 | 80 | 1.15 | #5a4350 .32 #81616e .32 #b1897e .18 |
| 4 | 34 | 73 | 118 | 1.22 | #3d364f .31 #161726 .30 #72595f .22 |
| 5 | 39 | 89 | 112 | 1.13 | #644345 .29 #332031 .27 #a96549 .17 |
| 6 | 47 | 118 | 45 | 1.06 | #56555b .29 #82787f .23 #26263b .18 |
| 7 | 29 | 109 | 90 | 1.22 | #1c213a .26 #494f6a .26 #b8aeaf .18 |
| 8 | 27 | 125 | 67 | 1.07 | #5f5661 .27 #857e7f .24 #c9a98f .17 |
| 9 | 33 | 114 | 92 | 1.04 | #353448 .34 #736764 .26 #ba988c .21 |
| 10 | 46 | 123 | 93 | 1.05 | #444251 .32 #898390 .24 #cac3c0 .18 |
| 11 | 47 | 140 | 91 | 1.11 | #757a50 .30 #dad1cb .21 #5291ca .17 |
| 12 | 34 | 127 | 84 | 1.21 | #6c725b .31 #34292e .21 #9fa1ac .17 |
| 13 | 41 | 130 | 102 | 1.05 | #769648 .30 #52434b .24 #8c8693 .18 |
| 14 | 37 | 127 | 49 | 1.08 | #e2dbcc .27 #7b7684 .24 #504354 .19 |

- Whole-video palette: #4e4352 23 % (plum-grey), #7b6f5e 23 % (warm taupe), #d2cbca 16 % (cream-grey), #211e2e 13 % (deep violet-navy), #bc977f 13 % (skin/peach), #6a88b0 12 % (dusty blue).
- Ours: #122027 28 % (teal-black), #566366 19 %, #9c9080 17 %, #673321 16 % (brown), #a37231 14 %, #cccdce 7 %.
- The reference "dark background" comes from muted plum/violet-grey shadow tones in a still mid-key frame (Y ≈ 116),
  plus local spotlighting (a third of screen time has centre/edge > 1.2). It does not come from black crush or heavy saturation.

## 5. Ten measurable targets for our renderer (measure with `measure.py DIR FPS OUT.json`)
1. **Cut rate 32–42 cuts/min**, median shot 1.1–1.4 s, mean 1.4–1.8 s, 35–45 % of shots under 1 s, about 2 % of shots at 5 s or longer as breathing holds.
2. **Static camera ≤ 25 % of screen time.** Default to a push-in on ≥ 50 % of screen time at 3–8 %/s, with randomised rate and ease-in/out (rate variation 0.4–0.6).
3. **Pan + tilt 8–12 % of screen time** at 4–8 %/s, and pull-outs about 5 % at 5–8 %/s. Our current −14 %/s pulls are too fast.
4. **Whip pans about 1/min** (≥ 2 frames over 94 % of frame width per second) and **shake shots about 2/min**.
5. **Impact camera jolts 6–10/min** on hits, stomps and drops: 2–5 frames, amplitude 25–60 % of width per second (about 0.8–2 % of width per frame), decaying.
6. **Subtle handheld on about 10 % of shots**: high-pass jitter 4.7–6.5 %w/s, no visible shake. The other shots stay smooth.
7. **Character motion**: median shot energy 3.5–4.5 %w/s, p90 shot ≥ 15 %w/s (big-action shots), dead holds (diff < 0.25) ≤ 12 % of in-shot frames,
   with no runs longer than 3 frames except intended freezes (about 2/min, 0.5–1 s, ≤ 4 % of time). Keep the motion smooth (jerk ≤ 0.3).
8. **Exposure and saturation**: mean Y 110–125 (now 98), HSV-S mean 80–100 (now 125), dark px Y<50 ≤ 18 % (now 31 %), near-black L*<10 ≤ 5 % (now 10.7 %),
   L* std 16–19.
9. **Focus on the character without crushing**: centre/edge luma 1.12–1.25 averaged, ≥ 30 % of screen time > 1.2, ≤ 35 % < 1.0. Darken with violet-grey
   (bg shadow ≈ #3d364f / #211e2e), not black. Shadow tones (L* 15–45) should have b* between −3 and −7 and a* between +6 and +11.
   Lit tones (L*>75) should be warm cream: a* +2 to +5, b* +5 to +9.
10. **Outline**: width 0.85–1.05 % of frame height (9–11 px at 1080p, down from about 14), colour dark plum L* 16–22, a* about +9, b* about −5 (≈ #2b1f2e),
    not pure black. Ink coverage 3–4 % of pixels. Raise set detail (Canny density at 160x90 ≥ 0.12, now 0.088) with props and texture in the
    mid-ground, and keep it lower contrast than the characters.

Caveats: the reference is a 360p encode, so jitter, jerk and jolt counts run slightly high, and duplicate frames run slightly low.
Ours is a 20 s sample. Re-measure on a longer render before tuning hard.
