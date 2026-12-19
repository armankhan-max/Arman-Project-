"""Imports every shot module so the registry in stage.SHOTS is complete."""
from stage import render_frame, SHOTS, DUR  # noqa: F401
import shots_a  # noqa: F401
try:
    import shots_b  # noqa: F401
except ImportError as e:  # part B may not exist yet while building
    if "shots_b" not in str(e):
        raise

SFX = list(shots_a.SFX) + (list(shots_b.SFX) if "shots_b" in globals() else [])
