# -*- coding: utf-8 -*-
# 20.12.2026 15:06 szef: "sprawdzmy VAH i VAL tygodniowy - jak SPIDI by sie na tym zachowywal" (+ kompas z tygodniowego POC).
# Bierze silnik testu SPIDI 2.0 (bt_spidi_srodek.py = te same zasady co PANEL SPIDI) i podmienia mape scian. TYLKO TEST.
s = open(r"C:\Hexa\lab\bt_spidi_srodek.py", encoding="utf-8").read()

# 1) mapa tygodniowa (profil POPRZEDNIEGO tygodnia: VAH, VAL, POC) obok dziennej
a = "    if P: mapa[int(dni[i])] = P\n"
assert s.count(a) == 1
s = s.replace(a, a + '''MAPA_D = dict(mapa)
TYG = (t // 86400 + 3) // 7          # numer tygodnia (poniedzialek-niedziela, czas serwera)
tw_, tws = np.unique(TYG, return_index=True); twe = np.append(tws[1:], N)
def profil3(L, H, V):
    b0 = np.floor(L / BIN).astype(int); b1 = np.floor(H / BIN).astype(int); lo = b0.min(); hist = np.zeros(b1.max() - lo + 1)
    for x0, x1, vv in zip(b0 - lo, b1 - lo, V): hist[x0:x1 + 1] += vv / (x1 - x0 + 1)
    p = int(hist.argmax()); A, B = p, p; tot = hist.sum(); s_ = hist[p]
    while s_ < 0.7 * tot:
        up = hist[B + 1] if B + 1 < len(hist) else -1; dn = hist[A - 1] if A - 1 >= 0 else -1
        if up >= dn: B += 1; s_ += up
        else: A -= 1; s_ += dn
    return ((lo + B + 1) * BIN, (lo + A) * BIN, (lo + p + 0.5) * BIN)
PW = {}
for i in range(1, len(tw_)):
    a0, e0 = tws[i - 1], twe[i - 1]
    if e0 - a0 >= 300: PW[int(tw_[i])] = profil3(l[a0:e0], h[a0:e0], v[a0:e0])
MAPA_W = {int(dd): PW[(int(dd) + 3) // 7][:2] for dd in dni if (int(dd) + 3) // 7 in PW}
print("tygodni z profilem:", len(PW), "| dni z mapa dzienna:", len(MAPA_D), "| dni z mapa tygodniowa:", len(MAPA_W), flush=True)
''', 1)

# 2) kompas: cena nad / pod POC poprzedniego tygodnia
a = '''REZ["brak"] = np.zeros(N, int)\n'''
assert s.count(a) == 1
s = s.replace(a, a + '''pocw = np.array([PW.get(int(w_), (0, 0, np.nan))[2] for w_ in TYG])
REZ["W1poc"] = np.where(np.isnan(pocw), 0, np.sign(c - np.nan_to_num(pocw))).astype(int)
''', 1)

# 3) zamrazanie scian: reset codziennie (jak dzis) albo raz na tydzien
a = 'TRS = None; RESET = False; NOSAR = False; NOFREEZE = False'
assert s.count(a) == 1
s = s.replace(a, a + '; WRESET = False; TYGL = TYG.tolist()', 1)
a = '        if dz != d: dz = d; zly = {"g": False, "d": False}; czeka = None\n'
assert s.count(a) == 1
s = s.replace(a, '        klucz_ = TYGL[s] if WRESET else d\n        if dz != klucz_: dz = klucz_; zly = {"g": False, "d": False}; czeka = None\n', 1)

# 4) zamiast starego zestawu wariantow - nasz
i = s.index('OUT = open(')
k = s.index('print("KONIEC", file=OUT, flush=True)\nsys.exit()\n') + len('print("KONIEC", file=OUT, flush=True)\nsys.exit()\n')
blok = '''OUT = open(r"C:\\Hexa\\lab\\bt_spidi_tydzien_wynik.txt", "w", encoding="utf-8")
def rozb(rr_):
    return {f"{'L' if kk == 1 else 'S'}-{ty}": round(sum(z[1] for z in rr_ if z[2] == kk and z[3] == ty)) for kk in (1, -1) for ty in ("odbicie", "przebicie", "SAR")}
POT = 0.0; PRZEB = "m15"; SARM15 = False
B = ("brak", "BASE", "BASE", 1.0, 2.0)
for opis, mp, wr, pol in (("1. SPIDI DZIS (sciany z wczoraj)", MAPA_D, False, B),
                          ("2. SPIDI na scianach POPRZEDNIEGO TYGODNIA (zamrazanie scian zdejmowane codziennie)", MAPA_W, False, B),
                          ("3. SPIDI na scianach POPRZEDNIEGO TYGODNIA (zamrazanie scian zdejmowane raz na tydzien)", MAPA_W, True, B),
                          ("4. SPIDI DZIS + kompas POC tygodnia: transakcje pod prad zablokowane", MAPA_D, False, ("W1poc", "BLOCK", "BASE", 1.0, 2.0)),
                          ("5. SPIDI DZIS + kompas POC tygodnia: pod prad pol lota", MAPA_D, False, ("W1poc", "HALF", "BASE", 1.0, 2.0))):
    mapa = mp; WRESET = wr
    rr_ = run(pol); oc = ocena(rr_)
    print(f"{opis}\\n   {oc}\\n   {rozb(rr_)}", file=OUT, flush=True); print(opis, oc, flush=True)
print("KONIEC", file=OUT, flush=True)
sys.exit()
'''
s = s[:i] + blok + s[k:]
open(r"C:\Hexa\lab\bt_spidi_tydzien.py", "w", encoding="utf-8").write(s)
print("ok")
