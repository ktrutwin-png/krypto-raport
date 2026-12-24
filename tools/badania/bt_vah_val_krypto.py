# -*- coding: utf-8 -*-
# 24.12.2026 szef (odlozone 10.12): zasada ze zlota - sciany poprzedniego dnia VAH / VAL / POC - sprawdzona na krypto (BTC/USD, ETH/USD).
# TO TYLKO BADANIE. Niczego nie wdraza, nie dotyka botow.
# Dane: swiece M5 z Bitstamp (pobierz_krypto_m5.py), sygnaly na zamknietych swiecach M15, SL/TP rozliczane na M5.
# Profil: jak C:\Hexa\quant\vp_dzis.py i bt_tydzien_poc.py - wolumen swiecy rozlozony rowno na jej zakres, POC = najgrubszy koszyk,
#         obszar wartosci 70% rozszerzany od POC w strone wiekszego sasiada. Koszyk = 0,02% ceny (zloto: 0,5 $ przy ~4000 $ = 0,0125%).
# "Dzien" w dwoch wersjach: doba UTC oraz doba od 23:00 czasu NL (Europe/Amsterdam, z czasem letnim).
# Reguly (te same co na zlocie, SPIDI 2.0 - bez dopasowywania pod wynik, mala siatka do testu poza proba):
#   ODBICIE   - zamknieta M15 dotknela sciany i zamknela sie z powrotem w zakresie; SL za knotem + k x ATR15; cel POC albo druga sciana;
#               sciana przebita zamknieciem M15 przestaje dzialac do konca dnia.
#   PRZEBICIE - jedna zamknieta M15 za sciana -> wejscie w kierunku przebicia; SL k x ATR15 za sciana; cel n x ATR15; 1 proba na sciane dziennie.
#   LACZONY   - jak SPIDI 2.0: odbicia + przebicie + odwrocenie po SL odbicia (SAR), max 2 pozycje, SL na wejscie w polowie drogi do celu.
# Wspolne: brak nowych wejsc w ostatnich 2 h doby, pozycje zamykane na koniec doby (nowa mapa), zakres VAH-VAL >= ATR15.
# Koszty Kraken Pro (najnizszy prog, jak kraken_pro/paper_margin.py): rynkowe 0,40%, limit (TP) 0,25%, short = margin: otwarcie 0,02% + 0,02%/4 h,
#   spread: BTC 0,01%, ETH 0,02% (polowa na kazde zlecenie rynkowe). Stawka stala 1000 $ na transakcje. R = wynik / ryzyko poczatkowe.
import sys, os, json, tempfile, urllib.request, numpy as np, pandas as pd
KAT = sys.argv[1] if len(sys.argv) > 1 else os.environ.get("DANE_KRYPTO", os.path.join(tempfile.gettempdir(), "hexa_krypto_dane"))
WYJ = sys.argv[2] if len(sys.argv) > 2 else os.path.join(KAT, "bt_vah_val_krypto.json")
STAWKA = 1000.0
TAKER, MAKER, M_OPEN, M_ROLL = 0.0040, 0.0025, 0.0002, 0.0002
SPREAD = {"btcusd": 0.0001, "ethusd": 0.0002}
KOSZTY = {"kraken": (TAKER, MAKER, True), "tanio": (0.0005, 0.0002, False), "zero": (0.0, 0.0, False)}   # tanio = poziom kontraktow futures


def wczytaj(para):
    x = pd.read_csv(os.path.join(KAT, f"{para}_m5.csv")).dropna()
    x = x[(x.high >= x.low) & (x.close > 0)].drop_duplicates("time").sort_values("time").reset_index(drop=True)
    return x


def dni(t, tryb):
    """numer doby i sekunda od poczatku doby dla kazdej swiecy"""
    if tryb == "UTC": return t // 86400, t % 86400
    lok = pd.to_datetime(t, unit="s", utc=True).tz_convert("Europe/Amsterdam").tz_localize(None) + pd.Timedelta(hours=1)   # 23:00 NL -> 00:00
    d = (lok.normalize().values.astype("datetime64[s]").astype("int64")) // 86400
    return d, (lok.hour * 3600 + lok.minute * 60).values.astype("int64")


def profil(L, H, V, binw):
    b0 = np.floor(L / binw).astype(np.int64); b1 = np.floor(H / binw).astype(np.int64); lo = b0.min(); hist = np.zeros(b1.max() - lo + 1)
    V = np.where(V > 0, V, 0.0)
    if V.sum() <= 0: return None
    for a, b, vv in zip(b0 - lo, b1 - lo, V): hist[a:b + 1] += vv / (b - a + 1)
    p = int(hist.argmax()); A, B = p, p; tot = hist.sum(); s = hist[p]
    while s < 0.7 * tot:
        up = hist[B + 1] if B + 1 < len(hist) else -1; dn = hist[A - 1] if A - 1 >= 0 else -1
        if up >= dn: B += 1; s += up
        else: A -= 1; s += dn
    return (lo + B + 1) * binw, (lo + A) * binw, (lo + p + 0.5) * binw   # VAH, VAL, POC


class Rynek:
    def __init__(self, para, tryb):
        x = wczytaj(para); self.para = para; self.tryb = tryb
        self.t = x.time.values.astype("int64"); self.o = x.open.values; self.h = x.high.values; self.l = x.low.values; self.c = x.close.values
        v = x.volume.values.astype(float); N = len(x); self.N = N
        self.day, self.sod = dni(self.t, tryb)
        ud, st = np.unique(self.day, return_index=True); en = np.append(st[1:], N)
        self.mapa = {}
        for i in range(1, len(ud)):
            a, e = st[i - 1], en[i - 1]
            if e - a < 200 or ud[i] - ud[i - 1] != 1: continue           # wczoraj musi byc pelna doba (min 200 z 288 swiec M5)
            P = profil(self.l[a:e], self.h[a:e], v[a:e], float(np.median(self.c[a:e])) * 0.0002)
            if P: self.mapa[int(ud[i])] = P
        self.ud, self.st, self.en = ud, st, en
        # swiece M15 + ATR(14) z zamknietych swiec
        b = self.t // 900; u, s0 = np.unique(b, return_index=True); e0 = np.append(s0[1:], N) - 1
        H15 = np.maximum.reduceat(self.h, s0); L15 = np.minimum.reduceat(self.l, s0); C15 = self.c[e0]
        tr = np.concatenate([[np.nan], np.maximum(H15[1:] - L15[1:], np.maximum(abs(H15[1:] - C15[:-1]), abs(L15[1:] - C15[:-1])))])
        A15 = pd.Series(tr).rolling(14).mean().values
        j = np.searchsorted(u, b)
        zamyka = ((self.t + 300) % 900 == 0) & (e0[j] == np.arange(N))
        self.Z = zamyka.tolist(); self.H15 = H15[j].tolist(); self.L15 = L15[j].tolist(); self.A15 = A15[j].tolist()
        self.T = self.t.tolist(); self.O = self.o.tolist(); self.Hh = self.h.tolist(); self.Ll = self.l.tolist(); self.Cc = self.c.tolist()
        self.D = self.day.tolist(); self.S = self.sod.tolist()

    # ---------- 1. statystyka ----------
    def statystyka(self):
        n = poc = wsrodku = gora = dol = oba = otw_in = otw_in_poc = otw_out = otw_out_poc = otw_out_wrot = 0; cz_in = []
        for i in range(1, len(self.ud)):
            P = self.mapa.get(int(self.ud[i]))
            if not P or self.en[i] - self.st[i] < 200: continue
            vah, val, pc = P; a, e = self.st[i], self.en[i]; hi = self.h[a:e].max(); lo = self.l[a:e].min(); op = self.o[a]
            m = self.Z[a:e]; cc = self.c[a:e][np.array(m)]                                   # zamkniecia M15
            n += 1; dot = lo <= pc <= hi; poc += dot
            g = bool((cc > vah).any()); d = bool((cc < val).any())
            wsrodku += (not g and not d); gora += (g and not d); dol += (d and not g); oba += (g and d)
            cz_in.append(float(((cc <= vah) & (cc >= val)).mean()))
            if val <= op <= vah: otw_in += 1; otw_in_poc += dot
            else:
                otw_out += 1; otw_out_poc += dot; otw_out_wrot += bool(((cc <= vah) & (cc >= val)).any())
        pr = lambda a, b: round(100.0 * a / b, 1) if b else None
        return dict(dni=n, dotyka_POC=pr(poc, n), caly_dzien_w_zakresie=pr(wsrodku, n), wyjscie_tylko_gora=pr(gora, n), wyjscie_tylko_dol=pr(dol, n),
                    wyjscie_w_obie_strony=pr(oba, n), sredni_czas_w_zakresie=round(100 * float(np.mean(cz_in)), 1),
                    otwarcie_w_zakresie=pr(otw_in, n), POC_gdy_otwarcie_w_zakresie=pr(otw_in_poc, otw_in),
                    POC_gdy_otwarcie_poza=pr(otw_out_poc, otw_out), powrot_do_zakresu_gdy_otwarcie_poza=pr(otw_out_wrot, otw_out))

    # ---------- silnik ----------
    def graj(self, odb=False, prz=False, sar=False, be=False, tp_odb="poc", k_odb=1.0, tp_prz=3.0, k_prz=0.5, maxpoz=1):
        T, O, Hh, Ll, Cc, D, S, Z, H15, L15, A15 = self.T, self.O, self.Hh, self.Ll, self.Cc, self.D, self.S, self.Z, self.H15, self.L15, self.A15
        res = []; poz = []; dz = None; zly = [False, False]; proba = [False, False]; P = None

        def zamknij(p, cena, jak, s): res.append((p["t0"], T[s], p["k"], p["typ"], p["e"], cena, p["r"], jak))

        for s in range(1, self.N):
            if D[s] != dz:
                for p in poz: zamknij(p, O[s], "KONIEC", s)
                poz = []; dz = D[s]; zly = [False, False]; proba = [False, False]; P = self.mapa.get(dz)
            if poz:
                nowe = []
                for p in poz:
                    k = p["k"]; adv = Ll[s] if k == 1 else Hh[s]; fav = Hh[s] if k == 1 else Ll[s]
                    if k * (adv - p["sl"]) <= 0:
                        wy = p["sl"] if k * (O[s] - p["sl"]) > 0 else O[s]
                        zamknij(p, wy, "SL", s)
                        if sar and p["typ"] == "odbicie" and k * (wy - p["e"]) < 0 and S[s] < 79200:
                            A = p["A"]; kk = -k; sc = p["sciana"]
                            nowe.append(dict(k=kk, e=wy, sl=sc - kk * 0.5 * A, tp=wy + kk * 3 * A, r=abs(wy - (sc - kk * 0.5 * A)), A=A, typ="SAR", t0=T[s], sciana=sc, be=False))
                            zly[0 if kk == 1 else 1] = True
                        continue
                    if k * (fav - p["tp"]) >= 0: zamknij(p, p["tp"], "TP", s); continue
                    if be and not p["be"] and k * (fav - p["e"]) >= abs(p["tp"] - p["e"]) / 2: p["sl"] = p["e"]; p["be"] = True
                    nowe.append(p)
                poz = nowe
            if not Z[s] or P is None: continue
            A = A15[s]
            if A != A: continue
            vah, val, pc = P; hh, ll, cc = H15[s], L15[s], Cc[s]; syg = []
            if cc > vah and not zly[0]:
                zly[0] = True
                if prz and not proba[0]: proba[0] = True; syg.append((1, cc + tp_prz * A, vah - k_prz * A, "przebicie", vah))
            if cc < val and not zly[1]:
                zly[1] = True
                if prz and not proba[1]: proba[1] = True; syg.append((-1, cc - tp_prz * A, val + k_prz * A, "przebicie", val))
            if odb and not syg and val < cc < vah:
                if not zly[0] and hh >= vah: syg.append((-1, pc if tp_odb == "poc" else val, max(hh, vah) + k_odb * A, "odbicie", vah))
                elif not zly[1] and ll <= val: syg.append((1, pc if tp_odb == "poc" else vah, min(ll, val) - k_odb * A, "odbicie", val))
            if vah - val < A or S[s] >= 79200: continue
            for k, tp, sl, typ, sc in syg:
                if len(poz) >= maxpoz: break
                if k * (tp - cc) < 0.3 * A or k * (cc - sl) <= 0: continue
                poz.append(dict(k=k, e=cc, sl=sl, tp=tp, r=abs(cc - sl), A=A, typ=typ, t0=T[s], sciana=sc, be=False))
        return res


def wycen(res, para, koszt):
    """transakcje -> ramka z wynikiem w $ (stawka stala) i w R, po kosztach"""
    tk, mk, margin = KOSZTY[koszt]; sp = SPREAD[para] / 2 if koszt != "zero" else 0.0; w = []
    for t0, t1, k, typ, e, wy, r, jak in res:
        brutto = k * (wy - e) / e
        ko = tk + sp + ((mk) if jak == "TP" else (tk + sp))
        if margin and k == -1: ko += M_OPEN + M_ROLL * ((t1 - t0) // 14400)
        net = brutto - ko
        w.append((t0, t1, k, typ, jak, net * STAWKA, net / (r / e)))
    return pd.DataFrame(w, columns=["t0", "t1", "k", "typ", "jak", "usd", "R"])


def opis(w):
    if len(w) == 0: return dict(n=0)
    w = w.sort_values("t1"); eu = w.usd.cumsum().values; er = w.R.cumsum().values
    dd = lambda e: float((np.maximum.accumulate(np.maximum(e, 0)) - e).max())
    rok = pd.to_datetime(w.t0, unit="s").dt.year
    return dict(n=int(len(w)), usd=round(float(w.usd.sum())), R=round(float(w.R.sum()), 1), traf=round(100 * float((w.usd > 0).mean()), 1),
                obsuw_usd=round(dd(eu)), obsuw_R=round(dd(er), 1),
                lata={int(y): [round(float(g.usd.sum())), round(float(g.R.sum()), 1), int(len(g))] for y, g in w.groupby(rok)},
                long=[round(float(w[w.k == 1].usd.sum())), round(float(w[w.k == 1].R.sum()), 1), int((w.k == 1).sum())],
                short=[round(float(w[w.k == -1].usd.sum())), round(float(w[w.k == -1].R.sum()), 1), int((w.k == -1).sum())],
                typy={ty: [round(float(g.usd.sum())), int(len(g))] for ty, g in w.groupby("typ")})


SIATKA = {
    "odbicie": [dict(odb=True, tp_odb=tp, k_odb=k) for tp in ("poc", "sciana") for k in (0.5, 1.0, 1.5)],
    "przebicie": [dict(prz=True, tp_prz=tp, k_prz=k) for tp in (2.0, 3.0, 4.0) for k in (0.5, 1.0)],
    "laczony": [dict(odb=True, prz=True, sar=True, be=True, tp_odb="sciana", k_odb=1.0, tp_prz=3.0, k_prz=0.5, maxpoz=2),       # SPIDI 2.0 1:1
                dict(odb=True, prz=True, sar=True, be=False, tp_odb="sciana", k_odb=1.0, tp_prz=3.0, k_prz=0.5, maxpoz=2),
                dict(odb=True, prz=True, sar=True, be=True, tp_odb="poc", k_odb=1.0, tp_prz=3.0, k_prz=0.5, maxpoz=2)],
}
STANDARD = {"odbicie": 4, "przebicie": 2, "laczony": 0}    # ustawienia "jak na zlocie": odbicie SL 1 ATR cel druga sciana; przebicie SL 0,5 ATR cel 3 ATR


def nazwa(u):
    cz = []
    if u.get("odb"): cz.append(f"odbicie cel {'POC' if u['tp_odb'] == 'poc' else 'druga sciana'}, SL {u['k_odb']} ATR za knotem")
    if u.get("prz"): cz.append(f"przebicie cel {u['tp_prz']} ATR, SL {u['k_prz']} ATR za sciana")
    if u.get("sar"): cz.append("odwrocenie po SL" + (", SL na wejscie w polowie" if u.get("be") else ", bez przesuwania SL"))
    return "; ".join(cz)


def badaj(para, tryb):
    r = Rynek(para, tryb); t0, t1 = r.T[0], r.T[-1]; gran = t0 + int(0.6 * (t1 - t0))
    out = dict(okres=[str(pd.Timestamp(t0, unit="s"))[:10], str(pd.Timestamp(t1, unit="s"))[:10]], swiec_m5=r.N, dni_z_mapa=len(r.mapa),
               granica_proby=str(pd.Timestamp(gran, unit="s"))[:10], statystyka=r.statystyka(), warianty={})
    for war, siatka in SIATKA.items():
        surowe = [r.graj(**u) for u in siatka]; W = {}
        for koszt in KOSZTY:
            ramki = [wycen(x, para, koszt) for x in surowe]
            wiersze = [dict(ustawienia=nazwa(u), calosc=opis(f), proba=opis(f[f.t0 < gran]), poza=opis(f[f.t0 >= gran])) for u, f in zip(siatka, ramki)]
            # test poza proba: wybor najlepszego ustawienia (suma R) na pierwszych 60%, sprawdzenie na ostatnich 40%
            kand = [(w_["proba"].get("R", -1e9), i) for i, w_ in enumerate(wiersze) if w_["proba"].get("n", 0) >= 30]
            naj = max(kand)[1] if kand else None
            # walk-forward Labu: nauka 365 dni -> test 91 dni, przesuniecie 91 dni
            kw = []; a = t0
            while a + (365 + 91) * 86400 <= t1 + 86400:
                b = a + 365 * 86400; c = b + 91 * 86400
                sc = [(float(f[(f.t0 >= a) & (f.t0 < b)].R.sum()), i) for i, f in enumerate(ramki)]; i = max(sc)[1]; g = ramki[i][(ramki[i].t0 >= b) & (ramki[i].t0 < c)]
                st = ramki[STANDARD[war]]; gs = st[(st.t0 >= b) & (st.t0 < c)]
                kw.append([str(pd.Timestamp(b, unit="s"))[:10], i, round(float(g.usd.sum())), round(float(g.R.sum()), 1), round(float(gs.usd.sum()))]); a += 91 * 86400
            W[koszt] = dict(wiersze=wiersze, wybrane_na_probie=naj, standard=STANDARD[war],
                            wf=dict(kwartaly=kw, suma_usd=sum(k[2] for k in kw), suma_R=round(sum(k[3] for k in kw), 1), na_plusie=sum(k[2] > 0 for k in kw), ile=len(kw),
                                    standard_usd=sum(k[4] for k in kw), standard_na_plusie=sum(k[4] > 0 for k in kw)))
        out["warianty"][war] = W
        s_ = W["kraken"]["wiersze"][STANDARD[war]]["calosc"]; z_ = W["zero"]["wiersze"][STANDARD[war]]["calosc"]
        print(f"{para} {tryb} {war}: standard po kosztach Krakena {s_.get('usd')} $ / {s_.get('R')} R z {s_.get('n')} transakcji | bez kosztow {z_.get('usd')} $ / {z_.get('R')} R", flush=True)
    return out


def kontrola_kraken(para):
    """zgodnosc Bitstamp z Krakenem na ostatnich 720 swiecach M15 (Kraken publicznie nie daje wiecej)"""
    try:
        kp = {"btcusd": "XBTUSD", "ethusd": "ETHUSD"}[para]
        d = json.load(urllib.request.urlopen(urllib.request.Request(f"https://api.kraken.com/0/public/OHLC?pair={kp}&interval=15", headers={"User-Agent": "hexa-badanie"}), timeout=30))["result"]
        k = pd.DataFrame([(int(z[0]), float(z[4])) for z in list(d.values())[0]], columns=["time", "kr"]).set_index("time")
        x = wczytaj(para); x["b"] = x.time // 900 * 900; b = x.groupby("b").close.last()
        m = k.join(b.rename("bs"), how="inner").dropna()
        return dict(swiec=int(len(m)), srednia_roznica_proc=round(float((abs(m.kr - m.bs) / m.bs).mean() * 100), 4), max_roznica_proc=round(float((abs(m.kr - m.bs) / m.bs).max() * 100), 3),
                    korelacja_zmian=round(float(np.corrcoef(m.kr.diff().dropna(), m.bs.diff().dropna())[0, 1]), 4))
    except Exception as e:
        return dict(blad=str(e)[:120])


if __name__ == "__main__":
    WYN = {"kontrola_kraken": {p: kontrola_kraken(p) for p in ("btcusd", "ethusd")}, "wyniki": {}}
    print("kontrola Kraken:", WYN["kontrola_kraken"], flush=True)
    for para in ("btcusd", "ethusd"):
        for tryb in ("UTC", "NL23"):
            WYN["wyniki"][f"{para}_{tryb}"] = badaj(para, tryb)
            print(para, tryb, WYN["wyniki"][f"{para}_{tryb}"]["statystyka"], flush=True)
    json.dump(WYN, open(WYJ, "w"), indent=1)
    print("zapisano", WYJ)
