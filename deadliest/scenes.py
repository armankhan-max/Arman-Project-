import importlib
for _m in ("scenes_a", "scenes_b", "scenes_c", "scenes_d"):
    try:
        importlib.import_module(_m)
    except ModuleNotFoundError as e:
        if e.name != _m:
            raise
