"""Fetch true-colour Sentinel-2 L2A crops (Copernicus, free & open) via the Earth Search STAC + AWS COGs.
usage: python3 s2fetch.py name lat lon width_km height_km date_from date_to [maxcloud] [res_m]"""
import sys, json, os, urllib.request, numpy as np
import rasterio
from rasterio.windows import from_bounds
from rasterio.enums import Resampling
from pyproj import Transformer
import cv2
os.environ.setdefault('CURL_CA_BUNDLE', '/root/.ccr/ca-bundle.crt')
os.environ.setdefault('GDAL_HTTP_UNSAFESSL', 'NO')
OUT = os.environ.get('VIDEO_WORK') + '/assets/sat'
def search(lat, lon, d0, d1, maxcloud, limit=40):
    body = {"collections": ["sentinel-2-l2a"], "intersects": {"type": "Point", "coordinates": [lon, lat]},
            "datetime": f"{d0}T00:00:00Z/{d1}T23:59:59Z", "limit": limit,
            "query": {"eo:cloud_cover": {"lt": maxcloud}}, "sortby": [{"field": "properties.eo:cloud_cover", "direction": "asc"}]}
    req = urllib.request.Request('https://earth-search.aws.element84.com/v1/search', data=json.dumps(body).encode(),
                                 headers={'Content-Type': 'application/json', 'User-Agent': 'documentary-tool/1.0'})
    return json.load(urllib.request.urlopen(req, timeout=60))['features']
def fetch(name, lat, lon, wkm, hkm, d0, d1, maxcloud=3, res=10, pick=0):
    feats = search(lat, lon, d0, d1, maxcloud)
    if not feats: print('no scenes', name); return None
    f = feats[min(pick, len(feats) - 1)]
    href = f['assets']['visual']['href']
    with rasterio.Env(AWS_NO_SIGN_REQUEST='YES', GDAL_DISABLE_READDIR_ON_OPEN='EMPTY_DIR'):
        with rasterio.open(href) as src:
            tr = Transformer.from_crs('EPSG:4326', src.crs, always_xy=True)
            x, y = tr.transform(lon, lat)
            b = (x - wkm * 500, y - hkm * 500, x + wkm * 500, y + hkm * 500)
            win = from_bounds(*b, src.transform)
            ow, oh = int(wkm * 1000 / res), int(hkm * 1000 / res)
            a = src.read([1, 2, 3], window=win, out_shape=(3, oh, ow), resampling=Resampling.bilinear, boundless=True, fill_value=0)
    im = np.transpose(a, (1, 2, 0))[:, :, ::-1]
    date = f['properties']['datetime'][:10]
    fn = f'{OUT}/{name}.png'
    cv2.imwrite(fn, im)
    meta = {'name': name, 'date': date, 'id': f['id'], 'cloud': f['properties'].get('eo:cloud_cover'), 'lat': lat, 'lon': lon, 'wkm': wkm, 'hkm': hkm, 'res': res}
    json.dump(meta, open(f'{OUT}/{name}.json', 'w'))
    print(name, date, f['id'], im.shape, 'zero%', round(float((im.sum(2) == 0).mean()) * 100, 1), flush=True)
    return meta
if __name__ == '__main__':
    a = sys.argv[1:]
    fetch(a[0], float(a[1]), float(a[2]), float(a[3]), float(a[4]), a[5], a[6], float(a[7]) if len(a) > 7 else 3, float(a[8]) if len(a) > 8 else 10, int(a[9]) if len(a) > 9 else 0)
