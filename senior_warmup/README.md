# Golden Groove – Immersive Senior Cardio Warm-Up (8 min, 1080p30)

First-person rhythm-workout video for seniors and beginners: punch the cards, step on the
tiles, reach through the rings, and lean or squat away from walls while a guide figure
shows every move.

| Section | Content |
|---|---|
| Sneak peek | 9 s of level 3 gameplay |
| Intro | Title, how-to-play, safety tips |
| Level 1 – Gentle Start | march, arm raises, heel digs, gentle punches |
| Level 2 – Heart Pump | side step & clap, front punches, side leans, step & punch, knee lifts |
| Level 3 – Power Cardio | mini squats, overhead punches, mixed combos |
| Cool Down | slow march, deep breathing, side stretches |

## How it is made
* `timeline.py`: 110 BPM beat grid, sections, move schedule and every gameplay event.
* `character.py`: procedural guide motion. Targets go through damped springs (separate
  stiffness and damping for hips, torso, head, hands and feet) for follow-through and weight
  shift, then through two-bone IK so the feet stay planted.
* `scene.py`: skia renderer with a perspective-correct 3D corridor, plane homographies,
  hit-particle physics (drag and gravity), bloom, HUD and title cards.
* `audio.py`: original synthesized soundtrack (kick, clap, hats, bass, pads, plucks and a lead)
  plus SFX tuned to the current chord. No samples are used, so the audio is copyright-free.
* `render.py`: renders in parallel, encodes with x264 and muxes the audio.

```
python3 render.py OUT_DIR 4
```
Fonts: Montserrat and Russo One (SIL Open Font License).
