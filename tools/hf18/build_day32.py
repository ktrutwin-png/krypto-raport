# WZOR: film 18:00 w HyperFrames (Day 32, 27.12.2026 - mapa zlota na nowy tydzien).
# uzycie: python tools/hf18/build_day32.py out/2026-12-27-18
# Folder musi miec to samo co dla r*.py: g1/h1/g2 .wav.words.json, bars.txt, audio_mix.wav, zdjecia, + marka/Enso_znak_wodny.png w repo.
# Wynik: <folder>/hf/ (projekt HyperFrames). Render: patrz tools/hf18/README.md.
import json, os, shutil, subprocess, sys
D = os.path.abspath(sys.argv[1]); HERE = os.path.dirname(os.path.abspath(__file__)); REPO = os.path.dirname(os.path.dirname(HERE))
P = os.path.join(D, "hf"); A = os.path.join(P, "assets"); os.makedirs(A, exist_ok=True)
FFMPEG = os.environ.get("FFMPEG", "ffmpeg")
rows = [l.strip().split(";") for l in open(os.path.join(D, "bars.txt")) if l.strip()]
bars = [[r[0][8:10]] + [round(float(x), 2) for x in r[1:5]] for r in rows]
def words(f): return json.load(open(os.path.join(D, f + ".wav.words.json"), encoding="utf-8"))["slowa"]
GAP = 0.10
w1, wh, w2 = words("g1"), words("h1"), words("g2")
d1, dh, d2 = w1[-1][1] + 0.18, wh[-1][1] + 0.18, w2[-1][1] + 0.18
t_h = d1 + GAP; t_2 = t_h + dh + GAP; T = t_2 + d2 + 0.5
allw = [[round(a, 3), round(b, 3), t, 0] for a, b, t in w1] + [[round(a + t_h, 3), round(b + t_h, 3), t, 1] for a, b, t in wh] + [[round(a + t_2, 3), round(b + t_2, 3), t, 0] for a, b, t in w2]
def at(off, ws, key): return next(a + off for a, b, t in ws if key.lower() in t.lower())
K = dict(T=round(T, 3), t_h=round(t_h, 3), t_2=round(t_2, 3), av1=2.0, k_low=round(at(t_h, wh, "low"), 3), k_now=round(at(t_h, wh, "now"), 3),
         k_hol=round(at(t_2, w2, "middle"), 3), k_mark=round(at(t_2, w2, "step"), 3), k_short=round(at(t_2, w2, "short"), 3), k_tom=round(at(t_2, w2, "Tomorrow"), 3))
for f in ("gsap.min.js", "Anton-Regular.ttf", "Inter-Bold.otf"): shutil.copy(os.path.join(HERE, "assets", f), A)
for f in ("audio_mix.wav", "d13_elevator.jpg", "d5_notebook.jpg", "d11_rooftop.jpg", "d9_kitchen_dawn.jpg"): shutil.copy(os.path.join(D, f), A)
shutil.copy(os.path.join(REPO, "marka", "Enso_znak_wodny.png"), os.path.join(A, "enso.png"))
# tla pod wykres: rozmycie i przyciemnienie robimy RAZ w ffmpeg (nie filtrem CSS na kazdej klatce)
for src, dst in (("d21_empty_floor.jpg", "bg1.jpg"), ("d20_faceless_f3.jpg", "bg2.jpg")):
    subprocess.run([FFMPEG, "-v", "error", "-y", "-i", os.path.join(D, src), "-vf",
                    "scale=1242:2208:force_original_aspect_ratio=increase,crop=1242:2208,gblur=sigma=22,eq=brightness=-0.22:saturation=1.15,colorbalance=rs=0.08:bs=0.18:rm=0.05:bm=0.12",
                    "-q:v", "3", os.path.join(A, dst)], check=True)
html = open(os.path.join(HERE, "wzor_day32.html"), encoding="utf-8").read()
html = html.replace("__BARS__", json.dumps(bars)).replace("__WORDS__", json.dumps(allw)).replace("__K__", json.dumps(K)).replace("__T__", "%.2f" % T)
open(os.path.join(P, "index.html"), "w", encoding="utf-8").write(html)
json.dump({"id": "main", "name": os.path.basename(D)}, open(os.path.join(P, "meta.json"), "w"))
print("ok", P, K)
