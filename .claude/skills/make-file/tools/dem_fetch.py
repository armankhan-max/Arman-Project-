"""Copernicus DEM GLO-30 crop (free & open; credit "Copernicus DEM GLO-30, (c) DLR e.V. 2010-2014 and (c) Airbus 2014-2018
provided under COPERNICUS by the European Union and ESA").
usage: python3 -I tools/dem_fetch.py NAME LAT LON WIDTH_KM HEIGHT_KM   -> assets/dem/NAME.npy (metres, north up)
Use the same centre/extent as the matching s2fetch.py image so terrain scenes line up with the satellite picture."""
import os, sys, math
import numpy as np, rasterio
from rasterio.windows import from_bounds
S = os.environ['VIDEO_WORK']
os.environ.setdefault('CURL_CA_BUNDLE', '/root/.ccr/ca-bundle.crt')
def tile_name(lat, lon):
    ns = 'N' if lat >= 0 else 'S'; ew = 'E' if lon >= 0 else 'W'
    return f'Copernicus_DSM_COG_10_{ns}{abs(math.floor(lat)):02d}_00_{ew}{abs(math.floor(lon)):03d}_00_DEM'
def get(name, lat, lon, wkm, hkm):
    t = tile_name(lat, lon)
    u = f'https://copernicus-dem-30m.s3.amazonaws.com/{t}/{t}.tif'
    with rasterio.Env(AWS_NO_SIGN_REQUEST='YES'):
        with rasterio.open(u) as s:
            dlat = hkm / 111.32 / 2; dlon = wkm / (111.32 * np.cos(np.radians(lat))) / 2
            a = s.read(1, window=from_bounds(lon - dlon, lat - dlat, lon + dlon, lat + dlat, s.transform)).astype(np.float32)
    os.makedirs(f'{S}/assets/dem', exist_ok=True)
    np.save(f'{S}/assets/dem/{name}.npy', a); print(name, a.shape, a.min(), a.max())
if __name__ == '__main__':
    a = sys.argv[1:]
    get(a[0], float(a[1]), float(a[2]), float(a[3]), float(a[4]))
