# Video Grabber

Paste a video link and download:
- Title + description (.txt) and thumbnail
- Transcript (.txt) or subtitles (.vtt), in any available language
- Video with sound (MP4) at 144p to 1080p in original quality
- Smaller files: 8 / 15 / 30 / 50 / 80 / 150 MB presets, or a custom size in MB (re-encoded with ffmpeg)
- MP3 audio

## Run on your PC (most reliable)
```
pip install -r requirements.txt     # and install ffmpeg
python app.py                       # open http://localhost:8000
```

## Put it online (free)
Render.com → New → Blueprint → choose this repo (it reads `render.yaml`), or deploy the `Dockerfile` on Railway/Fly.
If the host gets "Sign in to confirm you're not a bot", export your browser cookies to `cookies.txt` and set the `COOKIES_FILE` env var to its path.
