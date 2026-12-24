#!/bin/sh
# Mac / Linux: sh start.sh
cd "$(dirname "$0")" || exit 1
[ -d .venv ] || python3 -m venv .venv
.venv/bin/pip install -q -U -r requirements.txt && PATH="$PWD/.venv/bin:$PATH" .venv/bin/python app.py
