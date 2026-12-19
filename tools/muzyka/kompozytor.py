"""KOMPOZYTOR - wlasna muzyka do raportow, za kazdym razem inna (szef 19.12.2026 19:06).
Nastroj z rynku (Fear & Greed): strach <=35 smutna/dramatyczna, 36-64 neutralna, >=65 radosna (chciwosc).
Kazdy utwor losowany od nowa: tonacja, tempo, progresja akordow, melodia, brzmienia, rytm, poglos.
Ziarno = data+godzina+nazwa; odcisk kazdego utworu zapisany w uzyte.json - powtorka jest odrzucana i losowana jeszcze raz.
Muzyka w 100% generowana kodem -> zero praw autorskich osob trzecich.
Uzycie: python kompozytor.py <fear_greed 0-100 albo strach|neutralnie|chciwosc> <sekundy> <wyjscie.wav> [ziarno]
"""
import numpy as np, wave, sys, os, json, hashlib, random, datetime
SR = 44100
HERE = os.path.dirname(os.path.abspath(__file__))
UZYTE = os.path.join(HERE, "uzyte.json")
DUR = [0, 2, 4, 5, 7, 9, 11]; MOL = [0, 2, 3, 5, 7, 8, 10]; DOR = [0, 2, 3, 5, 7, 9, 10]; FRY = [0, 1, 3, 5, 7, 8, 10]
NASTROJ = {
    "strach":    dict(skale=[MOL, FRY, DOR], tempo=(58, 78), progi=[[0,5,3,4],[0,3,5,4],[0,6,3,4],[0,5,6,4],[0,1,0,4]], perk=0.25, jasn=(0.5, 0.8), pog=(0.5, 0.75)),
    "neutralnie":dict(skale=[DOR, DUR, MOL], tempo=(84, 100), progi=[[0,3,4,3],[0,5,3,4],[0,4,5,3],[0,2,3,4]], perk=0.55, jasn=(0.9, 1.3), pog=(0.3, 0.5)),
    "chciwosc":  dict(skale=[DUR, DUR, DOR], tempo=(112, 128), progi=[[0,4,5,3],[0,5,3,4],[3,4,0,5],[0,3,4,4],[5,3,0,4]], perk=1.0, jasn=(1.5, 2.2), pog=(0.15, 0.3)),
}
def hz(m): return 440 * 2 ** ((m - 69) / 12)
def env(n, a, r):
    e = np.minimum(1, np.arange(n) / max(1, a * SR)); k = int(r * SR)
    if 0 < k < n: e[-k:] *= np.linspace(1, 0, k)
    return e
def osc(f, n, typ, det=0.0):
    t = np.arange(n) / SR; ph = 2 * np.pi * f * (1 + det) * t
    if typ == "sin": return np.sin(ph)
    if typ == "saw": return sum(np.sin(ph * k) / k for k in range(1, 9)) * 0.6
    if typ == "sqr": return sum(np.sin(ph * k) / k for k in range(1, 10, 2)) * 0.7
    return np.sin(ph) + 0.35 * np.sin(2 * ph) + 0.15 * np.sin(3 * ph)
def pad(fs, dur, typ, rng):
    n = int(dur * SR); s = sum(osc(f, n, typ, d) for f in fs for d in (-0.004, 0, 0.004))
    return s / (len(fs) * 3) * env(n, dur * rng.uniform(0.2, 0.4), dur * 0.4)
def pluck(f, dur, jasn, typ):
    n = int(dur * SR); t = np.arange(n) / SR
    s = sum(np.sin(2 * np.pi * f * k * t) / k ** (1.7 / jasn) for k in range(1, 8)) if typ == "pluck" else osc(f, n, typ)
    return s * np.exp(-t * (3 + 2 / jasn)) * env(n, 0.004, 0.06)
def kick(): n = int(0.35 * SR); t = np.arange(n) / SR; return np.sin(2 * np.pi * np.cumsum(48 + 90 * np.exp(-t * 30)) / SR) * np.exp(-t * 9)
def hat(rng): n = int(0.05 * SR); return rng.standard_normal(n) * np.exp(-np.arange(n) / SR * 90) * 0.3
def snare(rng): n = int(0.18 * SR); t = np.arange(n) / SR; return (rng.standard_normal(n) * 0.6 + np.sin(2 * np.pi * 190 * t)) * np.exp(-t * 22)
def put(b, x, at, g):
    i = int(at * SR); j = min(len(b), i + len(x))
    if 0 <= i < len(b): b[i:j] += x[:j - i] * g
def reverb(x, mix, rng):
    y = x.copy()
    for d in sorted(rng.uniform(0.02, 0.2, 7)): k = int(d * SR); y[k:] += x[:-k] * mix * (0.55 - d)
    return y
def nastroj_z(v):
    if v in NASTROJ: return v
    v = float(v); return "strach" if v <= 35 else ("chciwosc" if v >= 65 else "neutralnie")
def komponuj(nastr, D, seed):
    rng = np.random.default_rng(seed); P = NASTROJ[nastr]
    skala = P["skale"][rng.integers(len(P["skale"]))]; root = int(rng.integers(45, 57))
    bpm = float(rng.uniform(*P["tempo"])); beat = 60 / bpm; bar = beat * 4
    prog = P["progi"][rng.integers(len(P["progi"]))]
    if rng.random() < 0.5: prog = prog[1:] + prog[:1]
    jasn = float(rng.uniform(*P["jasn"])); pt = rng.choice(["sin", "warm", "saw"]); lt = rng.choice(["pluck", "sin", "warm", "sqr"])
    def stopien(s, okt=0): return root + 12 * okt + skala[s % 7] + 12 * (s // 7)
    b = np.zeros(int(D * SR)); mel_s = int(rng.integers(7, 11)); i = 0; t0 = 0.0
    rytm = [x for x in rng.choice([1, 0.5, 0.5, 2, 1.5, 0.25 if nastr == "chciwosc" else 1], 16)]
    while t0 < D:
        st = prog[i % len(prog)]; ch = [stopien(st, 1), stopien(st + 2, 1), stopien(st + 4, 1)]
        put(b, pad([hz(c) for c in ch], bar + 0.4, pt, rng), t0, 0.32)
        put(b, pluck(hz(stopien(st, -1)), bar if nastr == "strach" else beat * 2, 0.8, "pluck"), t0, 0.5)
        if nastr != "strach": put(b, pluck(hz(stopien(st, -1)), beat * 2, 0.8, "pluck"), t0 + bar / 2, 0.4)
        tm = t0; k = 0
        while tm < t0 + bar:
            if rng.random() < (0.55 if nastr == "strach" else 0.85):
                mel_s = int(np.clip(mel_s + rng.choice([-2, -1, -1, 0, 1, 1, 2, 3 if nastr == "chciwosc" else -3]), 5, 13))
                d = rytm[k % 16] * beat
                put(b, pluck(hz(stopien(mel_s, 1)), d * (2.5 if nastr == "strach" else 1.2), jasn, lt), tm, 0.28)
            tm += rytm[k % 16] * beat; k += 1
        t0 += bar; i += 1
    if P["perk"] > 0.3:
        t = 0.0; wz = rng.choice(["4x4", "half", "break"])
        while t < D:
            put(b, kick(), t, 0.75 * P["perk"])
            if wz != "half" or int(t / beat) % 2 == 0: put(b, hat(rng), t + beat / 2, 0.5 * P["perk"])
            if wz == "break" and int(t / beat) % 4 == 2: put(b, snare(rng), t, 0.35 * P["perk"])
            t += beat
    else:
        for t in np.arange(0, D, float(rng.uniform(2.0, 3.2))): put(b, kick(), t, 0.45)
    b = reverb(b, float(rng.uniform(*P["pog"])), rng)
    opis = dict(nastroj=nastr, tonacja=root % 12, skala=skala, bpm=round(bpm), progresja=prog, pad=str(pt), lead=str(lt))
    return b, opis
def zapisz(x, fn):
    x = x / (np.max(np.abs(x)) + 1e-9) * 0.85; f = int(0.8 * SR); x[-f:] *= np.linspace(1, 0, f); x[:2205] *= np.linspace(0, 1, 2205)
    s = (np.stack([x, np.roll(x, int(0.012 * SR))], 1) * 32767).astype(np.int16)
    w = wave.open(fn, "wb"); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(s.tobytes()); w.close()
def main():
    v, D, out = sys.argv[1], float(sys.argv[2]), sys.argv[3]
    base = sys.argv[4] if len(sys.argv) > 4 else datetime.datetime.now().strftime("%Y%m%d%H%M") + os.path.basename(out)
    uz = json.load(open(UZYTE)) if os.path.exists(UZYTE) else []
    nastr = nastroj_z(v)
    for proba in range(50):
        seed = int(hashlib.sha256(f"{base}-{proba}".encode()).hexdigest()[:12], 16)
        x, opis = komponuj(nastr, D, seed)
        odcisk = hashlib.sha256(json.dumps({k: opis[k] for k in opis if k != "nastroj"}, sort_keys=True, default=str).encode()).hexdigest()[:16]
        if odcisk not in uz: break
    uz.append(odcisk); json.dump(uz[-2000:], open(UZYTE, "w"))
    zapisz(x, out); print(json.dumps(opis, default=str))
if __name__ == "__main__":
    main()
