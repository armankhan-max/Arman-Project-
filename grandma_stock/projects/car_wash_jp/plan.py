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
    ("people who raised me", "V:46017@2", "in"), ("shame to waste", "I:c8cc6ac9", "in"),
    ("looking after a car", "I:066b8de7", "out"), ("how i wash a car", "I:b1ae5992", "in"),
    ("any big store", "I:c120f94e", "in"), ("soaked sponge", "I:f16dfd7f", "punch"),
    ("in japan", "V:48889@2", "in"), ("dry the whole car", "I:17782828", "in"),
    ("single scratch", "V:47833@0", "in"),
    (S, "spot"),
    ("pick the right spot", "I:b9ce9eff", "in"), ("in the shade", "I:b9ce9eff", "left"),
    ("cloudy day", "V:21576@0", "in"), ("beating down", "V:47532@0", "in"),
    ("dries into spots", "I:8c292d05", "punch"), ("chasing them around", "I:c2423f8a", "in"),
    ("the hard way", "I:c8cc6ac9", "in"), ("at noon", "V:47532@6", "in"),
    ("fighting the spots", "I:c2423f8a", "out"), ("open the doors", "I:b9ce9eff", "right"),
    ("allowed where you live", "V:3420@2", "in"), ("running into the street", "V:45755@2", "in"),
    (S, "gather"),
    ("gather what we need", "I:c120f94e", "in"), ("two buckets", "I:f16dfd7f", "in"),
    ("wash mitt", "I:c120f94e", "punch"), ("soft brush", "I:e50e7fb0", "in"),
    ("wheel cleaner", "I:c6d879b8", "in"), ("soap made for cars", "I:21b8d175", "in"),
    ("microfiber towels", "V:21765@3", "in"), ("leaf blower", "I:a3f20ad7", "in"),
    ("need the hose", "V:10475@2", "in"), ("dish soap", "I:21b8d175", "punch"),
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
    ("rinse everything", "I:09156661", "in"), ("two rounds", "V:17132@3", "in"),
    ("rinse your brushes", "I:3f1d40cf", "punch"), ("wear gloves", "I:3f1d40cf", "in"),
    ("directions on the label", "I:21b8d175", "in"),
    (S, "rinse"),
    ("rinse the whole car", "I:ea46ce16", "in"), ("start at the roof", "I:7fb17bcc", "in"),
    ("run down in sheets", "V:47586@0", "in"), ("around the windshield", "V:12726@0", "in"),
    ("the mirrors", "V:26680@2", "in"), ("covered in bugs", "I:d8639c5e", "punch"),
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
    ("door handles", "I:089bbbcf", "in"), ("runs clear", "V:3897@2", "in"),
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
    ("where in the world", "I:7fb17bcc", "in"), ("inside of your car", "V:13269@0", "in"), ("vacuum never reaches", "V:49064@2", "in"),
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

# extra stock clips + photo close-ups per section, so stills don't repeat too much
EXTRA = {
 "hook": ["V:24527@2", "V:47588@8", "I:c2423f8a#0.68,0.42,1.6", "I:8c292d05#0.75,0.45,1.6", "V:23317@8"],
 "intro": ["V:47831@1", "V:47833@1", "V:4382@5", "I:c8cc6ac9#0.2,0.4,1.6", "V:47829@1"],
 "spot": ["V:3420@6", "V:48394@4", "V:21576@5", "V:19551@4", "V:23317@14", "V:47532@3"],
 "gather": ["V:21765@8", "V:35928@3", "I:c120f94e#0.62,0.62,1.7", "I:c120f94e#0.82,0.72,1.7",
            "I:21b8d175#0.32,0.62,1.6", "V:46626@10"],
 "wheels": ["V:17132@6", "I:c6d879b8#0.55,0.5,1.5", "I:e50e7fb0#0.72,0.48,1.6", "I:09156661#0.72,0.55,1.6", "V:24860@4"],
 "wheels2": ["V:24860@8", "I:3f1d40cf#0.55,0.6,1.6", "V:17132@10"],
 "rinse": ["V:47586@4", "V:12726@5", "V:26680@8", "V:21985@6", "V:10475@8", "V:3897@8", "V:24527@8"],
 "subscribe": ["V:23829@4"],
 "soap": ["V:47587@4", "V:23829@10", "I:f16dfd7f#0.62,0.5,1.6", "I:5f3b7267#0.68,0.65,1.6", "V:47585@3"],
 "sections": ["V:23829@18", "V:23825@6", "V:49197@6", "I:b1ae5992#0.72,0.35,1.6", "V:47587@5", "V:45755@8"],
 "bottom": ["V:47586@6", "I:6b5b3417#0.66,0.55,1.6", "I:836f7e94#0.55,0.6,1.5", "V:48846@6", "V:47111@8"],
 "glide": ["V:47587@1", "V:47585@4", "I:d8639c5e#0.5,0.45,1.5", "V:23829@24", "V:47834@3"],
 "final": ["V:47586@2", "V:24860@10", "V:3897@12", "V:12726@8", "I:089bbbcf#0.65,0.5,1.5", "V:24527@14"],
 "dry": ["V:21765@12", "I:17782828#0.5,0.55,1.5", "I:a3f20ad7#0.72,0.42,1.6", "V:35928@8", "I:fca0220a#0.65,0.6,1.5"],
 "towel": ["V:47111@10", "V:45203@8", "V:45121@4", "V:48846@14", "V:21765@4", "I:5fcd4cc7#0.7,0.6,1.5"],
 "finish": ["V:21981@8", "V:26680@4", "V:23825@14", "I:45451d87#0.7,0.45,1.6", "I:e116f9e4#0.55,0.45,1.5"],
 "recap": ["V:47831@3", "V:47833@3", "V:47834@1", "V:48889@8", "V:4382@15"],
 "cta": ["V:3420@9", "V:48394@12", "V:13269@2", "V:49064@6", "V:49063@2", "V:36522@1"],
}
use = {}
base = lambda x: x.split("#")[0].split("@")[0]
for c in clean:
    use[base(c[1])] = use.get(base(c[1]), 0) + 1

motions = ["in", "out", "left", "right"]
out, k = [], 0
for j, c in enumerate(clean):
    end = clean[j + 1][0] if j + 1 < len(clean) else total
    out.append(c)
    lim = HOOK_MAX if c[3] == "hook" else MAX_SHOT
    t, n = c[0], 0
    past = [x for x, t0 in pools[c[3]] if t0 <= c[0]]
    cand = list(dict.fromkeys(EXTRA.get(c[3], []) + past))
    while end - t > lim + MIN_SHOT:
        t += min(lim, (end - t) / 2) if end - t < 2 * lim else lim
        prev = out[-1][1]
        want_clip = prev.startswith("I:")          # alternate stills and moving footage
        opts = [x for x in cand if base(x) != base(prev)] or cand
        opts.sort(key=lambda x: (use.get(base(x), 0) + use.get(x, 0) * 2 + (0 if x.startswith("V:") == want_clip else 1.5)))
        src = opts[0]
        use[base(src)] = use.get(base(src), 0) + 1; use[src] = use.get(src, 0) + 1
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
from collections import Counter
cnt = Counter(base(x[1]) for x in out)
print("stills:", sum(v for k2, v in cnt.items() if k2.startswith("I:")), "clips:", sum(v for k2, v in cnt.items() if k2.startswith("V:")))
print("most used:", cnt.most_common(8))
