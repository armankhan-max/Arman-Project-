# TEAM BRIEF — "Et si tu portais des poids de 450 kilos pendant 10 ans ?" (French "Et si tu…" channel)

New ~14–15 min fully animated French YouTube video, made in **Three.js** (headless Chromium + SwiftShader),
same engine as `/home/user/Arman-Project-/french_whatif` (copied to `/home/user/Arman-Project-/poids_whatif`).
Reference video (English original, 14:52, 640x360 30fps): `/tmp/claude-0/s/101591319666/scratchpad/poids/ref/weights.mp4`
("What If You Wore 1,000-Pound Weights for 10 Years"). We make an ORIGINAL French version: same premise and
pacing quality, our own jokes, our own characters (no copied designs).

## HARD RULES (every team member)
1. **NEVER open image files with the Read tool, never send images/frames anywhere.** All visual QC is numeric
   (pixel statistics with numpy/PIL, raycasts, positions, overlap tests, luminance/saturation, optical flow...).
2. Do NOT touch `/home/user/Arman-Project-/french_whatif/` (a render of the previous video is running from it).
3. Do NOT git commit / push. The lead does that.
4. Only edit the files your task owns (listed in your task). Read anything.
5. CPU is shared (4 cores). Keep test renders small (single stills/sheets, 1 browser at a time).
6. Final report back to the lead: short (≤ 25 lines): what you built, file paths, API, QC numbers, known gaps.

## Look (keep exactly this style)
- Flat cartoon characters, **soft purple/lavender shadow step**, **dark outline (medium-thick, not too thick)**,
  **warm cream edge light (rim)** on the sun side. This is already in `web/lib/toon.js` (`CHAR_U`, `charShader`,
  `inkFor`, `outlineMat`) — reuse it, do not replace it.
- Background darker / shadowy, **focus always on the characters**: engine already has set grade (`web/main.js` GRADE),
  spotlight falloff (`Director.spot`), vignette. Sets must read as warm, detailed, slightly dark; characters pop.
- 3D cartoon "TOI style": sphere white head with drawn face (`web/lib/face.js`), soft bending limbs (`SoftLimb`),
  4-finger glove hands (palm faces the body at rest), IK walk with planted feet.
- Cast (original designs, `web/lib/cast.js`): toi (teal zip track jacket #13a383 + mustard accents, swoop hair),
  maman (plum tailleur), lila (coral dress, little sister), sami (violet hoodie, best friend), prof, garnier,
  sandrine, mamie, hugo, kevin, petit, chef, vieille, ines + extras. New roles may be added (coach, doctor, ...).

## Engine facts
- `web/shots.js`: `sh(lineIndex, fracInLine, {id, set, cast:{name:{p:[x,z], r:deg, pose, expr, at, to, walkSpan, ...}},
  cam:{...} | on(name, d, yaw, {...}), ui:[...], dyn, props, light, tint, ...})`. A shot starts at script line
  `lineIndex` (+ fraction of its duration). Read existing `web/shots.js` + `web/lib/director.js` to learn it.
- Script format (`script_fr.txt`): `SPEAKER|text`, `## SECTION`, `+` prefix = overlap. Speakers: N narrateur,
  M maman, T toi, L Lila, S Sami, P prof, B Garnier, D Sandrine, O Mamie, K Kevin, I Inès (voice refs exist for
  B D I K L M N O P S T in `/tmp/claude-0/s/101591319666/scratchpad/refs/`).
- Audio: `tools/cbgen.py` (Chatterbox multilingual TTS, venv `/tmp/claude-0/s/101591319666/scratchpad/cb`),
  `tools/build_audio.py` → `scratchpad/poids/build/timeline.json`, `tools/mix.py` (SFX/music), `tools/render_all.sh N`.
- Render: `node render.mjs --build=/tmp/claude-0/s/101591319666/scratchpad/poids/build --still=T --out=...png`,
  `--sheet=DIR --ids=a,b --at=0.55`, `--from=F --to=F --out=x.mp4`. Page exposes `window.ENGINE`, `window.DIRECTOR`,
  `window.CHECK(names)` (numeric pose/walk/hand QC), `window.SHOT_LIST`.
- Numeric QC helpers to copy from: `/tmp/claude-0/s/101591319666/scratchpad/check.mjs`, `camprobe.mjs`, `matprobe2.mjs`.

## Skill / style references from the user (read them — text only)
`/home/user/Arman-Project-/poids_whatif/analysis/skill_refs/` — STYLE_SPEC.md, toonlib.py, gait.py, hero/people/
rival/props2/sets2/stadium/sky/lighting NOTES, shots2-s01/s07/s08.py (how shots are directed), audio sfx/music scripts.
Previous reference analysis (pacing rules): `/home/user/Arman-Project-/french_whatif/REFERENCE_ANALYSIS.md`.

## Pacing targets (channel)
Hard cut every ~2 s (25–40 cuts/min), camera almost never static (slow push-ins, pans, small handheld), shot mix:
wide → two-shot → face close-up reaction → insert → POV → overhead → over-shoulder; UI overlays in the world
(counters, labels, phone UI, timeline year cards), SFX on actions, music bed low.
