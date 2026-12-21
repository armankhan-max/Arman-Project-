# build_sfx.py - synthesized SFX + ambience beds for the 70.2 s SHOTLIST2 edit (no voice, no music).
# Cue times come from SFX_CUES.md (reference analysis + picture). run: .venv\Scripts\python.exe build_sfx.py
import numpy as np, soundfile as sf
import sfxlib as L
from sfxlib import SR, rng

DUR = 70.2
B = L.Bus(DUR)
P = B.put

# ------------------------------------------------------------------ ambience beds
print("beds...")
crowd_sun = L.babble(34.2, n_voices=44, dist_lp=3000, seed=1) * 0.9 + L.applause(34.2, 25) * 0.10
B.bed(crowd_sun * 0.075, 0.0, 33.9, fade_in=0.3, fade_out=0.8, rev=0.25)
# reference dropouts: crowd cut under the two silent beats (17.22-17.33, 25.63-26.28)
def duck(t0, t1, depth=0.0, ramp=0.03):
    i0, i1, r = int(t0 * SR), int(t1 * SR), int(ramp * SR)
    g = np.ones(B.n)
    g[i0:i1] = depth
    g[i0 - r:i0] = np.linspace(1, depth, r)
    g[i1:i1 + r] = np.linspace(depth, 1, r)
    B.dry *= g[:, None]
    B.wet *= g[:, None]

# overcast: rain + sparse murmur (33.5-53.47 and 65.43-70.2)
rain1 = L.rain_bed(20.6, 1.0, umbrella=0.6)
mur1 = L.babble(20.6, n_voices=14, dist_lp=1800, rate=(2.5, 4.5), seed=2)
B.bed(rain1 * 0.06 + mur1 * 0.035, 33.3, 53.7, fade_in=0.9, fade_out=0.5, rev=0.12)
rain2 = L.rain_bed(5.2, 0.9, umbrella=0.8)
mur2 = L.babble(5.2, n_voices=14, dist_lp=1800, rate=(2.5, 4.5), seed=3)
B.bed(rain2 * 0.06 + mur2 * 0.035, 65.2, 70.2, fade_in=0.4, fade_out=0.3, rev=0.12)
# warm evening (37-47): soft wind, distant hushed crowd, crickets, far birds
ev_w = L.wind_bed(12.4, 1.0)
ev_c = L.babble(12.4, n_voices=20, dist_lp=1400, rate=(2.0, 3.5), seed=4)
ev_k = L.crickets(12.4, 0.6)
B.bed(ev_w * 0.03 + ev_c * 0.03 + ev_k * 0.007, 53.3, 65.6, fade_in=0.5, fade_out=0.5, rev=0.2)
for at in (55.2, 58.4, 60.1, 63.0):
    P(L.bird(0.4), at, 0.025, rng.uniform(-0.8, 0.8), rev=0.4)

# ------------------------------------------------------------------ shot events
print("events...")
# 01  plates fly past the camera (0.00-2.43)
P(L.impact(1.8, 38, 0.2, 0.3), 0.0, 0.45, rev=0.2)
for at, pan in ((0.02, (-0.9, 0.9)), (0.62, (0.8, -0.8)), (1.20, (-0.6, 0.9))):
    w = L.whoosh(0.75, 120, 1600, 0.5, 1.4)
    P(w, at, 0.75, np.linspace(*pan, 8), rev=0.15)
    P(L.metal(310, 0.9, 0.5) * 0.5, at + 0.35, 0.10, pan[1] * 0.5, rev=0.3)
# 02  hammer swing (2.43-4.77): rotating whooshes + strain
P(L.whoosh(0.45, 400, 3800, 0.6), 2.40, 0.55, np.linspace(-0.6, 0.6, 6))      # cut
P(L.whoosh(0.7, 150, 2200, 0.55, 1.5), 3.05, 0.85, np.linspace(0.7, -0.7, 8)) # big swing 3.26
P(L.thump(0.6, 55, 8), 3.84, 0.45)
P(L.whoosh(0.55, 200, 2600, 0.6, 1.4), 4.25, 0.75, np.linspace(-0.7, 0.7, 8)) # swing 2 peaks 4.6
P(L.glint(0.8, 3500), 2.6, 0.06, 0.4, rev=0.4)                                # sun rays
# 03  hero angry (4.77-5.93): low rumble rising into the smash
r = L.lp(L.brown(1.2), 140) * np.linspace(0, 1, int(1.2 * SR)) ** 2
P(r, 4.70, 0.35)
P(L.reverse(L.whoosh(0.5, 300, 4000, 0.4)), 5.38, 0.45)
# 04  barbell smash + glassy shockwave + grass debris (5.93-8.13)
P(L.impact(1.8, 44), 5.84, 1.0, rev=0.35)
P(L.clank(380, 1.6), 5.86, 0.55, -0.2, rev=0.4)
P(L.glass_shatter(1.6), 5.90, 0.55, 0.1, rev=0.35, width=1)
ring = L.metal(575, 1.6, 1.4, 0.5)
P(ring, 5.95, 0.14, 0.0, rev=0.5)
P(L.debris(1.5, 70, 400, 4000), 6.15, 0.30, 0.3, rev=0.2)
P(L.grass(0.9), 6.3, 0.25, -0.4)
P(L.thump(0.7, 60, 7), 7.35, 0.5)
P(L.debris(0.8, 40, 300, 2500), 7.40, 0.18, -0.3)
# glassy shockwave tone (reference: sustained ~340->300 Hz tone 7.4-9.9)
t = L.tt(2.5)
f = 340 - 40 * t / 2.5
tone = (np.sin(2 * np.pi * np.cumsum(f) / SR) + 0.3 * np.sin(4 * np.pi * np.cumsum(f) / SR)) * L.env(len(t), 0.1, 1.0, 2)
P(tone, 7.40, 0.07, rev=0.6)
# 05  bent bars creak (8.13-8.80)
P(L.creak(0.55, 250, 1800), 8.15, 0.45, 0.3)
P(L.metal(900, 0.5, 0.6, 2) * 0.4, 8.42, 0.18, 0.3)
# 06  hero face, bar foreground (8.80-9.60)
P(L.swish(0.25, 1800), 9.45, 0.30)
# 07  strap the cuff (9.60-11.83)
P(L.thump(0.5, 50, 9), 9.84, 0.55)
P(L.strap(0.42), 10.40, 0.45, -0.2)
P(L.latch(0.35) * 0.6, 10.76, 0.40, -0.1)
P(L.clank(620, 0.7), 11.03, 0.40, 0.1)
P(L.thump(0.4, 70, 12), 11.21, 0.35)
P(L.whoosh(0.32, 600, 6000, 0.7, 1.0), 11.42, 0.6)
# 08  cuff snaps shut + dust specks (11.83-12.30)
P(L.latch(0.7), 11.86, 0.85, 0.0, rev=0.3)
P(L.impact(1.0, 52, 0.3, 0.3), 12.30, 0.5)
P(L.sparkle(0.6, 4200, 5), 11.95, 0.07, 0.3, rev=0.4)
# 09  chalk drawing on the wall (12.30-17.43)
P(L.chalk(1.6), 12.75, 0.16, 0.2, rev=0.25)
P(L.chalk(1.4), 14.45, 0.14, 0.25, rev=0.25)
P(L.chalk(1.1), 15.75, 0.14, 0.2, rev=0.25)
P(L.thump(0.5, 55, 9), 15.31, 0.30)
P(L.thump(0.5, 55, 9), 16.35, 0.30)
P(L.pencil(0.12, 1), 17.05, 0.20, 0.2)                       # chalk tap
P(L.riser(0.8, 300, 7000), 16.40, 0.25)
duck(17.22, 17.33)                                           # reference silence
# 10  aerial packed stadium: impact + crowd roar (17.43-18.43)
P(L.impact(1.6, 42, 0.4, 0.5), 17.35, 0.9, rev=0.4)
P(L.cheer(2.6, 40) * 0.12, 17.38, 1.0, rev=0.35)
# 11  scoreboard, smoke, cracks (18.43-19.03)
cr = L.bp(L.noise(0.25), 600, 6000) * L.edecay(0.25, 18)
P(cr, 18.72, 0.45, -0.2, rev=0.3)
P(L.debris(0.6, 50, 300, 3000), 18.76, 0.25, -0.2)
P(L.puff(0.5), 18.50, 0.20)
# 12-16 POV hands, cuffs
P(L.swish(0.22, 2600), 19.25, 0.35, 0.3)                      # 12 reach
P(L.whoosh(0.35, 500, 5000, 0.5, 1.0), 19.45, 0.6, np.linspace(-0.8, 0.8, 6))   # 13 swipe
P(L.clank(260, 0.8) * 0.8, 20.44, 0.45)                      # 14 cuff thud
P(L.thump(0.45, 60, 10), 20.47, 0.4)
P(L.grass(0.6), 20.45, 0.30, 0.2)                            # 15 tall grass
P(L.metal(1400, 0.4, 0.8, 2.5), 20.65, 0.15, 0.3)
P(L.creak(0.3, 400, 1600), 21.30, 0.25, -0.2)                # 16 knuckles tighten
# 17  pencil flies toward camera (21.97-22.50)
P(L.whoosh(0.5, 800, 7000, 0.85, 0.8), 21.97, 0.75, np.linspace(0.6, 0.0, 6))
P(L.thump(0.4, 90, 16, 0.6), 22.44, 0.5)
P(L.glint(0.5, 4200), 22.46, 0.10)
# 18  eye ECU glint, pencil taps (22.50-23.97)
for k, at in enumerate((22.65, 22.73, 22.81, 22.91, 23.07)):
    P(L.pencil(0.06, 1), at, 0.12, 0.3)
P(L.sparkle(1.0, 3000, 7), 23.55, 0.13, 0.1, rev=0.4)
# 19  face, pencil at chin (23.97-25.57)
P(L.thump(0.5, 55, 9), 24.85, 0.25)
P(L.thump(0.5, 50, 8), 25.34, 0.30)
duck(25.63, 26.28, 0.15)                                     # comic silent beat (shot 20)
P(L.drip(1800, 0.06) * 0.6, 25.95, 0.12)                     # 20 blink tick
# 21  blush, sweat drop (26.30-26.83)
P(L.drip(1100, 0.12), 26.55, 0.30, 0.2, rev=0.3)
# 21-23 crowd laughing at him (reference: laughter texture 26.3-29.4)
lau = L.babble(3.4, n_voices=30, f0_range=(150, 320), rate=(5.5, 8.0), dist_lp=3200, seed=9)
lau *= (0.6 + 0.4 * np.abs(np.sin(2 * np.pi * 2.3 * L.tt(3.4))))[:, None]
B.bed(lau * 0.07, 26.3, 29.6, fade_in=0.3, fade_out=0.6, rev=0.3)
# 22-24 wet footsteps (hero; coach joins in 24)
for at, side in L.footsteps(26.86, 33.4, 0.52):
    P(L.splash_step(0.22, 0.8), at, 0.22, side * 0.15, rev=0.1)
for at, side in L.footsteps(29.75, 33.4, 0.55):
    P(L.splash_step(0.22, 0.6), at, 0.13, 0.35 + side * 0.1, rev=0.1)
# 23 phone shutters from the fans
for at, pan in ((27.30, -0.6), (27.62, 0.5), (28.05, -0.3), (28.40, 0.7), (28.95, -0.7), (29.25, 0.3)):
    P(L.shutter(), at, 0.30, pan, rev=0.15)
# 24 puddle splash
P(L.splash_step(0.3, 1.4), 30.96, 0.25, -0.1)
# 25 coach tablet + stopwatch "41" (33.50-34.77)
P(L.beep(2093, 0.08), 33.69, 0.10, 0.2)
P(L.beep(2637, 0.14), 34.00, 0.12, 0.2)
P(L.pencil(0.05, 1), 33.85, 0.10, 0.3)
# 26 car line-drawing around hero (34.77-40.23)
P(L.whoosh(0.4, 800, 6000, 0.6, 1.0), 35.98, 0.35)
for at, d in ((36.15, 0.85), (37.05, 0.9), (38.0, 0.6), (38.45, 0.45), (38.95, 0.35)):
    P(L.chalk(d), at, 0.12, rng.uniform(-0.3, 0.3), rev=0.25)
P(L.sparkle(1.0, 2600, 7), 39.15, 0.14, rev=0.4)
P(L.thump(0.6, 45, 7), 37.27, 0.35)                           # weight of a car
P(L.thump(0.6, 45, 7), 38.18, 0.35)
# 27 pull-up bar, bird (40.23-40.97)
P(L.creak(0.5, 300, 1400), 40.30, 0.35, -0.1)
P(L.metal(700, 0.6, 0.6, 2) * 0.5, 40.32, 0.15)
P(L.bird(0.4, 4200), 40.50, 0.10, 0.5, rev=0.3)
P(L.wing_flaps(0.5), 40.70, 0.12, 0.6)
# 28 tally marks (40.97-41.63)
for at in (41.05, 41.18, 41.31, 41.44, 41.52):
    P(L.pencil(0.09, 1), at, 0.22, 0.2)
# 29 pull-up rig: bar bending before the arms (41.63-43.63)
P(L.creak(0.9, 200, 1200), 42.10, 0.35)
P(L.metal(180, 1.2, 0.5, 0.8) * 0.5, 42.75, 0.18)
# 30 GIANT scoreboard (43.63-45.17)
P(L.thump(0.6, 50, 8), 43.62, 0.3)
P(L.flaps(0.5, 30), 44.55, 0.18, 0.2)
# 31 POV shoes, puddle (45.17-46.77)
P(L.splash_step(0.3, 1.2), 45.60, 0.30)
P(L.impact(1.4, 40, 0.1, 0.3), 45.92, 0.55)
for at in (46.1, 46.35, 46.6):
    P(L.drip(rng.uniform(900, 1600), 0.1), at, 0.10, rng.uniform(-0.3, 0.3), rev=0.3)
# 32 scoreboard list clatter (46.77-48.87)
P(L.flaps(0.9, 45), 46.80, 0.25, 0.1, rev=0.2)
P(L.flaps(0.5, 35), 47.70, 0.15, 0.1, rev=0.2)
# 33 "YOU" (48.87-49.20)
P(L.whoosh(0.3, 500, 5000, 0.8), 48.62, 0.5)
P(L.impact(1.2, 50, 0.3, 0.4), 48.90, 0.6, rev=0.35)
# 34-36 athletes walk toward camera
for at, side in L.footsteps(50.0, 53.4, 0.50):
    P(L.splash_step(0.25, 0.7), at, 0.20, side * 0.2, rev=0.12)
for at, side in L.footsteps(50.25, 52.7, 0.62):
    P(L.thump(0.3, 45, 14, 0.2), at, 0.25, 0.1)               # the strongman's heavy steps
P(L.impact(1.2, 46, 0.4, 0.4), 52.70, 0.65, rev=0.35)
P(L.whoosh(0.4, 300, 4000, 0.5), 52.85, 0.45)
# 37 blocks at sunset (53.47-54.03)
P(L.pencil(0.05, 1), 53.62, 0.12, -0.2)
P(L.pencil(0.05, 1), 53.78, 0.10, 0.2)
# 38 false start: starter pistol + smoke puff (54.03-54.37)  [picture-motivated, kept moderate]
P(L.pistol(1.2), 54.05, 0.40, 0.3, rev=0.5)
P(L.puff(0.6), 54.10, 0.20, 0.3)
# 39 REACTION 0.110 board (54.37-55.83)
for k, at in enumerate((54.42, 54.52, 54.62)):
    P(L.beep(1568 + 300 * k, 0.05), at, 0.08, -0.2)
P(L.beep(2349, 0.18, False), 54.76, 0.08, -0.2)
# 40-41 judge flag + whistle
P(L.flag_snap(0.35), 55.95, 0.40, 0.2, rev=0.2)
P(L.flag_snap(0.3), 56.52, 0.45, -0.1, rev=0.2)
P(L.whistle(0.75), 56.70, 0.20, 0.1, rev=0.4)
P(L.whoosh(0.45, 250, 3500, 0.6), 58.75, 0.55)               # into 42 (ref swell 58.95)
# 42 sprinters walking, wet sunset track
for at, side in L.footsteps(59.10, 61.25, 0.48):
    P(L.splash_step(0.22, 0.6), at, 0.17, side * 0.3, rev=0.15)
# 43 close-up (61.30-61.87)
P(L.whoosh(0.4, 200, 3000, 0.6, 1.3), 61.05, 0.6)
P(L.thump(0.6, 48, 7), 61.32, 0.45)
# 44 javelin in flight (61.87-63.40)
jav = L.whoosh(1.4, 1200, 4500, 0.5, 0.6)
P(jav, 61.95, 0.40, np.linspace(-0.8, 0.8, 10), rev=0.25)
# 45 throw (63.40-64.60)
P(L.whoosh(0.45, 300, 3000, 0.4, 1.2), 64.10, 0.55, np.linspace(0.4, -0.6, 6))
P(L.cheer(1.2, 16) * 0.06, 64.35, 1.0, rev=0.4)
# 46 judge's tape-measure reel (64.60-65.07)
P(L.ratchet(0.42), 64.62, 0.35, 0.2)
# 47 hero exhausted, sweat (65.07-65.43)
P(L.drip(1000, 0.12), 65.25, 0.25, 0.1, rev=0.3)
# 48 umbrella woman (65.43-66.27): close umbrella patter
pat = L.rain_bed(0.9, 0.3, umbrella=2.0)
B.bed(pat * 0.05, 65.43, 66.3, 0.1, 0.2, rev=0.1)
# 49 tall woman reaches high (66.27-66.80)
P(L.whoosh(0.4, 300, 4000, 0.7), 66.30, 0.45, np.linspace(0, 0.4, 4))
# 50 jumps and falls around the bar rig (66.80-67.47)
P(L.body_fall(0.5), 66.92, 0.45, -0.3)
P(L.metal(950, 0.7, 0.9, 1.5) * 0.6, 67.10, 0.25, 0.3, rev=0.3)   # crossbar clatter (ref 67.11)
P(L.metal(1230, 0.5, 0.9, 1.8) * 0.4, 67.19, 0.18, 0.4, rev=0.3)
P(L.body_fall(0.5), 67.25, 0.38, 0.3)
# 51 strongman wipes forehead (67.47-68.17)
P(L.swish(0.3, 1400), 67.60, 0.30, -0.2)
P(L.drip(1300, 0.08), 67.85, 0.12, -0.4, rev=0.3)
# 52 overhead press, birds take off (68.17-70.20)
P(L.creak(0.8, 180, 1100), 68.30, 0.35)
P(L.clank(330, 1.0) * 0.7, 68.40, 0.30)
for at in (68.43, 69.03, 69.25):
    P(L.wing_flaps(0.6, rng.uniform(8, 11)), at, 0.22, rng.uniform(-0.6, 0.6), rev=0.3)
    P(L.bird(0.3), at + 0.1, 0.07, rng.uniform(-0.8, 0.8), rev=0.3)
P(L.impact(1.0, 44, 0.35, 0.5), 69.80, 0.8, rev=0.4)
P(L.clank(300, 0.4), 69.81, 0.35)
P(L.cheer(1.3, 30) * 0.10, 68.9, 1.0, rev=0.35)

# ------------------------------------------------------------------ render
print("render...")
out = B.render(rt60=1.3, rev_gain=0.45)
n = int(round(DUR * SR))
out = out[:n]
fo = int(0.05 * SR)
out[-fo:] *= np.linspace(1, 0, fo)[:, None]
out = L.limiter(out, 0.89, 1.15)
sf.write("sfx.wav", out.astype(np.float32), SR, subtype="PCM_24")
print("sfx.wav", out.shape, out.shape[0] / SR)
