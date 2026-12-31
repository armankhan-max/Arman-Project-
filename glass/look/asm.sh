cd /tmp/claude-0/s/185612084532/scratchpad/fin; set -e
python3 - <<'P'
import subprocess
from concurrent.futures import ThreadPoolExecutor as T
W=[3110,3848,3060,5654,9963,3065,8042]
c=lambda i:int(subprocess.run(['ffprobe','-v','error','-select_streams','v','-count_packets','-show_entries','stream=nb_read_packets','-of','csv=p=0',f'{i}.ts'],capture_output=True,text=True).stdout.split()[-1].strip(','))
F=['p1','p2','p3','h4','t4','h5','t5','p6','h7','t7']; G=list(T(4).map(c,F)); d=dict(zip(F,G)); print(d,sum(G))
Q=[d['p1'],d['p2'],d['p3'],d['h4']+d['t4'],d['h5']+d['t5'],d['p6'],d['h7']+d['t7']]; assert Q==W and sum(G)==36742,Q
open('all.txt','w').write(''.join(f"file '{f}.ts'\nduration {n/24:.6f}\n" for f,n in zip(F,G)))
P
ffmpeg -v error -y -f concat -safe 0 -i all.txt -i /root/cartoon/films/full/full.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 160k -movflags +faststart -video_track_timescale 12288 new.mp4
ffprobe -v error -show_entries stream=codec_type,nb_frames,duration,color_space,avg_frame_rate:format=size,duration -of compact new.mp4
