"""TLO DNIA - karuzela 10:00 ma CODZIENNIE INNY obraz w tle, zawsze w kolorze dnia (szef 24.12.2026:
"wprowadz to na wszystkie dni, zeby codziennie byl inny obraz w tle, kolorystyka zachowana czyli roygbiv").
Wzor: karuzela z 24.12.2026.

    from tlo_dnia import wybierz, tlo_uri, cien
    BG = wybierz("2026-12-25", ["gold", "vault"])     # slowa z nazw plikow w tools/kino/bank, od najwazniejszego
    <div class="bgimg" style="background-image:url({tlo_uri(BG, P)})">          slajd 1 (ostre)
    <div class="bgimg" style="background-image:url({tlo_uri(BG, P, blur=True)})"> slajdy 2-3 (rozmyte)
    <div class="shade" style="background:{cien(P, blur)}">

wybierz(): ten sam dzien = ten sam obraz; obraz uzyty w ostatnich 60 dniach nie wraca. Zapis: reports/tla_karuzeli.json
(ZACOMMITUJ razem z karuzela). Nowy obraz z wizualizatora: zapisz go w tools/kino/bank i podaj plik="nazwa.jpg".
Kolor dnia: swiatlo neonowe (niebieskie-fioletowe) przechodzi w kolor dnia; zloto, zielen i czerwien zostaja prawdziwe.
Kontrola przed publikacja: python tools/raport/tlo_dnia.py --sprawdz RRRR-MM-DD
"""
import base64, colorsys, datetime, glob, io, json, os, random, sys
from PIL import Image, ImageEnhance, ImageFilter

REPO = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
BANK = os.path.join(REPO, "tools", "kino", "bank")
REJESTR = os.path.join(REPO, "reports", "tla_karuzeli.json")
PRZERWA = 60  # dni bez powtorki
# stare progi cenowe, liczby w obrazie, prawdziwe sztabki obcej mennicy, konkretne firmy - nie jako tlo
ZAKAZ = ("60k", "4000", "10x", "gold_bar_photo", "nvidia", "brazil")
# sceny, ktore mowia, ze cos sie STALO - tylko gdy agent sam poda to slowo w temacie (prawda na pierwszym miejscu)
ZDARZENIA = ("hack", "crash", "collapse", "drop", "plunge", "breakdown", "breaks", "rally", "spike", "rebound", "fire", "cascade",
             "outflow", "draining", "pouring", "underwater", "selloff", "selling", "redemption", "hijack", "shock", "cracks",
             "up_btc", "btc_down", "liquidation", "snap", "cpi", "jobs", "tariff", "fed_", "cracked", "convoy")
# sceny neutralne (nie mowia, ze cos rosnie albo spada) - gdy temat nic nie znajdzie
NEUTRALNE = ("btc_vs_gold", "gold_btc_scale", "gold_btc_support", "gold_vault_corridor", "gold_bars_01", "gold_bar_velvet",
             "gold_mountain", "gold_vs_crypto", "goldbars_macro", "trading_floor_gold", "city_watcher", "bull_bear_gold_bar",
             "btc_coin_rain", "btc_coin_wet", "bitcoin_coin", "btc_supply_ring", "btc_code_shield", "central_bank",
             "exchange_facade", "exchange_hall_holiday", "server_vault", "tokenization_cubes", "tokenized_deposit",
             "towers_chained", "thin_orderbook", "verdict_scale", "china_pagoda", "silver_bars", "crystal_ball",
             "etf_vault_still_full", "dormant_vault", "miami_sunrise")


def _rejestr():
    if os.path.exists(REJESTR):
        with open(REJESTR, encoding="utf-8") as f:
            return json.load(f)
    return {}


def wybierz(data, temat=(), plik=None):
    """Zwraca sciezke obrazu dla dnia i zapisuje wybor. data = 'RRRR-MM-DD'."""
    r = _rejestr()
    d0 = datetime.date.fromisoformat(data)
    zajete = {v for k, v in r.items() if k != data and abs((d0 - datetime.date.fromisoformat(k)).days) < PRZERWA}
    if plik:
        plik = os.path.basename(plik)
        if plik in zajete:
            raise SystemExit(f"TLO: {plik} bylo w ostatnich {PRZERWA} dniach - wybierz inne")
        if not os.path.exists(os.path.join(BANK, plik)):
            raise SystemExit(f"TLO: brak {plik} w tools/kino/bank")
    elif data in r and os.path.exists(os.path.join(BANK, r[data])):
        return os.path.join(BANK, r[data])
    else:
        wolne = [os.path.basename(f) for f in sorted(glob.glob(os.path.join(BANK, "*.jpg")))]
        wolne = [f for f in wolne if f not in zajete and not any(z in f for z in ZAKAZ)]
        slowa = " ".join(temat).lower()
        wolne = [f for f in wolne if all(z.strip("_") in slowa for z in ZDARZENIA if z in f)]
        if not wolne:
            raise SystemExit("TLO: bank pusty - wygeneruj nowe sceny wizualizatorem")
        pkt = {f: sum(len(temat) - i for i, t in enumerate(temat) if t.lower() in f) for f in wolne}
        naj = max(pkt.values())
        pula = [f for f in wolne if pkt[f] == naj] if naj else ([f for f in wolne if f.startswith(NEUTRALNE)] or wolne)
        plik = random.Random(data).choice(pula)
    r[data] = plik
    with open(REJESTR, "w", encoding="utf-8") as f:
        json.dump(dict(sorted(r.items())), f, ensure_ascii=False, indent=1)
    return os.path.join(BANK, plik)


def koloruj(im, P):
    """Neonowe swiatlo sceny -> kolor dnia; zloto/zielen/czerwien bez zmian."""
    rgb = tuple(int(P["A"][i:i + 2], 16) / 255 for i in (1, 3, 5))
    cel = round(colorsys.rgb_to_hsv(*rgb)[0] * 255)
    h, s, v = im.convert("HSV").split()
    nowy = Image.merge("HSV", (h.point(lambda _: cel), s, v)).convert("RGB")
    def waga(x):  # odcien 0-255: cyjan ~120 ... magenta ~225, miekkie brzegi
        return int(255 * max(0, min(1, (x - 108) / 14, (238 - x) / 14)))
    maska = h.point(waga).filter(ImageFilter.GaussianBlur(1.5))
    return Image.composite(nowy, im, maska)


def tlo_uri(plik, P, blur=False):
    im = Image.open(plik).convert("RGB")
    w, h = im.size
    nh = min(h, int(w * 1350 / 1080))
    top = min(h - nh, max(0, (h - nh) // 2 + 120 * w // 1080))
    im = koloruj(im.crop((0, top, w, top + nh)).resize((1080, 1350), Image.LANCZOS), P)
    if blur:
        im = ImageEnhance.Brightness(im.filter(ImageFilter.GaussianBlur(22))).enhance(0.55)
    b = io.BytesIO()
    im.save(b, "JPEG", quality=92)
    return "data:image/jpeg;base64," + base64.b64encode(b.getvalue()).decode()


def cien(P, blur=False):
    if blur:
        return f'linear-gradient(180deg,{P["bg3"]}cc,{P["bg2"]}99 50%,{P["bg3"]}dd)'
    return f'linear-gradient(180deg,{P["bg3"]}f2 0%,{P["bg3"]}b0 26%,{P["bg2"]}55 48%,{P["bg3"]}cc 80%,{P["bg3"]}f5 100%)'


def sprawdz(data):
    r = _rejestr()
    b = os.path.join(REPO, "reports", f"{data}-karuzela", "build.py")
    bledy = []
    if data not in r:
        bledy.append("brak wpisu tla w reports/tla_karuzeli.json")
    if not os.path.exists(b):
        bledy.append("brak build.py")
    elif "tlo_uri" not in open(b, encoding="utf-8").read():
        bledy.append("build.py nie uzywa tlo_dnia (gladkie tlo?)")
    print("TLO OK: " + r[data] if not bledy else "TLO BLAD: " + "; ".join(bledy))
    return not bledy


if __name__ == "__main__":
    if len(sys.argv) == 3 and sys.argv[1] == "--sprawdz":
        sys.exit(0 if sprawdz(sys.argv[2]) else 1)
    print(__doc__)
