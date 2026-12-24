"""Paste a YouTube / Instagram link, pick a quality, get the file.

Run:  python app.py   ->  http://localhost:8000
"""
import mimetypes
import os
import re
import shutil
import socket
import tempfile
import threading
import time
import uuid
import webbrowser
from concurrent.futures import ThreadPoolExecutor
from urllib.parse import parse_qs, urlparse

import yt_dlp
from flask import Flask, Response, jsonify, request, send_file

app = Flask(__name__, static_folder="static", static_url_path="/static")

WORK = tempfile.mkdtemp(prefix="downloader_")
KEEP_SECONDS = 30 * 60
QUALITIES = [2160, 1440, 1080, 720, 480, 360, 240, 144]

pool = ThreadPoolExecutor(max_workers=4)
lock = threading.Lock()
lookups = {}  # id -> {"url", "items": [info], "at"}
jobs = {}     # id -> {"state", "percent", "speed", "eta", "file", "error", "at"}


# ---------- link checking ----------

def clean_url(raw):
    """Return a safe single-video link, or raise ValueError with a readable reason."""
    raw = (raw or "").strip()
    found = re.search(r"https?://\S+", raw)  # share sheets often add text around the link
    url = found.group(0) if found else "https://" + raw
    try:
        p = urlparse(url)
        host = (p.hostname or "").lower()
    except ValueError:
        raise ValueError("That doesn't look like a link.")
    for prefix in ("www.", "m.", "music."):
        host = host.removeprefix(prefix)
    path = p.path

    if host == "youtu.be" and len(path) > 1:
        return "https://www.youtube.com/watch?v=" + path.strip("/").split("/")[0]
    if host in ("youtube.com", "youtube-nocookie.com"):
        video = parse_qs(p.query).get("v", [""])[0]
        if path == "/watch" and video:
            return "https://www.youtube.com/watch?v=" + video
        m = re.match(r"^/(?:shorts|live|embed)/([\w-]+)", path)
        if m:
            return "https://www.youtube.com/watch?v=" + m.group(1)
        raise ValueError("Open one video and copy its link. Channels and playlists don't work here.")
    if host == "instagram.com":
        if re.search(r"/(p|reel|reels|tv|share|stories)/[^/]+", path):
            return "https://www.instagram.com" + path
        raise ValueError("Open one reel or post and copy its link. Profile links don't work here.")
    raise ValueError("Only YouTube and Instagram links work here.")


def readable_error(exc):
    text = re.sub(r"\x1b\[[0-9;]*m", "", str(exc))
    low = text.lower()
    if "not a bot" in low or "429" in low or "rate-limit" in low or "login page" in low:
        return ("The site is asking this computer to sign in first. "
                "Set COOKIES_FROM_BROWSER (see README) and try again.")
    if "private" in low or "login" in low or "log in" in low or "sign in" in low:
        return "This video is private or needs a login."
    if "unavailable" in low or "not available" in low or "404" in low:
        return "This video isn't available. It may be deleted or blocked in your country."
    if "no video" in low:
        return "There's no video in this post."
    return "Couldn't get this video. " + text.replace("ERROR: ", "").split(";")[0][:160]


# ---------- yt-dlp ----------

def base_opts():
    opts = {
        "quiet": True,
        "no_warnings": True,
        "noprogress": True,
        "noplaylist": True,
        "playlistend": 10,          # Instagram posts can hold up to several videos
        "socket_timeout": 20,
        "retries": 3,
        "js_runtimes": {"deno": {}, "node": {}},
    }
    if not shutil.which("ffmpeg"):
        import imageio_ffmpeg
        opts["ffmpeg_location"] = imageio_ffmpeg.get_ffmpeg_exe()
    if os.environ.get("COOKIES_FILE"):
        opts["cookiefile"] = os.environ["COOKIES_FILE"]
    elif os.environ.get("COOKIES_FROM_BROWSER"):
        opts["cookiesfrombrowser"] = (os.environ["COOKIES_FROM_BROWSER"],)
    return opts


def short_side(f):
    """1080x1920 reels and 1920x1080 videos are both '1080p'."""
    sides = [s for s in (f.get("width"), f.get("height")) if s]
    return min(sides) if sides else 0


def describe(info):
    formats = info.get("formats") or []
    videos = [f for f in formats if f.get("vcodec") != "none" and short_side(f)]
    audios = [f for f in formats if f.get("acodec") not in (None, "none") and f.get("vcodec") == "none"]
    size = lambda f: f.get("filesize") or f.get("filesize_approx") or 0
    audio_size = max((size(f) for f in audios), default=0)

    options = []
    top = max((short_side(f) for f in videos), default=0)
    floor = 0
    for q in reversed(QUALITIES):
        # a 1078px-wide clip still belongs in the 1080 row
        rows = [f for f in videos if floor < short_side(f) <= q * 1.03]
        floor = q * 1.03
        if not rows:
            continue
        rows.sort(key=lambda f: ((f.get("vcodec") or "").startswith("avc"), size(f)))
        best = rows[-1]
        total = size(best) + (audio_size if size(best) and best.get("acodec") == "none" else 0)
        options.insert(0, {"id": str(q), "size": total})
    if top > QUALITIES[0] * 1.03 or not options:
        options.insert(0, {"id": "best", "size": 0})
    return {
        "title": info.get("title") or "Video",
        "by": info.get("uploader") or info.get("channel") or "",
        "duration": info.get("duration") or 0,
        "options": options,
    }


def fetch_items(url):
    with yt_dlp.YoutubeDL(base_opts()) as y:
        info = y.extract_info(url, download=False)
        entries = info["entries"] if info.get("_type") == "playlist" else [info]
        items = [y.sanitize_info(e, remove_private_keys=True) for e in entries if e]
    items = [i for i in items if any(f.get("vcodec") != "none" for f in i.get("formats") or [])]
    if not items:
        raise ValueError("There's no video in this post.")
    if items[0].get("is_live"):
        raise ValueError("This is live right now. Try again when the stream has ended.")
    return items


def run_job(job_id, lookup, index, choice):
    job = jobs[job_id]
    folder = os.path.join(WORK, job_id)
    os.makedirs(folder)
    parts = {}  # video and audio arrive as separate files; add them up for one bar

    def on_progress(d):
        total = d.get("total_bytes") or d.get("total_bytes_estimate") or 0
        parts[d.get("filename")] = (d.get("downloaded_bytes") or 0, total)
        info = d.get("info_dict") or {}
        expected = max(info.get("filesize_approx") or 0, sum(t for _, t in parts.values()))
        done = sum(b for b, _ in parts.values())
        percent = min(99, 100 * done / expected) if expected else 0
        job.update(state="downloading", percent=max(job["percent"], percent), speed=d.get("speed") or 0)

    def on_post(d):
        if d.get("status") == "started":
            job.update(state="finishing", percent=99)

    opts = base_opts() | {
        "outtmpl": os.path.join(folder, "%(title).120B.%(ext)s"),
        "windowsfilenames": True,
        "concurrent_fragment_downloads": 8,
        "progress_hooks": [on_progress],
        "postprocessor_hooks": [on_post],
    }
    if choice in ("mp3", "m4a"):
        opts["format"] = "ba[ext=m4a]/ba/b" if choice == "m4a" else "ba/b"
        opts["postprocessors"] = [{"key": "FFmpegExtractAudio", "preferredcodec": choice,
                                   "preferredquality": "192"}]
    else:
        opts["format"] = "bv*+ba/b"
        opts["merge_output_format"] = "mp4"
        # H.264 + AAC first: plays on every phone and in every editor
        res = [] if choice == "best" else [f"res:{int(int(choice) * 1.03)}"]
        opts["format_sort"] = [*(res or ["res"]), "vcodec:h264", "acodec:aac"]

    try:
        with yt_dlp.YoutubeDL(opts) as y:
            try:
                # reuse what the lookup already found, so the download starts at once
                y.process_ie_result(dict(lookup["items"][index]), download=True)
            except yt_dlp.utils.DownloadError:
                fresh = fetch_items(lookup["url"])  # media links expire; get new ones once
                y.process_ie_result(dict(fresh[index]), download=True)
        files = [os.path.join(folder, f) for f in os.listdir(folder) if not f.endswith((".part", ".ytdl"))]
        if not files:
            raise RuntimeError("no file was saved")
        job.update(state="ready", percent=100, file=max(files, key=os.path.getsize))
    except Exception as exc:
        app.logger.warning("job failed: %s", exc)
        job.update(state="error", error=readable_error(exc))
        shutil.rmtree(folder, ignore_errors=True)


def tidy():
    while True:
        time.sleep(60)
        old = time.time() - KEEP_SECONDS
        with lock:
            for k in [k for k, v in lookups.items() if v["at"] < old]:
                del lookups[k]
            for k in [k for k, v in jobs.items() if v["at"] < old and v["state"] in ("ready", "error")]:
                del jobs[k]
                shutil.rmtree(os.path.join(WORK, k), ignore_errors=True)


threading.Thread(target=tidy, daemon=True).start()


# ---------- pages ----------

@app.get("/")
def home():
    return app.send_static_file("index.html")


@app.post("/api/lookup")
def api_lookup():
    try:
        url = clean_url((request.get_json(silent=True) or {}).get("url"))
        items = fetch_items(url)
    except ValueError as exc:
        return jsonify(error=str(exc)), 400
    except Exception as exc:
        app.logger.warning("lookup failed: %s", exc)
        return jsonify(error=readable_error(exc)), 502
    key = uuid.uuid4().hex
    with lock:
        lookups[key] = {"url": url, "items": items, "at": time.time()}
    return jsonify(id=key, items=[describe(i) for i in items])


@app.get("/api/thumb/<key>/<int:index>")
def api_thumb(key, index):
    """Instagram refuses to show its pictures on other sites, so pass them through."""
    lookup = lookups.get(key)
    if not lookup or index >= len(lookup["items"]) or not lookup["items"][index].get("thumbnail"):
        return "", 404
    try:
        with yt_dlp.YoutubeDL(base_opts()) as y:
            r = y.urlopen(lookup["items"][index]["thumbnail"])
            kind = r.headers.get("Content-Type", "")
            if not kind.startswith("image/") or "svg" in kind:
                return "", 404
            return Response(r.read(8_000_000), mimetype=kind, headers={"Cache-Control": "max-age=1800"})
    except Exception:
        return "", 404


@app.post("/api/download")
def api_download():
    body = request.get_json(silent=True) or {}
    lookup = lookups.get(body.get("id"))
    index, choice = body.get("item", 0), str(body.get("choice"))
    if not lookup:
        return jsonify(error="This page sat open too long. Paste the link again."), 410
    if not isinstance(index, int) or not 0 <= index < len(lookup["items"]) \
            or choice not in {"best", "mp3", "m4a", *map(str, QUALITIES)}:
        return jsonify(error="Pick one of the options."), 400
    key = uuid.uuid4().hex
    with lock:
        jobs[key] = {"state": "waiting", "percent": 0, "speed": 0, "file": None, "error": None, "at": time.time()}
    pool.submit(run_job, key, lookup, index, choice)
    return jsonify(job=key)


@app.get("/api/job/<key>")
def api_job(key):
    job = jobs.get(key)
    if not job:
        return jsonify(state="error", error="This download has expired. Paste the link again."), 404
    return jsonify({k: job[k] for k in ("state", "percent", "speed", "error")})


@app.get("/api/file/<key>")
def api_file(key):
    job = jobs.get(key)
    if not job or job["state"] != "ready":
        return "This download has expired. Go back and paste the link again.", 404
    return send_file(job["file"], as_attachment=True, download_name=os.path.basename(job["file"]),
                     mimetype=mimetypes.guess_type(job["file"])[0] or "application/octet-stream")


def free_port(host):
    for port in range(8000, 8020):
        with socket.socket() as s:
            if os.name != "nt":
                s.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
            try:
                s.bind((host, port))
                return port
            except OSError:
                continue
    raise SystemExit("No free port between 8000 and 8019. Set PORT to another number.")


def open_when_ready(port):
    """Opening the page before the server is up shows 'refused to connect'."""
    for _ in range(120):
        try:
            socket.create_connection(("127.0.0.1", port), timeout=1).close()
        except OSError:
            time.sleep(0.5)
            continue
        webbrowser.open(f"http://127.0.0.1:{port}")
        return


if __name__ == "__main__":
    host = os.environ.get("HOST", "127.0.0.1")
    port = int(os.environ.get("PORT") or free_port(host))
    print(f"\n  Ready. Open this on the same computer:  http://127.0.0.1:{port}"
          "\n  Keep this window open while you use the site.\n", flush=True)
    if os.environ.get("OPEN_BROWSER") == "1":
        threading.Thread(target=open_when_ready, args=(port,), daemon=True).start()
    app.run(host=host, port=port, threaded=True)
