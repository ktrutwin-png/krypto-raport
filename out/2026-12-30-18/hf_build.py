# Day 35 (30.12.2026, sr: temat krypto dnia - BTC +4.7% w tydzien, Fear&Greed 13) - HyperFrames, wg tools/hf18/README.md
import json, os, shutil, subprocess, sys
D = os.path.abspath(sys.argv[1]); REPO = os.path.dirname(os.path.dirname(D)); HF = os.path.join(REPO, "tools", "hf18")
P = os.path.join(D, "hf"); A = os.path.join(P, "assets"); os.makedirs(A, exist_ok=True)
rows = [l.strip().split(";") for l in open(os.path.join(D, "bars.txt")) if l.strip()]
bars = [[r[0][8:10], r[0][11:16]] + [round(float(x), 2) for x in r[1:5]] for r in rows]
def words(f): return json.load(open(os.path.join(D, f + ".wav.words.json"), encoding="utf-8"))["slowa"]
GAP = 0.10
w1, wh, w2 = words("g1"), words("h1"), words("g2")
d1, dh, d2 = w1[-1][1] + 0.18, wh[-1][1] + 0.18, w2[-1][1] + 0.18
t_h = d1 + GAP; t_2 = t_h + dh + GAP; T = t_2 + d2 + 0.6
allw = [[round(a, 3), round(b, 3), t, 0] for a, b, t in w1] + [[round(a + t_h, 3), round(b + t_h, 3), t, 1] for a, b, t in wh] + [[round(a + t_2, 3), round(b + t_2, 3), t, 0] for a, b, t in w2]
def at(off, ws, key): return next(a + off for a, b, t in ws if key.lower() in t.lower())
K = dict(T=round(T, 3), t_h=round(t_h, 3), t_2=round(t_2, 3), av1=round(at(0, w1, "week") + 0.45, 3), k_fear=round(at(0, w1, "fear"), 3),
         k_fg=round(at(t_h, wh, "Fear"), 3), k_month=round(at(t_h, wh, "Extreme"), 3),
         k_loud=round(at(t_2, w2, "loud") - 0.4, 3), k_quiet=round(at(t_2, w2, "quietly"), 3),
         k_step=round(at(t_2, w2, "step") - 0.25, 3), k_weekly=round(at(t_2, w2, "weekly"), 3), k_judge=round(at(t_2, w2, "judge"), 3),
         k_tom=round(at(t_2, w2, "Tonight"), 3), k_tom2=round(at(t_2, w2, "Tomorrow"), 3))
json.dump({"t_h": t_h, "t_2": t_2, "T": T}, open(os.path.join(D, "offsets.json"), "w"))
for f in ("gsap.min.js", "Anton-Regular.ttf", "Inter-Bold.otf"): shutil.copy(os.path.join(HF, "assets", f), A)
for f in ("d7_notebook_amber.jpg", "d7_morning_city.jpg", "day2_n3.jpg", "hexa2.jpg"): shutil.copy(os.path.join(D, f), A)
if os.path.exists(os.path.join(D, "audio_mix.wav")): shutil.copy(os.path.join(D, "audio_mix.wav"), A)
for src, dst in (("bg_a.jpg", "bg1.jpg"), ("bg_b.jpg", "bg2.jpg")):
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", os.path.join(D, src), "-vf",
                    "scale=1242:2208:force_original_aspect_ratio=increase,crop=1242:2208,gblur=sigma=22,eq=brightness=-0.24:saturation=1.1",
                    "-q:v", "3", os.path.join(A, dst)], check=True)
html = open(os.path.join(D, "hf_wzor.html"), encoding="utf-8").read()
html = html.replace("__BARS__", json.dumps(bars)).replace("__WORDS__", json.dumps(allw)).replace("__K__", json.dumps(K)).replace("__TA__", "%.2f" % T).replace("__T__", "%.2f" % T)
open(os.path.join(P, "index.html"), "w", encoding="utf-8").write(html)
json.dump({"id": "main", "name": os.path.basename(D)}, open(os.path.join(P, "meta.json"), "w"))
print("ok", P, K)
