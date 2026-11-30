"""Parallel renderer: python render.py OUT_DIR [workers]
Renders all frames with skia, pipes them into x264 segments, then muxes the
synthesized soundtrack into the final MP4."""
import os
import subprocess
import sys
import time
import numpy as np
from multiprocessing import Process

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from timeline import TOTAL_TIME, FPS, W, H  # noqa: E402


def worker(idx, f0, f1, out_dir, poses_path):
    import skia
    import scene
    arr = np.load(poses_path)
    R = scene.Renderer(arr)
    seg = os.path.join(out_dir, 'seg_%02d.mp4' % idx)
    cmd = ['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgba', '-s', '%dx%d' % (W, H),
           '-r', str(FPS), '-i', '-', '-c:v', 'libx264', '-preset', 'fast', '-crf', '17', '-threads', '2',
           '-pix_fmt', 'yuv420p', '-g', '60', '-bf', '2', seg]
    p = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    t0 = time.time()
    for f in range(f0, f1):
        s = R.frame(f / FPS)
        a = s.makeImageSnapshot().toarray(colorType=skia.kRGBA_8888_ColorType)
        p.stdin.write(a.tobytes())
        if (f - f0) % 300 == 0:
            el = time.time() - t0
            print('[w%d] %d/%d  %.1fs' % (idx, f - f0, f1 - f0, el), flush=True)
    p.stdin.close()
    p.wait()
    print('[w%d] done %.1fs' % (idx, time.time() - t0), flush=True)


def main():
    out_dir = sys.argv[1]
    nw = int(sys.argv[2]) if len(sys.argv) > 2 else 4
    os.makedirs(out_dir, exist_ok=True)
    poses_path = os.path.join(out_dir, 'poses.npy')
    if not os.path.exists(poses_path):
        import character as CHR
        np.save(poses_path, CHR.simulate())
    wav = os.path.join(out_dir, 'soundtrack.wav')
    if not os.path.exists(wav):
        import audio
        audio.main(wav)
    nf = int(TOTAL_TIME * FPS)
    # gameplay frames are slower than cards: interleave-free equal split is fine
    bounds = [round(nf * i / nw) for i in range(nw + 1)]
    procs = [Process(target=worker, args=(i, bounds[i], bounds[i + 1], out_dir, poses_path)) for i in range(nw)]
    for p in procs:
        p.start()
    for p in procs:
        p.join()
    lst = os.path.join(out_dir, 'segs.txt')
    with open(lst, 'w') as fh:
        for i in range(nw):
            fh.write("file '%s'\n" % os.path.join(out_dir, 'seg_%02d.mp4' % i))
    final = os.path.join(out_dir, 'senior_cardio_warmup_FULL.mp4')
    subprocess.check_call(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'concat', '-safe', '0', '-i', lst, '-i', wav,
                           '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k',
                           '-shortest', '-movflags', '+faststart', final])
    print('FINAL', final)


if __name__ == '__main__':
    main()
