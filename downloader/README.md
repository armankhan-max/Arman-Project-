# Video Downloader

Paste a YouTube or Instagram link, pick a quality (144p to 4K, MP3 or M4A), save the file.

## Start it

You need [Python 3.10+](https://www.python.org/downloads/). Everything else installs itself.

- **Windows:** double-click `start.bat`
- **Mac / Linux:** `sh start.sh`

Then open http://localhost:8000.

## If it says "asking this computer to sign in"

YouTube and Instagram sometimes block visitors who aren't signed in. Use the login from your own browser:

- **Windows:** `set COOKIES_FROM_BROWSER=firefox` and then `start.bat`
- **Mac / Linux:** `COOKIES_FROM_BROWSER=firefox sh start.sh`

`chrome`, `edge`, `brave` and `safari` also work; Firefox is the most reliable on Windows.
You can also point `COOKIES_FILE` at an exported `cookies.txt`. Never commit that file.

## Settings

| Variable | Default | What it does |
|---|---|---|
| `PORT` | `8000` | Port to use |
| `HOST` | `127.0.0.1` | `0.0.0.0` lets phones on your Wi-Fi open it |

## Good to know

- Run it on your own computer. Both sites block most cloud servers, so a hosted copy usually fails.
- If downloads stop working, start it again: the start scripts update yt-dlp each time.
- Files are deleted from the server 30 minutes after the download was requested.
- Only save videos you made or have permission to use. Downloading may break the sites' terms.
