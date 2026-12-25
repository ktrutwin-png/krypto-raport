# Badanie: skaner trend / zygzak – automatyczne przełączanie SPIDI ↔ FOX

Data: 25.12.2026 · zlecenie szefa z 8.12 i 10.12 (odłożone), 24.12: „zrób teraz”.
**To tylko badanie – w botach i w Panelu nic nie zostało zmienione.**

## Werdykt

**Skaner NIE poprawia wyniku. Żadna z 27 sprawdzonych cech rynku – ani jako filtr, ani jako przełącznik „albo SPIDI, albo FOX” – nie pobiła na nieznanych danych prostego „oba zawsze razem”.**

- Sprawdzenie na ostatnich 40% danych (26.03.2025 → 27.11.2026): „oba razem” **+19 609 $ (+212,6 R)**, obsunięcie 3 347 $.
  Z 72 reguł wybranych na pierwszych 60% lepszy wynik dało **0**. Typowa reguła-filtr traciła ok. 3 000 $, typowy przełącznik ok. 8 000 $.
- Walk-forward (13 nieznanych kwartałów, 09.2023 → 11.2026): „oba razem” **+22 629 $ (+294,6 R)**.
  Skaner dobierany co kwartał od nowa: **+17 255 $** (−5 374 $), lepszy w 5 kwartałach, gorszy w 8.
  Przełącznik „tylko jeden bot naraz”: **+8 544 $** (−14 085 $), lepszy w 3 kwartałach, gorszy w 10.
- Żadna pojedyncza cecha (0 z 27) nie wyszła w walk-forward na plus względem „oba razem”.

Dlaczego: oba boty zarabiają w prawie każdym stanie rynku, a ich dzienne wyniki są od siebie niezależne (korelacja +0,07). Wyłączenie któregokolwiek zabiera więcej zysku, niż oszczędza strat. Gra razem sama jest najlepszym „skanerem”.

## 1. Punkt odniesienia

Złoto M15, 16.09.2022 → 27.11.2026 (4,2 roku, 1 084 dni sesyjne), 0,05 lota na bota, po koszcie spreadu.

| | wynik | w R | największe obsunięcie | transakcji | trafność | 2022 | 2023 | 2024 | 2025 | 2026 |
|---|---|---|---|---|---|---|---|---|---|---|
| SPIDI sam | +11 574 $ | +214,7 | 3 040 $ | 2 894 | 26% | +1 017 | +1 468 | −311 | +2 982 | +6 418 |
| FOX sam | +13 420 $ | +224,0 | 2 335 $ | 1 862 | 36% | +603 | +655 | +1 779 | +3 654 | +6 729 |
| **oba zawsze razem** | **+24 994 $** | **+438,7** | **3 347 $** | 4 756 | 30% | +1 620 | +2 123 | +1 469 | +6 636 | +13 147 |

- Dni na minusie: SPIDI 59%, FOX 50%, razem 50%.
- W teście z 11.12 było +25,7 tys. $ – tam FOX nie miał policzonego spreadu. Tu jest doliczony: 908 $ na 1 892 transakcjach.
- Dla skali: „jasnowidz”, który co rano zna wynik dnia, miałby +94 tys. $. Zapas istnieje, ale żadna cecha znana z góry go nie łapie.
- Ok. 80% zysku przypada na 2025–2026 (rajd złota). Pierwsze 60% dni dało +5 385 $, ostatnie 40% +19 609 $.

## 2. Co sprawdzałem (wszystko liczone tylko z danych znanych przed decyzją)

Decyzja raz dziennie, przed sesją:
- otwarcie dnia poza wczorajszym VAH–VAL; odległość otwarcia od wczorajszego POC,
- szerokość wczorajszego VAH–VAL i wczorajszy zakres dnia względem ATR dziennego (dzień „żywy”),
- ADX na H1 i H4, rozjazd średnich 20/50 na H1 i H4,
- efektywność ruchu (Kaufman) z 8, 24 i 48 godzin,
- siła trendu tygodniowego (8 tygodni) i miesięcznego (6 miesięcy), zgodność kierunku tygodnia i miesiąca,
- dzień ważnych danych USA i dzień po nich, dzień po szarpnięciu na danych USA.

Decyzja w trakcie dnia (do tej godziny grają oba, potem tryb wg stanu):
- 10:00 serwera (start Londynu) i 15:00 serwera (po Londynie): czy 2 / 4 / 8 świec M15 zamknęło się poza wczorajszym VAH/VAL, efektywność ruchu od północy, zakres dnia względem ATR,
- 17:30 serwera: czy było szarpnięcie na danych USA.

Dla każdej cechy dwa rodzaje reguł:
- **filtr** – w danym stanie rynku gra SPIDI, FOX, oba albo żaden (wybór z okresu nauki),
- **przełącznik** – zawsze dokładnie jeden bot (pomysł szefa: zygzak → SPIDI, trend → FOX, albo odwrotnie – wybór z okresu nauki).

## 3. Reguły wybrane na 60% → sprawdzenie na 40%

„Oba razem” na teście: +19 609 $ (+212,6 R), obsunięcie 3 347 $.

Najlepsze filtry wg okresu nauki:

| reguła | nauka (do „oba”) | test | test do „oba” | obsunięcie | przełączeń |
|---|---|---|---|---|---|
| tydzień i miesiąc w różnych kierunkach → żaden bot | +1 307 $ | +11 314 $ (+176,5 R) | **−8 295 $** | 2 572 $ | 20 |
| mała efektywność ruchu do 10:00 → tylko FOX | +828 $ | +18 172 $ (+179,1 R) | −1 437 $ | 3 344 $ | 240 |
| efektywność 48 h wysoka → tylko FOX | +602 $ | +15 590 $ (+161,3 R) | −4 019 $ | 2 733 $ | 152 |
| nie było wczoraj szarpnięcia → tylko FOX | +409 $ | +15 327 $ (+143,0 R) | −4 282 $ | 2 812 $ | 158 |
| o 15:00 dwie świece poza VAH/VAL → tylko FOX | +253 $ | +17 756 $ (+198,6 R) | −1 853 $ | 3 347 $ | 520 |
| po szarpnięciu dziś (od 17:30) oba, bez szarpnięcia tylko FOX | +147 $ | +19 284 $ (+200,4 R) | −325 $ | 2 980 $ | 630 |

Najlepsze przełączniki „jeden bot naraz”:

| reguła | nauka (do „oba”) | test | test do „oba” | obsunięcie |
|---|---|---|---|---|
| o 15:00 dwie świece poza VAH/VAL → FOX, inaczej SPIDI | −143 $ | +17 576 $ (+201,1 R) | −2 033 $ | 3 570 $ |
| o 15:00 cztery świece poza → FOX, inaczej SPIDI | −422 $ | +17 156 $ (+200,0 R) | −2 453 $ | 3 565 $ |
| mała efektywność do 10:00 → FOX, inaczej SPIDI | −469 $ | +13 711 $ (+129,3 R) | −5 898 $ | 3 087 $ |

Przełącznik był gorszy od „oba razem” już w okresie nauki – w każdej z 59 wersji. Niektóre reguły zmniejszały obsunięcie (np. do 2 233–2 572 $), ale zawsze kosztem 2–8 tys. $ zysku.

## 4. Walk-forward (nauka 365 dni → 91 nieznanych dni, krok 91 dni, 13 kwartałów)

| | wynik | do „oba razem” | obsunięcie | kwartały lepsze / gorsze |
|---|---|---|---|---|
| **oba zawsze razem** | **+22 629 $ (+294,6 R)** | – | 3 347 $ | – |
| skaner-filtr, najlepsza cecha co kwartał | +17 255 $ (+256,5 R) | −5 374 $ | 3 420 $ | 5 / 8 |
| skaner-filtr, tylko cechy dzienne | +16 260 $ (+228,8 R) | −6 369 $ | 3 427 $ | 5 / 8 |
| skaner-filtr, tylko cechy w trakcie dnia | +18 751 $ (+256,9 R) | −3 878 $ | 2 608 $ | 4 / 9 |
| przełącznik, najlepsza cecha co kwartał | +8 544 $ (+114,0 R) | −14 085 $ | 3 208 $ | 3 / 10 |
| przełącznik, tylko cechy w trakcie dnia | +16 176 $ (+233,0 R) | −6 453 $ | 3 291 $ | 3 / 10 |

Najbliżej zera były: efektywność ruchu do 10:00 (−130 $) i „dwie świece poza VAH/VAL o 15:00” (−543 $) – czyli w najlepszym razie skaner nic nie daje.

## 5. Obserwacje szefa a liczby

- **„FOX zarabia w trendzie” – potwierdzone.** Gdy o 10:00 dwie świece M15 są już poza wczorajszym VAH/VAL, FOX zarabia prawie wszystko (wejścia po 10:00): nauka +1 751 $, test +5 070 $; gdy cena jest w środku: +781 $ i +154 $. Ale w środku nadal jest na plusie, więc wyłączanie go nic nie daje.
- **„SPIDI stoi w dni szarpnięcia” – w teście się nie potwierdza.** Po szarpnięciu na danych USA (od 17:30) SPIDI zarabia więcej (nauka +494 $, test +2 470 $) niż bez niego (−146 $, +324 $). Powód: SPIDI 2.0 to nie tylko odbicia od ścian – ma też wejścia za przebiciem i odwrócenie po wybitym odbiciu, i to one zarabiają w dni ruchu. SPIDI sam się „przełącza”.
- **SPIDI rozbity na części** (nauka / test): odbicia +450 $ / +5 867 $, przebicia z odwróceniami +1 306 $ / +3 951 $. Skaner filtrujący osobno odbicia, przebicia i FOXa: z 42 reguł 3 były lepsze na teście (najwyżej +660 $), w walk-forward 0 z 27 cech na plus, wersja automatyczna −7 627 $.
- **Jeden słaby trop: odbicia SPIDI w dzień po ważnych danych USA** – na minusie w obu okresach (nauka −505 $, test −660 $, razem 245 transakcji SPIDI w takie dni). To zgodne z zasadą szefa z 11.12 („po ważnej wiadomości wczorajsze ściany nie mają sensu”). Ale: kalendarz w badaniu jest przybliżony, kwota mała (ok. 3% wyniku), walk-forward tego nie potwierdził (−2 242 $). Za mało, żeby wdrażać.

## 6. Jak liczone i czego nie wiemy

- Dane: `C:\Hexa\quant\badania\dane\XAUUSD_M15.pkl` (25.08.2022 → 27.11.2026, czas serwera). Terminale MT5 nie były dotykane.
- SPIDI: silnik `C:\Hexa\lab\bt_spidiA_kompas.py` w ustawieniach SPIDI 2.0 (kopia bez łączenia z MT5, z dopisanym ryzykiem w $ do liczenia R). FOX: lista transakcji z testu 11.12 (`bt_poc_wyjscie.py`, FOX bez Londynu) + doliczony spread.
- R = wynik transakcji podzielony przez jej ryzyko do stop lossa (FOX: 2 × ATR; SPIDI: odległość wejścia od SL).
- Skaner działa jak filtr nowych wejść: bot liczy swoje sygnały cały czas „na sucho”, skaner tylko pozwala albo nie pozwala wejść.
- Koszty: tylko spread z danych. Bez poślizgu i punktów swapowych.
- Kalendarz danych USA: na serwerze jest tylko bieżący tydzień, bez historii. Użyłem przybliżenia (Fed i CPI z listy, NFP = pierwszy piątek miesiąca) oraz dokładnej miary z wykresu: szarpnięcie ≥ 3× zwykła świeca o 14:30 / 16:00 NL (definicja z 11.12).
- Dane kończą się 27.11.2026 – ostatnie cztery tygodnie (w tym trudny tydzień 14–18.12) nie są w badaniu.
- Wyniki przy 0,05 lota na bota. Na Panelu SPIDI gra 0,02 – kwoty SPIDI trzeba przeliczyć × 0,4.
- Silnik SPIDI na M15 jest przybliżeniem wejść z M1 (jak we wszystkich dotychczasowych testach).

## 7. Wniosek

1. **Zostawić AUTO = SPIDI + FOX razem, bez skanera.** Automatyczne przełączanie obniża wynik.
2. Ręczne przełączanie „dzień zygzaka → SPIDI, trend → FOX” też nie ma oparcia w danych – wersja „jeden bot naraz” była najsłabsza ze wszystkich.
3. Trop do obserwacji, bez wdrożenia: odbicia SPIDI w dzień po ważnych danych USA. Żeby to rzetelnie sprawdzić, trzeba zacząć zapisywać historię kalendarza (dziś `tydzien.json` jest nadpisywany co tydzień).

Skrypty: `tools/badania/skaner_trend_zygzak.py`, `tools/badania/skaner_zrob_silnik.py`. Pełny wydruk na serwerze: `C:\Hexa\lab\skaner\skaner.log`.
