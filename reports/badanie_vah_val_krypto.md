# Badanie: ściany poprzedniego dnia (VAH / VAL / POC) na krypto – BTC i ETH

Zlecenie szefa z 10.12.2026 (zrobione 24.12.2026). **To tylko badanie – nic nie zostało wdrożone, żaden bot nie powstał, nic działającego nie ruszone.**

> **DECYZJA SZEFA 24.12.2026: rezygnujemy i nie wracamy do tego tematu.** Żadnych dalszych badań tej zasady na krypto (punkt 3 z „Co proponuję dalej” też odpada).

## Werdykt

**Nie działa na krypto. Zasada VAH / VAL / POC z poprzedniego dnia nie daje na BTC ani ETH przewagi, którą dałoby się zarobić – ani w całości danych, ani w teście poza próbą.**

- Po kosztach Krakena **każdy wariant, każdy rok, long i short, obie definicje doby – na minusie**. Na stawce 1000 $ przez 5 lat: odbicie ok. −7 500 do −8 900 $, przebicie ok. −16 500 do −17 000 $, łączony (jak SPIDI 2.0) ok. −30 000 do −32 000 $.
- **Test poza próbą: 0 z 15 nieznanych kwartałów na plusie** w każdym wariancie i na każdym rynku; ostatnie 40% danych: od −2 450 $ (odbicie BTC) do −13 438 $ (łączony ETH).
- Przed kosztami wynik jest praktycznie zerowy: odbicie lekko na minusie, przebicie średnio **od 0 do ok. +0,30 $ na transakcję** przy koszcie **ok. 7,80 $ na transakcję**. To nie jest przewaga, tylko szum wokół zera.
- Doba UTC i doba od 23:00 NL dają to samo – definicja dnia niczego nie zmienia.
- Jedyna rzecz, która się potwierdza: cena wraca do wczorajszego POC w ok. 70% dni (ponad 80%, gdy dzień otwiera się w zakresie). To prawda o rynku, ale sama z siebie nie daje zarobku.

## Dane i założenia

- Świece **M5**, 2022-01-01 → 2026-12-24 (prawie 5 lat, 523778 świec na rynek, bez luk), źródło: Bitstamp BTC/USD i ETH/USD (publiczne API). Kraken w publicznym API oddaje tylko 720 ostatnich świec, więc posłużył do kontroli: na 720 świecach M15 średnia różnica cen 0.0095% (BTC) i 0.0179% (ETH) – to ten sam rynek.
- Profil liczony jak na złocie (vp_dzis.py): wolumen świecy rozłożony równo na jej zakres, POC = najgrubszy koszyk, obszar wartości 70%. Koszyk 0,02% ceny.
- „Dzień” w dwóch wersjach: doba UTC oraz doba od 23:00 czasu NL. Sygnały na zamkniętych świecach M15, SL i TP rozliczane na M5 (gdy w jednej świecy M5 oba – liczę SL).
- Wspólne zasady: bez nowych wejść w ostatnich 2 h doby, pozycje zamykane na koniec doby (nowa mapa), zakres VAH–VAL co najmniej 1 ATR15.
- **Koszty Kraken Pro (najniższy próg): zlecenie rynkowe 0,40%, TP limitem 0,25%, short na margin: 0,02% otwarcie + 0,02% za każde 4 h, spread BTC 0,01% / ETH 0,02%.** Razem ok. 0,7–0,8% na jedną transakcję w obie strony.
- Stawka stała **1000 $ na transakcję**. R = wynik podzielony przez ryzyko początkowe (odległość wejście–SL). Dla porównania liczę też wynik bez kosztów i przy kosztach „jak na kontraktach” (0,05% rynkowe / 0,02% limit).
- Test poza próbą: ustawienia wybrane na pierwszych 60% danych (do 2024-12-27), sprawdzone na ostatnich 40%. Dodatkowo walk-forward Labu: nauka 365 dni → test na kolejnych 91 dniach, 15 nieznanych kwartałów.

## 1. Statystyka – jak cena zachowuje się wobec wczorajszej mapy

| | BTC, doba UTC | BTC, doba od 23:00 NL | ETH, doba UTC | ETH, doba od 23:00 NL |
|---|---:|---:|---:|---:|
| Dni w badaniu | 1817 | 1818 | 1817 | 1818 |
| Cena wraca do wczorajszego POC | 69.7% | 70.1% | 70.0% | 69.3% |
| – gdy dzień otwiera się w zakresie VAL–VAH | 82.6% | 83.9% | 84.0% | 80.9% |
| – gdy dzień otwiera się poza zakresem | 49.3% | 47.5% | 47.8% | 49.2% |
| Dzień otwiera się w zakresie VAL–VAH | 61.4% | 62.0% | 61.4% | 63.2% |
| Cały dzień zostaje w zakresie (żadna M15 nie zamyka się poza) | 4.8% | 5.0% | 4.1% | 3.9% |
| Wyjście tylko górą (zamknięcie M15 nad VAH) | 34.4% | 35.4% | 33.0% | 34.6% |
| Wyjście tylko dołem (zamknięcie M15 pod VAL) | 32.1% | 32.1% | 33.4% | 33.1% |
| Wyjście w obie strony tego samego dnia | 28.7% | 27.6% | 29.5% | 28.5% |
| Średnio czasu dnia spędzonego w zakresie | 43.2% | 42.9% | 41.3% | 41.6% |
| Powrót do zakresu, gdy otwarcie było poza | 76.4% | 74.8% | 75.2% | 76.1% |

Prostymi słowami: do wczorajszego POC cena wraca w ok. 7 dniach na 10 (ponad 8 na 10, gdy dzień zaczyna się w zakresie). Ale **zakres VAL–VAH trzyma cały dzień tylko w 4–5 dniach na 100** – w ok. 95% dni cena z niego wychodzi, a w prawie 3 dniach na 10 wychodzi w obie strony. Sam zakres nie jest więc „klatką” na cały dzień.

## 2. Odbicie od ściany po potwierdzeniu

Ustawienia jak na złocie: SL 1 ATR15 za knotem, cel: druga ściana.

| Rynek / doba | Transakcji | Wynik po kosztach Krakena | w R | Trafność | Największe obsunięcie | Long | Short | Bez kosztów | Koszty jak kontrakty |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BTC, doba UTC | 962 | **-7 618 $** | -1928 R | 19.6% | -7 618 $ (1928 R) | -3 899 $ (508) | -3 718 $ (454) | -80 $ (-6 R, trafność 36.9%) | -1 045 $ |
| BTC, doba od 23:00 NL | 921 | **-7 504 $** | -1848 R | 18.9% | -7 546 $ (1848 R) | -3 821 $ (496) | -3 683 $ (425) | -270 $ (-48 R, trafność 34.3%) | -1 198 $ |
| ETH, doba UTC | 1005 | **-8 291 $** | -1547 R | 21.7% | -8 291 $ (1547 R) | -4 506 $ (531) | -3 785 $ (474) | -322 $ (-65 R, trafność 34.5%) | -1 420 $ |
| ETH, doba od 23:00 NL | 996 | **-8 931 $** | -1524 R | 22.0% | -8 931 $ (1524 R) | -4 515 $ (511) | -4 416 $ (485) | -1 035 $ (-74 R, trafność 33.4%) | -2 122 $ |

Rok po roku (po kosztach Krakena; w nawiasie bez kosztów):

| Rynek / doba | 2022 | 2023 | 2024 | 2025 | 2026 |
|---|---:|---:|---:|---:|---:|
| BTC, doba UTC | -1 857 $ / -356 R (-195 $) | -1 391 $ / -518 R (+293 $) | -1 453 $ / -321 R (-49 $) | -1 428 $ / -395 R (-35 $) | -1 489 $ / -337 R (-94 $) |
| BTC, doba od 23:00 NL | -1 814 $ / -335 R (-260 $) | -1 482 $ / -472 R (-14 $) | -1 447 $ / -323 R (-9 $) | -1 498 $ / -389 R (-90 $) | -1 263 $ / -329 R (+101 $) |
| ETH, doba UTC | -1 651 $ / -236 R (-137 $) | -1 595 $ / -394 R (-57 $) | -1 637 $ / -296 R (-142 $) | -1 513 $ / -257 R (+225 $) | -1 894 $ / -364 R (-211 $) |
| ETH, doba od 23:00 NL | -2 117 $ / -261 R (-653 $) | -1 728 $ / -405 R (-24 $) | -1 485 $ / -253 R (+6 $) | -1 635 $ / -244 R (-34 $) | -1 966 $ / -362 R (-329 $) |

**Test poza próbą** (wybór najlepszego ustawienia z małej siatki na pierwszych 60%, wynik na ostatnich 40%):

| Rynek / doba | Wybrane na próbie | Próba (60%) | **Poza próbą (40%)** | Poza próbą bez kosztów* | Walk-forward: kwartały na plusie | Walk-forward: suma |
|---|---|---:|---:|---:|---:|---:|
| BTC, doba UTC | odbicie cel POC, SL 1.5 ATR za knotem | -4 106 $ / -866 R | **-2 665 $ / -552 R** (345 transakcji) | +100 $ → -90 $ | 0 z 15 | -4 982 $ |
| BTC, doba od 23:00 NL | odbicie cel POC, SL 1.5 ATR za knotem | -4 225 $ / -813 R | **-2 450 $ / -524 R** (350 transakcji) | -208 $ → +157 $ | 0 z 15 | -5 065 $ |
| ETH, doba UTC | odbicie cel POC, SL 1.5 ATR za knotem | -4 103 $ / -648 R | **-3 318 $ / -471 R** (414 transakcji) | +48 $ → -23 $ | 0 z 15 | -6 033 $ |
| ETH, doba od 23:00 NL | odbicie cel POC, SL 1.5 ATR za knotem | -4 737 $ / -676 R | **-3 485 $ / -472 R** (398 transakcji) | -662 $ → -419 $ | 0 z 15 | -5 987 $ |

\* bez kosztów wybór robiony osobno: wynik na próbie → wynik poza próbą.

## 3. Przebicie ściany

Ustawienia jak na złocie: SL 0,5 ATR15 za ścianą, cel 3 ATR15.

| Rynek / doba | Transakcji | Wynik po kosztach Krakena | w R | Trafność | Największe obsunięcie | Long | Short | Bez kosztów | Koszty jak kontrakty |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BTC, doba UTC | 2205 | **-16 457 $** | -7613 R | 21.2% | -16 472 $ (7616 R) | -8 220 $ (1126) | -8 238 $ (1079) | +662 $ (+122 R, trafność 32.2%) | -1 528 $ |
| BTC, doba od 23:00 NL | 2187 | **-16 978 $** | -7624 R | 19.9% | -16 978 $ (7624 R) | -8 657 $ (1124) | -8 321 $ (1063) | +29 $ (+109 R, trafność 31.9%) | -2 147 $ |
| ETH, doba UTC | 2236 | **-16 849 $** | -5467 R | 26.4% | -16 849 $ (5467 R) | -8 285 $ (1115) | -8 564 $ (1121) | +688 $ (+105 R, trafność 32.1%) | -1 718 $ |
| ETH, doba od 23:00 NL | 2221 | **-16 863 $** | -5399 R | 25.8% | -16 867 $ (5401 R) | -8 305 $ (1126) | -8 558 $ (1095) | +576 $ (+114 R, trafność 31.6%) | -1 821 $ |

Rok po roku (po kosztach Krakena; w nawiasie bez kosztów):

| Rynek / doba | 2022 | 2023 | 2024 | 2025 | 2026 |
|---|---:|---:|---:|---:|---:|
| BTC, doba UTC | -3 221 $ / -1082 R (+198 $) | -3 126 $ / -2010 R (+231 $) | -3 533 $ / -1337 R (-5 $) | -3 490 $ / -1709 R (+36 $) | -3 087 $ / -1475 R (+201 $) |
| BTC, doba od 23:00 NL | -3 389 $ / -1126 R (+54 $) | -3 379 $ / -1882 R (+14 $) | -3 555 $ / -1316 R (-131 $) | -3 458 $ / -1646 R (-3 $) | -3 197 $ / -1654 R (+95 $) |
| ETH, doba UTC | -3 523 $ / -766 R (-12 $) | -3 503 $ / -1582 R (-41 $) | -3 594 $ / -1111 R (+129 $) | -2 938 $ / -879 R (+592 $) | -3 292 $ / -1128 R (+20 $) |
| ETH, doba od 23:00 NL | -3 093 $ / -706 R (+371 $) | -3 365 $ / -1523 R (+100 $) | -3 580 $ / -1090 R (+73 $) | -3 658 $ / -878 R (-87 $) | -3 167 $ / -1202 R (+119 $) |

**Test poza próbą** (wybór najlepszego ustawienia z małej siatki na pierwszych 60%, wynik na ostatnich 40%):

| Rynek / doba | Wybrane na próbie | Próba (60%) | **Poza próbą (40%)** | Poza próbą bez kosztów* | Walk-forward: kwartały na plusie | Walk-forward: suma |
|---|---|---:|---:|---:|---:|---:|
| BTC, doba UTC | przebicie cel 3.0 ATR, SL 1.0 ATR za sciana | -9 739 $ / -2728 R | **-6 681 $ / -2020 R** (882 transakcji) | +449 $ → +146 $ | 0 z 15 | -12 495 $ |
| BTC, doba od 23:00 NL | przebicie cel 4.0 ATR, SL 1.0 ATR za sciana | -9 837 $ / -2579 R | **-6 806 $ / -2122 R** (875 transakcji) | +387 $ → +32 $ | 0 z 15 | -12 496 $ |
| ETH, doba UTC | przebicie cel 2.0 ATR, SL 1.0 ATR za sciana | -10 269 $ / -2092 R | **-6 188 $ / -1252 R** (879 transakcji) | +59 $ → +503 $ | 0 z 15 | -12 343 $ |
| ETH, doba od 23:00 NL | przebicie cel 4.0 ATR, SL 1.0 ATR za sciana | -9 880 $ / -2037 R | **-6 747 $ / -1292 R** (879 transakcji) | +531 $ → +205 $ | 0 z 15 | -12 930 $ |

\* bez kosztów wybór robiony osobno: wynik na próbie → wynik poza próbą.

## 4. Wariant łączony jak SPIDI 2.0

Ustawienia jak na złocie: odbicia (cel druga ściana) + przebicie + odwrócenie po SL, SL na wejście w połowie drogi, max 2 pozycje.

| Rynek / doba | Transakcji | Wynik po kosztach Krakena | w R | Trafność | Największe obsunięcie | Long | Short | Bez kosztów | Koszty jak kontrakty |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BTC, doba UTC | 3928 | **-30 565 $** | -10738 R | 16.6% | -30 566 $ (10738 R) | -15 320 $ (2016) | -15 245 $ (1912) | +306 $ (+124 R, trafność 27.1%) | -3 685 $ |
| BTC, doba od 23:00 NL | 3827 | **-29 738 $** | -10469 R | 16.0% | -29 738 $ (10469 R) | -14 832 $ (1990) | -14 906 $ (1837) | +303 $ (+179 R, trafność 27.4%) | -3 577 $ |
| ETH, doba UTC | 4026 | **-31 609 $** | -8469 R | 20.5% | -31 609 $ (8469 R) | -15 766 $ (2044) | -15 843 $ (1982) | +298 $ (+36 R, trafność 27.7%) | -4 125 $ |
| ETH, doba od 23:00 NL | 4008 | **-31 976 $** | -7745 R | 20.4% | -31 982 $ (7746 R) | -16 086 $ (2033) | -15 890 $ (1975) | -170 $ (+267 R, trafność 26.9%) | -4 583 $ |

Rok po roku (po kosztach Krakena; w nawiasie bez kosztów):

| Rynek / doba | 2022 | 2023 | 2024 | 2025 | 2026 |
|---|---:|---:|---:|---:|---:|
| BTC, doba UTC | -6 605 $ / -1646 R (-156 $) | -5 459 $ / -2757 R (+748 $) | -6 551 $ / -1889 R (-372 $) | -6 155 $ / -2359 R (-48 $) | -5 796 $ / -2086 R (+133 $) |
| BTC, doba od 23:00 NL | -6 302 $ / -1635 R (-77 $) | -5 878 $ / -2649 R (+184 $) | -5 906 $ / -1746 R (+18 $) | -6 318 $ / -2289 R (-240 $) | -5 333 $ / -2150 R (+418 $) |
| ETH, doba UTC | -6 652 $ / -1143 R (-379 $) | -5 997 $ / -2152 R (+180 $) | -6 528 $ / -1524 R (-106 $) | -5 913 $ / -1255 R (+764 $) | -6 518 $ / -2395 R (-160 $) |
| ETH, doba od 23:00 NL | -6 344 $ / -1131 R (-140 $) | -6 155 $ / -2121 R (+236 $) | -6 153 $ / -1502 R (+122 $) | -6 633 $ / -1257 R (-98 $) | -6 690 $ / -1733 R (-289 $) |

Z czego składa się wynik bez kosztów (odbicia / przebicia / odwrócenia po SL):

- BTC, doba UTC: odbicia -459 $ (1374 szt.), przebicia +486 $ (1839), odwrócenia +279 $ (715)
- BTC, doba od 23:00 NL: odbicia -231 $ (1304 szt.), przebicia -15 $ (1841), odwrócenia +549 $ (682)
- ETH, doba UTC: odbicia -715 $ (1409 szt.), przebicia +640 $ (1840), odwrócenia +374 $ (777)
- ETH, doba od 23:00 NL: odbicia -1 185 $ (1409 szt.), przebicia +514 $ (1845), odwrócenia +501 $ (754)

**Test poza próbą** (wybór najlepszego ustawienia z małej siatki na pierwszych 60%, wynik na ostatnich 40%):

| Rynek / doba | Wybrane na próbie | Próba (60%) | **Poza próbą (40%)** | Poza próbą bez kosztów* | Walk-forward: kwartały na plusie | Walk-forward: suma |
|---|---|---:|---:|---:|---:|---:|
| BTC, doba UTC | odbicie cel POC, SL 1.0 ATR za knotem; przebicie cel 3.0 ATR, SL 0.5 ATR za sciana; odwrocenie po SL, SL na wejscie w polowie | -17 170 $ / -6230 R | **-10 964 $ / -4348 R** (1439 transakcji) | +340 $ → +271 $ | 0 z 15 | -21 873 $ |
| BTC, doba od 23:00 NL | odbicie cel druga sciana, SL 1.0 ATR za knotem; przebicie cel 3.0 ATR, SL 0.5 ATR za sciana; odwrocenie po SL, bez przesuwania SL | -18 185 $ / -5942 R | **-11 790 $ / -4430 R** (1530 transakcji) | +24 $ → +356 $ | 0 z 15 | -22 369 $ |
| ETH, doba UTC | odbicie cel druga sciana, SL 1.0 ATR za knotem; przebicie cel 3.0 ATR, SL 0.5 ATR za sciana; odwrocenie po SL, SL na wejscie w polowie | -19 118 $ / -4803 R | **-12 491 $ / -3666 R** (1653 transakcji) | -322 $ → +621 $ | 0 z 15 | -23 538 $ |
| ETH, doba od 23:00 NL | odbicie cel druga sciana, SL 1.0 ATR za knotem; przebicie cel 3.0 ATR, SL 0.5 ATR za sciana; odwrocenie po SL, bez przesuwania SL | -18 490 $ / -4510 R | **-13 438 $ / -2980 R** (1652 transakcji) | +206 $ → -375 $ | 0 z 15 | -23 698 $ |

\* bez kosztów wybór robiony osobno: wynik na próbie → wynik poza próbą.

## Dlaczego nie działa – jedno porównanie

- BTC, doba UTC, przebicie (najlepszy z trzech wariantów): średnio **+0.30 $ na transakcję przed kosztami**, a sam koszt Krakena to **7.76 $ na transakcję** (przy stawce 1000 $).
- BTC, doba od 23:00 NL, przebicie (najlepszy z trzech wariantów): średnio **+0.01 $ na transakcję przed kosztami**, a sam koszt Krakena to **7.78 $ na transakcję** (przy stawce 1000 $).
- ETH, doba UTC, przebicie (najlepszy z trzech wariantów): średnio **+0.31 $ na transakcję przed kosztami**, a sam koszt Krakena to **7.84 $ na transakcję** (przy stawce 1000 $).
- ETH, doba od 23:00 NL, przebicie (najlepszy z trzech wariantów): średnio **+0.26 $ na transakcję przed kosztami**, a sam koszt Krakena to **7.85 $ na transakcję** (przy stawce 1000 $).

Typowa świeca M15 to ok. 0,27% ceny na BTC i 0,36% na ETH, a typowa odległość do SL to 0,3–0,6% – czyli **koszt wejścia i wyjścia na Krakenie (0,7–0,8%) jest większy niż całe ryzyko jednej transakcji**. Żeby wyjść na zero, metoda musiałaby zarabiać przed kosztami ponad 25 razy więcej, niż zarabia. Nawet przy kosztach jak na kontraktach (ok. 0,1%) każdy wariant jest na minusie.

## Co proponuję dalej

1. **Nie budować bota krypto na ścianach dnia i nie przenosić SPIDI na BTC/ETH.** Zgadza się to z decyzją z 11.12: krypto tylko odkładamy, gramy na złocie i srebrze.
2. Zasada zostaje tam, gdzie była testowana – na złocie (SPIDI). Ten wynik niczego w SPIDI nie zmienia i niczego o złocie nie mówi: tam koszt jednej transakcji jest wielokrotnie mniejszy wobec ruchu.
3. Jeśli szef zechce, jedno małe badanie na później (bez pośpiechu): czy przy **dokupowaniu krypto na długi termin** zlecenie limit na wczorajszym POC / VAL daje średnio lepszą cenę niż kupno „po rynku” – to jedyne miejsce, gdzie statystyka powrotu do POC może się przydać. To nie trading, tylko tańsze zakupy.

Zastrzeżenia: dane z Bitstamp (cena zgodna z Krakenem, wolumen inny – profil z Krakena mógłby przesunąć ściany o drobne kwoty, wniosku to nie zmieni przy takiej skali strat); brak blokady na dane z USA i brak ruchomego SL po osiągnięciu celu, które ma SPIDI na złocie; short na Krakenie wymaga margin.

## Pliki

- skrypty: `tools/badania/pobierz_krypto_m5.py` (dane), `tools/badania/bt_vah_val_krypto.py` (test), `tools/badania/raport_vah_val_krypto.py` (ten raport)
- pełne liczby (wszystkie ustawienia siatki, kwartały walk-forward): `reports/badanie_vah_val_krypto.json`
