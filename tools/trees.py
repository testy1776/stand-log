"""Builds trees/x-y.webp: Iowa tree heights for the planner's scent zones.

Source: "Version 2 High Resolution Canopy Height Maps (CHMv2)", Meta and World Resources Institute, 2026.
Source imagery (c) 2016 Vantor. CC BY 4.0. Read from the 10 m mean and p95 derivatives in the
dataforgood-fb-data bucket, simplified here to 4 height steps. That bucket sends no CORS header, so a
phone browser can't read it directly; hence these copies.

Each file is a web-mercator zoom-11 tile, 1024 px across (about 14 m per pixel in Iowa).
Gray 0/85/170/255 = no trees / 4-9 m / 9-16 m / over 16 m.

    pip install rasterio pillow numpy && python tools/trees.py trees
"""
import math, os, sys
from multiprocessing import Pool

import numpy as np
import rasterio
from PIL import Image
from rasterio.windows import Window

URL = '/vsicurl/https://dataforgood-fb-data.s3.amazonaws.com/forests/v2/global/dinov3_global_chm_v2_ml3_10m_{}/chm/{}.tif'
NORTH_WEST, SOUTH_EAST = (43.51, -96.65), (40.37, -90.13)
OUT = sys.argv[1] if len(sys.argv) > 1 else 'trees'
os.environ.setdefault('GDAL_DISABLE_READDIR_ON_OPEN', 'EMPTY_DIR')
os.environ.setdefault('GDAL_HTTP_MAX_RETRY', '4')
opened = {}


def tile_xy(lat, lon, n=2 ** 11):
    return int((lon + 180) / 360 * n), int((1 - math.asinh(math.tan(math.radians(lat))) / math.pi) / 2 * n)


def source(stat, x, y):
    key = ''.join(str(((x >> i) & 1) + 2 * ((y >> i) & 1)) for i in range(6, -1, -1))
    if (stat, key) not in opened:
        opened[stat, key] = rasterio.open(URL.format(stat, key))
    return opened[stat, key]


def build(xy):
    x, y = xy
    path = f'{OUT}/{x}-{y}.webp'
    if os.path.exists(path):
        return
    window, stats = Window((x % 16) * 2048, (y % 16) * 2048, 2048, 2048), {}
    for stat in ('mean', 'p95'):
        d = source(stat, x // 16, y // 16).read(1, window=window)
        stats[stat] = np.where(d == 255, 0, d).astype(np.float32).reshape(1024, 2, 1024, 2)
    height = np.where(stats['mean'].mean((1, 3)) >= 1.5, stats['p95'].max((1, 3)), 0)
    steps = np.digitize(height, [4, 9, 16]).astype(np.uint8) * 85
    Image.fromarray(steps).convert('RGB').save(path + '.part', 'WEBP', lossless=True, quality=90, method=5)
    os.rename(path + '.part', path)


if __name__ == '__main__':
    os.makedirs(OUT, exist_ok=True)
    (x0, y0), (x1, y1) = tile_xy(*NORTH_WEST), tile_xy(*SOUTH_EAST)
    with Pool(5) as pool:
        for _ in pool.imap_unordered(build, [(x, y) for y in range(y0, y1 + 1) for x in range(x0, x1 + 1)], 4):
            pass
