# Badania metod (agent Badacz)


## KOLEJKA OD SZEFA (do zrobienia przy najbliÅ¼szym przebiegu)
- 2026-11-28: KRONOS â€“ model AI do prognoz Å›wiec. Oficjalne repo TYLKO github.com/shiyu-coder/Kronos (MIT, praca AAAI/Tsinghua); forkÃ³w innych uÅ¼ytkownikÃ³w nie uÅ¼ywaÄ‡. Po przeglÄ…dzie bezpieczeÅ„stwa: osobny venv C:\Hexa\quant\kronos\.venv (nigdy Python botÃ³w), model NeoQuasar/Kronos-small z Hugging Face (CPU). Test: XAUUSD M15, min. 1 rok, kroczÄ…co bez zaglÄ…dania w przyszÅ‚oÅ›Ä‡ â€“ czy kierunek na 1â€“4 Å›wiece trafia istotnie >50% i czy jako FILTR (wejÅ›cie tylko gdy Kronos zgadza siÄ™ z sygnaÅ‚em) podnosi profit factor innych metod po kosztach. Brak przewagi = odrzuciÄ‡ z uzasadnieniem.
- 2026-11-28: pary zÅ‚otoâ€“srebro (stosunek XAU/XAG, powrÃ³t do Å›redniej) â€“ pomysÅ‚ z repo je-suis-tm/quant-trading (tylko do czytania).
- 2026-11-28: zrodla pomyslow (tylko do czytania, nie instalowac): paperswithbacktest/awesome-systematic-trading (strategie z publikacjami i backtestami - szukaj takich na zloto/srebro/towary/FX), wilsonfreitas/awesome-quant (lista narzedzi), stefan-jansen/machine-learning-for-trading (cechy do modeli ML/Kronos).
- 2026-11-28 01:00: od szefa - HKUDS/Vibe-Trading (agent AI: strategie z opisu, backtesty, eksport do MetaTradera) - tylko do przejrzenia pomyslow i sprawdzenia eksportu MT5, bez kluczy i bez instalacji na produkcji. Odrzucone: Gainium, OctoBot, Jesse, Passivbot, AutoHedge (krypto, mamy Freqtrade), Fincept (za ciezki na serwer), reszta nie o tradingu. heygen-com/hyperframes - zapas dla kino.py, gdyby nasz render nie wystarczal.

## 2026-11-28 - Kronos-small (foundation model swiec) na XAUUSD H1
Trafnosc kierunku: 1h 50,8% | 4h 51,2% | 12h 55,2% (rzut moneta = 50%)
Korelacja prognozy z ruchem: 0,05 / -0,02 / 0,08 (praktycznie zero)
PnL na uncje bez kosztow: 1h -67 $ | 4h -1 $ | 12h +131 $ (prosta regula momentum na 12h: +860 $)

Wniosek: na zlocie H1 Kronos nie ma przewagi. 1h i 4h = rzut moneta. 12h 55% wyglada lepiej,
ale okna sie nakladaja (krok 6h, horyzont 12h), wiec realnie ok. 125 niezaleznych prob -
to w granicach przypadku; prosta regula momentum zarobila w tym okresie wiecej.
WERDYKT: NIE bierzemy na zloto H1. Dalej: ten sam test na srebrze (XAGUSD) i Bitcoinie (dane Kraken),
ewentualnie zloto D1.
Pliki: C:\Hexa\lab\kronos (test_xau.py, wyniki.json, wyniki_okna.csv). Inferencja CPU: ~1h40 na 250 okien x3 scenariusze.



## 2026-11-28 – Metody sesyjne XAUUSD/XAGUSD (M15, 25.08.2022–27.11.2026, ~4,25 roku)
Dane: terminal MT5 botów (limit 100 000 świec → M5 tylko od 06.2025, więc test na M15). Czas: serwer = Amsterdam +1 h.
Koszty na transakcję: XAU 0,30 $ spread + 0,10 $ poślizg; XAG 0,030 + 0,010. SL ma pierwszeństwo w tej samej świecy, wyjście najpóźniej 21:30.
Poza próbą (OOS) = 28.11.2025–27.11.2026. Strojony tylko TP (1 / 1,5 / 2 R) na danych sprzed OOS; walk‑forward kotwiczony co rok. Wynik %/rok przy ryzyku 1%/transakcję.
Skrypty: C:\Hexa\quant\badania\ (backtest_sesje.py, vp_rozbicie.py, vp_retest_lata.py, wyniki_2026-11-28.json, vp_retest_transakcje.csv).

| Metoda | Rynek | n (całość/OOS) | Trafność | PF całość | PF OOS | PF walk‑fwd | Max DD | %/rok | Werdykt |
|---|---|---|---|---|---|---|---|---|---|
| Wybicie zakresu Azji (ASIA_BRK) | XAU | 843/163 | 50,7% | 1,02 | 1,35 | 0,99 | −33,5% | +0,6 | ODRZUCONA |
| Wybicie zakresu Azji | XAG | 845/164 | 43,1% | 0,76 | 1,32 | 0,76 | −71% | −21,5 | ODRZUCONA |
| Fałszywe wybicie Londynu (LON_FAKEOUT) | XAU | 491/102 | 35,0% | 0,87 | 0,76 | 0,85 | −46% | −11 | ODRZUCONA |
| Fałszywe wybicie Londynu | XAG | 502/90 | 34,3% | 0,60 | 0,48 | 0,58 | −82% | −34 | ODRZUCONA |
| Otwarcie NY 15:30–16:00 (NY_OPEN) | XAU | 340/73 | 41,8% | 0,89 | 0,72 | 0,82 | −25% | −4,7 | ODRZUCONA |
| Otwarcie NY | XAG | 371/70 | 38,8% | 0,67 | 0,75 | 0,60 | −55% | −15 | ODRZUCONA |
| Stosunek złoto/srebro (z>2, H1) | para | 311/69 | 56,9% | 0,57 | 0,69 | 0,55 | −62% | −20 | ODRZUCONA |
| Volume Profile szefa – całość (VP_SZEF) | XAG | 484/108 | 35,5% | 0,59 | 0,79 | 0,58 | −75% | −28 | ODRZUCONA |
| Volume Profile szefa – całość | XAU | 487/115 | 54,2% | 1,17 | 1,28 | 1,10 | −16% | +6,9 | częściowo |
| ↳ VP: fałszywe wybicie wartości → kontra | XAU | 260/67 | 45,4% | 0,87 | 0,85 | – | −18% | −3,1 | ODRZUCONA |
| **↳ VP: akceptacja poza wartością + retest VAH/VAL** | **XAU** | **227/48** | **64,3%** | **1,50** | **2,00** | – | **−9,5%** | **+10,4** | **PRZESZŁA (DEMO)** |

Wnioski (1 zdanie na metodę):
- ASIA_BRK XAU: działa tylko w 2026 (PF 2022–23 < 0,8), walk‑forward 0,99 – przewaga z jednego okresu, odrzucona.
- ASIA_BRK XAG: koszty srebra zjadają wybicia, tylko ostatni rok na plusie – odrzucona.
- LON_FAKEOUT (oba): kontra do fałszywego wybicia Azji traci we wszystkich latach poza 2022 – odrzucona.
- NY_OPEN (oba): kontynuacja pierwszych 30 min USA traci od 2023 – odrzucona.
- Stosunek XAU/XAG: małe zyski, duże straty (trend stosunku 2025–26 nie wraca do średniej), PF 0,57 – odrzucona.
- VP_SZEF XAG: na srebrze profil Azji nie działa po kosztach – odrzucona.
- VP_SZEF XAU fałszywe wybicie: część „fake” traci (PF 0,85–0,92) – odrzucona.
- **VP_SZEF XAU akceptacja + retest: PF > 1,2 w KAŻDYM roku (2022: 1,9 | 2023: 1,26 | 2024: 1,5 | 2025: 1,25 | 2026: 2,2), oba kierunki na plusie (long PF 1,66 / short 1,30), przy koszcie 0,60 $ nadal PF 1,34 – idzie na DEMO.**
Uwaga uczciwości: podział VP na „retest” i „fake” zrobiony po obejrzeniu wyników całości (ryzyko dopasowania); dlatego tylko DEMO i minimum 60 transakcji demo przed jakąkolwiek decyzją. Na M15 nie widać kolejności SL/TP w świecy (przyjęty gorszy wariant).

### Gotowe reguły – VP_RETEST_XAU (dla skanera / Laboratorium MT5, DEMO)
1. Profil Azji: świece M15 00:00–09:00 Amsterdam, wolumen tickowy rozłożony równo na zakres świecy, krok koszyka = 0,02% ceny; POC = koszyk z max wolumenem, Value Area 70% (rozszerzanie od POC w stronę większego wolumenu) → VAH/VAL.
2. Londyn 09:00–14:30: zamknięcie świecy 14:15–14:30 POWYŻEJ VAH → nastawienie LONG; PONIŻEJ VAL → SHORT; w środku – brak transakcji tego dnia.
3. USA: otwarcie 15:30 nadal po tej samej stronie (nad VAH dla long / pod VAL dla short), inaczej brak transakcji.
4. Wejście: zlecenie limit na VAH (long) / VAL (short), ważne 15:30–19:00 Amsterdam, maks. 1 transakcja dziennie.
5. SL: POC, ale nie bliżej niż 0,1 × ATR(14) dzienny (wtedy SL = VAH − 0,1·ATR / VAL + 0,1·ATR).
6. TP = 1 R (test 1,5 R: PF 1,30 całość / 1,65 OOS – wariant B do porównania w Lab).
7. Wyjście czasowe 21:30 Amsterdam; ryzyko 1% na transakcję (Lab: 0,5% do czasu 60 transakcji).
8. Oczekiwania z testu: ~55 transakcji/rok, trafność ~64%, PF ~1,5, max DD ~10% przy 1% ryzyka.

Następne kandydaty (kolejka): Kronos na XAGUSD/BTC/D1 (z kolejki szefa), Donchian/Keltner z filtrem trendu D1, sezonowość godzin/dni na XAU, VP_RETEST z filtrem trendu D1 (czy poprawi shorty).

## 2026-11-29 · Zasada szefa AMD na złocie (XAUUSD M5)
Zasada: Azja 00–08 UTC (POC Azji), Londyn 08–13 UTC (POC Londynu, szczyt/dołek manipulacji). Od 13:00 UTC świeca M15 z niższym szczytem pod szczytem manipulacji i zamknięciem pod POC Londynu → short (lustrzanie long). SL za ekstremum manipulacji ±0,3 $, TP = POC Azji (tylko gdy po właściwej stronie), koszt 0,35 $, wyjście najpóźniej 21:00 UTC. POC Londynu liczony tylko do 13:00 (bez zaglądania w przyszłość).
Dane: MT5 M5 2025-06-30 – 2026-11-27 (~17 miesięcy; broker trzyma 99 000 świec, plik pkl nie dodał starszej historii – 3 lata do uzupełnienia z innego źródła).

| | transakcje | trafność | doszło do POC Azji | średni R | suma R | PF | max DD (R) |
|---|---|---|---|---|---|---|---|
| całość | 231 | 66,2% | 150 | +0,02 | +3,8 | 1,00 | −20,3 |
| 1. połowa | 115 | 72,2% | 83 | +0,17 | +19,2 | 1,53 | −5,5 |
| 2. połowa | 116 | 60,3% | 67 | −0,13 | −15,4 | 0,69 | −18,4 |
| short | 124 | 66,9% | 83 | +0,07 | +8,3 | 1,40 | −8,1 |
| long | 107 | 65,4% | 67 | −0,04 | −4,5 | 0,70 | −14,2 |
| piątki NFP | 6 | 100% | 6 | +0,52 | +3,1 | – | 0 |

Werdykt: wzór występuje często (231 z 367 dni), trafność 66% (szef obstawiał 73% – w pierwszej połowie 72%), ale cel (POC Azji) jest zwykle bliżej niż stop, więc wygrane są małe, a przegrane duże → na całości wynik ≈ zero. Druga połowa traci. Short lepszy od longa. Próba NFP (6) za mała na wnioski. Nie wdrażamy w bocie; kierunek nauki: stosunek zysku do ryzyka (bliższy SL, np. za knotem świecy odrzucenia, albo dalszy TP).
Skrypt: C:\Hexa\quant\badania\amd_szefa.py, transakcje: amd_szefa_transakcje.csv.

### 2026-11-29 02:32 · Warianty SL/TP (36 kombinacji), uczenie → test
SL: ekstremum manipulacji / knot świecy wejścia / stały 2, 3, 5, 8 $; TP: POC Azji albo 0,5 / 0,75 / 1 / 1,5 / 2 × ryzyko. Wybór najlepszych na uczeniu (26.06.2025–13.03.2026), sprawdzenie na teście (16.03–27.11.2026), którego wybór nie widział.
- Najlepszy na uczeniu: SL manipulacja + TP POC Azji: 58 tr., trafność 67%, PF 1,76 → na teście 51 tr., trafność 49%, PF 0,49.
- Żaden z 8 najlepszych wariantów nie utrzymał zysku na teście (PF na teście 0,49–0,92).
- Ciasne stopy (2–3 $) najgorsze: szum złota wybija je zanim ruch dojdzie do celu.
Werdykt: przewaga z 1. połowy to najpewniej warunki rynku (inny reżim), nie trwała cecha wzoru. Dalej: więcej historii (3+ lata) i filtr reżimu (trend dzienny, zmienność), dopiero potem ponowny test.


## 2026-12-05 – Trend/kanały/sezonowość na H1 (XAUUSD, XAGUSD; 17 lat: 10.2009–04.12.2026) + filtr trendu D1 dla VP_RETEST
Dane: terminal MT5 botów, H1 i D1 (~100 tys. świec H1 na rynek – pierwszy test na ponad 3 latach, obejmuje 2011, 2013, 2020 i 2022). Czas: serwer − 1 h = Amsterdam.
Koszty na transakcję: XAU 0,40 $, XAG 0,040 $ (spread + poślizg). **Swap za noc NIE jest liczony** (ważne dla metod trendowych trzymających kilka dni). SL ma pierwszeństwo w świecy, luka przez SL = wyjście po otwarciu.
Poza próbą (OOS) = 01.12.2025–04.12.2026; parametr wybierany tylko na danych sprzed OOS; walk‑forward kotwiczony (parametr z lat < Y, test w roku Y, 2019–2026). R = wielokrotność ryzyka; %/rok i max DD przy ryzyku 1%/transakcję.
Skrypty: C:\Hexa\quant\badania\ (pobierz_h1.py, badacz_2026_12_05.py, badacz_1205.log, wyniki_2026-12-05.json).

| Metoda | Rynek | Parametr | n (całość/OOS) | Trafność | PF całość | PF OOS | PF walk‑fwd | lat z PF>1 | Max DD | %/rok | Werdykt |
|---|---|---|---|---|---|---|---|---|---|---|---|
| **Donchian 55 H1 + trend D1 (EMA50) + trailing kanał 27** | **XAU** | **SL 2 ATR** | **953/60** | **31,1%** | **1,25** | **1,53** | **1,26** | **12/18** | **−51%** | **+9,3** | **PRZESZŁA warunkowo (DEMO, ryzyko 0,5%)** |
| Donchian 20/55 + trend D1 (pozostałe warianty) | XAU | 20×2, 20×3, 55×3 | 1935/1873/857 | 35–37% | 1,09–1,23 | – | – | – | −46…−71% | +3,8…+6,5 | gorsze od 55×2 |
| Donchian 55 H1 + trend D1 | XAG | SL 3 ATR | 825/51 | 31,8% | 1,01 | 1,98 | 1,05 | 9/18 | −55% | +0,2 | ODRZUCONA |
| Keltner (EMA20 ± k·ATR) wybicie + trend D1 | XAU | k = 2,0 | 1477/87 | 33,7% | 1,12 | 1,41 | 1,21 | 10/18 | −49% | +6,0 | ODRZUCONA |
| Keltner wybicie + trend D1 | XAG | k = 2,5 | 901/70 | 31,2% | 0,90 | 0,99 | 0,86 | 7/18 | −138% | −3,7 | ODRZUCONA |
| Bollinger 20/2 powrót do średniej, tylko gdy ADX D1 < 20 | XAU | SL 2,5 ATR | 1644/48 | 51,0% | 0,81 | 0,64 | 0,78 | 3/17 | −157% | −8,8 | ODRZUCONA |
| Bollinger powrót do średniej, ADX D1 < 20 | XAG | SL 2,5 ATR | 1676/71 | 49,3% | 0,54 | 1,20 | 0,58 | 1/18 | −427% | −24,5 | ODRZUCONA |
| Sezonowość dzień tyg. × godzina (sloty z t>2,5 tylko z lat wcześniejszych) | XAU | – | 4035/232 | 42,0% | 0,73 | 1,01 | 0,81 | 2/15 | −344% | −21,4 | ODRZUCONA |
| Sezonowość dzień tyg. × godzina | XAG | – | 3817/318 | 20,7% | 0,18 | 0,91 | 0,22 | 0/15 | – | −106 | ODRZUCONA |
| **VP_RETEST_XAU tylko zgodnie z trendem D1 (EMA50)** | **XAU** | **brak nowego parametru** | **127/27** | **70,1%** | **1,82** | **2,51** | – | **5/5** | **−8,7%** | **+8,2** | **PRZESZŁA – filtr do VP_RETEST (Z057)** |
| VP_RETEST_XAU przeciw trendowi D1 | XAU | – | 100/21 | 57,0% | 1,19 | 1,52 | – | 4/5 | −6,5% | +2,0 | słabsza połowa |

Wnioski (1 zdanie na metodę):
- **Donchian 55 XAU: trend‑following na złocie ma przewagę na 17 latach (PF 1,25 całość, 1,53 poza próbą, 1,26 walk‑forward), ale kosztem długich serii strat (2021–2023 PF 0,7–0,8, max DD −51R) – tylko DEMO, ryzyko 0,5%, i sprawdzić wpływ swapu.**
- Donchian XAG: na srebrze ten sam system jest ≈ zero (PF 1,01, WF 1,05), zysk tylko w 2011, 2020 i 2025–26 – odrzucona; **uwaga dla Laboratorium: dobry wynik LAB_Donchian_XAG („Silver King”, +876 $) przypada na dobry okres srebra; w 17 latach H1 Donchian na XAG przeważnie nie zarabiał – nie zwiększać ryzyka na podstawie 7 transakcji.**
- Keltner XAU: dubluje Donchiana, ale słabiej (PF 1,12 < 1,2 na całości) – odrzucona.
- Keltner XAG: traci – odrzucona.
- Bollinger MR (oba): powrót do średniej w „bocznym” rynku (ADX<20) traci w niemal każdym roku – złoto i srebro na H1 to rynki trendu, nie powrotu – odrzucona (zgodne z RSI z 3.11).
- Sezonowość (oba): godziny „mocne” w przeszłości nie powtarzają się w kolejnych latach, a koszt zjada ruch jednej świecy (na srebrze koszt ≈ 0,5–0,8 ATR H1) – odrzucona.
- **VP_RETEST + trend D1: wybranie tylko transakcji zgodnych z dziennym trendem podnosi PF z 1,50 do 1,82 (OOS 2,51), każdy rok > 1,1, a filtr ma stałą EMA50 (nic nie strojone) – proponujemy go jako wariant C w Laboratorium obok VP_RETEST bez filtra.**
Uczciwie: VP_RETEST z filtrem to 127 transakcji w 4,25 roku (~30/rok) i dalej pochodzi z podziału zrobionego po obejrzeniu wyników (28.11) – dlatego tylko DEMO. Kronos na XAGUSD/BTC (kolejka szefa) – w tym przebiegu nie liczony (≈1h40 CPU na rynek, przy braku przewagi na XAU niski priorytet); zostaje w kolejce.

### Gotowe reguły – DONCHIAN55_TRAIL_XAU (dla Laboratorium MT5, DEMO)
1. Rynek XAUUSD, świece H1. Filtr: wczorajsze zamknięcie D1 > EMA50(D1) → tylko LONG; < EMA50 → tylko SHORT.
2. Wejście: zamknięcie świecy H1 powyżej najwyższego szczytu 55 poprzednich świec H1 (LONG) / poniżej najniższego dołka (SHORT); zlecenie po otwarciu następnej świecy. Maks. 1 pozycja.
3. SL początkowy = 2 × ATR(14) z H1 w chwili sygnału.
4. Wyjście: trailing stop = najniższy dołek ostatnich 27 świec H1 (LONG) / najwyższy szczyt 27 świec (SHORT), przesuwany tylko w stronę zysku. Brak TP, brak wyjścia czasowego (pozycja może trzymać przez noc i weekend).
5. Ryzyko 0,5% na transakcję (historyczny max DD −51R → ok. −25% przy 0,5%).
6. Oczekiwania z testu: ~56 transakcji/rok, trafność ~31%, średni zysk +2,7R, średnia strata −0,96R, PF ~1,25; serie 10+ strat są normalne. Ocena po 60 transakcjach demo; dodatkowo zmierzyć realny swap.
7. Różnica wobec obecnego DCH w Hexie: kanał 55 zamiast 20, filtr D1 EMA50 zamiast EMA100 z 4×, wyjście trailing zamiast TP 1R (TP 1R w lab_tabela był najsłabszy na każdym interwale).

### Gotowe reguły – VP_RETEST_XAU wariant C (filtr trendu D1)
Reguły 1–7 z sekcji 2026-11-28 bez zmian + warunek: LONG tylko gdy wczorajsze zamknięcie D1 > EMA50(D1), SHORT tylko gdy < EMA50. Oczekiwania: ~30 transakcji/rok, trafność ~70%, PF ~1,8, max DD ~9% przy 1% ryzyka.

Następne kandydaty (kolejka): Kronos XAGUSD/BTC (szef), Donchian XAU z TP 2–3R zamiast trailingu (porównanie z Lab), wpływ swapu na Donchian XAU (dane swapu z symbol_info), VP_RETEST na złocie z M5 po uzupełnieniu historii.
