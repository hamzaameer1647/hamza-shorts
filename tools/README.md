# How to make the daily Shorts

1. Install: `apt-get install -y espeak-ng` and `pip install kokoro-onnx soundfile --break-system-packages`
2. Download voice model into `models/` (run from repo root's parent working dir):
   - https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/kokoro-v1.0.onnx
   - https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/voices-v1.0.bin
3. Write a new `content.py` (same structure: 3 videos x 6 scenes; `tts` in Devanagari Hindi-Urdu, on-screen text in Roman Urdu; voice hm_omega, lang "hi").
4. Run `python3 make.py` next to `content.py` and `models/` -> outputs in `out/`.
5. Copy outputs into `videos/YYYY-MM-DD/`, add topics to `topics.md`, commit and push.
