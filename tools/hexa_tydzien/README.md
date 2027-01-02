# Film tygodnia z Hexą (szef 2.01.2027: „raz w tygodniu taki filmik, ale z lepszymi grafikami”)

Pierwszy odcinek: out/2027-01-02-hexa/ („Kim jest Hexa”, 36 s, opublikowany 2.01.2027). Wzór: `wzor_kim_jestem.html`, render: `render.js` (Playwright, 30 fps, klatki JPEG → ffmpeg).

## Co to jest
Raz w tygodniu (niedziela) Reel, w którym **Hexa mówi sama w pierwszej osobie** i pokazuje, jak pracuje na rynku złota. Cel: widz wie, kim jest Hexa (Gemini w ocenach filmów: obcy widz nie rozumie, kto to). To wyjątek od zasady jednego głosu z szablonu 2027 – dotyczy tylko tego filmu.

## Tematy (po kolei, potem od nowa)
1. Kim jest Hexa (zrobione 2.01)
2. Skąd bierze newsy – oficjalne źródła: Fed, BLS/BEA (dane USA), banki centralne, komunikaty rządowe
3. Jak sprawdza news – czego nie potwierdzi w oficjalnym źródle, tego nie publikuje; plotka ≠ fakt
4. Sesje i POC – co znaczy „gdzie Azja, Londyn i Nowy Jork handlowały najwięcej” (prosto, na prawdziwym wykresie)
5. Czego Hexa nigdy nie robi – zero sygnałów kup/sprzedaj, zero obietnic; mapa, a decyzja należy do widza
6. Jak powstaje godzinny post na Telegramie „Hexa Business Info” – od danych do wiadomości
Tylko prawda o tym, co Hexa naprawdę robi w naszym systemie. Nowe tematy dopisuj tu, nie wymyślaj funkcji, których nie ma.

## Głos
- **Gemini TTS, głos Leda** (wybór szefa 2.01.2027). Skrypt na serwerze: `hexa-skrzynka/pliki/hexa_tts.py <nazwa>` czyta zdania z `pliki/tts_<nazwa>.json`, wynik w `wyniki/audio/<nazwa>/z1.wav…` (zadanie przez Skrzynkę).
- **Wysyłaj SAM tekst.** Gemini czyta na głos każdą instrukcję stylu („Say this as…”).
- Darmowy limit jest niski (po kilkunastu zdaniach 429) – 6–8 zdań na film, jedno zdanie = jeden plik. Przytnij ciszę na początku i końcu.
- Angielski, pierwsza osoba („I read…”, „I never…”).

## Grafika – LEPSZA niż w odcinku 1 (życzenie szefa)
- Każda scena ma **filmowe tło pasujące do treści**, nie gładkie ciemne tło: biblioteka `C:\Hexa\generatory\bank_nocny\` (INDEKS_2027.txt, pliki s27_*), generator `hexa_gen.py obraz "<opis>, no people, no text, no letters" 9:16` (weekend = fabryka pracuje pełną mocą), zdjęcia Openverse dla instytucji (Fed itd.). Pliki z serwera ściągasz przez Skrzynkę (zadanie kopiuje je do wyniki/).
- Hexa z plików marki: marka/Hexa_postac.png, Hexa_cala.png, Hexa_karta_postaci_A/B.png – **nie generuj Hexy od nowa**. Ensō (tools/szablon2027/enso.png) w górnym pasku zawsze.
- Wykres zawsze z prawdziwych danych (bars.txt z out/<data>-18/). Ciągły lekki ruch kamery w każdej scenie (kontrola zamrożeń).
- Zakazy marki: zero sygnałów i obietnic zysku, zero logo Claude/Anthropic, bez wyników i sald, bez przyspieszania nagrania; „Educational only · Not financial advice”.

## Kontrola i publikacja
1. Klatki 0 s i 1 s muszą być gotową kompozycją. Obejrzyj arkusz klatek przed renderem całości.
2. `bash tools/hf18/kontrola/kontrola.sh <film>`: ZAMROŻONE ≤ ok. 1 s / 30 s, ok. −13 LUFS, SZCZYT ≤ −1 dBFS (limiter `alimiter=limit=0.79`).
3. Film + caption.txt do `out/<data>-hexa/`, push, Windsor `instagram_create_video_post` (konto 17841402387775007, raw URL z GitHuba, `is_ai_generated: true`, zwykły Reel – nie trial). Niedziela ok. 14:00, nie koliduje z 10:00 i 18:00.
4. Wpis w reports/zmiany.md. Szefowi jedna krótka wiadomość z tematem odcinka.
