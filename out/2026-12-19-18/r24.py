# 18:00 test "20 s" renderer - Day 24 (19.12.2026), Saturday: the weekly trap (gold week 14-18.12)
# usage: python r24.py <folder> [preview]   (folder: g1.wav h1.wav g2.wav + .words.json, bars.txt, d19_desk_lowangle.jpg, d7_notebook_amber.jpg)
# Podklad (README 5b): music.py <T+1> calm, lowpass+aecho, volume 0.40, sidechain, loudnorm -14. Paleta sob indygo.
import sys, os, json, math, random, subprocess
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance

D = sys.argv[1]; FFMPEG = os.environ.get("FFMPEG", "ffmpeg"); FFPROBE = os.environ.get("FFPROBE", "ffprobe")
REPO = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
W, H, FPS = 1080, 1920, 30
A = (91, 91, 255); B = (154, 140, 255); GOLD = (255, 200, 70); RED = (255, 70, 90); GREEN = (60, 230, 140); WHITE = (245, 248, 255); PINK = (255, 120, 220)
TINT = (14, 10, 48)
def font(sz, bold=True):
    for f in (["C:/Windows/Fonts/impact.ttf", "/usr/share/fonts/truetype/google-fonts/ofl/anton/Anton-Regular.ttf"] if bold == "imp" else []) + \
             ["C:/Windows/Fonts/arialbd.ttf", "/usr/share/fonts/opentype/inter/Inter-Bold.otf", "DejaVuSans-Bold.ttf"]:
        try: return ImageFont.truetype(f, sz)
        except Exception: pass
    return ImageFont.load_default()

# real XAU/USD 4h bars (Twelve Data), Mon 14.12 -> Fri close 18.12
ROWS = [l.strip().split(";") for l in open(os.path.join(D, "bars.txt")) if l.strip()]
BARS = [tuple(float(x) for x in r[1:5]) for r in ROWS]
DAYS = [(i, n) for i, n in zip([0, 6, 12, 18, 24], ["MON", "TUE", "WED", "THU", "FRI"])]
WHI, WLO, THU, CLOSE = 3748, 3614, 3720, 3655
I_LO, I_THU = 17, 23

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
k_fri = at(WG2, "Friday", t_2 + d2 * 0.22); k_one = at(WG2, "One", t_2 + d2 * 0.45)
k_mark = at(WG2, "Mark", t_2 + d2 * 0.68); k_tom = at(WG2, "Tomorrow", t_2 + d2 * 0.85)
AV1 = min(2.0, t_h - 0.05)
print("T=%.2f d1=%.2f dh=%.2f d2=%.2f" % (T, d1, dh, d2))

def load(f, blur=0, dark=1.0):
    p = os.path.join(D, f)
    im = Image.open(p).convert("RGB") if os.path.exists(p) else Image.new("RGB", (768, 1344), TINT)
    s = max(W / im.width, H / im.height) * 1.15
    im = im.resize((int(im.width * s), int(im.height * s)), Image.LANCZOS)
    if blur: im = im.filter(ImageFilter.GaussianBlur(blur))
    if dark != 1.0: im = ImageEnhance.Brightness(im).enhance(dark)
    return im
AV_A = load("d19_desk_lowangle.jpg"); AV_B = load("d7_notebook_amber.jpg")
BG = Image.blend(load("d19_desk_lowangle.jpg", blur=22, dark=0.32), Image.new("RGB", AV_A.size, (20, 14, 70)), 0.5)
BG2 = Image.blend(load("d7_notebook_amber.jpg", blur=22, dark=0.30), Image.new("RGB", AV_B.size, (20, 14, 70)), 0.45)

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
    ImageDraw.Draw(img).text(xy, txt, font=f, fill=WHITE + (255,), anchor=anchor, stroke_width=stroke, stroke_fill=(col if col != WHITE else (10, 8, 40)) + (255,))

random.seed(24); PARTS = [(random.random() * W, random.random() * H, random.random() * 2 + 1, random.random()) for _ in range(70)]
def particles(img, t):
    d = ImageDraw.Draw(img)
    for x, y, r, ph in PARTS:
        yy = (y - t * 60 * (0.5 + ph)) % H; a = int(120 + 100 * math.sin(t * 3 + ph * 6))
        d.ellipse((x - r, yy - r, x + r, yy + r), fill=B + (max(0, a),))

CX0, CX1, CY0, CY1 = 90, 950, 640, 1400
PMIN, PMAX = 3600, 3760
def py(p): return CY1 - (p - PMIN) / (PMAX - PMIN) * (CY1 - CY0)
def bx(i): return CX0 + (i + 0.5) * (CX1 - CX0) / len(BARS)

def chart(img, t, n_vis, hilo=0.0, thu=False, lo=False, close=False, trap=False):
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    d.rounded_rectangle((CX0 - 40, CY0 - 120, CX1 + 80, CY1 + 90), 30, fill=(8, 6, 30, 175), outline=A + (140,), width=3)
    for p in range(3610, 3761, 25):
        d.line((CX0, py(p), CX1, py(p)), fill=(90, 90, 160, 70), width=1)
        d.text((CX1 + 8, py(p)), f"{p:,}", font=font(22, False), fill=(180, 180, 230, 170), anchor="lm")
    for i, n in DAYS:
        x = CX0 + i * (CX1 - CX0) / len(BARS)
        if i: d.line((x, CY0 - 10, x, CY1), fill=(90, 90, 160, 60), width=1)
        d.text((x + 8, CY1 + 30), n, font=font(24, False), fill=(190, 190, 235, 210))
    if hilo > 0:
        lx = CX0 + (CX1 - CX0) * min(1, hilo)
        for p, c in ((WHI, GREEN), (WLO, RED)):
            for xx in range(CX0, int(lx), 22): d.line((xx, py(p), min(xx + 12, lx), py(p)), fill=c + (235,), width=4)
    if trap:
        d.rectangle((bx(I_LO) - 10, py(THU) - 10, bx(I_THU) + 10, py(WLO) + 10), fill=PINK + (40,), outline=PINK + (200,), width=3)
    cw = (CX1 - CX0) / len(BARS) * 0.62
    for i, (o, h, l, c) in enumerate(BARS):
        k = n_vis - i
        if k <= 0: break
        a = int(255 * min(1, k)); col = GREEN if c >= o else RED; x = bx(i)
        d.line((x, py(h), x, py(l)), fill=col + (a,), width=3)
        d.rectangle((x - cw / 2, py(max(o, c)), x + cw / 2, max(py(min(o, c)), py(max(o, c)) + 3)), fill=col + (a,))
    d.text((CX0, CY0 - 95), "GOLD  XAU/USD  ·  4H  ·  14-18.12", font=font(28), fill=(220, 220, 255, 230))
    gl = lay.resize((W // 2, H // 2), Image.BILINEAR).filter(ImageFilter.GaussianBlur(3)).resize((W, H), Image.BILINEAR)
    img.alpha_composite(gl); img.alpha_composite(lay)
    d = ImageDraw.Draw(img)
    if hilo > 0.6:
        glow_text(img, (CX0 + 20, py(WHI) - 38), "HIGH $3,748", font(40), GREEN, anchor="lm", g=6, stroke=2)
        glow_text(img, (CX0 + 330, py(WLO) + 40), "LOW $3,614", font(40), RED, anchor="lm", g=6, stroke=2)
    if lo:
        x, y = bx(I_LO), py(3613.89); r = 22 + 6 * math.sin(t * 8)
        d.ellipse((x - r, y - r, x + r, y + r), outline=RED + (255,), width=5)
    if thu:
        x, y = bx(I_THU), py(3719.88); r = 24 + 8 * math.sin(t * 8)
        d.ellipse((x - r, y - r, x + r, y + r), outline=GOLD + (255,), width=5)
        glow_text(img, (x - 60, y - 70), "$3,720", font(46), GOLD, g=8, stroke=2)
    if close:
        x, y = bx(len(BARS) - 1), py(3655.01); r = 14 + 10 * (0.5 + 0.5 * math.sin(t * 7))
        d.ellipse((x - r, y - r, x + r, y + r), outline=WHITE + (255,), width=4)
        glow_text(img, (x - 40, y + 70), "$3,655", font(46), B, g=8, stroke=2)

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
        d.text((x, y), s, font=f, fill=col + (255,), stroke_width=6, stroke_fill=(6, 4, 30, 255))
        x += d.textlength(s, font=f)

def shade(base, a=140):
    sh = Image.new("RGBA", (W, H), (0, 0, 0, 0)); ImageDraw.Draw(sh).rectangle((0, 0, W, H), fill=(4, 2, 20, a)); base.alpha_composite(sh)

def frame(t):
    if t < AV1:                                    # boss, eye contact + hook
        base = kb(AV_A, t, 0, AV1, 1.0, 1.08).convert("RGBA")
        sh = Image.new("RGBA", (W, H), (0, 0, 0, 0)); ImageDraw.Draw(sh).rectangle((0, 1030, W, 1470), fill=(6, 4, 30, 180)); base.alpha_composite(sh)
        glow_text(base, (W / 2, 1140), "GOLD SET", font(140, "imp"), A, g=14)
        glow_text(base, (W / 2, 1320), "A TRAP", font(150, "imp"), PINK, g=16)
    else:
        base = kb(BG if t < k_mark else BG2, t, AV1, T, 1.0, 1.12, dx=1).convert("RGBA")
        particles(base, t)
        if t < t_h:                                # the week at a glance
            chart(base, t, len(BARS), close=True)
            glow_text(base, (W / 2, 260), "THIS WEEK", font(130, "imp"), A, g=14)
            glow_text(base, (W / 2, 400), "-2.1%", font(100, "imp"), RED, g=12)
        elif t < t_2:                              # Hexa: high / low
            chart(base, t, len(BARS), hilo=(t - t_h) / max(0.1, dh) * 1.6, lo=True)
            glow_text(base, (W / 2, 250), "THE RANGE", font(120, "imp"), PINK, g=14)
            d = ImageDraw.Draw(base); d.rounded_rectangle((W / 2 - 150, 340, W / 2 + 150, 400), 30, fill=(40, 10, 50, 200), outline=PINK + (255,), width=3)
            for k in range(9):
                hh = 10 + 18 * abs(math.sin(t * 9 + k)); d.line((W / 2 - 100 + k * 25, 370 - hh * 0.8, W / 2 - 100 + k * 25, 370 + hh * 0.8), fill=PINK + (255,), width=6)
        elif t < k_fri:                            # Thursday bounce
            p = (t - t_2) / max(0.1, k_fri - t_2)
            chart(base, t, I_LO + 1 + p * (I_THU - I_LO), hilo=1, lo=True, thu=p > 0.6)
            glow_text(base, (W / 2, 250), "THURSDAY", font(120, "imp"), GREEN, g=14)
            glow_text(base, (W / 2, 390), "THE BOTTOM?", font(100, "imp"), WHITE, g=10)
        elif t < k_one:                            # Friday erased it
            p = (t - k_fri) / max(0.1, k_one - k_fri)
            chart(base, t, I_THU + 1 + p * (len(BARS) - I_THU), hilo=1, thu=True, close=p > 0.8)
            glow_text(base, (W / 2, 250), "FRIDAY", font(120, "imp"), RED, g=14)
            glow_text(base, (W / 2, 390), "ERASED IT", font(110, "imp"), RED, g=12)
        elif t < k_mark:                           # lesson
            chart(base, t, len(BARS), hilo=1, thu=True, trap=True)
            shade(base, 90)
            glow_text(base, (W / 2, 230), "ONE GREEN DAY", font(110, "imp"), GREEN, g=12)
            glow_text(base, (W / 2, 370), "IS NOT A REVERSAL", font(96, "imp"), PINK, g=14)
        elif t < k_tom:                            # do-it-yourself step
            base = kb(AV_B, t, k_mark, k_tom, 1.04, 1.12).convert("RGBA")
            sh = Image.new("RGBA", (W, H), (0, 0, 0, 0)); ImageDraw.Draw(sh).rounded_rectangle((60, 160, W - 60, 760), 40, fill=(8, 6, 36, 215), outline=A + (255,), width=4); base.alpha_composite(sh)
            glow_text(base, (W / 2, 260), "BEFORE MONDAY", font(90, "imp"), A, g=12)
            p = (t - k_mark) / max(0.1, k_tom - k_mark)
            glow_text(base, (W / 2, 440), "MARK HIGH  $3,748", font(76, "imp"), GREEN, g=8)
            if p > 0.35: glow_text(base, (W / 2, 620), "MARK LOW  $3,614", font(76, "imp"), RED, g=8)
        else:                                      # tomorrow
            chart(base, t, len(BARS), hilo=1, close=True)
            shade(base, 165)
            glow_text(base, (W / 2, 560), "TOMORROW", font(150, "imp"), A, g=18)
            glow_text(base, (W / 2, 740), "THE NEW WEEK'S MAP", font(100, "imp"), GOLD, g=14)
            glow_text(base, (W / 2, 960), "DAY 24  ·  @ERL.GREY83", font(54), WHITE, g=6, stroke=2)
    ImageDraw.Draw(base).text((40, 1850), "Educational only. Not financial advice.", font=font(28, False), fill=(210, 210, 235, 200))
    captions(base, t)
    return base.convert("RGB")

if __name__ == "__main__":
    out = os.path.join(D, "reel_raw.mp4")
    if len(sys.argv) > 2 and sys.argv[2] == "preview":
        for tt in [0.0, 1.0, t_h - 0.2, t_h + dh * 0.7, k_fri - 0.2, k_one - 0.2, k_mark - 0.2, k_tom - 0.2, T - 0.3]:
            frame(tt).save(os.path.join(D, "prev_%05.2f.jpg" % tt), quality=85)
        sys.exit()
    voice = os.path.join(D, "voice.wav")
    subprocess.run([FFMPEG, "-y", "-v", "error", "-i", os.path.join(D, "g1.wav"), "-i", os.path.join(D, "h1.wav"), "-i", os.path.join(D, "g2.wav"), "-filter_complex",
                    f"[0]aresample=44100,atrim=0:{d1:.3f},apad=pad_dur={GAP}[a0];[1]aresample=44100,atrim=0:{dh:.3f},apad=pad_dur={GAP}[a1];[2]aresample=44100,atrim=0:{d2:.3f},apad=pad_dur=0.5[a2];[a0][a1][a2]concat=n=3:v=0:a=1,atrim=0:{T:.3f}[o]",
                    "-map", "[o]", voice], check=True)
    subprocess.run([sys.executable, os.path.join(REPO, "tools", "reel", "music.py"), str(T + 1), "calm"], cwd=D, check=True)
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
