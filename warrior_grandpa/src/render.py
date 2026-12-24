"""render.py stills <out> t|#shot ...   |  sheet <out.png> a b [k]  |  clip t0 t1 out.mp4 | full <i> <n>"""
import sys, os, subprocess, traceback; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import skia as sk, numpy as np, stage as st, story
st.load(); story.build(); st.compile_(); m = sys.argv[1]
def surf(w=1920): s = sk.Surface(w, w * 9 // 16); c = s.getCanvas(); c.scale(w / 1920, w / 1920); return s, c
def pipe(f0, f1, out, w=1920, crf=17, preset='veryfast'):
    s, c = surf(w); p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgba', '-s', f'{w}x{w * 9 // 16}', '-r', '25', '-i', '-', '-c:v', 'libx264', '-crf', str(crf), '-preset', preset, '-threads', '1', '-pix_fmt', 'yuv420p', out], stdin=subprocess.PIPE)
    for i in range(f0, f1):
        c.save(); st.frame(c, i / 25); c.restore(); p.stdin.write(s.makeImageSnapshot().toarray(colorType=sk.kRGBA_8888_ColorType).tobytes())
        if i % 250 == 0: print(i - f0, '/', f1 - f0, flush=True)
    p.stdin.close(); p.wait()
if m == 'sheet':     # contact sheet: k moments of shots a..b
    out, a, b = sys.argv[2], int(sys.argv[3]), int(sys.argv[4]); ks = [float(x) for x in (sys.argv[5] if len(sys.argv) > 5 else '.6').split(',')]; cols = 5; W = 384; T = [(i, k) for i in range(a, min(b, len(st.SHOTS))) for k in ks]; S = sk.Surface(cols * W, -(-len(T) // cols) * 234); C = S.getCanvas(); C.clear(0xFF222222); f = sk.Font(None, 14)
    for j, (i, k) in enumerate(T):
        q = st.SHOTS[i]; s, c = surf(W * 2)
        try: c.save(); st.frame(c, q['t0'] + (q['t1'] - q['t0']) * k); c.restore()
        except Exception as e: print('ERR', i, q['line'], q['word'], traceback.format_exc().splitlines()[-3:], flush=True)
        x, y = j % cols * W, j // cols * 234; C.drawImageRect(s.makeImageSnapshot(), sk.Rect.MakeXYWH(x, y, W, 216), sk.SamplingOptions(sk.FilterMode.kLinear, sk.MipmapMode.kLinear)); C.drawString(f"{i} {q['line']}:{q['word'] or ''} {q['t1'] - q['t0']:.1f}s @{k}", x + 4, y + 230, f, sk.Paint(Color=0xFFFFFFFF))
    S.makeImageSnapshot().save(out)
elif m == 'stills':
    for a in sys.argv[3:]:
        if a[0] == '#': i, k = (a[1:].split('@') + ['.6'])[:2]; q = st.SHOTS[int(i)]; t = q['t0'] + (q['t1'] - q['t0']) * float(k)
        else: t = float(a)
        s, c = surf(); st.frame(c, t); s.makeImageSnapshot().save(f"{sys.argv[2]}_{a.strip('#').replace('@', '_')}.png")
elif m == 'clip': pipe(int(float(sys.argv[2]) * 25), int(float(sys.argv[3]) * 25), sys.argv[4], 960, 23)
elif m == 'full': i, n = int(sys.argv[2]), int(sys.argv[3]); N = int(st.TOTAL * 25); pipe(N * i // n, N * (i + 1) // n, f'parts/p{i:02d}.mp4')
elif m == 'info': print(len(st.SHOTS), 'shots', st.TOTAL); [print(i, q['line'], q['word'], round(q['t1'] - q['t0'], 2)) for i, q in enumerate(st.SHOTS) if q['t1'] - q['t0'] > 6 or q['t1'] - q['t0'] < .5]
