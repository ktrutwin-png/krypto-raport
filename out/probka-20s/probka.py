# 16.12.2026: probka 20 s "jeden temat, uczymy" (czw = lekcja tradingu: sesje). Prawdziwe dane MT5 z 16.12.
import asyncio, os, subprocess, sys, json, datetime as dt
import numpy as np, MetaTrader5 as m, edge_tts
from PIL import Image, ImageDraw, ImageFont, ImageFilter

OUT = r"C:\Hexa\lab\probka20"; os.chdir(OUT)
FFMPEG = r"C:\Users\Administrator\AppData\Local\Microsoft\WinGet\Packages\Gyan.FFmpeg_Microsoft.Winget.Source_8wekyb3d8bbwe\ffmpeg-9.0.2-full_build\bin\ffmpeg.exe"
W, H, FPS = 1080, 1920, 30
F = lambda s: ImageFont.truetype(r"C:\Windows\Fonts\bahnschrift.ttf", s)
FB = lambda s: ImageFont.truetype(r"C:\Windows\Fonts\segoeuib.ttf", s)

# --- dane: M15 16.12 od 00:00 NL (serwer UTC+2 = NL+1) ---
m.initialize(r"C:\Hexa\MT5_panel\terminal64.exe")
od = dt.datetime(2026, 12, 16, 1, 0)
r = m.copy_rates_range("XAUUSD", m.TIMEFRAME_M15, od, dt.datetime(2026, 12, 16, 17, 15))
m.shutdown()
T = [dt.datetime.utcfromtimestamp(int(x["time"])) - dt.timedelta(hours=1) for x in r]  # czas NL
O, Hh, L, C = r["open"], r["high"], r["low"], r["close"]
N = len(r)
sesja = ["A" if t.hour < 9 else ("L" if (t.hour, t.minute) < (14, 30) else "U") for t in T]
ia = [i for i, s in enumerate(sesja) if s == "A"]; il = [i for i, s in enumerate(sesja) if s == "L"]; iu = [i for i, s in enumerate(sesja) if s == "U"]
asia_hi, asia_lo = float(max(Hh[ia])), float(min(L[ia]))
bins = {}
for i in ia:
    lv = np.arange(np.floor(L[i] * 2) / 2, np.ceil(Hh[i] * 2) / 2 + 0.5, 0.5)
    for q in lv: bins[q] = bins.get(q, 0) + r["tick_volume"][i] / len(lv)
poc = max(bins, key=bins.get)
dzien_hi, dzien_lo = float(max(Hh)), float(min(L))
ruch = dzien_hi - dzien_lo
print("N", N, "asia", asia_hi, asia_lo, "poc", poc, "dzien", dzien_hi, dzien_lo, "ruch", round(ruch, 1), flush=True)

NUM = {80: "eighty", 70: "seventy", 90: "ninety", 60: "sixty", 100: "a hundred"}
r10 = int(round(ruch, -1))
SEG = [
    ("hook", f"Gold dropped {NUM.get(r10, str(r10))} dollars today."),
    ("map", "The map was ready at nine."),
    ("asia", "Asia drew the range."),
    ("london", "London broke it."),
    ("us", "US data finished the job."),
    ("lesson", "Asia draws the map. London shows the way."),
    ("next", "Tomorrow: two central banks."),
]

async def tts(txt, fn):
    c = edge_tts.Communicate(txt, "en-US-ChristopherNeural", rate="-15%", pitch="-8Hz", boundary="WordBoundary")
    words = []
    with open(fn, "wb") as f:
        async for ch in c.stream():
            if ch["type"] == "audio": f.write(ch["data"])
            elif ch["type"] == "WordBoundary": words.append((ch["offset"] / 1e7, ch["duration"] / 1e7, ch["text"]))
    return words

def dlug(fn):
    o = subprocess.run([FFMPEG, "-i", fn], capture_output=True, text=True).stderr
    t = o.split("Duration: ")[1].split(",")[0].split(":"); return int(t[0]) * 3600 + int(t[1]) * 60 + float(t[2])

PAUZA = 0.06
tl, t0, CUT = [], 0.0, []
for k, (key, txt) in enumerate(SEG):
    fn = f"s{k}.mp3"; ws = asyncio.run(tts(txt, fn))
    st = max(0.0, ws[0][0] - 0.04); en = min(dlug(fn), ws[-1][0] + ws[-1][1] + 0.14); d = en - st
    CUT.append((st, en))
    tl.append((key, txt, t0, t0 + d, [(t0 + a - st, b, w) for a, b, w in ws]))
    t0 += d + PAUZA
TOTAL = t0 + 0.5
print("dlugosc", round(TOTAL, 2), flush=True)
filt = "".join(f"[{k}:a]atrim={CUT[k][0]:.3f}:{CUT[k][1]:.3f},asetpts=PTS-STARTPTS,apad=pad_dur={PAUZA}[a{k}];" for k in range(len(SEG))) + "".join(f"[a{k}]" for k in range(len(SEG))) + f"concat=n={len(SEG)}:v=0:a=1[out]"
cmd = [FFMPEG, "-y"]
for k in range(len(SEG)): cmd += ["-i", f"s{k}.mp3"]
subprocess.run(cmd + ["-filter_complex", filt, "-map", "[out]", "-ar", "44100", "glos.wav"], check=True, capture_output=True)

BG = (6, 8, 22); TEAL = (0, 229, 255); ORANGE = (255, 150, 40); RED = (255, 59, 92); GREEN = (40, 230, 140); GOLD = (255, 210, 80); WHITE = (240, 244, 255); MUTE = (110, 120, 160)
base = Image.new("RGB", (W, H), BG); d0 = ImageDraw.Draw(base)
for y in range(0, H, 2):
    c = int(24 * y / H); d0.line([(0, y), (W, y)], fill=(6 + c // 3, 8 + c // 4, 22 + c))
for x in range(80, W - 140, 110): d0.line([(x, 580), (x, 1480)], fill=(20, 24, 52))
for y in range(580, 1481, 90): d0.line([(80, y), (W - 150, y)], fill=(20, 24, 52))
enso = Image.open(r"C:\Hexa\roj_repo\marka\Enso_czyste_1080.png").convert("RGB").resize((130, 130))
_a = np.asarray(enso).astype(np.int16); _al = np.clip((_a.max(axis=2) - 22) * 5, 0, 255).astype(np.uint8)
enso = enso.convert("RGBA"); enso.putalpha(Image.fromarray(_al))
base.paste(enso, (W - 170, 40), enso)
d0.text((60, 1815), "XAUUSD  M15  16 Dec 2026  (CET)", font=F(30), fill=MUTE)
d0.text((60, 1860), "Educational only. Not financial advice.", font=F(30), fill=MUTE)

CX0, CX1, CY0, CY1 = 80, W - 150, 580, 1480
pmin, pmax = dzien_lo - 6, dzien_hi + 6
X = lambda i: CX0 + (i + 0.5) * (CX1 - CX0) / N
Y = lambda q: CY1 - (q - pmin) / (pmax - pmin) * (CY1 - CY0)
cw = max(4, int((CX1 - CX0) / N * 0.62))

def seg_at(t):
    for s in tl:
        if t < s[3] + PAUZA: return s
    return tl[-1]

def ease(x): x = max(0.0, min(1.0, x)); return 1 - (1 - x) ** 3

TOP = {"hook": (f"-${int(round(ruch))} TODAY", RED), "map": ("THE MAP WAS READY\nAT 9 AM", TEAL), "asia": ("ASIA = THE MAP", TEAL),
       "london": ("LONDON BREAKS IT", ORANGE), "us": ("US DATA\nFINISHES THE MOVE", RED),
       "lesson": ("ASIA DRAWS THE MAP.\nLONDON SHOWS THE WAY.", GOLD), "next": ("TOMORROW:\n2 CENTRAL BANKS", WHITE)}

def frame(t):
    im = base.copy(); dr = ImageDraw.Draw(im, "RGBA")
    key, txt, a, b, words = seg_at(t); p = (t - a) / max(0.01, b - a)
    vis = N if key != "hook" else max(2, int(N * ease(p * 1.15)))
    def box(ii, col, alpha):
        dr.rectangle([X(ii[0]) - cw, CY0, X(ii[-1]) + cw, CY1], fill=col + (alpha,))
    if key != "hook": box(ia, TEAL, int(40 * ease(p * 3)) if key == "map" else 40)
    if key in ("london", "us", "lesson", "next"): box(il, ORANGE, int(36 * ease(p * 3)) if key == "london" else 36)
    if key in ("us", "lesson", "next"): box(iu, RED, int(36 * ease(p * 3)) if key == "us" else 36)
    if key in ("asia", "london", "us", "lesson", "next"):
        e = ease(p * 2) if key == "asia" else 1
        xe = CX0 + (CX1 - CX0) * e
        for lvl, col, w in ((asia_hi, TEAL, 3), (asia_lo, TEAL, 3), (poc, GOLD, 5)):
            dr.line([(CX0, Y(lvl)), (xe, Y(lvl))], fill=col + (230,), width=w)
            if e > 0.9: dr.text((CX1 + 8, Y(lvl) - 16), f"{lvl:.0f}", font=F(28), fill=col)
    hl = {"london": set(il), "us": set(iu), "asia": set(ia), "map": set(ia)}.get(key)
    for i in range(vis):
        col = GREEN if C[i] >= O[i] else RED
        if hl is not None and i not in hl: col = tuple(v // 3 for v in col)
        dr.line([(X(i), Y(Hh[i])), (X(i), Y(L[i]))], fill=col, width=2)
        y0, y1 = sorted((Y(O[i]), Y(C[i]))); dr.rectangle([X(i) - cw / 2, y0, X(i) + cw / 2, max(y1, y0 + 2)], fill=col)
    if key == "london" and p > 0.25:
        j = [i for i in il if L[i] < asia_lo]
        if j:
            xx, yy = X(j[0]), Y(asia_lo); rr = 26 + 8 * abs(np.sin(t * 6))
            dr.ellipse([xx - rr, yy - rr, xx + rr, yy + rr], outline=ORANGE + (255,), width=6)
    if key != "hook" or p > 0.6:
        lp = C[vis - 1]; dr.text((CX1 + 8, Y(lp) - 16), f"{lp:.0f}", font=FB(30), fill=WHITE)
    s, col = TOP[key]
    sz = 150 if key == "hook" else (84 if "\n" in s else 104)
    sc = 1 + 0.25 * (1 - ease(p * 4))
    fs = int(sz * sc)
    while True:
        fnt = FB(fs); bb = dr.multiline_textbbox((0, 0), s, font=fnt, spacing=8, align="center")
        tw, th = bb[2] - bb[0], bb[3] - bb[1]
        if tw <= W - 90 or fs < 30: break
        fs -= 4
    ty = 330 - th // 2
    glow = Image.new("RGBA", (W, 640), (0, 0, 0, 0)); gd = ImageDraw.Draw(glow)
    gd.multiline_text(((W - tw) / 2, ty), s, font=fnt, fill=col + (210,), spacing=8, align="center")
    g = glow.resize((W // 4, 160)).filter(ImageFilter.GaussianBlur(4)).resize((W, 640))
    im.paste(g, (0, 0), g)
    dr = ImageDraw.Draw(im, "RGBA")
    dr.multiline_text(((W - tw) / 2, ty), s, font=fnt, fill=col, spacing=8, align="center")
    if words:
        n = len([w for w in words if w[0] <= t]); ws_ = words[max(0, n - 4):n + 2]
        f2 = FB(62); full = " ".join(w[2] for w in ws_); x = (W - dr.textlength(full, font=f2)) / 2
        for w in ws_:
            active = w[0] <= t < w[0] + w[1] + 0.15
            dr.text((x, 1600), w[2], font=f2, fill=GOLD if active else WHITE)
            x += dr.textlength(w[2] + " ", font=f2)
    return im

nf = int(TOTAL * FPS)
pr = subprocess.Popen([FFMPEG, "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-i", "glos.wav",
                       "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "160k", "-shortest", "probka_20s.mp4"],
                      stdin=subprocess.PIPE, stderr=subprocess.DEVNULL)
zapis = {0, 15, int(nf * 0.3), int(nf * 0.6), nf - 5}
for k in range(nf):
    fr = frame(k / FPS)
    pr.stdin.write(fr.tobytes())
    if k in zapis: fr.save(f"klatka_{k}.jpg", quality=85)
pr.stdin.close(); pr.wait()
print("gotowe", nf, "klatek", round(TOTAL, 2), "s", flush=True)
