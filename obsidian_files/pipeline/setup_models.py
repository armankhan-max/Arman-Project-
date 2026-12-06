"""Download the channel voice model and map data into pipeline/models/ (run once per machine).

python setup_models.py
"""
import os
import shutil
import urllib.request

import numpy as np
from huggingface_hub import hf_hub_download

M = os.path.join(os.path.dirname(os.path.abspath(__file__)), "models")
os.makedirs(M, exist_ok=True)
REPO = "onnx-community/Kokoro-82M-v1.0-ONNX"
shutil.copy(hf_hub_download(REPO, "onnx/model.onnx"), os.path.join(M, "model.onnx"))
voices = {}
for v in ["am_michael", "bm_george", "am_fenrir", "bm_lewis"]:
    voices[v] = np.fromfile(hf_hub_download(REPO, f"voices/{v}.bin"), dtype=np.float32).reshape(-1, 1, 256)
np.savez(os.path.join(M, "voices.npz"), **voices)
url = "https://raw.githubusercontent.com/nvkelso/natural-earth-vector/master/geojson/ne_10m_admin_0_countries.geojson"
urllib.request.urlretrieve(url, os.path.join(M, "ne10.geojson"))
print("models ready in", M)
