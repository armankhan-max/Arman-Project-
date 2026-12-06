"""Real imagery backgrounds.

* Sentinel-2 cloudless 2016 by EOX IT Services (CC BY 4.0, contains modified Copernicus Sentinel data 2016)
  -> credit in the description: "Sentinel-2 cloudless - https://s2maps.eu by EOX IT Services GmbH
     (Contains modified Copernicus Sentinel data 2016)"
* NASA Black Marble night lights via NASA GIBS (public domain)

Usage: python sat.py <out_dir> name=lat,lon,zoom[,src] ...   (src = s2 | night)
"""
import io
import math
import os
import sys
import time
import urllib.request

import numpy as np
from PIL import Image, ImageEnhance

UA = {"User-Agent": "documentary-renderer/1.0"}
S2 = "https://tiles.maps.eox.at/wmts/1.0.0/s2cloudless_3857/default/g/{z}/{y}/{x}.jpg"
NIGHT = ("https://gibs.earthdata.nasa.gov/wmts/epsg3857/best/VIIRS_Black_Marble/default/2016-01-01/"
         "GoogleMapsCompatible_Level8/{z}/{y}/{x}.png")
CACHE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "models", "tilecache")


def deg2px(lat, lon, z):
    n = 256 * 2 ** z
    x = (lon + 180) / 360 * n
    y = (1 - math.asinh(math.tan(math.radians(lat))) / math.pi) / 2 * n
    return x, y


def tile(src, z, x, y):
    os.makedirs(CACHE, exist_ok=True)
    fn = os.path.join(CACHE, f"{src}_{z}_{x}_{y}")
    if os.path.exists(fn):
        return Image.open(fn).convert("RGB")
    url = (S2 if src == "s2" else NIGHT).format(z=z, x=x, y=y)
    for k in range(5):
        try:
            data = urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=30).read()
            open(fn, "wb").write(data)
            return Image.open(io.BytesIO(data)).convert("RGB")
        except Exception as e:  # noqa
            time.sleep(1 + k)
    return Image.new("RGB", (256, 256), (10, 12, 16))


def grab(lat, lon, z, W=2400, H=1350, src="s2"):
    cx, cy = deg2px(lat, lon, z)
    x0, y0 = cx - W / 2, cy - H / 2
    tx0, ty0 = int(x0 // 256), int(y0 // 256)
    tx1, ty1 = int((x0 + W) // 256), int((y0 + H) // 256)
    canvas = Image.new("RGB", ((tx1 - tx0 + 1) * 256, (ty1 - ty0 + 1) * 256))
    for ty in range(ty0, ty1 + 1):
        for tx in range(tx0, tx1 + 1):
            canvas.paste(tile(src, z, tx % (2 ** z), ty), ((tx - tx0) * 256, (ty - ty0) * 256))
    ox, oy = int(x0 - tx0 * 256), int(y0 - ty0 * 256)
    return canvas.crop((ox, oy, ox + W, oy + H))


def grade(img, src):
    """Documentary grade: desaturate, darken, cool shadows."""
    if src == "night":
        a = np.asarray(img).astype(np.float32) / 255
        a = np.clip(a * 1.15, 0, 1) ** 1.1
        return Image.fromarray((a * 255).astype(np.uint8))
    a = np.asarray(img).astype(np.float32) / 255
    W3 = np.array([0.3, 0.59, 0.11], np.float32)
    lum = a @ W3
    a = lum[..., None] + (a - lum[..., None]) * 0.5            # desaturate
    lo, hi = np.percentile(lum, 0.5), np.percentile(lum, 99.7)
    span = max(hi - lo, 0.55)                                   # never over-stretch flat deserts
    nl = np.clip((lum - lo) / span, 0, 1)
    m = max(min(nl.mean(), 0.95), 0.05)
    nl = nl ** (np.log(0.29) / np.log(m)) * 0.92                # mean -> ~0.29
    a = a * (nl / np.maximum(lum, 1e-3))[..., None]             # luminance-only tone map
    a[..., 2] = a[..., 2] * 1.03 + 0.012
    return Image.fromarray((np.clip(a, 0, 1) * 255).astype(np.uint8))


def main():
    out = sys.argv[1]
    os.makedirs(out, exist_ok=True)
    for spec in sys.argv[2:]:
        name, rest = spec.split("=")
        p = rest.split(",")
        lat, lon, z = float(p[0]), float(p[1]), int(p[2])
        src = p[3] if len(p) > 3 else "s2"
        img = grade(grab(lat, lon, z, src=src), src)
        if name.endswith("_bw"):
            img = ImageEnhance.Contrast(img.convert("L").convert("RGB")).enhance(1.25)
        img.save(os.path.join(out, f"{name}.jpg"), quality=92)
        print("saved", name, flush=True)


if __name__ == "__main__":
    main()
