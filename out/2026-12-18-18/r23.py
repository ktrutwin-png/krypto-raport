# 18:00 test "20 s" renderer - Day 23 (18.12.2026), Friday: US session & gold (BoJ hike, Fed hawkish talk)
# usage: python r23.py <folder> [preview]   (folder: g1.wav h1.wav g2.wav + .words.json, d19_hologram_point.jpg, d5_notebook.jpg)
# Podklad (README 5b): music.py <T+1> gold, lowpass+aecho, volume 0.40, sidechain, loudnorm -14
import sys, os, json, math, random, subprocess
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance

D = sys.argv[1]; FFMPEG = os.environ.get("FFMPEG", "ffmpeg"); FFPROBE = os.environ.get("FFPROBE", "ffprobe")
REPO = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
W, H, FPS = 1080, 1920, 30
A = (31, 168, 255); B = (92, 225, 255); GOLD = (255, 200, 70); RED = (255, 70, 90); WHITE = (245, 250, 255); PINK = (255, 150, 230)
def font(sz, bold=True):
    for f in (["C:/Windows/Fonts/impact.ttf", "/usr/share/fonts/truetype/google-fonts/ofl/anton/Anton-Regular.ttf"] if bold == "imp" else []) + \
             ["C:/Windows/Fonts/arialbd.ttf", "/usr/share/fonts/opentype/inter/Inter-Bold.otf", "DejaVuSans-Bold.ttf"]:
        try: return ImageFont.truetype(f, sz)
        except Exception: pass
    return ImageFont.load_default()

# real XAU/USD 1h bars (Twelve Data), session 17.12 20:00 UTC -> 18.12 15:00 UTC
BARS = [(3712.90, 3716.48, 3703.70, 3704.86), (3705.69, 3705.69, 3693.03, 3694.80), (3694.77, 3696.17, 3686.09, 3695.14),
        (3693.25, 3699.70, 3686.72, 3690.52), (3690.33, 3699.87, 3685.41, 3699.53), (3699.39, 3711.54, 3693.17, 3704.53),
        (3704.23, 3710.38, 3676.34, 3679.25), (3679.22, 3681.07, 3676.61, 3678.77), (3678.57, 3678.57, 3669.93, 3672.95),
        (3672.41, 3679.72, 3670.09, 3672.41), (3672.07, 3677.55, 3671.64, 3673.68), (3673.50, 3674.45, 3667.13, 3669.96),
        (3670.17, 3676.08, 3665.51, 3665.83), (3666.23, 3667.10, 3647.91, 3651.90), (3651.42, 3654.46, 3643.65, 3651.92),
        (3651.12, 3655.79, 3646.71, 3649.74), (3650.42, 3660.21, 3649.10, 3656.27), (3656.36, 3659.65, 3633.21, 3638.53),
        (3639.03, 3643.25, 3630.29, 3633.05), (3632.90, 3639.94, 3628.54, 3636.89)]
HI, LO, LAST = 3716.48, 3628.54, 3636.89
I_JP, I_FADE, I_US = 5, 6, 17

def dur(f): return float(subprocess.check_output([FFPROBE, "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", os.path.join(D, f)]).decode().strip())
def words(f, off):
    try: return [(a + off, b + off, t) for a, b, t in json.load(open(os.path.join(D, f + ".words.json"), encoding="utf-8"))["slowa"]]
    except Exception: return []
GAP = 0.10
def dw(f):
    try: return min(dur(f), json.load(open(os.path.join(D, f + ".words.json"), encoding="utf-8"))["slowa"][-1][1] + 0.18)
    except Exception: return dur(f)
d1, dh, d2 = dw("g1.wav"), dw("h1.wav"), dw("g2.wav")
t_h = d1 + GAP; t_2 = t_h + dh + GAP; T = t_2 + d2 + 0.5
WG1, WH, WG2 = words("g1.wav", 0), words("h1.wav", t_h), words("g2.wav", t_2)
def at(ws, key, default):
    for a, b, t in ws:
        if key.lower() in t.lower(): return a
    return default
k_here = at(WG1, "here", d1 * 0.6)
k_fade = at(WG2, "faded", t_2 + d2 * 0.12); k_fed = at(WG2, "Fed", t_2 + d2 * 0.2); k_gold2 = at(WG2[6:], "gold", t_2 + d2 * 0.33)
k_data = at(WG2, "data", t_2 + d2 * 0.45); k_wait = at(WG2, "wait", t_2 + d2 * 0.6)
k_ton = at(WG2, "Tonight", t_2 + d2 * 0.72); k_tom = at(WG2, "Tomorrow", t_2 + d2 * 0.88)
AV1 = min(1.9, k_here)
print("T=%.2f d1=%.2f dh=%.2f d2=%.2f" % (T, d1, dh, d2))

def load(f, blur=0, dark=1.0):
    p = os.path.join(D, f)
    im = Image.open(p).convert("RGB") if os.path.exists(p) else Image.new("RGB", (768, 1344), (10, 30, 50))
    s = max(W / im.width, H / im.height) * 1.15
    im = im.resize((int(im.width * s), int(im.height * s)), Image.LANCZOS)
    if blur: im = im.filter(ImageFilter.GaussianBlur(blur))
    if dark != 1.0: im = ImageEnhance.Brightness(im).enhance(dark)
    return im
AV_A = load("d19_hologram_point.jpg"); AV_B = load("d5_notebook.jpg")
BG = load("d19_hologram_point.jpg", blur=20, dark=0.33)
BG = Image.blend(BG, Image.new("RGB", BG.size, (6, 30, 60)), 0.45)
BG2 = load("d5_notebook.jpg", blur=20, dark=0.30)
BG2 = Image.blend(BG2, Image.new("RGB", BG2.size, (6, 30, 60)), 0.40)

def kb(im, t, t0, t1, z0=1.0, z1=1.09, dx=0):
    p = max(0, min(1, (t - t0) / max(0.01, t1 - t0))); z = z0 + (z1 - z0) * p
    cw, ch = min(int(im.width / z), im.width), min(int(im.height / z), im.height)
    r = W / H
    if cw / ch > r: cw = int(ch * r)
    else: ch = int(cw / r)
    x = (im.width - cw) // 2 + int(dx * p * 40); y = (im.height - ch) // 2
    return im.crop((x, y, x + cw, y + ch)).resize((W, H), Image.BILINEAR)

def glow_text(img, xy, txt, f, col, anchor="mm", g=10, stroke=3):
    lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    d.text(xy, txt, font=f, fill=col + (255,), anchor=anchor)
    sm = lay.resize((W // 3, H // 3), Image.BILINEAR).filter(ImageFilter.GaussianBlur(max(1, g / 3))).resize((W, H), Image.BILINEAR)
    img.alpha_composite(sm); img.alpha_composite(sm)
    ImageDraw.Draw(img).text(xy, txt, font=f, fill=WHITE + (255,), anchor=anchor, stroke_width=stroke, stroke_fill=(col if col != WHITE else (0, 20, 45)) + (255,))

random.seed(23); PARTS = [(random.random() * W, random.random() * H, random.random() * 2 + 1, random.random()) for _ in range(70)]
def particles(img, t):
    d = ImageDraw.Draw(img)
    for x, y, r, ph in PARTS:
        yy = (y - t * 60 * (0.5 + ph)) % H; a = int(120 + 100 * math.sin(t * 3 + ph * 6))
        d.ellipse((x - r, yy - r, x + r, yy + r), fill=B + (max(0, a),))

CX0, CX1, CY0, CY1 = 90, 960, 640, 1400
PMIN, PMAX = 3620, 3725
def py(p): return CY1 - (p - PMIN) / (PMAX - PMIN) * (CY1 - CY0)
def bx(i): return CX0 + (i + 0.5) * (CX1 - CX0) / len(BARS)

def chart(img, t, n_vis, hilo=0.0, jp=0.0, us=0.0, pulse=False, l3640=0.0):
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    d.rounded_rectangle((CX0 - 40, CY0 - 120, CX1 + 70, CY1 + 90), 30, fill=(4, 14, 30, 170), outline=A + (120,), width=3)
    for p in range(3630, 3721, 15):
        d.line((CX0, py(p), CX1, py(p)), fill=(60, 100, 140, 70), width=1)
        d.text((CX1 + 8, py(p)), f"{p:,}", font=font(22, False), fill=(150, 190, 220, 170), anchor="lm")
    if hilo > 0:
        lx = CX0 + (CX1 - CX0) * min(1, hilo)
        for p in (HI, LO):
            for xx in range(CX0, int(lx), 22): d.line((xx, py(p), min(xx + 12, lx), py(p)), fill=PINK + (230,), width=4)
    if l3640 > 0:
        lx = CX0 + (CX1 - CX0) * min(1, l3640)
        d.line((CX0, py(3640), lx, py(3640)), fill=GOLD + (230,), width=4)
    cw = (CX1 - CX0) / len(BARS) * 0.62
    for i, (o, h, l, c) in enumerate(BARS):
        k = n_vis - i
        if k <= 0: break
        a = int(255 * min(1, k)); col = A if c >= o else RED; x = bx(i)
        d.line((x, py(h), x, py(l)), fill=col + (a,), width=3)
        d.rectangle((x - cw / 2, py(max(o, c)), x + cw / 2, max(py(min(o, c)), py(max(o, c)) + 3)), fill=col + (a,))
    d.text((CX0, CY0 - 95), "GOLD  XAU/USD  ·  1H  ·  18.12", font=font(28), fill=(200, 230, 255, 230))
    d.text((CX0, CY1 + 30), "ASIA", font=font(24, False), fill=(170, 200, 230, 200))
    d.text((bx(8), CY1 + 30), "LONDON", font=font(24, False), fill=(170, 200, 230, 200))
    d.text((bx(16), CY1 + 30), "US", font=font(24, False), fill=(170, 200, 230, 200))
    gl = lay.resize((W // 2, H // 2), Image.BILINEAR).filter(ImageFilter.GaussianBlur(3)).resize((W, H), Image.BILINEAR)
    img.alpha_composite(gl); img.alpha_composite(lay)
    d = ImageDraw.Draw(img)
    if jp > 0:
        x, y = bx(I_JP), py(3711.54); r = 26 + 8 * math.sin(t * 8)
        d.ellipse((x - r, y - r, x + r, y + r), outline=GOLD + (255,), width=5)
        glow_text(img, (x + 40, y - 70), "JAPAN HIKE", font(46), GOLD, g=8, stroke=2)
    if us > 0:
        x, y = bx(I_US), py(3633.21); r = 26 + 8 * math.sin(t * 8)
        d.ellipse((x - r, y - r, x + r, y + r), outline=RED + (255,), width=5)
        glow_text(img, (x - 150, y + 70), "FED TALK", font(46), RED, g=8, stroke=2)
    if pulse:
        x, y = bx(len(BARS) - 1), py(LAST); r = 14 + 10 * (0.5 + 0.5 * math.sin(t * 7))
        d.ellipse((x - r, y - r, x + r, y + r), outline=WHITE + (255,), width=4)
    if hilo > 0.6:
        glow_text(img, (CX0 + 20, py(HI) - 40), "HIGH $3,716", font(40), PINK, anchor="lm", g=6, stroke=2)
        glow_text(img, (CX0 + 20, py(LO) + 40), "LOW $3,629", font(40), PINK, anchor="lm", g=6, stroke=2)
    if l3640 > 0.6:
        glow_text(img, (CX1 - 10, py(3640) - 40), "$3,640", font(40), GOLD, anchor="rm", g=6, stroke=2)

ALLW = WG1 + WH + WG2
def captions(img, t):
    cur = [i for i, (a, b, w) in enumerate(ALLW) if a <= t]
    if not cur: return
    i = cur[-1]
    if t > ALLW[i][1] + 0.6: return
    g0 = (i // 3) * 3; grp = ALLW[g0:g0 + 3]
    f = font(66, "imp"); txt = " ".join(w for _, _, w in grp).upper()
    d = ImageDraw.Draw(img); x = W / 2 - d.textlength(txt, font=f) / 2; y = 1560
    hexa = ALLW[i] in WH
    for j, (a, b, w) in enumerate(grp):
        s = w.upper() + " "; on = (g0 + j) == i
        col = (PINK if on else WHITE) if hexa else (B if on else WHITE)
        d.text((x, y), s, font=f, fill=col + (255,), stroke_width=6, stroke_fill=(0, 12, 30, 255))
        x += d.textlength(s, font=f)

def frame(t):
    if t < AV1:                                    # boss, eye contact + hook
        base = kb(AV_A, t, 0, AV1, 1.0, 1.07).convert("RGBA")
        sh = Image.new("RGBA", (W, H), (0, 0, 0, 0)); ImageDraw.Draw(sh).rectangle((0, 1040, W, 1460), fill=(0, 10, 25, 175)); base.alpha_composite(sh)
        glow_text(base, (W / 2, 1150), "GOLD  -$77", font(140, "imp"), RED, g=14)
        glow_text(base, (W / 2, 1320), "IN ONE DAY", font(118, "imp"), A, g=14)
    else:
        base = kb(BG if t < k_ton else BG2, t, AV1, T, 1.0, 1.12, dx=1).convert("RGBA")
        particles(base, t)
        if t < t_h:                                # flash: whole day
            chart(base, t, len(BARS), jp=1, us=1, pulse=True)
            glow_text(base, (W / 2, 260), "HERE'S WHY", font(130, "imp"), A, g=14)
            glow_text(base, (W / 2, 400), "-2.1% TODAY", font(90, "imp"), RED, g=12)
        elif t < t_2:                              # Hexa: high / low
            chart(base, t, len(BARS), hilo=(t - t_h) / max(0.1, dh) * 1.5)
            glow_text(base, (W / 2, 250), "THE RANGE", font(120, "imp"), PINK, g=14)
            d = ImageDraw.Draw(base); d.rounded_rectangle((W / 2 - 150, 340, W / 2 + 150, 400), 30, fill=(50, 10, 50, 200), outline=PINK + (255,), width=3)
            for k in range(9):
                hh = 10 + 18 * abs(math.sin(t * 9 + k)); d.line((W / 2 - 100 + k * 25, 370 - hh * 0.8, W / 2 - 100 + k * 25, 370 + hh * 0.8), fill=PINK + (255,), width=6)
        elif t < k_fade:                           # Japan hike spike
            p = (t - t_2) / max(0.1, k_fade - t_2)
            chart(base, t, 1 + p * (I_JP + 0.5), jp=1 if p > 0.5 else 0)
            glow_text(base, (W / 2, 260), "JAPAN HIKES", font(120, "imp"), GOLD, g=14)
            glow_text(base, (W / 2, 400), "GOLD SPIKES", font(96, "imp"), A, g=12)
        elif t < k_fed:
            p = (t - k_fade) / max(0.1, k_fed - k_fade)
            chart(base, t, I_JP + 1 + p * 3, jp=1)
            glow_text(base, (W / 2, 300), "...THEN FADES", font(120, "imp"), RED, g=14)
        elif t < k_gold2:                          # Fed talk
            p = (t - k_fed) / max(0.1, k_gold2 - k_fed)
            chart(base, t, I_JP + 4 + p * (I_US - I_JP - 3), jp=1)
            glow_text(base, (W / 2, 250), "FED: MORE HIKES?", font(104, "imp"), RED, g=14)
            glow_text(base, (W / 2, 380), "(REPORTEDLY)", font(60), WHITE, g=6, stroke=2)
        elif t < k_data:
            p = (t - k_gold2) / max(0.1, k_data - k_gold2)
            chart(base, t, I_US + 0.5 + p * 3, jp=1, us=1, l3640=p * 2, pulse=p > 0.7)
            glow_text(base, (W / 2, 260), "BREAKS $3,640", font(120, "imp"), GOLD, g=14)
        elif t < k_wait:
            chart(base, t, len(BARS), jp=1, us=1, pulse=True)
            glow_text(base, (W / 2, 250), "THE FIRST CANDLE", font(110, "imp"), WHITE, g=10)
            glow_text(base, (W / 2, 400), "LIES", font(150, "imp"), RED, g=16)
        elif t < k_ton:                            # wait 15 min - clock
            sh = Image.new("RGBA", (W, H), (0, 0, 0, 0)); ImageDraw.Draw(sh).rectangle((0, 0, W, H), fill=(0, 8, 20, 120)); base.alpha_composite(sh)
            p = (t - k_wait) / max(0.1, k_ton - k_wait)
            cx, cy, R = W / 2, 900, 260; d = ImageDraw.Draw(base)
            d.ellipse((cx - R, cy - R, cx + R, cy + R), outline=A + (255,), width=10)
            d.pieslice((cx - R + 20, cy - R + 20, cx + R - 20, cy + R - 20), -90, -90 + 90 * min(1, p * 1.3), fill=A + (120,))
            ang = math.radians(-90 + 90 * min(1, p * 1.3)); d.line((cx, cy, cx + (R - 40) * math.cos(ang), cy + (R - 40) * math.sin(ang)), fill=WHITE + (255,), width=8)
            glow_text(base, (W / 2, 300), "WAIT 15 MIN", font(130, "imp"), A, g=16)
            glow_text(base, (W / 2, 1290), "AFTER THE RELEASE", font(80, "imp"), WHITE, g=8)
        elif t < k_tom:                            # do-it-yourself step
            base = kb(AV_B, t, k_ton, k_tom, 1.04, 1.12).convert("RGBA")
            sh = Image.new("RGBA", (W, H), (0, 0, 0, 0)); ImageDraw.Draw(sh).rounded_rectangle((60, 160, W - 60, 760), 40, fill=(2, 15, 35, 210), outline=A + (255,), width=4); base.alpha_composite(sh)
            glow_text(base, (W / 2, 260), "TONIGHT", font(90, "imp"), A, g=12)
            p = (t - k_ton) / max(0.1, k_tom - k_ton)
            glow_text(base, (W / 2, 440), "1  OPEN THE CALENDAR", font(72, "imp"), WHITE, g=8)
            if p > 0.35: glow_text(base, (W / 2, 620), "2  MARK RELEASE TIMES", font(72, "imp"), WHITE, g=8)
        else:                                      # tomorrow
            chart(base, t, len(BARS), jp=1, us=1, pulse=True)
            sh = Image.new("RGBA", (W, H), (0, 0, 0, 0)); ImageDraw.Draw(sh).rectangle((0, 0, W, H), fill=(0, 8, 20, 160)); base.alpha_composite(sh)
            glow_text(base, (W / 2, 560), "TOMORROW", font(150, "imp"), A, g=18)
            glow_text(base, (W / 2, 740), "THE WEEKLY TRAP", font(110, "imp"), GOLD, g=14)
            glow_text(base, (W / 2, 960), "DAY 23  ·  @ERL.GREY83", font(54), WHITE, g=6, stroke=2)
    ImageDraw.Draw(base).text((40, 1850), "Educational only. Not financial advice.", font=font(28, False), fill=(200, 215, 230, 200))
    captions(base, t)
    return base.convert("RGB")

if __name__ == "__main__":
    out = os.path.join(D, "reel_raw.mp4")
    if len(sys.argv) > 2 and sys.argv[2] == "preview":
        for tt in [0.0, 1.0, t_h - 0.3, t_h + dh * 0.7, k_fade - 0.2, k_fed - 0.2, k_gold2 - 0.2, k_data - 0.2, k_wait - 0.2, k_ton - 0.2, k_tom - 0.2, T - 0.3]:
            frame(tt).save(os.path.join(D, "prev_%05.2f.jpg" % tt), quality=85)
        sys.exit()
    voice = os.path.join(D, "voice.wav")
    subprocess.run([FFMPEG, "-y", "-v", "error", "-i", os.path.join(D, "g1.wav"), "-i", os.path.join(D, "h1.wav"), "-i", os.path.join(D, "g2.wav"), "-filter_complex",
                    f"[0]aresample=44100,atrim=0:{d1:.3f},apad=pad_dur={GAP}[a0];[1]aresample=44100,atrim=0:{dh:.3f},apad=pad_dur={GAP}[a1];[2]aresample=44100,atrim=0:{d2:.3f},apad=pad_dur=0.5[a2];[a0][a1][a2]concat=n=3:v=0:a=1,atrim=0:{T:.3f}[o]",
                    "-map", "[o]", voice], check=True)
    # cichy podklad (README 5b)
    subprocess.run([sys.executable, os.path.join(REPO, "tools", "reel", "music.py"), str(T + 1), "gold"], cwd=D, check=True)
    mel = os.path.join(D, "melody_fx.wav")
    subprocess.run([FFMPEG, "-y", "-v", "error", "-i", os.path.join(D, "melody.wav"), "-af", "lowpass=f=3500,aecho=0.8:0.55:380|760:0.3|0.2,afade=t=in:d=0.25", mel], check=True)
    aud = os.path.join(D, "audio_mix.wav")
    subprocess.run([FFMPEG, "-y", "-v", "error", "-i", mel, "-i", voice, "-filter_complex",
                    "[0]volume=0.40[m];[1]aresample=44100,aformat=channel_layouts=stereo,equalizer=f=150:t=q:w=1:g=2.5,acompressor=threshold=0.12:ratio=3:attack=5:release=120,aecho=0.8:0.25:40:0.12,asplit[v1][v2];"
                    "[m][v1]sidechaincompress=threshold=0.03:ratio=2:attack=40:release=350[duck];[duck][v2]amix=inputs=2:normalize=0:weights=1 1.5,loudnorm=I=-14:TP=-1.5:LRA=7,aresample=44100,atrim=0:" + f"{T:.3f}[o]",
                    "-map", "[o]", aud], check=True)
    p = subprocess.Popen([FFMPEG, "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-i", aud,
                          "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", out], stdin=subprocess.PIPE)
    n = int(T * FPS)
    for i in range(n): p.stdin.write(frame(i / FPS).tobytes())
    p.stdin.close(); p.wait()
    frame(0.4).save(os.path.join(D, "cover.jpg"), quality=92)
    print("ok", out, n)
