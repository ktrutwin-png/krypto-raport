# Laboratorium – tabela stanu (demo / paper / virtual)

Aktualizacja: 2026-12-11 01:40 UTC

> **11.12** – konto Lab 5058971085 (trade_mode DEMO): saldo 4598,05 $, kapitał 4659,26 $; procesy: Londyn_XAU, Donchian_XAG, Dyw_XAU, GoldenFox ×2 (830258/830259 – handlują na koncie Lab, nie na osobnych, poprawka do wpisu 10.12), SPIDI A/B (własne konta). Dzień: GoldenFox 830259 4 zamknięcia +88,10 $ (9 tr., PF 1,24); Donchian_XAG nowy SHORT XAGUSD @ 44,021 (+61,20 $ otwarte). Razem Lab MT5: **−655,78 $** (343 tr., PF 0,89). Werdyktów brak.

> **10.12 – stan po decyzjach szefa z 09.12** (15:04 „połowę botów, te najgorsze wyłączyć”, 15:33 „zostawiamy tylko MT5 do stycznia”): na koncie Lab 5058971085 działają tylko **LAB_Londyn_XAU, LAB_Donchian_XAG, LAB_Dyw_XAU**; SPIDI A/B i GoldenFox ×2 na własnych kontach demo. Wiersze niżej oznaczone ⏸️ 09.12 są wyłączone przez szefa (nie werdykt Lab). Konto 10.12 01:25 UTC: saldo 4509,95 $, **0 otwartych pozycji** (wszystkie osierocone z Z076 zamknęły się 09.12 na SL/TP).

| Nazwa | Platforma | Magic / clientId | Start | Transakcje (zamkn.) | Wynik | PF | Status | Backtest (spr. PF, n) |
|---|---|---|---|---|---|---|---|---|
| LAB_Londyn_XAU | MT5 demo 5058971085 · XAUUSD M15 | 830201 | 2026-11-18 | 8 | +210,55 $ | 2,59 | ✅ działa (04.12 SHORT przed NFP – SL −58,86 $) | 2,19 (90) |
| LAB_Donchian_XAG | MT5 demo · XAGUSD H1 | 830202 | 2026-11-18 | 8 | +809,06 $ | 2,82 | ✅ działa – kandydat „Silver King” (10.12 19:00 SHORT @ 44,021, SL 45,408, TP 42,356 – otwarty +61,20 $) | 1,50 (94) |
| LAB_Kontra_FX_off | MT5 demo · EURUSD, USDJPY M15 | 830203 | 2026-11-18 | 0 | 0,00 $ | – | ⏸️ zawieszony 21.11 (0 transakcji, slot dla M8) | 1,32 / 1,36 |
| LAB_RSI2_FX | MT5 demo · USDJPY, GBPUSD M15 | 830204 | 2026-11-18 | 20 | +110,80 $ | 3,11 | ⏸️ wyłączony 09.12 przez szefa („połowa Lab” / „tylko MT5 do stycznia”) – poprzednio: ✅ działa – **werdykt 09.12 pozytywny** (20 tr., PF 3,11 → zostaje; 09.12 GBPUSD +12,48 $) | 1,37 / 1,10 |
| LAB_KR_RSI2_H4 | Kraken na sucho · BTC/EUR, XRP/EUR H4 | paper | 2026-11-18 | 7 | +120,83 € (gotówka 620,83 €; 03.12 SHORT BTC i XRP TP +39,13 / +38,94 €) | – | ❌ WYŁĄCZONY 4.12 (szef: wg testów; bt Kraken 2022–26 na 8 monetach H4: nauka −953 $, spr. −1603 $ przy 10 $ ryzyka) | 1,31 (9) / 1,60 (11) |
| LAB_IB_RSI2_AUD_off | IBKR paper · AUDUSD M15 | clientId 50 | 2026-11-18 | 0 | 0,00 $ | – | ⏸️ zawieszony 22.11 (0 transakcji w 4 dni, bez werdyktu – slot dla M9 Bot C) | 1,22 (237) |
| LAB_ET_Kontra_D1 | eToro DEMO · GBPUSD D1 | – | 2026-11-18 | 0 | 0,00 $ | – | ⏳ brak sygnału | 2,16 (7) |
| LAB_Luka_FX_off | MT5 demo · 4 pary H1 | 830205 | 2026-11-19 | 0 | 0,00 $ | – | ⏸️ zawieszony 24.11 (0 transakcji w 5 dni – bez werdyktu, slot dla M9 Bot B) | 1,87–4,97 |
| LAB_Kons_H1_off | MT5 demo · USDJPY, EURUSD H1 | 830206 | 2026-11-19 | 1 | −23,51 $ | 0,00 | ⏸️ zawieszony 23.11 (1 transakcja w 4 dni, sygnały blokował limit 30% – bez werdyktu, slot dla M9 Bot A) | 1,78 (68) / 1,69 (72) |
| LAB_NYFade_off | MT5 demo · XAU/EUR/GBP M15 | 830207 | 2026-11-19 | 0 | 0,00 $ | – | ⏸️ zawieszony 21.11 (0 transakcji – lot > limit 30%, slot dla M8) | 1,44 / 1,58 / 1,57 |
| LAB_M8_HexaTurbo | MT5 demo · aktywne warianty (niżej) + nowe szefa 06.12: H/T_XAU_M15_SL3, H/T_XAU_M15_BEZLIMIT | 830210–830229, 830238, 830255–830256 | 2026-11-20 | 265 (stan końcowy – 0 otwartych; 09.12 domknięte: SL3 −41,27/−41,36 $, BEZLIMIT +27,44/+27,34 $, H_XAG_M30 +33,40 $, T_JPY_H1 +1,46 $) | −1595,26 $ | ~0,66 | ⏸️ wyłączony 09.12 przez szefa („połowa Lab” / „tylko MT5 do stycznia”) – poprzednio: ✅ działa – stop_nowe: H/T_XAU_M30, M15_TP2, M15_TP3; otwierają HT_XAU_D1, H_XAG_M30, HT_XAG_H4/D1, HT_GBP_H4, T_JPY_H1, SL3, BEZLIMIT | patrz M8 |
| LAB_IB_M8_XAU | IBKR paper · XAUUSD H1/H4/D1 (Hexa, 1 oz) | clientId 51 | 2026-11-21 | 11 (04.12: 2 × H1 SL na NFP, D1 SHORT z 22.11 SL −213,86 $; otwarty H1 LONG @ 3788,48) | −490,83 $ | 0,18 | ⏸️ wyłączony 09.12 przez szefa („połowa Lab” / „tylko MT5 do stycznia”) – poprzednio: ✅ działa | patrz M8 |
| LAB_KR_M8_D1 | Kraken na sucho · BTC/ETH/XRP D1 (500 € wirt./para) | paper | 2026-11-21 | 4 (otwarte 6 SHORT-ów: BTC/ETH/XRP DCH od 05.12 + D15 na BE) | +13,27 € | 0,67 | ⏸️ wyłączony 09.12 przez szefa („połowa Lab” / „tylko MT5 do stycznia”) – poprzednio: ✅ działa | 1,02 / 1,09 / 1,18 |
| LAB_KR_M9_MemyC | Kraken na sucho · DOGE/SHIB/PEPE/BONK/WIF/FLOKI EUR H4, tylko LONG | paper | 2026-11-22 | 0 | 0,00 € | – | ⏸️ wyłączony 09.12 przez szefa („połowa Lab” / „tylko MT5 do stycznia”) – poprzednio: ✅ działa (Straż RAM 02.12 11:24 → podniesiony 03.12; BTC 52,9k pod EMA50 H4 59,0k → filtr blokuje) | 1,51 (35) |
| LAB_DEX_M9_SnajperA_off | DEX Solana na papierze · nowe tokeny 15–90 min (10 $/transakcja, 500 $ wirt.) | paper | 2026-11-23 | 29 (6 otwartych zamrożonych, wycena ~65 $) | −105,14 $ (kapitał 400,22 $, −20%) | 0,15 (3/29) | ❌ WYŁĄCZONY 25.11 (≥ 20 tr., PF < 0,9); wariant A2 odrzucony na sprawdzianie | replay 3 dni: PF 0,35 (44) |
| LAB_DEX_M9_FalaB | DEX Solana na papierze · memy ≥ 3 dni, płynność ≥ 250k, mc 5–200 mln, kupno po kapitulacji H1 (10 $/transakcja) | paper | 2026-11-24 | 12 (3 trafne; 0 otwartych) | −7,49 $ | 0,39 | ⏸️ wyłączony 09.12 przez szefa („połowa Lab” / „tylko MT5 do stycznia”) – poprzednio: ✅ działa | 1,99 (29) |
| LAB_ET_M8_XAU_D1 | eToro DEMO · GOLD D1 | poz. 3646949765 (zamknięta) | 2026-11-20 | 1 (SHORT @ 3563,87 → SL 3805,14, 06.12 23:12 UTC) | −169,25 $ | 0,00 | ⏳ brak pozycji – czeka na nowy sygnał DCH D1 (09.12: brak) | 2,32 (69) |
| LAB_Dyw_XAU | MT5 demo · XAUUSD H1 (dywergencja złoto–srebro) | 830230 | 2026-11-26 | 5 | +132,63 $ | 3,29 | ✅ działa | 1,15 (106), siatka 132/144 |
| LAB_KR_PAXG_LongBezSL | Kraken na sucho · PAXG/EUR H1, tylko LONG, bez SL (pomysł szefa 26.11) | paper | 2026-11-26 | 0 | 0,00 € | – | ❌ WYŁĄCZONY 5.12 (szef: złoto na Krakenie odrzucone – koszty) | bt H1: 233 tr., 90% traf. |
| LAB_IB_DCH_INDIA | IBKR paper · INDA DCH H1 (szef 26.11, Indie) | clientId 52 | 2026-11-27 | 0 | 0,00 $ | – | ⏸️ wyłączony 09.12 przez szefa („połowa Lab” / „tylko MT5 do stycznia”) – poprzednio: ✅ **wznowiony 02.12** (Gateway znów przyjmuje połączenia) | 611 tr., PF 1,84 |
| LAB_Dolar_XAU | MT5 demo · XAUUSD H1 (złoto mocno wbrew EURUSD → następny dzień za złotem) | 830231 | 2026-11-30 | 2 (04.12 LONG SL) | +20,05 $ | 1,43 | ⏸️ wyłączony 09.12 przez szefa („połowa Lab” / „tylko MT5 do stycznia”) – poprzednio: ✅ działa | 1,60 (56), siatka 24/27 |
| LAB_NR4_XAU | MT5 demo · XAUUSD H1 (najwęższy dzień z 4 → wybicie następnego dnia z trendem 20 d, SL druga strona dnia, TP 3R) | 830232 | 2026-12-01 | 0 | 0,00 $ | – | ⏸️ wyłączony 09.12 przez szefa („połowa Lab” / „tylko MT5 do stycznia”) – poprzednio: ✅ działa – sygnał 09.12 00:00 STRACONY (błąd owijki blokada_danych, naprawione 02:27) | 2,09 (73), nauka 1,53 (153) |
| LAB_Pullback_D1 | MT5 demo · XAUUSD + USDJPY H1 (trend D1 vs SMA50 + dokładnie 2 dni przeciw trendowi → wejście na 1. świecy dnia z trendem; XAU SL 1 / TP 3 ATRd, JPY SL 2 / TP 1 ATRd) | 830246 | 2026-12-02 | 2 (JPY +10,14 $; XAU SHORT SL 09.12 −111,80 $) | −101,66 $ | 0,09 | ⏸️ wyłączony 09.12 przez szefa („połowa Lab” / „tylko MT5 do stycznia”) – poprzednio: ✅ działa – pierwszy sygnał (test --raz ok; replay 6 mies.: XAU 17 syg. +19R PF 3,37, JPY 16 syg. −0,5R PF 0,90) | XAU 2,22 (54) / JPY 1,70 (58) |
| LAB_NFP_XAU | MT5 demo · XAUUSD M15 (30 min po NFP za ruchem, SL drugi koniec okna, TP 2R; dni z kalendarza) | 830265 | 2026-12-05 | 0 | 0,00 $ | – | ⏸️ wyłączony 09.12 przez szefa („połowa Lab” / „tylko MT5 do stycznia”) – poprzednio: ✅ działa – następny sygnał przy NFP w styczniu (test 04.12: LONG @ 3708,33) | 1,49 (14), nauka 1,65 (33), 8/9 war. |
| LAB_KR_FALA_D1 🌊 FALA KRYPTO | Kraken Futures na sucho · BTC/ETH/XRP/XLM/ALGO/ONDO/HBAR/PAXG D1 (EMA10/50 cross, SL 3 ATR, trailing 4 ATR, 10 $ ryzyka) | paper | 2026-12-05 | 0 (1 otwarta: LONG ALGO @ 0,13056 od 06.12) | 0,00 € | – | ⏸️ wyłączony 09.12 przez szefa („połowa Lab” / „tylko MT5 do stycznia”) – poprzednio: ✅ działa (szef 5.12) | bt Kraken: nauka 63 tr +60 $, spr. 2025–26 67 tr +556 $ |
| LAB_TOM_IDX | MT5 demo · US500 + USTEC M15 (LONG na otwarciu przedostatniego dnia handlowego miesiąca, SL 1 ATRd, TP 1,5 ATRd) | 830266 | 2026-12-06 | 0 | 0,00 $ | – | ⏸️ wyłączony 09.12 przez szefa („połowa Lab” / „tylko MT5 do stycznia”) – poprzednio: ✅ działa – następny sygnał 30.12.2026 (test: 29.09, 29.10, 27.11) | US500 1,30 (15) / USTEC 1,31 (15); kontrola spr 0,69–0,74 |
| LAB_BTCW_IDX | MT5 demo · US500 + US30 M15 (poniedziałek, 1. świeca: kierunek = znak zwrotu BTC pt→nd z Kraken D1; SL 0,5 / TP 0,5 ATRd) | 830267 | 2026-12-07 | 0 | 0,00 $ | – | ⏸️ wyłączony 09.12 przez szefa („połowa Lab” / „tylko MT5 do stycznia”) – poprzednio: ✅ działa – pierwsze wejście 14.12 (test: 15 sygnałów 31.08–07.12) | US500 2,28 (30) / US30 2,31 (30), nauka 1,43 / 1,36; kontrola LONG 1,28 |
| LAB_GoldenFox_XAU / _Klasyk | MT5 demo 5058971085 · XAUUSD | 830258 / 830259 | 2026-12-06 | 5 / 9 | −32,45 / +22,05 $ | 0,35 / 1,24 | ✅ działają (10.12: 830259 +88,10 $) | – |
| LUKA_PON_FX (kandydat) | MT5 demo · EURUSD/GBPUSD/USDJPY/AUDUSD H1 (fade luki weekendowej ≥ 1 ATR, TP = zamknięcie piątku, SL = luka) | (830268 zarezerwowany) | – | 0 | 0,00 $ | – | 💤 nie uruchomiony – przewaga tylko przy wejściu na otwarciu 1. świecy; czeka na zgodę szefa (obciążenie serwera, decyzja 09.12) | wej. 1. świeca: spr 1,75–7,4 (18–56), ×5 koszt ≥ 1,3; wej. 2. świeca H1 ❌; M5 (11.12, tylko 34 pon.): wej. 5–30 min po otwarciu EUR/JPY dalej ≥ 1,5, AUD/GBP < 1 |

Wyłączone na stałe: LAB_DEX_M9_SnajperA (25.11 – 29 tr., PF 0,15); warianty M8 H_XAU_M15 (02.12 – 30 tr., PF 0,87) i T_XAU_M15 (03.12 – 33 tr., PF 0,89). Zawieszone (bez lekcji, brak danych): Kontra_FX, NYFade, IB_RSI2_AUD (22.11), Kons_H1 (23.11), Luka_FX (24.11). Kolejka (nie wszedł – limit botów): LAB_Ekstremum_D1_off (noc 16).
Razem MT5 lab (10.12 01:25 UTC, przeglad.py): **−743,88 $** (339 tr., PF 0,87; dzień −53,52 $ – domknięcie osieroconych pozycji wyłączonych botów: Pullback_D1 −111,80 $, SL3 −82,63 $, POC_Sesje −26,48 $; plus BEZLIMIT +54,78 $, H_XAG_M30 +33,40 $, POC_Sesje1 +34,66 $, RSI2 +12,48 $). 0 otwartych pozycji Lab.
Poprzednio (09.12 01:25 UTC): **−677,88 $** (326 tr.; dzień −138,81 $ – GoldenFox 830258/830259 −80,24 $, POC_Sesje 830250/830251 −47,83 $, SL3 −16,91 $, RSI2 +12,48 $; M8 257 tr. −1605,26 $ PF 0,64; POC 14 tr. −157,72 $); konto: saldo 4672,87 $, kapitał 4593,46 $. 09.12: werdykt RSI2_FX pozytywny, naprawiona owijka blokada_danych (od 08.12 20:17 blokowała wszystkie zlecenia 7 botów XAU), SPIDI A/B na osobnych kontach demo – poza przeglad.py. Poprzednio: Razem MT5 lab (08.12 01:25 UTC, przeglad.py): **−539,07 $** (314 tr.; dzień −358,97 $ – piła złota 3750–3810 i spadek srebra 46,9 → 45,5; M8 256 tr. −1588,35 $ PF 0,64; POC 13 tr. −151,41 $); konto: saldo 4845,76 $, kapitał 4859,17 $. 08.12: werdyktów brak, INTRADAY_MOM (indeksy) odrzucony w backteście, aktywne 25 botów + zbieracz. Poprzednio: Razem MT5 lab (07.12 01:25 UTC, przeglad.py): **−180,10 $** (299 tr.; M8 245 tr. −1364,46 $ PF 0,68; POC 10 tr. −81,40 $; reszta +1156,18 $ PF 2,97); konto: saldo 5239,70 $, kapitał 5125,19 $. 07.12: SL złota D1 na 3 platformach (MT5 −236,11 / eToro −169,25 / IBKR 04.12 −213,86 $); nowy LAB_BTCW_IDX; aktywne 25 botów + zbieracz. Poprzednio: Razem MT5 lab (06.12 01:26 UTC, przeglad.py): **−12,87 $** – bez zmian od piątku (weekend); 06.12 nowy LAB_TOM_IDX (indeksy, poza złotem), aktywne 24 boty + zbieracz. Poprzednio (05.12 01:25 UTC, przeglad.py): **−12,87 $** (288 tr.; M8 237 tr. −1264,05 $ PF 0,68; POC 9 tr. −52,76 $; reszta +1156,18 $; konto: saldo 5406,93 $, kapitał 5331,96 $ – NFP 04.12). Poprzednio (04.12 01:25 UTC, przeglad.py): **+529,13 $** (263 tr.; M8 219 tr. −830,59 $ PF 0,75; POC szefa 7 tr. −42,42 $; reszta +1402,14 $); konto demo botów (trade_mode DEMO): saldo 6210,90 $, kapitał 5973,18 $; Hexa/Turbo/Indeksy – nietknięte. Aktywne: 18 botów + zbieracz memów (**instrukcja: max 10 – nadal do decyzji szefa**). 04.12: werdykt H_XAG_M30 pozytywny; nowy pomysł DZIEN_TYGODNIA odrzucony (to beta trendu złota, nie efekt dnia).

## M8 – Hexa i Turbo na M15/M30/H1/H4/D1, wszystkie platformy (backtest 20.11.2026)

Logika 1:1 z hexa_bot.py / hexa_turbo.py, zmienia się tylko interwał X i instrument: ASIA (wybicie zakresu Azji, tylko X ≤ H1, TP 1R), DCH (Donchian 20 na X + trend EMA100 z 4X, SL 2 ATR, TP 1R), D15 (Donchian 40 na X + trend EMA100 z 16X, SL 3 ATR, TP 2R, BE przy 1R). Hexa = filtr dolara na ASIA + max 3 pozycje; Turbo = bez filtra, max 5. Na H4/D1 nie ma ASIA → Hexa = Turbo. Wejście na otwarciu następnej świecy, tylko gdy cena nadal za poziomem. Koszty: MT5 spread świecy; IBKR 0,7× spread + 0,2 bp×2; eToro złoto 0,50 $, krypto 1% w każdą stronę; Kraken 0,75% w obie strony. Wynik w R (1R = odległość SL). **Nauka** = pierwsze 70% danych, **spr** = ostatnie 30%. Dane: MT5 M15 od 03.2025 (60k), M30 50k, H1 40k, H4 12k, D1 3000 świec; krypto Binance (proxy ceny) – BTC M15 2 lata, ETH/XRP M15 1 rok, D1 od 2018.

Format komórki: **PF spr (n)** · ΣR spr · maks. obsunięcie R | nauka PF. Hexa / Turbo, gdy się różnią.

| Platforma · instrument | M15 | M30 | H1 | H4 | D1 |
|---|---|---|---|---|---|
| MT5 · XAUUSD | **1,01 / 1,02** (915/977) · +4/+12R · DD 30/26 \| 1,06 | **1,28 / 1,26** (1039/1161) · +134/+139R · DD 20/24 \| 1,02 | **1,37 / 1,32** (838/984) · +135/+139R · DD 19/18 \| 0,95/0,93 | **1,59** (362) · +88R · DD 18 \| 0,98 | **2,35** (69) · +31R · DD 5 \| 1,66 |
| MT5 · XAGUSD | **1,04 / 1,04** (903/967) · +20R · DD 50/44 \| 0,95 | **1,14 / 1,13** (870/965) · +58R · DD 17 \| 0,86 | **1,11 / 1,06** (825/964) · +44/+30R \| 0,91/0,88 | **1,29** (223) · +30R · DD 13 \| 1,04 | **1,99** (58) · +21R · DD 4 \| 0,82 |
| MT5 · EURUSD | 0,99 / 1,00 (901/966) · −3/+1R \| 0,87 | 1,02 / 0,98 (906/988) \| 0,88 | 0,97 / 0,95 \| 0,92 | 1,00 (182) \| 1,03 | 0,95 (43) \| 1,11 |
| MT5 · GBPUSD | 0,94 / 0,94 ❌ | 0,97 / 0,94 \| 0,91 | 0,98 / 0,96 \| 0,90 | 1,03 (172) · +3R \| 0,91 | 0,50 ❌ |
| MT5 · USDJPY | 0,81 / 0,79 ❌ | 0,89 ❌ | 0,96 / 1,00 (679/911) \| 1,19/1,15 | 0,84 ❌ | 0,87 ❌ |
| MT5 · AUDUSD | 0,87 / 0,89 ❌ | 0,88 / 0,90 ❌ | 0,82 / 0,84 ❌ | 0,90 ❌ | 0,72 ❌ |
| IBKR · XAUUSD | 0,99 / 1,01 | **1,27 / 1,24** · +127/+131R | **1,35 / 1,30** · +130/+133R | **1,58** (362) · +87R | **2,34** (69) · +31R |
| IBKR · EURUSD | 0,90 ❌ | 0,95 / 0,91 | 0,92 / 0,89 ❌ | 0,99 (182) | 0,94 |
| IBKR · USDJPY | 0,73 ❌ | 0,84 ❌ | 0,93 / 0,97 | 0,83 ❌ | 0,86 ❌ |
| IBKR · AUDUSD | 0,81 ❌ | 0,85 ❌ | 0,82 ❌ | 0,89 ❌ | 0,71 ❌ |
| eToro · GOLD | 0,97 / 0,98 | **1,23 / 1,21** · +112R \| 0,89 | **1,31 / 1,26** · +117R \| 0,84 | **1,54** (362) · +83R \| 0,94 | **2,32** (69) · +31R · DD 5 \| 1,63 |
| eToro · BTC | 0,00 ❌ (koszt 2% ≫ SL) | 0,01 ❌ | 0,02 ❌ | 0,22 ❌ | 0,69 ❌ |
| Kraken · BTC | 0,03 ❌ | 0,09 ❌ | 0,21 ❌ | 0,60 ❌ | **1,02** (47) · +0,5R \| 1,06 |
| Kraken · ETH | 0,09 ❌ | 0,19 ❌ | 0,30 ❌ | 0,63 ❌ | **1,09** (42) · +2R \| 0,73 |
| Kraken · XRP | 0,12 ❌ | 0,29 ❌ | 0,32 ❌ | 0,77 ❌ | **1,18** (53) · +4R \| 0,38 |

**TP 1R / 1,5R / 2R / 3R i drugie wejście z własnym SL (złoto MT5, spr PF / ΣR):**

| Interwał · bot | baza (dziś) | TP 1R | TP 1,5R | TP 2R | TP 3R | baza + 2. wejście |
|---|---|---|---|---|---|---|
| M15 Hexa | 1,01 / +4 | 1,03 / +13 | 1,06 / +25 | 1,08 / +28 | 1,08 / +26 | 1,02 / +12 (DD 50) |
| M15 Turbo | 1,02 / +12 | 1,04 / +20 | 1,09 / +37 | 1,10 / +40 | 1,11 / +37 | 1,05 / +34 |
| M30 Hexa | 1,28 / +134 | 1,23 / +113 | 1,28 / +119 | 1,35 / +134 | **1,47 / +158** | 1,27 / +173 |
| M30 Turbo | 1,26 / +139 | 1,22 / +118 | 1,26 / +125 | 1,34 / +148 | **1,46 / +178** | 1,29 / +214 (TP3R+2.: 1,40 / +239) |
| H1 Hexa | 1,37 / +135 | 1,33 / +125 | 1,30 / +101 | 1,40 / +123 | **1,47 / +130** | 1,32 / +156 (TP3R+2.: 1,50 / +177) |
| H1 Turbo | 1,32 / +139 | 1,29 / +129 | 1,28 / +111 | 1,37 / +138 | **1,43 / +149** | 1,31 / +190 (TP3R+2.: 1,45 / +218) |
| H4 (Hexa=Turbo) | 1,59 / +88 | 1,45 / +76 | **1,80 / +97** | 1,79 / +93 | 2,00 / +86 | 1,62 / +130 (Turbo TP2R+2.: 1,82 / +164) |
| D1 (Hexa=Turbo) | 2,35 / +31 | 2,29 / +31 | 3,03 / +35 | 3,26 / +34 | **4,80 / +38** | 2,48 / +46 (Turbo TP2R+2.: 4,09 / +71) |

Wniosek TP: na każdym interwale TP 1R (obecne ustawienie DCH/ASIA od 10.11) daje najniższy PF; TP 2–3R podnosi PF i zwykle ΣR. Drugie wejście z własnym SL zwiększa ΣR o 30–80%, ale też obsunięcie (~1,5×). Zmiana w Hexie/Turbo tylko po „wdróż” szefa – na demo laboratorium testuje wariant HT_XAU_H4_TP2x2.

**Uwaga (uczciwie):** sprawdzian złota przypada na mocny trend 2026 – na nauce PF złota był ~1,0 (M30/H1 nawet < 1). Wynik zależy od reżimu rynku; werdykt dopiero po ~20 transakcjach na wariant na demo.

**Wyniki na demo (stan 03.12 01:27 UTC, MT5):** H_XAU_M15 32 tr. −70,03 $ PF 0,84 (wyłączony 02.12, 2 pozycje domknięte później); **T_XAU_M15 33 tr. −43,78 $ PF 0,89 → ❌ WYŁĄCZONY 03.12**; M15_TP2 / TP3 22 / 17 tr. −5,73 / +12,75 $ PF 0,97 / 1,11 (TP2 po werdykcie – zostaje); M30 H/T 17 / 18 tr. −48,63 / −28,97 $ PF 0,85 / 0,91; H1 H/T 6 / 9 tr. −79,44 / −150,50 $ PF 0,51 / 0,42; H4 / H4_TP2x2 bez zmian; HT_XAU_D1 SHORT otwarty −74,81 $; XAG M30 18 tr. +17,70 $ PF 1,05; JPY H1 16 tr. +4,49 $ PF 1,34. **Razem M8 MT5: 198 tr., −965,91 $, PF 0,69.**

**Wyniki na demo (stan 02.12 01:25 UTC, MT5):** H_XAU_M15 30 tr. −52,08 $ PF 0,87 → ❌ **WYŁĄCZONY 02.12**; T_XAU_M15 27 tr. −36,37 $ PF 0,90 (zostaje, na granicy); M15_TP2 / TP3 17 / 13 tr. +16,57 / +5,50 $ PF 1,13 / 1,06; M30 H/T 16 / 16 tr. −23,47 / −31,26 $ PF 0,92 / 0,90; H1 H/T 5 / 7 tr. −38,31 / −135,89 $ PF 0,68 / 0,38; H4 / H4_TP2x2 bez zmian (−279,87 / −190,95 $); XAG M30 16 tr. −32,70 $ PF 0,91; XAG H4 −81,33 $; GBP H4 3 tr. −21,62 $; JPY H1 12 tr. +1,96 $ PF 1,18. **Razem M8 MT5: 169 tr., −899,82 $, PF 0,69.** Wniosek: przewaga M15/M30 z backtestu (spr 1,01–1,28) nie przetrwała 2 tygodni na żywo – wszystkie warianty złota z ≥ 15 tr. mają PF 0,87–1,13.

**Wyniki na demo (stan 07.12 01:25 UTC, MT5, otwarcie tygodnia):** HT_XAU_D1 1 tr. −236,11 $ (SL luki @ 3804,70); H_XAU_M30 25 tr. −62,11 $ PF 0,87 i T_XAU_M30 27 tr. −16,48 $ PF 0,97 (stop_nowe, domknięte +38,60 $); M15_TP3 24 tr. +16,46 $ PF 1,06 (stop_nowe, +84,42 $); M15_TP2 29 tr. −50,97 $ (1 otw. na BE); H_XAG_M30 24 tr. −39,14 $ PF 0,92 (zostaje); T_JPY_H1 19 tr. −0,50 $ PF 0,97; nowe szefa 06.12: H/T_XAU_M15_SL3 (830229/830238) po 1 tr. −28,64 $, H/T_XAU_M15_BEZLIMIT (830255/830256) po 1 tr. −19,09 $. Razem M8 245 tr. −1364,46 $ PF 0,68.

**Wyniki na demo (stan 05.12 01:25 UTC, MT5, po NFP):** H_XAU_M30 24 tr. −100,71 $ PF 0,79 ❌; T_XAU_M30 26 tr. −55,08 $ PF 0,89 ❌; M15_TP2 29 tr. −50,97 $ PF 0,84 ❌; M15_TP3 23 tr. −67,96 $ PF 0,75 ❌ (wszystkie 4: stop_nowe 05.12, otwarte pozycje prowadzone do końca); H_XAG_M30 22 tr. −43,32 $ PF 0,91 (zostaje); T_JPY_H1 18 tr. +0,96 $ PF 1,06; HT_GBP_H4 6 tr. −21,60 $; HT_XAU_D1 SHORT otwarty −217,22 $ (SL 3804,70). Razem M8 237 tr. −1264,05 $ PF 0,68.

**Wyniki na demo (stan 04.12 01:25 UTC, MT5):**

| Wariant | Magic | Zamkn. | Wynik | PF | Werdykt |
|---|---|---|---|---|---|
| H_XAU_M15 / T_XAU_M15 | 830210 / 830211 | 32 / 33 | −70,03 / −43,78 $ | 0,84 / 0,89 | ❌ WYŁĄCZONE (02.12 / 03.12) |
| H_XAU_M15_TP2 / H_XAU_M15_TP3 | 830225 / 830228 | **25** / **21** | −1,03 / +6,27 $ | 1,00 / 1,03 | ✅ zostają (na granicy) |
| H_XAU_M30 / T_XAU_M30 | 830212 / 830213 | **21** / **23** (+1 otw. każdy) | −35,57 / +10,53 $ | 0,91 / 1,03 | ✅ zostają (H na granicy 0,9) |
| H_XAU_H1 / T_XAU_H1 | 830214 / 830215 | 6 / 10 | −79,44 / −124,22 $ | 0,51 / 0,52 | ⏳ |
| HT_XAU_H4 / HT_XAU_D1 / H4_TP2x2 | 830216 / 830217 / 830218 | 3 / 0 / 2 | −279,87 / – / −190,95 $ | 0,00 / – / 0,00 | ⏳ (D1 SHORT z 20.11 −168,74 $) |
| H_XAG_M30 | 830219 | **20** (+1 otw.) | +73,00 $ | **1,21** | ✅ **ZOSTAJE** (werdykt 04.12) |
| HT_XAG_H4 / HT_XAG_D1 | 830220 / 830221 | 2 / 0 | −81,33 $ / – | 0,00 | ⏳ |
| HT_GBP_H4 | 830222 | 4 (+1 otw.) | −17,23 $ | 0,20 | ⏳ |
| T_JPY_H1 | 830223 | 17 | +3,06 $ | 1,21 | ⏳ |
| **Razem M8 MT5** | | **219** | **−830,59 $** | 0,75 | 5 otwartych |

30.11: noc 29/30.11 SL na obu M15 (−23,20 $), T_XAU_M15 doszedł do 20 tr. → zostaje. 28.11: piątek 27.11 złoto ~3680 → 3620 → 3660: SL-e M15 (−22 $ ×2), ASIA LONG na M30/H1 (−54,50 $ ×3), XAG M30 −37,35 $; TP: M15_TP2 +46,19 $, TP3 +25,66 $ (trailing). IBKR H4 D15 SL −116,93 $. 27.11: noc z 26 na 27.11 dała 2 SL-e na M15. H_XAU_M15 jako pierwszy przekroczył 20 transakcji – zostaje bez zmian.

**Krok 4 – test „druga pozycja” (max 2 na rodzinę zamiast 1, złoto, sprawdzian 30%; ΣR/DD = zysk na jednostkę obsunięcia):**

| TF · bot · TP | MT5 1 poz. → 2 poz. (PF · ΣR · DD · ΣR/DD) | IBKR ΣR/DD | eToro ΣR/DD |
|---|---|---|---|
| M15 Hexa · baza | 1,01 · +4 · 30 · 0,12 → 1,02 · +12 · 50 · 0,25 | −0,11 → 0,05 | −0,44 → −0,25 |
| M15 Turbo · baza | 1,02 · +12 · 26 · 0,45 → 1,05 · +34 · 41 · 0,81 | 0,15 → 0,52 | −0,30 → 0,06 |
| M30 Hexa · baza | 1,28 · +134 · 20 · 6,62 → 1,27 · +173 · 30 · 5,79 ❌ | 6,10 → 5,10 ❌ | 4,74 → 3,73 ❌ |
| **M30 Turbo · baza** | 1,26 · +139 · 24 · 5,70 → **1,29 · +214 · 28 · 7,56** ✅ | 5,24 → **6,81** ✅ | 4,34 → **4,78** ✅ |
| H1 Hexa · baza | 1,37 · +135 · 19 · 7,20 → 1,32 · +156 · 31 · 5,04 ❌ | 6,73 → 4,67 ❌ | 5,62 → 3,78 ❌ |
| H1 Turbo · baza | 1,32 · +139 · 18 · 7,62 → 1,31 · +190 · 31 · 6,04 ❌ | 7,01 → 5,63 ❌ | 5,54 → 4,38 ❌ |
| H1 Hexa · TP 2R | 1,40 · +123 · 23 · 5,42 → 1,43 · +169 · 29 · 5,84 ≈ | 5,13 → 5,47 | 4,42 → 4,60 |

Wniosek kroku 4: druga pozycja zwykle podnosi ΣR o 30–55%, ale obsunięcie rośnie o 30–80% – w większości kombinacji poprawia tylko ryzyko, nie wynik. Wyraźnie lepiej (na wszystkich 3 platformach) tylko **Turbo M30 (TP bazowy)**; dla H_XAU_M15 (jedyny wariant z werdyktem) zysk +8R kosztem DD 30 → 50R – **nie dublujemy**. Dublowanie Turbo M30 – dopiero po werdykcie T_XAU_M30 (dziś 10 tr.).

Uwaga: 6 wariantów złota bierze ten sam sygnał DCH → jedna zła świeca (20.11 10:02) to 4 straty naraz. Warianty nie są niezależne – werdykt trzeba liczyć per interwał, nie sumować.

**Na demo od 20.11 (spr PF ≥ 0,95):**

| Wariant | Platforma | Magic / ID | spr PF (n) | Status |
|---|---|---|---|---|
| H_XAU_M15 / T_XAU_M15 | MT5 demo | 830210 / 830211 | 1,01 / 1,02 | 🆕 po 1 SHORT DCH |
| H_XAU_M30 / T_XAU_M30 | MT5 demo | 830212 / 830213 | 1,28 / 1,26 | 🆕 po 1 SHORT DCH |
| H_XAU_H1 / T_XAU_H1 | MT5 demo | 830214 / 830215 | 1,37 / 1,32 | 🆕 czeka na sygnał |
| HT_XAU_H4 | MT5 demo | 830216 | 1,59 | 🆕 SHORT DCH + D15 |
| HT_XAU_D1 | MT5 demo | 830217 | 2,35 | 🆕 SHORT DCH |
| HT_XAU_H4_TP2x2 (TP 2R + 2. wejście) | MT5 demo | 830218 | 1,82 | 🆕 SHORT DCH + D15 |
| H_XAG_M30 | MT5 demo | 830219 | 1,14 | 🆕 SHORT DCH |
| HT_XAG_H4 / HT_XAG_D1 | MT5 demo | 830220 / 830221 | 1,29 / 1,99 | 🆕 HT_XAG_H4 SHORT DCH; reszta odrzucona limitem 30% |
| HT_GBP_H4 | MT5 demo | 830222 | 1,03 | 🆕 sygnał odrzucony limitem 30% |
| T_JPY_H1 | MT5 demo | 830223 | 1,00 | 🆕 czeka |
| LAB_ET_M8_XAU_D1 | eToro DEMO · GOLD D1 | poz. 3646949765 | 2026-11-20 | 0 (1 otwarta SHORT @ 3563,87, −84,67 $ przy 3684,57) | 0,00 $ | – | ✅ SL 3805 / TP 3334 | 2,32 (69) |
| LAB_IB_M8_XAU: H1 / H4 / D1 | IBKR paper | clientId 51 | 1,35 / 1,58 / 2,34 | 🆕 21.11 działa; D1 DCH SHORT ponawiany, rynek zamknięty w weekend |
| LAB_KR_M8_D1: BTC / ETH / XRP D1 | Kraken paper | – | 1,02 / 1,09 / 1,18 (nauka 1,06 / 0,73 / 0,38) | 🆕 21.11 SHORT BTC (DCH), SHORT ETH (DCH + D15); uwaga: rollover 0,12%/dobę – backtest go nie liczył |


## Memy (M9) – stan 27.11.2026

**Stan M9 03.12:** zbieracz, FalaB i MemyC zatrzymała 02.12 11:14–11:24 Straż RAM (wolny RAM < 1 GB; jej wznowienie nie działa) – podniesione 03.12 02:28; baza 142,6k tokenów, 0 błędów; B 3 tr., −6,91 $, 0 kandydatów; C 0 tr. (BTC 58,9k pod EMA50 H4 60,3k).

**Stan M9 02.12:** zbieracz znów stał – po starcie 01.12 02:27 zrobił 1 cykl i zniknął (dziura ~24 h); podniesiony 02.12 02:26, cykle co ~3 min, 0 błędów, baza 136,9k tokenów; B 3 tr., −6,91 $, 0 kandydatów; C 0 tr. (BTC 59,7k pod EMA50 H4 60,4k – filtr blokuje; 01.12 przez 2 świece H4 był nad, bez sygnału).

**Stan M9 28.11:** zbieracz 95,7k tokenów (22,4k śledzonych, 810 martwych), cykle 3 min, 0 błędów; B 3 tr., −6,91 $, 0 otwartych, 12 kandydatów (GeckoTerminal 429 – bot ponawia); C 0 tr. (BTC 59,9k pod EMA50 H4 61,2k – filtr blokuje od 22.11).

**Krok 0 – zbieracz** `C:\Hexa\lab\memy\zbieracz.py` (cykl 3 min, darmowe API, tylko odczyt): GeckoTerminal new_pools + trending_pools (Solana), DexScreener profile/boosty/tokens, RugCheck (mint/freeze authority, top 10 z i bez puli, % zablokowanej płynności, ryzyka). Pierwsze 4 cykle: 165 tokenów, ~160 snapshotów/cykl, 0 błędów, 17 raportów RugCheck (2 z aktywnym mint+freeze authority). Autostart: START_WSZYSTKO („Memy – zbieracz M9”), test restartu ok.

**Bot C „Duże memy” – backtest** (Binance H1 06.2024–11.2026, 21,7k świec/mem, koszt 0,4% taker + 0,1% poślizg na stronę, tylko LONG, wyjście tylko SL/trailing, nauka 70% / spr 30%, stawka 50 $):

| Wariant (TF · wejście · SL/trailing ATR · filtr BTC) | Nauka n · PF · ΣR% | Sprawdzian n · PF · traf. · ΣR% · DD% | PF spr per mem (DOGE/SHIB/PEPE/BONK/WIF/FLOKI) |
|---|---|---|---|
| **H4 · EMA20/50 w górę + wol. 1,5× · 2/3 · tak** ✅ (na papier) | 75 · **1,82** · +217% | 35 · **1,51** · 29% · +58% · 69% | 5,23 / 0,86 / 1,93 / 1,11 / 1,17 / 2,72 |
| H4 · EMA20/50 + wol. · 2/2 · tak | 75 · 0,77 · −44% | 35 · 1,51 · 23% · +44% · 47% | (nauka < 1 – odpada) |
| H4 · EMA20/50 + wol. · 3/3 · tak | 75 · 1,65 · +191% | 35 · 1,35 · 29% · +45% · 76% | – |
| H4 · EMA20/50 + wol. · 2/3 · bez filtra | 81 · 1,63 · +188% | 42 · 1,30 · 26% · +41% · 79% | filtr BTC pomaga |
| H4 · EMA20/50 + wol. · 3/4 · tak | 75 · 1,24 | 35 · 0,94 ❌ | trailing 4 ATR za luźny |
| H4 · skok wolumenu 3× · 3/3 · tak | 140 · 1,52 | 74 · 0,69 ❌ | przeuczony |
| H1 · EMA20/50 + wol. (najlepszy) | 161 · 1,14 | 109 · 0,87 ❌ | – |
| H1/H4 · Donchian 20/24/48 (wszystkie 24) | 0,58–1,20 | **0,36–0,59** ❌ | koszty 1% w obie strony zjadają wybicia |

Wniosek: na memach z Krakena działa tylko wolny trend H4 z filtrem BTC; szybkie wybicia to dla nas maszynka do płacenia prowizji. Uczciwie: sprawdzian to tylko 35 transakcji, obsunięcie 69% stawki, a DOGE robi połowę wyniku.

| Bot | Status | Transakcje | Trafność | PF po kosztach | Śr. wynik | Maks. DD | Odrzuceni przez filtr / padli |
|---|---|---|---|---|---|---|---|
| A „Snajper z filtrem” (`LAB_DEX_M9_SnajperA`) – papier na żywo 23–25.11 | ❌ wyłączony 25.11 | 29 (+6 otw. zamrożonych) | 10% | **0,15** | −3,63 $ (−36%) | −21% kapitału | 582 kandydatów, weszło 35. Odrzuceni za bezpieczeństwo: 530, z nich **81% padło** (≥ −90% lub płynność < 1k) – ale z 35 przepuszczonych też padło **49%** (śr. obsunięcie od wejścia −74%). Odrzuty: LP < 90% 494, wolumen 309, sprzedający ≥ kupujący 148, top 10 > 30% 68, freeze 14, mint 8 |
| A – replay 24 h (22–23.11) | test silnika | 11 (+2 otw.) | 36% | 1,36 | +0,70 $ (+7%) | – | odrzuceni za bezpieczeństwo: 23% padło (≥ −90% lub płynność < 1k) vs 8% przepuszczonych |
| B „Fala” (`LAB_DEX_M9_FalaB`) – kupno po kapitulacji | ✅ papier od 24.11 | 3 | 0% | 0,00 | −2,30 $ (−23%) | −1,4% | 17 kandydatów, 3 sygnały (27.11) |
| C „Duże memy” (`LAB_KR_M9_MemyC`) | ✅ papier od 22.11 (27.11: BTC 60,6k pod EMA50 H4 61,4k – filtr blokuje) | 0 | – | – | – | – | – |

**Bot A – replay 24 h (22.11 01:00 → 23.11 01:30, te same reguły co bot):** 287 kandydatów (płynność ≥ 30k, wiek 15–90 min). Odrzuty (token może mieć kilka powodów): LP < 90% – 265, wolumen nie rośnie – 158, sprzedający ≥ kupujący – 72, top 10 > 30% – 30, freeze – 14, mint – 1. Wejść 13, zamkniętych 11: TRAIL 2 (+89%, +133%), SL 5 (−38…−45%), „brak danych” 4 (zbieracz przestał śledzić – wycena po ostatniej cenie, +6 $ netto). Uczciwie: 1 doba, 11 transakcji, a ~40% wyniku to wyceny bez danych – to tylko test, że silnik działa; werdykt przy ≥ 100 transakcjach na papierze. „Dev nie sprzedał wszystkiego” – nie mierzymy (brak darmowego źródła w zbieraczu), do dopracowania.

**Bot B – backtest 24.11** (`memy\m9b_bt.py`, `m9b_bt2.py`; 23 memy z bazy: wiek ≥ 3 dni, płynność ≥ 250k, świece H1 GeckoTerminal do 4000 h, 06–11.2026; koszty 1% swap w każdą stronę + poślizg + sieć; wejście na otwarciu następnej świecy; nauka 70% / spr 30%):

| Wariant | Nauka n · PF · ΣR% | Sprawdzian n · PF · traf. · ΣR% |
|---|---|---|
| Wybicie z planu: zamkn. > szczyt 24 h, wol. ≥ 3×, SL pod świecą, trailing 2 ATR | 313 · 0,85 · −230% | 94 · **0,21** ❌ · 15% · −423% |
| Najlepsze z 36 wybić (N 6, K 5, 2 ATR, SL zakres) | 229 · 0,70 | 75 · **0,36** ❌ · 19% |
| Wybicia z najlepszą nauką (N 24, K 5, 3 ATR) | 180 · 3,39 · +2434% | 54 · 0,19 ❌ (przeuczenie – kilka rakiet) |
| **Kapitulacja: świeca H1 −10%, wol. ≥ 3×, SL −35%, trailing 3 ATR** ✅ (na papier) | 65 · 10,6 · +4916% | 29 · **1,99** · 45% · +145% |
| Kapitulacja −10%, wol. 2×, SL −35%, 3 ATR | 102 · 6,35 | 34 · 1,44 · 41% |
| Kapitulacja −15%, wol. 3×, SL −25%, 3 ATR | 32 · 10,4 | 10 · 2,78 · 30% |
| Kapitulacja −10%, wol. 5×, SL −15/−25%, 3 ATR | 36 · 11,3 | 20–21 · 0,98–1,02 |
| Kapitulacja −25% (wszystkie) | 8 · 1,6–2,1 | 1 · 0,00 |

Wniosek: wybicie z wolumenem na memach DEX = moment wyjścia wcześniejszych kupujących; 36/36 wariantów przegrało na sprawdzianie. Odwrotna reguła (kupno paniki u memów, które mają ≥ 3 dni i dużą płynność) przeszła. **Uczciwie:** survivorship bias (w danych tylko tokeny, które przetrwały do dziś), 29 transakcji w sprawdzianie, nauka PF 10 to kilka odbić o setki procent; backtest kapitulacji nie miał filtra market cap (bot ma 5–200 mln). Werdykt przy ≥ 100 transakcjach na papierze.

**Bot A2 – próba ratunku (25.11, replay po 3 dobach danych zbieracza 22–25.11, te same wejścia co A, nauka 70% / sprawdzian 30% po czasie):** pomysł z lekcji 24.11 – 12 z 29 transakcji A na żywo było ≥ +40% nad wejściem i wróciło do SL.

| Wariant (TP połowa · trailing · stop na +3% po szczycie · SL) | Razem n · PF · wynik | Nauka n · PF | Sprawdzian n · PF |
|---|---|---|---|
| baza A (+100% · 30% · – · 35%) | 44 · 0,35 · −102 $ | 33 · 0,38 | 11 · **0,27** ❌ |
| +100% · 30% · po +40% · 35% | 44 · 0,31 · −89 $ | 33 · 0,33 | 11 · 0,27 ❌ |
| +60% · 25% · po +40% · 35% | 44 · 0,59 · −46 $ | 33 · 0,79 | 11 · 0,27 ❌ |
| +50% · 25% · po +30% · 35% | 44 · 0,65 · −36 $ | 33 · 0,80 | 11 · 0,33 ❌ |
| +60% · 25% · po +40% · 25% | 44 · 0,66 · −34 $ | 33 · 0,90 | 11 · 0,29 ❌ |
| +40% · 20% · po +25% · 20% | 45 · 0,84 · −13 $ | 33 · 1,10 | 12 · 0,44 ❌ |
| +40% · 20% · po +25% · 12% | 46 · 0,72 · −21 $ | 33 · 1,23 | 13 · 0,09 ❌ |
| +30% · 20% · po +20% · 20% | 45 · 0,76 · −18 $ | 33 · 0,95 | 12 · **0,49** ❌ |
| +30% · 15% · po +15% · 15% | 46 · 0,71 · −22 $ | 33 · 1,16 | 13 · 0,14 ❌ |
| +50% · 20% · po +20% · 15% | 46 · 0,57 · −34 $ | 33 · 0,95 | 13 · 0,04 ❌ |

Wniosek: ciaśniejsze wyjścia poprawiają naukę (PF do 1,23), ale sprawdzian 0,04–0,49 we wszystkich 10 wariantach – A2 nie idzie na papier. Snajper na tokenach 15–90 min nie ma przewagi przy kosztach ~2% w obie strony; filtr bezpieczeństwa odsiewa najgorsze (81% padłych), ale z przepuszczonych też pada prawie połowa.



## Noc 9 (26.11.2026) – nowe pomysły: SERIA i DYWERGENCJA złoto–srebro

Silnik `lab_silnik.backtest` bez zmian, dane MT5 (M15 od 01–04.2025, H1 od 03–06.2024), koszt = spread świecy, nauka 70% / sprawdzian 30%. „Siatka” = ile wariantów parametrów ma spr PF ≥ 1 (odporność, nie jeden szczęśliwy punkt). 1728 przebiegów.

- **SERIA** (kontra po dokładnie N = 4–6 świecach w jedną stronę o łącznym ruchu ≥ k ATR; SL za ekstremum + bufor, TP 38–62% ruchu, max 8/24 świece).
- **DYWERGENCJA** (w ostatnich 4/12/24 świecach jeden metal uciekł drugiemu o ≥ k ATR → maruder dogania lidera; SL/TP w ATR).

| Instrument · strategia · TF | Nauka PF (n) | Sprawdzian PF (n) · traf. | Siatka spr PF ≥ 1 | Decyzja |
|---|---|---|---|---|
| **XAUUSD · dywergencja · H1** (lb 4, k 3, SL 2,5 / TP 3 ATR, 48 h) | 1,38 (280) | **1,15 (106)** · 48% | **132/144** | ✅ na demo: `LAB_Dyw_XAU` (830230) |
| XAUUSD · dywergencja · M15 | 1,13 (535) | 1,13 (69) | 123/144 | kandydat (ten sam pomysł, H1 wystarczy) |
| **GBPUSD · seria · H1** (N 6, k 1,5, TP 0,618, 24 h) | 1,20 (118) | **1,47 (53)** | **62/72** | ✅ kandydat – czeka na wolny slot (10/10) |
| USDJPY · seria · M15 | 1,17 (217) | 1,37 (64) | 44/72 | kandydat słabszy |
| EURUSD · seria · H1 | 1,19 (159) | 1,21 (59) · ΣR −1,2 | 54/72 | ❌ ΣR ujemne |
| XAGUSD · dywergencja · M15 | 1,96 (300) | 1,61 (24) | 26/144 | ❌ jeden szczęśliwy punkt |
| XAGUSD · seria · M15 | 1,36 (161) | 1,48 (60) | 32/72 | ❌ ΣR +0,4 – nic |
| XAUUSD · seria · M15 / H1 | 1,70 / 1,71 | 0,84 / 0,90 | 45 / 24 z 72 | ❌ złoto w trendzie nie oddaje serii |
| US500 / US30 · seria | 0,99–1,25 | 0,79–1,07 | – | ❌ (i tak handel indeksami wyłączony na koncie botów) |
| AUDUSD / GBPUSD M15 · seria | 1,06–1,29 | 0,56–0,90 | – | ❌ |

Wniosek: przeciw serii działa tylko na wolniejszym forexie (GBP H1), na złocie w trendzie 2026 – nie. Dywergencja złoto–srebro to pierwszy pomysł z korelacji, który przechodzi na całej siatce (132/144) – mała przewaga (PF 1,15), ale stabilna.


## Noc 10 (27.11.2026) – nowe pomysły: TYDZIEŃ i NR7

Skrypt `C:\Hexa\lab\narzedzia\backtest_noc10.py`, wyniki `logi\backtest_runda10.json`. MT5 H1/D1 (od 03.2025), koszt = spread świecy, wyjście tylko SL/TP, nauka 70% / spr 30%.

- **TYDZIEŃ** – w czwartek 10:00 (czas serwera) wejście w kierunku ruchu tygodnia, jeśli od otwarcia poniedziałku ≥ k × ATR(D1); SL/TP w ATR(D1). 27 wariantów/instrument. Siatka spr ≥ 1: XAU 15/27, EUR 18/27, GBP 15/27, XAG 6/27, AUD 3/27, **JPY 0/27** → niestabilne, nauka ~1,0–1,1 → ❌ odrzucony.
- **NR7 (Crabel)** – dzień z najwęższym zakresem z 7 → następnego dnia H1 zamknięcie za zakresem ± 0,25 zakresu, SL po drugiej stronie, TP 1,5R. Siatka spr ≥ 1: **XAU 12/12, EUR 12/12, GBP 11/12, JPY 10/12, XAG 9/12, AUD 9/12** – najszersza stabilność z dotychczasowych pomysłów.

| NR7 (TP 1,5R, bufor 0,25) | Nauka PF (n) | Sprawdzian PF (n) · ΣR |
|---|---|---|
| XAUUSD | 1,23 (137) | 1,12 (56) · +3,9R |
| XAGUSD | 1,15 (131) | **1,52** (57) · +14,7R |
| USDJPY | 1,33 (136) | **1,43** (53) · +11,7R |
| EURUSD | 0,95 (118) | 1,13 (51) · +3,8R |
| GBPUSD | 0,77 (135) | 1,19 (56) · +6,0R |
| AUDUSD | 1,06 (125) | 1,02 (51) · +0,6R |

→ kandydat `LAB_NR7` (XAU + XAG + USDJPY, TP 1,5R; razem spr ~166 tr., +30R, nauka i spr ≥ 1 na każdym). **Nie uruchomiony** – 12 aktywnych botów (limit), czeka na slot razem z GBPUSD seria H1.

## Backtest noc 11 (28.11.2026, `narzedzia\backtest_noc11.py`, MT5 H1, koszt = spread, nauka 70% / spr 30%, wyjście tylko SL/TP)

| Pomysł | Instrumenty | Siatka spr PF ≥ 1 (n ≥ 20) | Najlepszy: nauka PF (n) → spr PF (n) | Werdykt |
|---|---|---|---|---|
| ORB_NY – wybicie świecy 13:00 UTC, SL druga strona, TP 1–3R | XAU / XAG / EUR / GBP / JPY / AUD | 4 / 6 / 3 / 3 / 0 / 0 z 12 | XAU 0,93 (1179) → 1,07 (517); nauka < 1 wszędzie poza JPY (1,13 → 0,89) | ❌ |
| OKRĄGŁE kontra – odbicie od pierwszego dotknięcia poziomu (XAU 50 $, XAG 1 $, JPY 1, FX 0,01) | j.w. | 2 / 0 / 0 / 0 / 1 / 0 z 12 | – | ❌ |
| **OKRĄGŁE kontynuacja** – przebicie poziomu w kierunku ruchu, SL 0,5 / TP 1,5 ATR | j.w. | **9** / 0 / 8 / 5 / 2 / 5 z 12 | **XAU 1,07 (621) → 1,10 (821)**, traf. 27%; EUR 0,91 → 1,15 | ⏳ kandydat XAU (słaba przewaga) – w kolejce na slot |

## Backtest noc 12 (29.11.2026, `narzedzia\backtest_noc12.py`, MT5 H1, koszt = spread, nauka 70% / spr 30%, wyjście tylko SL/TP)

| Pomysł | Instrument | Warianty spr PF ≥ 1 (n ≥ 15) | Najlepszy stabilny wariant | Nauka PF (n) | Spr PF (n) · ΣR | Werdykt |
|---|---|---|---|---|---|---|
| JUDAS – fałszywe wybicie zakresu Azji w Londynie, wejście przeciw | XAUUSD | 0/15 | – | 0,65–0,83 | 0,52–0,97 | ❌ (wybicie Azji na złocie jest prawdziwe – dlatego ASIA w Hexie działa) |
| JUDAS | XAGUSD | 3/15 | rr 2, 1 św. | 0,81 (212) | 1,03 (81) | ❌ |
| JUDAS | **EURUSD** | **15/15** | TP = druga strona zakresu, 2 św. | 1,07 (362) | **1,32 (137) · +19,5R** | ✅ kandydat (kolejka) |
| JUDAS | GBPUSD | 6/15 | rr 3, 1 św. | 1,07 (232) | 1,37 (87) · +22,5R | ⚠️ niestabilny |
| JUDAS | USDJPY / AUDUSD | 0/15 / 0/15 | – | ~0,95 | ~0,97 | ❌ |
| DOLAR_za – metal mocno wbrew EURUSD (|ret| > k × śr. zakres 20 dni), następny dzień w kierunku metalu | **XAUUSD** | **24/27** | k 1,0, SL 2 ATR H1, TP 4 ATR | **1,30 (124)** | **1,60 (56) · +18,8R** | ✅ kandydat nr 1 (kolejka) |
| DOLAR_za | XAGUSD | 9/27 | k 1,5, SL 2, TP 4 | 1,17 (57) | 1,35 (33) | ⚠️ za mało stabilny |
| DOLAR_kontra (przeciw metalowi) | XAU / XAG | 0/27 / 3/27 | – | < 1 | < 1 | ❌ |


## Backtest noc 15 (02.12.2026, `narzedzia\backtest_noc15.py`, MT5 H1, koszt = spread, nauka 70% / spr 30%)

- **PULLBACK_D1** (trend dzienny: zamknięcie vs SMA50 dni; dokładnie k = 2/3/4 dni zamkniętych przeciw trendowi → wejście na otwarciu następnego dnia z trendem; SL/TP w ATR dziennym, wyjście tylko SL/TP). 27 wariantów na instrument.
- **GODZINA** (sezonowość godzinowa: na nauce godziny UTC z |t| ≥ 2 dla średniego ruchu świecy; w sprawdzianie wejście na otwarciu tej godziny w kierunku średniej, wyjście po 1/2/3 świecach albo SL 1 ATR).

| Instrument · pomysł | Siatka (dodatnie w obu połowach) | Najlepszy: nauka PF (n) → spr PF (n) | Decyzja |
|---|---|---|---|
| **XAUUSD · PULLBACK_D1** | **17/27** (k = 2: 9/9) | k 2, SL 1 / TP 3 ATRd: 1,25 (122) → **2,22 (54)**, +37,9R | ✅ na demo `LAB_Pullback_D1` (830246) |
| **USDJPY · PULLBACK_D1** | 13/27 | k 2, SL 2 / TP 1 ATRd: 1,80 (112) → **1,70 (58)**, traf. 78% | ✅ ten sam bot (replay 6 mies. słabszy: PF 0,90) |
| XAGUSD / EURUSD / GBPUSD / AUDUSD · PULLBACK_D1 | 2 / 3 / 3 / 0 z 27 | – | ❌ |
| XAUUSD · GODZINA | 3/3 | godzina 01 serwera LONG, wyjście po 3 sw.: 1,18 (1222) → 1,62 (530) | ⚠️ kolejka – to pierwsza świeca po przerwie dziennej (spread realnie większy niż w danych) |
| FX · GODZINA | 3/3 (EUR, GBP, JPY, AUD) | t ≈ 10 dla godzin 00–01 serwera | ❌ artefakt rolloveru (spread o północy), nie przewaga |
| XAGUSD · GODZINA | 0/3 | spr PF 0,74–0,81 | ❌ |

## Backtest noc 16 (03.12.2026, `narzedzia\backtest_noc16.py`, MT5 H1, koszt = spread, nauka 70% / spr 30%, wyjście tylko SL/TP)

**EKSTREMUM_D1** – wczorajszy dzień o zakresie ≥ m·ATRd(14) zamknięty w górnych/dolnych q zakresu → wejście na otwarciu następnego dnia za ruchem („za”) albo przeciw („kontra”); SL slm·ATRd, TP tpm·ATRd. Siatka q {10%, 20%} × m {1,0; 1,5} × SL {1; 1,5} × TP {1; 2; 3}. „ok” = PF ≥ 1 w nauce i sprawdzianie (n spr ≥ 15).

| Instrument | za: ok / 24 | kontra: ok / 24 | Przykład (q, m, SL, TP): nauka PF (n) → spr PF (n), ΣR spr |
|---|---|---|---|
| XAUUSD | **24/24** ✅ | 0/24 ❌ | 10%, 1,0, 1, 3: 1,13 (146) → **1,80 (80)**, +39,9R · 20%, 1,0, 1, 2: 1,31 (282) → 1,74 (131), +51,8R |
| XAGUSD | **24/24** ✅ | 0/24 ❌ | 10%, 1,0, 1, 3: 1,64 (156) → **1,84 (70)**, +36,6R · 20%, 1,0, 1, 3: 1,41 (273) → 1,45 (118), +35,9R |
| EURUSD | 12/24 ⚠️ | 2/24 | 20%, 1,5, 1, 3: 1,35 (89) → 2,07 (38) |
| GBPUSD | 6/24 | 6/24 | – |
| USDJPY | 0/24 ❌ | 2/24 | – |
| AUDUSD | 4/24 | 3/24 | – |

Bot `LAB_Ekstremum_D1` (magic 830247, XAU+XAG, q 10%, m 1,0, SL 1 / TP 3 ATRd) – napisany, **nie wszedł na demo**: replay logiki bota na ~5 ostatnich mies. złota 18 sygnałów, −1,0R, PF 0,92 oraz brak wolnego slotu (18 aktywnych przy limicie 10). W kolejce jako `boty\LAB_Ekstremum_D1_off.py`.

