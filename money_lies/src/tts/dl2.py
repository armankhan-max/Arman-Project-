from huggingface_hub import snapshot_download as s
H="Age Gender Recording_Quality Authenticity Monotone_vs._Expressive Warm_vs._Cold Soft_vs._Harsh High-Pitched_vs._Low-Pitched Arousal Valence Serious_vs._Humorous Vulnerable_vs._Emotionally_Detached Confident_vs._Hesitant Sadness Fear Amusement Embarrassment Shame Teasing Astonishment_Surprise Distress Relief Elation Affection Fatigue_Exhaustion Background_Noise Anger Submissive_vs._Dominant".split()
print(s("laion/Empathic-Insight-Voice-Small",allow_patterns=[f"model_{h}_best.pth" for h in H],max_workers=3))
print(s("laion/BUD-E-Whisper",ignore_patterns=["*.pt"]))
print(s("speechbrain/spkrec-ecapa-voxceleb"))
print(s("mkrausio/EmoWhisper-AnS-Small-v0.1",ignore_patterns=["*.pt"]))
