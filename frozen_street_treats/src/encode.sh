set -e; cd "$VIDEO_WORK"
G="[0:v]split[a][b];[a]trim=end_frame=14247,setpts=PTS-STARTPTS[A];[1:v]setpts=PTS-STARTPTS[B];[b]trim=start_frame=14339,setpts=PTS-STARTPTS[C];[A][B][C]concat=n=3:v=1:a=0,fps=30,format=yuv420p[v]"
C="-c:v libx264 -preset medium -b:v 455k -passlogfile build/p3"
ffmpeg -y -v error -i build/video_noaudio.mp4 -i build/fix205.mp4 -filter_complex "$G" -map "[v]" $C -pass 1 -an -f null /dev/null
ffmpeg -y -v error -i build/video_noaudio.mp4 -i build/fix205.mp4 -i build/audio/mix.wav -filter_complex "$G" -map "[v]" -map 2:a $C -maxrate 2500k -bufsize 5000k -pass 2 -c:a aac -b:a 128k -ar 48000 -movflags +faststart -shortest build/final.mp4
ls -l build/final.mp4; echo ENCODED
