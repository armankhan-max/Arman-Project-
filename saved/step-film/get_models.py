from huggingface_hub import snapshot_download as get
for r in ("Qwen/Qwen3-TTS-12Hz-1.7B-VoiceDesign","Qwen/Qwen3-TTS-12Hz-1.7B-Base","Systran/faster-whisper-small.en","speechbrain/spkrec-ecapa-voxceleb"):
    print(r,get(r,max_workers=3),flush=True)
