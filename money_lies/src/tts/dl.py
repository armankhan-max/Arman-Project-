from huggingface_hub import snapshot_download as s
for r in ["Qwen/Qwen3-TTS-12Hz-1.7B-VoiceDesign","Qwen/Qwen3-TTS-12Hz-1.7B-Base","Systran/faster-whisper-small.en","Systran/faster-whisper-base.en"]:
    print(r,s(r,max_workers=3),flush=True)
