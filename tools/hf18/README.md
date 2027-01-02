# tools/hf18 - film 18:00 w HyperFrames (od Day 33, 28.12.2026)

Szef 27.12.2026 18:17 po porównaniu dwóch wersji Day 32: "wdrażamy". Obraz filmu 18:00 robimy w HyperFrames (HTML + GSAP -> MP4),
bo daje płynny ruch: świece rysują się po kolei, linie dojeżdżają, napisy wskakują, liczby się nabijają.
Treść, głosy, muzyka, miks, dane, zakazy, opis i pomiar - BEZ ZMIAN (tools/reel/README.md). Zmienia się tylko to, czym rysujemy klatki.

## Co tu jest
- `wzor_day32.html` - wzorcowa kompozycja (Day 32, mapa złota): sceny, wykres z prawdziwych świec, napisy karaoke, Ensō.
- `build_day32.py` - składa projekt w `out/<data>-18/hf/` z plików dnia (words.json, bars.txt, audio_mix.wav, zdjęcia).
- `assets/` - gsap.min.js (lokalnie, bez CDN), fonty Anton i Inter Bold.

## Jak zrobić film dnia
1. Głosy, muzyka i miks jak dotąd (lektor na serwerze, music.py, miks wg README 5b) -> `audio_mix.wav`, `*.words.json`.
2. Skopiuj `wzor_day32.html` i `build_day32.py` do `out/<data>-18/` jako `hf_wzor.html` / `hf_build.py` i przerób pod temat dnia:
   sceny, napisy, klucze czasu z words.json, paleta dnia (tools/raport/paleta_dnia.py - zmienne CSS `--a`, `--b`). Wykres zawsze z prawdziwych danych.
3. `python hf_build.py out/<data>-18` -> projekt w `out/<data>-18/hf/`.
4. W folderze `hf/`: `HYPERFRAMES_NO_TELEMETRY=1 npx --yes hyperframes@0.10.79 snapshot --at 0,1,<kluczowe sekundy>` i OBEJRZYJ klatki
   (klatka 0 s i 1 s musi łapać - zasada szefa 16.12).
5. Render: `HYPERFRAMES_NO_TELEMETRY=1 npx --yes hyperframes@0.10.79 render -o ../reel_hf.mp4 -w 2 --quiet` (ok. 2,5 min na 33 s filmu).
6. Zmniejsz do publikacji: `ffmpeg -i reel_hf.mp4 -c:v libx264 -preset veryfast -crf 20 -pix_fmt yuv420p -c:a aac -b:a 192k -movflags +faststart reel.mp4`.
   ZERO przyspieszania. Okładka: klatka 0,4 s -> cover.jpg.
7. Kontrola (od 28.12, tylko pomiar): `bash tools/hf18/kontrola/kontrola.sh out/<data>-18/reel.mp4`.
   Cel: ZAMROZONE <= ok. 1 s, GLOSNOSC ok. -14 LUFS, SZCZYT <= -1 dBFS. Poza celem -> popraw przed publikacją albo zgłoszenie w reports/zgloszenia.md.

## Zasady techniczne (inaczej film się psuje)
- Każdy `fromTo` z `immediateRender: false` (we wzorze robi to nakładka na `tl.fromTo`) - bez tego elementy pokazują się za wcześnie.
- Tylko deterministyczny kod: żadnego `Math.random()`, `Date.now()`, pobierania z sieci. Cząsteczki z własnego generatora z ziarnem.
- Wszystko lokalnie w `assets/` (gsap, fonty, obrazy, audio). Rozmycie teł robimy raz w ffmpeg, nie filtrem CSS.
- Dźwięk: jeden `<audio src="assets/audio_mix.wav" data-start="0" data-duration="T">` - gotowy miks, nic nie miksujemy w HyperFrames.
- Podpisy na wykresie min. 28 px (czytelne na telefonie).
- Ensō: wzór NIE ma znaku w HTML. Znak dokłada po renderze tools/znak/enso_znak.py, tak jak dotąd - jeden znak, nigdy dwa (poprawka po Day 33).
- Bez konta HeyGen, bez planu Pro, bez `publish`/`share` - tylko lokalny render (Apache 2.0, 0 kosztów).

> **Po publikacji: pierwszy komentarz Hexy z adresem kanału na Telegramie + linia w opisie** – tekst i zasady na górze tools/szablon2027/README.md (szef 2.01.2027).

## Ocena Gemini i poprawka na następny dzień (szef 2.01.2027)
Szef: "od razu stosuj uwagi, które daje Gemini, i poprawiajcie filmy na bieżąco".
- Codziennie 18:41 serwer (zadanie "Hexa Gemini ocena 18") ocenia dzisiejszy `out/<data>-18/reel.mp4` i zapisuje **reports/gemini_oceny/<data>.md**.
- **Przed zrobieniem filmu: przeczytaj ocenę z wczoraj i wprowadź punkt „JEDNA NA JUTRO”** (jedna poprawka dziennie, nie kilka – zasada szefa: jedna zmiana naraz).
  Dopisz w reports/zmiany.md: data, która poprawka, i przy kolejnej ocenie sprawdź, czy ocena wzrosła.
- Poprawka nie może łamać zakazów marki (zero sygnałów, obietnic zysku, logo Claude/Anthropic, dane zawsze prawdziwe) ani zasad filmu (bez przyspieszania, Ensō, napisy min. 28 px).
- **Do 6.01 włącznie hooka nie zmieniamy** (trwa test hooków). **7.01 zmienia się głos na Gemini 3.8** – tego dnia nie dokładaj drugiej poprawki.
- Gdy oceny brak (Gemini zajęte), robisz film jak zwykle.
- **Głos Gemini od 7.01 – uwaga na szum:** odpowiedź TTS to plik WAV z doklejonym podpisem C2PA; zapisany w całości jako dźwięk daje „ksz” na końcu każdego zdania (wpadka w filmie Hexy 2.01). Używaj `czysty_pcm` z `hexa-skrzynka/pliki/hexa_tts.py` i sprawdź końcówki plików przed montażem.

## Awaryjnie
Jeśli render HyperFrames się nie uda (brak Chrome, błąd, czas) - NIE opuszczaj publikacji: zrób film starym sposobem (r*.py, PIL + ffmpeg),
opublikuj i dopisz zgłoszenie w reports/zgloszenia.md z treścią błędu.

## Pomiar
W reports/test_18_krotkie.md przy każdym odcinku dopisuj kolumnę/uwagę `HF` (HyperFrames) - od Day 33 wszystkie odcinki są HF,
więc TEST 5 (hooki 28.12-6.01) jest spójny w środku. Porównanie HF z poprzednimi odcinkami 20 s: tydzień 28.12-3.01 kontra 21-27.12.
