import rasterio, numpy as np, os, math
from rasterio.windows import from_bounds
S=os.environ['VIDEO_WORK']
def tile(lat,lon): return f"https://copernicus-dem-30m.s3.amazonaws.com/Copernicus_DSM_COG_10_N{lat:02d}_00_E{lon:03d}_00_DEM/Copernicus_DSM_COG_10_N{lat:02d}_00_E{lon:03d}_00_DEM.tif"
for name,lat,lon,wkm in [('fordow',34.885,50.996,6),('pickaxe',33.705,51.735,6)]:
    d=wkm/2/111; dl=wkm/2/(111*math.cos(math.radians(lat)))
    with rasterio.open(tile(int(lat),int(lon))) as src:
        a=src.read(1,window=from_bounds(lon-dl,lat-d,lon+dl,lat+d,transform=src.transform))
    np.save(f'{S}/assets/dem/{name}.npy',a.astype(np.float32)); print(name,a.shape,a.min(),a.max())
