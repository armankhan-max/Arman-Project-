cd /tmp/claude-0/s/074992182571/scratchpad/w/film
python3 - <<'P'
import sys; sys.path.insert(0,'anim')
import stage
ds=stage.load_shots(); E=ds[-1]['f1']; L=[[] for _ in range(4)]
for d in ds: L[min(3,int(d['f0']*4/E))].append(f"file '/tmp/claude-0/s/074992182571/scratchpad/w/film/build/seg/1.0_{d['name']}.mp4'\n")
for i,l in enumerate(L): open(f'build/list{i}.txt','w').write(''.join(l))
open('build/clist.txt','w').write(''.join(f"file 'c{i}.mp4'\n" for i in range(4))); print(len(ds),E/24)
P
for i in 0 1 2 3; do ffmpeg -nostdin -v error -stats -y -f concat -safe 0 -i build/list$i.txt -vf hqdn3d=1.5:1.5:4:4 -c:v libx264 -threads 2 -preset faster -tune animation -aq-mode 3 -crf ${CRF:-20.5} -maxrate 9M -bufsize 18M -pix_fmt yuv420p -g 96 -colorspace bt709 -color_primaries bt709 -color_trc bt709 -an build/c$i.mp4 2> build/log/c$i.log & done; wait
ffmpeg -nostdin -v error -y -f concat -safe 0 -i build/clist.txt -i build/mix.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -shortest -movflags +faststart build/ET_SI_TU_VOYAIS_LE_VRAI_POTENTIEL.mp4
ls -la build/ET_SI_TU_VOYAIS_LE_VRAI_POTENTIEL.mp4
