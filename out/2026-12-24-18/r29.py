# 18:00 Day 29 (24.12.2026) - one-time ~60 s film (boss order 24.12 11:31/11:35): 24 viral "Economist predictions" vs the 10 themes
# of The World Ahead 2027. Boards g1..g7 (reports/2026-12-24-18/grafiki) over bank scenes, real XAU/USD 1h chart (Twelve Data).
# usage: python3 r29.py <folder> [preview]
import sys, os, json, math, random, subprocess
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance

D = os.path.abspath(sys.argv[1]); REPO = os.path.dirname(os.path.dirname(D))
GR = os.path.join(REPO, "reports", "2026-12-24-18", "grafiki")
AB, KB = os.path.join(REPO, "tools", "avatar", "bank"), os.path.join(REPO, "tools", "kino", "bank")
W, H, FPS = 1080, 1920, 30
A = (46, 230, 107); GOLD = (255, 200, 70); RED = (255, 70, 90); WHITE = (245, 248, 255); HX = (255, 110, 200)

def font(sz, bold=True):
    c = (["/usr/share/fonts/opentype/inter/Inter-Black.otf"] if bold == "imp" else []) + \
        ["/usr/share/fonts/opentype/inter/Inter-Bold.otf", "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", "DejaVuSans-Bold.ttf"]
    for f in c:
        try: return ImageFont.truetype(f, sz)
        except Exception: pass
    return ImageFont.load_default()

def dur(f): return float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", os.path.join(D, f)]).decode().strip())
def wj(f): return json.load(open(os.path.join(D, f + ".words.json"), encoding="utf-8"))["slowa"]
def dw(f):
    try: return min(dur(f), wj(f)[-1][1] + 0.2)
    except Exception: return dur(f)
SEG = ["g1", "g2", "g3", "h1", "g5", "g6", "g7"]
GAP = 0.12
ST, DU, WORDS = {}, {}, []
t = 0.0
for s in SEG:
    ST[s] = t; DU[s] = dw(s + ".wav")
    SEGSTART = len(WORDS) if "SEGSTART" not in dir() else SEGSTART
    _k0 = len(WORDS)
    for a, b, w in wj(s + ".wav"): WORDS.append((a + t, b + t, w, s == "h1", _k0))
    t += DU[s] + GAP
T = t + 1.3
print("T=%.2f" % T, {k: round(v, 2) for k, v in DU.items()})

def load(p, blur=0, dark=1.0):
    im = Image.open(p).convert("RGB")
    s = max(W / im.width, H / im.height) * 1.15
    im = im.resize((int(im.width * s), int(im.height * s)), Image.LANCZOS)
    if blur: im = im.filter(ImageFilter.GaussianBlur(blur))
    if dark != 1.0: im = ImageEnhance.Brightness(im).enhance(dark)
    return im
# each scene used once; boss (avatar) at opening, mid and end
SC = {
 "open": load(os.path.join(AB, "d19_hologram_point.jpg")),
 "ball": load(os.path.join(KB, "crystal_ball_mood_not_future_hall_01.jpg"), dark=0.42),
 "archive": load(os.path.join(AB, "d15_archive.jpg"), dark=0.40),
 "office": load(os.path.join(KB, "empty_office_night_rain_01.jpg"), dark=0.42),
 "hall": load(os.path.join(KB, "exchange_hall_green_screens_01.jpg"), dark=0.42),
 "board": load(os.path.join(AB, "d13_whiteboard.jpg"), dark=0.40),
 "magn": load(os.path.join(KB, "claim_check_magnifier_holo_01.jpg"), dark=0.40),
 "tablet": load(os.path.join(AB, "d17_floor_tablet.jpg"), dark=0.40),
 "bond": load(os.path.join(KB, "bond_weight_yield_up_holo_01.jpg"), dark=0.42),
 "vault": load(os.path.join(KB, "gold_vault_corridor_01.jpg"), dark=0.45),
 "desk": load(os.path.join(AB, "d19_desk_lowangle.jpg"), dark=0.45),
}
G = {k: Image.open(os.path.join(GR, k + ".png")).convert("RGBA") for k in ["g1", "g2", "g3", "g4", "g5", "g6", "g7"]}
BOX = {k: G[k].split()[3].getbbox() for k in G}

def kb(im, t, t0, t1, z0=1.0, z1=1.08, dx=0):
    p = max(0, min(1, (t - t0) / max(0.01, t1 - t0))); z = z0 + (z1 - z0) * p
    cw, ch = int(im.width / z), int(im.height / z); r = W / H
    if cw / ch > r: cw = int(ch * r)
    else: ch = int(cw / r)
    x = (im.width - cw) // 2 + int(dx * p * 40); y = (im.height - ch) // 2
    return im.crop((x, y, x + cw, y + ch)).resize((W, H), Image.BILINEAR)

def glow_text(img, xy, txt, f, col, anchor="mm", g=10, stroke=3):
    lay = Image.new("RGBA", img.size, (0, 0, 0, 0)); ImageDraw.Draw(lay).text(xy, txt, font=f, fill=col + (255,), anchor=anchor)
    sm = lay.resize((W // 3, H // 3), Image.BILINEAR).filter(ImageFilter.GaussianBlur(max(1, g / 3))).resize((W, H), Image.BILINEAR)
    img.alpha_composite(sm); img.alpha_composite(sm)
    ImageDraw.Draw(img).text(xy, txt, font=f, fill=WHITE + (255,), anchor=anchor, stroke_width=stroke, stroke_fill=col + (255,))

random.seed(29); PARTS = [(random.random() * W, random.random() * H, random.random() * 2 + 1, random.random()) for _ in range(60)]
def particles(img, t):
    d = ImageDraw.Draw(img)
    for x, y, r, ph in PARTS:
        yy = (y - t * 55 * (0.5 + ph)) % H; a = int(110 + 90 * math.sin(t * 3 + ph * 6))
        d.ellipse((x - r, yy - r, x + r, yy + r), fill=A + (max(0, a),))

def board(img, k, t, t0, reveal):
    """board slides in (0.35 s) and reveals top->bottom; reveal = 0..1 portion"""
    g = G[k]; x0, y0, x1, y1 = BOX[k]
    p = max(0, min(1, (t - t0) / 0.35)); e = 1 - (1 - p) ** 3
    cut = int(y0 + (y1 - y0) * max(0.0, min(1.0, reveal)))
    m = Image.new("L", (W, H), 0); ImageDraw.Draw(m).rectangle((0, 0, W, cut), fill=255)
    a = Image.composite(g, Image.new("RGBA", (W, H), (0, 0, 0, 0)), m)
    if e < 1: a = Image.blend(Image.new("RGBA", (W, H), (0, 0, 0, 0)), a, e)
    glow = a.resize((W // 3, H // 3)).filter(ImageFilter.GaussianBlur(6)).resize((W, H))
    img.alpha_composite(glow, (0, int((1 - e) * 120))); img.alpha_composite(a, (0, int((1 - e) * 120)))

BARS = [tuple(float(x) for x in l.strip().split(";")[1:5]) for l in open(os.path.join(D, "bars.txt")) if l.strip()]
NOW = BARS[-1][3]
def chart(img, t, prog):
    X0, X1, Y0, Y1 = 90, 930, 990, 1420
    lo = min(b[2] for b in BARS) - 8; hi = max(b[1] for b in BARS) + 8
    def py(p): return Y1 - (p - lo) / (hi - lo) * (Y1 - Y0)
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    d.rounded_rectangle((X0 - 50, Y0 - 90, X1 + 120, Y1 + 40), 28, fill=(8, 26, 14, 200), outline=GOLD + (150,), width=3)
    for p in range(3575, 3676, 25):
        d.line((X0, py(p), X1, py(p)), fill=(200, 170, 90, 60), width=1)
        d.text((X1 + 10, py(p)), f"{p:,}", font=font(22, False), fill=(240, 225, 190, 170), anchor="lm")
    n = max(2, int(len(BARS) * prog)); cw = (X1 - X0) / len(BARS) * 0.62
    for i, (o, h, l, c) in enumerate(BARS[:n]):
        col = A if c >= o else RED; x = X0 + (i + 0.5) * (X1 - X0) / len(BARS)
        d.line((x, py(h), x, py(l)), fill=col + (230,), width=3)
        d.rectangle((x - cw / 2, py(max(o, c)), x + cw / 2, max(py(min(o, c)), py(max(o, c)) + 3)), fill=col + (230,))
    d.text((X0, Y0 - 70), "GOLD  XAU/USD  ·  1H  ·  LAST 48 HOURS  ·  TWELVE DATA", font=font(26), fill=(255, 235, 200, 235))
    gl = lay.resize((W // 2, H // 2)).filter(ImageFilter.GaussianBlur(3)).resize((W, H)); img.alpha_composite(gl); img.alpha_composite(lay)
    if prog >= 1:
        r = 12 + 8 * (0.5 + 0.5 * math.sin(t * 7)); x, y = X0 + (len(BARS) - 0.5) * (X1 - X0) / len(BARS), py(NOW)
        ImageDraw.Draw(img).ellipse((x - r, y - r, x + r, y + r), outline=WHITE + (255,), width=4)
        glow_text(img, (x - 190, y - 70), "~$3,630 NOW", font(50), GOLD, g=8, stroke=2)

def captions(img, t):
    cur = [i for i, w in enumerate(WORDS) if w[0] <= t]
    if not cur: return
    i = cur[-1]
    if t > WORDS[i][1] + 0.5: return
    k0 = WORDS[i][4]; g0 = k0 + ((i - k0) // 3) * 3; grp = [w for w in WORDS[g0:g0 + 3] if w[4] == k0]
    txt = " ".join(w[2] for w in grp).upper(); d = ImageDraw.Draw(img); sz = 64
    while sz > 36 and d.textlength(txt + " ", font=font(sz, "imp")) > 1010: sz -= 4
    f = font(sz, "imp"); x = W / 2 - d.textlength(txt + " ", font=f) / 2; y = 1585
    for j, (a, b, w, hx, _) in enumerate(grp):
        s = w.upper() + " "; on = (g0 + j) == i
        col = (HX if on else WHITE) if hx else (A if on else WHITE)
        d.text((x, y), s, font=f, fill=col + (255,), stroke_width=6, stroke_fill=(4, 18, 8, 255)); x += d.textlength(s, font=f)

def header(img):
    glow_text(img, (W / 2, 150), "THE TRADER'S DIARY  ·  DAY 29", font(40), A, g=6, stroke=2)

def wt(seg, key, frac):
    for a, b, w, _, _k in WORDS:
        if a >= ST[seg] and key.lower() in w.lower(): return a
    return ST[seg] + DU[seg] * frac
OPEN = 1.6
def frame(t):
    if t < OPEN:   # boss in shot + hook, from frame 0
        base = kb(SC["open"], t, 0, OPEN, 1.0, 1.07).convert("RGBA")
        sh = Image.new("RGBA", (W, H), (0, 0, 0, 0)); ImageDraw.Draw(sh).rectangle((0, 1060, W, 1500), fill=(4, 22, 10, 190)); base.alpha_composite(sh)
        glow_text(base, (W / 2, 1180), "24 WENT VIRAL", font(118, "imp"), RED, g=14)
        glow_text(base, (W / 2, 1360), "10 WERE PUBLISHED", font(92, "imp"), A, g=14)
        header(base)
    else:
        s = [k for k in SEG if ST[k] <= t][-1]; t0, d0 = ST[s], DU[s]; t1 = t0 + d0 + GAP
        mid = t0 + d0 * 0.5
        if s == "g1": base = kb(SC["office"], t, OPEN, t1, 1.0, 1.10); k = "g1"; rv = 1
        elif s == "g2": base = kb(SC["ball"] if t < mid else SC["archive"], t, t0, t1, 1.03, 1.12, dx=1); k = "g2"; rv = 0.15 + (t - t0) / d0
        elif s == "g3": base = kb(SC["hall"] if t < mid else SC["board"], t, t0, t1, 1.0, 1.10, dx=-1); k = "g3"; rv = 0.14 + 0.9 * (t - t0) / d0
        elif s == "h1": base = kb(SC["magn"], t, t0, t1, 1.02, 1.12); k = "g4"; rv = 0.35 + 0.75 * (t - t0) / d0
        elif s == "g5": base = kb(SC["tablet"] if t < mid else SC["bond"], t, t0, t1, 1.0, 1.10, dx=1); k = "g5"; rv = 0.12 + 0.95 * (t - t0) / d0
        elif s == "g6": base = kb(SC["vault"], t, t0, t1, 1.0, 1.12); k = "g6"; rv = 1
        else: base = kb(SC["desk"], t, t0, T, 1.0, 1.10); k = "g7"; rv = 1
        base = base.convert("RGBA"); particles(base, t)
        if s == "g7" and t > t1 - 0.2:   # end card
            sh = Image.new("RGBA", (W, H), (0, 0, 0, 0)); ImageDraw.Draw(sh).rectangle((0, 0, W, H), fill=(2, 14, 6, 170)); base.alpha_composite(sh)
            glow_text(base, (W / 2, 700), "DAY 29.", font(150, "imp"), A, g=16)
            glow_text(base, (W / 2, 860), "FREEDOM IS BUILT DAILY.", font(72, "imp"), WHITE, g=10)
            glow_text(base, (W / 2, 1060), "ERL.GREY83", font(90, "imp"), GOLD, g=12)
            glow_text(base, (W / 2, 1180), "FOLLOW THE JOURNEY", font(50), WHITE, g=6, stroke=2)
            glow_text(base, (W / 2, 1310), "NEXT: GOLD vs BOND YIELDS", font(46), WHITE, g=6, stroke=2)
            glow_text(base, (W / 2, 1390), "ABOVE $3,650 ↑ OR BELOW $3,600 ↓ ?", font(46), A, g=6, stroke=2)
        else:
            board(base, k, t, t0 if s != "g1" else OPEN, rv)
            if s == "g6": chart(base, t, min(1, (t - t0) / (d0 * 0.6)))
            if s == "h1":
                d = ImageDraw.Draw(base); glow_text(base, (W / 2, 330), "HEXA", font(90, "imp"), HX, g=12)
                for j in range(9):
                    hh = 8 + 16 * abs(math.sin(t * 9 + j)); d.line((W / 2 - 100 + j * 25, 420 - hh, W / 2 - 100 + j * 25, 420 + hh), fill=HX + (255,), width=6)
        header(base)
    ImageDraw.Draw(base).text((40, 1860), "Information only. Not financial advice.", font=font(26, False), fill=(225, 240, 228, 200))
    captions(base, t)
    return base.convert("RGB")

if __name__ == "__main__":
    if len(sys.argv) > 2 and sys.argv[2] == "preview":
        os.makedirs(os.path.join(D, "prev"), exist_ok=True)
        tt = [0.0, 1.0] + [ST[s] + DU[s] * f for s in SEG for f in (0.3, 0.8)] + [T - 0.5]
        for x in tt: frame(x).save(os.path.join(D, "prev", "p_%05.2f.jpg" % x), quality=80)
        sys.exit()
    parts, inp = [], []
    for i, s in enumerate(SEG):
        inp += ["-i", os.path.join(D, s + ".wav")]
        pad = GAP if i < len(SEG) - 1 else 1.3
        parts.append(f"[{i}]aresample=44100,atrim=0:{DU[s]:.3f},apad=pad_dur={pad}[a{i}]")
    fc = ";".join(parts) + ";" + "".join(f"[a{i}]" for i in range(len(SEG))) + f"concat=n={len(SEG)}:v=0:a=1,atrim=0:{T:.3f}[o]"
    voice = os.path.join(D, "voice.wav")
    subprocess.run(["ffmpeg", "-y", "-v", "error"] + inp + ["-filter_complex", fc, "-map", "[o]", voice], check=True)
    subprocess.run([sys.executable, os.path.join(REPO, "tools", "reel", "music.py"), str(T + 1), "calm"], cwd=D, check=True)
    mel = os.path.join(D, "melody_fx.wav")
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", os.path.join(D, "melody.wav"), "-af", "lowpass=f=3500,aecho=0.8:0.55:380|760:0.3|0.2,afade=t=in:d=0.25", mel], check=True)
    aud = os.path.join(D, "audio_mix.wav")
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", mel, "-i", voice, "-filter_complex",
                    "[0]volume=0.28[m];[1]aresample=44100,aformat=channel_layouts=stereo,equalizer=f=150:t=q:w=1:g=2.5,acompressor=threshold=0.12:ratio=3:attack=5:release=120,aecho=0.8:0.25:40:0.12,asplit[v1][v2];"
                    "[m][v1]sidechaincompress=threshold=0.03:ratio=3:attack=30:release=350[duck];[duck][v2]amix=inputs=2:normalize=0:weights=1 2.2,loudnorm=I=-14:TP=-1.5:LRA=7,aresample=44100,atrim=0:" + f"{T:.3f}[o]",
                    "-map", "[o]", aud], check=True)
    out = os.path.join(D, "reel_raw.mp4")
    p = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-i", aud,
                          "-c:v", "libx264", "-preset", "veryfast", "-crf", "19", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", out], stdin=subprocess.PIPE)
    for i in range(int(T * FPS)): p.stdin.write(frame(i / FPS).tobytes())
    p.stdin.close(); p.wait()
    frame(0.5).save(os.path.join(D, "cover.jpg"), quality=92)
    print("ok", out)
