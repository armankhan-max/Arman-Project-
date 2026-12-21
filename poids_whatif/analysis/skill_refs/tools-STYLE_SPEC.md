# STYLE SPEC — "Training Day" cartoon (Blender 5.2, EEVEE, headless)

Target look: the frames in `reference\*.png` (1920x~1000, from a 2D/2.5D "What If" style cartoon).
Match the **rendering style** (line, shading, color, light, texture, proportions language) as closely as possible.
**Do NOT copy the reference characters or shots.** Our characters are original designs (see "Cast").
Video only, no sound.

## Tools / environment
- Blender: `& "C:\Program Files\Blender Foundation\Blender 5.2\blender.exe" -b --factory-startup --python <script.py> -- <args>`
  Never open the Blender UI. PowerShell drops empty "" args to native exes: pass "-" instead.
- Machine: RTX 3050 **4 GB VRAM**, 16 GB RAM, other agents render at the same time.
  Preview renders: **960x540, 16 EEVEE samples max**, one still at a time. No animation renders unless asked.
- Shared toolkit: `lib\toonlib.py` (import with `sys.path.insert(0, <workdir>\lib)`; `import toonlib as T`).
  Its function names/signatures are FROZEN (toon, flat, outline_mat, ink_for, prim, limb, text, finish, lin,
  mix_rgba, math_node, noise, ramp3, pos_sep, reset_scene, preview_rig, preview_camera, render_still).
  Only the look-dev agent edits toonlib.py; everyone else may add their own helpers inside their own module.
- Python libs inside Blender: numpy is available (bundled). Image textures can be generated in numpy -> `bpy.data.images.new` + `pixels.foreach_set` + `pack()`.
- Blender 5 API notes: layered actions -> fcurves via `action.layers[0].strips[0].channelbag(anim_data.action_slot).fcurves`;
  compositor = `scene.compositing_node_group` (a CompositorNodeTree with NodeGroupOutput); Glare node "Type" is a menu input socket.

## World layout (shared coordinates, meters, Z up)
- Ground plane z = 0. Hero stands at origin, facing **-Y** (toward the default camera side).
- Main cameras sit on the -Y side looking +Y. The "field" extends to y ≈ +6; running track y ≈ +6..+9;
  stands start at y ≈ +10 and rise to the back (behind the hero, as in reference 05/06/09).
  The big brick building + mountains + trees sit on the **left/back** (x < 0, y 25..60), crowd stands **right/back**.
- Sun: direction TOWARD the sun = `T.SUN_DIR` = normalize(-0.45, 0.75, 0.50) (upper-left, behind subject => cream rim on
  the LEFT edge of characters, lavender shadow on the RIGHT, like ref 07). Sun disc/glow appears upper-left/top of frame.
- Scale: hero ≈ 1.75 m tall (big head). Rival ≈ 2.3 m.

## Palette (sRGB hex; convert with T.lin)
| use | hex |
|---|---|
| ink / outline (characters) | #1a1830 (colored per-fill via T.ink_for) |
| hero skin/head base | #dcd8ee  (white-lavender) |
| hero skin shadow (hard crescent) | #aca3d0 |
| rim light (cream/yellow) | #f4e3a8 |
| sky top / mid / horizon | #3d74d6 / #5d9be4 / #b9ddf6 |
| cloud lit / cloud shadow | #ffffff / #c3c8ea |
| grass dark / mid / light | #3f9a30 / #5cb83e / #8fd45e |
| grass mowing stripes | alternate ±6% value, ~4 m wide |
| field lines | #f3efe2 |
| track | #b8452f, lane lines #f1ece0 |
| stands seats / structure | #2d4fae / #e6e1d6 |
| brick building | #a8473a, trim #f2eee6, roof #5d6273 |
| trees | #4f9a3e lit, #2f6b39 shadow, trunk #6b4a35 |
| mountains | #6fae9a lit, #4d8a8a shadow, haze toward #b9ddf6 |
| strongman skin | #c98858 lit, #9a5d3c shadow |

## Shading rules (characters + props)
1. Flat cel fill, ONE hard shadow step (lavender-tinted multiply, never grey/black), threshold ~0.5.
2. Cream rim on the sun side (left), thin (2–6 px at 1080p), hard edged.
3. Optional small hard white highlight shape on round forms (hi=True), subtle.
4. Outlines: characters **thick 5–8 px at 1080p** in close-up, ~3 px in wides; dark navy tinted by the fill color.
   Inner detail lines (muscle hints, cloth folds, fingers) are thin, ~40–60% of outline width, slightly lighter.
5. View transform "Standard" (not AgX/Filmic). Colors must stay saturated, high-key, sunny.

## Background rules
- Backgrounds are **painterly 3D**: soft gradients, painted noise texture, thin or no outlines (≤1.5 px, colored, not black),
  lower contrast than characters, atmospheric haze toward the horizon color with distance.
- Crowd = dense tiny colorful dots/figures (ref 05, 09). Grass = fine painted texture + 3D blades in the foreground.
- Strong depth of field in close-ups (handled by camera), sun god-rays and bloom (handled by compositor).

## Cast (ORIGINAL designs — do not copy the reference characters)
- **Hero "Pip"**: big perfectly round head (diameter ≈ 0.6 m on a 1.75 m body; head center ≈ z 1.42), white-lavender skin, thick outline.
  Face: thick rounded black brows (expressive), tall oval black eyes with a white catchlight, small simple mouth.
  NO hair curl/antenna (that's the reference's design). Instead: a red headband with two short tails at the back.
  Body: slim but wiry-athletic (visible inner muscle lines on arms/neck/collarbones), long thin arms, real hands
  (4 fingers + thumb, cartoon-proportioned), feet in orange sneakers. Outfit: teal tank top (#16a998) with a stitched patch,
  navy track shorts (#26336a) with a white side stripe, dark wrist weight cuffs labelled "500 KG" with an orange band.
- **Rival "Brick"**: tall, broad, heroic-realistic strongman in anime-cel style (like a sports anime adult): square jaw,
  short black flat-top hair + stubble (NO red hair/full beard, that's the reference), red singlet (#d6402f) with white trim,
  black lifting belt, wrist wraps, tan skin. Detailed anatomy drawn with inner lines.

## Naming & delivery
- Each agent delivers a Python **module** in `lib\` exposing ONE build function (see its brief), plus a preview script and
  preview PNGs in `previews\<agent>_*.png`, plus a short `lib\<module>_NOTES.md` (API, object names, what to animate).
- Object names must be prefixed (`Hero_`, `Rival_`, `Env_`, `Sky_`, `Prop_`) to avoid collisions. Materials prefixed too.
- Modules must NOT reset the scene, set the camera, or add lights/world/compositor (except lighting.py). They only build their
  part when called. They must run in < 60 s and render a 960x540 preview in < 30 s.
- Compare your preview with the reference frames side by side (Read the PNGs) and iterate at least 3 times.
