"""Turns the compact files in studio/ into the PNG and WAV files that the engine reads. Safe to run again."""
import glob,os,subprocess,cv2
from concurrent.futures import ThreadPoolExecutor as T
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'studio'))
def pic(f):
    o=os.path.splitext(f)[0]+'.png'
    if not os.path.exists(o): cv2.imwrite(o,cv2.imread(f,-1),[cv2.IMWRITE_PNG_COMPRESSION,3])
def snd(f):
    o=f[:-4]+'.wav'
    if not os.path.exists(o): subprocess.run(['ffmpeg','-v','error','-y','-i',f,'-c:a','pcm_s16le',o+'.tmp.wav'],check=True); os.replace(o+'.tmp.wav',o)
with T(4) as ex: list(ex.map(pic,glob.glob('plates/*.jpg')+glob.glob('plates/*.webp'))); list(ex.map(snd,glob.glob('sfx/*.ogg')+glob.glob('music/*.ogg')))
print('studio unpacked')
