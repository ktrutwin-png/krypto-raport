# -*- coding: utf-8 -*-
# Sklada reports/badanie_vah_val_krypto.md z wyniku bt_vah_val_krypto.py.  Uzycie: python raport_vah_val_krypto.py wynik.json raport.md
import sys, json
J = json.load(open(sys.argv[1])); W = J["wyniki"]; K = list(W); o0 = W[K[0]]
NAZ = {"btcusd_UTC": "BTC, doba UTC", "btcusd_NL23": "BTC, doba od 23:00 NL", "ethusd_UTC": "ETH, doba UTC", "ethusd_NL23": "ETH, doba od 23:00 NL"}
WAR = {"odbicie": "2. Odbicie od ściany po potwierdzeniu", "przebicie": "3. Przebicie ściany", "laczony": "4. Wariant łączony jak SPIDI 2.0"}
STD = {"odbicie": "SL 1 ATR15 za knotem, cel: druga ściana", "przebicie": "SL 0,5 ATR15 za ścianą, cel 3 ATR15", "laczony": "odbicia (cel druga ściana) + przebicie + odwrócenie po SL, SL na wejście w połowie drogi, max 2 pozycje"}
d = lambda x: f"{x:+,.0f} $".replace(",", " ")
L = []; a = L.append
a("# Badanie: ściany poprzedniego dnia (VAH / VAL / POC) na krypto – BTC i ETH\n")
a("Zlecenie szefa z 10.12.2026 (zrobione 24.12.2026). **To tylko badanie – nic nie zostało wdrożone, żaden bot nie powstał, nic działającego nie ruszone.**\n")
a("@@WERDYKT@@\n")
a("## Dane i założenia\n")
a(f"- Świece **M5**, {o0['okres'][0]} → {o0['okres'][1]} (prawie 5 lat, {o0['swiec_m5']} świec na rynek, bez luk), źródło: Bitstamp BTC/USD i ETH/USD (publiczne API). Kraken w publicznym API oddaje tylko 720 ostatnich świec, więc posłużył do kontroli: na 720 świecach M15 średnia różnica cen {J['kontrola_kraken']['btcusd']['srednia_roznica_proc']}% (BTC) i {J['kontrola_kraken']['ethusd']['srednia_roznica_proc']}% (ETH) – to ten sam rynek.")
a("- Profil liczony jak na złocie (vp_dzis.py): wolumen świecy rozłożony równo na jej zakres, POC = najgrubszy koszyk, obszar wartości 70%. Koszyk 0,02% ceny.")
a("- „Dzień” w dwóch wersjach: doba UTC oraz doba od 23:00 czasu NL. Sygnały na zamkniętych świecach M15, SL i TP rozliczane na M5 (gdy w jednej świecy M5 oba – liczę SL).")
a("- Wspólne zasady: bez nowych wejść w ostatnich 2 h doby, pozycje zamykane na koniec doby (nowa mapa), zakres VAH–VAL co najmniej 1 ATR15.")
a("- **Koszty Kraken Pro (najniższy próg): zlecenie rynkowe 0,40%, TP limitem 0,25%, short na margin: 0,02% otwarcie + 0,02% za każde 4 h, spread BTC 0,01% / ETH 0,02%.** Razem ok. 0,7–0,8% na jedną transakcję w obie strony.")
a("- Stawka stała **1000 $ na transakcję**. R = wynik podzielony przez ryzyko początkowe (odległość wejście–SL). Dla porównania liczę też wynik bez kosztów i przy kosztach „jak na kontraktach” (0,05% rynkowe / 0,02% limit).")
a(f"- Test poza próbą: ustawienia wybrane na pierwszych 60% danych (do {o0['granica_proby']}), sprawdzone na ostatnich 40%. Dodatkowo walk-forward Labu: nauka 365 dni → test na kolejnych 91 dniach, 15 nieznanych kwartałów.\n")
a("## 1. Statystyka – jak cena zachowuje się wobec wczorajszej mapy\n")
a("| | " + " | ".join(NAZ[k] for k in K) + " |"); a("|---|" + "---:|" * len(K))
for kl, op in (("dni", "Dni w badaniu"), ("dotyka_POC", "Cena wraca do wczorajszego POC"), ("POC_gdy_otwarcie_w_zakresie", "– gdy dzień otwiera się w zakresie VAL–VAH"), ("POC_gdy_otwarcie_poza", "– gdy dzień otwiera się poza zakresem"),
               ("otwarcie_w_zakresie", "Dzień otwiera się w zakresie VAL–VAH"), ("caly_dzien_w_zakresie", "Cały dzień zostaje w zakresie (żadna M15 nie zamyka się poza)"),
               ("wyjscie_tylko_gora", "Wyjście tylko górą (zamknięcie M15 nad VAH)"), ("wyjscie_tylko_dol", "Wyjście tylko dołem (zamknięcie M15 pod VAL)"), ("wyjscie_w_obie_strony", "Wyjście w obie strony tego samego dnia"),
               ("sredni_czas_w_zakresie", "Średnio czasu dnia spędzonego w zakresie"), ("powrot_do_zakresu_gdy_otwarcie_poza", "Powrót do zakresu, gdy otwarcie było poza")):
    a(f"| {op} | " + " | ".join((f"{W[k]['statystyka'][kl]}" + ("" if kl == "dni" else "%")) for k in K) + " |")
a("\nProstymi słowami: do wczorajszego POC cena wraca w ok. 7 dniach na 10 (ponad 8 na 10, gdy dzień zaczyna się w zakresie). Ale **zakres VAL–VAH trzyma cały dzień tylko w 4–5 dniach na 100** – w ok. 95% dni cena z niego wychodzi, a w prawie 3 dniach na 10 wychodzi w obie strony. Sam zakres nie jest więc „klatką” na cały dzień.\n")
for war in WAR:
    a(f"## {WAR[war]}\n"); a(f"Ustawienia jak na złocie: {STD[war]}.\n")
    a("| Rynek / doba | Transakcji | Wynik po kosztach Krakena | w R | Trafność | Największe obsunięcie | Long | Short | Bez kosztów | Koszty jak kontrakty |"); a("|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|")
    for k in K:
        V = W[k]["warianty"][war]; i = V["kraken"]["standard"]; c = V["kraken"]["wiersze"][i]["calosc"]; z = V["zero"]["wiersze"][i]["calosc"]; t = V["tanio"]["wiersze"][i]["calosc"]
        a(f"| {NAZ[k]} | {c['n']} | **{d(c['usd'])}** | {c['R']:+.0f} R | {c['traf']}% | {d(-c['obsuw_usd'])} ({c['obsuw_R']:.0f} R) | {d(c['long'][0])} ({c['long'][2]}) | {d(c['short'][0])} ({c['short'][2]}) | {d(z['usd'])} ({z['R']:+.0f} R, trafność {z['traf']}%) | {d(t['usd'])} |")
    a("\nRok po roku (po kosztach Krakena; w nawiasie bez kosztów):\n")
    lata = sorted(W[K[0]]["warianty"][war]["kraken"]["wiersze"][0]["calosc"]["lata"])
    a("| Rynek / doba | " + " | ".join(lata) + " |"); a("|---|" + "---:|" * len(lata))
    for k in K:
        V = W[k]["warianty"][war]; i = V["kraken"]["standard"]; c = V["kraken"]["wiersze"][i]["calosc"]["lata"]; z = V["zero"]["wiersze"][i]["calosc"]["lata"]
        a(f"| {NAZ[k]} | " + " | ".join(f"{d(c[y][0])} / {c[y][1]:+.0f} R ({d(z[y][0])})" for y in lata) + " |")
    if war == "laczony":
        a("\nZ czego składa się wynik bez kosztów (odbicia / przebicia / odwrócenia po SL):\n")
        for k in K:
            ty = W[k]["warianty"][war]["zero"]["wiersze"][0]["calosc"]["typy"]
            a(f"- {NAZ[k]}: odbicia {d(ty['odbicie'][0])} ({ty['odbicie'][1]} szt.), przebicia {d(ty['przebicie'][0])} ({ty['przebicie'][1]}), odwrócenia {d(ty['SAR'][0])} ({ty['SAR'][1]})")
    a("\n**Test poza próbą** (wybór najlepszego ustawienia z małej siatki na pierwszych 60%, wynik na ostatnich 40%):\n")
    a("| Rynek / doba | Wybrane na próbie | Próba (60%) | **Poza próbą (40%)** | Poza próbą bez kosztów* | Walk-forward: kwartały na plusie | Walk-forward: suma |"); a("|---|---|---:|---:|---:|---:|---:|")
    for k in K:
        V = W[k]["warianty"][war]; i = V["kraken"]["wybrane_na_probie"]; r = V["kraken"]["wiersze"][i]; iz = V["zero"]["wybrane_na_probie"]; rz = V["zero"]["wiersze"][iz]; wf = V["kraken"]["wf"]
        a(f"| {NAZ[k]} | {r['ustawienia']} | {d(r['proba']['usd'])} / {r['proba']['R']:+.0f} R | **{d(r['poza']['usd'])} / {r['poza']['R']:+.0f} R** ({r['poza']['n']} transakcji) | {d(rz['proba']['usd'])} → {d(rz['poza']['usd'])} | {wf['na_plusie']} z {wf['ile']} | {d(wf['suma_usd'])} |")
    a("\n\\* bez kosztów wybór robiony osobno: wynik na próbie → wynik poza próbą.\n")
a("## Dlaczego nie działa – jedno porównanie\n")
for k in K:
    V = W[k]["warianty"]["przebicie"]; i = V["kraken"]["standard"]; z = V["zero"]["wiersze"][i]["calosc"]; c = V["kraken"]["wiersze"][i]["calosc"]
    a(f"- {NAZ[k]}, przebicie (najlepszy z trzech wariantów): średnio **{z['usd'] / z['n']:+.2f} $ na transakcję przed kosztami**, a sam koszt Krakena to **{(z['usd'] - c['usd']) / z['n']:.2f} $ na transakcję** (przy stawce 1000 $).")
a("\nTypowa świeca M15 to ok. 0,27% ceny na BTC i 0,36% na ETH, a typowa odległość do SL to 0,3–0,6% – czyli **koszt wejścia i wyjścia na Krakenie (0,7–0,8%) jest większy niż całe ryzyko jednej transakcji**. Żeby wyjść na zero, metoda musiałaby zarabiać przed kosztami ponad 25 razy więcej, niż zarabia. Nawet przy kosztach jak na kontraktach (ok. 0,1%) każdy wariant jest na minusie.\n")
a("@@DALEJ@@\n")
a("## Pliki\n")
a("- skrypty: `tools/badania/pobierz_krypto_m5.py` (dane), `tools/badania/bt_vah_val_krypto.py` (test), `tools/badania/raport_vah_val_krypto.py` (ten raport)")
a("- pełne liczby (wszystkie ustawienia siatki, kwartały walk-forward): `reports/badanie_vah_val_krypto.json`")
WER = """## Werdykt

**Nie działa na krypto. Zasada VAH / VAL / POC z poprzedniego dnia nie daje na BTC ani ETH przewagi, którą dałoby się zarobić – ani w całości danych, ani w teście poza próbą.**

- Po kosztach Krakena **każdy wariant, każdy rok, long i short, obie definicje doby – na minusie**. Na stawce 1000 $ przez 5 lat: odbicie ok. −7 500 do −8 900 $, przebicie ok. −16 500 do −17 000 $, łączony (jak SPIDI 2.0) ok. −30 000 do −32 000 $.
- **Test poza próbą: 0 z 15 nieznanych kwartałów na plusie** w każdym wariancie i na każdym rynku; ostatnie 40% danych: od −2 450 $ (odbicie BTC) do −13 438 $ (łączony ETH).
- Przed kosztami wynik jest praktycznie zerowy: odbicie lekko na minusie, przebicie średnio **od 0 do ok. +0,30 $ na transakcję** przy koszcie **ok. 7,80 $ na transakcję**. To nie jest przewaga, tylko szum wokół zera.
- Doba UTC i doba od 23:00 NL dają to samo – definicja dnia niczego nie zmienia.
- Jedyna rzecz, która się potwierdza: cena wraca do wczorajszego POC w ok. 70% dni (ponad 80%, gdy dzień otwiera się w zakresie). To prawda o rynku, ale sama z siebie nie daje zarobku.
"""
DAL = """## Co proponuję dalej

1. **Nie budować bota krypto na ścianach dnia i nie przenosić SPIDI na BTC/ETH.** Zgadza się to z decyzją z 11.12: krypto tylko odkładamy, gramy na złocie i srebrze.
2. Zasada zostaje tam, gdzie była testowana – na złocie (SPIDI). Ten wynik niczego w SPIDI nie zmienia i niczego o złocie nie mówi: tam koszt jednej transakcji jest wielokrotnie mniejszy wobec ruchu.
3. Jeśli szef zechce, jedno małe badanie na później (bez pośpiechu): czy przy **dokupowaniu krypto na długi termin** zlecenie limit na wczorajszym POC / VAL daje średnio lepszą cenę niż kupno „po rynku” – to jedyne miejsce, gdzie statystyka powrotu do POC może się przydać. To nie trading, tylko tańsze zakupy.

Zastrzeżenia: dane z Bitstamp (cena zgodna z Krakenem, wolumen inny – profil z Krakena mógłby przesunąć ściany o drobne kwoty, wniosku to nie zmieni przy takiej skali strat); brak blokady na dane z USA i brak ruchomego SL po osiągnięciu celu, które ma SPIDI na złocie; short na Krakenie wymaga margin.
"""
open(sys.argv[2], "w", encoding="utf-8").write(("\n".join(L) + "\n").replace("@@WERDYKT@@\n", WER).replace("@@DALEJ@@\n", DAL))
