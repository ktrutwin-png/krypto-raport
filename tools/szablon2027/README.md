# SZABLON 2027 – Reelsy 18:00 i karuzele 10:00 (szef 1.01.2027: „zostawiamy tak, jak zrobiłeś”, głos „zastosuj go wszędzie”)

> **OCENA GEMINI (szef 2.01.2027):** przed filmem 18:00 przeczytaj reports/gemini_oceny/<wczoraj>.md i wprowadź jedną poprawkę „JEDNA NA JUTRO” (szczegóły: tools/hf18/README.md, sekcja „Ocena Gemini”). Hook bez zmian do 6.01, 7.01 tylko zmiana głosu.

> **KANAŁ HEXY NA TELEGRAMIE POD KAŻDYM POSTEM (szef 2.01.2027 14:21; wraca zasada z 29.11.2026, która nie była wdrożona):**
> 1. **Pierwszy komentarz = Hexa.** Zaraz po publikacji KAŻDEGO posta (karuzela 10:00, film 18:00 – obie wersje trial, film Hexy w niedzielę, odcinek serialu) dodaj Windsor `instagram_create_comment` pod nowym postem, dokładnie ten tekst:
>    `🟡 Hexa here. I post gold and the dollar every hour, with sources. Free on Telegram: t.me/hexa_erlgrey83 (tap the link in our bio).`
>    Ma to być pierwszy komentarz – dodaj go od razu, zanim zrobisz cokolwiek innego. Gdy się nie uda, ponów raz, potem wpis w reports/zgloszenia.md (publikacji nie wstrzymuj).
> 2. **Opis (caption):** przedostatnia linia przed hasztagami: `Free hourly gold & dollar map on Telegram: Hexa Business Info (link in bio).` – od dziś, we wszystkich postach.
> 3. **W samym filmie 18:00:** krótka wzmianka na końcu (napis na ostatniej planszy `Hourly gold map · Telegram: Hexa Business Info` + pół zdania lektora) **dopiero od 8.01.2027** – do 6.01 trwa test hooków, 7.01 zmienia się głos (jedna zmiana naraz). Slajdów karuzeli 10:00 nie zmieniamy (szef 2.01: „bardzo mi się podoba”).
> Tylko informacja: zero obietnic zysku i sygnałów. Link w komentarzu na Instagramie nie jest klikalny, dlatego zawsze dopisek „link in bio”.

Wzór: `reel_wzor_2027-01-01.html` (gotowy film: `wzor_2027-01-01.mp4`, 27,6 s). Makieta z diagnozą i karuzelą: https://claude.ai/artifact/NnddHTisjxXS711CDHYi49

## Dlaczego (dane 3.12–1.01, Windsor)
Reelsy średnio 17 wyświetleń, ostatnie 3–9; 70% przewija w 3 s (ostatnie: 100%); 0 udostępnień. Przyczyny: hook bez konkretu, postać AI za każdym razem inna, liczby słowami w napisach, za dużo warstw, kolor dnia zamiast stałej marki, tabela zamiast jednej myśli.

## Głos – JEDEN wszędzie
- edge-tts `en-US-AndrewNeural`, tempo **+4%**, pitch +0 Hz. To jest teraz domyślne w `tools/reel/lektor.py` i w `tools/kino/kino.py` (pole "kto" nie zmienia już głosu).
- Jeden lektor w całym filmie. Bez drugiego głosu (Hexa/Sonia, Christopher) w Reelsach i raporcie. Serial Hexy w sobotę – bez zmian, dopóki szef nie zdecyduje inaczej.
- W chmurze lektor.py sam dokłada CA proxy (certifi) i ponawia do 4 razy przy błędzie 1006.

## Wygląd (stały, codziennie ten sam)
- Tło `#0A0E17`, marka złoto `#F2C14E`, wzrost `#3DDC97`, spadek `#FF6B6B` (zawsze ze strzałką ▲/▼), tekst biały. Neon tylko jako akcent: poświata linii wykresu, miękka plama koloru za liczbą. **Bez kolorów dnia.**
- Czcionki (szef 1.01.2027: „szóstka, ten górny”): **wszystkie złote nagłówki = DM Serif Display Italic** (krój jest WBUDOWANY we wzory jako @font-face base64 – kopiowanie wzoru do out/ niczego nie psuje; pliki źródłowe w tools/szablon2027/fonts/; klasy `.hd.gold`, `.big.gold`, `.ttl.gold`), pisane normalnie, NIE wielkimi literami. Liczby w złotych ramkach, ceny, tabele, napisy i drobny tekst = Inter 700–900 (`tabular-nums`). Nowy nagłówek = skopiuj blok @font-face ze wzoru.
- Stała ramka: cienki złoty pasek postępu u góry, **znak Ensō (marka/Enso_znak_wodny.png) w miejscu kółka „EG” z wzoru** + „MARKET BRIEF” + data, na dole źródło danych + „Not financial advice”.
- **Bez postaci AI szefa i bez scen AI za danymi.** Tło = nasz prawdziwy wykres / liczba. Zdjęcia prawdziwych polityków: tylko oficjalne, wolne od praw (Biały Dom, UE, Wikimedia z licencją) i tylko gdy szef je dostarczy; nigdy generowane sceny z prawdziwymi osobami. Budynki instytucji (Fed, Biały Dom, mennica) w tle karty newsa – dozwolone.

## Budowa filmu 18:00 (20–28 s, 1080×1920, 30 fps)
1. 0–4 s HOOK w stylu „premium złoto” (szef 1.01.2027: „takie grafiki chciałbym mieć też w filmach”): tło pasujące do tematu z generatora (jak w karuzeli 10:00; powolny najazd 6%), znacznik daty/tematu, nagłówek złotym gradientem krojem DM Serif Display Italic (max 2 linie, ~112 px), kluczowa liczba w złotej ramce. Ta klatka = okładka Reela. Lektor od 0,25 s. Wzór: reel_wzor_zloty_hook.html / reel_zloty_hook.mp4.
2. WYKRES: prawdziwe dane (CoinGecko / Twelve Data / MT5), linia rysuje się ~2,5 s, potem etykiety High / Low / Now.
3. KONTEKST: jedna duża liczba (licznik) + 2 karty.
4. WHY IT MATTERS / lekcja: nagłówek + złota ramka + 2 punkty (jedna lekcja, jeden krok dla widza).
5. YOUR CALL – znowu „premium złoto”: rozmyte tło tematu, pytanie złotym gradientem (R19) + ▲ Yes / ▼ No + znak Ensō + @erl.grey83 „One market fact a day. No hype.” **Sceny 2–4 też mają bogate tło tematu** (szef 1.01.2027: „wcześniej było bardziej kolorowe… cofnęliśmy się” – patrz niżej).
- Pomiar: przez pierwszy tydzień (2–8.01.2027) w reports/test_18_krotkie.md skip rate (3 s), średni czas oglądania i wyświetlenia każdego filmu – porównanie z grudniem (skip 70–100%).
- Napisy: całe zdania, najwyżej 2 linie, **liczby cyframi** ($49,534, nie „forty-nine…”), strefa y 1420–1600 px, prawy margines 190 px (ikony IG).
- Rotacja tematów 18:00 z tools/reel/README.md zostaje; zmienia się wygląd, głos i budowa.
- Muzyka i GŁOŚNOŚĆ (szef 1.01.2027: „głos odrobinę głośniej”): `python tools/reel/music.py <T+0.6> calm`; lektor volume 2.3 + acompressor (threshold −18 dB, ratio 3, makeup 2), muzyka volume 0.10 (ok. −20 dB), fade out 1,8 s; całość loudnorm I=−12.5 TP=−1.2. Wzór filtra: tools/szablon2027/miks_glosu.txt.

## Karuzela 10:00 (szef 1.01.2027: „3–4 zdjęcia z różnymi informacjami, a na końcu tablica z naszymi kryptowalutami i cenami – nie ile posiadamy, tylko same ceny”; „każda informacja musi pasować do tła”)
Wzór: tools/szablon2027/karuzela_wzor/ (k.html + shot.js, gotowe slajd1–5.jpg z 1.01.2027). 5 slajdów 1080×1350:
- **Slajdy 1–4: jeden news na slajd**, styl „premium złoto” jak infografika Fed: sam znak Ensō (bez napisu „ENSŌ”) + @erl.grey83 u góry, numer slajdu, znacznik daty/tematu, wielki złoty nagłówek DM Serif Display Italic (max 2 linie), kluczowa liczba w złotej ramce, 1–2 linie faktów z liczbami, na dole źródło + „Image: AI illustration” + „Not investment advice”.
- **Tło MUSI pasować do treści**: Fed → budynek Fedu; Kongres/Senat → Kapitol; UE → Parlament Europejski; złoto → skarbiec ze sztabkami; bitcoin → złota moneta BTC; altcoiny → spadające/rosnące monety bez znaków; bank → budynek banku. Generuj `hexa_gen.py obraz "<opis>, no people, no text, no letters" 9:16 <nazwa>` na serwerze. OBEJRZYJ tło: zły symbol (np. znak BTC przy slajdzie o XRP), pseudo-logo, zniekształcenia = generuj ponownie. Nie rysujemy ani nie generujemy logotypów marek (Binance itd.) – nazwa jest w nagłówku; wyjątek: oficjalny plik znaku XRP, patrz niżej.
- **Bez prawdziwych osób** (polityków, prezesów) – ani generowanych, ani ściągniętych z sieci. Osoba = nazwisko i cytat dużym napisem, w tle jej instytucja.
- **Slajd 5: „OUR WATCHLIST”** – tablica WSZYSTKICH naszych coinów (BTC, ETH, XRP, SOL, XLM, HBAR, ALGO, ONDO, XDC + złoto XAUT): cena, 24h, 7d, ▲ zielone / ▼ czerwone. **Tylko ceny, nigdy ilości ani wartości portfela.** Dane z jednego źródła i jednej chwili (CoinGecko), godzina na slajdzie.
- Tylko potwierdzone fakty; liczby wpisuje agent (nigdy tekst z generatora obrazów).
- **Znak XRP (szef 2.01.2027: „fajnie mieć autentyczność na kanale”):** przy newsie o XRP wstaw OFICJALNY znak z zestawu XRPL Brand Kit 2026 – plik `tools/szablon2027/xrp/xrp_symbol_white.svg` (biały, na ciemnym tle). Karuzela: `<img class="sym" src="…/xrp_symbol_white.svg">` nad znacznikiem daty (CSS `.sym{display:block;height:96px;margin:0 auto 28px}`); film: nad nagłówkiem hooka, wysokość ok. 120 px. Zasady z oficjalnych wytycznych („It should not be manipulated or recreated”): **tylko ten plik, bez zmian** – nie przerysowuj, nie koloruj (żadnego złota), nie obracaj, nie nakładaj na monetę, nie generuj AI; tylko biały albo czarny, wolne pole wokół min. 1/4 wysokości, min. 20 px, dobry kontrast z tłem. Sama nazwa „XRP” w nagłówku – bez ograniczeń. Inne logotypy (giełdy, firmy, inne coiny poza ₿) – dalej nie.

## Render
`node tools/szablon2027/render.js <plik.html> <folder_klatek>` (strona musi mieć `window.TOTAL` i `setT(t)`), potem ffmpeg: klatki 30 fps + audio, libx264 `-preset veryfast -crf 20`. Przed publikacją obejrzyj klatki z każdej sceny (nakładanie, ucięte napisy).

## Infografika tygodnia (szef 1.01.2027 – styl „premium złoto”)
Wzór: tools/szablon2027/infografika_fed_wzor.html (Fed 9.12.2026). 1080×1350. Tło: ilustracja AI budynku/instytucji (Fed, Biały Dom, mennica) z generatora na serwerze (`hexa_gen.py obraz "..." 9:16`), bez ludzi i bez napisów. Na górze Ensō + @erl.grey83, wielki złoty tytuł, kluczowa liczba w złotej ramce, 3 fakty z liczbami, „What's next” bez prognoz ceny, źródło + „Image: AI illustration” + NOT INVESTMENT ADVICE. Tylko potwierdzone fakty z oficjalnego źródła.

- Szef 1.01.2027: znak Ensō zawsze BEZ napisu „ENSŌ” obok – sam znaczek.

## Efekty dźwiękowe (szef 1.01.2027: „tak, rób”) – Earshot (MIT, darmowy, CPU)
- Instalacja (chmura lub serwer): `pip install --break-system-packages "earshot @ git+https://github.com/Leonxlnx/earshot"`; dźwięk: `earshot make "<opis>" -o plik.wav`. Gotowe pliki w `tools/szablon2027/sfx/` (whoosh, whoosh_deep, hit, tick, ding, coin) – można używać bez instalacji.
- Rozstaw w filmie 18:00 (wzór: reel_zloty_hook.mp4): `hit` przy złotej ramce hooka (~0,33 s, g 0.55); `whoosh` 0,15 s PRZED każdą zmianą sceny (g 0.45); `whoosh_deep` pod rysowanie wykresu (g 0.22); `tick` co 0,16 s przy liczniku (g 0.25, max 7); `ding` gdy wskakują karty (g 0.18); `hit` cichszy (0.35) na scenę YOUR CALL.
- Miks: ścieżka SFX jako 3. wejście amix obok lektora i muzyki (volume 0.9), dalej loudnorm I=−12.5 jak wyżej. Efekt nigdy nie zagłusza słowa: nie kładź hit/ding na pierwsze słowo zdania.

## Trial Reels – test hooków na obcych (szef 1.01.2027: „tak, rób”), od pon 4.01.2027
- Windsor `instagram_create_video_post` z `trial_params: {"graduation_strategy": "SS_PERFORMANCE"}` – Reel widzą najpierw tylko nieobserwujący; Instagram sam udostępnia go obserwującym, jeśli się sprawdzi.
- Film 18:00 = **2 wersje** różniące się TYLKO hookiem (0–4 s: inny nagłówek / inna liczba / inne pierwsze zdanie lektora), reszta identyczna. Obie jako Trial Reels o 18:00 i 18:05. Opis ten sam.
- `is_ai_generated: true`, gdy w filmie jest tło z generatora AI (etykieta „AI info” – uczciwie wobec widza).
- Następnego dnia ok. 17:00: z Windsor (media_views, media_reach, media_reel_skip_rate, media_reel_avg_watch_time) dopisz obie wersje do reports/test_18_krotkie.md (kolumna „hook A / hook B”). W niedzielę jedna linia DO RAPORTU: który typ hooka wygrywa (pytanie / liczba / kontrast / news).
- Limit: Instagram ma osobny dzienny limit trial reels. Gdy publikacja jako trial odmówi – opublikuj wersję A normalnie i zapisz to w dzienniku.
- Karuzela 10:00 idzie normalnie (nie jako trial), żeby profil był aktywny dla obserwujących.

## Prawdziwe zdjęcia miejsc i nagrania dźwięków – Openverse (szef 1.01.2027)
- Na SERWERZE (z chmury API daje 429): `python C:\Hexa\narzedzia\openverse.py obraz "federal reserve building" 5` albo `... dzwiek "whoosh" 5`. Pliki + `.txt` z podpisem w `C:\Hexa\generatory\openverse\`.
- Licencje: obrazy CC0 / PDM / CC BY, dźwięki CC0 / PDM. **CC BY = podpis obowiązkowy** na grafice lub w opisie: „Photo: <autor>, CC BY 2.0 (Openverse)”.
- Tylko budynki, miejsca, rzeczy i dźwięki. **Nigdy zdjęć prawdziwych osób.** Obejrzyj każdy plik przed użyciem (część wyników to ilustracje, nie zdjęcia).
- Prawdziwe zdjęcie budynku (np. Fed, Kapitol) ma pierwszeństwo przed tłem z AI – wtedy na dole „Photo: …” zamiast „Image: AI illustration”. Prawdziwe nagrania whoosh/kasy (freesound CC0) można mieszać z Earshot.


## >>> WYGLĄD FILMU 18:00 – WERSJA OSTATECZNA (szef 1.01.2027 po obejrzeniu raportów z 5, 12 i 15.12) <<<
Wzór: `reel_wzor_polaczony.html` / `reel_polaczony.mp4`. Ma pierwszeństwo przed „czystym ciemnym tłem” wyżej.
- **Każda scena** ma filmowe, dopracowane tło pasujące do treści, jak w grudniowych raportach (czerwone świece/miasto przy spadku, zegar strachu przy Fear & Greed, sztabka przy złocie, klepsydra przy lekcji cierpliwości). Źródła w kolejności: **biblioteka tematów** w banku nocnym (patrz sekcja „Biblioteka teł” niżej), prawdziwe zdjęcie z Openverse (miejsca), generator `hexa_gen.py`. Obejrzyj każde: pseudo-litery, cyfry, zły symbol, inny temat = odrzuć.
- Na tle: przyciemnienie gradientem (góra i dół ciemniejsze), powolny najazd 5%. Wykres w **szklanym panelu** (półprzezroczysty, rozmycie), karty półprzezroczyste – tło ma prześwitywać.
- **Pasek cen** (ticker) przewijany na dole, nad źródłem: nasze coiny + złoto + Fear & Greed – jak w grudniu.
- Nagłówki scen złotym gradientem, DM Serif Display Italic (jak hook), liczby cyframi, napisy pełnymi zdaniami.
- Bez postaci AI szefa. Jedna liczba w całym filmie = jedna wartość (hook i scena kontekstu z tej samej chwili).


## Biblioteka teł – fabryka weekendowa w stylu Szablonu 2027 (szef 1.01.2027: „generujesz zawsze na weekend obrazy… zgodnie z tymi nowymi grafikami”)
- Fabryka (`C:\Hexa\generatory\fabryka_nocna.py`, zadanie Windows „Hexa Nocna Fabryka”, sobota 01:30 → niedziela 22:00, lokalny generator bez limitów) **nie robi już planu na daty ani „koloru dnia”**. Buduje bibliotekę tematów: 46 teł do newsów (XRP – moneta bez znaku i kręgi na wodzie, płatności, most między bankami; Fed, Kapitol, Biały Dom, UE, EBC, Wall Street, bitcoin neutralnie / spadek / wzrost, altcoiny, złoto, srebro, dolar, ropa, ETF, wieloryby, hack, regulacje…), 7 teł do filmu (wykres czerwony / zielony / neutralny, strach, chciwość, pytanie) i 20 przenośni do lekcji. Co weekend dochodzi kolejny wariant każdego tematu w innym świetle (max 4).
- Styl: „premium złoto” – granatowo-czarne cienie + ciepłe złote światło; spadek czerwony, wzrost zielony. **Temat w górnej połowie kadru, dół ciemny** (pod napisy karuzeli i filmu).
- **Jak wybrać tło:** przeczytaj na serwerze `C:\Hexa\generatory\bank_nocny\INDEKS_2027.txt` (temat → kiedy użyć → pliki `s27_<kategoria>_<temat>_v<N>.jpg`). Dobierz do treści, OBEJRZYJ (pseudo-litery, cyfry, zły symbol, ludzie = inny wariant albo inne źródło). Po użyciu dopisz linię do `C:\Hexa\generatory\bank_nocny\uzycia_2027.log`: `RRRR-MM-DD | 10 albo 18 | plik`. Nie bierz pliku użytego w ostatnich 7 dniach, jeśli jest inny wariant. Plików NIE przenoś do `uzyte`.
- Kolejność źródeł tła (karuzela i film): 1) prawdziwe zdjęcie budynku z Openverse, gdy news dotyczy konkretnej instytucji; 2) biblioteka `s27_*`; 3) generator na żądanie `hexa_gen.py`; 4) gotowe tła ze wzorów w tools/szablon2027/.
- Stare pliki z datą w nazwie (`RRRRMMDD_dzien_…`) to dawny styl z kolorem dnia – można ich użyć tylko do scen lekcji w filmie, nie do newsów.
- Nowy temat do biblioteki: dopisz wiersz do listy `B` w fabryka_nocna.py (kategoria, temat, kiedy użyć, opis EN bez słów „neon”/„cyberpunk” – model dorysowuje wtedy pseudo-litery).
