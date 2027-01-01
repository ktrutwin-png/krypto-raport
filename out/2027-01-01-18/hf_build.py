# Day 37 (01.01.2027, pt: pierwszy wykres 2027 - plaska linia swieta, BTC dziala 24/7) - HyperFrames, wg tools/hf18/README.md
import json, os, shutil, subprocess, sys
D = os.path.abspath(sys.argv[1]); REPO = os.path.dirname(os.path.dirname(D)); HF = os.path.join(REPO, "tools", "hf18")
P = os.path.join(D, "hf"); A = os.path.join(P, "assets"); os.makedirs(A, exist_ok=True)
rows = [l.strip().split(";") for l in open(os.path.join(D, "bars.txt")) if l.strip()]
bars = [[r[0][11:13]] + [round(float(x), 2) for x in r[1:5]] for r in rows]
def words(f): return json.load(open(os.path.join(D, f + ".wav.words.json"), encoding="utf-8"))["slowa"]
GAP = 0.10
w1, wh, w2 = words("g1"), words("h1"), words("g2")
d1, dh, d2 = w1[-1][1] + 0.18, wh[-1][1] + 0.18, w2[-1][1] + 0.18
t_h = d1 + GAP; t_2 = t_h + dh + GAP; T = t_2 + d2 + 0.6
allw = [[round(a, 3), round(b, 3), t, 0] for a, b, t in w1] + [[round(a + t_h, 3), round(b + t_h, 3), t, 1] for a, b, t in wh] + [[round(a + t_2, 3), round(b + t_2, 3), t, 0] for a, b, t in w2]
def at(off, ws, key, n=1):
    m = [a + off for a, b, t in ws if key.lower() in t.lower()]; return m[n - 1]
K = dict(T=round(T, 3), t_h=round(t_h, 3), t_2=round(t_2, 3), av1=round(at(0, w1, "line") + 0.3, 3), k_ny=round(at(0, w1, "Here") , 3),
         k_lon=round(at(t_h, wh, "four"), 3), k_once=round(at(t_h, wh, "Bitcoin"), 3), k_pushed=round(at(t_h, wh, "forty-nine"), 3),
         k_breaks=round(at(t_2, w2, "says") - 0.1, 3), k_thin=round(at(t_2, w2, "little"), 3),
         k_step=round(at(t_2, w2, "step") - 0.25, 3), k_mark=round(at(t_2, w2, "draw"), 3), k_london=round(at(t_2, w2, "Monday"), 3), k_close=round(at(t_2, w2, "mark"), 3),
         k_tom=round(at(t_2, w2, "Tomorrow"), 3))
json.dump({"t_h": t_h, "t_2": t_2, "T": T}, open(os.path.join(D, "offsets.json"), "w"))
for f in ("gsap.min.js", "Anton-Regular.ttf", "Inter-Bold.otf"): shutil.copy(os.path.join(HF, "assets", f), A)
for f in ("d17_bike_promenade.jpg", "bn_01_pion_dziennik.jpg", "bn_04_pion_dyscyplina.jpg", "bn_05_pion_bitcoin.jpg"): shutil.copy(os.path.join(D, f), A)
shutil.copy(os.path.join(D, "audio_mix.wav"), A)
for src, dst in (("bg_a.jpg", "bg1.jpg"), ("bg_b.jpg", "bg2.jpg")):
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", os.path.join(D, src), "-vf",
                    "scale=1242:2208:force_original_aspect_ratio=increase,crop=1242:2208,gblur=sigma=22,eq=brightness=-0.24:saturation=1.1",
                    "-q:v", "3", os.path.join(A, dst)], check=True)
html = open(os.path.join(D, "hf_wzor.html"), encoding="utf-8").read()
html = html.replace("__BARS__", json.dumps(bars)).replace("__WORDS__", json.dumps(allw)).replace("__K__", json.dumps(K)).replace("__TA__", "%.2f" % T).replace("__T__", "%.2f" % T)
open(os.path.join(P, "index.html"), "w", encoding="utf-8").write(html)
json.dump({"id": "main", "name": os.path.basename(D)}, open(os.path.join(P, "meta.json"), "w"))
print("ok", P, K)
