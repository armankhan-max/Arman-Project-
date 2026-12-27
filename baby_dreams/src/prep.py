"""Per-image prep: 2x upscale (realesr-animevideov3), character mask (isnet-anime), clean background plate, faces."""
import sys, os, json, glob, cv2, numpy as np, torch, torch.nn as nn, torch.nn.functional as F, onnxruntime as ort
W = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
torch.set_num_threads(int(os.environ.get('TH', '4')))


class SR(nn.Module):
    def __init__(s, nf=64, nc=16, up=4):
        super().__init__(); s.up = up; b = [nn.Conv2d(3, nf, 3, 1, 1), nn.PReLU(nf)]
        for _ in range(nc): b += [nn.Conv2d(nf, nf, 3, 1, 1), nn.PReLU(nf)]
        b += [nn.Conv2d(nf, 3 * up * up, 3, 1, 1)]; s.body = nn.ModuleList(b)
    def forward(s, x):
        o = x
        for l in s.body: o = l(o)
        return F.pixel_shuffle(o, s.up) + F.interpolate(x, scale_factor=s.up, mode='nearest')


sr = SR(); sr.load_state_dict(torch.load(W + '/v0.2.5.0_realesr-animevideov3.pth',map_location='cpu')['params']); sr.eval()
so = ort.SessionOptions(); so.intra_op_num_threads = int(os.environ.get('TH', '4'))
seg = ort.InferenceSession(W + '/v0.0.0_isnet-anime.onnx', so)
fd = ort.InferenceSession(W + '/face_detect_v1.4_s_model.onnx', so)


def upscale(im, w=2048):
    x = torch.from_numpy(im[:, :, ::-1].copy()).permute(2, 0, 1)[None].float() / 255
    with torch.inference_mode(), torch.autocast('cpu', torch.bfloat16): y = sr(x).float()
    y = (y[0].clamp(0, 1).permute(1, 2, 0).numpy() * 255).round().astype(np.uint8)[:, :, ::-1]
    return cv2.resize(y, (w, round(w * im.shape[0] / im.shape[1])), interpolation=cv2.INTER_AREA)


def mask(im):
    x = cv2.resize(im[:, :, ::-1], (1024, 1024)).astype(np.float32) / 255
    x = (x - np.array([.485, .456, .406], np.float32)).transpose(2, 0, 1)[None]
    m = seg.run(None, {seg.get_inputs()[0].name: x})[0][0, 0]
    return cv2.resize((m - m.min()) / (m.max() - m.min() + 1e-6), (im.shape[1], im.shape[0]))


def faces(im):
    h, w = im.shape[:2]; s = 640 / max(h, w); r = cv2.resize(im, (round(w * s), round(h * s)))
    p = np.full((640, 640, 3), 114, np.uint8); p[:r.shape[0], :r.shape[1]] = r
    o = fd.run(None, {fd.get_inputs()[0].name: p[:, :, ::-1].astype(np.float32).transpose(2, 0, 1)[None] / 255})[0][0].T
    o = o[o[:, 4] > .3]
    if not len(o): return []
    b = np.c_[o[:, 0] - o[:, 2] / 2, o[:, 1] - o[:, 3] / 2, o[:, 2], o[:, 3]]
    k = cv2.dnn.NMSBoxes(b.tolist(), o[:, 4].tolist(), .3, .5)
    return [[float(v / s) for v in b[i]] + [float(o[i, 4])] for i in np.array(k).flatten()]


def run(k, force=False):
    d = f'{W}/pre/{k}'
    if os.path.exists(d + '/f.json') and not force and os.path.getmtime(d + '/f.json') > os.path.getmtime(f'{W}/img/{k}.png'): return
    os.makedirs(d, exist_ok=True)
    im = cv2.imread(f'{W}/img/{k}.png'); up = upscale(im); m = mask(im)
    unsure = float(((m > .12) & (m < .8)).mean())
    b = (m > .3).astype(np.uint8); b = cv2.morphologyEx(b, cv2.MORPH_CLOSE, np.ones((7, 7), np.uint8))
    n, lab, st, _ = cv2.connectedComponentsWithStats(b)
    for i in range(1, n):
        if st[i, 4] < 1500: b[lab == i] = 0
    n, lab, st, _ = cv2.connectedComponentsWithStats(1 - b)
    for i in range(1, n):
        if st[i, 4] < 2500: b[lab == i] = 1
    if unsure > .16: b[:] = 0
    m = cv2.GaussianBlur(b.astype(np.float32), (0, 0), 1.2)
    mb = (m > .3).astype(np.uint8); cov = float(mb.mean())
    # plate: fill hole from the outside in, at low res (only slivers are ever revealed)
    hole = cv2.dilate(mb, np.ones((9, 9), np.uint8))
    sm = cv2.resize(im, (512, 288), interpolation=cv2.INTER_AREA); hs = cv2.resize(hole, (512, 288), interpolation=cv2.INTER_NEAREST)
    pl = cv2.inpaint(sm, hs * 255, 4, cv2.INPAINT_TELEA) if .01 < cov < .9 else sm
    H, WW = up.shape[:2]; pl = cv2.resize(pl, (WW, H), interpolation=cv2.INTER_CUBIC)
    a = cv2.GaussianBlur(cv2.resize(hole.astype(np.float32), (WW, H)), (0, 0), 3)[..., None]
    bg = (up * (1 - a) + pl * a).astype(np.uint8)
    mu = cv2.resize(m, (WW, H), interpolation=cv2.INTER_CUBIC); mu = np.clip((mu - .25) / .5, 0, 1)
    fg = np.dstack([up, (mu * 255).astype(np.uint8)])
    cv2.imwrite(d + '/full.jpg', up, [1, 94]); cv2.imwrite(d + '/bg.jpg', bg, [1, 92]); cv2.imwrite(d + '/fg.png', fg, [16, 2])
    json.dump({'cov': cov, 'faces': faces(im)}, open(d + '/f.json', 'w'))


if __name__ == '__main__':
    ks = sys.argv[1:] or sorted(os.path.basename(f)[:-4] for f in glob.glob(W + '/img/s*.png'))
    for k in ks: run(k, bool(sys.argv[1:]))
