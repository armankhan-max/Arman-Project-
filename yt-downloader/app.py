"""Video Grabber - download title, description, thumbnail, transcript and
video (144p-1080p, original quality or squeezed to a target size in MB).

Run:  pip install -r requirements.txt  &&  python app.py   ->  http://localhost:8000
Needs ffmpeg installed (the Dockerfile includes it).
"""
import os
import re
import shutil
import subprocess
import tempfile
import urllib.request

from flask import Flask, Response, abort, jsonify, render_template, request, send_file, after_this_request
import yt_dlp

app = Flask(__name__)

HEIGHTS = [144, 240, 360, 480, 720, 1080]
COOKIES = os.environ.get("COOKIES_FILE")  # optional cookies.txt if the host IP gets bot-checked


def ydl_opts(**extra):
    opts = {"quiet": True, "no_warnings": True, "noplaylist": True}
    if COOKIES and os.path.exists(COOKIES):
        opts["cookiefile"] = COOKIES
    opts.update(extra)
    return opts


def get_info(url):
    with yt_dlp.YoutubeDL(ydl_opts()) as ydl:
        return ydl.extract_info(url, download=False)


def safe_name(s, limit=80):
    s = re.sub(r'[\\/:*?"<>|\n\r\t]+', " ", s or "video").strip()
    return (s[:limit] or "video").strip()


def fmt_size(f, duration):
    size = f.get("filesize") or f.get("filesize_approx")
    if not size and f.get("tbr") and duration:
        size = f["tbr"] * 1000 / 8 * duration
    return size or 0


def require_url():
    url = (request.args.get("url") or "").strip()
    if not url.startswith(("http://", "https://")):
        abort(400, "Valid video link do")
    return url


@app.errorhandler(400)
@app.errorhandler(500)
def err(e):
    return jsonify(error=getattr(e, "description", str(e))), getattr(e, "code", 500)


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/api/info")
def api_info():
    url = require_url()
    try:
        info = get_info(url)
    except Exception as e:  # noqa: BLE001
        return jsonify(error=str(e).replace("\x1b", "")[:400]), 400

    duration = info.get("duration") or 0
    formats = info.get("formats") or []
    audio = [f for f in formats if f.get("vcodec") == "none" and f.get("acodec") not in (None, "none")]
    best_audio = max(audio, key=lambda f: f.get("abr") or 0, default=None)
    audio_size = fmt_size(best_audio, duration) if best_audio else 0

    qualities = []
    for h in HEIGHTS:
        cands = [f for f in formats if f.get("height") == h and f.get("vcodec") not in (None, "none")]
        if not cands:
            continue
        # smallest decent stream at this height (prefer h264/mp4 for compatibility)
        cands.sort(key=lambda f: (0 if (f.get("vcodec") or "").startswith("avc") else 1, fmt_size(f, duration)))
        v = cands[0]
        has_audio = v.get("acodec") not in (None, "none")
        size = fmt_size(v, duration) + (0 if has_audio else audio_size)
        qualities.append({"height": h, "size": int(size)})

    subs = sorted(set((info.get("subtitles") or {}).keys()))
    auto = sorted(set((info.get("automatic_captions") or {}).keys()))
    return jsonify(
        title=info.get("title"),
        description=info.get("description") or "",
        thumbnail=info.get("thumbnail"),
        duration=duration,
        uploader=info.get("uploader") or info.get("channel"),
        views=info.get("view_count"),
        qualities=qualities,
        audio_size=int(audio_size),
        subtitles=subs,
        auto_captions=[a for a in auto if len(a) <= 7][:60],
    )


@app.route("/api/text")
def api_text():
    url = require_url()
    info = get_info(url)
    body = f"TITLE:\n{info.get('title')}\n\nCHANNEL: {info.get('uploader')}\nURL: {info.get('webpage_url')}\n\nDESCRIPTION:\n{info.get('description') or ''}\n"
    name = safe_name(info.get("title")) + " - info.txt"
    return Response(body, mimetype="text/plain; charset=utf-8",
                    headers={"Content-Disposition": f"attachment; filename*=UTF-8''{urllib.request.quote(name)}"})


@app.route("/api/thumbnail")
def api_thumbnail():
    url = require_url()
    info = get_info(url)
    thumbs = sorted(info.get("thumbnails") or [], key=lambda t: (t.get("preference") or 0, t.get("width") or 0))
    turl = info.get("thumbnail") or (thumbs[-1]["url"] if thumbs else None)
    if not turl:
        abort(400, "Thumbnail nahi mila")
    req = urllib.request.Request(turl, headers={"User-Agent": "Mozilla/5.0"})
    data = urllib.request.urlopen(req, timeout=30).read()
    ext = "webp" if ".webp" in turl else "jpg"
    name = safe_name(info.get("title")) + f" - thumbnail.{ext}"
    return Response(data, mimetype=f"image/{'webp' if ext == 'webp' else 'jpeg'}",
                    headers={"Content-Disposition": f"attachment; filename*=UTF-8''{urllib.request.quote(name)}"})


def vtt_to_text(raw):
    lines, last = [], None
    for line in raw.splitlines():
        line = line.strip()
        if (not line or line.startswith(("WEBVTT", "Kind:", "Language:", "NOTE")) or "-->" in line
                or line.isdigit()):
            continue
        line = re.sub(r"<[^>]+>", "", line).strip()
        if line and line != last:
            lines.append(line)
            last = line
    return "\n".join(lines)


@app.route("/api/transcript")
def api_transcript():
    url = require_url()
    lang = request.args.get("lang") or "en"
    fmt = request.args.get("format", "txt")
    tmp = tempfile.mkdtemp()
    try:
        opts = ydl_opts(skip_download=True, writesubtitles=True, writeautomaticsub=True,
                        subtitleslangs=[lang], subtitlesformat="vtt/best",
                        outtmpl=os.path.join(tmp, "sub.%(ext)s"))
        with yt_dlp.YoutubeDL(opts) as ydl:
            info = ydl.extract_info(url, download=True)
        files = [f for f in os.listdir(tmp) if f.startswith("sub")]
        if not files:
            abort(400, f"'{lang}' transcript available nahi hai")
        raw = open(os.path.join(tmp, files[0]), encoding="utf-8", errors="ignore").read()
        base = safe_name(info.get("title")) + f" - transcript ({lang})"
        if fmt == "srt" or fmt == "vtt":
            body, name, mime = raw, base + ".vtt", "text/vtt"
        else:
            body, name, mime = vtt_to_text(raw), base + ".txt", "text/plain"
        return Response(body, mimetype=mime + "; charset=utf-8",
                        headers={"Content-Disposition": f"attachment; filename*=UTF-8''{urllib.request.quote(name)}"})
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


@app.route("/api/download")
def api_download():
    url = require_url()
    height = int(request.args.get("height", 720))
    mode = request.args.get("mode", "video")          # video | audio
    target_mb = float(request.args.get("target_mb") or 0)  # 0 = original quality
    tmp = tempfile.mkdtemp()

    @after_this_request
    def cleanup(resp):
        resp.call_on_close(lambda: shutil.rmtree(tmp, ignore_errors=True))
        return resp

    if mode == "audio":
        opts = ydl_opts(format="bestaudio/best", outtmpl=os.path.join(tmp, "a.%(ext)s"),
                        postprocessors=[{"key": "FFmpegExtractAudio", "preferredcodec": "mp3",
                                         "preferredquality": "128" if not target_mb else "64"}])
    else:
        fmt = (f"bestvideo[height<={height}][vcodec^=avc1]+bestaudio[ext=m4a]/"
               f"bestvideo[height<={height}]+bestaudio/best[height<={height}]/best")
        opts = ydl_opts(format=fmt, merge_output_format="mp4", outtmpl=os.path.join(tmp, "v.%(ext)s"))

    with yt_dlp.YoutubeDL(opts) as ydl:
        info = ydl.extract_info(url, download=True)
    out = [os.path.join(tmp, f) for f in os.listdir(tmp) if not f.endswith((".part", ".ytdl"))]
    if not out:
        abort(500, "Download fail hua")
    src = max(out, key=os.path.getsize)
    title = safe_name(info.get("title"))
    duration = info.get("duration") or 0
    if not duration:
        try:
            duration = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration",
                                             "-of", "csv=p=0", src], capture_output=True, text=True).stdout.strip())
        except ValueError:
            duration = 1

    if mode == "audio":
        return send_file(src, as_attachment=True, download_name=f"{title}.mp3")

    # Squeeze to target size if requested and the file is bigger than the target
    if target_mb and os.path.getsize(src) > target_mb * 1024 * 1024:
        audio_k = 64 if target_mb <= 15 else 96
        total_k = target_mb * 8 * 1024 * 0.95 / duration  # kbit/s, 5% container headroom
        video_k = max(int(total_k - audio_k), 60)
        dst = os.path.join(tmp, "small.mp4")
        cmd = ["ffmpeg", "-y", "-i", src, "-vf", f"scale=-2:'min({height},ih)'",
               "-c:v", "libx264", "-preset", "veryfast", "-b:v", f"{video_k}k",
               "-maxrate", f"{int(video_k * 1.2)}k", "-bufsize", f"{video_k * 2}k",
               "-c:a", "aac", "-b:a", f"{audio_k}k", "-movflags", "+faststart", dst]
        subprocess.run(cmd, check=True, capture_output=True)
        src = dst
        title += f" ({height}p ~{int(target_mb)}MB)"
    else:
        title += f" ({height}p)"
    return send_file(src, as_attachment=True, download_name=f"{title}.mp4")


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 8000)), threaded=True)
