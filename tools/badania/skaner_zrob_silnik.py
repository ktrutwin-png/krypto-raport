# -*- coding: utf-8 -*-
"""25.12.2026 - badanie skanera trend/zygzak. Robi KOPIE silnika SPIDI 2.0 (C:\\Hexa\\lab\\bt_spidiA_kompas.py) bez laczenia z MT5:
dane tylko z pliku XAUUSD_M15.pkl (terminale botow nietkniete), a eksport transakcji dostaje dodatkowo ryzyko w $ (do wyniku w R).
Oryginalny silnik zostaje bez zmian. Wynik: C:\\Hexa\\lab\\skaner\\skaner_silnik_spidi.py -> uruchom: python skaner_silnik_spidi.py M15 eksport
"""
import io
SRC = r"C:\Hexa\lab\bt_spidiA_kompas.py"; DST = r"C:\Hexa\lab\skaner\skaner_silnik_spidi.py"
s = io.open(SRC, encoding="utf-8-sig").read()
def zam(stare, nowe):
    global s
    assert s.count(stare) == 1, (s.count(stare), stare[:60])
    s = s.replace(stare, nowe)
a = s.index("mt5.initialize("); b = s.index("x = pd.concat([x, y[y.time"); e = s.index("\n", b)
s = s[:a] + 'x = x.drop_duplicates("time").sort_values("time").reset_index(drop=True)' + s[e:]
zam("import MetaTrader5 as mt5, numpy as np", "import numpy as np")
zam('yd = pd.DataFrame(rd)[["time", "close"]]; yd["time"] = pd.to_datetime(yd.time, unit="s")\n', "")
zam("dc = pd.concat([d1, yd, bd])", "dc = pd.concat([d1, bd])")
zam('res.append((p["t0"], pnl, kier, p["typ"], p["st"], p["rz"], T[s]))',
    'res.append((p["t0"], pnl, kier, p["typ"], p["st"], p["rz"], T[s], abs(p["e"] - p["sl0"]) * PT * p["q"] + p["cost"]))')
zam('int(z[6])) for z in rr_], open(rf"C:\\Hexa\\lab\\tr_spidi_{TF}.json", "w"))',
    'int(z[6]), float(z[7])) for z in rr_], open(rf"C:\\Hexa\\lab\\skaner\\tr_spidi_{TF}_pkl.json", "w"))')
io.open(DST, "w", encoding="utf-8").write(s)
print("zapisano", DST, len(s))
