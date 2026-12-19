import subprocess, numpy as np, json, os, functools
from core import W, H, FPS, S, arr_to_img

@functools.lru_cache(None)
def probe(path):
    r = subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'v:0', '-show_entries',
                        'stream=width,height,duration,r_frame_rate', '-of', 'json', path], capture_output=True, text=True).stdout
    st = json.loads(r)['streams'][0]
    num, den = st['r_frame_rate'].split('/')
    return int(st['width']), int(st['height']), float(st.get('duration', 0)), float(num) / float(den)

def clip_path(cid):
    if isinstance(cid, str) and ('/' in cid): return cid
    return f'{S}/assets/mk/{cid}.mp4'

GRADES = {
    None: '',
    'bw': ',hue=s=0,eq=contrast=1.08',
    'vintage': ',colorchannelmixer=.393:.769:.189:0:.349:.686:.168:0:.272:.534:.131,eq=contrast=1.05:brightness=-0.02',
    'dark': ',eq=brightness=-0.10:saturation=0.75',
    'cold': ',colorbalance=bs=0.12:bm=0.05:rh=-0.05,eq=saturation=0.8',
    'warm': ',colorbalance=rs=0.08:rm=0.05:bh=-0.05,eq=saturation=1.05',
    'red': ',colorbalance=rs=0.25:gs=-0.05:bs=-0.05,eq=saturation=0.7:brightness=-0.06',
    'desat': ',eq=saturation=0.55:contrast=1.05',
}

class Reader:
    """sequential frame reader for one shot. size=(w,h) output, cover-cropped."""
    def __init__(self, cid, start, dur, size=(W, H), speed=1.0, grade=None, hflip=False, crop=None):
        path = clip_path(cid)
        vw, vh, vd, vfps = probe(path)
        self.size = size
        need = dur * speed
        if start + need > vd - 0.05:
            # try earlier start, then slow down
            start = max(0.0, vd - 0.05 - need)
            if start + need > vd - 0.05:
                speed = max(0.35, (vd - 0.1) / dur)
                start = 0.0
        self.speed = speed
        ow, oh = size
        vf = []
        if crop:
            x, y, w, h = crop
            vf.append(f'crop=iw*{w}:ih*{h}:iw*{x}:ih*{y}')
        vf.append(f'scale={ow}:{oh}:force_original_aspect_ratio=increase:flags=bicubic')
        vf.append(f'crop={ow}:{oh}')
        if hflip: vf.append('hflip')
        vfs = ','.join(vf) + GRADES.get(grade, '')
        if abs(speed - 1.0) > 0.01:
            vfs = f'setpts=PTS/{speed},' + vfs
        vfs += f',fps={FPS}'
        cmd = ['ffmpeg', '-v', 'error', '-ss', f'{start:.3f}', '-i', path, '-t', f'{need + 0.5:.3f}',
               '-vf', vfs, '-pix_fmt', 'rgba', '-f', 'rawvideo', '-']
        self.p = subprocess.Popen(cmd, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL, bufsize=ow * oh * 4 * 2)
        self.last = None
        self.nbytes = ow * oh * 4
        self.n = 0

    def next(self):
        b = self.p.stdout.read(self.nbytes) if self.p else b''
        if len(b) == self.nbytes:
            a = np.frombuffer(b, np.uint8).reshape(self.size[1], self.size[0], 4)
            self.last = arr_to_img(a)
        elif self.last is None:
            a = np.zeros((self.size[1], self.size[0], 4), np.uint8); a[..., 3] = 255
            self.last = arr_to_img(a)
        self.n += 1
        return self.last

    def close(self):
        if self.p:
            try:
                self.p.stdout.close(); self.p.kill(); self.p.wait()
            except Exception:
                pass
            self.p = None
