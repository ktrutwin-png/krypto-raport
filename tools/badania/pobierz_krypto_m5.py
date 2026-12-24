# -*- coding: utf-8 -*-
# 24.12.2026 szef: badanie VAH/VAL/POC na krypto. Pobiera swiece M5 BTC/USD i ETH/USD z Bitstamp (publiczne API, prawdziwa para USD,
# pelna historia - Kraken w publicznym OHLC oddaje tylko 720 ostatnich swiec, wiec sluzy tu do kontroli zgodnosci cen).
# Uzycie: python pobierz_krypto_m5.py [katalog]   -> katalog/btcusd_m5.csv, ethusd_m5.csv (time UTC, open, high, low, close, volume)
import sys, os, time, json, csv, urllib.request, tempfile
KAT = sys.argv[1] if len(sys.argv) > 1 else os.environ.get("DANE_KRYPTO", os.path.join(tempfile.gettempdir(), "hexa_krypto_dane"))
os.makedirs(KAT, exist_ok=True)
START = 1640995200   # 2022-01-01 UTC
def pobierz(para):
    plik = os.path.join(KAT, f"{para}_m5.csv"); t = START; wiersze = {}; teraz = int(time.time()) // 300 * 300
    while t < teraz:
        url = f"https://www.bitstamp.net/api/v2/ohlc/{para}/?step=300&limit=1000&start={t}"
        for proba in range(6):
            try:
                d = json.load(urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "hexa-badanie"}), timeout=30))["data"]["ohlc"]; break
            except Exception as e:
                time.sleep(2 + 3 * proba); d = None
        if d is None: raise SystemExit(f"blad pobierania {para} od {t}")
        if not d: t += 300 * 1000; continue
        for k in d: wiersze[int(k["timestamp"])] = (k["open"], k["high"], k["low"], k["close"], k["volume"])
        ost = int(d[-1]["timestamp"]); t = max(ost + 300, t + 300)
        if len(wiersze) % 20000 < 1000: print(para, time.strftime("%Y-%m-%d", time.gmtime(ost)), len(wiersze), flush=True)
        time.sleep(0.12)
    with open(plik, "w", newline="") as f:
        w = csv.writer(f); w.writerow(["time", "open", "high", "low", "close", "volume"])
        for ts in sorted(wiersze):
            if ts < teraz: w.writerow([ts, *wiersze[ts]])
    print("zapisano", plik, len(wiersze), flush=True)
for p in (sys.argv[2].split(",") if len(sys.argv) > 2 else ("btcusd", "ethusd")): pobierz(p)
