import os, sys, subprocess, math, random
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import soundfile as sf
from content import VIDEOS

W, H, FPS = 1080, 1920, 30
F = "/usr/share/fonts/truetype/google-fonts/"
EMOJI = "/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf"
def font(n, s): return ImageFont.truetype(F + n, s)

def emoji_img(ch, size):
    f = ImageFont.truetype(EMOJI, 109)
    im = Image.new("RGBA", (160, 160), (0, 0, 0, 0))
    ImageDraw.Draw(im).text((80, 80), ch, font=f, embedded_color=True, anchor="mm")
    bb = im.getbbox() or (0, 0, 160, 160)
    im = im.crop(bb)
    r = size / max(im.size)
    return im.resize((int(im.width * r), int(im.height * r)), Image.LANCZOS)

def background(c1, c2, acc, seed):
    y = np.linspace(0, 1, H)[:, None, None]
    x = np.linspace(0, 1, W)[None, :, None]
    t = np.clip(0.75 * y + 0.25 * x, 0, 1)
    arr = (np.array(c1) * (1 - t) + np.array(c2) * t)
    img = Image.fromarray(arr.astype(np.uint8)).convert("RGBA")
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
    rnd = random.Random(seed)
    for _ in range(7):
        r = rnd.randint(120, 380); cx = rnd.randint(-100, W + 100); cy = rnd.randint(0, H)
        d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=acc + (rnd.randint(18, 40),))
    ov = ov.filter(ImageFilter.GaussianBlur(60))
    img = Image.alpha_composite(img, ov)
    g = ImageDraw.Draw(img)
    for i in range(0, W, 90):  # subtle dot grid
        for j in range(0, H, 90):
            g.ellipse((i - 2, j - 2, i + 2, j + 2), fill=(255, 255, 255, 18))
    return img

def wrap_center(d, text, f, cy, fill, maxw, spacing=12, stroke=0):
    lines = []
    for para in text.split("\n"):
        words, cur = para.split(), ""
        for w in words:
            t = (cur + " " + w).strip()
            if d.textlength(t, font=f) <= maxw: cur = t
            else: lines.append(cur); cur = w
        lines.append(cur)
    lh = f.size + spacing
    y0 = cy - lh * len(lines) / 2
    for i, l in enumerate(lines):
        d.text((W / 2, y0 + i * lh + lh / 2), l, font=f, fill=fill, anchor="mm",
               stroke_width=stroke, stroke_fill=(0, 0, 0))
    return y0, y0 + lh * len(lines)

def layers(v, sc, idx, n):
    c1, c2, acc = v["colors"]
    bg = background(c1, c2, acc, hash(v["id"]) % 1000 + idx)
    d = ImageDraw.Draw(bg)
    # top bar: channel + category
    d.text((W / 2, 150), "HAMZA ACROSS BORDER", font=font("Poppins-Bold.ttf", 44), fill=(255, 255, 255, 235), anchor="mm")
    cf = font("Poppins-SemiBold.ttf", 34) if os.path.exists(F + "Poppins-SemiBold.ttf") else font("Poppins-Bold.ttf", 34)
    tw = d.textlength(v["category"], font=cf)
    d.rounded_rectangle((W / 2 - tw / 2 - 30, 200, W / 2 + tw / 2 + 30, 262), 31, fill=acc + (255,))
    d.text((W / 2, 231), v["category"], font=cf, fill=c1, anchor="mm")
    # foreground (animated) layer
    fg = Image.new("RGBA", (W, H), (0, 0, 0, 0)); fd = ImageDraw.Draw(fg)
    ecy = 690
    fd.ellipse((W / 2 - 250, ecy - 250, W / 2 + 250, ecy + 250), fill=(255, 255, 255, 28), outline=acc + (200,), width=6)
    e = emoji_img(sc["emoji"], 300)
    fg.alpha_composite(e, (int(W / 2 - e.width / 2), int(ecy - e.height / 2)))
    if sc["badge"]:
        bx, by = W / 2 + 190, ecy - 200
        fd.ellipse((bx - 75, by - 75, bx + 75, by + 75), fill=acc + (255,), outline=(255, 255, 255), width=6)
        fd.text((bx, by + 4), sc["badge"], font=font("Poppins-Bold.ttf", 90), fill=c1, anchor="mm")
    tf = font("Poppins-Bold.ttf", 98)
    top, bot = wrap_center(fd, sc["title"], tf, 1170, (255, 255, 255), W - 120, 8, stroke=3)
    sf_ = font("Poppins-Medium.ttf", 46)
    sy = bot + 95
    stw = min(W - 100, fd.textlength(sc["sub"], font=sf_) + 70)
    fd.rounded_rectangle((W / 2 - stw / 2, sy - 50, W / 2 + stw / 2, sy + 50 + (55 if fd.textlength(sc["sub"], font=sf_) > W - 170 else 0)), 26, fill=(0, 0, 0, 120))
    wrap_center(fd, sc["sub"], sf_, sy + (27 if fd.textlength(sc["sub"], font=sf_) > W - 170 else 0), acc + (255,), W - 170, 8)
    # step dots
    dots = Image.new("RGBA", (W, H), (0, 0, 0, 0)); dd = ImageDraw.Draw(dots)
    for i in range(n):
        x = W / 2 + (i - (n - 1) / 2) * 50
        dd.ellipse((x - 10, 1700 - 10, x + 10, 1700 + 10), fill=(acc + (255,)) if i <= idx else (255, 255, 255, 70))
    bg.alpha_composite(dots)
    return bg, fg, acc

def ease(t): return 1 - (1 - t) ** 3

def render_scene(v, sc, idx, n, dur, t_start, total, out):
    bg, fg, acc = layers(v, sc, idx, n)
    nf = int(round(dur * FPS)); anim = 12
    tmp = out[:-4] + ".tmp.mp4"
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                          "-c:v", "libx264", "-crf", "20", "-preset", "veryfast", "-pix_fmt", "yuv420p", "-r", str(FPS), tmp], stdin=subprocess.PIPE)
    hold = None
    for f in range(nf):
        if f < anim:
            k = ease((f + 1) / anim)
            frame = bg.copy()
            layer = fg.copy()
            a = np.array(layer); a[..., 3] = (a[..., 3] * k).astype(np.uint8); layer = Image.fromarray(a)
            frame.alpha_composite(layer, (0, int((1 - k) * 120)))
            arr = np.array(frame.convert("RGB"))
        else:
            if hold is None:
                fr = bg.copy(); fr.alpha_composite(fg); hold = np.array(fr.convert("RGB"))
            arr = hold.copy()
        # progress bar
        prog = (t_start + f / FPS) / total
        arr[H - 22:H, :] = (arr[H - 22:H, :] * 0.4).astype(np.uint8)
        arr[H - 22:H, :int(W * prog)] = acc
        p.stdin.write(arr.tobytes())
    p.stdin.close(); p.wait()
    assert p.returncode == 0
    os.rename(tmp, out)

def music(total, sr, seed):
    t = np.arange(int(total * sr)) / sr
    chords = [[220, 277.2, 329.6], [196, 246.9, 293.7], [174.6, 220, 261.6], [196, 246.9, 311.1]]
    out = np.zeros_like(t)
    seg = 4.0
    for i, ch in enumerate(chords * int(total // (seg * 4) + 2)):
        s, e = int(i * seg * sr), int((i + 1) * seg * sr)
        if s >= len(t): break
        tt = t[s:e]; env = np.sin(np.pi * (tt - tt[0]) / seg) ** 0.8
        for fq in ch:
            out[s:e] += env * (np.sin(2 * np.pi * fq * tt) + 0.3 * np.sin(2 * np.pi * fq * 2 * tt)) / 3
    beat = (np.sin(2 * np.pi * t * 2) > 0.995) * 0  # placeholder no beat
    out = out / np.max(np.abs(out)) * 0.08
    fade = np.minimum(1, np.minimum(t / 1.0, (total - t) / 1.5))
    return out * fade

def main(which):
    from kokoro_onnx import Kokoro
    k = Kokoro("models/kokoro-v1.0.onnx", "models/voices-v1.0.bin")
    os.makedirs("out", exist_ok=True)
    for v in VIDEOS:
        if which and v["id"] not in which: continue
        wd = f"build/{v['id']}"; os.makedirs(wd, exist_ok=True)
        auds, durs, sr = [], [], 24000
        for sc in v["scenes"]:
            s, sr = k.create(sc["tts"], voice="hm_omega", speed=1.05, lang="hi")
            s = np.concatenate([np.zeros(int(0.15 * sr)), s, np.zeros(int(0.3 * sr))])
            d = len(s) / sr; d = math.ceil(d * FPS) / FPS
            s = np.pad(s, (0, int(d * sr) - len(s)))
            auds.append(s); durs.append(d)
        total = sum(durs)
        voice = np.concatenate(auds)
        mix = voice * 0.95 + np.pad(m:=music(len(voice) / sr, sr, 0), (0, max(0, len(voice)-len(m))))[:len(voice)]
        sf.write(f"{wd}/audio.wav", mix, sr)
        t0 = 0; files = []
        for i, sc in enumerate(v["scenes"]):
            out = f"{wd}/s{i}.mp4"
            render_scene(v, sc, i, len(v["scenes"]), durs[i], t0, total, out)
            files.append(out); t0 += durs[i]
        with open(f"{wd}/list.txt", "w") as fh:
            fh.writelines(f"file '{os.path.abspath(x)}'\n" for x in files)
        final = f"out/{v['id']}.mp4"
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", f"{wd}/list.txt", "-i", f"{wd}/audio.wav",
                        "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "aac", "-b:a", "160k", "-shortest", final[:-4] + ".tmp.mp4"], check=True)
        os.rename(final[:-4] + ".tmp.mp4", final)
        print(v["id"], round(total, 1), "s")

if __name__ == "__main__":
    if sys.argv[1:] == ["preview"]:
        for vi, si in [(0, 3), (1, 4), (2, 0)]:
            v = VIDEOS[vi]; sc = v["scenes"][si]
            bg, fg, _ = layers(v, sc, si, len(v["scenes"])); bg.alpha_composite(fg)
            bg.convert("RGB").save(f"prev_{vi}.jpg", quality=85)
    else:
        main(sys.argv[1:])
