"""Write captions (.srt) and the YouTube upload pack (title, description with chapters, tags) for an episode.

Usage: python upload_pack.py <episode_dir>
Needs in the script module: TITLE, and optionally DESCRIPTION_INTRO, TAGS, SOURCES.
"""
import glob
import importlib.util
import json
import os
import re
import sys


def ts(t, srt=True):
    h, r = divmod(t, 3600)
    m, s = divmod(r, 60)
    if srt:
        return f"{int(h):02d}:{int(m):02d}:{int(s):02d},{int((s % 1) * 1000):03d}"
    return f"{int(h)}:{int(m):02d}:{int(s):02d}" if h else f"{int(m)}:{int(s):02d}"


def chunk(text, maxw=7):
    words = text.split()
    out, cur = [], []
    for w in words:
        cur.append(w)
        if len(cur) >= maxw or re.search(r"[.?!,;:]$", w) and len(cur) >= 3:
            out.append(" ".join(cur))
            cur = []
    if cur:
        out.append(" ".join(cur))
    return out


def main():
    ep = sys.argv[1]
    path = sorted(glob.glob(os.path.join(ep, "script_*.py")))[0]
    spec = importlib.util.spec_from_file_location("s", path)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    tl = json.load(open(os.path.join(ep, "timeline.json")))
    # captions: split each sentence into short cues, timed by character share
    cues = []
    for b in tl["beats"]:
        for s in b["sents"]:
            parts = chunk(s["text"])
            tot = sum(len(p) for p in parts)
            t = s["start"]
            for p in parts:
                d = (s["end"] - s["start"]) * len(p) / tot
                cues.append((t, t + d, p))
                t += d
    with open(os.path.join(ep, "captions_en.srt"), "w") as fh:
        for i, (a, b, p) in enumerate(cues, 1):
            fh.write(f"{i}\n{ts(a)} --> {ts(b)}\n{p}\n\n")
    # chapters
    chapters = [(0.0, "Cold open: the tablets and the dome")]
    for b, (txt, shot) in zip(tl["beats"], m.BEATS):
        for e in shot["fg"]:
            if e["k"] == "chapter":
                chapters.append((b["start"], e["title"].title()))
    lines = [m.TITLE, "", getattr(m, "DESCRIPTION_INTRO", ""), "", "CHAPTERS"]
    lines += [f"{ts(t, False)} {name}" for t, name in chapters]
    lines += ["", "SOURCES & NOTES"] + [f"- {s}" for s in getattr(m, "SOURCES", [])]
    lines += ["", "IMAGERY & CREDITS",
              "- Satellite: Sentinel-2 cloudless - https://s2maps.eu by EOX IT Services GmbH (Contains modified Copernicus Sentinel data 2016), CC BY 4.0",
              "- Night lights: NASA Black Marble via NASA GIBS (public domain)",
              "- Borders: Natural Earth (public domain)",
              "- 3D reconstructions, graphics, narration and music: original, made for this channel.",
              "- Scenes marked RECONSTRUCTION / ILLUSTRATIVE / SCHEMATIC are not photographs of the real places.",
              "", " ".join("#" + t.replace(" ", "") for t in getattr(m, "HASHTAGS", []))]
    open(os.path.join(ep, "YOUTUBE_UPLOAD.md"), "w").write(
        "# Upload pack\n\n## Title\n" + m.TITLE + "\n\n## Description (paste as is)\n```\n" + "\n".join(lines) +
        "\n```\n\n## Tags\n" + ", ".join(getattr(m, "TAGS", [])) + "\n\n## Thumbnail\nthumbnails/ (A is the main pick; B and C for A/B tests)\n"
        "\n## Captions\ncaptions_en.srt (upload in YouTube Studio > Subtitles)\n")
    print("cues", len(cues), "chapters", len(chapters))


if __name__ == "__main__":
    main()
