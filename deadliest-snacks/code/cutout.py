import sys, numpy as np, onnxruntime as ort
from PIL import Image, ImageFilter
sess = ort.InferenceSession(sys.argv[1], providers=['CPUExecutionProvider'])
def cut(src, dst):
    im = Image.open(src).convert('RGB'); w, h = im.size
    x = np.asarray(im.resize((320, 320), Image.LANCZOS)).astype(np.float32) / 255
    x = (x - [0.485, 0.456, 0.406]) / [0.229, 0.224, 0.225]
    x = x.transpose(2, 0, 1)[None].astype(np.float32)
    out = sess.run(None, {sess.get_inputs()[0].name: x})[0][0, 0]
    out = (out - out.min()) / (out.max() - out.min() + 1e-8)
    m = Image.fromarray((out * 255).astype(np.uint8)).resize((w, h), Image.LANCZOS)
    m = m.point(lambda v: 0 if v < 60 else (255 if v > 190 else int((v - 60) * 255 / 130)))
    rgba = im.convert('RGBA'); rgba.putalpha(m)
    rgba.crop(rgba.getbbox()).save(dst)
for a in sys.argv[2:]:
    s, d = a.split('=')
    cut(s, d); print('ok', d)
