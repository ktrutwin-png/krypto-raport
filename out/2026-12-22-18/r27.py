# 18:00 test "20 s" renderer - Day 27 (22.12.2026), Tuesday: hot world story (US 10y yield reportedly >5%) and what it did to gold; Twelve Data XAU/USD 30m
# usage: python r26.py <folder> [preview]   (folder: g1.wav h1.wav g2.wav + .words.json, bars.txt, d7_snow_window.jpg, d5_dawn.jpg, d13_train_window.jpg, d9_kitchen_dawn.jpg (kazdy obraz raz))
# Podklad (README 5b): music.py <T+1> calm, lowpass+aecho, volume 0.40, sidechain, loudnorm -14. Paleta pon czerwony; miks wg zmiany szefa 20.12 (vol 0.28, ratio 3, weights 1 2.2).
import sys, os, json, math, random, subprocess
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance

D = sys.argv[1]; FFMPEG = os.environ.get("FFMPEG", "ffmpeg"); FFPROBE = os.environ.get("FFPROBE", "ffprobe")
REPO = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
W, H, FPS = 1080, 1920, 30
A = (255, 138, 31); B = (255, 190, 110); GOLD = (255, 200, 70); RED = (255, 70, 90); GREEN = (60, 230, 140); WHITE = (245, 248, 255); HX = (255, 110, 200)
TINT = (60, 30, 10)
def font(sz, bold=True):
    for f in (["C:/Windows/Fonts/impact.ttf", "/usr/share/fonts/truetype/google-fonts/ofl/anton/Anton-Regular.ttf"] if bold == "imp" else []) + \
             ["C:/Windows/Fonts/arialbd.ttf", "/usr/share/fonts/opentype/inter/Inter-Bold.otf", "DejaVuSans-Bold.ttf"]:
        try: return ImageFont.truetype(f, sz)
        except Exception: pass
    return ImageFont.load_default()

# real XAU/USD 30-min bars Mon 21.12 22:00 UTC - Tue 22.12 16:00 UTC (Twelve Data, converted from UTC+11)
ROWS = [l.strip().split(";") for l in open(os.path.join(D, "bars.txt")) if l.strip()]
BARS = [tuple(float(x) for x in r[1:5]) for r in ROWS]
HI, LO = 3630.0, 3567.6
VAH, VAL = HI, LO
IHI = max(range(len(BARS)), key=lambda i: BARS[i][1]); ILO = min(range(len(BARS)), key=lambda i: BARS[i][2])
SESS = [(0, "ASIA"), (20, "LONDON"), (31, "NEW YORK")]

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
k_chr = at(WG2, "Christmas", t_2 + d2 * 0.3)
k_mark = at(WG2, "Draw", t_2 + d2 * 0.65); k_tom = at(WG2, "Tomorrow", t_2 + d2 * 0.85)
k_hi, k_lo, k_mid = at(WH, "High", t_h), at(WH, "Low", t_h + dh * 0.35), at(WH, "Middle", t_h + dh * 0.7)
AV1 = min(2.0, t_h - 0.05)
print("T=%.2f d1=%.2f dh=%.2f d2=%.2f" % (T, d1, dh, d2))

k_fail = at(WG2, "dollar", t_2 + d2 * 0.35); k_rule = at(WG2, "pays", t_2 + 0.05)
k_mark = at(WG2, "step", t_2 + d2 * 0.65); k_tom = next((a for a, b, w in WG2 if w == "Tomorrow"), t_2 + d2 * 0.88)
k_top, k_bot = at(WH, "High", t_h + 0.05), at(WH, "Low", t_h + dh * 0.5)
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
AV_A = load("d7_snow_window.jpg"); AV_B = load("d9_kitchen_dawn.jpg"); AV_C = load("d11_metro.jpg")
_b1 = load("d5_dawn.jpg", blur=16, dark=0.40); _b2 = load("d13_train_window.jpg", blur=16, dark=0.40)
BG = Image.blend(_b1, Image.new("RGB", _b1.size, (60, 28, 6)), 0.4)
BG2 = Image.blend(_b2, Image.new("RGB", _b2.size, (60, 28, 6)), 0.35)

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
    ImageDraw.Draw(img).text(xy, txt, font=f, fill=WHITE + (255,), anchor=anchor, stroke_width=stroke, stroke_fill=(col if col != WHITE else (40, 8, 12)) + (255,))

random.seed(27); PARTS = [(random.random() * W, random.random() * H, random.random() * 2 + 1, random.random()) for _ in range(70)]
def particles(img, t):
    d = ImageDraw.Draw(img)
    for x, y, r, ph in PARTS:
        yy = (y - t * 60 * (0.5 + ph)) % H; a = int(120 + 100 * math.sin(t * 3 + ph * 6))
        d.ellipse((x - r, yy - r, x + r, yy + r), fill=B + (max(0, a),))

CX0, CX1, CY0, CY1 = 90, 950, 640, 1400
PMIN, PMAX = 3560, 3640
def py(p): return CY1 - (p - PMIN) / (PMAX - PMIN) * (CY1 - CY0)
def bx(i): return CX0 + (i + 0.5) * (CX1 - CX0) / len(BARS)

def chart(img, t, top=0.0, bot=0.0, zone=False, pulse=False, nbars=None, hi=False, lo=False, lab=True):
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    d.rounded_rectangle((CX0 - 40, CY0 - 120, CX1 + 80, CY1 + 90), 30, fill=(34, 16, 6, 180), outline=A + (140,), width=3)
    for p in range(3560, 3641, 20):
        d.line((CX0, py(p), CX1, py(p)), fill=(190, 140, 90, 70), width=1)
        d.text((CX1 + 8, py(p)), f"{p:,}", font=font(22, False), fill=(245, 220, 190, 170), anchor="lm")
    for i, n in SESS:
        x = CX0 + i * (CX1 - CX0) / len(BARS)
        if i: d.line((x, CY0 - 10, x, CY1), fill=(210, 160, 110, 70), width=1)
        d.text((x + 8, CY1 + 30), n, font=font(24, False), fill=(250, 225, 195, 210))
    if zone:
        a = int(40 + (30 * math.sin(t * 6) if pulse else 0))
        d.rectangle((CX0, py(VAH), CX1 + 60, py(VAL)), fill=GOLD + (max(15, a),), outline=GOLD + (150,), width=2)
    cw = (CX1 - CX0) / len(BARS) * 0.62
    for i, (o, h, l, c) in enumerate(BARS[:nbars] if nbars else BARS):
        col = GREEN if c >= o else RED; x = bx(i)
        d.line((x, py(h), x, py(l)), fill=col + (230,), width=3)
        d.rectangle((x - cw / 2, py(max(o, c)), x + cw / 2, max(py(min(o, c)), py(max(o, c)) + 3)), fill=col + (230,))
    for p, c, p0 in ((VAH, GREEN, top), (VAL, RED, bot)):
        lx = CX0 + (CX1 + 60 - CX0) * max(0, min(1, p0))
        for xx in range(CX0, int(lx), 22): d.line((xx, py(p), min(xx + 12, lx), py(p)), fill=c + (240,), width=5)
    d.text((CX0, CY0 - 95), "GOLD  XAU/USD  ·  30M  ·  TUE 22.12 (UTC)", font=font(28), fill=(255, 235, 210, 230))
    gl = lay.resize((W // 2, H // 2), Image.BILINEAR).filter(ImageFilter.GaussianBlur(3)).resize((W, H), Image.BILINEAR)
    img.alpha_composite(gl); img.alpha_composite(lay)
    d = ImageDraw.Draw(img)
    if lab:
        if top > 0.5: glow_text(img, (CX0 + 330, py(VAH) - 34), "HIGH  $3,630", font(40), GREEN, anchor="lm", g=6, stroke=2)
        if bot > 0.5: glow_text(img, (CX0 + 330, py(VAL) + 40), "LOW  $3,568", font(40), RED, anchor="lm", g=6, stroke=2)
    r = 14 + 10 * (0.5 + 0.5 * math.sin(t * 7))
    if hi:
        x, y = bx(IHI), py(HI); d.ellipse((x - r, y - r, x + r, y + r), outline=WHITE + (255,), width=4)
        glow_text(img, (x + 130, y - 40), "$3,630", font(44), GREEN, g=8, stroke=2)
    if lo:
        x, y = bx(ILO), py(LO); d.ellipse((x - r, y - r, x + r, y + r), outline=WHITE + (255,), width=4)
        glow_text(img, (x - 60, y + 60), "$3,568", font(46), RED, g=8, stroke=2)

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
        col = (HX if on else WHITE) if hexa else (GOLD if on else WHITE)
        d.text((x, y), s, font=f, fill=col + (255,), stroke_width=6, stroke_fill=(30, 12, 2, 255))
        x += d.textlength(s, font=f)

def shade(base, a=140):
    sh = Image.new("RGBA", (W, H), (0, 0, 0, 0)); ImageDraw.Draw(sh).rectangle((0, 0, W, H), fill=(20, 8, 2, a)); base.alpha_composite(sh)

def lp(t, k, d=0.6): return (t - k) / d
def frame(t):
    if t < AV1:                                    # boss at the desk + hook
        base = kb(AV_A, t, 0, AV1, 1.0, 1.08).convert("RGBA")
        sh = Image.new("RGBA", (W, H), (0, 0, 0, 0)); ImageDraw.Draw(sh).rectangle((0, 1030, W, 1470), fill=(40, 18, 4, 185)); base.alpha_composite(sh)
        glow_text(base, (W / 2, 1140), "YIELDS 5%+", font(150, "imp"), A, g=14)
        glow_text(base, (W / 2, 1320), "GOLD SLIPPED", font(130, "imp"), GOLD, g=16)
    else:
        base = kb(BG if t < t_2 else BG2, t, AV1, T, 1.0, 1.12, dx=1).convert("RGBA")
        particles(base, t)
        if t < t_h:
            n = max(3, min(len(BARS), int(3 + (len(BARS) - 3) * (t - AV1) / max(0.3, t_h - AV1))))
            chart(base, t, nbars=n, lab=False)
            glow_text(base, (W / 2, 250), "US 10Y YIELD", font(120, "imp"), A, g=14)
            glow_text(base, (W / 2, 390), "ABOVE 5% (REPORTEDLY)", font(78, "imp"), GOLD, g=12)
        elif t < t_2:                              # Hexa draws Friday's value area
            tp, bt = lp(t, k_top), lp(t, k_bot)
            chart(base, t, top=tp, bot=bt)
            glow_text(base, (W / 2, 250), "HEXA", font(120, "imp"), HX, g=14)
            d = ImageDraw.Draw(base); d.rounded_rectangle((W / 2 - 150, 340, W / 2 + 150, 400), 30, fill=(60, 10, 40, 200), outline=HX + (255,), width=3)
            for k in range(9):
                hh = 10 + 18 * abs(math.sin(t * 9 + k)); d.line((W / 2 - 100 + k * 25, 370 - hh * 0.8, W / 2 - 100 + k * 25, 370 + hh * 0.8), fill=HX + (255,), width=6)
        elif t < k_fail:                           # why, crossed to the bottom
            chart(base, t, 9, 9, hi=True, lo=True, lab=False)
            shade(base, 70)
            glow_text(base, (W / 2, 230), "GOLD PAYS NO INTEREST", font(96, "imp"), GOLD, g=12)
            glow_text(base, (W / 2, 370), "YIELDS UP · GOLD OFTEN DOWN", font(70, "imp"), WHITE, g=12)
        elif t < k_mark:                           # dollar
            base = kb(AV_C, t, k_fail, k_mark, 1.02, 1.12, dx=-1).convert("RGBA")
            sh = Image.new("RGBA", (W, H), (0, 0, 0, 0)); ImageDraw.Draw(sh).rounded_rectangle((60, 170, W - 60, 820), 40, fill=(40, 18, 4, 210), outline=A + (255,), width=4); base.alpha_composite(sh)
            glow_text(base, (W / 2, 290), "DOLLAR FIRM", font(130, "imp"), A, g=12)
            glow_text(base, (W / 2, 450), "EUR/USD  ~1.070", font(80, "imp"), WHITE, g=8)
            p = (t - k_fail) / max(0.1, k_mark - k_fail)
            if p > 0.3: glow_text(base, (W / 2, 610), "US INFLATION DATA", font(76, "imp"), GOLD, g=8)
            if p > 0.3: glow_text(base, (W / 2, 720), "TOMORROW", font(76, "imp"), GOLD, g=8)
        elif t < k_tom:                            # do-it-yourself step
            base = kb(AV_B, t, k_mark, k_tom, 1.04, 1.12).convert("RGBA")
            sh = Image.new("RGBA", (W, H), (0, 0, 0, 0)); ImageDraw.Draw(sh).rounded_rectangle((60, 160, W - 60, 760), 40, fill=(40, 18, 4, 215), outline=A + (255,), width=4); base.alpha_composite(sh)
            glow_text(base, (W / 2, 260), "YOUR STEP", font(110, "imp"), A, g=12)
            p = (t - k_mark) / max(0.1, k_tom - k_mark)
            glow_text(base, (W / 2, 430), "ADD THE 10Y YIELD", font(84, "imp"), GOLD, g=8)
            if p > 0.35: glow_text(base, (W / 2, 600), "NEXT TO YOUR GOLD CHART", font(72, "imp"), WHITE, g=8)
        else:                                      # tomorrow
            chart(base, t, 9, 9, lab=False)
            shade(base, 165)
            glow_text(base, (W / 2, 560), "TOMORROW", font(150, "imp"), A, g=18)
            glow_text(base, (W / 2, 740), "THE CRYPTO STORY", font(100, "imp"), GOLD, g=14)
            glow_text(base, (W / 2, 960), "DAY 27  ·  @ERL.GREY83", font(54), WHITE, g=6, stroke=2)
    ImageDraw.Draw(base).text((40, 1850), "Educational only. Not financial advice.", font=font(28, False), fill=(245, 225, 205, 200))
    captions(base, t)
    return base.convert("RGB")

if __name__ == "__main__":
    out = os.path.join(D, "reel_raw.mp4")
    if len(sys.argv) > 2 and sys.argv[2] == "preview":
        for tt in [0.0, 1.0, t_h - 0.2, t_h + dh * 0.8, t_2 + 1.5, k_fail + 1.5, k_mark - 0.2, k_mark + 2.5, T - 0.3]:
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
                    "[0]volume=0.28[m];[1]aresample=44100,aformat=channel_layouts=stereo,equalizer=f=150:t=q:w=1:g=2.5,acompressor=threshold=0.12:ratio=3:attack=5:release=120,aecho=0.8:0.25:40:0.12,asplit[v1][v2];"
                    "[m][v1]sidechaincompress=threshold=0.03:ratio=3:attack=30:release=350[duck];[duck][v2]amix=inputs=2:normalize=0:weights=1 2.2,loudnorm=I=-14:TP=-1.5:LRA=7,aresample=44100,atrim=0:" + f"{T:.3f}[o]",
                    "-map", "[o]", aud], check=True)
    p = subprocess.Popen([FFMPEG, "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-i", aud,
                          "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", out], stdin=subprocess.PIPE)
    n = int(T * FPS)
    for i in range(n): p.stdin.write(frame(i / FPS).tobytes())
    p.stdin.close(); p.wait()
    frame(0.4).save(os.path.join(D, "cover.jpg"), quality=92)
    print("ok", out, n)
