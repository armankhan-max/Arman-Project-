"""No captions (user request). Only the subscribe button graphic + emphasis SFX on punch-ins."""
import json as _j
_plan = _j.load(open(f"{PROJECT_DIR}/shots.json"))
for _t in _plan["punch"]:
    sfx.append((_t, "swoosh", -10))
for _t in _plan["subscribe"]:
    subscribe(_t, _t + 5.5)
