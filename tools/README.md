# How to make the daily Shorts

1. Install: `apt-get install -y espeak-ng` and `pip install kokoro-onnx soundfile --break-system-packages`
2. Download voice model into `models/` (run from repo root's parent working dir):
   - https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/kokoro-v1.0.onnx
   - https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/voices-v1.0.bin
3. Write a new `content.py` (same structure: 3 videos x 6 scenes; `tts` in Devanagari Hindi-Urdu, on-screen text in Roman Urdu; voice hm_omega, lang "hi").
4. Run `python3 make.py` next to `content.py` and `models/` -> outputs in `out/`.
5. Copy outputs into `videos/YYYY-MM-DD/`, add topics to `topics.md`, commit and push.

## v2 (2026-12-01): photo styles
- `make.py` now has 9 photo styles (fullbleed, split, countdown, chat, mythfact, polaroid, map, story, quiz) + the old classic template for videos without a "style" key.
- Put Wikimedia Commons photos in `photos/` next to make.py; set `CREDITS` (filename -> "Photo: author / license") in content.py.
- Voice: sentence-by-sentence Kokoro hm_omega (speed 0.95), trimmed clips, pauses, ffmpeg voice polish chain, music mood per video with sidechain ducking, AAC 192k 48 kHz.
- `python3 make.py preview` writes still previews of every scene to prev/.
- Render the 10 videos in 2 parallel processes (`nohup`), ~1 min per video.

## Upload notes (YouTube Studio, built-in browser)
- Title/description via JS `document.execCommand('insertText')` only works when the page has focus: first do a real click on the title box (computer left_click ~ (348,300) in the 800x600 frame).
- YouTube descriptions must not contain `<` or `>` (use →).
- If the Publish button stays disabled ("Saving..."), take a screenshot + wait ~8 s (the hidden pane is throttled), then click #done-button again.
- Video metadata for each day is in videos/<date>/youtube_meta.json (JS can fetch it from the raw URL).

## Pronunciation (2026-12-01)
- Voice stays hm_omega, speed 0.95, same pauses and audio chain (Hamza chose this).
- `LEXICON` in make.py: English/brand words written in Devanagari (ए आई, एक्सेल, चैट जी पी टी, यूट्यूबर्स...) are spoken with English phonemes. In tts you can also write `[English words]` in square brackets. Add new words to LEXICON when they sound wrong.

## Country data (Pakistan + India)
- Preferred: vidIQ `vidiq_channel_analytics` (report audience_geography). If the vidIQ tools are not available in the run, open YouTube Studio Analytics in the built-in browser: https://studio.youtube.com/channel/UCc6-_xURqsfBrxKadj5SkHA/analytics/tab-overview/period-default → "Audience" tab → "Top geographies", and log India's share in topics.md.
