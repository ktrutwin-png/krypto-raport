# Bezpiecznik konta (szef 24.12.2026: "tak") - JEDEN niezalezny straznik nad wszystkimi botami.
# TRYB OBSERWACJI: TYLKO CZYTA stan kont MT5. Nie wysyla zadnych zlecen, niczego nie zamyka, nie loguje sie na konta.
# Zapisuje do dziennik.log, co BY zrobil. Tryb aktywny (zamykanie) NIE jest tu napisany - dopiero po tygodniu obserwacji i OK szefa.
# Uruchomienie: zadanie Windows 'Hexa Bezpiecznik' co minute: pythonw bezpiecznik.py --obieg   |  reka: python bezpiecznik.py --raz
# SPIDI B gra z zalozenia BEZ SL (decyzja szefa 8.12) - alarm 'bez SL' na tym koncie jest oczekiwany.
import json, os, sys, time, subprocess, datetime as dt
import MetaTrader5 as mt5

KAT = os.path.dirname(os.path.abspath(__file__))
P = json.load(open(os.path.join(KAT, "progi.json"), encoding="utf-8"))
LOG = os.path.join(KAT, "dziennik.log"); STAN = os.path.join(KAT, "stan.json"); DZIEN = os.path.join(KAT, "dzien.json"); OST = os.path.join(KAT, "ost.json")
RAZ = "--raz" in sys.argv          # jeden obieg, wszystko na ekran
OBIEG = "--obieg" in sys.argv      # jeden cichy obieg (zadanie Windows co minute), zapis tylko przy zmianie
_ost = {}      # ostatni zapisany komunikat na konto (zeby nie powtarzac co obieg)
_off = {}      # przesuniecie czasu serwera brokera wzgledem UTC (sekundy) na terminal

def log(t):
    w = dt.datetime.now().strftime("%Y-%m-%d %H:%M:%S") + " " + t
    if RAZ: print(w, flush=True)
    with open(LOG, "a", encoding="utf-8") as f: f.write(w + "\n")

def dzialajace():
    """Sciezki uruchomionych terminali. Bezpiecznik NIGDY nie uruchamia terminala, ktory jest wylaczony."""
    try:
        o = subprocess.run(["powershell", "-NoProfile", "-Command",
            "Get-CimInstance Win32_Process -Filter \"Name='terminal64.exe'\" | ForEach-Object { $_.ExecutablePath }"],
            capture_output=True, text=True, timeout=30, creationflags=0x08000000).stdout
        return {x.strip().lower() for x in o.splitlines() if x.strip()}
    except Exception as e:
        log(f"blad listy terminali: {e}"); return None

def polnoc_nl_utc():
    try:
        from zoneinfo import ZoneInfo
        n = dt.datetime.now(ZoneInfo("Europe/Amsterdam"))
        return n.replace(hour=0, minute=0, second=0, microsecond=0).timestamp()
    except Exception:
        n = dt.datetime.utcnow() + dt.timedelta(hours=1)
        return (n.replace(hour=0, minute=0, second=0, microsecond=0) - dt.timedelta(hours=1)).replace(tzinfo=dt.timezone.utc).timestamp()

def konto(nazwa, sciezka):
    if not mt5.initialize(sciezka, timeout=15000):
        return {"nazwa": nazwa, "blad": f"brak polaczenia {mt5.last_error()}"}
    try:
        a = mt5.account_info()
        if a is None: return {"nazwa": nazwa, "blad": "brak danych konta"}
        poz = mt5.positions_get() or []
        teraz = time.time()
        # wynik dnia = kapital teraz - kapital z poczatku doby NL (zapisany przy pierwszym obiegu po polnocy).
        # Dzieki temu stara otwarta strata (np. SPIDI B bez SL) nie liczy sie co dzien od nowa.
        dzis = dt.datetime.fromtimestamp(polnoc_nl_utc() + 43200, dt.timezone.utc).strftime("%Y-%m-%d")
        try: dn = json.load(open(DZIEN, encoding="utf-8"))
        except Exception: dn = {}
        if dn.get("data") != dzis: dn = {"data": dzis, "start": {}}
        if str(a.login) not in dn["start"]:
            dn["start"][str(a.login)] = round(a.equity, 2); json.dump(dn, open(DZIEN, "w", encoding="utf-8"))
        start = dn["start"][str(a.login)]
        wynik = a.equity - start
        otw = sum(p.profit + p.swap for p in poz)
        off = P.get("czas_serwera_domyslnie_sek", 7200)
        bez_sl = [p.ticket for p in poz if not p.sl and teraz + off - p.time > P["bez_sl_po_sek"]]
        return {"nazwa": nazwa, "login": a.login, "saldo": round(a.balance, 2), "wynik_dnia": round(wynik, 2),
                "wynik_proc": round(100 * wynik / start, 2) if start > 0 else 0.0, "pozycje": len(poz),
                "lot_razem": round(sum(p.volume for p in poz), 2), "lot_max": round(max([p.volume for p in poz] or [0]), 2),
                "otwarte": round(otw, 2), "bez_sl": bez_sl, "poziom_depozytu": round(a.margin_level, 0) if a.margin else None}
    finally:
        mt5.shutdown()

def ocen(k):
    w = []
    if k["wynik_proc"] <= -P["dzienny_limit_straty_proc"]:
        w.append(f"ZAMKNALBYM WSZYSTKO i zablokowal handel do jutra: strata dnia {k['wynik_dnia']:+.2f} $ ({k['wynik_proc']:+.2f}%) > limit -{P['dzienny_limit_straty_proc']}%")
    if k["bez_sl"]:
        w.append(f"ALARM: pozycje BEZ stop-lossa dluzej niz {P['bez_sl_po_sek']} s: {k['bez_sl']}")
    if k["lot_max"] > P["lot_max_pozycji"]:
        w.append(f"UWAGA: pozycja {k['lot_max']} lota > {P['lot_max_pozycji']}")
    return w

def obieg():
    zywe = dzialajace(); wyn = []
    if OBIEG:
        try: _ost.update(json.load(open(OST, encoding="utf-8")))
        except Exception: pass
    for nazwa, sciezka in P["terminale"].items():
        if zywe is None or sciezka.lower() not in zywe:      # brak pewnosci, ze terminal dziala = nie dotykam (initialize by go uruchomil)
            wyn.append({"nazwa": nazwa, "blad": "terminal wylaczony lub nieznany stan - pomijam"}); k = wyn[-1]
        else:
            try: k = konto(nazwa, sciezka)
            except Exception as e: k = {"nazwa": nazwa, "blad": str(e)}
            wyn.append(k)
        t = "blad: " + k["blad"] if "blad" in k else (" | ".join(ocen(k)) or "ok")
        if RAZ or _ost.get(nazwa) != t:
            _ost[nazwa] = t
            s = "" if "blad" in k else f" [konto {k['login']}, saldo {k['saldo']}, dzien {k['wynik_dnia']:+.2f} $ ({k['wynik_proc']:+.2f}%), otwarte {k['otwarte']:+.2f} $, pozycji {k['pozycje']}, lot {k['lot_razem']}]"
            log(f"{nazwa}: {t}{s}")
    if OBIEG: json.dump(_ost, open(OST, "w", encoding="utf-8"), ensure_ascii=False)
    json.dump({"czas": dt.datetime.now().strftime("%Y-%m-%d %H:%M:%S"), "tryb": P["tryb"], "konta": wyn}, open(STAN, "w", encoding="utf-8"), ensure_ascii=False, indent=1)

if __name__ == "__main__":
    if P.get("tryb") != "obserwacja":
        log("STOP: ten program umie tylko tryb 'obserwacja'."); raise SystemExit(1)
    if not OBIEG: log("start bezpiecznika - TRYB OBSERWACJI (nic nie zamyka)")
    while True:
        try: obieg()
        except Exception as e: log(f"blad obiegu: {e}")
        if RAZ or OBIEG: break
        time.sleep(P["co_ile_sek"])
