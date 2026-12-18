# Math Story Reels: Integral and Matrix

These two reels copy the style of the reference reel about d/dx and e^x. The background is near-black with a faint dot grid and drifting dust. White Computer-Modern math sits in thin glowing circles that draw themselves with a leading dot. The scenes also use soft glows, dashed connectors, spaced-caps captions and particle dissolves. A storytelling voiceover runs throughout, and each reel ends on a life lesson.

| File | Story | Voice |
|---|---|---|
| `output/integral_reel_Hindi.mp4` | The Integral and the **+C** | Hindi, realistic male narrator (Chatterbox) |
| `output/integral_reel_English.mp4` | same | English, realistic male narrator (Chatterbox) |
| `output/matrix_reel_Hindi.mp4` | The Matrix and the **Eigenvector** | Hindi |
| `output/matrix_reel_English.mp4` | same | English |

All four are 1920×1080 at 30 fps (the same 16:9 framing as the reference), with H.264 video and AAC audio normalized to -14 LUFS.

## Reference breakdown (frame by frame)
- 0–20 s: the `d/dx` operator touches functions and breaks them down: `x³ → 3x² → 6x → 6 → 0`, and constants vanish.
- 20–43 s: `e^x` arrives and d/dx attacks it again and again. It doesn't change, because its derivative is itself.
- 43–65 s: d/dx gets tired and calls `ln`, the INVERSE of e^x.
- 65–84 s: `ln(e^x) = x`. The function that no derivative could beat loses to its own inverse. Lesson: not every story ends well.
- End: credits card.

## Integral story
∫dx is the operator that **builds back** what d/dx broke: `0→C`, `2→2x`, `2x→x²`, `3x²→x³`. Every time, it leaves behind a **+C**, because it can never know what was lost. Then `1/x` arrives. The power rule gives `x⁰/0`, and for the first time the integral breaks. It remembers **ln**, the same one that beat e^x (a callback to the reference). Since `d/dx(ln x) = 1/x`, `∫ 1/x dx = ln|x| + C`.
Lesson: *you can rebuild yourself after every break, but never exactly as before. What you lost stays with you as your +C, and maybe that is what makes you whole.*

## Matrix story
`A = [[1,2],[2,1]]` turns, stretches and squashes every vector off its line. Then one vector is different: under A it only grows (λ = 3 → 9v → 27v). Another gets flipped (λ = −1), yet it never leaves its line. These are eigenvectors, and *eigen* is German for *own*: `Av = λv`.
Hidden lesson: *the world will apply itself to you every day. What matters is not what was applied to you, but whether you stayed on your own line. Everyone else just gets transformed. Eigenvectors grow.*

## Rebuild
```
python3 tts_real.py story_integral hi en  # realistic voiceover (Chatterbox Multilingual) + timeline
python3 tts_real.py story_matrix hi en
./run_all.sh                             # renders frames, music, SFX and mux into output/
python3 render.py story_matrix scene_matrix hi --preview 10,40   # still frames
```
- `story_*.py`: the script lines (Hindi and English), with per-line pace and pauses for emotion.
- `scene_*.py`: the animation, timed to the voice timeline of each language.
- `gfx.py`: the cairo and mathtext renderer. `audio.py`: the synthesized ambient score and SFX, plus the mix.
- Voice models (Kokoro-82M ONNX from Hugging Face) are not in the repo. Point `KOKORO_ASSETS` at a folder that holds `onnx/model.onnx` and `voices.npz`.
