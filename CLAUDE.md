# Project notes

## OBSIDIAN FILES (YouTube channel kit): `obsidian_files/`
When the user names the channel "OBSIDIAN FILES" and gives a topic (or asks for the next video / thumbnails):
0. Run `bash obsidian_files/setup.sh` once if models are missing (`obsidian_files/pipeline/models/model.onnx`).
1. Read `obsidian_files/README.md` (runbook), `obsidian_files/CHANNEL.md`, `obsidian_files/docs/STYLE_GUIDE.md`.
2. Follow the pipeline in README.md exactly. Same voice (Kokoro am_michael @1.12), same look, same structure.
3. Pick the title yourself: research the topic, then write a title with the channel formula
   *[Actor] [did/said X]. [Twist / what happens next].* Also make the description, chapters, tags, 3 thumbnails.
4. Thumbnails: `pipeline/thumbs_v2.py` style (real imagery, 2 lines of huge caps, white line + white-on-red box, red arrow, red ellipse).
5. Keep chat text to a minimum. Deliver the finished files, not explanations.

### Standing rules from the owner (always apply)
- **Wherever a product, object or device is shown in an animation or 3D scene, use the REAL product** (the actual model/real
  look: real iodine tablet packs, real krytron tube, real IAEA-style seals, real centrifuge cascade, real drums, etc.), never a
  generic stand-in box or cylinder. Research the real object first; model its true proportions, labels and materials.
- **Animations must be much better than episode 01**: smoother camera moves, real lighting, proper materials and detail,
  motion on every shot (no static holds), animated 3D reveals, clean transitions. Raise the quality bar each episode.
- Do not start any video until the user gives a topic.
