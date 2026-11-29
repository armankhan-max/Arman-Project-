"""Car wash at home - Japanese grandma 'Midori' (no captions, candid iPhone look).

Voice: Kokoro TTS voice jf_gongitsune speaking English (tools/tts_kokoro.py).
Shots come from plan.py (word-synced cues) -> shots.json.
"""
import json, os
HERE = os.path.dirname(os.path.abspath(__file__))
_plan = json.load(open(f"{HERE}/shots.json"))
_meta = json.load(open(f"{HERE}/meta.json"))

VO = _meta["vo"]
IMG_DIR = _meta["img_dir"]
IMG_PATTERN = "{id}-image.jpg"
VO_DURATION = _meta["duration"]
SPD = 1.0                      # this TTS voice is already slow and calm
OUT_NAME = "Car_Wash_Midori"

SHOTS = [tuple(s) for s in _plan["shots"]]
FLASH_CUTS = set(_plan["flash"])

# candid "shot on iPhone 15" look: punchy but natural contrast, warm, crisp, light grain
GRADE = ("eq=contrast=1.07:saturation=1.13:brightness=0.012:gamma=1.03,"
         "colorbalance=rs=0.025:gs=0.005:bs=-0.03:rh=0.02:bh=-0.025,"
         "unsharp=5:5:0.55:5:5:0.0,vignette=angle=PI/7,noise=alls=2:allf=t")
HANDHELD = True                # subtle hand-held drift on every still

HOOK_SFX = [("impact", 0.0, -36)]   # start SFX very soft (user request)
FIRST_HIT_DB = -38
VOICE_LUFS = -13.5             # louder, clear voice (user request)
SFX_TRIM_DB = -14              # text/punch SFX much quieter
WHOOSH_DB = (-35, -40)         # cut whooshes barely there
AMB_TRIM_DB = -4
MUSIC = ["655", "607", "27", "1028"]
MUSIC_DB = -25

# (sfx id, start, end, gain_db, offset): birds in the driveway, hose water under rinse parts
AMBIENCE = [("2473", 0.0, 60.0, -36, 0)]
_secs = _plan["sections"] + [(VO_DURATION, "end")]
for _i, (_t, _name) in enumerate(_secs[:-1]):
    if _name in ("wheels", "rinse", "final"):
        _end = min(_secs[_i + 1][0], _t + 50)
        AMBIENCE.append(("3126", _t, _end, -35, 0))
