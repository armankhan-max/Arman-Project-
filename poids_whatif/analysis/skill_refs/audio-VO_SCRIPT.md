# VO_SCRIPT: narration of the reference short (70.2 s)

Source: reference audio → faster-whisper **medium** (CPU int8), word timestamps (`words_hi.json`).
The narration is **Hindi** (language detection 0.99 "hi"), not English. A forced-English pass only
produced a rough translation (`words.json`), so the script below is Hindi.
Line starts are whisper word starts snapped to a VAD of the demucs vocal stem. Line ends come from the same VAD,
because whisper stretches each segment's last word into the pause that follows.
The Hindi has been corrected by hand from the raw ASR (raw ASR kept in `words_hi.json`). Numbers are written out
in words for the TTS. Lines marked * involved a judgement call on what was said, so check them by ear.

| # | start | end | shots | Hindi (VO text) | English gloss |
|---|---|---|---|---|---|
| 1 | 0.04 | 4.93 | 01–03 | चार सौ पाउंड स्टील, पृथ्वी की सर्वश्रेष्ठ खेल अकादमी का सबसे ताकतवर इंसान, और आपकी गर्दन। | 400 lb of steel, the strongest man of Earth's best sports academy, and your neck. |
| 2 | 9.89 | 11.81 | 07 | आपकी कलाई पर बंधी पट्टी का वज़न एक हज़ार पाउंड है। | The band strapped to your wrist weighs 1000 lb. |
| 3 | 12.53 | 16.18 | 09 | इंसान द्वारा ज़मीन से उठाया गया सबसे भारी बारबेल भी इससे थोड़ा ही ज़्यादा था। | The heaviest barbell ever deadlifted was only a little more. |
| 4 | 19.84 | 21.55 | 12–16 | आपने दस सालों से ऐसी चार पट्टियाँ पहनी हैं। | You've worn four such bands for ten years. |
| 5 | 24.07 | 25.02 | 19 | ये मेरे गुरु के लिए हैं। | These are for my Guru. |
| 6 | 26.21 | 28.15 | 21–23 | तीन हफ़्ते पहले यही स्टेडियम आप पर हँस रहा था। | Three weeks ago this stadium was laughing at you. |
| 7 | 29.40 | 30.35 | 23–24 | सौ मीटर की दौड़। | The 100 m race. |
| 8* | 30.40 | 33.30 | 24 | बाकियों में सबसे धीमा धावक इसे ग्यारह सेकंड में पूरा करता है। | The slowest of the rest runs it in 11 s. |
| 9* | 33.38 | 34.98 | 24–25 | आपको इकतालीस सेकंड लगते हैं। | You take 41 s (matches the "41" board, shot 25). |
| 10* | 35.45 | 38.15 | 26 | आप चार हज़ार पाउंड का वज़न ढो रहे हैं, जो एक कार के वज़न के बराबर है। | You carry 4000 lb, the weight of a car. |
| 11 | 39.08 | 40.10 | 26 | यहाँ किसी को ये बात नहीं पता है। | Nobody here knows this. |
| 12* | 41.72 | 43.26 | 28–29 | आपके हाथ मुड़ने से पहले रॉड मुड़ जाती है। | The bar bends before your arms do. |
| 13 | 43.88 | 48.12 | 30–32 | चार सौ बारह छात्र हैं, और लगातार तीसरे साल आप चार सौ बारहवें स्थान पर हैं। | 412 students; third year running you're 412th. |
| 14 | 49.49 | 50.87 | 34–35 | यहाँ चार लोग सब कुछ जीतते हैं। | Here four people win everything. |
| 15 | 51.23 | 52.60 | 35 | और वे चारों आपकी ओर आ रहे हैं। | And all four are coming towards you. |
| 16* | 53.29 | 56.04 | 37–40 | स्प्रिंटर बंदूक की आवाज़ के ग्यारह बटा सौ सेकंड बाद अपने ब्लॉक से निकलता है। | The sprinter leaves the blocks 11/100 s after the gun (board: 0.110). |
| 17* | 56.49 | 58.97 | 41 | दस से कम होने पर नियम पुस्तिका इसे गलत शुरुआत मानती है। | Under ten, the rulebook calls it a false start. |
| 18 | 59.15 | 61.07 | 42 | ये कहते हैं, कोई इंसान इतनी तेज़ी से प्रतिक्रिया नहीं दे सकता। | They say no human can react that fast. |
| 19 | 61.47 | 64.36 | 43–45 | भाला फेंकने वाला अपना भाला अंतिम रेखा के भी पार फेंक देता है। | The javelin thrower throws past the final line. |
| 20 | 65.41 | 67.27 | 48–50 | किसी ने लंबे वाले को कभी हारते नहीं देखा। | No one has ever seen the tall one lose. |
| 21 | 67.29 | 70.00 | 50–52 | और गोल्ड बोर्ड की हर लाइन पर उस विशालकाय का नाम है। | And every line of the gold board has the giant's name. |

Silent stretches with no narration: 4.9–9.9 (shots 03–07), 16.2–19.8 (09–12), 21.6–24.1 (16–18) and 25.0–26.2 (19–20).

## vo.wav
`build_vo.py` uses edge-tts voice **en-US-AndrewMultilingualNeural** reading the Hindi text, at pitch +6 Hz.
Each line is generated on its own and placed at its start time. The fit works in three steps. First, edge-tts `rate`
is set between +13 % and +60 % to bring the line near its slot; the reference narrator speaks fast. Second, ffmpeg
`atempo` fine-tunes within 0.97–1.15. Third, any remaining gap is padded. A line may run up to 0.35 s into the
pause after it, but never into the next line. The per-line numbers are in `vo_fit_log.json`.
Voice comparison (`voice_tests/`, `voice_compare.py`, `voice_asr.py`) against the reference narrator (F0 137 Hz):
- Andrew-Multilingual: F0 117 Hz, MFCC distance 55 (the closest timbre), whisper intelligibility 0.73.
- Brian-Multilingual: F0 132 Hz, MFCC distance 68, intelligibility 0.76.
- hi-IN-Madhur: F0 107 Hz, MFCC distance 80, intelligibility 0.77.
To switch voices, run `.venv\Scripts\python.exe build_vo.py hi-IN-MadhurNeural +10Hz`.
