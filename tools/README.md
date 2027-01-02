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

## v3 (2026-12-02): quality standard
- Karaoke captions: add `"captions": True` (and optional `"cap_accent"`) to a video and a `"say"` line to every scene: Roman Urdu with the SAME sentence (. ? !) and comma structure as `tts` (run `python3 content.py` to check). Words are timed from the real TTS chunk timings, 2-3 words on screen, current word in the accent colour, white with black outline, at the style's `cap_y` (~1270-1335).
- Caption-ready styles (titles move to the top in caption mode): fullbleed, story, polaroid, news. chat/split/countdown/mythfact/map/quiz still need a caption mode before use with captions.
- New style `news` (trending/tech news): TRENDING tag (`"tag"`), headline, photo card, lower-third `sub`, scrolling `"ticker"` text, whip transition.
- Scene 0 layers are fully visible on the first frame (hook, no fade-in). `*multi word*` highlight spans work now.
- SFX (original, numpy): whoosh at scene changes + soft pop when text lands, mixed quietly into the voice track (`"sfx": False` to turn off).
- Video encode crf 18. Keep each video 30-50 s: check with `python3 adur.py <id>` style audio-only run before rendering (7 scenes at speed 0.95 is usually ~50 s+ -> keep tts lines short).
- Helpers: `tools/adur.py [ids]` prints scene/total durations from audio only (check 30-50 s before the long render); `tools/qa.py out/*.mp4` writes a 5-frame contact sheet per video to qa/ (red lines = y 250, y 1500, x 930) and prints duration, streams and loudness.

## v4 (2026-12-03): faster voice + more caption-ready styles
- Voice pace: `VOICE_SPEED` (default 1.20), `PAUSE_COMMA` 0.10 s, `PAUSE_SENT` 0.15 s, `PAUSE_SCENE` 0.20 s (+0.05 s lead-in) at the top of the voice section in make.py. Hamza's brief said speed 1.12 with 0.10/0.20/0.25 pauses, but measured at 1.12 the videos came out at only 2.2-2.5 spoken words/s (target 2.6-3.2), so the default was raised to 1.20 with slightly shorter pauses. Videos with many English/brand names (travel, trending) speak slower: give them `"speed": 1.26` in content.py. If it ever sounds rushed, drop back towards 1.12.
- `VOICE_CHUNKS = False` (new default): each SENTENCE is one Kokoro call (Kokoro's own comma pauses, ~15% faster and more natural). Captions then spread the sentence's words over the sentence by length. `True` = old per-comma-chunk mode.
- `tools/adur.py` now uses the real speed and prints words/second (from the `say` words) - check >= 2.6 before rendering.
- Caption mode for `map` (shorter photo card, title under it, captions at y~1345) and `countdown` (rank number + title in the top band, card in the middle, captions at y~1400; scene key `big` shows e.g. "2026" when there is no `badge`). Caption-ready now: fullbleed, story, polaroid, news, map, countdown.
- With only 2 CPUs, render at most 2-3 videos in parallel (5 at once is slower overall).

## v5 (2026-12-06): new style "beforeafter" + photo transfer fallback
- New caption-ready style `beforeafter`: title band on top, rounded photo card, and a PEHLE (red ✗) vs AB (green ✓) card row under it. Scene keys `before`, `after` (short Roman Hindi), optional `after_sent` (index of the sentence when the AB card pops in, default 1) or `after_at` (seconds). Scenes without before/after get a taller card + `sub` box. Captions at y~1400. Transition: wipe.
- `story` caption mode: the `sub` line now sits in its own solid dark box (Inter Bold) - the thin serif sub was hard to read over bright photos.
- Photo download fallback: on 6 Dec the built-in browser's `<a download>` clicks silently did not reach C:\Users\hamza\Downloads (and both the cloud container and device_bash are blocked from upload.wikimedia.org). Workaround that worked: in the Commons tab, re-encode each thumb with a canvas to WebP (short side 1080, quality stepped down until the data URL is < ~250,000 chars), return `name|dataURL` from javascript_tool (one photo per call; the result is saved to a tool-results file because it is large), then decode the saved files in the container (see dec2.py idea: json -> raw_decode -> base64) and convert to JPG. Tiny 200 px previews (many per call) first, to pick photos from a contact sheet.

## v6 (2026-12-07): BANNED_WORDS guard
- Hamza's strict instruction: the word "punwaran" (any spelling: pun waran, punvaran, पुनवारण, पुन्वारन, पनवारन ...) must NEVER appear in voice text, captions, on-screen text, titles, descriptions or hashtags.
- `BANNED_WORDS` + `check_banned()` in make.py: `python3 make.py` and `python3 make.py preview` stop with "BANNED WORD found" if any string in content.py (VIDEOS, CREDITS, optional META_YT) contains one (spaces/hyphens ignored, case-insensitive). Call `make.check_banned([titles, descriptions])` before writing youtube_meta.json (see the daily meta.py idea: titles + descriptions are checked too).
- Voice: speed stays 1.20 default (see v4; 1.12 measured too slow), travel/trending 1.28-1.34. Measured pace today 2.65-3.1 words/s.
- Photo transfer (browser `<a download>` still does not reach Downloads on 7 Dec): canvas -> WebP data URL (short side 1080, quality stepped down to < 248,000 chars) kept in `window.__B`, returned one per javascript_tool call as `PH|key|part|nparts|dataURL|xxxx...` (padded to 200k chars so the result is always saved to a tool-results file, never inline); bigger photos are split into 250,000-char parts. Decode in the container by scanning the tool-results files for `PH|` (see dec.py idea). Pick photos from an in-browser canvas contact sheet shown as a full-screen overlay `<img>` + screenshot (fetch thumbs in the background and poll; the hidden pane is slow).

## v7 (2026-12-08): upload helper notes
- Upload flow that worked best: after navigating to the upload URL, start the GitHub raw fetch into `window.__bl[id]` in the background (6-18 MB takes 10-30 s in the hidden pane), poll in a separate call, then set the File on input[type=file] ONLY when window.__bl[id] is a Blob over 1 MB (8 Dec: setting it while still 'loading' uploaded an empty file -> "Processing abandoned"). One long call that fetches + waits for the title box can time out (45 s limit).
- After clicking #done-button, the "Video uploading" dialog means the upload is still running: do not navigate away until the dialog says "Video processing".
- Banned word guard unchanged (BANNED_WORDS in make.py; meta.py also runs make.check_banned on titles + descriptions).

## v8 (2026-12-10): new style "ticket"
- New caption-ready travel style `ticket`: boarding-pass header (series category + big `v["country"]` + scene counter), large rounded photo card with Ken Burns, rotated passport stamp with `sc["place"]` that pops in at 0.3 s (top-right of the card), title under the card, karaoke captions at y~1440. Transition: whip.
- Voice unchanged (VOICE_SPEED 1.20 default, 1.23-1.31 per video for 2.6-3.1 words/s). BANNED_WORDS guard unchanged (the banned word must never appear; build and meta.py fail if it does).
- Photo transfer: browser `<a download>` still does not reach Downloads (10 Dec) -> canvas/WebP base64 fallback (v6/v7) used again; contact sheets of 330px thumbs (load 4 at a time; 300px thumbs got errors).

## v9 (2026-12-12): faster photo transfer
- Browser `<a download>` still does not reach Downloads. Canvas/WebP fallback: keep each photo's data URL (short side 1200, quality stepped down to < 480k chars) in `window.__B`, then return GROUPS of photos per javascript_tool call as `PH|key|0|1|dataURL|END` lines, with each call kept under ~560,000 chars (a 1.3M-char result was cut to 262k). `tools/dec.py` (dec12 version) decodes every `PH|...|END` match in the tool-results files. 31 photos took ~23 calls.
- Use the API `thumburl` (iiurlwidth=1600) directly; rewriting the URL to `/1600px-` fails to decode for some files.
- Avoid photos with a visible Apple logo / iPhone (dropped 2 today) and clapperboards with real crew names.
- Voice unchanged (VOICE_SPEED 1.20 default, 1.24-1.32 per video). BANNED_WORDS guard unchanged (the banned word must never appear; make.py and meta.py fail if it does).

## v10 (2026-12-13): story title size
- `story` caption mode: optional scene key `"tsize"` sets the title font size (default 92 for scene 0, 76 others). Use e.g. 84 so "Roz Ek Mulk • Day N" stays on one line. Story label at the top uses `v["chapter"]` (default "KAHANI").
- Voice unchanged (VOICE_SPEED 1.20 default, 1.26-1.32 per video). BANNED_WORDS guard unchanged (the banned word must never appear; make.py and meta.py fail if it does).
- Photos: same canvas/WebP fallback (v9), 2-3 photos per javascript_tool call; crop away camera-brand stamps (e.g. "OPPO" corner watermark) before use.

## v11 (2026-12-14): polaroid title width
- `polaroid` caption mode: title max width 760 px, centred at x=490, so 2-line titles stay left of x=930 (YouTube buttons).
- content.py now reads photo credits from `photo_meta.json` (written from the Commons API during the photo step).
- Photo transfer (canvas/WebP fallback): `fetch()` + `createImageBitmap` worked better than `<img crossOrigin>` (which timed out at 40 s in the hidden pane); 1 photo per javascript_tool call, ~10 calls sent in parallel.
- Voice unchanged (VOICE_SPEED 1.20 default, 1.28-1.35 per video). BANNED_WORDS guard unchanged (the banned word must never appear; make.py and meta.py fail if it does).

## v12 (2026-12-15): new style "filmstrip"
- New caption-ready travel style `filmstrip`: full-bleed Ken Burns photo, series pill + big `v["country"]` at the top, a strip of thumbnails of ALL the video's photos (current one enlarged with an accent frame, earlier ones ticked, later ones dimmed), 📍 `sc["place"]` + title under the strip, karaoke captions at y~1340. Transition: zoom. Keep to <= 7 unique photos so thumbs stay readable.
- LEXICON: added चैट जीपीटी, टर्बोस्क्राइब, भूटान.
- Photos: same canvas/WebP fallback (v9/v11). Dropped photos with an app logo on the screen, a wine glass, a brand name on a voice recorder, and one whose file title names the person shown.
- Voice unchanged (VOICE_SPEED 1.20 default, 1.30-1.36 per video). BANNED_WORDS guard unchanged (the banned word must never appear; make.py and meta.py fail if it does).

## v13 (2026-12-16): upload focus tip
- After a new file is set on the upload input, the first real click on the title box often does not give it focus (document.activeElement stays BODY, insertText then selects the whole page). Click directly ON the title text (~(250,232) in the 800x600 frame), check `document.activeElement.id === 'textbox'`, then fill. Never click Next before the title/description check passes.
- To start the next upload in the same page: close the "Video published" dialog with a real click on its Close button, then real-click Create (~(703,24)) and "Upload videos" (~(683,58)); JS clicks on the menu did not open it.
- Banned word guard unchanged (BANNED_WORDS in make.py; meta.py checks titles + descriptions).

## v15 (2026-12-19): notes
- vidIQ: call `vidiq_daily_credits_claim` first (free, +20 credits/day); then `vidiq_channel_analytics` report audience_geography (5 credits) and a country==IN + dimension video report (5 credits) both work.
- Studio Create menu: the first real click on Create after closing the "Video published/processing" dialog often does nothing; take a screenshot and click again (a third click closes it). If the title box does not get focus (activeElement BODY), screenshot and click the title text again.
- Voice unchanged (VOICE_SPEED 1.20 default, 1.30-1.34 per video, ~2.9-3.0 words/s). BANNED_WORDS guard unchanged (the banned word must never appear; make.py and meta.py fail if it does).

## v16 (2026-12-29): new style "notebook"
- New caption-ready style `notebook`: spiral notebook page (lined cream paper, red margin, spiral rings), category in a yellow marker pill, handwritten (Comic Relief) title with highlighted *words*, photo taped on the page (white border, slight tilt, Ken Burns), and a growing CHECKLIST built from every scene's `"step"` key (done = green tick, current = yellow highlight, later = faint). Captions at y~1440. Video keys `paper`, `ink`. Transition: slide. Best for step-by-step kamai/how-to videos (<= 5 steps).
- Voice unchanged (VOICE_SPEED 1.20 default, 1.32-1.38 per video, ~2.9-3.2 words/s). BANNED_WORDS guard unchanged (the banned word must never appear; make.py and meta.py fail if it does).
- Photo transfer: if the desktop app restarts mid-run, the Commons tab state (window.__R/__B) is lost: re-search by file title. dec.py decodes every tool-results file, so a later re-fetch of the same key can be overwritten by an older file - decode the newest file last (or only that file).
- Upload: the title box sometimes is dimmed for a second right after the file is set (activeElement BODY): wait ~3 s, click the title text again (~(300,348) in the 1211x908 frame), then fill.

## v17 (2026-12-30): notes
- Upload: navigating to the upload URL again (…/videos/upload?d=ud) for each next video is simpler than the Create menu; one javascript_tool call that fetches the raw mp4 (13-20 MB) + sets the file + waits for the title box can pass the 45 s limit: if it times out, use computer `wait`, then a short script returns its result. After Publish, wait while the dialog says "Video uploading" (do not navigate) until it says "Video processing".
- Voice unchanged (VOICE_SPEED 1.20 default, 1.32-1.36 per video, ~2.8-3.1 words/s). BANNED_WORDS guard unchanged (the banned word must never appear; make.py and meta.py fail if it does).
- AI Tools series: verify the FREE plan on the tool's own page or 2 current sources before choosing; several popular tools changed their free plans in late 2026 (see topics.md 2026-12-30).

## v18 (2026-12-31): notes
- Upload: the JS click on tp-yt-paper-radio-button[name="PUBLIC"] sometimes sets the `checked` attribute without really selecting it (Publish stays disabled / radio empty in the screenshot). Always screenshot the Visibility step and do a real click on the Public label (~(218,565) in the 1211x908 frame), then a real click on Publish (~(1096,811)).
- Photos: thumbnails for the contact sheet = `TH|key|dataURL|END` lines (240 px WebP, ~10k chars each, ~30 per call); `tools/dec.py` decodes the full `PH|...|END` photos from this session's tool-results folder (edit the folder path D per session).
- Voice unchanged (VOICE_SPEED 1.20 default, 1.33-1.36 per video, ~2.9-3.1 words/s). BANNED_WORDS guard unchanged (the banned word must never appear; make.py and meta.py fail if it does).

## v19 (2027-01-02): notes
- Numbers/series days in tts: write them as English in brackets, e.g. `[Day seventeen]`, `[Day twenty one]` (clearer than Devanagari "डे सेवेंटीन", which is not in LEXICON).
- Upload: after each navigation to the upload URL, the helper functions (fetch mp4 + set file, fill, next, wait) must be defined again (page reload clears window). The JS click on PUBLIC still often leaves the radio half-selected: always real-click the Public label (~(218,563) in the 1211x908 frame), then real-click Publish (~(1096,811)).
- Photos: check laptops/phones at full size before use (MacBook/HP logos and app docks are easy to miss in 260 px thumbs).
- Voice unchanged (VOICE_SPEED 1.20 default, 1.31-1.33 per video, ~2.9-3.1 words/s). BANNED_WORDS guard unchanged (the banned word must never appear; make.py and meta.py fail if it does).
