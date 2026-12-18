import os, sys, subprocess
os.chdir(os.path.dirname(os.path.abspath(__file__)))
import timing as T
items = [(5, '#1 Lawn darts'), (28, '#2 Gilbert U-238 Atomic Energy Lab'), (49, '#3 Clackers'),
         (66, '#4 Cabbage Patch Snacktime Kids'), (83, '#5 Sky Dancers'), (103, '#6 Magnetix'),
         (123, '#7 Easy-Bake Oven'), (139, '#8 The 2007 lead paint recalls'), (157, '#9 Aqua Dots'),
         (175, '#10 Buckyballs'), (194, '#11 Hoverboards'), (215, '#12 Water beads'),
         (232, 'The lesson')]
def mmss(t): t = int(t); return f'{t // 60}:{t % 60:02d}'
mp4 = sys.argv[1]; out = sys.argv[2]
dur = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', mp4], capture_output=True, text=True).stdout)
name = os.path.basename(mp4)
ch = ['0:00 Intro'] + [f'{mmss(T.line_start(i) - 0.1)} {t}' for i, t in items]
o = f'''# The Most Dangerous Toys Ever Sold

Finished YouTube video: {int(dur) // 60} min {int(dur) % 60} s, 1920×1080, 30 fps, stereo AAC, normalized to −14 LUFS.

| File | What it is |
|---|---|
| `{name}` | The final video. This copy is compressed so it stays under GitHub's 100 MB file limit. |
| `captions_en.srt` | English subtitles you can upload to YouTube. |
| `script.txt` | The full narration script. |
| `CREDITS.md` | Every source and license. Paste the music credit and the CC BY / CC BY-SA photo credits into the YouTube description. |
| `src/` | The production code: shot list (`edl.py`), scenes, cartoons, renderer, audio mix. |

The video asks viewers to like and subscribe at the start ({mmss(T.line_start(4))}) and again in the middle ({mmss(T.line_start(121))}), and once more at the end.

## Chapters (for the YouTube description)
```
''' + '\n'.join(ch) + '''
```

## Music credit (required)
Music by Kevin MacLeod (incompetech.com), licensed under Creative Commons: By Attribution 4.0
http://creativecommons.org/licenses/by/4.0/
'''
open(out, 'w').write(o); print(o)
