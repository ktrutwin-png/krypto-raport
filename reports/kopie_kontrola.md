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
