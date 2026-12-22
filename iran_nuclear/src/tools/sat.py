"""Fetch Sentinel-2 L2A true-colour crops (Copernicus open data) via Earth Search STAC."""
import sys, json, os, math, numpy as np, cv2
from pystac_client import Client
import rasterio
from rasterio.windows import from_bounds
from rasterio.warp import transform_bounds
OUT = os.environ['VIDEO_WORK'] + '/assets/sat'
cat = Client.open('https://earth-search.aws.element84.com/v1')
def fetch(name, lat, lon, wkm, hkm, dates, maxcc=5, n=1):
    dlat = hkm / 2 / 111.0; dlon = wkm / 2 / (111.0 * math.cos(math.radians(lat)))
    bbox = [lon - dlon, lat - dlat, lon + dlon, lat + dlat]
    s = cat.search(collections=['sentinel-2-l2a'], bbox=bbox, datetime=dates, query={'eo:cloud_cover': {'lt': maxcc}}, max_items=40)
    items = sorted(s.items(), key=lambda it: it.properties['eo:cloud_cover'])
    got = 0
    for it in items:
        href = it.assets['visual'].href
        try:
            with rasterio.open(href) as src:
                b = transform_bounds('EPSG:4326', src.crs, *bbox)
                win = from_bounds(*b, transform=src.transform)
                a = src.read(window=win, boundless=True, fill_value=0)
        except Exception as e:
            print('err', e); continue
        img = np.transpose(a, (1, 2, 0))[:, :, ::-1]
        if (img.sum(axis=2) == 0).mean() > 0.02: continue
        date = it.properties['datetime'][:10]
        fn = f'{OUT}/{name}_{date}.png'
        cv2.imwrite(fn, img); print(fn, img.shape, it.properties['eo:cloud_cover'], flush=True)
        got += 1
        if got >= n: break
jobs = json.load(open(sys.argv[1]))
for j in jobs: fetch(**j)
