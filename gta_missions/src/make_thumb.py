"""Render the YouTube thumbnail (text: BANNED) from the toon_thumb scene."""
import sys, os
sys.path.insert(0, os.environ['VIDEO_WORK'] + '/tools/vr')
import skia, cv2
from core import *
import toons_gta as TG
class X: words = []; words_all = []
surf = skia.Surface(W, H); c = surf.getCanvas()
c.clear(C('#000')); TG.toon_thumb(c, 3.0, 3.5, {'still': True, 'layout': 'books'}, X())
a = cv2.cvtColor(surf.toarray(colorType=skia.kRGBA_8888_ColorType), cv2.COLOR_RGBA2BGR)
out = sys.argv[1]
cv2.imwrite(f'{out}/thumbnail_1920x1080.png', a)
cv2.imwrite(f'{out}/thumbnail_1280x720.jpg', cv2.resize(a, (1280, 720), interpolation=cv2.INTER_AREA), [cv2.IMWRITE_JPEG_QUALITY, 92])
