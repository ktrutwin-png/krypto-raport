# Laboratorium – dziennik (tylko demo / paper / virtual)

Zasady: co noc przegląd → wyłączenie słabych (PF < 0,9 po ~20 transakcjach albo −30% kapitału) → 1–3 nowe pomysły → backtest z kosztami (nauka 70% / sprawdzian 30%) → na demo idą te ze sprawdzianem PF ≥ 0,95.
Kod: `C:\Hexa\lab` (silnik `lab_silnik.py`, boty `boty\*.py`, start `START_LAB.ps1` + `lista.json`, logi `logi\`, stan `stan\`).

---

## 2026-11-18 (noc 1 – start laboratorium)

**Przegląd poprzednich dni:** brak – pierwsza noc, nic do wyłączenia.

**Budowa:**
- `C:\Hexa\lab` utworzony: wspólny silnik strategii (te same reguły w backteście i na żywo), bot MT5 (`lab_mt5.py`: przed każdym zleceniem login 5058971085 + tryb DEMO, magic 830200–830299, łączny depozyt lab ≤ 30% kapitału, konto hedging – pozycji Hexy/Turbo/Indeksów nie dotyka), Kraken na sucho (`lab_kraken.py`: 500 € wirtualne/bot, dźwignia do 10x, opłaty Kraken Pro), IBKR paper (`lab_ib.py`: clientId 50–59, konto „DU”, pary wolne od szybki/warianty, OCA TP+SL).
- Dopisany wpis „Laboratorium” do `START_WSZYSTKO.ps1` (wzorzec `Hexa\\lab\\boty`, start przez START_LAB.ps1) i do `roj_straz.py` (wzorzec `Hexa\lab\boty`); kopie `.bak_lab_20261118`; strażnik zrestartowany.
- Raport 22:00: `zbierz_dzis.py` liczy teraz osobno Laboratorium → pole `wiersz_laboratorium` („Laboratorium (demo)”, zysk/strata w €) w `zbierz_out.json` (kopia `zbierz_dzis.py.bak_20261118`, test uruchomienia ok).

**Backtest (runda 1, 1140 zestawów; MT5: M15 od 02–04.2025, H1 od 2024; Kraken 15m od 19.05.2026):**

| Pomysł | Rynek | Nauka PF (n) | Sprawdzian PF (n) | Decyzja |
|---|---|---|---|---|
| Londyn – wybicie z zakresu Azji, SL środek, TP 2R | XAUUSD M15 | 1,21 (209) | **2,19 (90)** | ✅ demo |
| Donchian 55 H1, SL 2,5 ATR / TP 3 ATR | XAGUSD H1 | 1,40 (240) | **1,50 (94)** | ✅ demo |
| Kontra – przeciw tłumowi po świecy ≥3×ATR, TP 61,8% | EURUSD / USDJPY M15 | 1,25 / 1,21 | **1,32 (77) / 1,36 (89)** | ✅ demo |
| RSI(2) + EMA200, SL 3 / TP 2 ATR | USDJPY / GBPUSD M15 | 1,10 / 0,93 | **1,37 (240) / 1,10 (252)** | ✅ demo |
| RSI(2) + EMA200 | AUDUSD M15 (IBKR) | 1,00 (563) | **1,22 (237)** | ✅ IBKR paper |
| Kontra na złocie | XAUUSD H1 | 1,66 | 0,59 | ❌ przeuczone |
| Donchian | US30 H1 | 1,19 | 0,51 | ❌ |
| Wszystko na krypto M15/H1 (opłaty 0,75%) | BTC/ETH/XRP | ≤ 0,97 | ≤ 0,55 | ❌ |

**Lekcje:**
- Krypto na Krakenie: krótkie TF są martwe – 0,75% kosztów w obie strony zjada każdą przewagę (kontra M15 na BTC: PF 0,00). Ratunek: wejścia LIMIT (maker, ~0,52%) i H4.
- Runda 3 (Kraken, maker, H4): RSI(2) + EMA200, SL 4 / TP 5 ATR – BTC nauka 1,61 → spr **1,31 (n9)**, XRP 2,46 → **1,60 (n11)**. Mała próba – puszczone odważnie, demo jest od nauki.
- Kontra D1 (pod eToro, zarządzane raz na noc): tylko GBPUSD przeszło (nauka 1,26 n16 → spr 2,16 n7). Reszta ≤ 0,54.
- Indeksy US500/US30 na koncie botów mają handel wyłączony (trade_mode 0) – pominięte.

**Uruchomione na demo (6 botów + 1 strategia eToro):** LAB_Londyn_XAU (830201), LAB_Donchian_XAG (830202), LAB_Kontra_FX (830203), LAB_RSI2_FX (830204), LAB_KR_RSI2_H4 (Kraken na sucho), LAB_IB_RSI2_AUD (IBKR paper, clientId 50). Ryzyko MT5: 0,4–0,5% kapitału na transakcję (lot liczony od SL).

**eToro (konto DEMO, odczyt `account=demo` potwierdzony):** strategia „Kontra D1” na GBPUSD – dziś brak sygnału (świeca 17.11: zakres 0,8×ATR < 1,8×ATR), 0 transakcji. Pozycje laboratorium zapisuję w `C:\Hexa\lab\etoro_pozycje.json` (pusto).

**Zablokowane (nie obchodzę):**
- IBKR: IB Gateway odpowiada bardzo wolno – połączenie trwa ~30 s, potem timeout na pozycjach/zleceniach/kwalifikacji kontraktu; bot `LAB_IB_RSI2_AUD` kończy się TimeoutError i sam ponawia co 60 s. Bot szybki_fx też milczy od 17.11 06:12. Gateway nie ruszałem – do sprawdzenia przez Inspektora/Mechanika.
- Dane akcji pod eToro (Stooq zwraca puste pliki, Twelve Data limit 8/min) – backtest „kontra tygodnia na akcjach” odłożony.

**Najlepszy na start (backtest):** LAB_Londyn_XAU – sprawdzian PF 2,19, +33 R na 90 transakcjach.

---

## 2026-11-19 (noc 2)

**Przegląd (od startu 18.11):**
- MT5 (konto demo 5058971085, trade_mode DEMO potwierdzony): **2 zamknięte, obie na plus, razem +514,13 $** – LAB_Londyn_XAU short złota, wyjście czasowe +219,38 $; LAB_Donchian_XAG short srebra +294,75 $ (TP). Otwarta: Donchian_XAG short 0,06 lot @ 45,221 (−88,80 $).
- Kraken na sucho: LAB_KR_RSI2_H4 trzyma SHORT XRP/EUR @ 0,91141 (100 € × 5); jeden błąd SSL Krakena 18.11 15:08 – bot sam wrócił, stan aktualny.
- IBKR paper: Gateway znów odpowiada – LAB_IB_RSI2_AUD połączony od 18.11 20:53 (konto DUR…), czeka na sygnał.
- eToro DEMO (odczyt `account: demo` potwierdzony): Kontra D1 GBPUSD – brak sygnału (świeca 18.11: zakres 1,03×ATR < 1,8×ATR). Pozycji lab: 0.
- LAB_RSI2_FX: 1 sygnał USDJPY odrzucony przez limit 30% depozytu (zajęte 1522 + 600 > 1611 $) – limit działa; depozyt srebra (Donchian) jest ciężki.
- **Wyłączone: nic** (za mało transakcji do oceny; próg ~20).

**Kreacja – runda 4 (2952 zestawy, świeże dane MT5, koszty: spread świecy; Kraken 0,52% maker):**

| Pomysł | Rynek | Nauka PF (n) | Sprawdzian PF (n) | Decyzja |
|---|---|---|---|---|
| **Luka poniedziałkowa** – po weekendzie gra na zamknięcie luki ≥0,6 ATR, TP 50% luki, SL 2× | EURUSD / GBPUSD / USDJPY / AUDUSD H1 | 2,07 / 3,36 / 1,40 / 1,16 | **4,97 (26) / 2,71 (22) / 99 (18) / 1,87 (27)** | ✅ demo `LAB_Luka_FX` 830205 |
| **Konsolidacja** – wybicie z 12 świec H1 ≤ 2× ATR50, SL pół pudełka, TP 3× | USDJPY / EURUSD H1 | 1,93 (98) / 1,30 (189) | **1,78 (68) / 1,69 (72)** | ✅ demo `LAB_Kons_H1` 830206 |
| **NY fade** – przeciw pierwszej godzinie Nowego Jorku (≥2,5 ATR), TP 61,8% | XAUUSD / EURUSD / GBPUSD M15 | 2,60 / 1,35 / 1,10 | **1,44 (30) / 1,58 (19) / 1,57 (18)** | ✅ demo `LAB_NYFade` 830207 |
| NY fade | USDJPY / AUDUSD / XAGUSD | 0,61 / 0,99 / 2,02 | 0,69 / 0,96 / 1,06 | ❌ pominięte |
| Konsolidacja M15 | wszystkie | ≤ 1,35 | ≤ 1,30, GBP/AUD/XAG/XAU < 0,9 | ❌ szum |
| Konsolidacja na krypto H1/H4 (Kraken) | BTC/ETH/XRP | ≤ 1,82 | ≤ 0,80 | ❌ opłaty znów zabijają |

**Lekcje:**
- Luka weekendowa na FX zamyka się częściej, niż się wydaje (spr. wr 85–100%), ale to profil „dużo małych wygranych, rzadka duża strata” (TP 0,5 / SL 2) – suma R na nauce bywała ujemna mimo PF > 1. Obserwować, czy jedna strata nie zjada miesiąca.
- Konsolidacja działa tylko przy bardzo ciasnym pudełku (kz 2,0); kz 3–4 to już szum – parametr wrażliwy, ryzyko przeuczenia.
- NY fade działa na złocie i EUR/GBP, nie na jenie – jen w otwarciu NY częściej kontynuuje ruch.
- Krypto na Krakenie: trzecia noc z rzędu potwierdza – krótkie TF i wybicia tracą na opłatach; zostaje tylko H4 RSI2 z wejściem maker.

**Uruchomione dziś:** LAB_Luka_FX (830205), LAB_Kons_H1 (830206), LAB_NYFade (830207) – ryzyko 0,4% na transakcję, test `--raz` ok, procesy żyją, logi bez błędów. Razem aktywnych: 9/10.

**Zablokowane / uwagi:** brak nowych blokad. Dane akcji pod eToro nadal niedostępne (odłożone).

**Najlepszy (na żywo):** LAB_Donchian_XAG +294,75 $ (1 zamknięta); w backteście nowych – LAB_Kons_H1 USDJPY (+40 R na 68 transakcjach sprawdzianu).

---

## 2026-11-20 (noc 3) – priorytet szefa: M8

**Przegląd (konto demo botów 5058971085, trade_mode DEMO potwierdzony):**
- MT5 lab: **4 zamknięte, razem +848,40 $** – Donchian_XAG +294,75 $ i +357,78 $ (2/2, TP), Londyn_XAU +219,38 $, Kons_H1 USDJPY −23,51 $ (pierwsza strata). Otwarta: Donchian_XAG SHORT srebra @ 42,542 (+92,75 $).
- **Problem nocy:** limit 30% depozytu laboratorium zatyka boty – Kontra_FX, RSI2_FX, NYFade i Kons_H1 (EURUSD) dostawały „limit laboratorium 30% – pomijam”. Powód: lot liczony od ryzyka 0,4–0,5% przy ciasnym SL daje duże loty (NYFade na złocie chciał 7373 $ depozytu). Lekcja: przy wielu botach na jednym koncie ryzyko trzeba liczyć też od depozytu, nie tylko od SL – do poprawy jutro (cap lota).
- Kraken na sucho: KR_RSI2_H4 żyje (stan 20.11 01:31), SHORT XRP bez zmian.
- IBKR paper: **IB Gateway nie słucha na 127.0.0.1:4002** (ConnectionRefused co minutę od 19.11 rano) – nie restartuję (zakaz), zgłoszone już przez Inspektora (Z032).
- eToro DEMO: Kontra D1 GBPUSD – brak sygnału.
- **Wyłączone: nic** (żaden bot nie ma ~20 transakcji).

**M8 – Hexa i Turbo na M15/M30/H1/H4/D1, wszystkie platformy (krok 1–3):**
- Napisany backtest `C:\Hexa\lab\m8\m8_bt.py` – 3 rodziny sygnałów 1:1 z hexa_bot.py/hexa_turbo.py (ASIA, DCH, D15) przeniesione na interwał X, koszty każdej platformy, nauka 70% / sprawdzian 30%. 150 przebiegów + 100 testów TP. Pełna tabela: `reports/lab_tabela.md` (sekcja M8).
- **Złoto to dom Hexy i Turby:** na każdym interwale sprawdzian PF ≥ 1 (MT5: M15 1,01 · M30 1,28 · H1 1,37 · H4 1,59 · D1 2,35), to samo na IBKR i eToro (inne koszty, prawie ten sam wynik). Srebro też na plus na wszystkich TF (1,04–1,99).
- **Forex słabo:** EURUSD ~1,0, GBPUSD tylko H4 (1,03), USDJPY tylko H1 Turbo (1,00), AUDUSD wszędzie < 0,9 ❌.
- **Krypto martwe na krótkich TF:** koszty 0,75% (Kraken) / 2% (eToro) są większe niż SL z ATR na M15–H4 → PF 0,0–0,6. Przeżywa tylko D1: Kraken BTC 1,02 (n47), ETH 1,09 (n42), XRP 1,18 (n53, ale nauka 0,38); eToro BTC D1 0,69 ❌.
- **TP (dodatkowe zadanie szefa):** TP 1R (obecny od 10.11) to najsłabszy wariant na każdym interwale; TP 2–3R podnosi PF (H1 Hexa 1,37 → 1,47, H4 1,59 → 1,80–2,00, D1 2,35 → 4,80). Drugie wejście z własnym SL: +30–80% ΣR, ale ~1,5× większe obsunięcie. Do decyzji szefa – w Hexie/Turbo nic nie zmieniam.
- **Uczciwie:** sprawdzian złota trafił na silny trend 2026, a na nauce złoto miało PF ~1,0 (M30/H1 < 1). To może być „reżim”, nie przewaga – rozstrzygnie demo.

**Uruchomione dziś (krok 2):** `LAB_M8_HexaTurbo` – jeden proces, 14 wariantów (magic 830210–830223, 0,01 lota jak oryginał, oryginalne Hexa 830083 / Turbo 830099 nietknięte), test `--raz` ok, proces żyje. Od razu weszło 12 pozycji SHORT (złoto i srebro wybijają dołem) – reszta odrzucona limitem 30%. eToro DEMO: `LAB_ET_M8_XAU_D1` – SHORT GOLD @ 3563,87, SL 3805, TP 3334 (500 $ × 5, poz. 3646949765, zapisane w etoro_pozycje.json). Aktywnych botów: 10/10.

**Zablokowane / czeka:** IBKR (Gateway nie działa) – warianty złota M30/H1/H4/D1 na IBKR czekają; Kraken BTC/ETH D1 – czekają na wolny slot (limit 10 botów).

**Najlepszy (na żywo):** LAB_Donchian_XAG +652,53 $ (2/2). W M8 najlepszy w backteście: Hexa/Turbo D1 na złocie (PF 2,35, DD 5R), a z największym zyskiem w R – M30/H1 na złocie (+134–139R na sprawdzianie).

---

## 2026-11-21 (noc 4) – M8 na wszystkich platformach

**Przegląd (konto demo botów 5058971085, trade_mode DEMO potwierdzony; Hexa/Turbo/Indeksy bez otwartych pozycji, nietknięte):**
- MT5 lab: **19 zamkniętych, razem +1148,58 $**. Gwiazda: LAB_Donchian_XAG 3/3 (+294,75 / +357,78 / +380,00 $ = +1032,53 $), znów SHORT srebra od 20.11. RSI2_FX pierwsza transakcja +16,20 $ (GBPUSD).
- **M8 na MT5 (pierwsza doba): 13 zamkniętych, −96,02 $, PF 0,68.** Straty prawie w całości z M15/M30 na złocie i M30 na srebrze – 20.11 o 10:02 jedna świeca wybiła 4 warianty naraz. H4/D1 jeszcze nic nie zamknęły, ale 7 pozycji H4/D1 jest na plusie (~+43 $ każda złota, +90 $ srebro H4). Za wcześnie na werdykt (próg ~20 transakcji na wariant).
- Kraken na sucho: KR_RSI2_H4 trzyma SHORT XRP; pojedynczy błąd SSL Krakena, bot sam wrócił.
- IBKR paper: **IB Gateway znów słucha na 4002 (od 20.11 22:16)** – LAB_IB_RSI2_AUD połączony (DUR…).
- eToro DEMO (`account: demo` w odpowiedzi): LAB_ET_M8_XAU_D1 SHORT GOLD @ 3563,87 → 3544,40, +13,66 $ (SL 3805 / TP 3334 bez zmian). Kontra D1 GBPUSD – brak sygnału.
- **Wyłączone (lekcja): nic.** **Zawieszone:** LAB_Kontra_FX i LAB_NYFade (pliki `_off`, aktywny=false) – 0 transakcji w 2–3 dni, bo lot z ryzyka % przy ciasnym SL przekraczał limit 30%; to nie werdykt o strategii, tylko oddanie slotów priorytetowi M8.

**M8 – dziś (krok 2 domknięty na wszystkich platformach):**
- 🆕 `LAB_IB_M8_XAU` – IBKR paper, clientId 51, XAUUSD (CMDTY/SMART, 1 oz = 0,01 lota): Hexa H1 / H4 / D1 (spr PF IBKR 1,35 / 1,58 / 2,34). Sygnały tym samym kodem m8_bt.py, świece MIDPOINT z IB, OCA TP/SL GTC, BE dla D15. Test `--raz`: kontrakt i 8 lat D1 pobrane; sygnał D1 DCH SHORT – zlecenie anulowane (sobota, rynek zamknięty) → dodałem ponawianie co 15 min tej samej świecy.
- 🆕 `LAB_KR_M8_D1` – Kraken na sucho, BTC/ETH/XRP D1 (500 € wirt./para, ryzyko 2%, max 5x). Sygnały na świecach Binance (potrzeba 2000+ dni do trendu 16×D1), wykonanie na cenach Krakena EUR. Od razu weszły: SHORT BTC (DCH), SHORT ETH (DCH + D15).
- MT5: poprawka w LAB_M8_HexaTurbo (kopia `.bak_20261121`): ostatnie 8% limitu 30% zarezerwowane dla wariantów bez pozycji – H1 (najlepszy PF w backteście) przez całą dobę nie dostał ani jednego wejścia, bo M15 zjadał limit. Logika sygnałów bez zmian.

**Lekcje:**
- Kilka wariantów tego samego bota na jednym instrumencie = jedna pozycja ×N, nie N niezależnych testów. Werdykt M8 liczę per interwał, a o łącznym ryzyku decyduje limit.
- Kraken margin pobiera rollover 0,02%/4 h (~0,12%/dobę) – na D1 z pozycjami trzymanymi tygodniami to może być więcej niż cała przewaga z backtestu (który liczył tylko 0,75% za wejście i wyjście). Paper to policzy – zobaczymy.
- Limit 30% przy wielu botach wymaga podziału, nie „kto pierwszy, ten lepszy”.

**Nowe pomysły:** dziś bez nowych strategii – noc w całości na M8 (priorytet szefa). Aktywne procesy: 10/10.

**Najlepszy:** LAB_Donchian_XAG +1032,53 $ (3/3). W M8 na żywo – na razie H4/D1 złota (otwarte na plusie), M15 najsłabszy (PF 0,73).

---

## 2026-11-22 (noc 5) – M8 przegląd, M9 ruszyło: zbieracz memów + Bot C

**Przegląd (konto demo botów 5058971085, trade_mode DEMO; Hexa/Turbo/Indeksy bez pozycji, nietknięte):** weekend – rynki zamknięte, MT5 bez nowych zamknięć. Lab MT5: 19 zamkniętych, +1148,58 $ (Donchian_XAG 3/3 +1032,53 $, znów SHORT srebra). M8 na MT5: 13 tr., −96 $, PF 0,68; otwarte H4/D1 złota po +43 $, srebro H4 +49/+41 $. IBKR M8 D1 SHORT czeka na otwarcie rynku (zlecenie PreSubmitted, ponawia co 15 min). Kraken: KR_RSI2_H4 zamknął SHORT XRP **+55,88 €** (TP) i otworzył SHORT BTC i XRP; KR_M8_D1 trzyma SHORT BTC/ETH. eToro DEMO (`account: demo` w odpowiedzi): GOLD SHORT +2,50 $. Wszystkie 10 procesów żyło, logi bez błędów.

**M8:** kroki 1–3 na bieżąco, do werdyktu (~20 transakcji na wariant) daleko – kroku 4 nie zaczynam.

**Wyłączone (lekcja): nic.** **Zawieszony:** LAB_IB_RSI2_AUD (plik `_off`, aktywny=false) – 0 transakcji w 4 dni, z czego półtora dnia Gateway nie działał; bez werdyktu, slot oddany M9.

**M9 – nowe:**
- 🆕 **KROK 0 – zbieracz** `C:\Hexa\lab\memy\zbieracz.py`: co 3 min GeckoTerminal (nowe i trendujące pule Solany), DexScreener (profile, boosty, ceny/płynność/wolumen/kupna-sprzedaże), RugCheck dla kandydatów bota A (10–180 min, płynność ≥ 10k) i B (≥ 3 dni, ≥ 250k). Tylko odczyt, 0 €, bez kluczy. Autostart w START_WSZYSTKO (kopia .bak), test restartu przeszedł (wykrycie → zabicie → BRAK → start → druga instancja sama się zamyka). Pierwsze cykle: 165 tokenów, 0 błędów. Do poprawy: „top 10 bez puli” nie zawsze odcina konto puli (np. PUMP 59,5%) – dopracuję przy bocie A.
- 🆕 **Bot C – backtest** 56 wariantów na DOGE/SHIB/PEPE/BONK/WIF/FLOKI (wszystkie są na Kraken EUR). Wybicia Donchiana i skoki wolumenu – PF sprawdzianu 0,3–0,75 ❌ (koszt 1% w obie strony > przewaga). Przeżył tylko **H4 EMA20/50 + wolumen 1,5×, filtr BTC, SL 2 ATR, trailing 3 ATR: nauka PF 1,82 (n75), sprawdzian PF 1,51 (n35)**. Puszczony na papier jako `LAB_KR_M9_MemyC` (50 € na transakcję, tylko LONG). Dziś BTC pod EMA50 H4 → filtr nie pozwala wejść – i dobrze.

**Lekcje:** na memach liczy się koszt, nie trafność – trafność zwycięzcy to 29%, zarabia kilka dużych trendów. Filtr BTC podnosi PF (1,30 → 1,51) i zmniejsza obsunięcie.

**Najlepszy:** LAB_Donchian_XAG +1032,53 $ (3/3). Aktywne procesy: 10/10 + zbieracz memów.

---

## 2026-11-23 (noc 6) – poniedziałkowe otwarcie boli M8, M9 Bot A ruszył

**Przegląd (konto demo botów 5058971085, trade_mode DEMO; Hexa/Turbo/Indeksy bez otwartych pozycji, nietknięte):** po otwarciu rynku złoto i srebro skoczyły w górę – SHORT-y laboratorium dostały po głowie. Lab MT5: **25 zamkniętych, +596,83 $** (było +1148,58 $). LAB_Donchian_XAG pierwszy SL: −377,70 $ (4 tr., +654,83 $, PF 2,73 – wciąż najlepszy). Konto botów: saldo 6103,64 $, kapitał 5828,39 $.
- **M8 MT5: 18 zamkniętych, −270,07 $, PF 0,43.** Nowe straty z nocy: M15 Turbo −34,54, M30 Hexa/Turbo −44,06/−44,06, XAG M30 −48,29, JPY H1 −3,10. H1 złota wciąż 0 zamknięć; 5 SHORT-ów H4/D1 złota po −47 $, XAG H4 −15/−24 $. Maks. 5 transakcji na wariant – do progu ~20 daleko, kroku 4 nie ruszam. Obraz na razie zgodny z backtestem: M15/M30 najsłabsze.
- **IBKR paper:** D1 SHORT XAUUSD wreszcie wypełniony (22.11 23:01 @ 3575,81, OCA TP/SL).
- **Kraken na sucho:** KR_RSI2_H4 SHORT BTC i XRP otwarte (kapitał 551,78 €), KR_M8_D1 SHORT BTC/ETH otwarte, MemyC – filtr BTC blokuje (BTC pod EMA50 H4).
- **eToro DEMO** (`account: demo` w odpowiedzi): LAB_ET_M8_XAU_D1 GOLD SHORT −37,94 $ (SL 3805 / TP 3334), wiersz w arkuszu Transakcje jest (128). Brak nowych otwarć → brak nowych wierszy.

**Wyłączone (lekcja): nic** (żaden bot nie ma ~20 transakcji ani −30% kapitału). **Zawieszony:** LAB_Kons_H1 (plik `_off`, aktywny=false, bez otwartych pozycji) – 1 transakcja w 4 dni, od 19.11 sygnały blokował limit 30%; bez werdyktu, slot oddany M9 Bot A.

**M9 – nowe:**
- 🆕 **`LAB_DEX_M9_SnajperA`** (Bot A, papier): kandydaci z memy.sqlite (tylko odczyt), filtr: wiek 15–90 min, płynność ≥ 30k, LP ≥ 90% zablokowana/spalona, mint i freeze odebrane, top 10 bez puli ≤ 30%, nie „rugged”, kupujący > sprzedający 5 min, rosnący wolumen 5 min. Wejście po cenie NASTĘPNEGO odczytu (realne opóźnienie), 10 $, koszty 1% + poślizg 2×wartość/płynność + 0,01 $ sieci w każdą stronę. Wyjście: +100% połowa, reszta trailing −30%, SL −35%, rug (płynność < 1k / zniknięcie > 2 h) = wyjście po tym, co się da. Ceny otwartych pozycji bot bierze sam z DexScreener. Test `--raz` ok, proces działa.
- **Replay na 24 h zebranych danych** (te same reguły): 287 kandydatów → 13 wejść, 11 zamkniętych, 36% trafnych, **+7,73 $, PF 1,36**; czysto: 5 × SL (≈ −20 $) i 2 × trailing (+89%, +133%) – klasyka memów, zarabiają pojedyncze strzały. 4 zamknięcia to „brak danych” (patrz niżej) – wynik traktuję jako test silnika, nie dowód.
- **Dowód filtra (wstępny):** odrzuceni za bezpieczeństwo – 23% padło (−90% albo płynność < 1k) w ~0,5 h obserwacji; przepuszczeni – 8% w ~3,8 h.
- 🔧 **Zbieracz – poprawka** (kopia `zbieracz.py.bak_20261123`): nowy status „mały” (po 15 min płynność < 5k i nigdy ≥ 10k → nie śledzimy). Lekcja: ~670 nowych tokenów/h przy limicie 450 śledzonych oznaczało, że każdy token był odświeżany tylko ~40 min od odkrycia – kandydaci bota A i obserwacja „czy padł” urywały się w połowie. Po restarcie od razu 189 tokenów „małych”, 0 błędów.

**Lekcje:**
- Weekendowa luka na złocie/srebrze uderza we wszystkie SHORT-y naraz – 6 wariantów M8 + Donchian_XAG to w praktyce jedna duża pozycja kierunkowa. Przy werdykcie M8 trzeba to liczyć jako jedno zdarzenie.
- Zbieracz z limitem musi mieć priorytet „ważne tokeny”, a nie „najnowsze” – inaczej mierzymy tylko pierwsze 40 minut życia memów.

**Nowe pomysły:** brak nowych strategii poza M9 Bot A – noc na M8 + M9 (priorytet szefa). Następny przebieg M9: Bot B „Fala” (tokeny ≥ 3 dni, płynność ≥ 250k).

**Najlepszy:** LAB_Donchian_XAG +654,83 $ (4 tr., PF 2,73). Aktywne procesy: 10/10 + zbieracz memów.

---

## 2026-11-24 (noc 7) – M8 bez werdyktu, M9 Bot B: wybicia odrzucone, gra „przeciw tłumowi”

**Przegląd (konto demo botów 5058971085, trade_mode DEMO; Hexa/Turbo/Indeksy bez otwartych pozycji, nietknięte):** saldo 5904,43 $, kapitał 5710,35 $. Lab MT5: **44 zamknięte, +311,81 $** (było +596,83 $). Donchian_XAG bez zmian (4 tr., +654,83 $, PF 2,73), RSI2_FX 6 tr. +26,48 $ (PF 3,28), Londyn_XAU 1 tr. +219,38 $.
- **M8 MT5: 32 zamknięte, −565,37 $, PF 0,43.** Obraz się odwrócił: M15 złota teraz na plusie (Hexa 7 tr. +34,98 $ PF 1,35, Turbo 5 tr. +22,02 $ PF 1,26), M30 ~0 (−10,85/−10,57 $, PF 0,89), a najwięcej straciły H4 (HT_XAU_H4 i H4_TP2x2 po 2 tr. −190,9 $ – SHORT-y sprzed weekendu wybite w poniedziałek) i srebro (XAG M30 −94,34, XAG H4 −81,39 $). H1: 1 tr. (Turbo −42,60 $). Otwarte: D1 złota SHORT −98,75 $, XAG H4 SHORT −94,50 $, GBP H4 2× ~0. Maks. 7 transakcji na wariant (próg ~20) → **werdyktu i kroku 4 jeszcze nie ma**.
- **IBKR paper:** D1 SHORT XAUUSD @ 3575,81 nadal otwarty (złoto ~3668 → ok. −92 $ na 1 oz). W logu 2 timeouty połączenia 23.11 po południu, bot sam wstał 16:28 (konto DUR…, paper).
- **Kraken na sucho:** KR_M8_D1 – ETH DCH SHORT zamknięty SL **−10,85 €** (23.11 14:27); otwarte BTC DCH i ETH D15 SHORT. KR_RSI2_H4 kapitał 550,58 € (rollover zjada ~0,6 €/dobę). MemyC – BTC 61 271 pod EMA50 H4 62 777 → filtr blokuje, 0 transakcji.
- **eToro DEMO** (`"account":"demo"` w odpowiedzi): LAB_ET_M8_XAU_D1 GOLD SHORT −73,28 $ (SL 3805 / TP 3334). Brak nowych otwarć i zamknięć → arkusz bez zmian.
- **M9 Bot A na żywo:** 13 zamkniętych, **0 trafnych, −53,44 $** (kapitał 443,55 $ z 500), wszystkie wyjścia SL −35…−44%. 7 z 13 było w trakcie +40…+65% nad wejściem (BONER +65%, ChristmASS +60%, HUANG +49%, JENSEN +47%) i wróciło do SL – TP dopiero przy +100% to za daleko na memy po pierwszej fali. Do progu (≥ 20 tr. na wyłączenie, ≥ 100 na werdykt M9) jeszcze nie – bot zostaje; kandydat na wariant „BE po +40%”.

**Wyłączone (lekcja): nic** (żaden bot nie ma ~20 transakcji ani −30% kapitału). **Zawieszony:** LAB_Luka_FX (plik `_off`, aktywny=false, bez otwartych pozycji) – 0 transakcji od 19.11, bez werdyktu; slot oddany M9 Bot B.

**M9 Bot B „Fala” – backtest** (`memy\m9b_bt.py`): 23 memy z bazy zbieracza (wiek ≥ 3 dni, płynność ≥ 250k; bez WETH/ZEC/ORCA), świece H1 z darmowego GeckoTerminal (do 4000 h, 06–11.2026), koszty 1% swap w każdą stronę + poślizg 2×(10 $/płynność) + sieć, wejście na otwarciu następnej świecy, nauka 70% / spr 30%.
- **Wybicie z planu** (zamknięcie > szczyt N h, wolumen ≥ K × śr. 24 h, SL pod dołkiem wybicia, trailing 2–3 ATR): 36 wariantów (N 1/6/24 × K 2/3/5 × ATR 2/3 × SL świeca/zakres) – **sprawdzian PF 0,10–0,36 ❌ we wszystkich**, trafność 11–21%. Nauka bywała świetna (PF do 3,4), ale to kilka rakiet z wczesnego życia tokenów – klasyczne przeuczenie.
- **Odwrotnie – kupno po kapitulacji** (`m9b_bt2.py`): świeca H1 −10% przy wolumenie ≥ 3× średniej, SL −35%, trailing 3 ATR: **nauka n65 PF 10,6, sprawdzian n29 PF 1,99, trafność 45%, ΣR +145%**. Sąsiedzi też trzymają (K 2/3, SL 25/35%, spadek 10/15%: spr PF 1,44–2,78), trailing 2 ATR i spadek 25% – słabo.
- 🆕 **`LAB_DEX_M9_FalaB`** na papierze (10 $/transakcja, 500 $ wirt.): co godzinę skan kandydatów z bazy (wiek ≥ 3 dni, płynność ≥ 250k, market cap 5–200 mln), sygnał „kapitulacja”, wejście po cenie następnego odczytu DexScreener, stop co 5 min. Test `--raz` ok (12 kandydatów, 0 sygnałów), proces działa.
- **Uczciwie:** to backtest na tokenach, które PRZEŻYŁY do dziś (survivorship bias – kupowanie dołków u ocalałych zawsze wygląda dobrze), tylko 29 transakcji w sprawdzianie, a w backteście kapitulacji nie było filtra market cap (bot go ma). Papier pokaże, ile z tego jest prawdą.

**Lekcje:**
- Na memach DEX wybicie z wolumenem to moment, w którym wcześni sprzedają późnym – po kosztach 2% w obie strony to maszynka do strat (zgodne z Botem C na Krakenie: wybicia Donchiana też odpadły).
- Bot A: SL −35% przy TP +100% na tokenach 15–90 min to za mało miejsca na zyski, a za dużo na straty – przy werdykcie trzeba sprawdzić wcześniejsze zabezpieczenie zysku.
- M8: przez weekendową lukę złota/srebra jedno zdarzenie dało ~−560 $ na H4/D1/XAG – przy werdykcie liczę je jako jedną stratę kierunkową, nie 6 niezależnych.

**Nowe pomysły:** poza M9 Bot B – brak (noc na M8 + M9, priorytet szefa).

**Najlepszy:** LAB_Donchian_XAG +654,83 $ (4 tr., PF 2,73). Aktywne procesy: 10/10 + zbieracz memów.

---

## 2026-11-25 (noc 8) – M8 odrabia, M9 Bot A wyłączony (A2 też nie przeszedł)

**Przegląd (konto demo botów 5058971085, trade_mode DEMO; Hexa 830083 i Turbo 830099 po 1 otwartej, nietknięte):** saldo 6171,13 $, kapitał 6639,94 $. Lab MT5: **55 zamkniętych, +445,31 $** (było +311,81 $). Donchian_XAG bez zmian (4 tr., +654,83 $, PF 2,73), Londyn_XAU 2 tr. +183,11 $ (24.11 SL −36,27 $), RSI2_FX 7 tr. +42,14 $ (PF 4,63).
- **M8 MT5: 45 zamkniętych, −433,56 $, PF 0,60** (było 0,43). M15 złota: Hexa 10 tr. +17,90 $ (PF 1,13), Turbo 8 tr. +4,71 $; nowe M15_TP2/TP3 – 3 i 2 tr., +3,68 / +18,62 $; M30 złota Hexa/Turbo po 5 tr. +18,65 / +19,10 $ (PF 1,2); XAG M30 5 tr. +25,21 $ (PF 1,27); T_JPY_H1 5 tr. −2,65 $. Cała strata to dalej jedno zdarzenie 23.11 (H4 / H4_TP2x2 / XAG H4 / T_H1). Złoto zeszło w nocy do ~3555 → 10 otwartych SHORT-ów ok. **+405 $** niezrealizowane (M15 i XAG M30 ze stopem na BE). Maks. 10 tr./wariant – bez werdyktu.
- **IBKR paper (DUR…):** D1 SHORT @ 3575,81 + nowy H1 SHORT @ 3567,53 (24.11 16:00, SL 3607,53 / TP 3527,53) – obie na plusie.
- **Kraken na sucho:** KR_M8_D1 bez zmian (otwarte SHORT BTC DCH, ETH D15); KR_RSI2_H4 kapitał 549,38 € (2 SHORT-y od 21.11); MemyC 0 tr. – BTC 59,8k pod EMA50 H4 62,2k.
- **eToro DEMO** (`"account":"demo"` w odpowiedzi): LAB_ET_M8_XAU_D1 GOLD SHORT **+6,31 $** (SL 3805 / TP 3334). Brak otwarć i zamknięć → arkusz bez zmian.

**Wyłączone (lekcja): `LAB_DEX_M9_SnajperA`** – 29 transakcji, 3 trafne, **PF 0,15, −105,14 $** (kapitał 400 z 500 = −20%), 26 × SL −35…−44%. Plik `_off`, aktywny=false, 6 otwartych pozycji papierowych zamrożonych po ostatniej wycenie (~65 $). Lekcja: memy w 15–90 min życia po „przeżyciu pierwszej fali” to wciąż rynek, na którym wcześni sprzedają późnym – nawet przepuszczone przez filtr padają w 49% (śr. −74% od wejścia), a koszty ~2% w obie strony zjadają resztę. Filtr bezpieczeństwa działa (odrzuceni: 81% padło), ale nie daje przewagi, tylko mniejszą stratę.

**Nowy pomysł (przetestowany, odrzucony): A2 – zabezpieczenie zysku.** Lekcja z 24.11: 12/29 transakcji A było ≥ +40% i wróciło do SL. Replay 3 dób (te same wejścia, 44–46 tr.), 10 wariantów: stop na +3% po szczycie +15…+40%, TP połowy +30…+60%, trailing 15–30%, SL 12–35%. Nauka do PF 1,23, ale **sprawdzian (ostatnie 30% czasu) PF 0,04–0,49 we wszystkich** → nie idzie na papier. Szczegóły w lab_tabela.md (Memy).

**Karta M9 (lab_tabela.md):** A wyłączony; B 1 tr. (ANSEM −45%, trailing), 1 otwarta; C 0 tr. Do werdyktów B (≥ 100) i C (≥ 30) daleko.

**Lekcje:**
- Ciaśniejsze wyjścia na memach poprawiają tylko naukę – na nowych danych znika wszystko. Przy 2% kosztów i 50% zgonów tokenów sam timing wyjścia nie robi przewagi.
- M8: bez weekendowej luki M15/M30 złota i M30 srebra są na plusie – zgodne z backtestem (PF 1,0–1,3); werdykt nadal przy ~20 tr.

**Najlepszy:** LAB_Donchian_XAG +654,83 $ (4 tr., PF 2,73). Aktywne procesy: 9/10 + zbieracz memów (wolny slot po Bocie A).


---

## 2026-11-26 (noc 9) – M8 prawie odrobione, M15 złota blisko werdyktu; nowy LAB_Dyw_XAU

**Przegląd (konto demo botów 5058971085, trade_mode DEMO; Hexa 830083 i Turbo 830099 bez otwartych pozycji, nietknięte):** saldo 6788,00 $, kapitał 6794,07 $. Lab MT5: **106 zamkniętych, +858,15 $** (było +445,31 $). Donchian_XAG 5 tr. +729,68 $ (PF 2,93), Londyn_XAU 3 tr. +249,75 $ (PF 7,89), RSI2_FX 9 tr. +30,54 $ (PF 2,32).
- **M8 MT5: 88 zamkniętych, −128,31 $** (rdzeń 830210–830223: 81 tr., −193,50 $, PF 0,88; było 0,60). Złoto M15: Hexa 18 tr. +80,83 $ (PF 1,35), Turbo 15 tr. +96,63 $ (PF 1,53), TP2/TP3 7/4 tr. +23,98/+41,21 $; M30 Hexa/Turbo po 10 tr. +48 $ (PF 1,28); XAG M30 9 tr. +78,37 $ (PF 1,44); H1 Hexa +31,44 $ / Turbo −11,60 $; H4 −279,87 $ i H4_TP2x2 −190,95 $ (23.11 luka + 25.11 SL, gdy złoto odbiło z 3467 do 3576). Maks. 18 tr./wariant – werdykt przy następnym przeglądzie.
- **IBKR paper (DUR…):** 6 zamkniętych, −18,40 $ – H1 3 × TP (+40,02/+39,81/+31,58), 2 × SL (−0,97/−50,75), H4 SL −78,09.
- **Kraken na sucho:** KR_M8_D1 bez zmian; KR_RSI2_H4 zamknął oba SHORT-y czasem (BTC −1,20 €, XRP −6,00 €), kapitał 548,68 €; MemyC 0 tr. (BTC 60,5k pod EMA50 H4 61,6k).
- **eToro DEMO** (`"account":"demo"` w odpowiedzi): LAB_ET_M8_XAU_D1 GOLD SHORT **+32,42 $** (SL 3805 / TP 3334). Brak otwarć/zamknięć → arkusz bez zmian.
- **M9:** zbieracz 63,6k tokenów, 0 błędów; FalaB 2 tr. −6,13 $, 1 otwarta (GeckoTerminal 429 – bot ponawia z przerwą); C bez sygnału.

**Wyłączone (lekcja): nic** – żaden aktywny bot nie ma ~20 transakcji z PF < 0,9 ani −30% kapitału.

**Nowe pomysły (1728 przebiegów, `narzedzia\backtest_noc9.py`, wyniki `logi\backtest_runda9.txt`):**
- **SERIA** – kontra po dokładnie 4–6 świecach w jedną stronę. Przeszło tylko GBPUSD H1 (spr PF 1,47, n53, siatka 62/72) i słabiej USDJPY M15 (1,37, n64). Na złocie i indeksach odpada (spr 0,79–0,90) – w trendzie seria to nie wyczerpanie, tylko początek.
- **DYWERGENCJA złoto–srebro** – gdy w 4 h jeden metal ucieknie drugiemu o ≥ 3 ATR, maruder dogania. **XAUUSD H1: nauka PF 1,38 (n280), sprawdzian PF 1,15 (n106, traf. 48%), 132/144 wariantów z spr PF ≥ 1** – najstabilniejszy wynik laboratorium. Srebro jako maruder – tylko jeden szczęśliwy punkt (26/144) ❌.
- 🆕 **`LAB_Dyw_XAU`** (magic 830230, XAUUSD H1, SL 2,5 / TP 3 ATR, max 48 h, ryzyko 0,5%) – test `--raz` ok, proces działa (START_LAB). Kod strategii w pliku bota (wspólny silnik i lab_mt5 bez zmian).
- GBPUSD seria H1 – czeka na wolny slot (10/10 aktywnych).

**Lekcje:**
- M8: na żywo M15/M30 złota idą lepiej niż sprawdzian (PF 1,28–1,53 vs 1,01–1,28), a H4 – gorzej; wszystkie warianty H4 biorą ten sam sygnał DCH, więc 2 złe dni = −470 $. Przy werdykcie H4 liczę jako 2 zdarzenia, nie 5 transakcji.
- Kontra po serii działa tylko tam, gdzie rynek nie jest w silnym trendzie (forex H1) – złoto 2026 karze każdą kontrę.

**Najlepszy:** LAB_Donchian_XAG +729,68 $ (5 tr., PF 2,93). Aktywne procesy: 10/10 + zbieracz memów.

---

## 2026-11-27 (noc 10) – pierwszy werdykt M8: H_XAU_M15 zostaje; krok 4 przetestowany; NR7 czeka na slot

**Przegląd (konto demo botów 5058971085, trade_mode DEMO; Hexa 830083 i Turbo 830099 bez otwartych pozycji, nietknięte):** saldo 6689,35 $, kapitał 6679,91 $. Lab MT5: **122 zamknięte, +759,50 $** (było +858,15 $). Donchian_XAG 5 tr. +729,68 $ (PF 2,93, 1 SHORT otwarty), Londyn_XAU 3 tr. +249,75 $, RSI2_FX 12 tr. +24,22 $ (PF 1,48).
- **M8 MT5: 101 zamkniętych, −220,64 $** (rdzeń 86 tr., −239,45 $, PF 0,86). Noc 26/27.11: 2 SL-e DCH na wszystkich 4 wariantach M15 (−9…−14 $ każdy).
- **Werdykt (≥ 20 tr.): H_XAU_M15 – 20 tr., +57,89 $, PF 1,23** (sprawdzian 1,01) → **zostaje**. T_XAU_M15 17 tr. PF 1,36 – werdykt za ~3 transakcje.
- **IBKR paper (DUR…):** bez nowych zamknięć (6 tr., −18,40 $). LAB_IB_DCH_INDIA (clientId 52) wystartował 26.11 22:47 – dodany w innej sesji na polecenie szefa.
- **Kraken na sucho:** KR_M8_D1 bez zmian; KR_RSI2_H4 2 nowe SHORT-y (BTC @ 55 393 €, XRP @ 0,873 €); MemyC 0 tr. (filtr BTC); PAXG_LongBezSL (pomysł szefa) działa, 0 tr.
- **eToro DEMO** (`"account":"demo"` w odpowiedzi): LAB_ET_M8_XAU_D1 GOLD SHORT **−7,84 $** (SL 3805 / TP 3334). Brak otwarć/zamknięć → arkusz bez zmian.
- **M9:** zbieracz 79,3k tokenów, 0 błędów; FalaB 3 tr. −6,91 $ (VINE −8% nowa); C bez sygnału.

**Wyłączone (lekcja): nic** – żaden aktywny bot nie ma ~20 transakcji z PF < 0,9 ani −30% kapitału (najbliżej: rdzeń M8 PF 0,86, ale to 15 niezależnych wariantów, liczonych osobno).

**M8 krok 4 – test drugiej pozycji (`m8\krok4_bt.py`, wynik `m8\m8_krok4.json`):** max 2 pozycje na rodzinę zamiast 1, złoto M15/M30/H1 × Hexa/Turbo × TP baza/2R × MT5/IBKR/eToro (72 przebiegi). ΣR rośnie o 30–55%, obsunięcie o 30–80%. Poprawa zysku na jednostkę ryzyka tylko **Turbo M30** (MT5 ΣR/DD 5,70 → 7,56, na 3 platformach). H_XAU_M15: +8R za DD 30 → 50R – **nie dublujemy**. Nic nie wdrażam.

**Nowe pomysły (162 przebiegi, `narzedzia\backtest_noc10.py`):**
- **TYDZIEŃ** (czwartek w kierunku ruchu tygodnia) – niestabilny (JPY 0/27, XAG 6/27, AUD 3/27) ❌.
- **NR7** (wybicie z najwęższego dnia z 7, H1, TP 1,5R) – siatka spr ≥ 1 na 63/72 wariantach; XAU/XAG/JPY nauka 1,15–1,33 i sprawdzian 1,12–1,52 → kandydat `LAB_NR7`. **Nie uruchomiony – 12/12 aktywnych**; czeka na slot (z GBPUSD seria).

**Lekcje:**
- Werdykt per wariant ≠ suma: M8 jako całość −220 $, ale wynik to dwa weekendowe zdarzenia H4; M15/M30 złota i srebra są na plusie.
- Druga pozycja to dźwignia, nie przewaga – opłaca się tylko tam, gdzie sygnały same się nie nakładają (Turbo M30).

**Najlepszy:** LAB_Donchian_XAG +729,68 $ (5 tr., PF 2,93). Aktywne procesy: 12 + zbieracz memów, wszystkie żyją.

---

## 2026-11-28 (noc 11) – piątkowa piła na złocie; M8 bez nowych werdyktów; „okrągłe poziomy” w kolejce

**Przegląd (konto demo botów 5058971085, trade_mode DEMO; Hexa 830083 bez pozycji, Turbo 830099 1 pozycja −16,47 $ – nietknięte):** saldo 6505,36 $, kapitał 6393,55 $. Lab MT5: **138 zamkniętych, +630,01 $** (było +759,50 $). Pierwsza transakcja LAB_Dyw_XAU = TP +59,33 $; Londyn_XAU LONG zamknięty czasem −37,52 $.
- **M8 MT5: 115 zamkniętych, −371,94 $** (rdzeń 97 tr., −443,34 $, PF 0,77). Piątek 27.11: złoto 3680 → 3620 → 3660 – SL-e M15 (−22 $ ×2), ASIA LONG na M30 Hexa/Turbo i H1 Turbo (−54,50 $ ×3), XAG M30 −37,35 $; plus: M15_TP2 +46,19 $, M15_TP3 +25,66 $ (trailing).
- **H_XAU_M15: 22 tr., +58,85 $, PF 1,22** – nadal zostaje. T_XAU_M15 19 tr., PF 1,33 – werdykt przy następnej transakcji. M30 spadły do PF 0,97 (11 tr.).
- **IBKR paper (DUR…):** 7 tr., −135,33 $ – nowy SL H4 D15 −116,93 $ (27.11 01:09 UTC). Połączenie 27.11 ~11:20 UTC zerwane, bot sam się połączył.
- **Kraken na sucho:** KR_M8_D1 bez zmian (SHORT BTC DCH, ETH D15 otwarte), RSI2_H4 2 SHORT-y otwarte; 27.11 ~11:20 UTC „connection reset” w logach obu – chwilowe, pliki stanu odświeżone 28.11 01:27 UTC (procesy żyją).
- **eToro DEMO** (`"account":"demo"` w odpowiedzi): GOLD SHORT −67,57 $ (3660,2; SL 3805 / TP 3334). Brak otwarć/zamknięć → arkusz bez zmian.
- **M9:** zbieracz 95,7k tokenów, 0 błędów; FalaB 3 tr. −6,91 $, 0 sygnałów (GeckoTerminal 429); C – BTC 59,9k pod EMA50 H4 61,2k, filtr blokuje.

**Wyłączone (lekcja): nic** – jedyny wariant z ≥ 20 tr. (H_XAU_M15) ma PF 1,22; żaden bot nie stracił 30% kapitału.

**Nowe pomysły (216 przebiegów, `narzedzia\backtest_noc11.py`):**
- **ORB_NY** (wybicie pierwszej godziny Nowego Jorku) – nauka PF < 1 na 5/6 instrumentach ❌.
- **OKRĄGŁE kontra** (odbicie od 50 $ / 1 $ / 0,01) – 3/72 wariantów ❌. Okrągłe liczby nie są murem.
- **OKRĄGŁE kontynuacja** – XAU 9/12 wariantów spr ≥ 1, najlepszy nauka 1,07 → spr 1,10 (n821), EUR 8/12. Przewaga cienka, ale stabilna → w kolejce na slot (12/12 aktywnych) za NR7.

**Lekcje:**
- W piątek na złocie wszystkie ASIA LONG złapały ten sam szczyt – trzy warianty = jedna strata ×3. Kolejny dowód, że M8 trzeba oceniać per zdarzenie.
- Wybicie godziny otwarcia NY na H1 nie działa poza samym złotem w trendzie – to samo, co ASIA, tylko później i drożej.

**Najlepszy:** LAB_Donchian_XAG +729,68 $ (5 tr., PF 2,93, LONG otwarty +17,10 $). Aktywne procesy: 12 + zbieracz memów, wszystkie żyją.

---

## 2026-11-29 (noc 12, niedziela) – rynki zamknięte; IB Gateway głuchy; DOLAR i JUDAS EURUSD do kolejki

**Przegląd (konto demo botów 5058971085, trade_mode DEMO; Hexa 830083 bez pozycji, Turbo 830099 1 pozycja −16,47 $ – nietknięte):** saldo 6505,36 $, kapitał 6393,55 $ – bez zmian od 28.11 (weekend). Lab MT5: **138 zamkniętych, +630,01 $**; otwarte: HT_XAU_D1 SHORT −86,14 $, Donchian_XAG LONG +17,10 $, Dyw_XAU LONG +9,86 $, M15 Hexa/Turbo LONG po −17,6 $.
- **M8 MT5: 115 zamkniętych, −371,94 $** (rdzeń 97 tr., −443,34 $, PF 0,77) – bez zmian. H_XAU_M15 22 tr. PF 1,22 (zostaje), T_XAU_M15 19 tr. PF 1,33 (werdykt przy następnej transakcji), M30 po 11 tr. PF 0,97.
- **MT5 – błędy w nocy 28.11 02:16–02:24 UTC:** M8 i Londyn_XAU logowały „IPC initialize failed” (terminal nie odpowiadał), procesy żyją, przegląd o 01:26 UTC połączył się z terminalem bez problemu. Sprawdzić w poniedziałek po otwarciu, czy oba boty handlują.
- **IBKR paper:** port 4002 zamknięty (java Gateway działa od 28.11 01:38 UTC, ale nie przyjmuje połączeń) – LAB_IB_M8_XAU i LAB_IB_DCH_INDIA ponawiają co minutę. Gatewaya nie ruszam (zakaz) – Inspektor ma to jako Z056 „restart przed poniedziałkiem”. Wynik IB bez zmian: 7 tr., −135,33 $.
- **Kraken na sucho:** bez zmian (KR_M8_D1 SHORT BTC DCH / ETH D15; RSI2_H4 SHORT BTC/XRP; PAXG bez pozycji).
- **eToro DEMO** (`"account":"demo"` w odpowiedzi): GOLD SHORT −66,17 $ (3658,2; SL 3805 / TP 3334). Brak otwarć/zamknięć → arkusz bez zmian.
- **M9:** zbieracz 111,7k tokenów, 0 błędów, cykle 3 min; FalaB 3 tr. −6,91 $, 0 sygnałów (GeckoTerminal 429 – ponawia); C – BTC 59,4k pod EMA50 H4 60,9k, filtr blokuje.

**Wyłączone (lekcja): nic** – jedyny wariant z ≥ 20 tr. (H_XAU_M15) ma PF 1,22; żaden bot nie stracił 30% kapitału.

**Nowe pomysły (198 przebiegów, `narzedzia\backtest_noc12.py`):**
- **JUDAS** (fałszywe wybicie zakresu Azji w Londynie, wejście przeciw) – złoto 0/15 ❌ (nauka 0,65–0,83: wybicie Azji na złocie jest prawdziwe, co potwierdza ASIA w Hexie), JPY/AUD 0/15 ❌, **EURUSD 15/15** – TP na drugiej stronie zakresu: nauka 1,07 (n362) → spr 1,32 (n137, +19,5R) ✅ kandydat.
- **DOLAR_za** (złoto idzie mocno wbrew EURUSD → następny dzień za złotem) – **24/27 wariantów spr ≥ 1**; k 1,0 / SL 2 ATR / TP 4 ATR: nauka 1,30 (n124) → spr 1,60 (n56, +18,8R) ✅ kandydat nr 1. Srebro 9/27 ⚠️. DOLAR_kontra 0/27 ❌.
- Nie uruchomione – **12/12 aktywnych**. Kolejka: DOLAR_za XAU → NR7 → JUDAS EURUSD → OKRĄGŁE XAU → GBPUSD seria.

**Lekcje:**
- Ten sam pomysł działa w przeciwnych stronach na różnych rynkach: złoto szanuje wybicie Azji, EURUSD je odrzuca (Londyn „wymiata” Azję). Nie przenosić reguł z XAU na FX bez osobnego testu.
- Siła złota wbrew dolarowi to sygnał kontynuacji, nie przesady – kontra na tym samym zdarzeniu przegrywa w 27/27 wariantach.

**Najlepszy:** LAB_Donchian_XAG +729,68 $ (5 tr., PF 2,93, LONG otwarty +17,10 $). Aktywne procesy: 12 + zbieracz memów, wszystkie żyją (IB – bez połączenia z Gatewayem).

---

## 2026-11-30 (noc 13, poniedziałek) – T_XAU_M15 zostaje; DOLAR_za na demo; „dzień za dniem” na złocie

**Przegląd (konto demo botów 5058971085, trade_mode DEMO; Hexa 830083 bez pozycji, Turbo 830099 1 pozycja +16,86 $ – nietknięte):** saldo 6557,36 $, kapitał 6472,13 $. Lab MT5: **145 zamkniętych, +682,01 $** (było +630,01 $). Noc 29/30.11: Donchian_XAG TP **+75,98 $**, oba M15 złota SL −23,20 $, Dyw_XAU zamknięty czasem +5,50 $.
- **M8 MT5: 119 zamkniętych, −418,34 $** (rdzeń 99 tr., −489,74 $, PF 0,75). **Drugi werdykt: T_XAU_M15 – 20 tr., +51,23 $, PF 1,20 → ZOSTAJE.** H_XAU_M15 23 tr., PF 1,12 – zostaje. M30 po 11 tr. PF 0,97 (krok 4 czeka na Turbo M30). Otwarte: HT_XAU_D1 SHORT −117 $, M15 H/T LONG po +15,8 $, XAG M30 LONG −15,8 $.
- **L14 (reguła „zawieś wariant przy PF < 0,8 po ≥ 20 tr.”)** na żywej historii od 18.11: nie zadziałałaby ani razu – także przy progach 10/8/5 tr. Cała strata M8 siedzi w H4 (2–3 transakcje, jedno zdarzenie 23.11: −280 / −191 / −81 $). Wniosek: reguła PF nie chroni przed rzadkim, dużym SL-em; sensowniejszy byłby limit $ na wariant (np. −150 $ → zawieszenie; od 18.11 oszczędziłby 88,95 $ na HT_XAU_H4) – decyzja Mózg/szef.
- **IBKR paper:** port 4002 nadal zamknięty (od 28.11, Z056) – Gatewaya nie ruszam. IB_M8_XAU ponawia, 7 tr., −135,33 $. **LAB_IB_DCH_INDIA zawieszony** (0 transakcji, nie mógł handlować) – wraca, gdy Gateway ożyje.
- **Kraken na sucho:** bez zmian (KR_M8_D1 SHORT BTC DCH / ETH D15; RSI2_H4 SHORT BTC/XRP, kapitał 541 €; PAXG bez pozycji).
- **eToro DEMO** (`"account":"demo"` w odpowiedzi): GOLD SHORT −84,67 $ (3684,57; SL 3805 / TP 3334). Brak otwarć/zamknięć → arkusz bez zmian.
- **M9:** zbieracz 127,9k tokenów, cykle ~3 min (RugCheck sporadycznie nie odpowiada); FalaB 3 tr. −6,91 $, 0 sygnałów (GeckoTerminal 429); C – BTC 60,0k pod EMA50 H4 60,6k, filtr blokuje.

**Wyłączone (lekcja): nic** – warianty z ≥ 20 tr. (H/T_XAU_M15) mają PF 1,12/1,20; żaden bot nie stracił 30% kapitału.

**Nowe na demo:** 🆕 **LAB_Dolar_XAU** (MT5, magic 830231) – kandydat nr 1 z nocy 12: dzień, w którym złoto idzie mocno wbrew EURUSD → następny dzień za złotem, SL 2 / TP 4 ATR H1 (nauka 1,30 n124 → spr 1,60 n56). Wejście po pierwszej świecy H1 nowego dnia, ryzyko 0,5%.

**Nowe pomysły (600 przebiegów, `narzedzia\backtest_noc13.py`):**
- **IMPULS 8:30** (świeca z danymi USA ≥ k ATR → następna godzina za/kontra) – złoto 0/18 i 1/18 ❌, srebro/EUR/GBP/JPY ≤ 3/18 ❌; jedynie **AUDUSD kontra 8/18** (k 3, SL 2 / TP 3 ATR: nauka 1,37 n110 → spr 1,50 n37) ⚠️ cienkie.
- **DZIEŃ_za/kontra wg dnia tygodnia** (silny dzień → następny dzień): **złoto po silnym poniedziałku lub wtorku = kontynuacja** (pon. 5/8, wt. 4/8; wt. k 1,5 SL 2 / TP 2 ATR: nauka 1,34 n54 → spr 3,38 n22), kontra na złocie 0/8 ❌; **USDJPY: silny czwartek → piątek kontra 8/8** (spr 2,15 n26). Próbki małe (20–45 tr. w sprawdzianie) → kolejka, nie demo.

**Lekcje:**
- Złoto nie odwraca silnych dni – kontynuuje (DOLAR_za, DZIEŃ_za, ASIA w Hexie). Gra „przeciw tłumowi” na złocie przegrywa niemal zawsze; kontra działa tylko na FX (JPY, AUD, EUR po Londynie).
- Reakcja na dane 8:30 to szum: w pierwszej godzinie po publikacji ani kontynuacja, ani odwrót nie mają przewagi po kosztach.

**Najlepszy:** LAB_Donchian_XAG **+805,66 $** (6 tr., PF 3,13). Aktywne procesy: 12 + zbieracz memów, wszystkie żyją (IB – bez połączenia z Gatewayem).

---

## 2026-12-01 (noc 14, wtorek) – Lab podniesiony po cichym padzie; NR4 na złocie na demo

**Przegląd (konto demo botów 5058971085, trade_mode DEMO; Hexa/Turbo/Indeksy nietknięte):** saldo 6384,00 $, kapitał 6343,49 $. Lab MT5 wg `przeglad.py`: **+534,30 $** (M8 116 tr. −632,08 $, PF 0,72; reszta +1166,38 $).
- **Awaria (Z061):** 30.11 między ~13:00 a 15:50 zniknęły bez wyjątku w logach procesy LAB_RSI2_FX, LAB_KR_M9_MemyC, LAB_DEX_M9_FalaB i **zbieracz memów** (ostatni cykl 15:49), a LAB_IB_M8_XAU padł na ConnectionRefused (Gateway). Podniesione 01.12 02:27 przez START_LAB + zbieracz; logi po starcie czyste (zbieracz 1. cykl 0 błędów). Przyczyny zniknięcia nie ustaliłem. Dlaczego nikt nie podniósł: Straż roju (roj_straz.py l.17) sprawdza tylko, czy żyje JAKIKOLWIEK proces z „Hexa\lab\boty”, więc pad pojedynczych botów jest niewidoczny, a zbieracz memów nie ma tam wpisu. FalaB zniknął ponownie ~3 min po starcie 02:27 (po skanie, bez wpisu BLAD; wyjątki w pętli są łapane, więc to raczej zabicie z zewnątrz albo wyjście poza pętlą) – 02:30 puszczony przez python.exe ze zrzutem stderr do `C:\Hexa\lab\logi\falab_err.txt`; jutro sprawdzę. Propozycja dla Mechanika: zadanie Windows co 30 min `START_LAB.ps1` (sam podnosi tylko brakujące, aktywne z listy) + wpis zbieracza w Straży.
- **M8:** M15 złota słabnie: H_XAU_M15 27 tr., −20,34 $, PF 0,94; T_XAU_M15 24 tr., −4,67 $, PF 0,99 (oba > 0,9 → zostają, ale przewaga z 27–30.11 zniknęła). M30 13/13 tr. PF 1,00/0,97. Warianty TP2/TP3 M15 PF 1,26/1,23 (15/11 tr.) – lepsze od bazy. Krok 4 (dublowanie) dalej wstrzymany.
- **IBKR:** port 4002 nadal odrzuca połączenia → **LAB_IB_M8_XAU zawieszony** (7 tr., −135,33 $), plik `.zawieszony_20261201`, wraca razem z INDIA po restarcie Gatewaya (nie ruszam go – zakaz).
- **Kraken na sucho:** RSI2_H4 kapitał 542,76 €, bez pozycji; M8_D1 i PAXG bez zmian.
- **eToro DEMO** (`"account":"demo"`): GOLD SHORT −29,00 $ (3605,21; SL 3805 / TP 3334). Bez otwarć/zamknięć → arkusz bez zmian.
- **M9:** B „Fala” 3 tr., −6,91 $, 0 sygnałów; C 0 tr. (BTC 59,6k pod EMA50 H4 60,4k).

**Wyłączone (lekcja): nic** – żaden bot z ≥ 20 tr. nie ma PF < 0,9 ani −30% kapitału.

**Nowe na demo:** 🆕 **LAB_NR4_XAU** (MT5, magic 830232) – dzień o najwęższym zakresie z 4 ostatnich → następnego dnia pierwsze wybicie jego high/low, tylko w kierunku 20-dniowej zmiany; SL po drugiej stronie dnia NR, TP 3R, ryzyko 0,5%. Backtest (zlecenie stop, spread świecy): nauka PF 1,53 n153 (+54R) → **sprawdzian PF 2,09 n73 (+47R)**; replay logiki bota na ostatnich 6 mies.: 18 sygnałów, +19,5R. Na żywo wejście po zamknięciu świecy H1, która przebiła poziom (gorzej niż stop w backteście).

**Nowe pomysły (216 przebiegów, `narzedzia\backtest_noc14.py`):**
- **NR4/NR7 (wybicie z najwęższego dnia)** – złoto: 17/24 wariantów dodatnie w obu połowach, wszystkie z SL „pełnym” ✅; srebro, EUR, GBP, AUD ❌ (nauka < 1); USDJPY bez trendu 7/12 ⚠️, z filtrem trendu przegrywa w sprawdzianie.
- **TYDZIEŃ za/kontra** (silny tydzień → poniedziałek): złoto „za” 14/18 i srebro „za” 9/18 ✅ (np. XAU k 2, SL 3 / TP 4 ATR: nauka 1,25 → spr 2,44, ale n 17) – próbki za małe, kolejka; „kontra” na metalach 0/36 ❌.

**Lekcje:**
- Złoto po raz trzeci tej samej nocy potwierdza: kontynuacja wygrywa (silny dzień, silny tydzień, wybicie ciasnego dnia), kontra przegrywa 0/36. Pomysły „przeciw tłumowi” zostawiać dla FX.
- Laboratorium potrzebuje własnego strażnika: 4 procesy (w tym zbieracz M9 – dziura w danych 30.11 15:50–01.12 02:27, ~10,5 h) stały pół doby i nikt ich nie podniósł.

**Najlepszy:** LAB_Donchian_XAG **+805,66 $** (6 tr., PF 3,13). Aktywne procesy: 12 + zbieracz memów, wszystkie żyją (IB – oba boty zawieszone do czasu naprawy Gatewaya).

---

## 2026-12-02 (noc 15, środa) – Gateway ożył (oba boty IB wracają), H_XAU_M15 wyłączony, PULLBACK_D1 na demo

**Przegląd (konto demo botów 5058971085, trade_mode DEMO; Hexa/Turbo/Indeksy nietknięte):** saldo 5940,95 $, kapitał 6153,79 $ (dzień wcześniej 6384 / 6343). Lab MT5 wg `przeglad.py`: **+230,75 $** (było +534,30 $) – cały spadek z M8: 01.12 złoto piłowało, M8 dołożył 30 zamknięć (rdzeń 139 tr., −921,89 $; z TP2/TP3 169 tr., −899,82 $, PF 0,69), w tym H1 Hexa/Turbo po −69,75 $. Poza M8 bez zamknięć; POC szefa: Londyn +16,14 $, Kronos XAG −7,60 $ (DE40: „Trade disabled” – symbol zablokowany na koncie, do sprawdzenia przez autora POC).
- **IBKR:** port 4002 znów odpowiada (test API clientId 51: konto paper DUR…, świece, AvailableFunds ok). Wznowione **LAB_IB_M8_XAU** (od razu H1 DCH SHORT XAUUSD 1 oz @ 3588,16; D1 SHORT z 22.11 dalej otwarty) i **LAB_IB_DCH_INDIA** (połączony, INDA). Limit START_LAB 16 → 18 (18 botów + zbieracz).
- **M9 – zbieracz znów stał:** po starcie 01.12 02:27 zrobił 1 cykl i zniknął bez wpisu (jak 30.11) → dziura ~24 h. Podniesiony 02.12 02:26 (cykle 3 min, 0 błędów, 136,9k tokenów). Zbieracz dopisany do `START_LAB.ps1` (podnosi go, gdy brak). B „Fala” 3 tr., −6,91 $, 0 kandydatów; C 0 tr. (BTC 59,7k pod EMA50 H4 60,4k).
- **Kraken na sucho:** RSI2_H4 otworzył 01.12 SHORT BTC (56038) i SHORT XRP (0,87926), gotówka 539,56 €; M8_D1 bez zmian (SHORT BTC DCH, ETH D15); PAXG bez pozycji.
- **eToro DEMO** (`"account":"demo"`): GOLD SHORT −14,94 $ (3585,17; SL 3805 / TP 3334). Kontra D1 GBPUSD – brak sygnału. Bez otwarć/zamknięć → arkusz bez zmian.

**Wyłączone (lekcja):** ❌ **wariant M8 H_XAU_M15 (830210)** – 30 tr., −52,08 $, PF 0,87 (< 0,9 po ≥ 20 tr.). Lekcja: sprawdzian 1,01 na M15 to zero zapasu – na żywo realny poślizg i nocne SL-e (00–05 UTC: 6 z 10 ostatnich strat) zjadają cienką przewagę. M15 zostaje w wersjach T_XAU_M15 (PF 0,90, na granicy), TP2 (1,13) i TP3 (1,06). `warianty.json` → aktywny false + opis, kopia .bak_20261202.

**Nowe na demo:** 🆕 **LAB_Pullback_D1** (MT5, magic 830246, XAUUSD + USDJPY) – trend dzienny (zamknięcie vs SMA50) i dokładnie 2 dni zamknięte przeciw trendowi → wejście na pierwszej świecy H1 nowego dnia z trendem; XAU SL 1 / TP 3 ATR dziennego, JPY SL 2 / TP 1 ATRd; ryzyko 0,5%. Backtest: XAU nauka PF 1,25 (n122) → **sprawdzian 2,22 (n54, +37,9R)**, siatka 17/27 (k = 2: 9/9); JPY 1,80 (n112) → 1,70 (n58). Replay logiki bota na ostatnich 6 mies.: XAU 17 sygnałów, +19R, PF 3,37; JPY 16, −0,5R, PF 0,90 (słabiej – obserwuję).

**Nowe pomysły (`narzedzia\backtest_noc15.py`, 180 przebiegów):**
- **PULLBACK_D1** – złoto ✅ i JPY ✅ (wyżej); srebro 2/27, EUR 3/27, GBP 3/27, AUD 0/27 ❌.
- **GODZINA (sezonowość godzinowa)** – złoto: 1. godzina po przerwie dziennej LONG, nauka 1,18 (1222) → spr 1,62 (530) ⚠️ kolejka (spread na otwarciu sesji realnie wyższy niż w danych); FX: t ≈ 10 o północy serwera = artefakt rolloveru ❌; srebro 0/3 ❌.

**Lekcje:**
- Złoto czwarty raz potwierdza „kontynuację”: korekta 2 dni przeciw trendowi to okazja w stronę trendu, nie początek odwrotu.
- Statystyka „za dobra” (t ≈ 10 dla godziny) na FX to sygnał błędu danych, nie przewagi – takie wyniki odrzucam bez testu na demo.

**Najlepszy:** LAB_Donchian_XAG **+805,66 $** (6 tr., PF 3,13). Aktywne: 18 botów + zbieracz memów, wszystkie żyją.

---

## 2026-12-03 (noc 16, czwartek) – znaleziony „cichy zabójca” botów (Straż RAM), T_XAU_M15 wyłączony, EKSTREMUM_D1 do kolejki

**Przegląd (konto demo botów 5058971085, trade_mode DEMO; Hexa/Turbo/Indeksy nietknięte):** saldo 5830,04 $, kapitał 5755,18 $ (dzień wcześniej 5940,95 / 6153,79). Lab MT5 wg `przeglad.py`: **+174,58 $** (było +230,75 $) – spadek znów z M8 (198 tr., −965,91 $, PF 0,69); poza M8 +1140,49 $ (Londyn_XAU zamknięty czasem +15,32 $, Dolar_XAU otworzył LONG 00:00 @ 3643,81).
- **Z061 rozwiązane (przyczyna):** boty laboratorium nie padają same – zatrzymuje je **„Hexa RAM Straż”** (`C:\Hexa\narzedzia\ram_straz.ps1`, pomysł szefa 30.11): gdy wolny RAM < 1 GB, zabija po kolei LAB_IB_M8_XAU → zbieracz memów → FalaB → MemyC → RSI2_FX (log `ram_straz.log`: 30.11 15:48–15:56, 01.12 02:28–02:36, 02.12 10:30–11:28). **Błąd w Straży:** wznowienie loguje „WZNOWIONY System.Object[]” i nic nie startuje (pojedynczy wpis w JSON wraca jako zagnieżdżona tablica) – dlatego boty stały do mojego nocnego START_LAB. Kodu Straży nie ruszam (nie mój) – **dla Mechanika**: poprawić wznowienie (`$wstrz[-1]` → spłaszczyć tablicę) albo wołać `START_LAB.ps1`, gdy RAM wróci > 2,2 GB. Osobno: Windows zgłaszał 02.12 18–22 „low virtual memory” (WindowsTerminal.exe ~780 MB) – wtedy (~21:45) zatrzymał się też LAB_POC_Kronos.
- Podniesione 03.12 02:28 (START_LAB): RSI2_FX, IB_M8_XAU (konto paper DU…), MemyC, FalaB, POC_Kronos, zbieracz – logi po starcie czyste. Działa 18 botów + zbieracz.
- **IBKR:** 02.12 H1 DCH SHORT @ 3588,16 zamknięty SL 3627,00 → −38,84 $ (IB M8: 8 tr., −174,17 $); D1 SHORT z 22.11 dalej otwarty. INDIA – brak sygnału.
- **Kraken na sucho:** RSI2_H4 SHORT BTC (56038) i XRP (0,87926) otwarte, gotówka 538,36 €; M8_D1 bez zmian; PAXG bez pozycji.
- **eToro DEMO** (`"account":"demo"`): GOLD SHORT −56,27 $ (3644,09; SL 3805 / TP 3334). Kontra D1 GBPUSD – brak sygnału (świeca 02.12: 0,49 × ATR < 1,8). Bez otwarć/zamknięć → arkusz bez zmian.
- **M9:** zbieracz 142,6k tokenów, 0 błędów; B „Fala” 3 tr., −6,91 $, 0 kandydatów; C 0 tr. (BTC 58,9k pod EMA50 H4 60,3k).

**Wyłączone (lekcja):** ❌ **wariant M8 T_XAU_M15 (830211)** – 33 tr., −43,78 $, PF 0,89 (< 0,9 po ≥ 20 tr.). Lekcja ta sama co przy H_XAU_M15: sprawdzian 1,02 to brak zapasu – na żywo poślizg i nocne SL-e zjadają przewagę; Turbo (bez filtra dolara, max 5) na M15 nie ratuje wyniku. M15 złota zostaje tylko z TP 2R/3R (PF 0,97 / 1,11) – zgodnie z backtestem TP (TP 1R najsłabszy na każdym TF).

**Nowe pomysły (`narzedzia\backtest_noc16.py`, 288 przebiegów):**
- **EKSTREMUM_D1** (dzień ≥ m·ATRd zamknięty w górnych/dolnych q% zakresu → następny dzień za ruchem albo kontra; SL/TP w ATRd): **złoto „za” 24/24 ✅** (np. q 10%, m 1,0, SL 1 / TP 3: nauka 1,13 n146 → spr 1,80 n80, +39,9R), **srebro „za” 24/24 ✅** (te same parametry: 1,64 n156 → 1,84 n70, +36,6R); **kontra na metalach 0/48 ❌**; EUR „za” 12/24 ⚠️, GBP 6/24, JPY 0/24 ❌, AUD 4/24 ❌.
- Bot `LAB_Ekstremum_D1` (magic 830247, XAU+XAG) napisany, ale **NIE wszedł na demo**: (1) replay logiki bota na ostatnich ~5 mies. złota: 18 sygnałów, −1,0R, PF 0,92 – świeży okres słaby; (2) laboratorium już ma 18 aktywnych procesów przy limicie 10 z instrukcji, a podniesienia limitu START_LAB 18 → 19 nie zrobiłem (zablokowane – i słusznie). Plik zostaje jako `boty\LAB_Ekstremum_D1_off.py`, pomysł w kolejce – wejdzie w miejsce bota, który odpadnie.

**Lekcje:**
- „Ciche pady” to nie błąd botów, tylko dwa narzędzia, które o sobie nie wiedzą: Straż RAM zabija, a jedyne, co podnosi, to mój nocny START_LAB. Przy szukaniu „znikających” procesów zaczynać od listy zadań harmonogramu, nie od logów botów.
- Metale po raz piąty: kontynuacja wygrywa (24/24 i 24/24), kontra przegrywa (0/48). Ale 5 botów złota na „kontynuację dnia” (Dolar, NR4, Pullback, Ekstremum, Hexa D1) to w praktyce jeden zakład – kolejny taki bot nie dodaje dywersyfikacji.

**Do decyzji szefa/Mózgu:** laboratorium ma 18 aktywnych botów, a instrukcja mówi „max 10 naraz” – albo podnieść limit w instrukcji, albo wskazać, które 8 zawiesić (kandydaci bez transakcji od tygodnia+: KR_M9_MemyC 0 tr./11 dni, KR_PAXG 0 tr., IB_DCH_INDIA 0 tr., POC_Kronos 2 tr.).

**Najlepszy:** LAB_Donchian_XAG **+805,66 $** (6 tr., PF 3,13). Aktywne: 18 botów + zbieracz memów, wszystkie żyją.

---

## 2026-12-04 (noc 17, piątek) – trzeci werdykt M8 pozytywny (H_XAG_M30 zostaje), złoto +2,4% uratowało część M8, DZIEN_TYGODNIA odrzucony

**Przegląd (konto demo botów 5058971085, trade_mode DEMO; Hexa/Turbo/Indeksy nietknięte):** saldo 6210,90 $, kapitał 5973,18 $ (dzień wcześniej 5830,04 / 5755,18). Lab MT5 wg `przeglad.py`: **+529,13 $** (było +174,58 $) – 263 zamknięte tr.; M8 219 tr. −830,59 $ PF 0,75 (było 0,69), POC szefa 7 tr. −42,42 $, reszta +1402,14 $.
- Wczoraj złoto 3644 → ~3750 (+2,4%), srebro w górę: TP na Donchian_XAG (+71,10 $), Dolar_XAU (+67,15 $ – pierwsza transakcja, TP), Dyw_XAU (+55,12 $), Londyn_XAU (czas +35,40 $), RSI2_FX 3 × GBPUSD (+36,02 $). M8: M30 złota i XAG M30 po kilka TP.
- **Wszystkie procesy żyją** (18 botów + zbieracz, starty z 28.11–03.12) – noc bez interwencji Straży RAM, nic nie podnosiłem.
- Nowe wejścia 04.12 00:00: Dolar_XAU LONG @ 3729,80 i **Pullback_D1 pierwszy sygnał** – SHORT XAU @ 3729,23 (SL 3840,88 / TP 3395,93). Uwaga: oba boty złota stoją teraz w przeciwnych kierunkach (Dolar = kontynuacja dnia, Pullback = 2 dni przeciw trendowi D1).
- Drobny błąd: LAB_POC_Kronos_DE40 dostał 03.12 14:15 `10017 Trade disabled` (DE40 na koncie demo bez handlu w tej chwili) – bez skutków, obserwuję.
- **IBKR** (port 4002 żyje, konto DU…): D1 SHORT @ 3575,81 z 22.11 otwarty (~−160 $ przy 3738), 8 tr. −174,17 $; INDIA – brak sygnału.
- **Kraken na sucho:** RSI2_H4 – oba SHORT-y (BTC 56038, XRP 0,87926) zamknięte TP 03.12: +39,13 / +38,94 € → gotówka 620,83 € (7 tr.). M8_D1: SHORT BTC DCH zamknięty z zyskiem (+7,28 €), 04.12 nowe SHORT-y BTC i XRP (DCH + D15), ETH D15 otwarty. PAXG – trend H4/D1 nie wzrostowy, bez wejść.
- **eToro DEMO** (`"account":"demo"`): GOLD SHORT @ 3563,87 → **−122,07 $** (3737,88; SL 3805 już blisko). Kontra D1 GBPUSD – brak sygnału (świeca 03.12: zakres 0,95 × ATR < 1,8). Bez otwarć/zamknięć → arkusz bez zmian.
- **M9:** zbieracz 158,8k tokenów, 0 błędów; B „Fala” – 3 nowe otwarte (CLAUDIA, ANSEM, TROLL), 3 zamkn. −6,91 $; C 0 tr. (BTC 52,9k pod EMA50 H4 59,0k).

**Werdykty M8:** ✅ **H_XAG_M30 (830219) – 20 tr., +73,00 $, PF 1,21 → ZOSTAJE** (sprawdzian 1,14 – na żywo nawet lepiej). Na granicy, ale > 0,9: H_XAU_M30 21 tr. PF 0,91, TP2 M15 25 tr. PF 1,00, TP3 M15 21 tr. PF 1,03, T_XAU_M30 23 tr. PF 1,03. Wyłączonych dziś: 0.

**Nowy pomysł (`narzedzia\backtest_noc17.py`, 240 przebiegów): DZIEN_TYGODNIA** – wejście na otwarciu wybranego dnia (pon–pt), kierunek long / short / trend (vs SMA20 D1) / kontra, SL 1 ATRd, TP 1 lub 2 ATRd.
- Złoto long 10/10 ✅, short 0/10, kontra 0/10; srebro long 8/10; USDJPY long 9/10; EURUSD trend 9/10 (najlepszy czw. TP 2: nauka 1,14 → spr 1,23, n 97).
- **Werdykt: odrzucony, bot nie powstaje.** „Long złota” działa jednakowo w każdy dzień tygodnia (spr PF 1,23–1,89) – to beta hossy złota, a nie efekt dnia; to samo USDJPY. Jedyna rzecz ponad betę: poniedziałek long na GBP/AUD (spr 1,63 / 1,48, n ~100) – za mało, by zająć slot (i tak 18/10 aktywnych).

**Lekcje:**
- Gdy wszystkie dni tygodnia dają ten sam wynik, „efekt dnia” jest złudzeniem – test musi mieć kontrolę (każdy dzień / każdy kierunek), inaczej mierzy się tylko trend rynku z okresu danych.
- M8: przewaga na żywo przesuwa się z M15 (oba wyłączone) na M30 srebra – wolniejszy interwał i spokojniejszy instrument lepiej znoszą poślizg nocnych SL-i.

**Najlepszy:** LAB_Donchian_XAG **+876,76 $** (7 tr., PF 3,32). Aktywne: 18 botów + zbieracz memów, wszystkie żyją. Do decyzji szefa – bez zmian: limit 10 botów vs 18 aktywnych.

---

## 2026-12-05 (noc 18, sobota) – NFP przemielił złoto: 4 warianty M8 wyłączone, nowy LAB_NFP_XAU (za ruchem po payrolls)

**Przegląd (konto demo botów 5058971085, trade_mode DEMO; Hexa/Turbo/Indeksy nietknięte):** saldo 5406,93 $, kapitał 5331,96 $ (dzień wcześniej 6210,90 / 5973,18 – cały rachunek, z Hexą/Turbo). Lab MT5 wg `przeglad.py`: **−12,87 $** (288 zamkn. tr.; było +529,13 $) – M8 237 tr. −1264,05 $ PF 0,68 (było 219 tr. −830,59 $), POC 9 tr. −52,76 $, reszta 34 tr. +1156,18 $ PF 2,97.
- 04.12 13:30 UTC NFP (−6K): złoto 3640 → ~3790 z piłą – SL-e na M15/M30 złota, srebrze M30 (H_XAG_M30 +73 → −43 $), Londyn_XAU SHORT, Dolar_XAU LONG; IBKR −316,66 $ w jeden dzień (2 × H1 SL o 13:31 + D1 SHORT z 22.11 SL −213,86 $).
- Procesy: wszystkie żyją (POC_Sesje_* szefa podniesione 04.12 ~20:45 w innej sesji). M8 zrestartowany przeze mnie po zmianie kodu (01:25 UTC).
- **Kraken na sucho:** M8_D1 – 4 zamkn. ≈ +13,7 €, 05.12 00:33 nowe SHORT-y DCH BTC 41642 / ETH 1304 / XRP 0,6714 (+ D15 z 04.12) – 6 otwartych. MemyC 0 tr. (BTC 45,5k pod EMA50 H4 57,0k), PAXG – brak trendu.
- **eToro DEMO** (`"account":"demo"`): GOLD SHORT @ 3563,87 → −166,83 $ (3801,7; SL 3805 – w poniedziałek prawie pewny SL). Kontra D1 GBPUSD: świeca 04.12 zakres 1,36 × ATR < 1,8 → brak sygnału. Bez otwarć/zamknięć → arkusz bez zmian.
- **M9:** zbieracz 175,0k tokenów, 0 błędów; B „Fala” 6 tr. −7,43 $ PF 0,08, 4 otwarte; C 0 tr.

**Werdykty M8 (≥ 20 tr., PF < 0,9) – wyłączone 4 warianty:** H_XAU_M30 (24 tr., PF 0,79), T_XAU_M30 (26 tr., PF 0,89), H_XAU_M15_TP2 (29 tr., PF 0,84), H_XAU_M15_TP3 (23 tr., PF 0,75). Wszystkie miały otwarte pozycje (razem ~+185 $), więc zamiast `aktywny=false` dodałem do bota flagę **`stop_nowe`** (wariant prowadzi BE/trailing otwartych, nie otwiera nowych) – kopie `LAB_M8_HexaTurbo.py.bak_20261205`, `warianty.json.bak_20261205`, `py_compile` ok, restart ok. Gdy pozycje się zamkną → `aktywny=false`.

**Lekcja (M8 złota M15/M30):** backtest dawał M30 złota PF 1,26–1,28 (n > 1000), na żywo 24–26 tr. PF 0,79–0,89. Sprawdzian przypadał na spokojny trend 2026; grudzień to piła z newsami (NFP, BTC −20%), a SL 1R przy TP 1R jest bezbronny wobec 150-dolarowych świec. Wszystkie 4 wyłączone dziś warianty zginęły na tym samym zdarzeniu – **laboratorium jest w ~80% złotem**: limit 30% depozytu nie daje dywersyfikacji, jedno zdarzenie uderza w kilkanaście botów naraz (MT5 + IBKR + eToro).

**Nowy pomysł (`narzedzia\backtest_noc18.py`, 174 przebiegi, świeże M15 z MT5 09.2022–12.2026, koszt = spread świecy, nauka 70% / sprawdzian 30%):**
1. **NFP_30** – pierwszy piątek miesiąca, świeca publikacji = największy zakres M15 dnia; po K świecach wejście za ruchem (albo kontra), SL drugi koniec okna, TP 1/2/3R.
   - **Złoto „za”: 8/9 wariantów dodatnich w obu połowach** – K = 2, TP 2R: nauka PF 1,65 (n 33, +11,7R), **sprawdzian PF 1,49 (n 14, +4,0R)**; K = 1, TP 2R: 1,86 → 1,50.
   - Pula 6 instrumentów „za”: sprawdzian 0,61–0,95 ❌ – to efekt złota, nie ogólny. Srebro 2/9, EURUSD/JPY lepiej „kontra” (spr 2,75 / 1,63 – n 14, bez stabilności na nauce).
   - **Werdykt: na demo → `LAB_NFP_XAU` (magic 830265, XAUUSD M15, K = 2, TP 2R, ryzyko 0,5%, dni NFP z `C:\Hexa\kalendarz\tydzien.json`).** Test na 04.12: sygnał LONG o 15:45 czasu serwera @ 3708,33, SL 3638,43, TP 3848,13 (złoto zamknęło piątek ~3786). Transakcja raz w miesiącu – następne NFP w styczniu.
2. **PIATEK_PON** – mocne zamknięcie piątku (górne/dolne 20% zakresu, zakres ≥ 1,2 ATRd) → poniedziałek za/przeciw. USDJPY „za” 3/6 (SL 1 / TP 1 ATRd: nauka 1,59 n 35, spr 2,12 n 13), złoto spr świetny, ale n 6 i nauka < 1 w połowie wariantów. **Odrzucony** – za mało transakcji na sprawdzianie, brak stabilności.

**Zgłoszenie (do Mechanika/szefa):** `START_LAB.ps1` startuje tylko **18 pierwszych** aktywnych botów z `lista.json`, a aktywnych jest 23 (5 × POC_Sesje szefa + LAB_NFP_XAU) – po restarcie serwera te 6 nie wstanie samo. NFP_XAU podniosłem ręcznie. Do decyzji: podnieść limit (wolny RAM 2,9 GB) albo zawiesić boty bez transakcji (KR_M9_MemyC 0 tr./13 dni, KR_PAXG 0 tr., IB_DCH_INDIA 0 tr.).

**Najlepszy:** LAB_Donchian_XAG **+876,76 $** (7 tr., PF 3,32). Aktywne: 23 boty (w tym M8 z 6 wariantami otwierającymi) + zbieracz memów.

---

## 2026-12-06 (noc 19, niedziela) – rynki zamknięte; nowy bot poza złotem: LAB_TOM_IDX (przełom miesiąca na indeksach)

**Przegląd (konto demo botów 5058971085, trade_mode DEMO; Hexa/Turbo/Indeksy nietknięte):** saldo 5406,93 $, kapitał 5331,96 $ – bez zmian od piątku. Lab MT5 wg `przeglad.py`: **−12,87 $** (288 zamkn. tr.; M8 237 tr. −1264,05 $ PF 0,68; POC 9 tr. −52,76 $; reszta +1156,18 $ PF 2,97). Otwarte: HT_XAU_D1 SHORT −217,22 $ (SL 3804,70), Pullback_D1 SHORT −57,31 $, 4 warianty M8 `stop_nowe` ≈ +185 $, H_XAG_M30 +15,20 $, T_JPY_H1 −0,93 $.
- Procesy: 23 boty laboratorium + zbieracz żyją (lista w `C:\Hexa\lab\stan_noc19.txt`); IB Gateway przyjmuje na 4002 (IB_M8_XAU i IB_DCH_INDIA połączone 05.12 21:00).
- **Kraken na sucho:** M8_D1 4 zamkn. +13,27 €, 6 SHORT-ów (D15 BTC/ETH/XRP na BE, DCH od 05.12); FALA_D1 (szef) – pierwsza pozycja: LONG ALGO @ 0,13056 (06.12 00:03); MemyC 0 tr. (BTC 43,1k pod EMA50 H4 54,1k).
- **eToro DEMO** (`"account":"demo"` w odpowiedzi): GOLD SHORT @ 3563,87 → −161,99 $ (3794,8; SL 3805). Weekend – brak świecy D1 GBPUSD, bez otwarć/zamknięć → arkusz bez zmian.
- **M9:** zbieracz 190,9k tokenów, 0 błędów; B „Fala” 9 tr. −10,92 $ PF 0,06 (1 otwarta), C 0 tr.

**Werdykty:** brak (w weekend nic się nie zamknęło; FalaB 9/20 tr.). Wyłączonych: 0.

**Nowy pomysł (`narzedzia\backtest_noc19.py`, 144 przebiegi + kontrola, MT5 M15 07.2022–12.2026, koszt = spread świecy):** odpowiedź na lekcję z NFP („lab w ~80% złotem”) – szukam przewagi na indeksach.
1. **TOM (przełom miesiąca)** – LONG na otwarciu przedostatniego (k−2) lub ostatniego (k−1) dnia handlowego miesiąca, SL 0,5/1 ATRd, TP 0,5/1/1,5 ATRd. **Z kontrolą**: ta sama reguła w każdy inny dzień.
   - k−2, SL 1 / TP 1,5 ATRd: US500 nauka 1,19 (35) → **spr 1,30 (15)**; USTEC 1,19 → **1,31**; US30 1,38 → 1,00; DE40 0,91 → 1,50; UK100 1,44 → 0,93. **Kontrola na sprawdzianie: 0,69–0,99** (zwykły dzień traci) → przełom miesiąca naprawdę różni się od zwykłego dnia, a nie jest betą hossy.
   - k−1 niestabilny (nauka < 1 na większości indeksów). Złoto TOM świetne (spr 3,0–4,3), ale kontrola też dodatnia (1,1–1,3) i to znów złoto → pominięte celowo.
   - **Werdykt: na demo → `LAB_TOM_IDX` (magic 830266, US500 + USTEC M15, k−2, SL 1 / TP 1,5 ATRd, ryzyko 0,5%, 1 wejście/mies./instrument).** DE40 pominięty (03.12 „Trade disabled” 10017 dla Kronos_DE40). Test na historii: sygnały 29.09, 29.10, 27.11 na obu indeksach; następny: **30.12.2026**. `py_compile` ok, proces żyje, dopisany do `lista.json` (kopia `.bak_20261206`).
2. **KRYPTO_WEEKEND** (ruch BTC w weekend → poniedziałek na indeksach) – **niewykonany**: na koncie MT5 nie ma symbolu BTCUSD. Do powtórki na danych Kraken w następnej nocy.

**Lekcje:**
- Każdy test „kalendarzowy” robić z kontrolą (ten sam warunek na pozostałych dniach) – noc 17 pokazała złudzenie „efektu dnia”, dziś kontrola potwierdziła, że TOM na indeksach to coś więcej niż trend.
- n ≈ 15 transakcji na sprawdzianie na instrument to mało; TOM jest tani (raz w miesiącu, mała stawka), więc idzie na demo jako zbieracz danych, nie jako pewniak.

**Najlepszy:** LAB_Donchian_XAG **+876,76 $** (7 tr., PF 3,32). Aktywne: 24 boty (w tym nowy TOM_IDX) + zbieracz memów. **START_LAB.ps1 nadal startuje tylko 18 pierwszych** – po restarcie serwera NFP_XAU i TOM_IDX trzeba podnieść ręcznie (zgłoszenie z 05.12 czeka na decyzję).

---

## 2026-12-07 (noc 20, poniedziałek) – otwarcie tygodnia: SL na złocie D1 na 3 platformach; nowy bot poza złotem: LAB_BTCW_IDX (weekend BTC → poniedziałek na indeksach)

**Przegląd (konto demo botów 5058971085, trade_mode DEMO; Hexa/Turbo/Indeksy nietknięte):** saldo 5239,70 $, kapitał 5125,19 $. Lab MT5 wg `przeglad.py`: **−180,10 $** (299 zamkn. tr.; M8 245 tr. −1364,46 $ PF 0,68; POC 10 tr. −81,40 $; reszta +1156,18 $ PF 2,97 / +152,68 $). Złoto otworzyło tydzień luką do ~3807 i zeszło do ~3773.
- **Jedno zdarzenie, trzy platformy:** sygnał DCH D1 SHORT złota z 20.11 zamknięty SL-em wszędzie – MT5 HT_XAU_D1 −236,11 $, **eToro DEMO GOLD SHORT (poz. 3646949765) −169,25 $** @ 3805,14 (06.12 23:12 UTC; arkusz „Transakcje” wiersz 128 uzupełniony M–Q, `etoro_pozycje.json` → zamknięte), IBKR D1 już 04.12 −213,86 $. Razem **−619 $** z jednego sygnału.
- Pozycje M8 z flagą `stop_nowe` domknięte na plus: H/T_XAU_M30 +38,60 $ każdy, M15_TP3 +84,42 $ (trailing); M15_TP2 na BE.
- Nowe warianty szefa z 06.12 (warianty.json 10:42): H/T_XAU_M15_SL3 (830229/830238) – pierwsze SL po −28,64 $; H/T_XAU_M15_BEZLIMIT (830255/830256) – SL po −19,09 $ (wejścia LONG @ 3807 na szczycie luki). **Uwaga:** 830255/830256 były wcześniej przypisane LAB_POC_Sesje_XAU_TP3_M3/BL (procesy nie chodzą od 05.12, w historii brak ich transakcji – kolizji nie ma, ale przy wznowieniu tamtych botów trzeba dać im nowe magic).
- H_XAG_M30 24 tr. PF 0,92 (zostaje), T_JPY_H1 19 tr. PF 0,97 (werdykt za 1 tr.). Donchian_XAG i SK_2poz: nowe LONG XAG @ 46,94 (−39 $ każdy). Pullback_D1 SHORT XAU −43,47 $.
- **IBKR paper** (4002 ok): 11 tr. −490,83 $, H1 LONG @ 3788,48 otwarty. **Kraken na sucho:** M8_D1 4 tr. +13,27 €, 6 SHORT-ów; FALA_D1 LONG ALGO; MemyC 0 tr. (BTC 46,4k < EMA50 H4 52,3k). **eToro DEMO:** brak otwartych pozycji laboratorium; Kontra D1 GBPUSD – ostatnia świeca 04.12 1,36 × ATR < 1,8 → brak sygnału.
- **M9:** zbieracz 206,7k tokenów, 0 błędów; FalaB 9 tr. −10,92 $ (3 otwarte), C 0 tr.

**Werdykty:** brak (żaden wariant nie przekroczył progu 20 tr. z PF < 0,9). Wyłączonych: 0.

**Lekcja:** ten sam sygnał D1 złota puszczony równolegle na MT5, IBKR i eToro to nie trzy testy, tylko jeden test z potrojoną stawką – SL 1R ≈ 6–7% ruchu na D1, a luka weekendowa przeskoczyła SL na wszystkich naraz. Przy kolejnych wdrożeniach „na wszystkie platformy” liczyć łączne ryzyko na sygnał, nie na platformę.

**Nowy pomysł (`narzedzia\backtest_noc20.py`, 324 przebiegi, MT5 M15 07.2022–12.2026 + BTC D1 z publicznego API Kraken 12.2024–12.2026 = 94–103 weekendy, koszt = spread świecy, nauka/sprawdzian 70/30 po datach):**
1. **BTC_WEEKEND** (powtórka z nocy 19 na danych Kraken) – zwrot BTC piątek → niedziela; poniedziałek 1. świeca M15 indeksu za/kontra BTC, SL/TP w ATRd. **Z kontrolą** (każdy poniedziałek LONG).
   - „za”, bez progu, SL 0,5 / TP 0,5 ATRd: **US500 nauka 1,43 (64) → spr 2,28 (30)**; **US30 1,36 → 2,31**; USTEC 1,12 → 2,32; DE40 1,48 → 1,43. Kontrola LONG: US500 1,10 → 1,28. Lustro „kontra”: spr 0,50–0,85 → kierunek BTC naprawdę coś mówi o poniedziałku.
   - Progi 2% / 4%: za mało transakcji (8 / 2 na sprawdzianie) i odwrócone znaki między połowami → odrzucone. UK100 – za mało danych, JP225 – brak symbolu.
   - **Werdykt: na demo → `LAB_BTCW_IDX` (magic 830267, US500 + US30 M15, SL 0,5 / TP 0,5 ATRd, ryzyko 0,5%, raz w tygodniu/instrument).** Test na historii: 15 sygnałów 31.08–07.12 na obu indeksach (07.12 LONG, BTC +2,10%). `py_compile` ok, proces żyje, dopisany do `lista.json` (kopia `.bak_20261207`). Pierwsze wejście: poniedziałek 14.12. Uczciwie: świeca poniedziałku na MT5 zaczyna się o 23:00 UTC w niedzielę, więc BTC jest brany ~45 min przed zamknięciem świecy D1 (w backteście – pełne zamknięcie).
2. **LUKA_IDX** (zamykanie luki poniedziałkowej na indeksach, kontra i „za”) – **odrzucony**: na nauce PF 0,3–1,3 bez stałego znaku, sprawdzian w okolicach 1,0; jedyne „dobre” komórki mają n ≤ 13.

**Najlepszy:** LAB_Donchian_XAG **+876,76 $** (7 tr., PF 3,32). Aktywne: 25 botów (nowy BTCW_IDX) + zbieracz memów. **START_LAB.ps1 nadal startuje tylko 18 pierwszych** – po restarcie serwera NFP_XAU, TOM_IDX i BTCW_IDX trzeba podnieść ręcznie (zgłoszenie z 05.12 czeka na decyzję).

---

## 2026-12-08 (noc 21, wtorek) – piła na złocie i srebrze: −359 $ w dzień, werdyktów brak; INTRADAY_MOM na indeksach odrzucony

**Przegląd (konto demo botów 5058971085, trade_mode DEMO; Hexa/Turbo/Indeksy nietknięte – po 1 pozycji 830083/830099):** saldo 4845,76 $, kapitał 4859,17 $ (wczoraj 5239,70 / 5125,19). Lab MT5 wg `przeglad.py`: **−539,07 $** (314 zamkn. tr.; dzień **−358,97 $**). M8 256 tr. −1588,35 $ PF 0,64; POC 13 tr. −151,41 $; reszta (Londyn, Donchian_XAG, RSI2, Dyw, Dolar…) nadal na plusie.
- **Złoto 3750–3810 piłą:** nowe warianty szefa z 06.12 – SL3 (830229: −26,07; 830238: −26,04 i −34,97 $) i BEZLIMIT (830255: −17,40; 830256: −17,36 i −34,97 $) → razem w dzień −156,81 $; łącznie SL3 2+3 tr. −144,36 $, BEZLIMIT 2+3 tr. −107,91 $ (0 trafnych, n < 20 – bez werdyktu, to warianty szefa). GoldenFox (830258/830259) po 1 SL −17,8 $, 3 LONG-i każdy otwarte (+16 $, 1 na BE).
- **Srebro 46,9 → 45,5:** Silver King LAB_Donchian_XAG SL −67,70 $ (8 tr. +809,06 $ PF 2,82 – nadal najlepszy), SK_2poz −67,50 $, POC_Kopie −27,90 $. H_XAG_M30 −36,35 $ → 24 tr. −39,14 $ PF 0,92 (zostaje na granicy).
- RSI2_FX: GBPUSD +5,94 $ (19 tr. +98,32 $ PF 2,87). Pullback_D1: nowy LONG USDJPY @ 160,385, SHORT XAU @ 3729 −48,69 $.
- **Limit 30%** (~1450 $ depozytu przy kapitale 4859 $) blokował w nocy wejścia SL3/BEZLIMIT/GoldenFox/RSI2 – działa zgodnie z zasadą.
- **IBKR paper** (4002 ok, konto DU…): M8 11 tr. −490,83 $, H1 LONG @ 3788,48 otwarty; INDA: sygnał LONG 07.12 15:16, zlecenie „Inactive” – niewypełnione (do obejrzenia: uprawnienia paper do INDA).
- **Kraken na sucho:** M8_D1 4 tr. +13,27 € (6 SHORT-ów); FALA_D1 LONG ALGO; MemyC 0 tr. (BTC 47,4k < EMA50 H4 51,3k).
- **eToro DEMO** (account=demo w odpowiedzi narzędzia): 0 pozycji laboratorium; Kontra D1 GBPUSD – świeca 07.12 0,6 × ATR → brak sygnału; GOLD D1 – brak nowego sygnału DCH. Arkusz bez zmian (nic nie otwierano).
- **M9:** zbieracz 222,4k tokenów, 0 błędów; FalaB 12 tr. (3 trafne) −7,49 $ PF 0,39, 0 otwartych (ACT +31,7%, QTC −6,9%, AVA +9,4% – trailing); C 0 tr.

**Werdykty:** brak (żaden wariant z ≥ 20 tr. nie spadł poniżej PF 0,9). Wyłączonych: 0.

**Nowy pomysł (`narzedzia\backtest_noc21.py`, 72 przebiegi, MT5 M15 07.2022–12.2026, ~960–1000 sesji na indeks, koszt = spread świecy, nauka/sprawdzian 70/30 po datach):**
- **INTRADAY_MOM** (Gao i in. 2018: zwrot od zamknięcia kasowego wczoraj do 30 min po otwarciu → kierunek ostatnich 30 min sesji). Otwarcie kasowe wykrywane per dzień po skoku wolumenu (odporne na DST). Warianty: próg |r1| 0 / 0,2 / 0,4 ATRd, wyjście 15 / 30 min, „za” / „kontra”, **kontrola: każdy dzień LONG**.
- Wynik: **„za” traci na US500 (spr 0,71–0,89) i USTEC (0,77–1,11)**; na US30 nauka „za” 1,04–1,51, ale sprawdzian 0,60–0,90, a lustro „kontra” odwrotnie (nauka 0,60–0,91 → spr 1,04–1,53) – znak się odwraca między połowami. DE40 (inne godziny sesji) – bez sensu. Kontrola LONG: nauka 1,1–1,2 → spr 0,75–0,89.
- **Werdykt: odrzucony** – efekt opisany w literaturze dla SPY 1993–2013 na CFD 2022–2026 nie istnieje albo zjada go spread; żadna komórka nie trzyma znaku nauka→sprawdzian.

**Lekcja:** dzień pokazał, że laboratorium ma dziś ~80% ekspozycji w metalach (złoto + srebro) – jedna piła na złocie i jeden spadek srebra dały −359 $ na 13 transakcjach w 7 różnych botach. Dywersyfikacja „liczbą botów” nie działa, gdy wszystkie grają ten sam instrument; nowe pomysły nadal szukam poza metalami (indeksy, FX, krypto), ale dwa ostatnie kalendarzowe testy na indeksach (LUKA_IDX, INTRADAY_MOM) nie przeszły.

**Najlepszy:** LAB_Donchian_XAG **+809,06 $** (8 tr., PF 2,82). Aktywne: 25 botów + zbieracz memów (bez zmian). **START_LAB.ps1 nadal startuje tylko 18 pierwszych** – po restarcie serwera NFP_XAU, TOM_IDX i BTCW_IDX trzeba podnieść ręcznie (zgłoszenie z 05.12 czeka na decyzję).

## 2026-12-09 (noc 22, środa) – owijka „blokada danych” blokowała WSZYSTKIE zlecenia 7 botów złota (naprawione); werdykt RSI2_FX pozytywny; INSIDE BAR H4 na FX odrzucony

**Przegląd (konto demo botów 5058971085, trade_mode DEMO; Hexa/Turbo/Indeksy nietknięte – po 1 pozycji 830083/830099):** saldo 4672,87 $, kapitał 4593,46 $ (wczoraj 4845,76 / 4859,17). Lab MT5 wg `przeglad.py`: **−677,88 $** (326 zamkn. tr.; dzień **−138,81 $**). M8 257 tr. −1605,26 $ PF 0,64; POC 14 tr. −157,72 $; POC_Sesje 8 tr. −160,66 $.
- **Złoto 3786 → 3746 w nocy 08/09.12:** GoldenFox 830258/830259 −80,24 $ (2 × BE −0,13, potem SL −31,84 / −31,57 / −16,31 $), POC_Sesje 830250 −16,30 $, POC_Sesje1 830251 −31,53 $, POC_Londyn −6,31 $, M8 SL3 830229 −16,91 $.
- RSI2_FX: GBPUSD TP +12,48 $ → **20 tr., +110,80 $, PF 3,11 – werdykt pozytywny, zostaje** (spr. backtestu 1,37 / 1,10 – na żywo lepiej).
- SPIDI A/B (szef 08.12, osobne konta demo i terminale MT5_spidiA/B, magic 830280/830281) – działają (B SHORT @ 3767,96 → SL na wejście, A trailing za TP); **poza `przeglad.py`** (inne konta) – do policzenia osobno.
- **IBKR paper** (4002 ok, konto DU…): M8 11 tr. −490,83 $, H1 LONG @ 3788,48 otwarty (złoto 3755); INDA: 2. sygnał LONG 08.12 20:16 znów „Inactive” – niewypełniony (paper bez uprawnień do INDA? – do sprawdzenia przez szefa w portalu IB).
- **Kraken na sucho:** M8_D1 4 tr. +13,27 € (6 SHORT-ów, D15 na BE); MemyC 0 tr. (BTC 47,3k < EMA50 H4 50,4k).
- **eToro DEMO** (account=demo w odpowiedzi narzędzia): 0 pozycji; Kontra D1 GBPUSD – świeca 08.12 0,55 × ATR → brak sygnału; GOLD D1 – brak sygnału DCH. Arkusz bez zmian.
- **M9:** zbieracz 238,5k tokenów, 0 błędów; FalaB 12 tr. (3 trafne) −7,49 $ PF 0,39, 0 otwartych, 14 kandydatów bez sygnału; C 0 tr.

**🔧 Awaria (najważniejsze dziś):** łatka szefa z 08.12 20:15 (`C:\Hexa\lab\blokada_danych.py` – zakaz wejść na złocie 30 min przed / 15 po danych USD) owija `mt5.order_send` i woła oryginał jako `oryg(req, *a, **k)`. Biblioteka MetaTrader5 (funkcja w C) odrzuca pusty `**k` → zwraca `None` z błędem **(−2, „Unnamed arguments not allowed”)**. Skutek: od restartu 08.12 20:17 boty z łatką (M8_HexaTurbo, Londyn, NR4, Dolar, Dyw, POC_Kopie, POC_Londyn) **nie mogły otworzyć, zamknąć ani przesunąć SL** żadnej pozycji – nie tylko w oknie danych. Ślad: NR4 09.12 00:00 „BLAD zlecenia None (−2, …)” – sygnał stracony. Test na koncie demo zleceniem z wolumenem 0 (bez ryzyka): bez owijki 10014 „Invalid volume”, z owijką `None (−2)`. **Poprawka 1 linii** (`oryg(req)` gdy brak dodatkowych argumentów; kopia `.bak_20261209_owijka`), test ponownie: 10014 z owijką i bez; 7 botów zrestartowanych 02:27 (POC_Kronos nie działał – nie podnosiłem). Blokada w oknie danych dalej działa (ta sama gałąź kodu, nietknięta).
⚠️ **Dla szefa:** ta sama owijka jest wpięta w `launch_demo_boty.py` **Hexy i Turbo** (kopia .bak_20261208_blokada) – procesy Hexy/Turbo działają od 28.11, więc jeszcze jej nie załadowały. Kodu Hexy/Turbo nie ruszałem; poprawka siedzi w `blokada_danych.py`, więc po ich restarcie zlecenia będą działać. Bez tej poprawki pierwszy restart Hexy/Turbo zablokowałby im wszystkie zlecenia.

**Werdykty:** RSI2_FX ✅ (20 tr., PF 3,11). Wyłączonych: 0.

**Nowy pomysł (`narzedzia\backtest_noc22.py`, 80 przebiegów, MT5 H4 12 000 świec ≈ 8 lat, 5 par FX, koszt = spread, nauka/sprawdzian 70/30 po czasie):**
- **INSIDE BAR H4** – po świecy wewnętrznej zlecenie stop na wybicie świecy-matki; warianty: z trendem D1 (close vs SMA50), przeciw, oba kierunki, **kontrola: losowy kierunek**; TP 1 / 1,5 / 2 / 3R, SL druga strona matki.
- Wynik: „z trendem” traci prawie wszędzie (EURUSD nauka 0,75–0,99 / spr 0,67–0,90; GBPUSD 0,67–0,89 / 0,55–0,81; AUDUSD 0,83–0,86 / 0,64–0,98); jedyne pary nauka ≥ 1 i spr ≥ 1 (USDJPY „oba” 1,5–2R: 1,05–1,09 / 1,03–1,19; AUDUSD „oba” 3R 1,22 / 1,08) nie odróżniają się od kontroli losowej (USDJPY losowy 2R: 1,08 / 1,19).
- **Werdykt: odrzucony** – wybicie inside bara na FX H4 to szum + spread; żaden wariant nie bije losowego kierunku.
- Uwaga techniczna: `copy_rates_from_pos("EURJPY")` (symbol spoza Market Watch) zawiesił moje skrypty na kilka minut i spowolnił `initialize` (16,7 s) – boty działały dalej (dziennik terminala bez przerw), EURJPY wyrzucony z testu.

**Lekcja:** łatka „bezpieczeństwa” bez testu zlecenia potrafi wyłączyć cały handel po cichu – boty dalej „żyją” (proces, log), tylko nic nie otwierają. Każda owijka na `order_send` musi przejść test zleceniem z wolumenem 0 (retcode 10014) przed restartem botów.

**Najlepszy:** LAB_Donchian_XAG **+809,06 $** (8 tr., PF 2,82). Aktywne: 25 botów + SPIDI A/B + zbieracz memów (bez zmian).


## 2026-12-10 (noc 23, czwartek) – po cięciach szefa z 09.12 na koncie Lab zostały 3 boty; osierocone pozycje domknęły się same (−53,52 $); LUKA WEEKENDOWA FX – zamyka się, ale tylko w 1. godzinie

**Decyzje szefa z 09.12 (dziś pierwszy raz w dzienniku Lab):** 15:04 „połowę botów, te najgorsze wyłączyć, bo za bardzo zżera wszystko” (`wylacz_slabe_20261209.py`: M8_HexaTurbo, POC_Kopie, POC_Londyn, SK_2poz, SK_POC3, POC_Sesje ×4, NFP, TOM_IDX, BTCW_IDX, NR4) i 15:33 „zostawiamy tylko MT5 do stycznia” (`tylko_mt5_20261209.py`: RSI2_FX, POC_Sesje1, Pullback_D1, Dolar, IB_DCH_INDIA, IB_M8_XAU, KR_M8_D1, KR_M9_MemyC, DEX_M9_FalaB, KR_FALA_D1 + zbieracz memów, IB Gateway, Freqtrade). Kopie `lista.json.bak_20261209_polowa` / `_tylkoMT5`. **M8 i M9 – wstrzymane do decyzji szefa** (odhaczone w plan_boty.md). Na koncie Lab 5058971085 działają tylko: **LAB_Londyn_XAU, LAB_Donchian_XAG, LAB_Dyw_XAU** (+ SPIDI A/B i GoldenFox ×2 na własnych kontach demo, poza `przeglad.py`). CPU 59%, wolny RAM 6,4 GB.

**Przegląd (konto 5058971085, trade_mode DEMO):** saldo = kapitał **4509,95 $** (wczoraj 4672,87 / 4593,46), **0 otwartych pozycji** – w ogóle, także Hexa/Turbo (przeniesione 09.12 na własne konta 5060132576 / 116897246). Lab MT5 wg `przeglad.py`: **−743,88 $** (339 zamkn. tr., PF 0,87; dzień **−53,52 $**).
- **Z076 (osierocone pozycje) rozwiązało się samo** – wszystkie 5 pozycji wyłączonych botów domknęły się 09.12 na SL/TP: Pullback_D1 XAU SHORT SL **−111,80 $** (JPY wcześniej +10,14 $), M8 SL3 830229/830238 SL −41,27/−41,36 $, POC_Sesje_XAU −26,48 $, T_JPY_H1 +1,46 $. Do tego w dzień: BEZLIMIT 830255/830256 +27,44/+27,34 $, H_XAG_M30 +33,40 $, POC_Sesje1 +34,66 $, RSI2 GBPUSD +12,48 $. Nic do zamykania ręcznie.
- **Bilans końcowy M8 na MT5:** 265 tr., **−1595,26 $**, PF ~0,66. Tylko 2 warianty z ≥ 20 tr. skończyły z PF ≥ 1: T_JPY_H1 (22 tr., PF 1,22, +3,95 $) i H_XAU_M15_TP3 (25 tr., PF 1,06, +16,33 $). Złoto M15/M30 0,84–0,97; H4/D1 −700 $ z 3 zdarzeń (23.11 weekend, 04.12 NFP, 07.12 luka).
- Aktywne boty bez nowych transakcji od 04–07.12: Londyn 8 tr. +210,55 $ PF 2,59; Donchian_XAG 8 tr. +809,06 $ PF 2,82; Dyw 5 tr. +132,63 $ PF 3,29.

**Werdykty:** brak (żaden aktywny bot nie zamknął transakcji). Wyłączonych przez Lab: 0 (13 + 10 botów wyłączył szef 09.12 – to nie werdykty, lekcja niżej).

**Lekcja z M8 (podsumowanie po wyłączeniu):** logika Hexy/Turbo przeniesiona 1:1 na inne interwały nie dała przewagi na żywo – backtest złota M30/H1 (spr PF 1,3) był w całości zasługą trendu 2026, a na demo trafił na piłę 3750–3810 i trzy duże zdarzenia (weekend, NFP, luka poniedziałkowa), które zjadły −700 $ na H4/D1 przy 2–3 transakcjach na wariant. 20 wariantów naraz na jednym koncie + limit 30% = warianty głodziły się nawzajem (blokady „limit laboratorium” w logach codziennie). Na przyszłość: max 3–4 warianty na raz, limit $ na wariant, nie D1/H4 na złocie przez weekend.

**Nowy pomysł (`narzedzia\backtest_noc23.py` + `backtest_noc23b.py`, MT5 H1 50 000 świec ≈ 2018–2026, 11 instrumentów, koszt = spread świecy, nauka/sprawdzian 70/30 po czasie, kontrola: losowy kierunek):**
- **LUKA WEEKENDOWA** – poniedziałkowe otwarcie z luką ≥ k × ATR(H1) od piątkowego zamknięcia: „fade” (przeciw luce, TP = piątkowe zamknięcie, SL = 1–2 × luka), „za” (z luką) i losowy.
- **FX (EURUSD, GBPUSD, USDJPY, AUDUSD) – fade wygrywa wyraźnie i w obu połowach:** k 0,6–1,0, m 1: nauka PF 1,8–3,0 / sprawdzian 1,75–7,4 (n spr 18–56, trafność 70–78%), kontrola losowa 0,6–1,3; „za” 0,1–0,5. Indeksy, złoto, srebro – brak przewagi (fade złota spr 0,33–0,49 ❌).
- **Test odporności:** koszt ×3 / ×5 spreadu / +2 pipsy – przy wejściu na **otwarciu 1. świecy** dalej PF 1,0–6,3 w obu połowach (mediana spreadu 1. świecy 7–17 pkt, max 200+). Ale wejście na **otwarciu 2. świecy** (tak jak działa silnik Lab – po zamkniętej świecy) → nauka 0,6–1,4, sprawdzian 0,5–3,7 ❌ niespójne. **Cała przewaga siedzi w pierwszej godzinie po otwarciu** (niedziela ~22:00 UTC) – to powrót z „brudnej” ceny otwarcia, a nie wielodniowe domykanie luki.
- **Werdykt: warunkowy kandydat, NIE uruchomiony.** Działać mógłby tylko bot reagujący na pierwszy tick po otwarciu rynku (zlecenie w pierwszych minutach, przy realnym, szerokim spreadzie) – to inny typ bota niż silnik Lab. Po cięciu szefa z 09.12 (obciążenie serwera) nie dokładam nowego procesu bez jego zgody; jeśli szef zechce – bot `LAB_LukaPon_FX` (magic 830268, EUR/GBP/JPY/AUD, k = 1,0, SL = luka, TP = piątkowe zamknięcie, 0,5% ryzyka) do zbudowania przed otwarciem w niedzielę 14.12 i obserwacji spreadu na demo.

**Lekcja:** wynik backtestu na „open” pierwszej świecy tygodnia jest podejrzany z definicji – zawsze sprawdzić wariant z wejściem o świecę później; tu przewaga 3× spadła do zera.

**Najlepszy:** LAB_Donchian_XAG **+809,06 $** (8 tr., PF 2,82). Aktywne na koncie Lab: 3 boty (+ SPIDI A/B, GoldenFox ×2 na własnych kontach).


## 2026-12-11 (noc 24, piątek) – spokojna noc: 5 botów na koncie Lab, GoldenFox_Klasyk +88 $, Donchian_XAG w SHORT-cie srebra; luka weekendowa na M5 – przewaga zostaje tylko na EUR/JPY

**Stan (decyzje szefa z 09.12 obowiązują):** M8 i M9 wstrzymane (0 procesów, odhaczone w plan_boty.md). Procesy Lab: Londyn_XAU, Donchian_XAG, Dyw_XAU, GoldenFox_XAU, GoldenFox_Klasyk_XAU, SPIDI A/B (własne konta demo). CPU 38%, wolny RAM 6,4 GB. Poprawka do wpisu 10.12: GoldenFox ×2 (830258/830259) handlują na koncie Lab 5058971085, nie na osobnych kontach.

**Przegląd (konto 5058971085, trade_mode DEMO):** saldo 4598,05 $, kapitał 4659,26 $. Lab MT5 razem **−655,78 $** (343 tr., PF 0,89; dzień **+88,10 $**).
- GoldenFox_Klasyk (830259): 4 zamknięcia 10.12 (−26,04 / +57,26 / +56,88 / 0,00 $) → 9 tr., +22,05 $, PF 1,24.
- Donchian_XAG (830202): 10.12 19:00 SHORT XAGUSD @ 44,021 (SL 45,408 / TP 42,356), teraz +61,20 $; zamknięte bez zmian 8 tr. +809,06 $ PF 2,82.
- Londyn 8 tr. +210,55 $ PF 2,59, Dyw 5 tr. +132,63 $ PF 3,29, GoldenFox (830258) 5 tr. −32,45 $ PF 0,35 – bez nowych zamknięć.

**Werdykty:** brak (żaden aktywny bot nie ma ≥ 20 transakcji). Wyłączone: 0. Nowe na demo: 0 (szef 09.12 – bez nowych procesów).

**Pomysł nocy – dokończenie LUKI WEEKENDOWEJ (`narzedzia\backtest_noc24.py`, MT5 M5, EUR/GBP/JPY/AUD, fade luki ≥ 0,6 / 1,0 ATR H1, TP = piątkowe zamknięcie, SL = luka, wejście 0/5/10/15/30/60 min po otwarciu, koszt = spread świecy M5 ×1 / ×3):**
- Terminal daje tylko 50 000 świec M5 (od 04.2026) → **34 poniedziałki** na parę; sprawdzian 4–8 transakcji – wynik orientacyjny.
- Spread pierwszej świecy M5 po otwarciu (mediana): EUR 11, GBP 36, JPY 15, AUD 43 pkt; po 10–15 min spada do 0–11 pkt.
- **EURUSD i USDJPY** – przewaga trzyma się przy wejściu 5–60 min po otwarciu (nauka PF 1,5–5, sprawdzian prawie same trafienia, trafność 80–100%), także przy koszcie ×3.
- **AUDUSD i GBPUSD** – tylko wejście na pierwszej świecy; po 10–15 min sprawdzian PF 0,5–1,3 ❌.
- Wniosek: na H1 (noc 23) wejście godzinę później zabijało wynik, bo w pierwszej godzinie luka zwykle już się domyka; na M5 widać, że na EUR/JPY część luk domyka się wolniej. **Kandydat zawężony do EURUSD + USDJPY, wejście ok. 15 min po otwarciu (po zejściu spreadu)** – próbka za mała na demo bez zgody szefa; dalej NIE uruchomiony (decyzja 09.12 – obciążenie serwera). Do zrobienia przy zgodzie: walk-forward wg ZASADY_LAB (nauka 365 d / test 91 d) na H1 z wejściem na 2. świecy tylko EUR/JPY.

**Lekcja:** pierwsza świeca M5 po weekendzie ma spread 3–10× normalny – każdy test luki bez realnego spreadu pierwszych minut przesadza wynik; bot musiałby czekać, aż spread spadnie.

**Najlepszy:** LAB_Donchian_XAG **+809,06 $** (8 tr., PF 2,82) + otwarty SHORT +61 $.

