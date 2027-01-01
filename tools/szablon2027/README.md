# SZABLON 2027 – Reelsy 18:00 i karuzele 10:00 (szef 1.01.2027: „zostawiamy tak, jak zrobiłeś”, głos „zastosuj go wszędzie”)

Wzór: `reel_wzor_2027-01-01.html` (gotowy film: `wzor_2027-01-01.mp4`, 27,6 s). Makieta z diagnozą i karuzelą: https://claude.ai/artifact/NnddHTisjxXS711CDHYi49

## Dlaczego (dane 3.12–1.01, Windsor)
Reelsy średnio 17 wyświetleń, ostatnie 3–9; 70% przewija w 3 s (ostatnie: 100%); 0 udostępnień. Przyczyny: hook bez konkretu, postać AI za każdym razem inna, liczby słowami w napisach, za dużo warstw, kolor dnia zamiast stałej marki, tabela zamiast jednej myśli.

## Głos – JEDEN wszędzie
- edge-tts `en-US-AndrewNeural`, tempo **+4%**, pitch +0 Hz. To jest teraz domyślne w `tools/reel/lektor.py` i w `tools/kino/kino.py` (pole "kto" nie zmienia już głosu).
- Jeden lektor w całym filmie. Bez drugiego głosu (Hexa/Sonia, Christopher) w Reelsach i raporcie. Serial Hexy w sobotę – bez zmian, dopóki szef nie zdecyduje inaczej.
- W chmurze lektor.py sam dokłada CA proxy (certifi) i ponawia do 4 razy przy błędzie 1006.

## Wygląd (stały, codziennie ten sam)
- Tło `#0A0E17`, marka złoto `#F2C14E`, wzrost `#3DDC97`, spadek `#FF6B6B` (zawsze ze strzałką ▲/▼), tekst biały. Neon tylko jako akcent: poświata linii wykresu, miękka plama koloru za liczbą. **Bez kolorów dnia.**
- Czcionki: Inter 700–900 (liczby `tabular-nums`), Space Grotesk 700 w nagłówkach zdaniowych.
- Stała ramka: cienki złoty pasek postępu u góry, **znak Ensō (marka/Enso_znak_wodny.png) w miejscu kółka „EG” z wzoru** + „MARKET BRIEF” + data, na dole źródło danych + „Not financial advice”.
- **Bez postaci AI szefa i bez scen AI za danymi.** Tło = nasz prawdziwy wykres / liczba. Zdjęcia prawdziwych polityków: tylko oficjalne, wolne od praw (Biały Dom, UE, Wikimedia z licencją) i tylko gdy szef je dostarczy; nigdy generowane sceny z prawdziwymi osobami. Budynki instytucji (Fed, Biały Dom, mennica) w tle karty newsa – dozwolone.

## Budowa filmu 18:00 (20–28 s, 1080×1920, 30 fps)
1. 0–4 s HOOK w stylu „premium złoto” (szef 1.01.2027: „takie grafiki chciałbym mieć też w filmach”): tło pasujące do tematu z generatora (jak w karuzeli 10:00; powolny najazd 6%), znacznik daty/tematu, nagłówek WIELKIMI złotym gradientem (max 2 linie, ~112 px), kluczowa liczba w złotej ramce. Ta klatka = okładka Reela. Lektor od 0,25 s. Wzór: reel_wzor_zloty_hook.html / reel_zloty_hook.mp4.
2. WYKRES: prawdziwe dane (CoinGecko / Twelve Data / MT5), linia rysuje się ~2,5 s, potem etykiety High / Low / Now.
3. KONTEKST: jedna duża liczba (licznik) + 2 karty.
4. WHY IT MATTERS / lekcja: nagłówek + złota ramka + 2 punkty (jedna lekcja, jeden krok dla widza).
5. YOUR CALL – znowu „premium złoto”: rozmyte tło tematu, pytanie złotym gradientem (R19) + ▲ Yes / ▼ No + znak Ensō + @erl.grey83 „One market fact a day. No hype.” Sceny 2–4 (wykres, kontekst, lekcja) ZOSTAJĄ na czystym ciemnym tle – czytelność danych.
- Pomiar: przez pierwszy tydzień (2–8.01.2027) w reports/test_18_krotkie.md skip rate (3 s), średni czas oglądania i wyświetlenia każdego filmu – porównanie z grudniem (skip 70–100%).
- Napisy: całe zdania, najwyżej 2 linie, **liczby cyframi** ($49,534, nie „forty-nine…”), strefa y 1420–1600 px, prawy margines 190 px (ikony IG).
- Rotacja tematów 18:00 z tools/reel/README.md zostaje; zmienia się wygląd, głos i budowa.
- Muzyka i GŁOŚNOŚĆ (szef 1.01.2027: „głos odrobinę głośniej”): `python tools/reel/music.py <T+0.6> calm`; lektor volume 2.3 + acompressor (threshold −18 dB, ratio 3, makeup 2), muzyka volume 0.10 (ok. −20 dB), fade out 1,8 s; całość loudnorm I=−12.5 TP=−1.2. Wzór filtra: tools/szablon2027/miks_glosu.txt.

## Karuzela 10:00 (szef 1.01.2027: „3–4 zdjęcia z różnymi informacjami, a na końcu tablica z naszymi kryptowalutami i cenami – nie ile posiadamy, tylko same ceny”; „każda informacja musi pasować do tła”)
Wzór: tools/szablon2027/karuzela_wzor/ (k.html + shot.js, gotowe slajd1–5.jpg z 1.01.2027). 5 slajdów 1080×1350:
- **Slajdy 1–4: jeden news na slajd**, styl „premium złoto” jak infografika Fed: sam znak Ensō (bez napisu „ENSŌ”) + @erl.grey83 u góry, numer slajdu, znacznik daty/tematu, wielki złoty nagłówek (max 2 linie), kluczowa liczba w złotej ramce, 1–2 linie faktów z liczbami, na dole źródło + „Image: AI illustration” + „Not investment advice”.
- **Tło MUSI pasować do treści**: Fed → budynek Fedu; Kongres/Senat → Kapitol; UE → Parlament Europejski; złoto → skarbiec ze sztabkami; bitcoin → złota moneta BTC; altcoiny → spadające/rosnące monety bez znaków; bank → budynek banku. Generuj `hexa_gen.py obraz "<opis>, no people, no text, no letters" 9:16 <nazwa>` na serwerze. OBEJRZYJ tło: zły symbol (np. znak BTC przy slajdzie o XRP), pseudo-logo, zniekształcenia = generuj ponownie. Nie rysujemy logotypów marek (XRP, Binance itd.) – nazwa jest w nagłówku.
- **Bez prawdziwych osób** (polityków, prezesów) – ani generowanych, ani ściągniętych z sieci. Osoba = nazwisko i cytat dużym napisem, w tle jej instytucja.
- **Slajd 5: „OUR WATCHLIST”** – tablica WSZYSTKICH naszych coinów (BTC, ETH, XRP, SOL, XLM, HBAR, ALGO, ONDO, XDC + złoto XAUT): cena, 24h, 7d, ▲ zielone / ▼ czerwone. **Tylko ceny, nigdy ilości ani wartości portfela.** Dane z jednego źródła i jednej chwili (CoinGecko), godzina na slajdzie.
- Tylko potwierdzone fakty; liczby wpisuje agent (nigdy tekst z generatora obrazów).

## Render
`node tools/szablon2027/render.js <plik.html> <folder_klatek>` (strona musi mieć `window.TOTAL` i `setT(t)`), potem ffmpeg: klatki 30 fps + audio, libx264 `-preset veryfast -crf 20`. Przed publikacją obejrzyj klatki z każdej sceny (nakładanie, ucięte napisy).

## Infografika tygodnia (szef 1.01.2027 – styl „premium złoto”)
Wzór: tools/szablon2027/infografika_fed_wzor.html (Fed 9.12.2026). 1080×1350. Tło: ilustracja AI budynku/instytucji (Fed, Biały Dom, mennica) z generatora na serwerze (`hexa_gen.py obraz "..." 9:16`), bez ludzi i bez napisów. Na górze Ensō + @erl.grey83, wielki złoty tytuł, kluczowa liczba w złotej ramce, 3 fakty z liczbami, „What's next” bez prognoz ceny, źródło + „Image: AI illustration” + NOT INVESTMENT ADVICE. Tylko potwierdzone fakty z oficjalnego źródła.

- Szef 1.01.2027: znak Ensō zawsze BEZ napisu „ENSŌ” obok – sam znaczek.
