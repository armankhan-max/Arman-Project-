# Shot guide (engine: anim/stage.py, rig.py, props.py — read the docstrings, `POSE`, `EMO`, `HAND`, `LOOKS` in rig.py and all of props.py)
Your file: W/shots/<SECTION>.py. It starts with `from stage import *`. Look at W/shots/A.py (finished, the quality bar and idiom). Only edit your own file(s).
If the engine lacks something, write a helper in your own file; report real engine bugs to the lead instead of editing anim/*.

    @shot('B03','b05-0.1')            # name, start anchor. A shot lasts until the next shot starts. No gaps possible.
    def _(s):
        s.plate('cafe_counter')       # optional blur=px (use 5-10 when the camera zooms in: background softens, characters stay razor sharp)
        y=s.actor('you','student',yaw=35,emo='suspicious',look='dot'); d=s.actor('dot','server',emo='bored',look='you',pose='rest')
        d.do('b06',emo='dry',pose='showR'); y.do('b07:crinkle',emo='curious',look='down')
        s.push(1.10,1.22,.5,.45)      # or s.cam(t,x,y,z) keyframes
        s.sfx('b07:crinkle','crinkle1')
Time anchors: 'b05' line start, 'b05.end', 'b07:crinkle' (word start), '...#2' second occurrence, each optionally +0.4/-0.2. Plain numbers = seconds inside the shot. s.dur = shot length.
A shot normally starts 0.05–0.15 s before the line/word that motivates it. `python anim/stage.py times B` prints the current timing of section B.
Mouths: an actor speaks automatically when a line of its speaker plays while it is on screen (lip-sync from the recording). `speaker=` overrides; `.quiet('b05')` mutes.
Faces: gaze first (`look=` actor name, 'cam', 'down', 'up' or (x,y) in -1..1), then expression, then hands. `do(t, dur=, ease=, **anything)`: emo, pose, yaw, hyaw, hpitch, hroll, lean, side, crouch, twist, lift, R=(out,up,fwd,shape,wristdeg), L=…, at=, bulge (pocket swell 0..1), tear/blush/sweat etc.
Bones, gravity, weight: walk(t0,t1,to,run=) has planted feet and arm swing (natural speed ≈1.2 m/s, run ≈3 m/s: match distance and time so it is not moonwalking); jump(); laugh(); sob(); tremble(); flinch(); nod(); shake().
  Things fall with PR.Falling (gravity+drag). Anything let go must fall, bounce or settle. Nobody glides: move people only with walk().
Seated: s.actor(..., at=(x,y,z_floor) , sit=<seat height in m above that floor>). For a mark whose Z is the seat height use at=(X,Y,0 or floor Z), sit=Z.
yaw: 0 faces the camera, +90 screen right, -90 screen left, 180 back view. Prefer 20–55 three-quarter views; two people talking face each other (left one yaw +, right one yaw -).
Light: comes from the plate json; two-tone cel shadow on every face/body follows light dir. Animate it when motivated: s.light(fn=lambda t: dict(dir=(math.sin(t),-.6))) e.g. party lights, swinging lamp, passing car. Set rim= for night/sunset.
Closeups: same plate with cam z 2–3.5 and blur 6–10, or the cu_* plates. Marks can be too far/small: any actor can be put at any world (X,Y,Z); check with a still. px=(x,y),ppm=n places an actor directly in plate pixels.
a.point('pocket'|'handR'|'handL'|'head'|'chest', t) → plate pixel position, for props, bursts and camera targets.
Money moments: crinkle sfx + PR.burst + pocket bulge + a reaction. Bills: 1,5,10,20,50,100 only. Vary how the money reveals itself, do not repeat one staging.
props layers: 'back','mid','front' (plate pixels), 'top' (above everything in plate pixels), 'screen' (1920x1080).
sfx names: W/sfx/INDEX.json (may still be growing). Put sfx only where there is a visible cause. gain in dB. No music here.

DIRECTION
- Average shot 2–3 s, comedic cuts faster, emotional beats longer (up to 5–6 s) but always alive: breathing, a small push, a glance.
- Vary size: wide to establish, medium two-shot, close-up for feelings, insert for objects (hand, pocket, letter). Change angle on every cut; keep screen direction (who is left/right) stable in a conversation.
- ACT: every character has a thought. Anticipation → action → settle. Listeners react. Eyes lead. Hold a beat after a joke. Use real gestures for the acting note, not random waving.
- Illustrate what the narrator says as a small event, not a static pose. Crowds: use cast=crowd_look(n) with name='x1' etc. and give each its own timing.
- No text on screen anywhere (bills' numerals only). No letters on phones or paper: tint/squiggles.
- Keep heads fully in frame (unless a deliberate extreme close-up), no overlaps of faces, no feet floating or sinking, no hands inside faces, no object popping in/out in view.
CHECK: `python anim/stage.py sheet B build/B.jpg 2` (contact sheet; add shot names to limit), `clip B B03 build/B03.mp4 .5` for motion, then look at frames. Look at EVERY shot at start/middle/end at ≥640 px wide and fix what looks off. Iterate until you would be proud of it. Do test images in several parallel processes of at most 2, keep each command under a minute.
