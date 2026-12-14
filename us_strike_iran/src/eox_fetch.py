"""EOX Sentinel-2 cloudless 2016 mosaic (CC BY 4.0 -- ONLY the 2016 layer is CC BY; later years are NC).
usage: python3 -I tools/eox_fetch.py NAME LAT_SOUTH LON_WEST LAT_NORTH LON_EAST ZOOM   -> assets/sat/NAME.png
Credit: "Sentinel-2 cloudless - https://s2maps.eu by EOX IT Services GmbH (Contains modified Copernicus Sentinel data 2016)"."""
import math, os, sys, urllib.request
import numpy as np, cv2
S = os.environ['VIDEO_WORK']
def tile(z, x, y):
    u = f'https://tiles.maps.eox.at/wmts/1.0.0/s2cloudless_3857/default/g/{z}/{y}/{x}.jpg'
    r = urllib.request.Request(u, headers={'User-Agent': 'documentary-tool/1.0'})
    return cv2.imdecode(np.frombuffer(urllib.request.urlopen(r, timeout=60).read(), np.uint8), 1)
def deg2px(lat, lon, z):
    n = 2 ** z * 256
    x = (lon + 180) / 360 * n
    y = (1 - math.log(math.tan(math.radians(lat)) + 1 / math.cos(math.radians(lat))) / math.pi) / 2 * n
    return x, y
def mosaic(name, lat0, lon0, lat1, lon1, z):
    x0, y0 = deg2px(lat1, lon0, z); x1, y1 = deg2px(lat0, lon1, z)
    tx0, ty0, tx1, ty1 = int(x0 // 256), int(y0 // 256), int(x1 // 256), int(y1 // 256)
    m = np.vstack([np.hstack([tile(z, tx, ty) for tx in range(tx0, tx1 + 1)]) for ty in range(ty0, ty1 + 1)])
    m = m[int(y0 - ty0 * 256):int(y1 - ty0 * 256), int(x0 - tx0 * 256):int(x1 - tx0 * 256)]
    os.makedirs(f'{S}/assets/sat', exist_ok=True)
    cv2.imwrite(f'{S}/assets/sat/{name}.png', m); print(name, m.shape)
if __name__ == '__main__':
    a = sys.argv[1:]
    mosaic(a[0], float(a[1]), float(a[2]), float(a[3]), float(a[4]), int(a[5]))
