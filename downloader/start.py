"""Sets everything up the first time, then starts the site and opens it in the browser."""
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
BIN = os.path.join(HERE, ".venv", "Scripts" if os.name == "nt" else "bin")
PYTHON = os.path.join(BIN, "python.exe" if os.name == "nt" else "python")


def ready():
    check = "import flask, yt_dlp, yt_dlp_ejs, imageio_ffmpeg"
    return os.path.exists(PYTHON) and subprocess.run([PYTHON, "-c", check], capture_output=True).returncode == 0


def main():
    if sys.version_info < (3, 10):
        sys.exit("\n  Your Python is too old. Install the newest one from https://www.python.org/downloads/\n")
    first = not ready()
    print("\n  First start: installing. This can take a few minutes..." if first else "\n  Checking for updates...", flush=True)
    if first:
        subprocess.run([sys.executable, "-m", "venv", "--clear", os.path.join(HERE, ".venv")], check=True)
    subprocess.run([PYTHON, "-m", "pip", "install", "-q", "-U", "--disable-pip-version-check",
                    "-r", os.path.join(HERE, "requirements.txt")])
    if not ready():
        sys.exit("\n  Install failed. Check your internet connection and start again.\n")
    env = os.environ | {"PATH": BIN + os.pathsep + os.environ.get("PATH", ""), "OPEN_BROWSER": os.environ.get("OPEN_BROWSER", "1")}
    sys.exit(subprocess.run([PYTHON, os.path.join(HERE, "app.py")], env=env).returncode)


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        pass
