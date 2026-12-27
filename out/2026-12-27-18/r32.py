# 18:00 "20 s" renderer - Day 32 (27.12.2026), Sunday: gold map for the new week (Twelve Data XAU/USD 2h 21-26.12)
# usage: python r30.py <folder> [preview]   (folder: g1/h1/g2 .wav + .words.json, bars.txt, d7_notebook_amber, d7_morning_city, d19_rooftop_wind, d21_line_touch, d20_faceless_f2, d15_desk_lean - kazdy obraz raz)
# Podklad (README 5b): music.py <T+1> calm, miks wg zmiany szefa 20.12 (vol 0.28, ratio 3, weights 1 2.2). Paleta pt niebieski #1FA8FF.
import sys, os, json, math, random, subprocess
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance

D = sys.argv[1]; FFMPEG = os.environ.get("FFMPEG", "ffmpeg"); FFPROBE = os.environ.get("FFPROBE", "ffprobe")
REPO = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
W, H, FPS = 1080, 1920, 30
A = (180, 75, 255); B = (215, 160, 255); GOLD = (255, 200, 70); RED = (255, 70, 90); GREEN = (60, 230, 140); WHITE = (245, 248, 255); HX = (255, 110, 200)
TINT = (24, 10, 40)
def font(sz, bold=True):
    for f in (["C:/Windows/Fonts/impact.ttf", "/usr/share/fonts/truetype/google-fonts/ofl/anton/Anton-Regular.ttf"] if bold == "imp" else []) + \
             ["C:/Windows/Fonts/arialbd.ttf", "/usr/share/fonts/opentype/inter/Inter-Bold.otf", "DejaVuSans-Bold.ttf"]:
        try: return ImageFont.truetype(f, sz)
        except Exception: pass
    return ImageFont.load_default()

# real XAU/USD 2h bars 21.12 01:00 - 26.12 23:00 (Twelve Data)
ROWS = [l.strip().split(";") for l in open(os.path.join(D, "bars.txt")) if l.strip()]
BARS = [tuple(float(x) for x in r[1:5]) for r in ROWS]
HI = max(b[1] for b in BARS); IHI = max(range(len(BARS)), key=lambda i: BARS[i][1])
LO = min(b[2] for b in BARS); ILO = min(range(len(BARS)), key=lambda i: BARS[i][2]); NOW = BARS[-1][3]
SESS = []
for i, r in enumerate(ROWS):
    dd = r[0][8:10]
    if not SESS or SESS[-1][1][-5:-3] != dd: SESS.append((i, {"21":"MON","22":"TUE","23":"WED","24":"THU","25":"FRI","26":"SAT"}.get(dd, "") + " " + dd + ".12"))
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
k_hol = at(WG2, "middle", t_2 + d2 * 0.1)
k_mark = at(WG2, "step", t_2 + d2 * 0.5); k_tom = next((a for a, b, w in WG2 if w.startswith("Tomorrow")), t_2 + d2 * 0.88)
k_under = at(WG1, "Three", d1 * 0.6); k_low = at(WH, "low", t_h + dh * 0.35); k_now = at(WH, "now", t_h + dh * 0.7)
k_short = at(WG2, "short", t_2 + d2 * 0.75)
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
AV_A = load("d13_elevator.jpg"); AV_B = load("d9_kitchen_dawn.jpg"); AV_C = load("d11_rooftop.jpg"); AV_D = load("d5_notebook.jpg")
_b1 = load("d21_empty_floor.jpg", blur=16, dark=0.40); _b2 = load("d20_faceless_f3.jpg", blur=16, dark=0.40)
BG = Image.blend(_b1, Image.new("RGB", _b1.size, (30, 8, 50)), 0.45)
BG2 = Image.blend(_b2, Image.new("RGB", _b2.size, (30, 8, 50)), 0.35)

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

random.seed(32); PARTS = [(random.random() * W, random.random() * H, random.random() * 2 + 1, random.random()) for _ in range(70)]
def particles(img, t):
    d = ImageDraw.Draw(img)
    for x, y, r, ph in PARTS:
        yy = (y - t * 60 * (0.5 + ph)) % H; a = int(120 + 100 * math.sin(t * 3 + ph * 6))
        d.ellipse((x - r, yy - r, x + r, yy + r), fill=B + (max(0, a),))

CX0, CX1, CY0, CY1 = 90, 920, 640, 1400
PMIN, PMAX = 3550, 3705
def py(p): return CY1 - (p - PMIN) / (PMAX - PMIN) * (CY1 - CY0)
def bx(i): return CX0 + (i + 0.5) * (CX1 - CX0) / len(BARS)

def chart(img, t, nbars=None, hl=0.0, ll=0.0, mid=False, nowdot=False):
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    d.rounded_rectangle((CX0 - 40, CY0 - 120, CX1 + 110, CY1 + 90), 30, fill=(22, 8, 40, 190), outline=A + (150,), width=3)
    for p in range(3575, 3701, 25):
        d.line((CX0, py(p), CX1, py(p)), fill=(200, 160, 240, 60), width=1)
        d.text((CX1 + 8, py(p)), f"{p:,}", font=font(22, False), fill=(230, 220, 250, 170), anchor="lm")
    for i, n in SESS:
        x = CX0 + i * (CX1 - CX0) / len(BARS)
        if i: d.line((x, CY0 - 10, x, CY1), fill=(190, 160, 240, 80), width=1)
        d.text((x + 4, CY1 + 30), n.split()[0], font=font(24, False), fill=(235, 225, 255, 220))
    if mid:
        a = int(45 + 30 * math.sin(t * 5))
        d.rectangle((CX0, py(3655), CX1, py(3605)), fill=A + (max(15, a),))
    cw = (CX1 - CX0) / len(BARS) * 0.62
    for i, (o, h, l, c) in enumerate(BARS[:nbars] if nbars else BARS):
        col = GREEN if c >= o else RED; x = bx(i)
        d.line((x, py(h), x, py(l)), fill=col + (230,), width=3)
        d.rectangle((x - cw / 2, py(max(o, c)), x + cw / 2, max(py(min(o, c)), py(max(o, c)) + 3)), fill=col + (230,))
    for lv, pr, col in ((hl, HI, GOLD), (ll, LO, GOLD)):
        if lv > 0:
            lx = CX0 + (CX1 + 90 - CX0) * max(0, min(1, lv))
            for xx in range(CX0, int(lx), 22): d.line((xx, py(pr), min(xx + 12, lx), py(pr)), fill=col + (240,), width=5)
    d.text((CX0, CY0 - 95), "GOLD  XAU/USD  ·  2H  ·  LAST WEEK", font=font(28), fill=(240, 230, 255, 235))
    gl = lay.resize((W // 2, H // 2), Image.BILINEAR).filter(ImageFilter.GaussianBlur(3)).resize((W, H), Image.BILINEAR)
    img.alpha_composite(gl); img.alpha_composite(lay)
    d = ImageDraw.Draw(img)
    if hl > 0.5: glow_text(img, (CX0 + 330, py(HI) - 40), "HIGH $3,688", font(44), GOLD, anchor="lm", g=6, stroke=2)
    if ll > 0.5: glow_text(img, (CX0 + 330, py(LO) + 44), "LOW $3,568", font(44), GOLD, anchor="lm", g=6, stroke=2)
    if mid: glow_text(img, (CX0 + 20, py(3630)), "MIDDLE = NO EDGE", font(44), WHITE, anchor="lm", g=6, stroke=2)
    if nowdot:
        r = 12 + 8 * (0.5 + 0.5 * math.sin(t * 7)); x, y = bx(len(BARS) - 1), py(NOW)
        d.ellipse((x - r, y - r, x + r, y + r), outline=WHITE + (255,), width=4)
        glow_text(img, (x - 60, y - 50), "NOW ~$3,635", font(40), WHITE, g=6, stroke=2)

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
        d.text((x, y), s, font=f, fill=col + (255,), stroke_width=6, stroke_fill=(10, 6, 30, 255))
        x += d.textlength(s, font=f)

def shade(base, a=140):
    sh = Image.new("RGBA", (W, H), (0, 0, 0, 0)); ImageDraw.Draw(sh).rectangle((0, 0, W, H), fill=(2, 10, 20, a)); base.alpha_composite(sh)

def lp(t, k, d=0.6): return (t - k) / d
def card(base, y1, col):
    sh = Image.new("RGBA", (W, H), (0, 0, 0, 0)); ImageDraw.Draw(sh).rounded_rectangle((60, 160, W - 60, y1), 40, fill=(10, 8, 36, 210), outline=col + (255,), width=4); base.alpha_composite(sh)
def frame(t):
    if t < AV1:                                    # boss looks into camera + hook
        base = kb(AV_A, t, 0, AV1, 1.0, 1.08).convert("RGBA")
        sh = Image.new("RGBA", (W, H), (0, 0, 0, 0)); ImageDraw.Draw(sh).rectangle((0, 1030, W, 1470), fill=(22, 8, 40, 185)); base.alpha_composite(sh)
        glow_text(base, (W / 2, 1140), "GOLD'S MAP", font(140, "imp"), GOLD, g=16)
        glow_text(base, (W / 2, 1320), "FOR THE NEW WEEK", font(112, "imp"), A, g=14)
    else:
        base = kb(BG if t < k_hol else BG2, t, AV1, T, 1.0, 1.12, dx=1).convert("RGBA")
        particles(base, t)
        if t < t_h:                                # chart draws last week
            n = max(3, min(len(BARS), int(3 + (len(BARS) - 3) * (t - AV1) / 1.3)))
            chart(base, t, nbars=n)
            glow_text(base, (W / 2, 250), "THREE LINES", font(120, "imp"), GOLD, g=14)
            glow_text(base, (W / 2, 390), "ALL FROM LAST WEEK", font(70, "imp"), WHITE, g=12)
        elif t < t_2:                              # Hexa: high, low, now on chart
            if t < k_low - 0.2:
                base = kb(AV_D, t, t_h, k_low, 1.02, 1.10, dx=-1).convert("RGBA")
                sh = Image.new("RGBA", (W, H), (0, 0, 0, 0)); ImageDraw.Draw(sh).rounded_rectangle((60, 1000, W - 60, 1480), 40, fill=(22, 8, 40, 210), outline=HX + (255,), width=4); base.alpha_composite(sh)
                glow_text(base, (W / 2, 1090), "HEXA", font(100, "imp"), HX, g=14)
                d = ImageDraw.Draw(base)
                for k in range(9):
                    hh = 10 + 18 * abs(math.sin(t * 9 + k)); d.line((W / 2 - 100 + k * 25, 1190 - hh * 0.8, W / 2 - 100 + k * 25, 1190 + hh * 0.8), fill=HX + (255,), width=6)
                glow_text(base, (W / 2, 1350), "HIGH ~$3,688", font(104, "imp"), GOLD, g=10)
            else:
                chart(base, t, hl=1, ll=lp(t, k_low - 0.2, 0.6), nowdot=t > k_now - 0.3)
                glow_text(base, (W / 2, 250), "HEXA", font(90, "imp"), HX, g=12)
                glow_text(base, (W / 2, 380), "NOW ~$3,635" if t > k_now - 0.3 else "LOW ~$3,568", font(96, "imp"), WHITE, g=10)
        elif t < k_hol + 2.2:                      # middle of the range (rooftop)
            if t < k_hol + 0.9:
                chart(base, t, hl=1, ll=1, mid=True, nowdot=True)
                glow_text(base, (W / 2, 250), "THE MIDDLE", font(130, "imp"), A, g=14)
                glow_text(base, (W / 2, 390), "OF THE RANGE", font(90, "imp"), WHITE, g=10)
            else:
                base = kb(AV_C, t, k_hol + 0.9, k_mark, 1.02, 1.12).convert("RGBA")
                card(base, 640, A)
                glow_text(base, (W / 2, 300), "NO EDGE", font(150, "imp"), GOLD, g=14)
                glow_text(base, (W / 2, 480), "IN THE MIDDLE", font(100, "imp"), WHITE, g=10)
        elif t < k_mark:
            base = kb(AV_C, t, k_hol + 0.9, k_mark, 1.02, 1.12).convert("RGBA")
            card(base, 640, A)
            glow_text(base, (W / 2, 300), "NO EDGE", font(150, "imp"), GOLD, g=14)
            glow_text(base, (W / 2, 480), "IN THE MIDDLE", font(100, "imp"), WHITE, g=10)
        elif t < k_tom:                            # do-it-yourself step
            if t < k_mark + 2.2:
                chart(base, t, hl=lp(t, k_mark, 0.6), ll=lp(t, k_mark + 0.4, 0.6))
                glow_text(base, (W / 2, 250), "YOUR STEP", font(120, "imp"), A, g=12)
                glow_text(base, (W / 2, 390), "DRAW BOTH LINES", font(96, "imp"), GOLD, g=12)
            elif t < k_short - 0.1:
                base = kb(AV_B, t, k_mark + 2.2, k_tom, 1.04, 1.12).convert("RGBA")
                card(base, 760, A)
                glow_text(base, (W / 2, 260), "BEFORE MONDAY", font(110, "imp"), A, g=12)
                glow_text(base, (W / 2, 420), "WAIT FOR A TEST", font(90, "imp"), WHITE, g=8)
                glow_text(base, (W / 2, 560), "$3,688  OR  $3,568", font(86, "imp"), GOLD, g=8)
            else:
                base = kb(AV_B, t, k_mark + 2.2, k_tom, 1.04, 1.12).convert("RGBA")
                card(base, 640, B)
                glow_text(base, (W / 2, 290), "SHORT WEEK", font(130, "imp"), B, g=12)
                glow_text(base, (W / 2, 470), "JAN 1: MARKETS CLOSED", font(76, "imp"), WHITE, g=8)
        else:                                      # tomorrow
            chart(base, t, hl=1, ll=1)
            shade(base, 165)
            glow_text(base, (W / 2, 560), "TOMORROW", font(150, "imp"), A, g=18)
            glow_text(base, (W / 2, 740), "GOLD'S VALUE AREA", font(96, "imp"), WHITE, g=14)
            glow_text(base, (W / 2, 960), "DAY 32  ·  @ERL.GREY83", font(54), WHITE, g=6, stroke=2)
    ImageDraw.Draw(base).text((40, 1850), "Educational only. Not financial advice.", font=font(28, False), fill=(225, 225, 250, 200))
    captions(base, t)
    return base.convert("RGB")

if __name__ == "__main__":
    out = os.path.join(D, "reel_raw.mp4")
    if len(sys.argv) > 2 and sys.argv[2] == "preview":
        for tt in [0.0, 1.0, AV1 + 0.8, t_h - 0.2, t_h + 0.6, k_low + 0.3, t_2 - 0.3, k_hol + 0.5, k_hol + 1.5, k_mark + 1.0, k_mark + 2.8, k_short + 0.4, T - 0.3]:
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
