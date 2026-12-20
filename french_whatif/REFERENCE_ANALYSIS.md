# Reference analysis (private working notes)

Sources: "Et si tu devais PAYER pour RESPIRER" (13:28), "Et si tu pouvais comprendre toutes les langues – TOI" (15:17),
"Claude Made This Viral 3D Cartoon Animation" (8:42, making-of / pipeline).

## Format (French "Et si tu…" channel)
- Title = first spoken line at 0:00 ("Et si tu…?"). Then cold open IN THE MIDDLE of the action (3–20 s), then
  "Revenons à ce matin, 7h30" style rewind.
- 2nd person, present tense ("tu"), narrator ≈ 225 words/min, almost no pauses (≈15 gaps > 0.6 s in 13 min).
- Character lines voiced by separate voices (narrator + mom + best friend + crush/sibling + side characters).
- Structure: one rule/power → many 20–60 s vignettes, each ends on a punchline/twist → setups & callbacks
  (pink candle, green cross, banana with your name, Nikita's aim) → escalation (viral video, TV show 1 M€) →
  emotional low (hero hits zero / understands too much) → rescue by the people set up earlier →
  final twist (mom has the same power) + callback punchline as the very last line.
- Recurring cast: TOI (hero), little brother/best friend, mom, crush, rich/weird side character, teachers.
- Comedy: deadpan visual gags, literal consequences of the rule, kids/teachers reacting, mime/no-words gags.

## Edit pacing
- Hard cut every ~2 s (pay: mean 2.2 s / median 2.0 s; langues: mean 1.86 s / median 1.68 s; 25–40 cuts per minute).
- Camera almost never static: slow push-in 45–67 % of the time (~0.2 %/frame ≈ 5 %/s), gentle pans 56–68 %,
  small jitter ~5 %. Static only ~20–28 %.
- Shot mix: wide establishing → medium two-shot → face close-up (deadpan reaction) → insert (hand/wristband/phone/
  object) → POV (own hands, phone screen) → overhead/top-down for "plans" → over-shoulder.
- UI overlays inside the world: counters floating above heads (navy pill #161c55, white bold numbers, red when low),
  phone chat UI (blue bubbles), speech bubble with flag + original language small + French translation bold,
  notebook/handwritten lists, game HUD, TV show graphics.
- Music bed very low (~20 dB under voice), SFX on actions ("Clic!", "Bip!", "Crac", whoosh on cuts).

## Look (French channel)
- 3D toon world, detailed realistic sets (track, kitchen, bus, classroom, toilets, supermarket, gold mansion, rain
  street, stairwell, plane, stadium, TV studio), warm GI-like lighting, soft shadows, slight depth of field.
- "Funny face in a world that isn't funny": hero = big white sphere head, no hair, thick dark-plum ink outline
  (~#27182b), flat drawn face: thick rounded brows (one often raised), half-lidded eyes with violet iris + highlight,
  tiny mouth / open D-mouth, pink blush, sweat drop. Default expression smug/deadpan.
- Body: short torso, puffy clothes with outline, 4-finger white cartoon gloves. Hero = royal-blue hoodie #0445cc
  with cyan drawstrings, dark jeans. Others = same sphere head + hair mesh (bowl cut, bun, ribbons, spikes,
  long hair) + glasses/hats + distinct outfit color.
- Palette: warm browns/beiges sets, skin #f8f1ee, navy ink, saturated accent per character.

## Look (making-of video) — technique to reuse
- Everything code (Three.js style): ball head + capsules, skeleton with real elbows/knees/finger joints, cloth that
  swings. Toon shading = 2 flat tones (light/shadow) + dark ink outline (inverted-hull). Same recipe on every mesh.
- Camera: dynamic action camera (low angles, orbit, dolly, whip moves, shake on impact), speed ramps,
  color/BW flashes, particles (debris, sparks, fire, lightning), title cards with handwritten font, timelines/
  diagrams drawn on white.
- Rules learned: hands have knuckles, fights stay on one camera axis, character never off-model (one recipe).

## Pipeline feasibility (checked)
- Headless Chromium WebGL2 works (SwiftShader). three@0.187 on npm. Render frame-by-frame deterministic clock →
  PNG/raw → ffmpeg. 1080p30.
- Voices: 4+ distinct French voices needed (narrator + mom + friend + kid/crush). Options: XTTS-v2 / Piper FR voices
  via Hugging Face, or ElevenLabs if a key is provided. Word timestamps via faster-whisper for cut/lip-sync timing.
