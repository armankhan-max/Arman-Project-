"""contact sheets: python sheet.py platesdir outprefix a b  (script line range)"""
import sys, os; os.environ['PLATES'] = sys.argv[1]
from engine import *; import edl
import multiprocessing as mp
def one(a):
    i, j = a; sh = edl.E[i][j]
    try: s = render(sh, 1.0, 1.8, {sh.items[0].who: .6} if sh.items and getattr(sh.items[0], 'who', None) else None, t0=i * 1.7)
    except Exception as e: import traceback; print('ERR', i, j, traceback.format_exc().splitlines()[-3:]); s = skia.Surface(W, H)
    im = cv2.resize(s.toarray(colorType=skia.ColorType.kRGBA_8888_ColorType)[..., :3], (384, 216), interpolation=cv2.INTER_AREA); cv2.putText(im, f'{i}.{j}', (6, 20), 0, .6, (255, 255, 0), 2); return im
if __name__ == '__main__':
    a, b = int(sys.argv[3]), int(sys.argv[4]); J = [(i, j) for i in range(a, b) for j in range(len(edl.E[i]))]
    with mp.Pool(3) as p: ims = p.map(one, J)
    C = 6; 
    while len(ims) % C: ims.append(np.zeros((216, 384, 3), 'uint8'))
    cv2.imwrite(sys.argv[2], cv2.cvtColor(np.vstack([np.hstack(ims[k:k + C]) for k in range(0, len(ims), C)]), cv2.COLOR_RGB2BGR), [1, 86])
