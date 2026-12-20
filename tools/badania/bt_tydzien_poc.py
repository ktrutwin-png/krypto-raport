# -*- coding: utf-8 -*-
# 20.12.2026 15:01 szef: "Tygodniowe VAL i VAH z tygodniowym POC... Short lub Long po odbiciu od POC tygodnia".
# Test na zlocie M15: profil POPRZEDNIEGO tygodnia (VAH/VAL/POC, 70% obszaru wartosci, koszyk 0,5 $),
# w biezacym tygodniu wejscie PO odbiciu (swieca M15 dotyka poziomu i zamyka sie z powrotem po stronie, z ktorej przyszla).
#   A) odbicie od POC tygodnia: z gory -> LONG (cel VAH), z dolu -> SHORT (cel VAL)
#   B) odbicie od sciany tygodnia: od VAL -> LONG, od VAH -> SHORT (cel POC)
#   C) porownanie: to samo co A, ale z POC wczorajszego dnia
# SL = k x ATR(H1,14) od wejscia; TP = poziom-cel albo staly 1R/2R/3R. Koszt 0,29 $ na transakcje. Koniec tygodnia = zamkniecie.
import sys, json, numpy as np, pandas as pd
KOSZT = 0.29; BIN = 0.5
x = pd.read_pickle(r"C:\Hexa\quant\badania\dane\XAUUSD_M15.pkl")[["time", "open", "high", "low", "close", "tick_volume"]].reset_index(drop=True)
x = x[x.time.dt.dayofweek < 5].reset_index(drop=True)
x["tydz"] = x.time.dt.to_period("W-SUN").astype(str); x["dzien"] = x.time.dt.normalize()
# ATR(H1,14) przypisany do swiec M15 (z poprzedniej pelnej godziny - bez zagladania w przyszlosc)
h = x.set_index("time").resample("1h").agg({"high": "max", "low": "min", "close": "last"}).dropna()
tr = np.maximum(h.high - h.low, np.maximum((h.high - h.close.shift()).abs(), (h.low - h.close.shift()).abs()))
atr = tr.rolling(14).mean().shift(1)
x["atr"] = atr.reindex(x.time.dt.floor("1h")).values


def profil(g):
    l, hh, v = g.low.values, g.high.values, g.tick_volume.values.astype(float)
    v = np.where(v > 0, v, 1.0)
    b0 = np.floor(l / BIN).astype(int); b1 = np.floor(hh / BIN).astype(int); lo = b0.min(); hist = np.zeros(b1.max() - lo + 1)
    for a, b, vv in zip(b0 - lo, b1 - lo, v): hist[a:b + 1] += vv / (b - a + 1)
    p = int(hist.argmax()); L, R = p, p; tot = hist.sum(); s = hist[p]
    while s < 0.7 * tot:
        up = hist[R + 1] if R + 1 < len(hist) else -1; dn = hist[L - 1] if L - 1 >= 0 else -1
        if up >= dn: R += 1; s += up
        else: L -= 1; s += dn
    return (lo + R + 1) * BIN, (lo + L) * BIN, (lo + p + 0.5) * BIN   # VAH, VAL, POC


def poziomy(kol, minbar):
    out = {}; klucze = list(dict.fromkeys(x[kol])); grupy = dict(tuple(x.groupby(kol)))
    for i in range(1, len(klucze)):
        g = grupy[klucze[i - 1]]
        if len(g) >= minbar: out[klucze[i]] = profil(g)
    return out


PT = poziomy("tydz", 300); PD_ = poziomy("dzien", 60)
H, L, C, O, A = x.high.values, x.low.values, x.close.values, x.open.values, x.atr.values
TY, DZ, T = x.tydz.values, x.dzien.values, x.time.values


def sygnaly(tryb):
    """Lista (indeks swiecy wejscia, kierunek, cel). Wejscie na zamknieciu swiecy odbicia."""
    S = []; ost = {}
    for i in range(1, len(x)):
        if tryb == "C":
            P = PD_.get(DZ[i]); okres = DZ[i]
        else:
            P = PT.get(TY[i]); okres = TY[i]
        if P is None or not A[i] == A[i] or TY[i] != TY[i - 1]: continue
        vah, val, poc = P
        if tryb in ("A", "C"): kand = ((poc, 1, vah), (poc, -1, val))
        else: kand = ((val, 1, poc), (vah, -1, poc))
        for poziom, k, cel in kand:
            if k == 1: ok = L[i] <= poziom and C[i] > poziom and C[i - 1] > poziom
            else: ok = H[i] >= poziom and C[i] < poziom and C[i - 1] < poziom
            if ok and ost.get((DZ[i], k)) is None:      # najwyzej 1 wejscie na kierunek dziennie
                ost[(DZ[i], k)] = 1; S.append((i, k, cel))
    return S


def graj(S, ksl, tp):
    wyn = []; wolny = 0
    for i, k, cel in S:
        if i < wolny: continue
        we = C[i]; r = ksl * A[i]
        if r < 1: continue
        sl = we - k * r
        if tp == "poziom":
            if (cel - we) * k < 0.5 * r: continue        # cel za blisko - nie ma po co wchodzic
            tpp = cel
        else:
            tpp = we + k * tp * r
        j = i + 1; wy = None
        while j < len(x) and TY[j] == TY[i]:
            if k == 1:
                if L[j] <= sl: wy = sl; break
                if H[j] >= tpp: wy = tpp; break
            else:
                if H[j] >= sl: wy = sl; break
                if L[j] <= tpp: wy = tpp; break
            j += 1
        if wy is None: wy = C[j - 1]
        wolny = j
        wyn.append((T[i], k, ((wy - we) * k - KOSZT) / r, (wy - we) * k - KOSZT))
    return pd.DataFrame(wyn, columns=["t", "k", "R", "usd"])


def opis(w):
    if len(w) < 5: return None
    eq = w.R.cumsum(); dd = float((eq.cummax() - eq).max())
    lata = {int(y): round(float(g.R.sum()), 1) for y, g in w.groupby(pd.to_datetime(w.t).dt.year)}
    return dict(n=len(w), traf=round(100 * float((w.R > 0).mean())), R=round(float(w.R.sum()), 1), srR=round(float(w.R.mean()), 3),
                obsuw=round(dd, 1), usd_001=round(float(w.usd.sum()), 0), lata=lata)


print("okres:", str(x.time.min())[:10], "->", str(x.time.max())[:10], "| tygodni z profilem:", len(PT))
# ile tygodni cena w ogole wraca do POC poprzedniego tygodnia
dot = 0; tyg = 0
for t, g in x.groupby("tydz"):
    P = PT.get(t)
    if P is None: continue
    tyg += 1; dot += int((g.low.min() <= P[2] <= g.high.max()))
print(f"cena dotyka POC poprzedniego tygodnia w {dot} z {tyg} tygodni ({100 * dot / tyg:.0f}%)")
WYN = {}
for tryb, nazwa in (("A", "A odbicie od POC tygodnia"), ("B", "B odbicie od VAH/VAL tygodnia -> POC"), ("C", "C odbicie od POC wczorajszego dnia")):
    S = sygnaly(tryb); print(f"\n=== {nazwa} | sygnalow: {len(S)}")
    for ksl in (1, 2, 3):
        for tp in ("poziom", 1, 2, 3):
            w = graj(S, ksl, tp); o = opis(w)
            if not o: continue
            WYN[f"{tryb}_sl{ksl}_tp{tp}"] = o
            print(f"SL {ksl} ATR, TP {str(tp):6s}: {o['n']:4d} transakcji, trafnosc {o['traf']:2d}%, razem {o['R']:+7.1f} R, srednio {o['srR']:+.3f} R, obsuw {o['obsuw']:5.1f} R | lata {o['lata']}")
# uczciwy podzial: wybor najlepszego wariantu A na pierwszych 60% czasu, sprawdzenie na ostatnich 40%
gran = x.time.iloc[int(len(x) * 0.6)]
print("\n=== A: wybor na danych do", str(gran)[:10], "-> sprawdzenie pozniej")
SA = sygnaly("A"); naj = None
for ksl in (1, 2, 3):
    for tp in ("poziom", 1, 2, 3):
        w = graj(SA, ksl, tp); w["t"] = pd.to_datetime(w.t)
        a, b = w[w.t < gran], w[w.t >= gran]
        if len(a) < 20: continue
        if naj is None or a.R.sum() > naj[0]: naj = (float(a.R.sum()), ksl, tp, len(a), float(b.R.sum()), len(b), float((b.R > 0).mean()) if len(b) else 0)
if naj:
    print(f"najlepszy na probie: SL {naj[1]} ATR, TP {naj[2]} -> {naj[0]:+.1f} R z {naj[3]} transakcji | POZA proba: {naj[4]:+.1f} R z {naj[5]} transakcji, trafnosc {100 * naj[6]:.0f}%")
    WYN["wf_A"] = dict(sl=naj[1], tp=str(naj[2]), R_proba=round(naj[0], 1), n_proba=naj[3], R_poza=round(naj[4], 1), n_poza=naj[5])
json.dump(WYN, open(r"C:\Hexa\lab\bt_tydzien_poc.json", "w"), indent=1)
