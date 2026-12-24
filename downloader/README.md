# Video Downloader

Paste a YouTube or Instagram link, pick a quality (144p to 4K, MP3 or M4A), save the file.

## Start it

You need [Python 3.10+](https://www.python.org/downloads/). Everything else installs itself.

- **Windows:** double-click `start.bat`
- **Mac / Linux:** `sh start.sh`

The page opens by itself when it's ready. Keep the black window open while you use it.

## If it says "refused to connect"

The downloader isn't running. The `127.0.0.1` / `localhost` link only works on the computer where
you started it, and only while its window is open. It won't open on a phone or another computer.

## If it says "asking this computer to sign in"

YouTube and Instagram sometimes block visitors who aren't signed in. Use the login from your own browser:

- **Windows:** `set COOKIES_FROM_BROWSER=firefox` and then `start.bat`
- **Mac / Linux:** `COOKIES_FROM_BROWSER=firefox sh start.sh`

`chrome`, `edge`, `brave` and `safari` also work; Firefox is the most reliable on Windows.
You can also point `COOKIES_FILE` at an exported `cookies.txt`. Never commit that file.

## Settings

| Variable | Default | What it does |
|---|---|---|
| `PORT` | first free from `8000` | Port to use |
| `HOST` | `127.0.0.1` | `0.0.0.0` lets phones on your Wi-Fi open it |

## Good to know

- Run it on your own computer. Both sites block most cloud servers, so a hosted copy usually fails.
- If downloads stop working, start it again: the start scripts update yt-dlp each time.
- Files are deleted from the server 30 minutes after the download was requested.
- Only save videos you made or have permission to use. Downloading may break the sites' terms.
