# 18:00 test "20 s" renderer - Day 22 (17.12.2026), Thursday lesson: Asian range
# usage: python r20.py <folder>   (folder: g1.wav h1.wav g2.wav + .words.json, d22_cam_holo.jpg, d22_cam_desk.jpg)
import sys, os, json, math, random, subprocess
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance

D = sys.argv[1]; FFMPEG = os.environ.get("FFMPEG", "ffmpeg"); FFPROBE = os.environ.get("FFPROBE", "ffprobe")
W, H, FPS = 1080, 1920, 30
A = (46, 230, 107); B = (156, 255, 92); GOLD = (255, 200, 70); RED = (255, 70, 80); WHITE = (245, 250, 245)
def font(sz, bold=True):
    for f in (["C:/Windows/Fonts/impact.ttf", "/usr/share/fonts/truetype/google-fonts/ofl/anton/Anton-Regular.ttf"] if bold == "imp" else []) + \
             ["C:/Windows/Fonts/arialbd.ttf", "/usr/share/fonts/opentype/inter/Inter-Bold.otf", "DejaVuSans-Bold.ttf"]:
        try: return ImageFont.truetype(f, sz)
        except Exception: pass
    return ImageFont.load_default()

# real XAU/USD hourly bars, UTC, 16.12 20:00 -> 17.12 16:00 (Twelve Data)
BARS = [("20", 3644.87, 3658.60, 3642.84, 3658.18), ("21", 3657.13, 3660.46, 3652.83, 3657.83), ("22", 3657.88, 3658.29, 3646.34, 3654.01),
        ("23", 3653.15, 3678.23, 3652.98, 3661.20), ("00", 3661.08, 3668.04, 3655.91, 3658.59), ("01", 3658.12, 3673.94, 3656.44, 3672.97),
        ("02", 3672.42, 3683.92, 3671.55, 3675.82), ("03", 3675.61, 3682.43, 3672.96, 3679.00), ("04", 3678.95, 3683.74, 3676.34, 3676.52),
        ("05", 3676.80, 3682.77, 3673.02, 3678.07), ("06", 3677.81, 3685.28, 3675.99, 3679.36), ("07", 3679.91, 3687.32, 3678.63, 3680.52),
        ("08", 3681.00, 3684.04, 3670.68, 3677.83), ("09", 3678.38, 3685.55, 3674.98, 3678.09), ("10", 3678.29, 3688.09, 3675.14, 3676.24),
        ("11", 3676.55, 3682.70, 3671.96, 3678.17), ("12", 3678.33, 3689.76, 3675.93, 3688.91), ("13", 3687.19, 3697.68, 3672.42, 3675.58),
        ("14", 3675.31, 3676.37, 3664.01, 3669.63), ("15", 3670.27, 3677.42, 3661.93, 3674.19), ("16", 3674.74, 3675.93, 3670.53, 3671.14)]
AS_HI, AS_LO = 3687.32, 3655.91   # Asia 00:00-08:00 UTC
I_AS0, I_AS1, I_LON, I_ECB = 4, 11, 12, 17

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
def at(ws, key, default):  # start time of first word containing key
    for a, b, t in ws:
        if key.lower() in t.lower(): return a
    return default
k_then = at(WG1, "Then", d1 * 0.5)
k_slid = at(WG2, "slid", t_2 + d2 * 0.25); k_poke = at(WG2, "poke", t_2 + d2 * 0.42)
k_wait = at(WG2, "Wait", t_2 + d2 * 0.52); k_before = at(WG2, "Before", t_2 + d2 * 0.70); k_tom = at(WG2, "Tomorrow", t_2 + d2 * 0.88)
AV1 = min(1.7, k_then)
print("T=%.2f d1=%.2f dh=%.2f d2=%.2f" % (T, d1, dh, d2))

def load(f, blur=0, dark=1.0):
    p = os.path.join(D, f)
    im = Image.open(p).convert("RGB") if os.path.exists(p) else Image.new("RGB", (768, 1344), (10, 40, 25))
    s = max(W / im.width, H / im.height) * 1.15
    im = im.resize((int(im.width * s), int(im.height * s)), Image.LANCZOS)
    if blur: im = im.filter(ImageFilter.GaussianBlur(blur))
    if dark != 1.0: im = ImageEnhance.Brightness(im).enhance(dark)
    return im
AV_A = load("d13_elevator.jpg"); AV_B = load("d13_whiteboard.jpg")
BG = load("d13_whiteboard.jpg", blur=18, dark=0.35)
tint = Image.new("RGB", BG.size, (8, 60, 30)); BG = Image.blend(BG, tint, 0.35)

def kb(im, t, t0, t1, z0=1.0, z1=1.09, dx=0):
    p = max(0, min(1, (t - t0) / max(0.01, t1 - t0)))
    z = z0 + (z1 - z0) * p; w, h = int(W * im.width / (W * 1.15) / z * 1.15), 0
    cw, ch = int(im.width / z / 1.0), int(im.height / z / 1.0)
    cw, ch = min(cw, im.width), min(ch, im.height)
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
    d2 = ImageDraw.Draw(img); d2.text(xy, txt, font=f, fill=(WHITE if col != WHITE else WHITE) + (255,), anchor=anchor, stroke_width=stroke, stroke_fill=(col if col != WHITE else (0, 40, 15)) + (255,))

random.seed(7); PARTS = [(random.random() * W, random.random() * H, random.random() * 2 + 1, random.random()) for _ in range(70)]
def particles(img, t):
    d = ImageDraw.Draw(img)
    for x, y, r, ph in PARTS:
        yy = (y - t * 60 * (0.5 + ph)) % H; a = int(120 + 100 * math.sin(t * 3 + ph * 6))
        d.ellipse((x - r, yy - r, x + r, yy + r), fill=A + (max(0, a),))

# chart geometry
CX0, CX1, CY0, CY1 = 90, 980, 640, 1400
PMIN, PMAX = 3638, 3702
def py(p): return CY1 - (p - PMIN) / (PMAX - PMIN) * (CY1 - CY0)
def bx(i): return CX0 + (i + 0.5) * (CX1 - CX0) / len(BARS)

def chart(img, t, n_vis, show_box=0.0, show_lon=0.0, hl_ecb=0.0, pulse=False, zoom=1.0):
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    d.rounded_rectangle((CX0 - 40, CY0 - 120, CX1 + 40, CY1 + 90), 30, fill=(4, 22, 12, 170), outline=A + (120,), width=3)
    for p in range(3640, 3701, 10):
        d.line((CX0, py(p), CX1, py(p)), fill=(60, 120, 80, 70), width=1)
        d.text((CX1 + 6, py(p)), f"{p:,}", font=font(22, False), fill=(150, 200, 160, 160), anchor="lm")
    if show_box > 0:
        x0, x1 = CX0 + I_AS0 * (CX1 - CX0) / len(BARS), CX0 + (I_AS1 + 1) * (CX1 - CX0) / len(BARS)
        xe = x0 + (x1 - x0) * min(1, show_box)
        d.rectangle((x0, py(AS_HI), xe, py(AS_LO)), fill=A + (40,))
        lx = CX0 + (CX1 - CX0) * min(1, show_box)
        for p, c in ((AS_HI, B), (AS_LO, B)):
            for xx in range(int(x0), int(lx), 22): d.line((xx, py(p), min(xx + 12, lx), py(p)), fill=c + (230,), width=4)
        d.text((x0 + 8, py(AS_HI) - 34), "ASIA", font=font(30), fill=B + (255,))
    if show_lon > 0:
        xl = CX0 + I_LON * (CX1 - CX0) / len(BARS)
        d.line((xl, CY0 - 60, xl, CY0 - 60 + (CY1 - CY0 + 60) * min(1, show_lon)), fill=(120, 200, 255, 220), width=3)
        d.text((xl + 8, CY0 - 70), "LONDON", font=font(28), fill=(140, 210, 255, 255))
    cw = (CX1 - CX0) / len(BARS) * 0.62
    for i, (lab, o, h, l, c) in enumerate(BARS):
        k = n_vis - i
        if k <= 0: break
        a = int(255 * min(1, k))
        col = A if c >= o else RED
        x = bx(i); d.line((x, py(h), x, py(l)), fill=col + (a,), width=3)
        d.rectangle((x - cw / 2, py(max(o, c)), x + cw / 2, max(py(min(o, c)), py(max(o, c)) + 3)), fill=col + (a,))
        if lab in ("00", "08", "13", "16"): d.text((x, CY1 + 28), lab + ":00", font=font(22, False), fill=(170, 210, 180, 200), anchor="mm")
    d.text((CX0, CY0 - 95), "GOLD  XAU/USD  ·  1H  ·  17.12 (UTC)", font=font(28), fill=(200, 255, 210, 230))
    gl = lay.resize((W // 2, H // 2), Image.BILINEAR).filter(ImageFilter.GaussianBlur(3)).resize((W, H), Image.BILINEAR)
    img.alpha_composite(gl); img.alpha_composite(lay)
    d = ImageDraw.Draw(img)
    if hl_ecb > 0:
        x, y = bx(I_ECB), py(3697.68)
        r = 26 + 8 * math.sin(t * 8)
        d.ellipse((x - r, y - r, x + r, y + r), outline=GOLD + (255,), width=5)
        glow_text(img, (x - 120, y - 70), "ECB  $3,698", font(46), GOLD, g=8, stroke=2)
    if pulse:
        x, y = bx(len(BARS) - 1), py(3671.14); r = 14 + 10 * (0.5 + 0.5 * math.sin(t * 7))
        d.ellipse((x - r, y - r, x + r, y + r), outline=WHITE + (255,), width=4)
        glow_text(img, (x - 70, y + 60), "$3,671", font(44), A, g=8, stroke=2)
    if show_box > 0.6:
        glow_text(img, (CX0 + 20, py(AS_HI) - 76), "$3,687", font(40), B, anchor="lm", g=6, stroke=2)
        glow_text(img, (CX0 + 20, py(AS_LO) + 44), "$3,656", font(40), B, anchor="lm", g=6, stroke=2)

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
        d.text((x, y), s, font=f, fill=(B if on else WHITE) + (255,) if not hexa else ((255, 150, 230) if on else WHITE) + (255,), stroke_width=6, stroke_fill=(0, 20, 8, 255))
        x += d.textlength(s, font=f)

def frame(t):
    if t < AV1:                                    # avatar, eye contact + hook
        base = kb(AV_A, t, 0, AV1, 1.0, 1.06).convert("RGBA")
        sh = Image.new("RGBA", (W, H), (0, 0, 0, 0)); ImageDraw.Draw(sh).rectangle((0, 1040, W, 1460), fill=(0, 15, 6, 170)); base.alpha_composite(sh)
        glow_text(base, (W / 2, 1150), "GOLD BROKE", font(130, "imp"), A, g=14)
        glow_text(base, (W / 2, 1310), "THE ASIAN HIGH", font(118, "imp"), A, g=14)
    else:
        base = kb(BG, t, AV1, T, 1.0, 1.12, dx=1).convert("RGBA")
        particles(base, t)
        if t < t_h:                                # flash: whole day, spike & back
            chart(base, t, len(BARS), show_box=1, hl_ecb=1, pulse=True)
            glow_text(base, (W / 2, 250), "...THEN FELL", font(120, "imp"), RED, g=14)
            glow_text(base, (W / 2, 390), "BACK IN", font(120, "imp"), RED, g=14)
        elif t < t_2:                              # Hexa: Asian range drawn
            p = (t - t_h) / max(0.1, dh)
            chart(base, t, I_AS1 + 1, show_box=p * 1.4)
            glow_text(base, (W / 2, 250), "ASIAN RANGE", font(120, "imp"), B, g=14)
            d = ImageDraw.Draw(base); d.rounded_rectangle((W / 2 - 150, 340, W / 2 + 150, 400), 30, fill=(60, 10, 50, 200), outline=(255, 150, 230, 255), width=3)
            for k in range(9):
                hh = 10 + 18 * abs(math.sin(t * 9 + k)); d.line((W / 2 - 100 + k * 25, 370 - hh * 0.8, W / 2 - 100 + k * 25, 370 + hh * 0.8), fill=(255, 150, 230, 255), width=6)
        elif t < k_slid:                           # London + ECB spike
            p = (t - t_2) / max(0.1, k_slid - t_2)
            chart(base, t, I_AS1 + 1 + p * (I_ECB - I_AS1 + 0.5), show_box=1, show_lon=p * 2, hl_ecb=1 if p > 0.6 else 0)
            glow_text(base, (W / 2, 300), "LONDON POKES ABOVE", font(96, "imp"), GOLD, g=14)
        elif t < k_poke:
            p = (t - k_slid) / max(0.1, k_poke - k_slid)
            chart(base, t, I_ECB + 1 + p * 4, show_box=1, show_lon=1, hl_ecb=1, pulse=p > 0.7)
            glow_text(base, (W / 2, 300), "...AND SLIDES BACK", font(104, "imp"), RED, g=14)
        elif t < k_wait:
            chart(base, t, len(BARS), show_box=1, show_lon=1, pulse=True)
            glow_text(base, (W / 2, 250), "A POKE", font(140, "imp"), WHITE, g=10)
            glow_text(base, (W / 2, 400), "IS NOT A BREAKOUT", font(100, "imp"), A, g=16)
        elif t < k_before:
            chart(base, t, len(BARS), show_box=1, show_lon=1, hl_ecb=1, pulse=True)
            glow_text(base, (W / 2, 250), "CLOSE + HOLD", font(130, "imp"), A, g=16)
            glow_text(base, (W / 2, 390), "OUTSIDE THE RANGE", font(92, "imp"), WHITE, g=10)
        elif t < k_tom:                            # do it yourself step
            base = kb(AV_B, t, k_before, k_tom, 1.04, 1.12).convert("RGBA")
            sh = Image.new("RGBA", (W, H), (0, 0, 0, 0)); ImageDraw.Draw(sh).rounded_rectangle((60, 180, W - 60, 760), 40, fill=(2, 25, 12, 205), outline=A + (255,), width=4); base.alpha_composite(sh)
            glow_text(base, (W / 2, 280), "BEFORE LONDON OPENS", font(80, "imp"), A, g=12)
            p = (t - k_before) / max(0.1, k_tom - k_before)
            glow_text(base, (W / 2, 450), "1  MARK ASIAN HIGH", font(76, "imp"), WHITE, g=8)
            if p > 0.35: glow_text(base, (W / 2, 610), "2  MARK ASIAN LOW", font(76, "imp"), WHITE, g=8)
        else:                                      # tomorrow
            chart(base, t, len(BARS), show_box=1, show_lon=1, pulse=True)
            sh = Image.new("RGBA", (W, H), (0, 0, 0, 0)); ImageDraw.Draw(sh).rectangle((0, 0, W, H), fill=(0, 10, 5, 150)); base.alpha_composite(sh)
            glow_text(base, (W / 2, 560), "TOMORROW", font(150, "imp"), A, g=18)
            glow_text(base, (W / 2, 740), "US DATA & GOLD", font(110, "imp"), GOLD, g=14)
            glow_text(base, (W / 2, 960), "DAY 22  ·  @ERL.GREY83", font(54), WHITE, g=6, stroke=2)
    d = ImageDraw.Draw(base)
    d.text((40, 1850), "Educational only. Not financial advice.", font=font(28, False), fill=(200, 220, 205, 200))
    captions(base, t)
    return base.convert("RGB")

if __name__ == "__main__":
    out = os.path.join(D, "reel_raw.mp4")
    if len(sys.argv) > 2 and sys.argv[2] == "preview":
        for tt in [0.0, 1.0, t_h - 0.3, t_h + dh * 0.7, k_slid - 0.2, k_poke - 0.2, k_wait - 0.1, k_before - 0.2, k_tom - 0.2, T - 0.3]:
            frame(tt).save(os.path.join(D, "prev_%05.2f.jpg" % tt), quality=85)
        sys.exit()
    aud = os.path.join(D, "voice.wav")
    subprocess.run([FFMPEG, "-y", "-v", "error", "-i", os.path.join(D, "g1.wav"), "-i", os.path.join(D, "h1.wav"), "-i", os.path.join(D, "g2.wav"), "-filter_complex",
                    f"[0]aresample=44100,atrim=0:{d1:.3f},apad=pad_dur={GAP}[a0];[1]aresample=44100,atrim=0:{dh:.3f},apad=pad_dur={GAP}[a1];[2]aresample=44100,atrim=0:{d2:.3f},apad=pad_dur=0.5[a2];[a0][a1][a2]concat=n=3:v=0:a=1,atrim=0:{T:.3f}[o]",
                    "-map", "[o]", aud], check=True)
    p = subprocess.Popen([FFMPEG, "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-i", aud,
                          "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", out], stdin=subprocess.PIPE)
    n = int(T * FPS)
    for i in range(n):
        p.stdin.write(frame(i / FPS).tobytes())
    p.stdin.close(); p.wait()
    frame(0.4).save(os.path.join(D, "cover.jpg"), quality=92)
    print("ok", out, n)
