#!/usr/bin/env python3
"""Word-synced shot planner for the car-wash video.

Each cue = (phrase, source, motion). The phrase is located in the Whisper word stream
(sequentially), and a cut to `source` is placed right as the phrase is spoken. Gaps longer
than MAX_SHOT are filled with other visuals from the same section, so the picture changes
every 2-4 s (retention). Writes shots.json (used by project.py) and punch/sfx cues.
"""
import json, os, re

HERE = os.path.dirname(os.path.abspath(__file__))
MAX_SHOT, MIN_SHOT, HOOK_MAX = 3.6, 1.5, 2.4

S = "section"
CUES = [
    (S, "hook"),
    ("spend your whole saturday", "V:47585@0", "in"), ("coil up the hose", "I:ea46ce16", "in"),
    ("step back to admire", "I:b9ce9eff", "out"), ("sun comes around", "V:51106@2", "in"),
    ("every little circle", "I:c2423f8a", "punch"), ("white spots", "I:8c292d05", "punch"),
    ("looks worse", "V:47588@3", "in"), ("wondering what on earth", "I:8c292d05", "in"),
    ("never your fault", "I:3841f0a3", "in"), ("nobody ever taught", "I:c120f94e", "right"),
    ("one small step", "I:17782828", "punch"), ("showroom floor", "V:47831@0", "in"),
    ("washed in the dark", "V:9680@0", "in"), ("that one for last", "I:5fcd4cc7", "in"),
    ("costs almost nothing", "I:3841f0a3", "out"),
    (S, "intro"),
    ("my name is", "I:066b8de7", "in"), ("washing them", "V:47587@0", "in"),
    ("polishing them", "V:47830@0", "in"), ("repairing the damage", "V:47829@0", "in"),
    ("people who raised me", "I:c8cc6ac9", "left"), ("shame to waste", "I:c8cc6ac9", "in"),
    ("looking after a car", "I:066b8de7", "out"), ("how i wash a car", "I:b1ae5992", "in"),
    ("any big store", "I:c120f94e", "in"), ("soaked sponge", "I:f16dfd7f", "punch"),
    ("in japan", "V:49197@3", "in"), ("dry the whole car", "I:17782828", "in"),
    ("single scratch", "V:47833@0", "in"),
    (S, "spot"),
    ("pick the right spot", "I:b9ce9eff", "in"), ("in the shade", "I:b9ce9eff", "left"),
    ("cloudy day", "V:21576@0", "in"), ("beating down", "V:47532@0", "in"),
    ("dries into spots", "I:8c292d05", "punch"), ("chasing them around", "I:c2423f8a", "in"),
    ("the hard way", "I:c8cc6ac9", "in"), ("at noon", "V:47532@6", "in"),
    ("fighting the spots", "I:c2423f8a", "out"), ("open the doors", "I:b9ce9eff", "right"),
    ("allowed where you live", "V:23317@5", "in"), ("running into the street", "V:45755@2", "in"),
    (S, "gather"),
    ("gather what we need", "I:c120f94e", "in"), ("two buckets", "I:f16dfd7f", "in"),
    ("wash mitt", "I:c120f94e", "punch"), ("soft brush", "I:e50e7fb0", "in"),
    ("wheel cleaner", "I:c6d879b8", "in"), ("soap made for cars", "I:21b8d175", "in"),
    ("microfiber towels", "I:5fcd4cc7", "in"), ("leaf blower", "I:a3f20ad7", "in"),
    ("need the hose", "V:21985@2", "in"), ("dish soap", "I:21b8d175", "punch"),
    ("frying pan", "V:46626@2", "in"), ("strip the wax", "V:47834@0", "in"),
    ("costs a few dollars", "I:21b8d175", "out"),
    (S, "wheels"),
    ("start with the wheels", "I:e50e7fb0", "in"), ("brake dust", "I:c6d879b8", "in"),
    ("splash all of that", "I:09156661", "in"), ("cool to the touch", "I:e50e7fb0", "left"),
    ("good rinse with the hose", "I:09156661", "in"), ("spray the wheel cleaner", "I:c6d879b8", "punch"),
    ("start to run off", "I:c6d879b8", "out"), ("on the wheel face", "I:e50e7fb0", "in"),
    ("stiffer brush for the rubber", "I:e50e7fb0", "right"), ("satisfying to scrub", "I:09156661", "out"),
    ("never use that stiff brush", "I:c2423f8a", "in"),
    (S, "wheels2"),
    ("rinse everything", "I:09156661", "in"), ("two rounds", "I:c6d879b8", "in"),
    ("rinse your brushes", "I:3f1d40cf", "punch"), ("wear gloves", "I:3f1d40cf", "in"),
    ("directions on the label", "I:21b8d175", "in"),
    (S, "rinse"),
    ("rinse the whole car", "I:ea46ce16", "in"), ("start at the roof", "I:7fb17bcc", "in"),
    ("run down in sheets", "V:47586@0", "in"), ("around the windshield", "V:12726@0", "in"),
    ("the mirrors", "I:c8cc6ac9", "in"), ("covered in bugs", "I:d8639c5e", "punch"),
    ("loose sand and grit", "I:836f7e94", "in"), ("scratches paint", "I:c2423f8a", "in"),
    ("already done", "V:47588@0", "in"),
    (S, "subscribe"),
    ("small favor", "I:3841f0a3", "in"), ("subscribe button", "I:3841f0a3", "out"),
    ("in the comments", "I:066b8de7", "in"), ("read them all", "I:c8cc6ac9", "in"),
    ("back to the car", "I:b1ae5992", "punch"),
    (S, "soap"),
    ("two buckets earn", "I:f16dfd7f", "in"), ("fill one bucket", "I:f16dfd7f", "left"),
    ("plain clean water", "I:5f3b7267", "in"), ("grit guard", "I:5f3b7267", "punch"),
    ("japanese habit", "I:f16dfd7f", "punch"), ("soak your sponge", "I:f16dfd7f", "in"),
    ("glides over the paint", "V:47587@2", "in"), ("gentler on the car", "I:b1ae5992", "in"),
    (S, "sections"),
    ("begin at the roof", "I:b1ae5992", "in"), ("from the top down", "V:47585@2", "in"),
    ("straight lines", "I:b1ae5992", "right"), ("never in circles", "I:c2423f8a", "punch"),
    ("swirl marks", "I:8c292d05", "in"), ("dip the mitt", "I:5f3b7267", "in"),
    ("how brown", "I:5f3b7267", "punch"), ("rinse each section", "I:7fb17bcc", "in"),
    ("dump it", "I:5f3b7267", "out"),
    (S, "bottom"),
    ("very bottom", "I:6b5b3417", "in"), ("separate old mitt", "I:6b5b3417", "right"),
    ("drop your mitt", "I:836f7e94", "punch"), ("quick shake", "I:836f7e94", "in"),
    ("long scratch", "I:c2423f8a", "in"), ("polish out", "V:47830@3", "in"),
    ("into the laundry", "V:47111@2", "in"),
    (S, "glide"),
    ("surprised me", "I:066b8de7", "in"), ("soap loosens", "V:47587@0", "in"),
    ("only has to glide", "V:47585@0", "in"), ("harder you press", "I:c2423f8a", "punch"),
    ("bugs on the front", "I:d8639c5e", "in"), ("soapy towel", "I:d8639c5e", "punch"),
    ("wipes away", "V:47834@2", "in"),
    (S, "final"),
    ("final rinse", "I:ea46ce16", "in"), ("dull marks", "I:8c292d05", "in"),
    ("rinse it all again", "I:fca0220a", "in"), ("gas cap", "I:089bbbcf", "punch"),
    ("door handles", "I:089bbbcf", "in"), ("runs clear", "V:24860@2", "in"),
    ("nozzle off", "I:fca0220a", "punch"), ("in a sheet", "I:fca0220a", "out"),
    (S, "dry"),
    ("the part i promised", "I:17782828", "punch"), ("minerals", "I:8c292d05", "in"),
    ("dried quickly", "I:17782828", "in"), ("own a leaf blower", "I:a3f20ad7", "punch"),
    ("every crack", "I:a3f20ad7", "in"), ("dont have one", "I:45451d87", "in"),
    ("big drying towel", "I:17782828", "in"), ("pull it slowly", "I:17782828", "left"),
    ("fold it", "I:17782828", "out"), ("do the glass", "I:45451d87", "in"),
    (S, "towel"),
    ("small step that decides", "I:17782828", "punch"), ("never touches the ground", "I:836f7e94", "in"),
    ("grain of sand", "I:836f7e94", "punch"), ("falls on the driveway", "I:836f7e94", "out"),
    ("clean bag", "I:5fcd4cc7", "in"), ("wash it alone", "I:b72c2d09", "in"),
    ("fabric softener", "I:b72c2d09", "punch"), ("soaking it up", "V:45203@2", "in"),
    ("wet and tired", "I:8c292d05", "in"),
    (S, "finish"),
    ("finishing touches", "I:45451d87", "in"), ("two microfiber towels", "I:45451d87", "punch"),
    ("safe for tint", "V:21981@2", "in"), ("roll each window", "I:4cccfc44", "in"),
    ("top edge", "I:4cccfc44", "punch"), ("for the tires", "I:e116f9e4", "in"),
    ("applicator pad", "I:e116f9e4", "punch"), ("plastic trim", "V:47834@0", "in"),
    (S, "recap"),
    ("the whole wash", "I:3841f0a3", "in"), ("wheels first", "I:e50e7fb0", "punch"),
    ("good rinse before", "I:ea46ce16", "punch"), ("two buckets with", "I:f16dfd7f", "punch"),
    ("straight lines from", "I:b1ae5992", "punch"), ("double rinse", "I:fca0220a", "punch"),
    ("never met the ground", "I:17782828", "punch"), ("in action", "I:c8cc6ac9", "in"),
    ("next time the sun", "V:51106@4", "in"), ("smile at a car", "V:47831@2", "in"),
    ("somebody care", "I:066b8de7", "in"),
    (S, "cta"),
    ("try just one thing", "I:b9ce9eff", "in"), ("shady spot", "I:b9ce9eff", "left"),
    ("two buckets beside", "I:c120f94e", "in"), ("tell me in the comments", "I:3841f0a3", "in"),
    ("where in the world", "I:7fb17bcc", "in"), ("inside of your car", "V:26678@3", "in"),
    ("see you in the garage", "I:066b8de7", "out"),
]

norm = lambda s: re.sub(r"[^a-z0-9 ]", "", s.lower().replace("'", "").replace("-", " "))
words = []
for seg in json.load(open(f"{HERE}/transcript.json")):
    for st, en, w in seg["w"]:
        for piece in norm(w).split():
            words.append((st, piece))
toks = [w for _, w in words]
total = json.load(open(f"{HERE}/meta.json"))["duration"]


def find(phrase, start, span=600):
    p = norm(phrase).split()
    for i in range(start, min(len(toks), start + span)):
        if toks[i:i + len(p)] == p:
            return i
    return None


cuts, section, sections, pools, ptr, missed = [], None, [], {}, 0, []
for c in CUES:
    if c[0] == S:
        section = c[1]; pools.setdefault(section, []); continue
    phrase, src, mot = c
    i = find(phrase, ptr)
    if i is None:
        missed.append(phrase); continue
    ptr = i + 1
    t = max(0.0, words[i][0] - 0.12)          # cut a hair before the word lands
    if not cuts and section == "hook":
        t = 0.0
    if not sections or sections[-1][1] != section:
        sections.append((t, section))
    cuts.append([t, src, mot, section])
    if src not in [x for x, _ in pools[section]]:
        pools[section].append((src, t))

# drop cuts that come too fast after the previous one
clean = []
for c in cuts:
    if clean and c[0] - clean[-1][0] < MIN_SHOT:
        if c[2] == "punch":                    # keep the emphasis visual, replace previous
            clean[-1] = [clean[-1][0], c[1], c[2], c[3]]
        continue
    clean.append(c)

# fill long gaps with other visuals from the same section
motions = ["in", "out", "left", "right"]
out, k = [], 0
for j, c in enumerate(clean):
    end = clean[j + 1][0] if j + 1 < len(clean) else total
    out.append(c)
    lim = HOOK_MAX if c[3] == "hook" else MAX_SHOT
    t, n = c[0], 0
    past = [x for x, t0 in pools[c[3]] if t0 <= c[0] and x != c[1]]
    pool = past if len(past) >= 2 else ([x for x, _ in pools[c[3]] if x != c[1]] or [c[1]])
    while end - t > lim + MIN_SHOT:
        t += min(lim, (end - t) / 2) if end - t < 2 * lim else lim
        src = pool[(k + n) % len(pool)]
        if src == out[-1][1]:
            src = pool[(k + n + 1) % len(pool)]
        out.append([round(t, 3), src, motions[(k + n) % 4], c[3]])
        n += 1
    k += 1

sub1 = find("press the subscribe", 0, 10**6)
sub2 = find("tell me in the comments which step youve been getting", 0, 10**6)
subs = [words[i][0] for i in (sub1, sub2) if i is not None]
flash = sorted({round(s[0], 3) for s in sections[1:]})
json.dump({"shots": [(round(a, 3), b, m) for a, b, m, _ in out], "flash": flash,
           "punch": [round(a, 3) for a, b, m, _ in out if m == "punch"], "subscribe": subs,
           "sections": [(round(a, 3), b) for a, b in sections]},
          open(f"{HERE}/shots.json", "w"), indent=0)
print(f"{len(out)} shots, avg {total/len(out):.2f}s, missed cues: {missed}")
