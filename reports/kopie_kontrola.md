# Kontrola kopii zapasowych i skan bezpieczeństwa (miesięczna)
Zasada 3 kopii (szef 13.11) + skan trivy (szef 17.11). Wszystko sprawdzane NA SERWERZE (vmi3737651), laptopa nie sprawdzamy (szef 22.11/25.11).

## 2026-12-01 11:35 (serwer, CET)

| # | Punkt | Wynik | Szczegóły |
|---|---|---|---|
| 1 | Kopia nocna poza serwerem | ⚠️ | Zadanie „Hexa Kopia dzienna” 03:30 (C:\Hexa\narzedzia\kopia\kopia_dzienna.ps1 → ZIP → Taildrop na laptop). **Ostatnia kopia wysłana poza serwer: 29.11 05:02** („WYSLANO na laptop”). 30.11: ZIP 5,2 GB powstał (poprawny, ZIP64), ale w logu brak linii ZIP/WYSLANO → nie wyszedł z serwera. 1.12: ZIP 3,1 GB **niedokończony** (brak końca archiwum – nie da się z niego odtworzyć), folder staging został, zadanie zakończone kodem 0xC000013A (przerwane) ok. 05:13 – w nocy RAM-straż wstrzymywała procesy (wolne 0,5–0,7 GB). Przez przerwania nie działa też sprzątanie: na C leży 5 ZIP-ów (~21 GB; wolne 63 GB). Zawartość (ZIP 29.11, 51 476 plików): boty (boty_poprawki 93, MT5_boty 2088, kraken-boty 154, MT5 Experts/presety 506) ✅, ORB (orb-src 1874, orb-rdzen 936) ✅, książka (Claude-telefon/ksiazka – 2 pliki) ✅, konfiguracje (344) ✅, raporty (1270) ✅; sekrety celowo poza kopią (sejf, .env, klucze). **Próbne odtworzenie**: Hexa/narzedzia/START_WSZYSTKO.ps1 z ZIP 29.11 → folder tymczasowy, SHA-256 eb916489…a6c7d = oryginał ✅ ZGODNE. |
| 2 | Migawka serwera w Contabo | ⚠️ | Nie da się sprawdzić z serwera (brak dostępu do panelu/API Contabo) – **szef musi zerknąć w panel Contabo → Snapshots** (czy jest i z jakiej daty). |
| 3 | START_WSZYSTKO.ps1 -Sprawdz | ✅ (3 drobne) | Plik jest (22.11). 19 składników OK (MT5, MT5 BOTY, Hexa, Turbo, Indeksy, Panel TG, skanery, Kraken ×2, Kraken Pro, IB Gateway zalogowany – API 4002, rój, rdzeń Hexy 8774, głos, Laboratorium…). BRAK: IBKR Szybki (paper), IBKR warianty TP (na sucho), Memy-zbieracz M9 (Lab) – prawdopodobnie wstrzymane przez RAM-straż w nocy. |
| 4 | Telefon | ⚠️ | adb łączy (100.84.162.93:5555, model 2506BPN68G) ✅. APK ORB na serwerze: C:\Hexa\orb\ORB_rdzen.apk (26.11) + źródła, aplikacja com.hexa.orb zainstalowana ✅. Albumy Erl.grey83 i Szef na telefonie są **puste** (tylko pliki w koszu z 13.11) – nic nowego do skopiowania; ostatnia kopia telefonu na serwerze: C:\Hexa\wspomnienia\telefon_2026-11-28 (412 plików, ręczna). Folder C:\Hexa\kopia_telefon pusty – **brak automatycznej kopii telefonu** i **brak kopii ustawień Hexy** (dane aplikacji). |
| 5 | Skan bezpieczeństwa (trivy) | ✅ | trivy_skan3.ps1 11:20: boty, freqtrade, ktrut, system – **0 HIGH/CRITICAL**. Brak zgłoszeń dla Mechanika z tego punktu. |

**Do naprawy (max 3):**
1. Kopia nocna przerywana 30.11 i 1.12 → ostatnia kopia poza serwerem z 29.11 (Z062 dla Mechanika: przyczyna przerwania – RAM/limit, sprzątanie ZIP-ów i staging, ponowna wysyłka).
2. Migawka Contabo – szef sprawdza w panelu.
3. Telefon: brak automatycznej kopii albumów/ustawień Hexy (kopia_telefon pusta) – do dopisania w kopii nocnej.

Uwaga: pliki robocze kontroli na serwerze: C:\Hexa\narzedzia\kontrola_kopii_1–4 (.ps1/.py/.txt); odtworzony plik w C:\Users\Administrator\AppData\Local\Temp\1\odtw_gb5ptyar (nic nie usunięto).

## 2027-01-01 11:25 (serwer, CET)

| # | Punkt | Wynik | Szczegóły |
|---|---|---|---|
| 1 | Kopia nocna poza serwerem | ⚠️ | Zadanie „Hexa Kopia dzienna” 03:30 (Ready, następne 02.01 03:30). **Ostatnia kopia wysłana poza serwer: 31.12 05:10** (ZIP 4809 MB, „WYSLANO na laptop”). 7 nocy: 25.12–31.12 ✅ (ZIP kompletny + WYSLANO każdej nocy). **01.01: ZIP 3650 MB niedokończony** (brak końca archiwum, log „BLAD: ZIP uszkodzony - nie wysylam”) – **na C zostało tylko 5,7 GB wolnego** (alarm < 20 GB; 01.12 było 63 GB), zapis ZIP-a prawdopodobnie zabrakło miejsca. ZIP rośnie znów: 24.12 2,5 GB → 30–31.12 4,8 GB (przebieg 03:30→05:10, blisko limitu PT2H). Retencja działa (3 kompletne: 29.12, 30.12, 31.12 + 1 urwany 01.01; C:\Hexa\kopie 17,2 GB). Zawartość ZIP 31.12 (45 157 plików): boty (boty_poprawki 110, MT5 2268, kraken-boty 154) ✅, ORB (orb-src 1874, orb-rdzen 946) ✅, książka (ksiazka 2) ✅, konfiguracje 327 ✅, raporty 2462 ✅; największe w kopii: glosy32/33/34 (~2,4 GB nieskompr.), prywatne/zrzuty_telefon_2026-12-11 0,58 GB. **Próbne odtworzenie**: Hexa/narzedzia/START_WSZYSTKO.ps1 z ZIP 31.12 → folder tymczasowy, SHA-256 d004cf34…6dce90 = oryginał ✅ ZGODNE (folder próbny usunięty). |
| 2 | Migawka serwera w Contabo | ⚠️ | Nie da się sprawdzić z serwera – **szef musi zerknąć w panel Contabo → Snapshots**. Ostatnia znana migawka „po-naprawach-15-11” (auto-usuwanie po ~30 dniach, przed migracją na VPS 6 z 28.11) – najpewniej już jej nie ma. |
| 3 | START_WSZYSTKO.ps1 -Sprawdz | ✅ (1 uwaga) | Plik jest (23.12). 14 składników OK (dcremote, Wydatki, Głos Hexy, Rdzeń Hexy 8774, MT5 Panel AUTO, MT5 BOTY, Hexa, Turbo, Panel Telegram, Wykres, SL ręczny, Linie MT5 telefon, Rój straż, Laboratorium). UWAGA: **IB Gateway nie zalogowany (brak API na porcie 4002)**. |
| 4 | Telefon | ⚠️ | adb łączy (100.84.162.93:5555, 2506BPN68G) ✅. ORB com.hexa.orb 7.37p (aktualizacja 24.12) = C:\Hexa\orb\ORB_rdzen.apk 24.12 ✅ na serwerze – ale **APK nie trafia do kopii nocnej** (*.apk wykluczone), źródła orb-src/orb-rdzen są. Albumy Erl.grey83 i Szef na telefonie puste (0 plików) – nic do skopiowania; ostatnia kopia telefonu na serwerze: wspomnienia\telefon_2026-11-28 (412 plików) + prywatne\zrzuty_telefon_2026-12-11. **C:\Hexa\kopia_telefon nadal pusty – brak automatycznej kopii telefonu i ustawień Hexy** (bez zmian od 01.12). |
| 5 | Skan bezpieczeństwa (trivy) | ⚠️ | trivy 0.76.2 (C:\Hexa\narzedzia\trivy\trivy.exe), baza podatności zaktualizowana 11:20. boty 0 ✅; **freqtrade 4** (orjson 3.13.0: CVE-2026-120506 CRITICAL, CVE-2026-111182 HIGH, CVE-2026-111186 HIGH – brak poprawionej wersji; pyarrow 26.0.0: CVE-2026-111497 CRITICAL → 26.0.1); **ktrut 2 i system 2** (lightgbm 4.7.0 CVE-2026-92786 HIGH – brak poprawki; transformers 5.15.1 CVE-2026-145808 HIGH → 5.25.0). Zgłoszenie Z098 dla Mechanika; bibliotek nie ruszałem. |

**Do naprawy (max 3):**
1. Dysk C 5,7 GB wolnego → kopia 01.01 urwana (Z097 dla Mechanika: co zajmuje C poza C:\Hexa – np. 6 zrzutów IB C:\Jts\*.mdmp ~5,5 GB, worktree wt17–wt22; odchudzić kopię – glosy32/33/34; PT2H na styk).
2. Migawka Contabo – szef sprawdza w panelu (pewnie brak aktualnej).
3. Trivy: 4 HIGH/CRITICAL w freqtrade + 2 w Pythonie ktrut/system (Z098) – poprawki: pyarrow 26.0.1, transformers 5.25.0; orjson/lightgbm czekają na wydanie poprawki.

Uwaga: pliki robocze kontroli: C:\Hexa\narzedzia\kontrola_kopii_2027_1–3 (.ps1/.py/.txt). Nic nie usunięto poza trivy_skan3.done i folderem próbnego odtworzenia.

(02.01.2027 04:5x Mechanik: wpis 01.01 nałożony z łatki C:\Hexa\narzedzia\kontrola_kopii_2027.patch – push z chmury się nie udał, Z099)
