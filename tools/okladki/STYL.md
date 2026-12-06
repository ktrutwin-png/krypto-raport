> **OD 11.11.2026 (wieczór): STYL GŁĘBIA – szef: „to jest to, o co mi chodziło od samego początku”.** Tła = fotorealistyczne sceny AI z głębią jak `tools/neon/wzory/wzor_globus.webp` i `wzor_sala.webp` (punkt zbiegu, mokre odbicia, poświata, neon cyjan/fiolet/magenta, złote monety). Przepis: rozkaz R17 w `reports/plan_wzrostu.md` i sekcja GŁĘBIA w `tools/neon/README.md`.

> **STYL DOMOWY OD 11.11.2026: STYL NEON** – patrz `tools/neon/README.md` i `tools/neon/wzor_neon.jpg` (szef: „mój ulubiony styl, jaskrawy, pełen energii”). Wszystkie nowe grafiki i filmy w tej palecie i z tymi elementami.

# Styl okładek i Reels (od szefa, 10.11) — wzór: okladka_wzor.jpg

> ⛔ ZAKAZ (szef 10.11, 22:34): ŻADNYCH zdjęć szefa (prawdziwych ani wygenerowanych) w Reels, Shorts, YouTube, okładkach i miniaturach. Sekcje „Z SZEFEM” i „SZEF RZADKO” poniżej są NIEAKTUALNE. Tylko grafika bez jego twarzy.
Inspiracja: konto o XRP z 78 tys. obserwujących (styl, nie kopiujemy ich twarzy, logo ani grafik).
1. Tło: fotorealistyczna scena filmowa z hexa_gen.py (ludzie z emocją, flagi/miasta krajów z newsa, wielka złota 3D moneta). Prompt kończ "no text".
2. Nagłówek 2–3 słowa, Anton kursywa, biały + czerwony/złoty, gruby czarny obrys, w górnej 1/3.
3. Pasek na dole: krótkie zdanie WIELKIMI, jedna liczba/słowo na żółto (#ffd400).
4. Znak @erl.grey83 w prawym dolnym rogu.
5. Fakty prawdziwe (liczby z CoinGecko/CMC), bez obietnic zysków; w opisie "not financial advice".
Szablon: wzor_okladki.html (podmień bg, teksty), render Playwright 1080x1080 (feed) lub 1080x1920 (Reels).

## Z SZEFEM W ROLI GŁÓWNEJ (10.11)
- Szef chce być na okładkach zamiast obcych ludzi. Zdjęcie bazowe: C:\Hexa\generatory\szef.png (złota kurtka, irokez, okulary).
- Scena: `python C:\Hexa\generatory\edycja.py szef.png "Keep this exact man's face, mohawk, sunglasses, goatee and golden jacket. Place him ... no text" nazwa` (FLUX Kontext, zachowuje twarz).
- Reel wzór: tło z lekkim zoomem (ffmpeg zoompan), nakładka wzor_reel_nakladka.html (nagłówek NAD głową, nie na twarzy), lektor piper joe + muzyka music.py (tense przy spadkach, uplift przy wzrostach), ~20 s.

## POPRAWKI SZEFA (10.11, 18:17)
- Szef NIE MA wąsów: tylko bródka na brodzie, zwykłe czarne prostokątne okulary (nie przeciwsłoneczne), krótki irokez.
- FLUX Kontext dorysowuje wąsy → do scen z szefem używaj jego PRAWDZIWYCH zdjęć (C:\Hexa\generatory\szef\: studio, dubai, miasto, moto, usmiech). Kontext tylko gdy nie ma pasującego zdjęcia i zawsze sprawdź twarz.
- Reel = kilka scen co 3–5 s (nie jeden obraz), same mocne grafiki tematu z hexa_gen (BTC/XRP/złoto/flagi krajów…) z liczbą dnia + pytanie/CTA na końcu. Przejścia xfade slideleft 0.4 s, lekki zoom.
- SZEF RZADKO (decyzja 10.11 18:29): jego zdjęcie najwyżej w 1 na 3–5 Reelsów (ok. raz na 1–2 tygodnie), wtedy jedna scena ~1 s. Może być prawdziwe zdjęcie albo wygenerowane, byle bez wąsów. Reszta = grafika „dojebana” jak we wzorze reel_szef_v2.
- Nakładki: nakladki_scen.py (Playwright, przezroczyste PNG 1080x1920).

## ZASADA ŚWIEŻYCH GRAFIK (szef 10.11.2026)
- Każdy reel/Short = NOWE grafiki do każdej sceny, generowane pod temat dnia (C:\Hexa\generatory\hexa_gen.py → obraz(..., "9:16", ...)).
- Ta sama grafika najwyżej raz – nie powtarzamy tej samej monety/sejfu/tła w kolejnych filmach.
- Różne ujęcia w jednym filmie: inne kadry, kolory, obiekty (wykresy, ludzie, miasta, giełdy, symbole), nie 3× ta sama moneta.
- Lektor: domyślnie polski/angielski Piper (pl_PL-darkman-medium / en_US-joe), czyta i dopowiada wyjaśnienia.
- Ruch obowiązkowy (szef 10.11): każda scena się rusza (zoom/przesuw, przejścia slide, animowane napisy) – jakość grafik jak dotąd, tylko bez powtórek.
- Te zasady (świeże grafiki, ruch, lektor) obowiązują tak samo na YouTube: Shorts, Weekly Market Brief i miniatury (szef 10.11). [NIEAKTUALNE od 6.12.2026: Shorts i Weekly wyłączone]
- Monety 3D (szef 10.11): na stronie są prawdziwe monety WebGL (site/index.html, three.js). Reżyser może używać tych samych monet 3D jako ruchomych elementów w Reels/Shorts (render przez Playwright z przezroczystym tłem) – BTC w oryginalnych kolorach, pozostałe jako symbole w metalu.
- Wdrożenie strony: edytuj site/index.html, commit+push, potem redeploy na Vercel (build pobiera z repo po SHA: index.html + assets/zloto3d.mp4/.jpg – nowe pliki z site/assets trzeba dopisać do pętli w buildCommand). Przed wdrożeniem: audyt skillem impeccable + sprawdzenie playwright (bez poziomego przewijania na 390px).

## SKILLE 3D (szef 11.11.2026) – obowiązkowe przy każdej grafice/animacji 3D
- Na serwerze (główna siedziba) w `C:\Users\Administrator\.claude\skills\` leżą skille: threejs-* (13: animation, fundamentals, geometry, interaction, lighting, loaders, materials, performance, postprocessing, react-three-fiber, shaders, textures, asset-pipeline) oraz 3d-metal-material, 3d-sky-rays, 3d-high-resolution-textures, 3d-retina-resolution.
- Agent w chmurze: PRZED pracą 3D przeczytaj odpowiedni `SKILL.md` z serwera (Remote_Desktop_Commander → read_file, deviceId 0b708a8f-66a5-4eeb-8a28-ac5878aae932) i stosuj go. Złoto/srebro/monety = zawsze 3d-metal-material (metalness 1, kolor F0, ciemne studio z jasnymi kartami przez PMREM, zmienna chropowatość, fazowane krawędzie, bloom z wysokim progiem).
- Gotowy szablon: `tools/3d/scena_zloto.html` (złota moneta ₿ + sztabka + monety Au/Ag, iskry, bloom) i `tools/3d/render.js` (`node render.js still 1080 1350` → still.png, `node render.js video 1080 1920 150` → klatki do ffmpeg). Wzór efektu: `tools/3d/wzor_zloto_3d.png`. Wymaga `npm i three@0.169.0` w tym folderze.
- Zasada świeżych grafik dalej obowiązuje: zmieniaj ujęcie kamery, układ obiektów, symbole i kolory w każdym filmie – szablon to punkt startu, nie gotowa klatka do powtarzania.

## SCENY 3D W KAŻDYM FILMIE + KONTROLA JAKOŚCI (szef 11.11.2026, 10:54 – „tak, robić”)
- **W każdym Reelu, Shorcie i Weekly: 1–2 sceny 3D** dobrane do tematu dnia. Robi się to jednym polem w `scenes.json`: `"d3": {"typ": "...", "p": {...}}` – `kino.py` sam renderuje. Typy: `liczba`, `waga`, `swiece`, `pokretlo`, `skarbiec`, `globus`. Parametry i zasady doboru: **`tools/3d/README.md` (przeczytaj przed pracą)**.
- Za każdym razem coś innego (inny typ / parametry niż wczoraj). Kierunek świec, przechył wagi i wartości pokrętła zgodne z faktami dnia. Podaj też `"img"` jako zapas.
- Miniatury YouTube i okładki: tło może być klatką 3D (`node tools/3d/scena.js <typ> '<json>' tlo.jpg 4 1080 1350`).
- `kino.py` od 11.11: nagłówki same dopasowują wielkość (jedna linia nagłówka = jeden wiersz na ekranie – pisz krótkie linie, najlepiej do ~16 znaków), złoty pasek postępu u góry, nagłówek wjeżdża z lewej, plansza końcowa z „Follow · new numbers daily”.
- **Kontrola przed publikacją (obowiązkowa):** (1) wytnij 3 klatki z gotowego filmu (początek, środek, koniec) i obejrzyj: nic nie ucięte, tekst czytelny, nagłówek nie zasłania obiektu; (2) teksty (nagłówki, opis, lektor) sprawdź skillem `no-ai-slop` z serwera (`C:\Users\Administrator\.claude\skills\no-ai-slop\SKILL.md`) – bez pustych frazesów; (3) przy zmianach strony – `impeccable` + test 390 px. Jeśli coś nie przechodzi – popraw i wyrenderuj jeszcze raz, dopiero potem publikuj.

## SKILLE GRAFICZNE – OBOWIĄZKOWE (szef 11.11.2026)
Każdy agent, który robi grafikę (Reżyser: Reel, Raport 18, Shorts, Weekly, miniatury, okładki; agent strony; Social Media), przed pracą czyta `tools/skille/README.md` i SKILL.md właściwego skilla: `ui-ux-pro-max` (system designu, palety, fonty, UX), `banner-design` (miniatury/okładki/banery), `bang-motion` (kinetic typography, intro), `hyperframes` (HTML → MP4: wykresy, mapy, napisy). Wzory: `tools/skille/wzory/`.
