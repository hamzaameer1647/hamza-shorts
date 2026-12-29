"""Hamza Ameer Shorts renderer (v2).

Videos WITHOUT a "style" key render with the original emoji/gradient template ("classic").
Videos WITH a "style" key use the photo styles below. Styles:
  fullbleed  - full-screen photo, Ken Burns, bold Anton captions with highlighted *words*
  split      - photo on top, colour panel + growing step checklist below
  countdown  - huge rank number, framed photo card, Archivo Black titles
  chat       - blurred photo, chat bubbles (q = user, a = AI)
  mythfact   - red MYTH half vs green FACT half, round photo in the middle
  polaroid   - paper background, tilted polaroid photo, handwritten caption
  map        - navy travel map grid, route pins, rounded photo card (travel series)
  story      - cinematic letterbox, colour graded photo, subtitles (mini story)
  quiz       - purple quiz board, clue cards, 3-2-1 countdown ring, answer reveal
  news       - (2026-12-02) tech-news desk: TRENDING tag, headline, photo card, lower-third strip, scrolling ticker
  notebook   - (2026-12-29) spiral notebook page, taped photo, handwritten title, growing checklist of scene "step"s
  filmstrip  - (2026-12-15) travel: full-bleed photo, big country name, thumbnail strip of all spots (current framed), place + title
  ticket     - (2026-12-10) travel boarding pass header (v["country"]), photo card, rotated passport stamp with sc["place"], captions
  beforeafter- (2026-12-06) title band, photo card, PEHLE (red) vs AB (green) comparison cards; keys before/after/after_at/after_sent (sentence index when AB pops in)
Karaoke captions: set "captions": True on a video and give every scene "say" (Roman Urdu, same . ? ! , structure as tts).
  Caption-ready layouts: fullbleed, story, polaroid, news, map, countdown (2026-12-03), beforeafter (2026-12-06), ticket (2026-12-10), filmstrip (2026-12-15), notebook (2026-12-29). split/chat/mythfact/quiz still need a caption mode.
Scene keys: title, sub, tts, photo, badge, kb, and per style: q/a, myth/fact, cap, place, kind(clue|timer|answer), hold.
Run: python3 make.py [video_id ...]   (needs content.py, models/, photos/)
"""
import os, sys, subprocess, math, random, re
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import soundfile as sf
import content
from content import VIDEOS

W, H, FPS = 1080, 1920, 30
F = "/usr/share/fonts/truetype/google-fonts/"
OFL = F + "ofl/"
EMOJI = "/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf"
CREDITS = getattr(content, "CREDITS", {})
PHOTO_DIR = getattr(content, "PHOTO_DIR", "photos")

def font(n, s): return ImageFont.truetype(F + n, s)

FONTS = {
    "poppins_b": F + "Poppins-Bold.ttf", "poppins_m": F + "Poppins-Medium.ttf", "poppins_r": F + "Poppins-Regular.ttf",
    "anton": OFL + "anton/Anton-Regular.ttf", "archivo": OFL + "archivoblack/ArchivoBlack-Regular.ttf",
    "fira_black": OFL + "firasans/FiraSans-Black.ttf", "fira_xb": OFL + "firasans/FiraSans-ExtraBold.ttf",
    "fira_m": OFL + "firasans/FiraSans-Medium.ttf", "fira_sb": OFL + "firasans/FiraSans-SemiBold.ttf",
    "comic_b": OFL + "comicrelief/ComicRelief-Bold.ttf", "comic": OFL + "comicrelief/ComicRelief-Regular.ttf",
    "inter_b": "/usr/share/fonts/opentype/inter/Inter-Bold.otf", "inter_m": "/usr/share/fonts/opentype/inter/Inter-Medium.otf",
    "inter_xb": "/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf",
    "crimson_b": OFL + "crimsontext/CrimsonText-Bold.ttf", "crimson_sb": OFL + "crimsontext/CrimsonText-SemiBold.ttf",
    "mont_b": (OFL + "montserrat/Montserrat[wght].ttf", b"Bold"), "mont_xb": (OFL + "montserrat/Montserrat[wght].ttf", b"ExtraBold"),
    "mont_m": (OFL + "montserrat/Montserrat[wght].ttf", b"Medium"),
    "dejavu_b": "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
    "bitter_b": (OFL + "bitter/Bitter[wght].ttf", b"Bold"),
}
_fc = {}
def fnt(key, size):
    k = (key, size)
    if k not in _fc:
        spec = FONTS[key]
        if isinstance(spec, tuple):
            f = ImageFont.truetype(spec[0], size)
            try: f.set_variation_by_name(spec[1])
            except Exception: pass
        else:
            f = ImageFont.truetype(spec, size)
        _fc[k] = f
    return _fc[k]

def emoji_img(ch, size):
    f = ImageFont.truetype(EMOJI, 109)
    im = Image.new("RGBA", (160, 160), (0, 0, 0, 0))
    ImageDraw.Draw(im).text((80, 80), ch, font=f, embedded_color=True, anchor="mm")
    bb = im.getbbox() or (0, 0, 160, 160)
    im = im.crop(bb)
    r = size / max(im.size)
    return im.resize((max(1, int(im.width * r)), max(1, int(im.height * r))), Image.LANCZOS)

# ---------------------------------------------------------------- text helpers
def rich_lines(d, text, f, maxw):
    """Split into lines of (word, highlighted) tokens. *word* = highlighted, \n = forced break."""
    out = []
    for para in text.split("\n"):
        cur, curw = [], ""
        inside = False
        for w in para.split():  # *one or more words* = highlighted span
            st = w.lstrip('"\'(').startswith("*"); en = w.rstrip('"\'),.?!:').endswith("*")
            hl = inside or st or en
            if st and not en: inside = True
            if en: inside = False
            clean = w.replace("*", "")
            t = (curw + " " + clean).strip()
            if d.textlength(t, font=f) <= maxw or not cur:
                cur.append((clean, hl)); curw = t
            else:
                out.append(cur); cur = [(clean, hl)]; curw = clean
        out.append(cur)
    return out

def fit(d, text, key, size, maxw, maxlines, minsize=36):
    while True:
        f = fnt(key, size)
        ls = rich_lines(d, text, f, maxw)
        if len(ls) <= maxlines or size <= minsize: return f, ls
        size -= 4

def draw_rich(d, lines, f, x, y, align="center", fill=(255, 255, 255), hl=(255, 210, 0), stroke=0,
              sfill=(0, 0, 0), lh=None, hlbox=None):
    """Draw lines starting at top y. align center => x is centre. Returns bottom y."""
    lh = lh or int(f.size * 1.18)
    sp = d.textlength(" ", font=f)
    for i, line in enumerate(lines):
        words = [w for w, _ in line]
        tw = d.textlength(" ".join(words), font=f)
        cx = x - tw / 2 if align == "center" else (x - tw if align == "right" else x)
        cy = y + i * lh
        for w, h in line:
            ww = d.textlength(w, font=f)
            if h and hlbox:
                d.rounded_rectangle((cx - 10, cy + lh * 0.06, cx + ww + 10, cy + lh * 0.98), 12, fill=hlbox)
            d.text((cx, cy + lh / 2), w, font=f, fill=(hl if (h and not hlbox) else fill), anchor="lm",
                   stroke_width=stroke, stroke_fill=sfill)
            cx += ww + sp
    return y + lh * len(lines)

def block_h(lines, f, lh=None): return (lh or int(f.size * 1.18)) * len(lines)

def pill(d, text, f, x, y, fill, tfill, pad=28, h=None, align="center", radius=None):
    tw = d.textlength(text, font=f); h = h or int(f.size * 1.75)
    x0 = x - tw / 2 - pad if align == "center" else x
    d.rounded_rectangle((x0, y, x0 + tw + 2 * pad, y + h), radius or h // 2, fill=fill)
    d.text((x0 + pad + tw / 2, y + h / 2), text, font=f, fill=tfill, anchor="mm")
    return x0 + tw + 2 * pad

def credit(d, photo, y=None, x=40, fill=(255, 255, 255, 210), shadow=True):
    c = CREDITS.get(photo)
    if not c: return
    f = fnt("inter_m", 24); y = y or H - 64
    if shadow: d.text((x + 2, y + 2), c, font=f, fill=(0, 0, 0, 180))
    d.text((x, y), c, font=f, fill=fill)

def vgrad(h0, h1, a0, a1, color=(0, 0, 0)):
    """RGBA full-frame layer with vertical alpha ramp between rows h0..h1."""
    a = np.zeros((H, W, 4), np.uint8); a[..., :3] = color
    ramp = np.clip((np.arange(H) - h0) / max(1, (h1 - h0)), 0, 1)
    al = a0 + (a1 - a0) * ramp
    a[..., 3] = (al[:, None] * 255).astype(np.uint8)
    return Image.fromarray(a, "RGBA")

def rounded_mask(w, h, r):
    m = Image.new("L", (w, h), 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, w - 1, h - 1), r, fill=255); return m

# ---------------------------------------------------------------- photos / Ken Burns
_pc = {}
def photo(name):
    if name not in _pc:
        p = os.path.join(PHOTO_DIR, name)
        _pc[name] = Image.open(p).convert("RGB")
    return _pc[name]

KB_MODES = ["in", "left", "out", "right", "up"]
def kb(img, w, h, p, mode="in", amt=0.13):
    iw, ih = img.size
    if iw / ih > w / h: mh, mw = ih, ih * w / h
    else: mw, mh = iw, iw * h / w
    if mode in ("in", "out"):
        z = 1 + amt * (p if mode == "in" else 1 - p)
        ww, hh = mw / z, mh / z
        x0, y0 = (iw - ww) / 2, (ih - hh) / 2
    else:
        z = 1 + amt; ww, hh = mw / z, mh / z
        rx, ry = iw - ww, ih - hh
        q = p if mode in ("left", "up") else 1 - p
        if mode in ("left", "right"): x0, y0 = rx * (0.15 + 0.7 * q), ry / 2
        else: x0, y0 = rx / 2, ry * (0.15 + 0.7 * q)
    return img.resize((w, h), Image.BILINEAR, box=(x0, y0, x0 + ww, y0 + hh))

def grade(img, tint=(255, 170, 90), amt=0.12, contrast=1.08):
    a = np.asarray(img).astype(np.float32)
    a = (a - 128) * contrast + 128
    a = a * (1 - amt) + np.array(tint) * amt
    return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))

# ---------------------------------------------------------------- styles
# each style: fn(v, sc, i, n) -> dict(base=callable(p)->RGBA image, layers=[(RGBA, t0_seconds, anim)], acc=rgb)

def brand_tag(d, x, y, fill=(255, 255, 255), f=None):
    f = f or fnt("poppins_b", 34)
    d.text((x, y), "HAMZA AMEER", font=f, fill=fill, anchor="lm")

def st_fullbleed(v, sc, i, n):
    acc = tuple(v.get("accent", (255, 214, 0)))
    img = photo(sc["photo"]); mode = sc.get("kb", KB_MODES[i % 5])
    top = vgrad(0, 360, 0.55, 0.0); bot = vgrad(700, 1500, 0.0, 0.88)
    def base(p):
        b = kb(img, W, H, p, mode).convert("RGBA")
        b.alpha_composite(top); b.alpha_composite(bot); return b
    L = Image.new("RGBA", (W, H)); d = ImageDraw.Draw(L)
    pill(d, v["category"], fnt("poppins_b", 32), 60, 110, acc + (255,), (15, 15, 15), align="left")
    brand_tag(d, W - 330, 140)
    T = Image.new("RGBA", (W, H)); td = ImageDraw.Draw(T)
    if v.get("captions"):  # caption mode: title at top, karaoke captions own the lower-middle band
        top = vgrad(0, 1000, 0.8, 0.0); bot = vgrad(1050, 1700, 0.0, 0.7)
        y = 270
        if sc.get("badge"):
            td.ellipse((70, y, 180, y + 110), fill=acc + (255,))
            td.text((125, y + 58), sc["badge"], font=fnt("anton", 76), fill=(15, 15, 15), anchor="mm"); y += 130
        f, ls = fit(td, sc["title"].upper(), "anton", 120, 830, 3)
        y = draw_rich(td, ls, f, 75, y, align="left", hl=acc, stroke=4)
        if sc.get("sub"):
            sf_, sl = fit(td, sc["sub"], "poppins_m", 46, 790, 2); sh = block_h(sl, sf_)
            td.rounded_rectangle((60, y + 20, 910, y + 20 + sh + 36), 22, fill=(0, 0, 0, 150))
            draw_rich(td, sl, sf_, 88, y + 38, align="left", fill=(255, 255, 255), hl=acc)
        credit(d, sc["photo"])
        return dict(base=base, layers=[(L, 0, "fade"), (T, 0, "up")], acc=acc, cap_y=1300)
    f, ls = fit(td, sc["title"].upper(), "anton", 132, W - 150, 4)
    th = block_h(ls, f); y = 1330 - th
    if sc.get("badge"):
        td.ellipse((70, y - 150, 190, y - 30), fill=acc + (255,))
        td.text((130, y - 88), sc["badge"], font=fnt("anton", 84), fill=(15, 15, 15), anchor="mm")
    draw_rich(td, ls, f, 75, y, align="left", hl=acc, stroke=4)
    if sc.get("sub"):
        sf_, sl = fit(td, sc["sub"], "poppins_m", 48, W - 200, 2)
        sh = block_h(sl, sf_)
        td.rounded_rectangle((60, 1370, W - 60, 1370 + sh + 40), 22, fill=(0, 0, 0, 150))
        draw_rich(td, sl, sf_, 90, 1390, align="left", fill=(255, 255, 255), hl=acc)
    credit(d, sc["photo"])
    return dict(base=base, layers=[(L, 0, "fade"), (T, 0, "up")], acc=acc)

def st_split(v, sc, i, n):
    acc = tuple(v.get("accent", (255, 196, 61))); bg = tuple(v.get("panel", (18, 28, 48)))
    img = photo(sc["photo"]); mode = sc.get("kb", ["left", "right", "in"][i % 3]); PH = 1100
    panel = Image.new("RGBA", (W, H)); pd = ImageDraw.Draw(panel)
    pd.rounded_rectangle((0, 1020, W, H + 80), 70, fill=bg + (255,))
    for k in range(0, W, 46): pd.line((k, H - 8, k + 22, H - 8), fill=acc + (90,), width=3)
    def base(p):
        b = Image.new("RGBA", (W, H), bg + (255,))
        b.paste(kb(img, W, PH, p, mode), (0, 0)); b.alpha_composite(panel); return b
    L = Image.new("RGBA", (W, H)); d = ImageDraw.Draw(L)
    d.rounded_rectangle((40, 60, 380, 128), 34, fill=(0, 0, 0, 150)); brand_tag(d, 68, 94)
    pill(d, v["category"], fnt("poppins_b", 34), W / 2, 988, acc + (255,), bg)
    credit(d, sc["photo"], y=1060 - 100)
    T = Image.new("RGBA", (W, H)); td = ImageDraw.Draw(T)
    f, ls = fit(td, sc["title"], "poppins_b", 84, W - 140, 3)
    y = draw_rich(td, ls, f, 70, 1100, align="left", hl=acc)
    if sc.get("sub"):
        sf_, sl = fit(td, sc["sub"], "poppins_m", 46, W - 140, 2)
        draw_rich(td, sl, sf_, 70, y + 14, align="left", fill=acc, hl=(255, 255, 255))
    steps = v.get("steps", [])
    Ls = Image.new("RGBA", (W, H)); sd = ImageDraw.Draw(Ls)
    if steps and sc.get("badge"):
        cur = int(sc["badge"]); y0 = 1530; rowh = min(78, 330 // len(steps))
        for k, s in enumerate(steps):
            yy = y0 + k * rowh; done = k + 1 < cur; now = k + 1 == cur
            col = acc if now else ((255, 255, 255, 230) if done else (255, 255, 255, 90))
            sd.ellipse((70, yy, 70 + rowh - 18, yy + rowh - 18), outline=col, width=4, fill=(acc + (255,)) if done or now else None)
            sd.text((70 + (rowh - 18) / 2, yy + (rowh - 18) / 2), "✓" if done else str(k + 1), font=fnt("dejavu_b", 34) if done else fnt("fira_xb", 34),
                    fill=bg if (done or now) else col, anchor="mm")
            sd.text((70 + rowh + 6, yy + (rowh - 18) / 2), s, font=fnt("poppins_b" if now else "poppins_m", 42), fill=col, anchor="lm")
    return dict(base=base, layers=[(L, 0, "fade"), (T, 0, "left"), (Ls, 0.3, "fade")], acc=acc)

def st_countdown(v, sc, i, n):
    if v.get("captions"): return st_countdown_cap(v, sc, i, n)
    acc = tuple(v.get("accent", (255, 64, 129))); bg = tuple(v.get("panel", (20, 20, 30)))
    B = Image.new("RGB", (W, H), bg); bd = ImageDraw.Draw(B, "RGBA")
    for k in range(-H, W + H, 120): bd.line((k, 0, k + H, H), fill=(255, 255, 255, 10), width=40)
    big = sc.get("badge") or sc.get("big", "")
    if big:
        sz = 700
        while bd.textlength(big, font=fnt("archivo", sz)) > W - 100: sz -= 20
        bf = fnt("archivo", sz)
        bd.text((W / 2, 520), big, font=bf, fill=acc + (255,), anchor="mm")
    bd.rounded_rectangle((90, 660, W - 90, 1300), 40, fill=(255, 255, 255, 255))
    img = photo(sc["photo"]); mode = sc.get("kb", ["in", "out"][i % 2]); cw, ch = W - 204, 640 - 24
    m = rounded_mask(cw, ch, 30)
    def base(p):
        b = B.copy(); b.paste(kb(img, cw, ch, p, mode), (102, 672), m); return b.convert("RGBA")
    L = Image.new("RGBA", (W, H)); d = ImageDraw.Draw(L)
    brand_tag(d, 70, 110, f=fnt("archivo", 34))
    pill(d, v["category"], fnt("archivo", 30), W - 70 - d.textlength(v["category"], font=fnt("archivo", 30)) - 56, 80, acc + (255,), bg, align="left")
    credit(d, sc["photo"], y=1312, x=96, fill=(255, 255, 255, 170), shadow=False)
    T = Image.new("RGBA", (W, H)); td = ImageDraw.Draw(T)
    f, ls = fit(td, sc["title"], "archivo", 80, W - 120, 3)
    y = draw_rich(td, ls, f, W / 2, 1370, hl=acc)
    if sc.get("sub"):
        sf_, sl = fit(td, sc["sub"], "poppins_m", 46, W - 160, 2)
        draw_rich(td, sl, sf_, W / 2, y + 16, fill=(220, 220, 230), hl=acc)
    return dict(base=base, layers=[(L, 0, "fade"), (T, 0, "pop")], acc=acc)

def st_countdown_cap(v, sc, i, n):
    """Countdown caption mode (2026-12-03): rank number + title in the top band, framed photo card in the middle,
    karaoke captions under the card (cap_y ~1370). Scenes without "badge" show "big" text (e.g. a year) or no number."""
    acc = tuple(v.get("accent", (255, 64, 129))); bg = tuple(v.get("panel", (20, 20, 30)))
    B = Image.new("RGB", (W, H), bg); bd = ImageDraw.Draw(B, "RGBA")
    for k in range(-H, W + H, 120): bd.line((k, 0, k + H, H), fill=(255, 255, 255, 10), width=40)
    bd.ellipse((-300, 1500, 500, 2300), fill=acc + (40,))
    Y0, CH = 540, 620
    bd.rounded_rectangle((70, Y0 - 12, W - 150 + 12, Y0 + CH + 12), 40, fill=(255, 255, 255, 255))
    img = photo(sc["photo"]); mode = sc.get("kb", ["in", "out", "left", "right"][i % 4]); cw, ch = W - 232, CH
    m = rounded_mask(cw, ch, 30)
    def base(p):
        b = B.copy(); b.paste(kb(img, cw, ch, p, mode), (82, Y0), m); return b.convert("RGBA")
    L = Image.new("RGBA", (W, H)); d = ImageDraw.Draw(L)
    brand_tag(d, 70, 110, f=fnt("archivo", 32))
    cf = fnt("archivo", 28); pill(d, v["category"], cf, W - 150 - d.textlength(v["category"], font=cf) - 56, 84, acc + (255,), bg, align="left")
    credit(d, sc["photo"], y=Y0 + CH - 40, x=100)
    T = Image.new("RGBA", (W, H)); td = ImageDraw.Draw(T)
    big = sc.get("badge") or sc.get("big", ""); x0 = 70
    if big:
        bf = fnt("archivo", 250 if len(big) <= 2 else 170)
        td.text((70, 395), big, font=bf, fill=acc + (255,), anchor="lm", stroke_width=6, stroke_fill=(0, 0, 0))
        x0 = 70 + td.textlength(big, font=bf) + 34
    f, ls = fit(td, sc["title"], "archivo", 76 if big else 84, W - 150 - x0, 3)
    th = block_h(ls, f); draw_rich(td, ls, f, x0, 395 - th / 2, align="left", hl=acc)
    if sc.get("sub"):
        sf_, sl = fit(td, sc["sub"], "poppins_m", 40, W - 240, 1)
        draw_rich(td, sl, sf_, (W - 80) / 2, Y0 + CH + 40, fill=(225, 225, 235), hl=acc)
    return dict(base=base, layers=[(L, 0, "fade"), (T, 0, "pop")], acc=acc, cap_y=1400)

def bubble(d, text, f, x, y, maxw, fill, tfill, side):
    ls = rich_lines(d, text, f, maxw); lh = int(f.size * 1.25)
    tw = max(d.textlength(" ".join(w for w, _ in l), font=f) for l in ls)
    bw, bh = tw + 64, lh * len(ls) + 44
    x0 = x if side == "left" else W - x - bw
    d.rounded_rectangle((x0, y, x0 + bw, y + bh), 36, fill=fill)
    tx = (x0 + 22, y + bh - 6) if side == "left" else (x0 + bw - 22, y + bh - 6)
    d.polygon([tx, (tx[0] + (-30 if side == "left" else 30), y + bh + 22), (tx[0] + (30 if side == "left" else -30), y + bh - 30)], fill=fill)
    draw_rich(d, ls, f, x0 + 32, y + 22, align="left", fill=tfill, hl=tfill, lh=lh)
    return y + bh

def st_chat(v, sc, i, n):
    acc = tuple(v.get("accent", (37, 211, 102)))
    img = photo(sc["photo"]).filter(ImageFilter.GaussianBlur(14)); mode = sc.get("kb", "in")
    dim = Image.new("RGBA", (W, H), (8, 12, 20, 165))
    def base(p):
        b = kb(img, W, H, p, mode, 0.08).convert("RGBA"); b.alpha_composite(dim); return b
    L = Image.new("RGBA", (W, H)); d = ImageDraw.Draw(L)
    d.rectangle((0, 0, W, 210), fill=(17, 27, 33, 245))
    d.ellipse((50, 70, 150, 170), fill=acc + (255,)); d.text((100, 120), "AI", font=fnt("inter_xb", 40), fill=(10, 30, 20), anchor="mm")
    d.text((180, 100), "AI Assistant", font=fnt("inter_b", 44), fill=(255, 255, 255), anchor="lm")
    d.text((180, 150), "online • " + v["category"].lower(), font=fnt("inter_m", 30), fill=acc, anchor="lm")
    d.text((W - 50, 120), "Hamza Ameer", font=fnt("inter_b", 30), fill=(200, 200, 200), anchor="rm")
    credit(d, sc["photo"])
    T = Image.new("RGBA", (W, H)); td = ImageDraw.Draw(T)
    f, ls = fit(td, sc["title"], "inter_xb", 78, W - 140, 3)
    y = draw_rich(td, ls, f, W / 2, 290, hl=acc, stroke=2)
    layers = [(L, 0, "fade"), (T, 0, "up")]
    yb = max(y + 90, 700)
    if sc.get("q"):
        Q = Image.new("RGBA", (W, H)); qd = ImageDraw.Draw(Q)
        yb = bubble(qd, sc["q"], fnt("inter_m", 54), 60, yb, 800, (0, 92, 75, 255), (255, 255, 255), "right") + 60
        layers.append((Q, 0.25, "pop"))
    if sc.get("a"):
        A = Image.new("RGBA", (W, H)); ad = ImageDraw.Draw(A)
        bubble(ad, sc["a"], fnt("inter_m", 54), 60, yb, 840, (255, 255, 255, 255), (20, 20, 20), "left")
        layers.append((A, 1.0, "pop"))
    if sc.get("sub"):
        S = Image.new("RGBA", (W, H)); sd = ImageDraw.Draw(S)
        sf_, sl = fit(sd, sc["sub"], "inter_b", 44, W - 180, 2)
        hh = block_h(sl, sf_); sd.rounded_rectangle((60, 1600 - hh / 2 - 26, W - 60, 1600 + hh / 2 + 26), 30, fill=acc + (235,))
        draw_rich(sd, sl, sf_, W / 2, 1600 - hh / 2, fill=(10, 30, 20), hl=(10, 30, 20))
        layers.append((S, 0.5, "up"))
    return dict(base=base, layers=layers, acc=acc)

def st_mythfact(v, sc, i, n):
    acc = (255, 255, 255); red, green = (198, 40, 40), (46, 125, 50)
    img = photo(sc["photo"])
    if sc.get("myth"):
        B = Image.new("RGB", (W, H)); bd = ImageDraw.Draw(B, "RGBA")
        bd.rectangle((0, 0, W, H // 2), fill=red + (255,)); bd.rectangle((0, H // 2, W, H), fill=green + (255,))
        for k in range(0, W, 60):
            bd.line((k, 0, k - 300, H // 2), fill=(255, 255, 255, 14), width=18)
            bd.line((k, H // 2, k + 300, H), fill=(255, 255, 255, 14), width=18)
        D = 330; m = Image.new("L", (D, D)); ImageDraw.Draw(m).ellipse((0, 0, D - 1, D - 1), fill=255)
        def base(p):
            b = B.copy(); s = kb(img, D, D, p, "in")
            bd2 = ImageDraw.Draw(b); bd2.ellipse((W / 2 - D / 2 - 12, H / 2 - D / 2 - 12, W / 2 + D / 2 + 12, H / 2 + D / 2 + 12), fill=(255, 255, 255))
            b.paste(s, (int(W / 2 - D / 2), int(H / 2 - D / 2)), m); return b.convert("RGBA")
        L = Image.new("RGBA", (W, H)); d = ImageDraw.Draw(L)
        brand_tag(d, 60, 90, f=fnt("fira_black", 34)); d.text((W - 60, 90), v["category"], font=fnt("fira_xb", 32), fill=(255, 255, 255, 220), anchor="rm")
        credit(d, sc["photo"])
        M = Image.new("RGBA", (W, H)); md = ImageDraw.Draw(M)
        e = emoji_img("❌", 80); M.alpha_composite(e, (int(W / 2 - 160), 200))
        md.text((W / 2 + 50, 240), "MYTH", font=fnt("fira_black", 84), fill=(255, 255, 255), anchor="mm")
        f, ls = fit(md, sc["myth"], "fira_black", 70, W - 140, 4)
        draw_rich(md, ls, f, W / 2, 330 + (400 - block_h(ls, f)) / 2, hl=(255, 230, 120), stroke=3, sfill=(90, 0, 0))
        Fc = Image.new("RGBA", (W, H)); fd = ImageDraw.Draw(Fc)
        e = emoji_img("✅", 80); Fc.alpha_composite(e, (int(W / 2 - 160), 1180))
        fd.text((W / 2 + 50, 1220), "FACT", font=fnt("fira_black", 84), fill=(255, 255, 255), anchor="mm")
        f, ls = fit(fd, sc["fact"], "fira_black", 66, W - 140, 4)
        draw_rich(fd, ls, f, W / 2, 1310 + (420 - block_h(ls, f)) / 2, hl=(255, 240, 120), stroke=3, sfill=(0, 60, 0))
        return dict(base=base, layers=[(L, 0, "fade"), (M, 0, "drop"), (Fc, sc.get("fact_at", next((s for s in sc.get("_sent_t", [])[1:]), 1.6)), "up")], acc=(255, 214, 0))
    dim = vgrad(0, H, 0.45, 0.8)
    def base(p):
        b = kb(img, W, H, p, sc.get("kb", "in")).convert("RGBA"); b.alpha_composite(dim); return b
    L = Image.new("RGBA", (W, H)); d = ImageDraw.Draw(L)
    d.rectangle((0, 0, W // 2, 24), fill=red + (255,)); d.rectangle((W // 2, 0, W, 24), fill=green + (255,))
    brand_tag(d, 60, 90, f=fnt("fira_black", 34)); credit(d, sc["photo"])
    T = Image.new("RGBA", (W, H)); td = ImageDraw.Draw(T)
    parts = sc["title"].split("\n", 1)
    f1, l1 = fit(td, parts[0], "fira_black", 96, W - 120, 3)
    y = draw_rich(td, l1, f1, W / 2, 700, fill=(255, 120, 110), stroke=3)
    if len(parts) > 1:
        f2, l2 = fit(td, parts[1], "fira_black", 96, W - 120, 3)
        y = draw_rich(td, l2, f2, W / 2, y + 10, fill=(150, 240, 140), stroke=3)
    if sc.get("sub"):
        sf_, sl = fit(td, sc["sub"], "fira_sb", 48, W - 160, 3)
        draw_rich(td, sl, sf_, W / 2, y + 40, fill=(255, 255, 255))
    return dict(base=base, layers=[(L, 0, "fade"), (T, 0, "pop")], acc=(255, 214, 0))

_paper = {}
def paper(col):
    if col not in _paper:
        rnd = np.random.default_rng(7)
        a = np.ones((H, W, 3), np.float32) * np.array(col)
        a += rnd.normal(0, 6, (H, W, 1))
        for y in range(380, H, 64): a[y:y + 2] -= 14
        _paper[col] = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)).convert("RGBA")
    return _paper[col]

def st_polaroid(v, sc, i, n):
    acc = tuple(v.get("accent", (255, 120, 80))); ink = (34, 34, 40)
    P = paper(tuple(v.get("paper", (244, 236, 222))))
    cm = bool(v.get("captions")); img = photo(sc["photo"]); S = 580 if cm else 800; ang = [-4, 3.5, -2.5, 4.5, -3, 2][i % 6]
    PC = 820 if cm else 1050
    def base(p):
        return P.copy()
    # polaroid
    pol = Image.new("RGBA", (S + 60, S + 220), (255, 255, 255, 255)); pdraw = ImageDraw.Draw(pol)
    pol.paste(kb(img, S, S, 0.5, "in", 0.04), (30, 30))
    cap = sc.get("cap") or ""
    if cap:
        cf, cl = fit(pdraw, cap, "comic_b", 54, S - 20, 2)
        draw_rich(pdraw, cl, cf, (S + 60) / 2, S + 30 + (190 - block_h(cl, cf)) / 2, fill=ink, hl=acc)
    sh = Image.new("RGBA", (pol.width + 80, pol.height + 80), (0, 0, 0, 0))
    ImageDraw.Draw(sh).rectangle((40, 50, pol.width + 40, pol.height + 50), fill=(0, 0, 0, 90))
    sh = sh.filter(ImageFilter.GaussianBlur(16)); sh.alpha_composite(pol, (40, 40))
    sh = sh.rotate(ang, resample=Image.BICUBIC, expand=True)
    Pl = Image.new("RGBA", (W, H)); Pl.alpha_composite(sh, (int(W / 2 - sh.width / 2), int(PC - sh.height / 2)))
    pd = ImageDraw.Draw(Pl); ty = PC - (S + 220) / 2 - 20
    pd.polygon([(W / 2 - 90, ty), (W / 2 + 90, ty - 15), (W / 2 + 95, ty + 40), (W / 2 - 85, ty + 55)], fill=(250, 230, 150, 200))  # tape
    if sc.get("badge"):
        nt = Image.new("RGBA", (170, 170), (255, 225, 80, 255)); nd = ImageDraw.Draw(nt)
        nd.text((85, 85), sc["badge"], font=fnt("comic_b", 110), fill=ink, anchor="mm")
        nt = nt.rotate(-8, expand=True, resample=Image.BICUBIC); Pl.alpha_composite(nt, (40, int(ty) - 40) if cm else (W - 250, 560))
    L = Image.new("RGBA", (W, H)); d = ImageDraw.Draw(L)
    d.text((W / 2, 1820), "~ Hamza Ameer ~", font=fnt("comic_b", 40), fill=ink, anchor="mm")
    d.text((70, 90), v["category"], font=fnt("bitter_b", 34), fill=acc, anchor="lm")
    credit(d, sc["photo"], y=1730, x=70, fill=(90, 90, 90), shadow=False)
    T = Image.new("RGBA", (W, H)); td = ImageDraw.Draw(T)
    if cm:
        f, ls = fit(td, sc["title"], "bitter_b", 70, 760, 2)  # 2026-12-14: narrower so titles stay left of x=930 (YouTube buttons)
        draw_rich(td, ls, f, W / 2 - 50, 250 if len(ls) > 1 else 285, fill=ink, hl=ink, hlbox=acc + (150,))
        if sc.get("sub"):
            sf_, sl = fit(td, sc["sub"], "comic_b", 42, 740, 2)
            draw_rich(td, sl, sf_, W / 2 - 20, 1410, fill=ink, hl=acc)
        return dict(base=base, layers=[(L, 0, "fade"), (Pl, 0, "drop"), (T, 0.1, "fade")], acc=acc, cap_y=1335)
    f, ls = fit(td, sc["title"], "bitter_b", 80, W - 140, 3)
    y0 = 300 - block_h(ls, f) / 2
    draw_rich(td, ls, f, W / 2, y0, fill=ink, hl=ink, hlbox=acc + (150,))
    if sc.get("sub"):
        sf_, sl = fit(td, sc["sub"], "comic_b", 46, W - 160, 2)
        draw_rich(td, sl, sf_, W / 2, 1560, fill=ink, hl=acc)
    return dict(base=base, layers=[(L, 0, "fade"), (Pl, 0, "drop"), (T, 0.1, "fade")], acc=acc)

def st_map(v, sc, i, n):
    acc = tuple(v.get("accent", (255, 190, 70))); bg = (9, 24, 48)
    B = Image.new("RGB", (W, H), bg); bd = ImageDraw.Draw(B, "RGBA")
    for k in range(0, 7):
        bd.arc((-600 + k * 40, -200 + k * 160, W + 600 - k * 40, H + 200 - k * 160), 0, 360, fill=(255, 255, 255, 14), width=2)
    for x in range(0, W, 135): bd.line((x, 0, x, H), fill=(255, 255, 255, 12), width=2)
    rnd = random.Random(hash(v["id"]) % 997)
    pins = [(rnd.randint(120, W - 120), rnd.randint(1690, 1800)) for _ in range(n)]
    pins.sort()
    for a, b in zip(pins, pins[1:]):
        for t in np.linspace(0, 1, 18)[::2]:
            x, y = a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t - math.sin(t * math.pi) * 60
            bd.ellipse((x - 4, y - 4, x + 4, y + 4), fill=(255, 255, 255, 110))
    for k, (x, y) in enumerate(pins):
        r = 18 if k == i else 10
        bd.ellipse((x - r, y - r, x + r, y + r), fill=(acc + (255,)) if k <= i else (255, 255, 255, 80))
    cm = bool(v.get("captions"))  # caption mode (2026-12-03): shorter card, title under it, karaoke band at y~1335
    img = photo(sc["photo"]); mode = sc.get("kb", KB_MODES[i % 5]); cw, ch = W - 120, (600 if cm else 860)
    m = rounded_mask(cw, ch, 44)
    bd.rounded_rectangle((52, 402, W - 52, 402 + ch + 16), 50, fill=(255, 255, 255, 255))
    def base(p):
        b = B.copy(); b.paste(kb(img, cw, ch, p, mode), (60, 410), m); return b.convert("RGBA")
    L = Image.new("RGBA", (W, H)); d = ImageDraw.Draw(L)
    pill(d, v["category"], fnt("mont_xb", 36), W / 2, 110, acc + (255,), bg)
    d.text((W / 2, 230), "HAMZA AMEER • TRAVEL", font=fnt("mont_b", 30), fill=(200, 210, 230), anchor="mm")
    comp = emoji_img("🧭", 70); L.alpha_composite(comp, (W - 130, 205))
    credit(d, sc["photo"], y=(402 + ch - 44) if cm else 1240, x=84)
    T = Image.new("RGBA", (W, H)); td = ImageDraw.Draw(T)
    if sc.get("place"):
        pin = emoji_img("📍", 64); T.alpha_composite(pin, (90, 300))
        td.text((170, 335), sc["place"], font=fnt("mont_xb", 52), fill=(255, 255, 255), anchor="lm")
    if cm:
        f, ls = fit(td, sc["title"], "mont_xb", 70, 800, 2)
        draw_rich(td, ls, f, W / 2 - 40, 1050, hl=acc)
        return dict(base=base, layers=[(L, 0, "fade"), (T, 0, "up")], acc=acc, cap_y=1345)
    f, ls = fit(td, sc["title"], "mont_xb", 76, W - 140, 2)
    y = draw_rich(td, ls, f, W / 2, 1310, hl=acc)
    if sc.get("sub"):
        sf_, sl = fit(td, sc["sub"], "mont_m", 42, W - 160, 2)
        draw_rich(td, sl, sf_, W / 2, y + 6, fill=(245, 215, 160), hl=acc)
    return dict(base=base, layers=[(L, 0, "fade"), (T, 0, "up")], acc=acc)

def st_story(v, sc, i, n):
    acc = tuple(v.get("accent", (232, 190, 110)))
    img = grade(photo(sc["photo"]), tuple(v.get("tint", (255, 170, 90))), 0.14)
    mode = sc.get("kb", ["in", "left", "out", "right"][i % 4]); BAR = 240
    bars = Image.new("RGBA", (W, H)); bd = ImageDraw.Draw(bars)
    bd.rectangle((0, 0, W, BAR), fill=(0, 0, 0, 255)); bd.rectangle((0, H - BAR, W, H), fill=(0, 0, 0, 255))
    vig = vgrad(H - BAR - 600, H - BAR, 0, 0.75)
    def base(p):
        b = Image.new("RGBA", (W, H), (0, 0, 0, 255))
        b.paste(kb(img, W, H - 2 * BAR, p, mode, 0.10), (0, BAR)); b.alpha_composite(vig); b.alpha_composite(bars); return b
    L = Image.new("RGBA", (W, H)); d = ImageDraw.Draw(L)
    lab = f"{v.get('chapter', 'KAHANI')}  •  {i + 1}/{n}"
    d.text((W / 2, 130), " ".join(lab), font=fnt("crimson_sb", 34), fill=acc, anchor="mm")
    d.text((W / 2, H - 120), "Hamza Ameer", font=fnt("crimson_b", 44), fill=(235, 235, 235), anchor="mm")
    credit(d, sc["photo"], y=H - BAR - 50)
    T = Image.new("RGBA", (W, H)); td = ImageDraw.Draw(T)
    if v.get("captions"):
        CX = 475  # keep clear of the right-side YouTube buttons (x > 930)
        f, ls = fit(td, sc["title"], "crimson_b", sc.get("tsize", 92 if i == 0 else 76), 780, 3); hh = block_h(ls, f); y = BAR + 40
        td.rounded_rectangle((40, y - 16, 910, y + hh + 16), 18, fill=(0, 0, 0, 150))
        y = draw_rich(td, ls, f, CX, y, fill=(255, 255, 255), hl=acc)
        if sc.get("sub"):  # 2026-12-06: sub in its own solid dark box (thin serif was hard to read over bright photos)
            sf_, sl = fit(td, sc["sub"], "inter_b", 40, 760, 2, 30); sh = block_h(sl, sf_)
            td.rounded_rectangle((70, y + 30, 880, y + 30 + sh + 28), 16, fill=(0, 0, 0, 205))
            draw_rich(td, sl, sf_, CX, y + 44, fill=(255, 245, 225), hl=acc)
        return dict(base=base, layers=[(L, 0, "fade"), (T, 0.1, "fade")], acc=acc, cap_y=1290)
    big = i == 0
    f, ls = fit(td, sc["title"], "crimson_b", 96 if big else 74, W - 140, 4)
    hh = block_h(ls, f); y = H - BAR - 160 - hh
    if not big:
        td.rounded_rectangle((50, y - 24, W - 50, y + hh + 24), 18, fill=(0, 0, 0, 150))
    draw_rich(td, ls, f, W / 2, y, fill=(255, 255, 255), hl=acc, stroke=2 if big else 0)
    if sc.get("sub"):
        sf_, sl = fit(td, sc["sub"], "crimson_sb", 44, W - 160, 2)
        draw_rich(td, sl, sf_, W / 2, BAR + 40, fill=(255, 245, 225), hl=acc, stroke=2)
    return dict(base=base, layers=[(L, 0, "fade"), (T, 0.15, "fade")], acc=acc)

def st_quiz(v, sc, i, n):
    acc = tuple(v.get("accent", (255, 214, 0))); bg1, bg2 = (40, 10, 80), (90, 20, 140)
    yy = np.linspace(0, 1, H)[:, None, None]; xx = np.linspace(-1, 1, W)[None, :, None]
    t = np.clip(np.sqrt(xx ** 2 + ((yy - 0.45) * 1.8) ** 2), 0, 1)
    arr = np.array(bg2) * (1 - t) + np.array(bg1) * t
    B = Image.fromarray(arr.astype(np.uint8)); bd = ImageDraw.Draw(B, "RGBA")
    rnd = random.Random(i + 3)
    for _ in range(26):
        x, y = rnd.randint(0, W), rnd.randint(0, H); c = rnd.choice([acc, (0, 220, 255), (255, 90, 160)])
        bd.rounded_rectangle((x, y, x + 18, y + 8), 3, fill=c + (110,))
    qo = Image.new("RGBA", (W, H)); qd = ImageDraw.Draw(qo)
    for k in range(5):
        qd.text((rnd.choice([rnd.randint(60, 200), rnd.randint(W - 200, W - 60)]), rnd.randint(300, H - 200)), "?", font=fnt("fira_black", rnd.randint(140, 280)), fill=(255, 255, 255, 22), anchor="mm")
    B = Image.alpha_composite(B.convert("RGBA"), qo).convert("RGB")
    kind = sc.get("kind", "clue"); img = photo(sc["photo"]); dur = sc.get("_dur", 3)
    cw, ch = 900, 520; m = rounded_mask(cw, ch, 36)
    hold = sc.get("hold", 0)
    def base(p):
        b = B.copy()
        if kind == "timer":
            el = p * dur; left = max(0.0, hold - max(0, el - (dur - hold - 0.5)))
            num = max(1, math.ceil(left)) if left > 0 else 0
            cx, cy, r = W / 2, 980, 260
            dd = ImageDraw.Draw(b, "RGBA")
            dd.ellipse((cx - r, cy - r, cx + r, cy + r), outline=(255, 255, 255, 60), width=28)
            frac = (left % 1) if left > 0 else 0
            dd.arc((cx - r, cy - r, cx + r, cy + r), -90, -90 + 360 * frac, fill=acc + (255,), width=28)
            dd.text((cx, cy), str(num) if num else "?", font=fnt("fira_black", 300), fill=(255, 255, 255), anchor="mm")
        else:
            b.paste(kb(img, cw, ch, p, "in", 0.08), (90, 560), m)
        return b.convert("RGBA")
    L = Image.new("RGBA", (W, H)); d = ImageDraw.Draw(L)
    pill(d, v["category"], fnt("fira_xb", 34), W / 2, 100, acc + (255,), bg1)
    d.text((W / 2, 230), "HAMZA AMEER QUIZ", font=fnt("fira_xb", 34), fill=(255, 255, 255, 200), anchor="mm")
    if kind != "timer": credit(d, sc["photo"], y=1090, x=104)
    T = Image.new("RGBA", (W, H)); td = ImageDraw.Draw(T)
    if kind == "clue" and sc.get("badge"):
        pill(td, f"CLUE {sc['badge']}", fnt("fira_black", 44), W / 2, 460, (0, 220, 255, 255), bg1)
    if kind == "answer":
        pill(td, "JAWAB", fnt("fira_black", 48), W / 2, 450, (60, 220, 120, 255), bg1)
    f, ls = fit(td, sc["title"], "fira_black", 84, W - 140, 3)
    ty = 1150 if kind != "timer" else 1330
    y = draw_rich(td, ls, f, W / 2, ty, hl=acc)
    if sc.get("sub"):
        sf_, sl = fit(td, sc["sub"], "fira_sb", 46, W - 160, 3)
        draw_rich(td, sl, sf_, W / 2, y + 20, fill=(230, 220, 255), hl=acc)
    return dict(base=base, layers=[(L, 0, "fade"), (T, 0, "pop")], acc=acc)

def st_news(v, sc, i, n):
    """NEWS (new 2026-12-02): tech-news desk for trending topics. Red TRENDING tag + headline on top, photo card with
    Ken Burns, karaoke captions under the card, lower-third fact strip and a scrolling ticker."""
    acc = tuple(v.get("accent", (255, 59, 48))); bg = tuple(v.get("panel", (12, 14, 22)))
    yy = np.linspace(0, 1, H)[:, None, None]
    B = Image.fromarray(np.broadcast_to((np.array(bg) * (1 - yy * 0.4) + np.array((40, 10, 16)) * yy * 0.4), (H, W, 3)).astype(np.uint8)); bd = ImageDraw.Draw(B, "RGBA")
    for k in range(0, H, 6): bd.line((0, k, W, k), fill=(255, 255, 255, 6))
    img = photo(sc["photo"]); mode = sc.get("kb", KB_MODES[i % 5]); cx0, cy0, cw, ch = 60, 560, W - 120, 560
    bd.rounded_rectangle((cx0 - 8, cy0 - 8, cx0 + cw + 8, cy0 + ch + 8), 34, fill=acc + (255,))
    m = rounded_mask(cw, ch, 28)
    tick = v.get("ticker", v["category"]) + "   •   "
    tf = fnt("inter_b", 34); tw = ImageDraw.Draw(B).textlength(tick, font=tf)
    def base(p):
        b = B.copy(); b.paste(kb(img, cw, ch, p, mode, 0.12), (cx0, cy0), m); b = b.convert("RGBA")
        d2 = ImageDraw.Draw(b); d2.rectangle((0, 1530, W, 1600), fill=(255, 255, 255, 235))
        d2.rectangle((0, 1530, 170, 1600), fill=acc + (255,)); 
        off = -((p * sc.get("_dur", 5) * 140 + i * 300) % tw)
        x = 180 + off
        while x < W:
            d2.text((x, 1565), tick, font=tf, fill=(20, 20, 28), anchor="lm"); x += tw
        d2.rectangle((0, 1530, 170, 1600), fill=acc + (255,)); d2.text((85, 1565), "NEWS", font=fnt("inter_xb", 34), fill=(255, 255, 255), anchor="mm")
        return b
    L = Image.new("RGBA", (W, H)); d = ImageDraw.Draw(L)
    pill(d, "● " + v.get("tag", "TRENDING"), fnt("inter_xb", 32), 60, 150, acc + (255,), (255, 255, 255), align="left", radius=10)
    d.text((W - 160, 180), "HAMZA AMEER", font=fnt("inter_b", 30), fill=(220, 220, 230), anchor="rm")
    credit(d, sc["photo"], y=cy0 + ch - 44, x=cx0 + 24)
    T = Image.new("RGBA", (W, H)); td = ImageDraw.Draw(T)
    f, ls = fit(td, sc["title"], "inter_xb", 82, 850, 3, 50)
    hh = block_h(ls, f); y0 = 255 + (280 - hh) / 2
    draw_rich(td, ls, f, 64, y0, align="left", hl=acc)
    layers = [(L, 0, "fade"), (T, 0, "left")]
    if sc.get("sub"):
        S = Image.new("RGBA", (W, H)); sd = ImageDraw.Draw(S)
        sf_, sl = fit(sd, sc["sub"], "inter_b", 40, 800, 1, 30)
        sd.rectangle((60, 1422, 72, 1488), fill=acc + (255,)); sd.rectangle((72, 1422, 920, 1488), fill=(0, 0, 0, 200))
        draw_rich(sd, sl, sf_, 96, 1430, align="left", fill=(255, 255, 255), hl=acc)
        layers.append((S, 0.35, "left"))
    if sc.get("badge"):
        Bg = Image.new("RGBA", (W, H)); bgd = ImageDraw.Draw(Bg)
        bgd.ellipse((cx0 + 24, cy0 + 24, cx0 + 144, cy0 + 144), fill=acc + (255,), outline=(255, 255, 255), width=5)
        bgd.text((cx0 + 84, cy0 + 86), sc["badge"], font=fnt("inter_xb", 66), fill=(255, 255, 255), anchor="mm")
        layers.append((Bg, 0.15, "pop"))
    return dict(base=base, layers=layers, acc=acc, cap_y=1270)

def st_beforeafter(v, sc, i, n):
    """BEFOREAFTER (new 2026-12-06, caption-ready): title band on top, rounded photo card with Ken Burns, and under it a
    PEHLE (red) vs AB (green) comparison row. Scene keys "before" / "after" (short Roman Hindi); the AB card pops in at the
    2nd sentence (or "after_at" s). Scenes without before/after get a taller photo card + "sub" line. Karaoke captions y~1400."""
    acc = tuple(v.get("accent", (0, 200, 140))); bg = tuple(v.get("panel", (14, 18, 30)))
    red, green = (226, 64, 64), (36, 178, 98)
    yy = np.linspace(0, 1, H)[:, None, None]
    B = Image.fromarray(np.broadcast_to(np.array(bg) * (1 - yy * 0.35) + np.array(acc) * yy * 0.12, (H, W, 3)).astype(np.uint8))
    bd = ImageDraw.Draw(B, "RGBA")
    for k in range(0, W + H, 90): bd.line((k, 0, k - H, H), fill=(255, 255, 255, 7), width=2)
    ba = bool(sc.get("before") or sc.get("after"))
    cx0, cy0, cw = 60, 450, W - 120; ch = 470 if ba else 640
    bd.rounded_rectangle((cx0 - 8, cy0 - 8, cx0 + cw + 8, cy0 + ch + 8), 40, fill=(255, 255, 255, 255))
    img = photo(sc["photo"]); mode = sc.get("kb", KB_MODES[i % 5]); m = rounded_mask(cw, ch, 32)
    def base(p):
        b = B.copy(); b.paste(kb(img, cw, ch, p, mode, 0.12), (cx0, cy0), m); return b.convert("RGBA")
    L = Image.new("RGBA", (W, H)); d = ImageDraw.Draw(L)
    cf = fnt("inter_xb", 30); pill(d, v["category"], cf, 60, 110, acc + (255,), bg, align="left")
    d.text((900, 140), "HAMZA AMEER", font=fnt("inter_b", 28), fill=(220, 225, 235), anchor="rm")
    credit(d, sc["photo"], y=cy0 + ch - 42, x=cx0 + 22)
    T = Image.new("RGBA", (W, H)); td = ImageDraw.Draw(T)
    f, ls = fit(td, sc["title"], "inter_xb", 80, 840, 2, 48); hh = block_h(ls, f)
    draw_rich(td, ls, f, 64, 205 + (220 - hh) / 2, align="left", hl=acc)
    layers = [(L, 0, "fade"), (T, 0, "left")]
    if ba:
        y0, y1 = cy0 + ch + 30, cy0 + ch + 30 + 275
        for key, x0, col, lab, ts in (("before", 60, red, "PEHLE ✗", 0.1), ("after", 500, green, "AB ✓", None)):
            if not sc.get(key): continue
            C = Image.new("RGBA", (W, H)); cd = ImageDraw.Draw(C)
            cd.rounded_rectangle((x0, y0, x0 + 420, y1), 28, fill=(255, 255, 255, 245))
            cd.rounded_rectangle((x0, y0, x0 + 420, y0 + 66), 28, fill=col + (255,)); cd.rectangle((x0, y0 + 40, x0 + 420, y0 + 66), fill=col + (255,))
            cd.text((x0 + 210, y0 + 34), lab, font=fnt("dejavu_b", 36), fill=(255, 255, 255), anchor="mm")
            tf, tl = fit(cd, sc[key], "inter_b", 40, 370, 4, 26)
            draw_rich(cd, tl, tf, x0 + 210, y0 + 66 + (209 - block_h(tl, tf)) / 2, fill=(25, 25, 30), hl=col)
            if ts is None: ts = sc.get("after_at", next(iter(sc.get("_sent_t", [])[sc.get("after_sent", 1):]), 1.2))
            layers.append((C, ts, "pop" if key == "after" else "up"))
        return dict(base=base, layers=layers, acc=acc, cap_y=1400)
    if sc.get("sub"):
        S = Image.new("RGBA", (W, H)); sd = ImageDraw.Draw(S)
        sf_, sl = fit(sd, sc["sub"], "inter_b", 42, 820, 2, 30); sh = block_h(sl, sf_)
        sd.rounded_rectangle((60, cy0 + ch + 30, 920, cy0 + ch + 30 + sh + 30), 22, fill=acc + (235,))
        draw_rich(sd, sl, sf_, 490, cy0 + ch + 45, fill=bg, hl=(255, 255, 255))
        layers.append((S, 0.25, "up"))
    return dict(base=base, layers=layers, acc=acc, cap_y=1400)

def st_ticket(v, sc, i, n):
    """TICKET (new 2026-12-10, caption-ready, travel): boarding-pass header (series + country + route), rounded photo card with
    Ken Burns, a rotated passport-style stamp with the place name that pops in, title under the card, karaoke captions y~1350."""
    acc = tuple(v.get("accent", (255, 120, 70))); bg = tuple(v.get("panel", (10, 40, 52)))
    yy = np.linspace(0, 1, H)[:, None, None]
    B = Image.fromarray(np.broadcast_to(np.array(bg) * (1 - yy * 0.45) + np.array((4, 10, 18)) * yy * 0.45, (H, W, 3)).astype(np.uint8))
    bd = ImageDraw.Draw(B, "RGBA")
    rnd = random.Random(7)
    for _ in range(90):
        x, y = rnd.randint(0, W), rnd.randint(0, H); r = rnd.choice((2, 2, 3))
        bd.ellipse((x - r, y - r, x + r, y + r), fill=(255, 255, 255, 30))
    for k in range(3):  # dotted flight arcs
        for t in np.linspace(0, 1, 40)[::2]:
            x = -60 + (W + 120) * t; y = 1720 + k * 60 - math.sin(t * math.pi) * (120 + k * 40)
            bd.ellipse((x - 3, y - 3, x + 3, y + 3), fill=(255, 255, 255, 50))
    # boarding pass
    tx0, ty0, tx1, ty1 = 50, 90, W - 50, 340
    bd.rounded_rectangle((tx0, ty0, tx1, ty1), 30, fill=(250, 246, 236, 255))
    bd.rounded_rectangle((tx0, ty0, tx0 + 26, ty1), 0, fill=acc + (255,))
    for yv in range(ty0 + 18, ty1 - 10, 22): bd.line((760, yv, 760, yv + 10), fill=(120, 120, 120, 255), width=3)
    for cx in (760,):
        bd.ellipse((cx - 22, ty0 - 22, cx + 22, ty0 + 22), fill=bg + (255,)); bd.ellipse((cx - 22, ty1 - 22, cx + 22, ty1 + 22), fill=tuple(int(c * 0.6) for c in bg) + (255,))
    f1 = fnt("mont_xb", 30); f2 = fnt("mont_b", 24)
    bd.text((100, 128), v["category"], font=f1, fill=acc, anchor="lm")
    bd.text((100, 172), "BOARDING PASS • HAMZA AMEER", font=f2, fill=(110, 110, 120), anchor="lm")
    cf, cl = fit(bd, v.get("country", "").upper(), "anton", 104, 600, 1, 60)
    bd.text((100, 265), v.get("country", "").upper(), font=cf, fill=(20, 24, 34), anchor="lm")
    pl = emoji_img("✈️", 74); B.paste(pl, (800, 150), pl)
    bd.text((842, 278), f"{i + 1}/{n}", font=fnt("mont_xb", 40), fill=(20, 24, 34), anchor="mm")
    cx0, cy0, cw, ch = 60, 400, W - 120, 760
    bd.rounded_rectangle((cx0 - 10, cy0 - 10, cx0 + cw + 10, cy0 + ch + 10), 44, fill=(255, 255, 255, 255))
    img = photo(sc["photo"]); mode = sc.get("kb", KB_MODES[i % 5]); m = rounded_mask(cw, ch, 36)
    def base(p):
        b = B.copy(); b.paste(kb(img, cw, ch, p, mode, 0.14), (cx0, cy0), m); return b.convert("RGBA")
    L = Image.new("RGBA", (W, H)); d = ImageDraw.Draw(L)
    credit(d, sc["photo"], y=cy0 + ch - 44, x=cx0 + 26)
    layers = [(L, 0, "fade")]
    if sc.get("place"):
        S = Image.new("RGBA", (460, 460)); sd = ImageDraw.Draw(S); col = acc + (235,)
        sd.ellipse((20, 20, 440, 440), outline=col, width=12); sd.ellipse((50, 50, 410, 410), outline=col, width=4)
        pf, pls = fit(sd, sc["place"].upper(), "anton", 70, 300, 2, 36)
        draw_rich(sd, pls, pf, 230, 230 - block_h(pls, pf) / 2, fill=col, hl=col)
        sd.text((230, 92), "★ VISITED ★", font=fnt("mont_xb", 28), fill=col, anchor="mm")
        sd.text((230, 372), v.get("country", "").upper(), font=fnt("mont_xb", 30), fill=col, anchor="mm")
        S = S.rotate(-14, resample=Image.BICUBIC, expand=False).resize((330, 330), Image.LANCZOS)
        SL = Image.new("RGBA", (W, H)); SL.alpha_composite(S, (W - 410, cy0 + 30)); layers.append((SL, 0.3, "pop"))
    T = Image.new("RGBA", (W, H)); td = ImageDraw.Draw(T)
    f, ls = fit(td, sc["title"], "mont_xb", 72, 900, 2, 44)
    draw_rich(td, ls, f, W / 2, 1195, hl=acc, stroke=3)
    layers.append((T, 0, "up"))
    return dict(base=base, layers=layers, acc=acc, cap_y=1440)

def st_filmstrip(v, sc, i, n):
    """FILMSTRIP (new 2026-12-15, caption-ready, travel): full-bleed Ken Burns photo, series pill + big v["country"] at the top,
    a strip of small thumbnails of ALL the video's photos (current one enlarged with an accent frame, later ones dimmed),
    a 📍 place line + title under the strip, karaoke captions at y~1340. Transition: zoom."""
    acc = tuple(v.get("accent", (255, 200, 60)))
    img = photo(sc["photo"]); mode = sc.get("kb", KB_MODES[i % 5])
    top = vgrad(0, 1000, 0.82, 0.0); bot = vgrad(1050, 1750, 0.0, 0.75)
    def base(p):
        b = kb(img, W, H, p, mode, 0.15).convert("RGBA"); b.alpha_composite(top); b.alpha_composite(bot); return b
    L = Image.new("RGBA", (W, H)); d = ImageDraw.Draw(L)
    pill(d, v["category"], fnt("mont_xb", 32), 60, 96, acc + (255,), (15, 15, 15), align="left")
    d.text((W - 150, 124), "HAMZA AMEER", font=fnt("mont_b", 26), fill=(255, 255, 255), anchor="mm")
    cf, _ = fit(d, v.get("country", "").upper(), "anton", 150, 860, 1, 80)
    d.text((64, 250), v.get("country", "").upper(), font=cf, fill=(255, 255, 255), anchor="lm", stroke_width=5, stroke_fill=(0, 0, 0))
    # thumbnail strip of all scenes' photos (unique, in order)
    seen = []
    for s2 in v["scenes"]:
        if s2["photo"] not in seen: seen.append(s2["photo"])
    cur = seen.index(sc["photo"]); m_ = len(seen); gap = 14; tw = int((860 - gap * (m_ - 1)) / m_); th = int(tw * 1.25)
    y0 = 360
    for k, ph in enumerate(seen):
        x = 64 + k * (tw + gap)
        t_ = photo(ph); r = max(tw / t_.width, th / t_.height)
        t_ = t_.resize((max(tw, int(t_.width * r) + 1), max(th, int(t_.height * r) + 1)), Image.LANCZOS)
        t_ = t_.crop(((t_.width - tw) // 2, (t_.height - th) // 2, (t_.width - tw) // 2 + tw, (t_.height - th) // 2 + th))
        if k > cur: t_ = Image.fromarray((np.asarray(t_) * 0.4).astype(np.uint8))
        if k == cur:
            d.rounded_rectangle((x - 8, y0 - 8, x + tw + 8, y0 + th + 8), 18, fill=acc + (255,))
        else:
            d.rounded_rectangle((x - 3, y0 - 3, x + tw + 3, y0 + th + 3), 14, fill=(255, 255, 255, 120))
        L.paste(t_, (x, y0), rounded_mask(tw, th, 12))
        if k < cur: d.text((x + tw - 22, y0 + 22), "✓", font=fnt("dejavu_b", 30), fill=acc, anchor="mm", stroke_width=3, stroke_fill=(0, 0, 0))
    credit(d, sc["photo"], y=H - 64)
    T = Image.new("RGBA", (W, H)); td = ImageDraw.Draw(T); y = y0 + th + 50
    if sc.get("place"):
        pin = emoji_img("📍", 56); T.alpha_composite(pin, (64, y))
        td.text((132, y + 30), sc["place"].upper(), font=fnt("mont_xb", 46), fill=acc, anchor="lm", stroke_width=3, stroke_fill=(0, 0, 0)); y += 84
    f, ls = fit(td, sc["title"], "mont_xb", 74, 840, 2, 46)
    draw_rich(td, ls, f, 64, y, align="left", hl=acc, stroke=4)
    return dict(base=base, layers=[(L, 0, "fade"), (T, 0, "up")], acc=acc, cap_y=1340)

def st_notebook(v, sc, i, n):
    """NOTEBOOK (new 2026-12-29, caption-ready): spiral notebook page (lined cream paper, red margin, spiral rings),
    category in marker pill, handwritten title, photo taped on the page with Ken Burns, and a growing CHECKLIST of every
    scene's "step" (done = green tick, current = yellow marker highlight, later = faint). Karaoke captions at y~1450.
    Video keys: paper (rgb), ink (rgb). Scene key: step (short Roman Hindi, optional)."""
    acc = tuple(v.get("accent", (255, 120, 60))); ink = tuple(v.get("ink", (28, 44, 110)))
    pcol = tuple(v.get("paper", (250, 246, 232)))
    key = ("nb", pcol)
    if key not in _paper:
        rnd = np.random.default_rng(11)
        a = np.ones((H, W, 3), np.float32) * np.array(pcol); a += rnd.normal(0, 4, (H, W, 1))
        for y in range(200, H, 70): a[y:y + 3] = a[y:y + 3] * 0.82 + np.array((120, 160, 220)) * 0.18
        a[:, 150:155] = a[:, 150:155] * 0.4 + np.array((230, 80, 80)) * 0.6
        a[:, :120] *= 0.93
        P = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)).convert("RGBA"); pd = ImageDraw.Draw(P)
        for y in range(70, H, 110):  # spiral rings
            pd.ellipse((44, y, 80, y + 36), fill=(60, 60, 70, 255)); pd.ellipse((50, y + 6, 74, y + 30), fill=pcol + (255,))
            pd.arc((20, y - 6, 100, y + 42), 200, 340, fill=(150, 150, 160, 255), width=7)
        _paper[key] = P
    P = _paper[key]
    img = photo(sc["photo"]); mode = sc.get("kb", KB_MODES[i % 5])
    cx0, cy0, cw, ch = 200, 440, 720, 540; ang = [-2.2, 1.8, -1.4, 2.4, -1.8, 1.2, -2.6][i % 7]
    # photo with white border + shadow, rotated slightly; Ken Burns inside -> composite per frame
    def base(p):
        b = P.copy()
        card = Image.new("RGBA", (cw + 28, ch + 28), (255, 255, 255, 255)); card.paste(kb(img, cw, ch, p, mode, 0.10), (14, 14))
        sh = Image.new("RGBA", (card.width + 60, card.height + 60), (0, 0, 0, 0))
        ImageDraw.Draw(sh).rectangle((30, 40, card.width + 30, card.height + 40), fill=(0, 0, 0, 80))
        sh = sh.filter(ImageFilter.GaussianBlur(12)); sh.alpha_composite(card, (30, 30))
        sh = sh.rotate(ang, resample=Image.BILINEAR, expand=True)
        b.alpha_composite(sh, (int(cx0 + cw / 2 - sh.width / 2), int(cy0 + ch / 2 - sh.height / 2)))
        return b
    L = Image.new("RGBA", (W, H)); d = ImageDraw.Draw(L)
    for (tx, ty, ta) in ((cx0 + 40, cy0 - 26, -8), (cx0 + cw - 150, cy0 - 30, 7)):  # washi tape
        tp = Image.new("RGBA", (170, 54), acc + (150,)); tdp = ImageDraw.Draw(tp)
        for k in range(0, 170, 22): tdp.line((k, 0, k + 18, 54), fill=(255, 255, 255, 60), width=6)
        tp = tp.rotate(ta, expand=True, resample=Image.BICUBIC); L.alpha_composite(tp, (tx, ty))
    cf = fnt("comic_b", 32); tw_ = d.textlength(v["category"], font=cf)
    d.rounded_rectangle((180, 92, 180 + tw_ + 44, 146), 10, fill=(255, 225, 70, 230))
    d.text((202, 119), v["category"], font=cf, fill=ink, anchor="lm")
    d.text((900, 1840), "~ Hamza Ameer", font=fnt("comic_b", 34), fill=ink, anchor="rm")
    credit(d, sc["photo"], y=1790, x=180, fill=(110, 110, 120), shadow=False)
    T = Image.new("RGBA", (W, H)); td = ImageDraw.Draw(T)
    f, ls = fit(td, sc["title"], "comic_b", 76, 740, 2, 44); hh = block_h(ls, f)
    draw_rich(td, ls, f, 180, 175 + (250 - hh) / 2, align="left", fill=ink, hl=ink, hlbox=acc + (120,))
    layers = [(L, 0, "fade"), (T, 0, "left")]
    steps = [(j, s2["step"]) for j, s2 in enumerate(v["scenes"]) if s2.get("step")]
    if steps:
        C = Image.new("RGBA", (W, H)); cd = ImageDraw.Draw(C); y = 1040; lh = 60
        sf_ = fnt("comic_b", 40)
        for j, txt in steps[:5]:
            done, cur = j < i, j == i
            if cur:
                w_ = cd.textlength(txt, font=sf_); cd.rounded_rectangle((236, y + 4, 256 + w_ + 20, y + lh - 6), 8, fill=(255, 230, 60, 200))
            box = (190, y + 12, 226, y + 48)
            cd.rounded_rectangle(box, 6, outline=ink + (255,) if (done or cur) else (150, 150, 160, 255), width=4)
            if done: cd.text((208, y + 26), "✓", font=fnt("dejavu_b", 44), fill=(30, 160, 80), anchor="mm")
            col = ink + (255,) if (done or cur) else (150, 150, 165, 255)
            cd.text((250, y + lh / 2), txt, font=sf_, fill=col, anchor="lm")
            y += lh
        layers.append((C, 0.15, "up"))
        cap_y = y + 105
    else:
        cap_y = 1300
        if sc.get("sub"):
            S = Image.new("RGBA", (W, H)); sd = ImageDraw.Draw(S)
            sf_, sl = fit(sd, sc["sub"], "comic_b", 46, 720, 2, 30)
            draw_rich(sd, sl, sf_, 560, 1060, fill=ink, hl=acc)
            layers.append((S, 0.2, "up")); cap_y = 1420
    return dict(base=base, layers=layers, acc=acc, cap_y=min(cap_y, 1440))

STYLES = dict(fullbleed=st_fullbleed, split=st_split, countdown=st_countdown, chat=st_chat, mythfact=st_mythfact,
              polaroid=st_polaroid, map=st_map, story=st_story, quiz=st_quiz, news=st_news, beforeafter=st_beforeafter, ticket=st_ticket, filmstrip=st_filmstrip, notebook=st_notebook)

# ---------------------------------------------------------------- karaoke captions (2026-12-02)
# Scene key "say": Roman Urdu text of the tts with the SAME sentence (. ? !) and comma structure. Shown 2-3 words at a time,
# current word in the accent colour, white text with thick black outline, centred at the style's cap_y (lower-middle band).
CAP_FONT, CAP_SIZE, CAP_MAXW, CAP_X = "mont_xb", 78, 780, 520
def _split_say(text):
    sents = [x.strip() for x in re.split(r"(?<=[\.?!।])\s+", text.strip()) if x.strip()]
    return [[c.strip() for c in re.split(r"(?<=,)\s*", s) if c.strip()] for s in sents]

def caption_words(sc):
    say = sc.get("say"); ct = sc.get("_chunk_t")
    if not say or not ct: return []
    roman = _split_say(say); words = []
    def spread(ws, a, b):
        tot = sum(len(w) + 2 for w in ws) or 1; t = a
        for w in ws:
            d = (b - a) * (len(w) + 2) / tot; words.append([w, t, t + d]); t += d
    if len(roman) == len(ct):
        for rs, cs in zip(roman, ct):
            if len(rs) == len(cs):
                for rc, (a, b) in zip(rs, cs): spread(rc.split(), a, b)
            else: spread(" ".join(rs).split(), cs[0][0], cs[-1][1])
    else:
        spread(" ".join(" ".join(r) for r in roman).split(), ct[0][0][0], ct[-1][-1][1])
    return words

def caption_groups(sc):
    ws = caption_words(sc); groups = []; cur = []
    for w in ws:
        brk = cur and (len(cur) >= 3 or sum(len(x[0]) for x in cur) + len(w[0]) > 17 or cur[-1][0][-1] in ",.?!")
        if brk: groups.append(cur); cur = []
        cur.append(w)
    if cur: groups.append(cur)
    out = []
    for gi, g in enumerate(groups):
        a = max(0, g[0][1] - 0.08); nxt = groups[gi + 1][0][1] - 0.08 if gi + 1 < len(groups) else None
        b = nxt if (nxt is not None and nxt - g[-1][2] < 0.7) else g[-1][2] + 0.35
        out.append((a, b, g))
    return out

_capc = {}
def caption_img(key, g, ai, acc):
    k = (key, ai)
    if k in _capc: return _capc[k]
    f = fnt(CAP_FONT, CAP_SIZE); im = Image.new("RGBA", (W, 300)); d = ImageDraw.Draw(im)
    txt = [w[0].upper() for w in g]; sp = d.textlength(" ", font=f)
    while sum(d.textlength(t, font=f) for t in txt) + sp * (len(txt) - 1) > CAP_MAXW and f.size > 44: f = fnt(CAP_FONT, f.size - 6)
    tw = sum(d.textlength(t, font=f) for t in txt) + sp * (len(txt) - 1); x = CAP_X - tw / 2
    for j, t in enumerate(txt):
        col = acc if j == ai else (255, 255, 255)
        d.text((x + 4, 154), t, font=f, fill=(0, 0, 0, 160), anchor="lm", stroke_width=10, stroke_fill=(0, 0, 0, 160))
        d.text((x, 150), t, font=f, fill=col, anchor="lm", stroke_width=8, stroke_fill=(0, 0, 0))
        x += d.textlength(t, font=f) + sp
    _capc[k] = im; return im

def draw_caption(fr, groups, t, cap_y, acc, sid):
    for gi, (a, b, g) in enumerate(groups):
        if a <= t < b:
            ai = max([j for j, w in enumerate(g) if w[1] - 0.05 <= t] or [0])
            im = caption_img((sid, gi), g, ai, acc); e = (t - a) / 0.12
            if e < 1:
                s = 0.8 + 0.2 * ease_back(max(0.0, e)); sm = im.resize((int(W * s), int(300 * s)), Image.BILINEAR)
                fr.alpha_composite(sm, (int((W - sm.width) / 2 + (CAP_X - W / 2) * (1 - s)), int(cap_y - sm.height / 2)))
            else: fr.alpha_composite(im, (0, int(cap_y - 150)))
            return

# ---------------------------------------------------------------- animation & render
def ease(t): return 1 - (1 - t) ** 3
def ease_back(t):
    c1 = 1.70158; c3 = c1 + 1; return 1 + c3 * (t - 1) ** 3 + c1 * (t - 1) ** 2

ANIM_F = 13
def apply_anim(layer, k, anim):
    if k >= 1: return layer, (0, 0)
    a = np.asarray(layer).copy(); a[..., 3] = (a[..., 3] * min(1, k * 1.3)).astype(np.uint8)
    lay = Image.fromarray(a, "RGBA")
    if anim == "up": return lay, (0, int((1 - ease(k)) * 110))
    if anim == "left": return lay, (int(-(1 - ease(k)) * 260), 0)
    if anim == "drop": return lay, (0, int(-(1 - ease_back(k)) * 220))
    if anim == "pop":
        s = 0.82 + 0.18 * ease_back(k)
        sm = lay.resize((int(W * s), int(H * s)), Image.BILINEAR)
        return sm, (int((W - sm.width) / 2), int((H - sm.height) / 2))
    return lay, (0, 0)

def transition(prev, cur, k, kind):
    if kind == "slide":
        off = int(W * ease(k))
        if off <= 0: return prev
        if off >= W: return cur
        return np.concatenate([prev[:, off:], cur[:, W - off:]], axis=1)
    if kind == "whip":  # fast slide with motion blur
        off = int(W * ease(k)); fr = np.concatenate([prev[:, off:], cur[:, W - off:]], axis=1) if 0 < off < W else (prev if off <= 0 else cur)
        if 0.1 < k < 0.9: fr = np.array(Image.fromarray(fr).filter(ImageFilter.BoxBlur(10)))
        return fr
    if kind == "wipe":
        x = int(W * ease(k)); out = prev.copy(); out[:, :x] = cur[:, :x]; return out
    if kind == "flash":
        if k < 0.5: return np.clip(prev.astype(np.int16) + int(400 * k), 0, 255).astype(np.uint8)
        return np.clip(cur.astype(np.int16) + int(400 * (1 - k)), 0, 255).astype(np.uint8)
    if kind == "zoom":
        s = 1 + 0.25 * (1 - ease(k)); im = Image.fromarray(cur)
        cw, ch = int(W / s), int(H / s); x0, y0 = (W - cw) // 2, (H - ch) // 2
        z = np.asarray(im.resize((W, H), Image.BILINEAR, box=(x0, y0, x0 + cw, y0 + ch)))
        return (prev * (1 - k) + z * k).astype(np.uint8)
    return (prev * (1 - k) + cur * k).astype(np.uint8)

STYLE_TRANS = dict(fullbleed="zoom", split="slide", countdown="flash", chat="fade", mythfact="wipe",
                   polaroid="slide", map="fade", story="fade", quiz="flash", news="whip", beforeafter="wipe", ticket="whip", filmstrip="zoom", notebook="slide")

def render_video(v, durs, out):
    style = STYLES[v["style"]]; n = len(v["scenes"]); total = sum(durs)
    trans = v.get("transition", STYLE_TRANS[v["style"]]); TF = 9
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS),
                          "-i", "-", "-c:v", "libx264", "-crf", "18", "-preset", "veryfast", "-pix_fmt", "yuv420p", out], stdin=subprocess.PIPE)
    prev_last = None; t0 = 0
    for i, sc in enumerate(v["scenes"]):
        sc["_dur"] = durs[i]
        S = style(v, sc, i, n); acc = S["acc"]
        nf = int(round(durs[i] * FPS))
        groups = caption_groups(sc) if v.get("captions") else []
        cap_acc = tuple(v.get("cap_accent", (255, 221, 0)))
        for f in range(nf):
            t = f / FPS; fr = S["base"](f / max(1, nf - 1))
            for lay, ts, anim in S["layers"]:
                k = 1.0 if i == 0 else (t - ts) * FPS / ANIM_F  # scene 0: hook text fully visible on the very first frame
                if k <= 0: continue
                im, off = apply_anim(lay, k, anim)
                fr.alpha_composite(im, (max(0, off[0]), max(0, off[1]))) if off[0] >= 0 and off[1] >= 0 else fr.alpha_composite(
                    im.crop((max(0, -off[0]), max(0, -off[1]), W, H)), (max(0, off[0]), max(0, off[1])))
            if groups: draw_caption(fr, groups, t, S.get("cap_y", 1300), cap_acc, (v["id"], i))
            arr = np.asarray(fr.convert("RGB")).copy()
            if prev_last is not None and f < TF:
                arr = np.array(transition(prev_last, arr, (f + 1) / (TF + 1), trans))
            if v["style"] != "story":
                prog = (t0 + t) / total
                arr[H - 12:H] = (arr[H - 12:H] * 0.35).astype(np.uint8); arr[H - 12:H, :int(W * prog)] = acc
            p.stdin.write(arr.tobytes())
            if f == nf - 1: prev_last = arr
        t0 += durs[i]
    p.stdin.close(); p.wait(); assert p.returncode == 0

# ---------------------------------------------------------------- voice & music
def trim(s, sr, thr=0.012, keep=0.03):
    idx = np.where(np.abs(s) > thr * max(1e-6, np.max(np.abs(s))) * 4)[0]
    if len(idx) == 0: return s
    a = max(0, idx[0] - int(keep * sr)); b = min(len(s), idx[-1] + int(keep * sr * 2)); return s[a:b]

def split_tts(text):
    sents = [x.strip() for x in re.split(r"(?<=[।?!\.])\s+", text.strip()) if x.strip()]
    return [[c.strip() for c in re.split(r"(?<=,)\s*", s) if c.strip()] for s in sents]

# Pronunciation fix: English/brand words written in Devanagari are spoken with English (en-us) phonemes.
# In tts you can also write [English words] in brackets directly.
LEXICON = {
    "चैट जी पी टी": "[ChatGPT]", "ओपन ए आई": "[OpenAI]", "जी पी टी": "[GPT]", "ए आई": "[AI]", "एआई": "[AI]",
    "चैटबॉट": "[chatbot]", "एक्सेल": "[Excel]", "को-पायलट": "[Copilot]", "कोपायलट": "[Copilot]",
    "यूट्यूबर्स": "[YouTubers]", "यूट्यूब": "[YouTube]", "कैनवा": "[Canva]", "टेम्पलेट्स": "[templates]", "टेम्पलेट": "[template]",
    "गूगल डॉक्स": "[Google Docs]", "गूगल": "[Google]", "जी बोर्ड": "[Gboard]", "पिक्सवर्स": "[PixVerse]", "क्लिंग": "[Kling]",
    "पी डी एफ़": "[PDF]", "पी डी एफ": "[PDF]", "सी वी": "[CV]", "लिंक्डइन": "[LinkedIn]", "जेमिनी": "[Gemini]",
    "फ़्रीलांसिंग": "[freelancing]", "वॉटरमार्क": "[watermark]", "मेगापिक्सल": "[megapixel]",
    # 2026-12-02
    "स्किल्स": "[skills]", "कीवर्ड्स": "[keywords]", "पिवट टेबल": "[pivot table]", "मिसिंग": "[missing]",
    "रिक्वायरमेंट्स": "[requirements]", "टेक्स्ट": "[text]", "व्हाट्सऐप": "[WhatsApp]", "शेड्यूल": "[schedule]",
    "फ़ीचर": "[feature]", "सेंड बटन": "[send button]", "बर्थडे विश": "[birthday wish]", "विश": "[wish]",
    "अपडेट": "[update]", "डेड सी": "[Dead Sea]", "पेट्रा": "[Petra]", "ग्रुप": "[group]",
    "स्पाइरल बाइंडिंग": "[spiral binding]", "बाइंडिंग": "[binding]", "लेमिनेशन": "[lamination]", "स्कैन": "[scan]",
    "प्रिंटर कॉपियर": "[printer copier]", "स्टेशनरी": "[stationery]", "फ़ोटोकॉपी": "[photocopy]", "प्रिंट": "[print]",
    "पॉडकास्ट": "[podcast]", "वेबसाइट": "[website]", "सोर्स": "[source]", "नोट्स": "[notes]", "टूल्स": "[tools]",
    "ऑनलाइन": "[online]", "टाइपिंग": "[typing]", "अप्लाई": "[apply]", "ऐड": "[ad]",
    # 2026-12-15
    "चैट जीपीटी": "[ChatGPT]", "टर्बोस्क्राइब": "[TurboScribe]", "भूटान": "[Bhutan]",
}
_LEX = sorted(LEXICON.items(), key=lambda kv: -len(kv[0]))

def to_phonemes(k, text):
    for a, b in _LEX: text = text.replace(a, b)
    if "[" not in text: return None
    out = []
    for part in re.split(r"(\[[^\]]+\])", text):
        if not part.strip(): continue
        out.append(k.tokenizer.phonemize(part[1:-1], "en-us") if part.startswith("[") else k.tokenizer.phonemize(part, "hi"))
    return " ".join(out)

def _create(k, text, speed):
    ph = to_phonemes(k, text)
    if ph: return k.create(ph, voice="hm_omega", speed=speed, is_phonemes=True)
    return k.create(text, voice="hm_omega", speed=speed, lang="hi")

def tts_clip(k, text, speed, sr_out=[24000]):
    s, sr = _create(k, text, speed); sr_out[0] = sr
    s = trim(np.asarray(s, np.float32), sr); d = len(s) / sr; nch = len(text)
    if d > 0.16 * nch + 1.5 or d < 0.025 * nch:  # broken clip -> regenerate once
        s2, sr = _create(k, text, speed + 0.02); s2 = trim(np.asarray(s2, np.float32), sr)
        if abs(len(s2) / sr - 0.07 * nch) < abs(d - 0.07 * nch): s = s2
    return s, sr

# 2026-12-03: normal Shorts pace (viewers said 0.95 was too slow)
VOICE_SPEED, PAUSE_COMMA, PAUSE_SENT, PAUSE_SCENE = 1.20, 0.10, 0.15, 0.20
VOICE_CHUNKS = False  # True = old mode: one TTS call per comma chunk + PAUSE_COMMA (slower, exact caption chunk timing)

def scene_audio(k, sc, speed, first):
    sr = 24000; parts = [np.zeros(int(0.05 * sr), np.float32)]
    sents = split_tts(sc["tts"]); starts = []; ct = []
    if not VOICE_CHUNKS: sents = [[" ".join(ch)] for ch in sents]  # whole sentence per TTS call: Kokoro's own comma pauses, ~15% faster
    for si, chunks in enumerate(sents):
        starts.append(sum(len(x) for x in parts) / sr); ct.append([])
        for ci, c in enumerate(chunks):
            s, sr = tts_clip(k, c, speed); a0 = sum(len(x) for x in parts) / sr; parts.append(s)
            ct[-1].append((a0, a0 + len(s) / sr))
            if ci < len(chunks) - 1: parts.append(np.zeros(int(PAUSE_COMMA * sr), np.float32))
        if si < len(sents) - 1: parts.append(np.zeros(int(PAUSE_SENT * sr), np.float32))
    parts.append(np.zeros(int((PAUSE_SCENE + sc.get("hold", 0)) * sr), np.float32))
    sc["_sent_t"] = starts; sc["_chunk_t"] = ct
    a = np.concatenate(parts); d = math.ceil(len(a) / sr * FPS) / FPS
    return np.pad(a, (0, int(round(d * sr)) - len(a))), d, sr

MOODS = {
    "chill": dict(bpm=88, prog=[[220, 261.6, 329.6], [174.6, 220, 261.6], [196, 246.9, 293.7], [164.8, 207.7, 246.9]], inst="pad", drums=False),
    "upbeat": dict(bpm=112, prog=[[261.6, 329.6, 392], [220, 261.6, 329.6], [174.6, 220, 261.6], [196, 246.9, 293.7]], inst="pluck", drums=True),
    "cinematic": dict(bpm=70, prog=[[146.8, 220, 293.7], [116.5, 174.6, 233.1], [130.8, 196, 261.6], [110, 164.8, 220]], inst="pad", drums=False, bell=True),
    "playful": dict(bpm=120, prog=[[261.6, 329.6, 392], [293.7, 349.2, 440], [329.6, 392, 493.9], [293.7, 349.2, 440]], inst="marimba", drums=True),
    "tense": dict(bpm=100, prog=[[110, 130.8, 164.8], [103.8, 130.8, 155.6], [110, 130.8, 164.8], [98, 116.5, 146.8]], inst="pulse", drums=False, tick=True),
    "warm": dict(bpm=96, prog=[[196, 246.9, 293.7], [164.8, 196, 246.9], [130.8, 164.8, 196], [146.8, 185, 220]], inst="piano", drums=False),
}
def music(total, sr, mood, seed=0):
    M = MOODS.get(mood, MOODS["chill"]); n = int(total * sr); t = np.arange(n) / sr; out = np.zeros(n)
    beat = 60 / M["bpm"]; bar = beat * 4; rnd = np.random.default_rng(seed)
    prog = M["prog"][seed % 4:] + M["prog"][:seed % 4]
    nb = int(total / bar) + 2
    for b in range(nb):
        ch = prog[b % 4]; s0 = b * bar
        s, e = int(s0 * sr), min(n, int((s0 + bar) * sr))
        if s >= n: break
        tt = t[s:e] - s0
        env = np.minimum(1, tt / 0.4) * np.minimum(1, (bar - tt) / 0.4)
        out[s:e] += sum(np.sin(2 * np.pi * f / 2 * tt) for f in ch) * env * (0.35 if M["inst"] != "pad" else 0.6) / 3
        for q in range(8 if M["inst"] in ("pluck", "marimba") else 4):
            ts = s0 + q * beat / (2 if M["inst"] in ("pluck", "marimba") else 1)
            a = int(ts * sr); L = int(0.6 * sr)
            if a >= n: break
            seg = np.arange(min(L, n - a)) / sr; f = ch[(q * 2) % 3] * (2 if M["inst"] == "marimba" else 1)
            if M["inst"] == "pluck": w = np.sin(2 * np.pi * f * seg) * np.exp(-seg * 9)
            elif M["inst"] == "marimba": w = (np.sin(2 * np.pi * f * seg) + 0.4 * np.sin(2 * np.pi * f * 4 * seg) * np.exp(-seg * 30)) * np.exp(-seg * 12)
            elif M["inst"] == "piano": w = (np.sin(2 * np.pi * f * seg) + 0.5 * np.sin(4 * np.pi * f * seg) + 0.2 * np.sin(6 * np.pi * f * seg)) * np.exp(-seg * 4) * 0.6
            elif M["inst"] == "pulse": w = np.sin(2 * np.pi * f * seg) * np.exp(-seg * 14) * 0.8
            else: w = np.sin(2 * np.pi * f * 2 * seg) * np.exp(-seg * 3) * 0.25
            out[a:a + len(seg)] += w * 0.5
        if M.get("drums"):
            for q in range(4):
                a = int((s0 + q * beat) * sr)
                if a >= n: break
                seg = np.arange(min(int(0.25 * sr), n - a)) / sr
                out[a:a + len(seg)] += np.sin(2 * np.pi * (50 + 60 * np.exp(-seg * 30)) * seg) * np.exp(-seg * 18) * 0.7
                h = int((s0 + q * beat + beat / 2) * sr)
                if h < n:
                    L = min(int(0.05 * sr), n - h); out[h:h + L] += rnd.normal(0, 0.12, L) * np.exp(-np.arange(L) / sr * 80)
        if M.get("tick"):
            for q in range(8):
                a = int((s0 + q * beat / 2) * sr)
                if a >= n: break
                L = min(int(0.02 * sr), n - a); out[a:a + L] += np.sin(2 * np.pi * 2000 * np.arange(L) / sr) * 0.25 * np.exp(-np.arange(L) / sr * 200)
        if M.get("bell") and b % 2 == 0:
            a = s; seg = np.arange(min(int(2.5 * sr), n - a)) / sr
            out[a:a + len(seg)] += np.sin(2 * np.pi * ch[2] * 2 * seg) * np.exp(-seg * 1.5) * 0.3
    fade = np.minimum(1, np.minimum(t / 1.0, (total - t) / 1.5)); out *= np.clip(fade, 0, 1)
    return (out / (np.max(np.abs(out)) + 1e-9)).astype(np.float32)

VOICE_FX = ("aresample=48000,highpass=f=80,lowpass=f=12000,equalizer=f=200:t=q:w=1:g=2,equalizer=f=3200:t=q:w=1.2:g=3,"
            "deesser=i=0.4,acompressor=threshold=-20dB:ratio=3:attack=5:release=80:makeup=2,aecho=0.8:0.85:20:0.08,"
            "loudnorm=I=-14:TP=-1.5:LRA=7")

def sfx_track(durs, sr=48000, seed=1):
    """Original synthesized SFX: whoosh at every scene change, soft pop when each scene's text lands."""
    n = int(sum(durs) * sr) + sr; out = np.zeros(n); rnd = np.random.default_rng(seed); t0 = 0
    L = int(0.38 * sr); tt = np.arange(L) / sr
    noise = rnd.normal(0, 1, L); env = np.sin(np.pi * tt / tt[-1]) ** 2
    sweep = np.sin(2 * np.pi * np.cumsum(300 + 2200 * (tt / tt[-1]) ** 2) / sr)
    wh = noise * env * 0.6 + sweep * env * 0.15
    wh = np.convolve(wh, np.ones(6) / 6, "same"); wh = wh / np.max(np.abs(wh))
    P = int(0.09 * sr); tp = np.arange(P) / sr
    pop = np.sin(2 * np.pi * (900 * tp - 2500 * tp ** 2)) * np.exp(-tp * 45)
    for i, d in enumerate(durs):
        if i > 0:
            a = max(0, int((t0 - 0.2) * sr)); out[a:a + L] += wh * 0.10
        a = int((t0 + 0.12) * sr); out[a:a + P] += pop * 0.08
        t0 += d
    return out[:int(sum(durs) * sr)]

def build_audio(k, v, wd):
    auds, durs = [], []; speed = v.get("speed", VOICE_SPEED)
    for i, sc in enumerate(v["scenes"]):
        a, d, sr = scene_audio(k, sc, speed, i == 0); auds.append(a); durs.append(d)
    voice = np.concatenate(auds); sf.write(f"{wd}/voice_raw.wav", voice, 24000)
    total = len(voice) / 24000
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", f"{wd}/voice_raw.wav", "-af", VOICE_FX, "-ar", "48000", "-ac", "1",
                    f"{wd}/voice48.wav"], check=True)
    vo, _ = sf.read(f"{wd}/voice48.wav"); vo = vo[:int(total * 48000)]
    if len(vo) < int(total * 48000): vo = np.pad(vo, (0, int(total * 48000) - len(vo)))
    if v.get("sfx", True):
        fx = sfx_track(durs); fx = np.pad(fx, (0, max(0, len(vo) - len(fx))))[:len(vo)]; vo = vo + fx * np.sqrt(np.mean(vo[np.abs(vo) > 0.02] ** 2)) / 0.12
    sf.write(f"{wd}/voice48.wav", vo, 48000)
    act = vo[np.abs(vo) > 0.02]; vr = np.sqrt(np.mean(act ** 2)) if len(act) else 0.1
    m = music(total, 48000, v.get("mood", "chill"), hash(v["id"]) % 4)
    mr = np.sqrt(np.mean(m ** 2)) + 1e-9; m = m * (vr * 10 ** (-20 / 20) / mr)
    sf.write(f"{wd}/music.wav", m, 48000)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", f"{wd}/voice48.wav", "-i", f"{wd}/music.wav", "-filter_complex",
                    "[1:a][0:a]sidechaincompress=threshold=0.02:ratio=6:attack=15:release=300[md];"
                    "[0:a][md]amix=inputs=2:normalize=0:duration=first,alimiter=limit=0.89[o]", "-map", "[o]", "-ar", "48000",
                    f"{wd}/mix.wav"], check=True)
    return durs

# 2026-12-07: Hamza's strict instruction - these words must never appear (voice, captions, on-screen text, titles, descriptions).
BANNED_WORDS = ["punwaran", "pun waran", "pun-waran", "punvaran", "panwaran", "punwaaran", "पुनवारण", "पुन्वारन", "पनवारन", "पुनवारन", "पुन वारण"]
def check_banned(extra_texts=()):
    """Fail the build if a banned word appears anywhere in content.py (all string values) or in extra texts (titles/descriptions)."""
    def walk(o):
        if isinstance(o, str): yield o
        elif isinstance(o, dict):
            for x in o.values(): yield from walk(x)
        elif isinstance(o, (list, tuple)):
            for x in o: yield from walk(x)
    norm = lambda s: re.sub(r"[\s\-_]+", "", s.lower())
    bad = [norm(b) for b in BANNED_WORDS]
    for s in list(walk(VIDEOS)) + list(walk(CREDITS)) + list(walk(getattr(content, "META_YT", {}))) + list(extra_texts):
        n = norm(s)
        for b in bad:
            if b in n: raise SystemExit(f"BANNED WORD found ({b!r}) in: {s[:120]!r}")

def main(which):
    check_banned()
    from kokoro_onnx import Kokoro
    k = Kokoro("models/kokoro-v1.0.onnx", "models/voices-v1.0.bin")
    os.makedirs("out", exist_ok=True)
    for v in VIDEOS:
        if which and v["id"] not in which: continue
        if "style" not in v:
            legacy_one(k, v); continue
        wd = f"build/{v['id']}"; os.makedirs(wd, exist_ok=True)
        durs = build_audio(k, v, wd)
        render_video(v, durs, f"{wd}/video.mp4")
        final = f"out/{v['id']}.mp4"
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", f"{wd}/video.mp4", "-i", f"{wd}/mix.wav", "-map", "0:v", "-map", "1:a",
                        "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-shortest", "-movflags", "+faststart", final], check=True)
        print(v["id"], v["style"], round(sum(durs), 1), "s", [round(x, 1) for x in durs], flush=True)

def preview(which):
    os.makedirs("prev", exist_ok=True)
    for v in VIDEOS:
        if "style" not in v or (which and v["id"] not in which): continue
        n = len(v["scenes"])
        for i, sc in enumerate(v["scenes"]):
            sc.setdefault("_dur", 3.0)
            S = STYLES[v["style"]](v, sc, i, n); fr = S["base"](0.5)
            for lay, ts, anim in S["layers"]: fr.alpha_composite(lay)
            if v.get("captions") and sc.get("say"):
                g = [[w, 0, 1] for w in sc["say"].split()[:3]]
                fr.alpha_composite(caption_img(("prev", v["id"], i), g, 1, tuple(v.get("cap_accent", (255, 221, 0)))), (0, int(S.get("cap_y", 1300) - 150)))
            fr.convert("RGB").resize((W // 3, H // 3)).save(f"prev/{v['id']}_{i}.jpg", quality=80)

# ---------------------------------------------------------------- legacy "classic" template (videos without "style")
def background(c1, c2, acc, seed):
    y = np.linspace(0, 1, H)[:, None, None]; x = np.linspace(0, 1, W)[None, :, None]
    t = np.clip(0.75 * y + 0.25 * x, 0, 1)
    img = Image.fromarray((np.array(c1) * (1 - t) + np.array(c2) * t).astype(np.uint8)).convert("RGBA")
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(ov); rnd = random.Random(seed)
    for _ in range(7):
        r = rnd.randint(120, 380); cx = rnd.randint(-100, W + 100); cy = rnd.randint(0, H)
        d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=acc + (rnd.randint(18, 40),))
    img = Image.alpha_composite(img, ov.filter(ImageFilter.GaussianBlur(60))); g = ImageDraw.Draw(img)
    for i in range(0, W, 90):
        for j in range(0, H, 90): g.ellipse((i - 2, j - 2, i + 2, j + 2), fill=(255, 255, 255, 18))
    return img

def wrap_center(d, text, f, cy, fill, maxw, spacing=12, stroke=0):
    lines = []
    for para in text.split("\n"):
        cur = ""
        for w in para.split():
            t = (cur + " " + w).strip()
            if d.textlength(t, font=f) <= maxw: cur = t
            else: lines.append(cur); cur = w
        lines.append(cur)
    lh = f.size + spacing; y0 = cy - lh * len(lines) / 2
    for i, l in enumerate(lines):
        d.text((W / 2, y0 + i * lh + lh / 2), l, font=f, fill=fill, anchor="mm", stroke_width=stroke, stroke_fill=(0, 0, 0))
    return y0, y0 + lh * len(lines)

def legacy_layers(v, sc, idx, n):
    c1, c2, acc = v["colors"]; bg = background(c1, c2, acc, hash(v["id"]) % 1000 + idx); d = ImageDraw.Draw(bg)
    d.text((W / 2, 150), "HAMZA AMEER", font=font("Poppins-Bold.ttf", 44), fill=(255, 255, 255, 235), anchor="mm")
    cf = font("Poppins-Bold.ttf", 34); tw = d.textlength(v["category"], font=cf)
    d.rounded_rectangle((W / 2 - tw / 2 - 30, 200, W / 2 + tw / 2 + 30, 262), 31, fill=acc + (255,))
    d.text((W / 2, 231), v["category"], font=cf, fill=c1, anchor="mm")
    fg = Image.new("RGBA", (W, H), (0, 0, 0, 0)); fd = ImageDraw.Draw(fg); ecy = 690
    fd.ellipse((W / 2 - 250, ecy - 250, W / 2 + 250, ecy + 250), fill=(255, 255, 255, 28), outline=acc + (200,), width=6)
    e = emoji_img(sc["emoji"], 300); fg.alpha_composite(e, (int(W / 2 - e.width / 2), int(ecy - e.height / 2)))
    if sc.get("badge"):
        bx, by = W / 2 + 190, ecy - 200
        fd.ellipse((bx - 75, by - 75, bx + 75, by + 75), fill=acc + (255,), outline=(255, 255, 255), width=6)
        fd.text((bx, by + 4), sc["badge"], font=font("Poppins-Bold.ttf", 90), fill=c1, anchor="mm")
    top, bot = wrap_center(fd, sc["title"], font("Poppins-Bold.ttf", 98), 1170, (255, 255, 255), W - 120, 8, stroke=3)
    sf_ = font("Poppins-Medium.ttf", 46); sy = bot + 95; long_ = fd.textlength(sc["sub"], font=sf_) > W - 170
    stw = min(W - 100, fd.textlength(sc["sub"], font=sf_) + 70)
    fd.rounded_rectangle((W / 2 - stw / 2, sy - 50, W / 2 + stw / 2, sy + 50 + (55 if long_ else 0)), 26, fill=(0, 0, 0, 120))
    wrap_center(fd, sc["sub"], sf_, sy + (27 if long_ else 0), acc + (255,), W - 170, 8)
    dd = ImageDraw.Draw(bg)
    for i in range(n):
        x = W / 2 + (i - (n - 1) / 2) * 50
        dd.ellipse((x - 10, 1690, x + 10, 1710), fill=(acc + (255,)) if i <= idx else (255, 255, 255, 70))
    return bg, fg, acc

def legacy_one(k, v):
    wd = f"build/{v['id']}"; os.makedirs(wd, exist_ok=True); files = []; durs = []; auds = []; sr = 24000
    for sc in v["scenes"]:
        s, sr = k.create(sc["tts"], voice="hm_omega", speed=1.05, lang="hi")
        s = np.concatenate([np.zeros(int(0.15 * sr)), s, np.zeros(int(0.3 * sr))]); d = math.ceil(len(s) / sr * FPS) / FPS
        auds.append(np.pad(s, (0, int(d * sr) - len(s)))); durs.append(d)
    total = sum(durs); voice = np.concatenate(auds)
    m = music(len(voice) / sr, sr, "chill") * 0.08; sf.write(f"{wd}/audio.wav", voice * 0.95 + m[:len(voice)], sr)
    t0 = 0
    for i, sc in enumerate(v["scenes"]):
        bg, fg, acc = legacy_layers(v, sc, i, len(v["scenes"])); nf = int(round(durs[i] * FPS)); out = f"{wd}/s{i}.mp4"
        p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                              "-c:v", "libx264", "-crf", "20", "-preset", "veryfast", "-pix_fmt", "yuv420p", out], stdin=subprocess.PIPE)
        hold = None
        for f in range(nf):
            if f < 12:
                kk = ease((f + 1) / 12); fr = bg.copy(); a = np.array(fg); a[..., 3] = (a[..., 3] * kk).astype(np.uint8)
                fr.alpha_composite(Image.fromarray(a), (0, int((1 - kk) * 120))); arr = np.array(fr.convert("RGB"))
            else:
                if hold is None: fr = bg.copy(); fr.alpha_composite(fg); hold = np.array(fr.convert("RGB"))
                arr = hold.copy()
            prog = (t0 + f / FPS) / total; arr[H - 22:H] = (arr[H - 22:H] * 0.4).astype(np.uint8); arr[H - 22:H, :int(W * prog)] = acc
            p.stdin.write(arr.tobytes())
        p.stdin.close(); p.wait(); files.append(out); t0 += durs[i]
    with open(f"{wd}/list.txt", "w") as fh: fh.writelines(f"file '{os.path.abspath(x)}'\n" for x in files)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", f"{wd}/list.txt", "-i", f"{wd}/audio.wav",
                    "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "aac", "-b:a", "160k", "-shortest", f"out/{v['id']}.mp4"], check=True)

if __name__ == "__main__":
    if sys.argv[1:2] == ["preview"]: check_banned(); preview(sys.argv[2:])
    else: main(sys.argv[1:])
