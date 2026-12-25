# -*- coding: utf-8 -*-
"""BADANIE 25.12.2026 (szef 8.12 / 10.12 odlozyl, 24.12: "zrob teraz"):
skaner rynku, ktory sam wykrywa konsolidacje (zygzak) albo trend i przelacza SPIDI (sciany wczorajszego VAH/VAL) <-> FOX (trend).
TYLKO BADANIE - nic nie zmienia w botach ani w Panelu.

Dane: XAUUSD M15 2022-08 -> 2026-11 (C:\\Hexa\\quant\\badania\\dane\\XAUUSD_M15.pkl, czas serwera = NL + 1 h), 0.05 lota na bota.
Transakcje: SPIDI 2.0 z silnika bt_spidiA_kompas.py (kopia bez MT5: skaner_silnik_spidi.py -> tr_spidi_M15_pkl.json, koszt = spread w silniku),
            FOX bez Londynu z bt_poc_wyjscie.py (tr_fox_M15.json) - tu DOLICZONY koszt spreadu z danych (w tescie z 11.12 go nie bylo).
Skaner = filtr NOWYCH wejsc: bot liczy swoje sygnaly caly czas "na sucho", skaner tylko pozwala albo nie pozwala wejsc.
Kazda cecha liczona wylacznie z danych znanych przed decyzja (przed sesja albo do godziny decyzji w trakcie dnia).
Uczciwosc: reguly wybierane na pierwszych 60% dni, sprawdzane na ostatnich 40% + walk-forward (nauka 365 dni -> test 91 dni).
Uruchomienie na serwerze: python skaner_silnik_spidi.py M15 eksport ; python skaner_trend_zygzak.py
"""
import json, numpy as np, pandas as pd
LAB = r"C:\Hexa\lab"; DD = r"C:\Hexa\quant\badania\dane"; OUT = LAB + r"\skaner"; PT = 5.0; BIN = 0.5
def P(*a): print(*a, flush=True)

# ---------------------------------------------------------------- dane
x = pd.read_pickle(DD + r"\XAUUSD_M15.pkl")[["time", "open", "high", "low", "close", "tick_volume", "spread"]]
x = x.drop_duplicates("time").sort_values("time").reset_index(drop=True)
T = x.time; o, h, l, c, v = (x[k].values.astype(float) for k in ("open", "high", "low", "close", "tick_volume"))
sp = x.spread.values.astype(float) * 0.01; ts = T.values.astype("datetime64[s]").astype("int64"); N = len(x)
trv = np.maximum(h - l, np.maximum(abs(h - np.roll(c, 1)), abs(l - np.roll(c, 1)))); atr15 = pd.Series(trv).rolling(14).mean().values
hr = (T.dt.hour + T.dt.minute / 60).values
dv = T.dt.normalize().values; ud, st = np.unique(dv, return_index=True); en = np.append(st[1:], N); ND = len(ud)
P(f"dane M15: {T.iloc[0]} -> {T.iloc[-1]} | swiec {N} | dni {ND}")

# ---------------------------------------------------------------- transakcje
poz = pd.Series(np.arange(N), index=ts)
S = pd.DataFrame(json.load(open(OUT + r"\tr_spidi_M15_pkl.json")), columns=["t0", "usd", "k", "typ", "t1", "ryz"]); S["bot"] = "S"
F = pd.DataFrame(json.load(open(LAB + r"\tr_fox_M15.json")), columns=["t0", "usd", "k", "typ", "t1"]); F["bot"] = "F"
fi = poz.reindex(F.t0.values).values; assert not np.isnan(fi).any(), "FOX: brak swiecy"; fi = fi.astype(int)
fox_brutto = F.usd.sum(); F["usd"] = F.usd - sp[fi] * PT; F["ryz"] = 2 * atr15[fi] * PT + sp[fi] * PT
P(f"FOX: brutto {fox_brutto:+.0f} $ -> po spreadzie {F.usd.sum():+.0f} $ (koszt {fox_brutto - F.usd.sum():.0f} $, {len(F)} transakcji)")
TR = pd.concat([S, F], ignore_index=True); TR["te"] = TR.t0 + 900
TR["day"] = pd.to_datetime(TR.te, unit="s").dt.normalize(); TR["dz1"] = pd.to_datetime(TR.t1, unit="s").dt.normalize()
TR["hr"] = (TR.te % 86400) / 3600.0; TR["R"] = TR.usd / TR.ryz

# ---------------------------------------------------------------- cechy (zero zagladania w przyszlosc)
def profil(L, H, V):
    if len(L) < 20: return None
    b0 = np.floor(L / BIN).astype(int); b1 = np.floor(H / BIN).astype(int); lo = b0.min(); hist = np.zeros(b1.max() - lo + 1)
    for x0, x1, vv in zip(b0 - lo, b1 - lo, V): hist[x0:x1 + 1] += vv / (x1 - x0 + 1)
    p = int(hist.argmax()); A, B = p, p; tot = hist.sum(); s = hist[p]
    while s < 0.7 * tot:
        up = hist[B + 1] if B + 1 < len(hist) else -1; dn = hist[A - 1] if A - 1 >= 0 else -1
        if up >= dn: B += 1; s += up
        else: A -= 1; s += dn
    return ((lo + B + 1) * BIN, (lo + A) * BIN, (lo + p + 0.5) * BIN)   # VAH, VAL, POC
prof = [profil(l[a:e], h[a:e], v[a:e]) for a, e in zip(st, en)]
dH = np.maximum.reduceat(h, st); dL = np.minimum.reduceat(l, st); dC = c[en - 1]
dTR = np.r_[np.nan, np.maximum(dH[1:] - dL[1:], np.maximum(abs(dH[1:] - dC[:-1]), abs(dL[1:] - dC[:-1])))]
atrD = pd.Series(dTR).rolling(14).mean().values
cs = np.cumsum(np.abs(np.diff(c, prepend=c[0])))
def er(i_end, n):   # efektywnosc Kaufmana na zamknieciach c[i_end-n .. i_end]
    a = i_end - n
    if a < 0: return np.nan
    den = cs[i_end] - cs[a]; return abs(c[i_end] - c[a]) / den if den > 0 else np.nan
def adx(H, L, C, n=14):
    up = H[1:] - H[:-1]; dn = L[:-1] - L[1:]
    pdm = np.where((up > dn) & (up > 0), up, 0.0); mdm = np.where((dn > up) & (dn > 0), dn, 0.0)
    tr_ = np.maximum(H[1:] - L[1:], np.maximum(abs(H[1:] - C[:-1]), abs(L[1:] - C[:-1])))
    w = lambda a: pd.Series(a).ewm(alpha=1 / n, adjust=False).mean().values
    a_ = w(tr_); pdi = 100 * w(pdm) / a_; mdi = 100 * w(mdm) / a_
    return np.r_[np.nan, w(100 * abs(pdi - mdi) / (pdi + mdi + 1e-12))], np.r_[np.nan, a_]
DNI = pd.DatetimeIndex(ud)
def cecha_tf(reg, godz):   # ADX i nachylenie srednich z ostatniej ZAMKNIETEJ swiecy przed startem dnia
    g = x.set_index("time").resample(reg).agg({"high": "max", "low": "min", "close": "last"}).dropna()
    A, a_ = adx(g.high.values, g.low.values, g.close.values)
    e20 = g.close.ewm(span=20, adjust=False).mean().values; e50 = g.close.ewm(span=50, adjust=False).mean().values
    dost = g.index + pd.Timedelta(hours=godz)
    s1 = pd.Series(A, index=dost); s2 = pd.Series(abs(e20 - e50) / a_, index=dost); s1.iloc[:60] = np.nan; s2.iloc[:60] = np.nan
    return s1.reindex(DNI, method="ffill").values, s2.reindex(DNI, method="ffill").values
adx_h1, nach_h1 = cecha_tf("1h", 1); adx_h4, nach_h4 = cecha_tf("4h", 4)
d1 = pd.read_pickle(DD + r"\XAUUSD_D1.pkl")[["time", "close"]]
own = pd.DataFrame({"time": DNI, "close": dC})
dc = pd.concat([d1[d1.time < own.time.iloc[0]], own]).drop_duplicates("time", keep="last").set_index("time").close.sort_index()
dc = dc[dc.index.dayofweek < 5]
wk = dc.resample("W-FRI").last().dropna(); mn = dc.resample("ME").last().dropna()
er_ser = lambda s, n: (s - s.shift(n)).abs() / s.diff().abs().rolling(n).sum()
def przed(s):   # ostatnia wartosc z okresu ZAMKNIETEGO przed dniem D (etykieta < D)
    idx = np.searchsorted(s.index.values, ud, side="left") - 1
    return np.where(idx >= 0, s.values[np.maximum(idx, 0)], np.nan)
w1_er8 = przed(er_ser(wk, 8)); mn_er6 = przed(er_ser(mn, 6))
w1k = przed(np.sign(wk - wk.shift(4))); mnk = przed(np.sign(mn - mn.shift(3)))
# kalendarz danych USA: na serwerze jest tylko biezacy tydzien (C:\Hexa\kalendarz\tydzien.json), bez historii.
# Przyblizenie: Fed (lista), CPI (lista do 2025), NFP = pierwszy piatek miesiaca. Dokladna miara z danych = "szarpniecie" nizej.
FOMC = """2022-09-21 2022-11-02 2022-12-14 2023-02-01 2023-03-22 2023-05-03 2023-06-14 2023-07-26 2023-09-20 2023-11-01 2023-12-13
2024-01-31 2024-03-20 2024-05-01 2024-06-12 2024-07-31 2024-09-18 2024-11-07 2024-12-18 2025-01-29 2025-03-19 2025-05-07 2025-06-18
2025-07-30 2025-09-17 2025-10-29 2025-12-10 2026-01-28 2026-03-18 2026-04-29 2026-06-17 2026-07-29 2026-09-16 2026-10-28 2026-12-09""".split()
CPI = """2022-09-13 2022-10-13 2022-11-10 2022-12-13 2023-01-12 2023-02-14 2023-03-14 2023-04-12 2023-05-10 2023-06-13 2023-07-12 2023-08-10
2023-09-13 2023-10-12 2023-11-14 2023-12-12 2024-01-11 2024-02-13 2024-03-12 2024-04-10 2024-05-15 2024-06-12 2024-07-11 2024-08-14
2024-09-11 2024-10-10 2024-11-13 2024-12-11 2025-01-15 2025-02-12 2025-03-12 2025-04-10 2025-05-13 2025-06-11 2025-07-15 2025-08-12
2025-09-11 2025-10-24""".split()
NFP = [str(d.date()) for d in pd.date_range("2022-08-01", "2026-12-31", freq="D") if d.dayofweek == 4 and d.day <= 7]
DANE = set(FOMC + CPI + NFP); dane_d = np.array([str(pd.Timestamp(d).date()) in DANE for d in ud])
# szarpniecie po danych USA (definicja z 11.12: skok w 30 min od 15:30 lub 17:00 serwera >= 3x zwykla swieca M15 i cena zostaje po stronie skoku)
med = pd.Series(h - l).rolling(1920, min_periods=500).median().shift(1).values; szarp = np.zeros(ND, bool)
for i in range(ND):
    a, e = st[i], en[i]
    for hh in (15.5, 17.0):
        jj = np.where(hr[a:e] == hh)[0]
        if not len(jj): continue
        j = a + jj[0]
        if j + 2 > e or med[j] != med[j]: continue
        pre = o[j]; up = h[j:j + 2].max() - pre; dn = pre - l[j:j + 2].min(); k = 1 if up >= dn else -1; skok = max(up, dn)
        if k * (c[j + 1] - pre) >= 0.5 * skok and skok / med[j] >= 3: szarp[i] = True
rows = []
for i in range(ND):
    r = {"day": ud[i]}
    if i >= 16 and prof[i - 1] is not None and atrD[i - 2] == atrD[i - 2]:
        VAH, VAL, POC = prof[i - 1]; w = max(VAH - VAL, BIN); a = st[i]; op = o[a]
        r.update(otw_poza=float(op > VAH or op < VAL), otw_od_poc=abs(op - POC) / w, szer_va=w / atrD[i - 1],
                 zakres_wcz=(dH[i - 1] - dL[i - 1]) / atrD[i - 2], er_8h=er(a - 1, 32), er_24h=er(a - 1, 96), er_48h=er(a - 1, 192),
                 adx_h1=adx_h1[i], adx_h4=adx_h4[i], nach_h1=nach_h1[i], nach_h4=nach_h4[i], w1_er8=w1_er8[i], mn_er6=mn_er6[i],
                 w1_mn_zgodne=float(w1k[i] == mnk[i] and w1k[i] != 0), dane_dzis=float(dane_d[i]), dane_wczoraj=float(dane_d[i - 1]),
                 szarp_wczoraj=float(szarp[i - 1]), szarp_dzis=float(szarp[i]))
        for tau in (10, 15):   # decyzja w trakcie dnia: 10:00 serwera = start Londynu, 15:00 serwera = po Londynie / start USA
            k_ = a + int((hr[a:en[i]] < tau).sum())
            if k_ - a >= 8:
                for X in (2, 4, 8):
                    cl = c[k_ - X:k_]; r[f"poza{X}_{tau}"] = float((cl > VAH).all() or (cl < VAL).all())
                den = cs[k_ - 1] - cs[a] + abs(c[a] - o[a])
                r[f"er_dnia_{tau}"] = abs(c[k_ - 1] - o[a]) / den if den > 0 else np.nan
                r[f"zakres_dnia_{tau}"] = (h[a:k_].max() - l[a:k_].min()) / atrD[i - 1]
    rows.append(r)
FE = pd.DataFrame(rows).set_index("day")
# (nazwa, godzina decyzji serwera albo None = raz dziennie przed sesja, czy tak/nie)
CECHY = [("otw_poza", None, 1), ("otw_od_poc", None, 0), ("szer_va", None, 0), ("zakres_wcz", None, 0), ("er_8h", None, 0), ("er_24h", None, 0),
         ("er_48h", None, 0), ("adx_h1", None, 0), ("adx_h4", None, 0), ("nach_h1", None, 0), ("nach_h4", None, 0), ("w1_er8", None, 0),
         ("mn_er6", None, 0), ("w1_mn_zgodne", None, 1), ("dane_dzis", None, 1), ("dane_wczoraj", None, 1), ("szarp_wczoraj", None, 1),
         ("poza2_10", 10, 1), ("poza4_10", 10, 1), ("er_dnia_10", 10, 0), ("zakres_dnia_10", 10, 0),
         ("poza2_15", 15, 1), ("poza4_15", 15, 1), ("poza8_15", 15, 1), ("er_dnia_15", 15, 0), ("zakres_dnia_15", 15, 0), ("szarp_dzis", 17.5, 1)]
OPIS = {"otw_poza": "otwarcie dnia poza wczorajszym VAH-VAL", "otw_od_poc": "odleglosc otwarcia od wczorajszego POC (w szerokosciach VA)",
        "szer_va": "szerokosc wczorajszego VAH-VAL do ATR dziennego", "zakres_wcz": "wczorajszy zakres dnia do ATR dziennego (dzien 'zywy')",
        "er_8h": "efektywnosc ruchu 8 h", "er_24h": "efektywnosc ruchu 24 h", "er_48h": "efektywnosc ruchu 48 h", "adx_h1": "ADX H1", "adx_h4": "ADX H4",
        "nach_h1": "rozjazd srednich 20/50 na H1", "nach_h4": "rozjazd srednich 20/50 na H4", "w1_er8": "sila trendu tygodniowego (8 tyg.)",
        "mn_er6": "sila trendu miesiecznego (6 mies.)", "w1_mn_zgodne": "tydzien i miesiac w tym samym kierunku", "dane_dzis": "dzien waznych danych USA (kalendarz przyblizony)",
        "dane_wczoraj": "dzien po waznych danych USA (kalendarz przyblizony)", "szarp_wczoraj": "dzien po szarpnieciu na danych USA",
        "poza2_10": "o 10:00 dwie swiece M15 poza VAH/VAL", "poza4_10": "o 10:00 cztery swiece M15 poza VAH/VAL", "er_dnia_10": "efektywnosc ruchu od polnocy do 10:00",
        "zakres_dnia_10": "zakres dnia do 10:00 do ATR dziennego", "poza2_15": "o 15:00 dwie swiece M15 poza VAH/VAL", "poza4_15": "o 15:00 cztery swiece M15 poza VAH/VAL",
        "poza8_15": "o 15:00 osiem swiec M15 (2 h) poza VAH/VAL", "er_dnia_15": "efektywnosc ruchu od polnocy do 15:00", "zakres_dnia_15": "zakres dnia do 15:00 do ATR dziennego",
        "szarp_dzis": "po szarpnieciu na danych USA dzis (od 17:30)"}
ok = FE.dropna(subset=["otw_poza", "adx_h4", "nach_h4", "w1_er8", "mn_er6", "er_48h"]).index
ok = ok[ok.dayofweek < 5]; D0, DK = ok.min(), min(ok.max(), TR.day.max())
TR = TR[(TR.day >= D0) & (TR.day <= DK)].merge(FE, left_on="day", right_index=True, how="left").reset_index(drop=True)
dni_ok = ok[(ok >= D0) & (ok <= DK)]; D60 = dni_ok[int(0.6 * len(dni_ok))]
P(f"okres badania {D0.date()} -> {DK.date()} | dni sesyjnych {len(dni_ok)} | nauka do {D60.date()} (60%), sprawdzenie od {D60.date()} (40%)")

# ---------------------------------------------------------------- liczenie
def licz(tr):
    if not len(tr): return dict(usd=0, R=0.0, n=0, traf=0, dd=0, lata={})
    d = tr.groupby("dz1").usd.sum().sort_index(); eq = np.r_[0.0, d.cumsum().values]
    return dict(usd=round(tr.usd.sum()), R=round(tr.R.sum(), 1), n=len(tr), traf=round(100 * (tr.usd > 0).mean()), dd=round((np.maximum.accumulate(eq) - eq).max()),
                lata={int(k): round(vv) for k, vv in tr.groupby(tr.day.dt.year).usd.sum().items()})
def fmt(s): return f"{s['usd']:+7d} $ ({s['R']:+7.1f} R) | obsuniecie {s['dd']:5d} $ | transakcji {s['n']:4d}, trafnosc {s['traf']}% | lata " + ", ".join(f"{k}: {vv:+d}" for k, vv in s["lata"].items())
def okres(tr, a, b): return tr[(tr.day >= a) & (tr.day < b)]
KON = DK + pd.Timedelta(days=1); TRN = okres(TR, D0, D60); TST = okres(TR, D60, KON)
P("\n=== 1. PUNKT ODNIESIENIA (0.05 lota na bota, po kosztach) ===")
for nz, m in (("SPIDI sam", TR.bot == "S"), ("FOX sam", TR.bot == "F"), ("OBA RAZEM", TR.bot != "")):
    P(f"{nz:10} caly okres: {fmt(licz(TR[m]))}")
    P(f"{'':10} nauka 60%: {fmt(licz(TRN[m[TRN.index]]))}")
    P(f"{'':10} test 40% : {fmt(licz(TST[m[TST.index]]))}")
dd_ = pd.DataFrame({"S": TR[TR.bot == "S"].groupby("dz1").usd.sum(), "F": TR[TR.bot == "F"].groupby("dz1").usd.sum()}).fillna(0)
P(f"korelacja dziennych wynikow SPIDI/FOX: {dd_.S.corr(dd_.F):+.2f} | dni na minusie: SPIDI {100 * (dd_.S < 0).mean():.0f}%, FOX {100 * (dd_.F < 0).mean():.0f}%, razem {100 * ((dd_.S + dd_.F) < 0).mean():.0f}%")
de = pd.DataFrame({"S": TR[TR.bot == "S"].groupby("day").usd.sum(), "F": TR[TR.bot == "F"].groupby("day").usd.sum()}).fillna(0)
P(f"SUFIT (skaner jasnowidz, ktory co dzien zna wynik z gory): {(de.S.clip(lower=0) + de.F.clip(lower=0)).sum():+.0f} $ | jasnowidz 'jeden bot dziennie': {np.maximum(np.maximum(de.S, de.F), 0).sum():+.0f} $")

def stan(tr, f, thr):
    vv = tr[f].values.astype(float); return np.nan_to_num(vv, nan=-1e9) > (0.5 if thr is None else thr)
def po(tr, tau): return np.ones(len(tr), bool) if tau is None else (tr.hr.values >= tau)
def tabela(tr, f, tau, thr):
    s = stan(tr, f, thr); p = po(tr, tau); b = tr.bot.values; u = tr.usd.values
    return {(bb, z): float(u[(b == bb) & (s == z) & p].sum()) for bb in "SF" for z in (0, 1)}
def maska(tr, f, tau, thr, mp):
    s = stan(tr, f, thr); p = po(tr, tau); b = tr.bot.values; okm = np.zeros(len(tr), bool)
    for (bb, z), on in mp.items():
        if on: okm |= (b == bb) & (s == z)
    return okm | ~p
def tryb(mp, z): return (("SPIDI" if mp[("S", z)] else "") + ("+" if mp[("S", z)] and mp[("F", z)] else "") + ("FOX" if mp[("F", z)] else "")) or "ZADEN"
def przelaczen(f, tau, thr, mp, a, b):
    dni_ = dni_ok[(dni_ok >= a) & (dni_ok < b)]; vv = FE.loc[dni_, f].values.astype(float)
    s = np.nan_to_num(vv, nan=-1e9) > (0.5 if thr is None else thr); t_ = np.array([tryb(mp, int(z)) for z in s])
    if tau is None: return int((t_[1:] != t_[:-1]).sum())
    return int(2 * (t_ != "SPIDI+FOX").sum())   # w trakcie dnia: wlaczenie trybu i powrot do "oba" po polnocy
def progi(f, isb, a, b):
    if isb: return [None]
    vv = FE.loc[dni_ok[(dni_ok >= a) & (dni_ok < b)], f].dropna().values
    return [float(q) for q in np.quantile(vv, [1 / 3, 0.5, 2 / 3])] if len(vv) > 30 else []
PRZEL = {"FOX w stanie TAK, SPIDI w stanie NIE": {("S", 0): True, ("S", 1): False, ("F", 0): False, ("F", 1): True},
         "SPIDI w stanie TAK, FOX w stanie NIE": {("S", 0): False, ("S", 1): True, ("F", 0): True, ("F", 1): False}}

P("\n=== 2. KAZDA CECHA OSOBNO: ile zarabia kazdy bot w stanie NIE / TAK (caly okres; prog = mediana z okresu nauki) ===")
for f, tau, isb in CECHY:
    pr = progi(f, isb, D0, D60); thr = None if isb else pr[1]
    A = tabela(TRN, f, tau, thr); B = tabela(TST, f, tau, thr); s = stan(TR, f, thr); p = po(TR, tau)
    n1 = int((s & p & (TR.bot == "S")).sum()); n0 = int((~s & p & (TR.bot == "S")).sum()); m1 = int((s & p & (TR.bot == "F")).sum()); m0 = int((~s & p & (TR.bot == "F")).sum())
    P(f"{f:15} {OPIS[f]}" + ("" if isb else f" > {thr:.2f}") + (f" [decyzja {tau}:00 serwera]" if tau else ""))
    P(f"    SPIDI  NIE: nauka {A[('S', 0)]:+7.0f} test {B[('S', 0)]:+7.0f} ({n0} tr.) | TAK: nauka {A[('S', 1)]:+7.0f} test {B[('S', 1)]:+7.0f} ({n1} tr.)")
    P(f"    FOX    NIE: nauka {A[('F', 0)]:+7.0f} test {B[('F', 0)]:+7.0f} ({m0} tr.) | TAK: nauka {A[('F', 1)]:+7.0f} test {B[('F', 1)]:+7.0f} ({m1} tr.)")

P("\n=== 3. REGULY WYBRANE NA 60% -> SPRAWDZENIE NA 40% ===")
bN, bT = licz(TRN), licz(TST); P(f"OBA ZAWSZE RAZEM: nauka {bN['usd']:+d} $ (obs. {bN['dd']}) | test {bT['usd']:+d} $ ({bT['R']:+.1f} R, obs. {bT['dd']} $)")
kand = []
for f, tau, isb in CECHY:
    for thr in progi(f, isb, D0, D60):
        tb = tabela(TRN, f, tau, thr); mp = {k_: vv > 0 for k_, vv in tb.items()}
        if not all(mp.values()):
            a_, b_ = licz(TRN[maska(TRN, f, tau, thr, mp)]), licz(TST[maska(TST, f, tau, thr, mp)])
            kand.append(dict(rodzaj="filtr", f=f, tau=tau, thr=thr, mp=mp, n=a_, t=b_, prz=przelaczen(f, tau, thr, mp, D60, KON)))
        nz, mp2 = max(PRZEL.items(), key=lambda kv: TRN.usd.values[maska(TRN, f, tau, thr, kv[1])].sum())
        a_, b_ = licz(TRN[maska(TRN, f, tau, thr, mp2)]), licz(TST[maska(TST, f, tau, thr, mp2)])
        kand.append(dict(rodzaj="przelacznik", f=f, tau=tau, thr=thr, mp=mp2, n=a_, t=b_, prz=przelaczen(f, tau, thr, mp2, D60, KON)))
def opis_reg(k_): return f"{k_['f']}" + ("" if k_["thr"] is None else f" > {k_['thr']:.2f}") + (f" @{k_['tau']}" if k_["tau"] else "") + f": NIE -> {tryb(k_['mp'], 0)}, TAK -> {tryb(k_['mp'], 1)}"
for rodz in ("filtr", "przelacznik"):
    kk = sorted([k_ for k_ in kand if k_["rodzaj"] == rodz], key=lambda k_: -k_["n"]["usd"])
    lep = [k_ for k_ in kk if k_["t"]["usd"] > bT["usd"]]; lep_dd = [k_ for k_ in kk if k_["t"]["usd"] > bT["usd"] and k_["t"]["dd"] <= bT["dd"]]
    P(f"\n--- {rodz.upper()}: {len(kk)} regul | na tescie lepszy wynik niz 'oba razem': {len(lep)} | lepszy wynik I nie wieksze obsuniecie: {len(lep_dd)} | mediana roznicy na tescie {np.median([k_['t']['usd'] - bT['usd'] for k_ in kk]):+.0f} $")
    for k_ in kk[:12]:
        P(f"  {opis_reg(k_)}\n      nauka {k_['n']['usd']:+d} $ ({k_['n']['usd'] - bN['usd']:+d} do 'oba', obs. {k_['n']['dd']}) | TEST {k_['t']['usd']:+d} $ ({k_['t']['usd'] - bT['usd']:+d} do 'oba', {k_['t']['R']:+.1f} R, obs. {k_['t']['dd']} $, transakcji {k_['t']['n']}, przelaczen {k_['prz']}) lata {k_['t']['lata']}")
    naj = sorted(kk, key=lambda k_: -k_["t"]["usd"])[:5]; P("  (dla porownania - 5 najlepszych PO FAKCIE na tescie, czyli wybor z zagladaniem; nie wolno ich brac za dowod):")
    for k_ in naj: P(f"     {opis_reg(k_)} | nauka {k_['n']['usd'] - bN['usd']:+d} do 'oba' | test {k_['t']['usd'] - bT['usd']:+d} do 'oba', obs. {k_['t']['dd']}")

# ---------------------------------------------------------------- walk-forward: nauka 365 dni -> test 91 dni
P("\n=== 4. WALK-FORWARD (nauka 365 dni -> 91 dni nieznanych, krok 91 dni) ===")
okna = []; a = D0 + pd.Timedelta(days=365)
while a + pd.Timedelta(days=45) <= DK: okna.append((a - pd.Timedelta(days=365), a, min(a + pd.Timedelta(days=91), KON))); a += pd.Timedelta(days=91)
def wf(rodz, rodziny):
    kw = []; wzi = []
    for (n0, n1, t1) in okna:
        trn, tst = okres(TR, n0, n1), okres(TR, n1, t1); naj = None
        for f, tau, isb in rodziny:
            for thr in progi(f, isb, n0, n1):
                if rodz == "filtr":
                    tb = tabela(trn, f, tau, thr); mp = {k_: vv > 0 for k_, vv in tb.items()}; zn = trn.usd.sum() - sum(vv for vv in tb.values() if vv <= 0)
                else:
                    nz, mp = max(PRZEL.items(), key=lambda kv: trn.usd.values[maska(trn, f, tau, thr, kv[1])].sum()); zn = trn.usd.values[maska(trn, f, tau, thr, mp)].sum()
                if naj is None or zn > naj[0]: naj = (zn, f, tau, thr, mp)
        if naj is None: m = np.ones(len(tst), bool)
        else: m = maska(tst, naj[1], naj[2], naj[3], naj[4])
        kw.append((n1, float(tst.usd.sum()), float(tst.usd.values[m].sum()), naj)); wzi.append(tst[m])
    return kw, licz(pd.concat(wzi))
bw = licz(pd.concat([okres(TR, n1, t1) for (_, n1, t1) in okna]))
P(f"okien: {len(okna)} ({okna[0][1].date()} -> {okna[-1][2].date()}) | OBA ZAWSZE RAZEM na tych oknach: {fmt(bw)}")
wyn_wf = {}
for rodz in ("filtr", "przelacznik"):
    P(f"\n--- {rodz.upper()}: kazda cecha osobno (prog i tryby dobierane w kazdym oknie od nowa) ---")
    for cc in CECHY:
        kw, s_ = wf(rodz, [cc]); lep = sum(1 for z in kw if z[2] > z[1] + 1); gor = sum(1 for z in kw if z[2] < z[1] - 1)
        wyn_wf[(rodz, cc[0])] = (s_["usd"] - bw["usd"], s_["dd"], lep, gor)
        P(f"  {cc[0]:15} {s_['usd']:+7d} $ ({s_['usd'] - bw['usd']:+6d} do 'oba') | obs. {s_['dd']:5d} $ (oba: {bw['dd']}) | kwartaly lepsze {lep}, gorsze {gor}, bez roznicy {len(kw) - lep - gor}")
    for nazwa, rodz_ in (("AUTO - najlepsza cecha z calej listy w kazdym oknie", CECHY), ("AUTO tylko cechy dzienne", [z for z in CECHY if z[1] is None]), ("AUTO tylko cechy w trakcie dnia", [z for z in CECHY if z[1] is not None])):
        kw, s_ = wf(rodz, rodz_); lep = sum(1 for z in kw if z[2] > z[1] + 1); gor = sum(1 for z in kw if z[2] < z[1] - 1)
        P(f"  >> {nazwa}: {fmt(s_)}\n     roznica do 'oba razem' {s_['usd'] - bw['usd']:+d} $ | kwartaly lepsze {lep}, gorsze {gor}, bez roznicy {len(kw) - lep - gor}")
        if rodz_ is CECHY:
            for z in kw: P(f"       {z[0].date()}: oba {z[1]:+7.0f} | skaner {z[2]:+7.0f} | wybrano {z[3][1]}" + ("" if z[3][3] is None else f" > {z[3][3]:.2f}") + f" NIE->{tryb(z[3][4], 0)} TAK->{tryb(z[3][4], 1)}")
# ---------------------------------------------------------------- dokladka: SPIDI rozbity na odbicia i przebicia
P("\n=== 5. DOKLADKA: SPIDI rozbity na ODBICIA od sciany i PRZEBICIA (+ odwrocenia SAR); skaner filtruje kazda czesc osobno ===")
TR["cz"] = np.where(TR.bot == "F", "F", np.where(TR.typ == "odbicie", "O", "P")); TRN = okres(TR, D0, D60); TST = okres(TR, D60, KON)
NAZ = {"O": "SPIDI odbicia", "P": "SPIDI przebicia+SAR", "F": "FOX"}
for z in "OPF": P(f"{NAZ[z]:20} nauka: {fmt(licz(TRN[TRN.cz == z]))}\n{'':20} test : {fmt(licz(TST[TST.cz == z]))}")
def tab3(tr, f, tau, thr):
    s = stan(tr, f, thr); p = po(tr, tau); b = tr.cz.values; u = tr.usd.values
    return {(bb, z): float(u[(b == bb) & (s == z) & p].sum()) for bb in "OPF" for z in (0, 1)}
def mas3(tr, f, tau, thr, mp):
    s = stan(tr, f, thr); p = po(tr, tau); b = tr.cz.values; okm = np.zeros(len(tr), bool)
    for (bb, z), on in mp.items():
        if on: okm |= (b == bb) & (s == z)
    return okm | ~p
def op3(mp): return "; ".join(f"{NAZ[bb]} stoi gdy {'TAK' if z else 'NIE'}" for (bb, z), on in mp.items() if not on) or "nic nie stoi (= oba zawsze)"
def nreg(f, tau, thr): return f + ("" if thr is None else f" > {thr:.2f}") + (f" @{tau}" if tau else "")
P("odbicia SPIDI w stanie NIE / TAK (nauka | test):")
for f, tau, isb in CECHY:
    pr = progi(f, isb, D0, D60); thr = None if isb else pr[1]; A = tab3(TRN, f, tau, thr); B = tab3(TST, f, tau, thr)
    P(f"  {nreg(f, tau, thr):24} NIE: {A[('O', 0)]:+6.0f} | {B[('O', 0)]:+6.0f}   TAK: {A[('O', 1)]:+6.0f} | {B[('O', 1)]:+6.0f}      przebicia+SAR NIE: {A[('P', 0)]:+6.0f} | {B[('P', 0)]:+6.0f}   TAK: {A[('P', 1)]:+6.0f} | {B[('P', 1)]:+6.0f}")
k3 = []
for f, tau, isb in CECHY:
    for thr in progi(f, isb, D0, D60):
        tb = tab3(TRN, f, tau, thr); mp = {k_: vv > 0 for k_, vv in tb.items()}
        if all(mp.values()): continue
        k3.append((f, tau, thr, mp, licz(TRN[mas3(TRN, f, tau, thr, mp)]), licz(TST[mas3(TST, f, tau, thr, mp)])))
k3.sort(key=lambda z: -z[4]["usd"]); lep3 = [z for z in k3 if z[5]["usd"] > bT["usd"]]
P(f"regul {len(k3)} | lepszy wynik na tescie niz 'oba razem': {len(lep3)} | z tego bez wiekszego obsuniecia: {sum(1 for z in lep3 if z[5]['dd'] <= bT['dd'])} | mediana roznicy na tescie {np.median([z[5]['usd'] - bT['usd'] for z in k3]):+.0f} $")
P("najlepsze wg okresu NAUKI:")
for f, tau, thr, mp, a_, b_ in k3[:10]:
    P(f"  {nreg(f, tau, thr)}: {op3(mp)}\n      nauka {a_['usd'] - bN['usd']:+d} do 'oba' (obs. {a_['dd']}) | TEST {b_['usd']:+d} $ ({b_['usd'] - bT['usd']:+d} do 'oba', {b_['R']:+.1f} R, obs. {b_['dd']} $)")
P("reguly, ktore na tescie wyszly lepiej niz 'oba razem' (uwaga: to wybor po fakcie):")
for f, tau, thr, mp, a_, b_ in sorted(lep3, key=lambda z: -z[5]["usd"])[:10]:
    P(f"  {nreg(f, tau, thr)}: {op3(mp)} | nauka {a_['usd'] - bN['usd']:+d} | test {b_['usd'] - bT['usd']:+d} do 'oba', obs. {b_['dd']} $")
def wf3(rodziny):
    kw = []; wzi = []
    for (n0, n1, t1) in okna:
        trn, tst = okres(TR, n0, n1), okres(TR, n1, t1); naj = None
        for f, tau, isb in rodziny:
            for thr in progi(f, isb, n0, n1):
                tb = tab3(trn, f, tau, thr); zn = -sum(vv for vv in tb.values() if vv <= 0)
                if naj is None or zn > naj[0]: naj = (zn, f, tau, thr, {k_: vv > 0 for k_, vv in tb.items()})
        m = mas3(tst, naj[1], naj[2], naj[3], naj[4]); kw.append((n1, float(tst.usd.sum()), float(tst.usd.values[m].sum()), naj)); wzi.append(tst[m])
    return kw, licz(pd.concat(wzi))
P("walk-forward (3 czesci), kazda cecha osobno:")
wf3_lepsze = 0
for cc in CECHY:
    kw, s_ = wf3([cc]); lep = sum(1 for z in kw if z[2] > z[1] + 1); gor = sum(1 for z in kw if z[2] < z[1] - 1); wf3_lepsze += s_["usd"] > bw["usd"]
    P(f"  {cc[0]:15} {s_['usd']:+7d} $ ({s_['usd'] - bw['usd']:+6d} do 'oba') | obs. {s_['dd']:5d} $ | kwartaly lepsze {lep}, gorsze {gor}, bez roznicy {len(kw) - lep - gor}")
kw, s_ = wf3(CECHY); lep = sum(1 for z in kw if z[2] > z[1] + 1); gor = sum(1 for z in kw if z[2] < z[1] - 1)
P(f"  cech lepszych od 'oba razem' w walk-forward: {wf3_lepsze} z {len(CECHY)}")
P(f"  >> AUTO (najlepsza cecha w kazdym oknie): {fmt(s_)}\n     roznica do 'oba razem' {s_['usd'] - bw['usd']:+d} $ | kwartaly lepsze {lep}, gorsze {gor}, bez roznicy {len(kw) - lep - gor}")
json.dump({"okres": [str(D0.date()), str(DK.date())], "podzial": str(D60.date()), "oba_nauka": bN, "oba_test": bT, "oba_wf": bw,
           "kandydaci": [dict(rodzaj=k_["rodzaj"], regula=opis_reg(k_), nauka=k_["n"], test=k_["t"], przelaczen=k_["prz"]) for k_ in kand],
           "wf": {f"{a_}|{b_}": vv for (a_, b_), vv in wyn_wf.items()}}, open(OUT + r"\skaner_wynik.json", "w"), indent=1, default=str)
P("\nKONIEC")
