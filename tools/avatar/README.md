> **ZAKAZ POWTARZALNOSCI SCEN (szef 3.12.2026 08:46, NAJWAZNIEJSZE):** Dni 5, 6 i 7 zaczynaly sie TAK SAMO (szef z filizanka kawy/herbaty przy oknie), potem biurko, sluchawki na stole, zapisywanie w notesie, patrzenie w obiektyw "jak do zdjecia". To zabija zainteresowanie. Od 3.12:
> 1. PRZED wygenerowaniem/wyborem scen przeczytaj prompty z 3 poprzednich dni (`tools/avatar/d*.ps1`, ostatnie 3) i NIE powtarzaj ich motywu, kadru ani pozy.
> 2. Scena OTWIERAJACA za kazdym razem z innej kategorii, rotacyjnie: (a) ruch/w drodze - idzie ulica w deszczu, jedzie autem/metrem, wychodzi z windy; (b) akcja przy rynku - wskazuje na hologram wykresu, rysuje linie POC na ekranie dotykowym; (c) detal - dlonie na klawiaturze, zegarek, oko w odbiciu ekranu; (d) plener - dach, most, port, park noca; (e) kontekst newsa dnia - budynek Fed, skarbiec zlota, hala gieldy, hologram Bitcoina; (f) zycie - gotuje, trening, spacer, gitara, szachy. Zapisz w logu kategorie otwarcia; nastepnego dnia inna.
> 3. Zakazane jako otwarcie: okno + kubek. Kubek/filizanka max 1 scena na 3 filmy. Sluchawki na stole, pisanie w notesie i "pozowanie do aparatu" - max raz na tydzien.
> 4. Szef ma byc W AKCJI (robi cos, idzie, reaguje), nie pozuje. Rozne plany: zblizenie, sredni, ogolny, z gory/z dolu, zza plecow.
> 5. Bank scen: nie uzywaj sceny, ktora byla w ktoryms z 3 ostatnich filmow.

> **SZEF NIE MA KOLCZYKOW (szef 1.12.2026 19:17):** kazdy prompt sceny z szefem MUSI zawierac "no earrings, no ear piercings, no necklaces, no rings" + "no wristwatch, bare wrists, no bracelets" (szef 6.12.2026 09:21: "sciagnij zegarek z mojego nadgarstka, nie wyglada fajnie" - ZEGAREK ZAKAZANY, uchyla wyjatek z 1.12 19:18; dotyczy tez ujec samej dloni - zadnych "dlon z zegarkiem"; zegarek na nadgarstku = scena do wymiany). Przed uzyciem obejrzyj uszy na obrazie - kolczyk/czarny pasek przy uchu = wygeneruj od nowa albo nie uzywaj sceny.

# AVATAR SZEFA – bohater Raportu 18:00 (szef 26.11.2026 16:02)
Wzór postaci: `marka/Erl_avatar.jpg` (i na serwerze C:\Hexa\generatory\szef_avatar.jpg). NIE zmieniać wyglądu.
Wzór stylu i kolorów: film o szefie (marka/propozycje/film_szef_20261126). Wygląd: krótkie ciemne włosy postawione do góry, wygolone boki, ciemne okulary przeciwsłoneczne, BEZ WĄSÓW (szef), tylko cienki pasek bródki na brodzie, zawsze elegancko i z klasą (garnitur / płaszcz / kamizelka), świat nowoczesny cyberpunk (neon cyjan + ciepłe złoto).

## Generowanie (darmowe, serwer)
`python C:\Hexa\generatory\flux2_ref.py "<PROMPT>" wynik.jpg`  → FLUX.2 [dev] na Cloudflare z referencją postaci, 768x1344 (9:16), ~15 s, darmowa dzienna pula.
PROMPT = "Keep EXACTLY the same rendering style, realism, skin detail, lighting quality and face of the man in the reference image (semi-realistic cinematic 3D, like a high-end video game cutscene). Same man, same face, same hairstyle, dark sunglasses, clean-shaven upper lip with NO mustache, only the thin dark goatee strip on the chin. Elegant and classy outfit. GTA 6 style Miami cyberpunk world (palm trees, pink and teal neon, wet reflective asphalt, storm and lightning on bad days, golden sunset on good days), semi-realistic cinematic render, no text, no letters, no logos. Scene: <scena>"
SZEF 26.11 16:08: styl jak w filmie o nim („kolorystycznie zajebiście”, „widać, że to ja”) – półrealistyczny, filmowy, NIE bajkowy/Pixar. Marka opiera się na NIM (wiarygodność), więc twarz ma być rozpoznawalna w każdej scenie; plan ogólny (daleko) max 1 na raport.
- Napoje: tylko kawa, herbata albo woda – nigdy alkohol.
- Bank gotowych scen: `tools/avatar/bank/` – możesz użyć ponownie, ale min. 2 nowe sceny na każdy raport.
- Zapas (gdy Cloudflare odmówi): FLUX Kontext na HF (`C:\Hexa\lab\film_szef\sceny.py`, ref C:\Hexa\generatory\szef.png, dopisać „no mustache”), dzienny limit ok. 6 obrazów.

## WĄTEK „BUDUJĘ HEXĘ” (szef 26.11.2026 16:09: „pokazujemy, jak budujemy Hexę – to nasze dzieło, nie mamy się czego wstydzić”)
- W The Trader's Diary 1–2 razy w tygodniu jedna scena o budowie Hexy: szef w warsztacie/przy biurku, przed nim holograficzna Hexa (w trakcie budowy, ze światła i kodu), lektor mówi np. „At night I also build Hexa – an AI that helps me stay disciplined.” Uczciwie: Hexa to projekt w budowie, bez przesadnych obietnic.
- Dwie referencje naraz: `python C:\Hexa\generatory\flux2_ref.py "<prompt>" wynik.jpg C:\Hexa\generatory\szef_avatar.jpg 768 1344 C:\Hexa\krypto-raport\marka\Hexa_postac.png` (prompt: „the man from the first reference image … the AI woman from the second reference image …” – wygląd Hexy wg karty postaci: złote oczy, ensō na czole, niebiesko-fioletowe włosy, ciemny strój ze złoto-cyjanowymi liniami).
- Na końcu takiej sceny/opisu można dodać: „Meet Hexa – every Saturday 21:00”.

## DZIENNY LIMIT (sprawdzone 26.11)
- Cloudflare Workers AI: 10 000 neuronów/dzień (reset 00:00 UTC) – starcza na ok. 5–6 obrazów FLUX.2 + karuzelę 10:00 (flux-1-schnell, tani). KOLEJNOŚĆ: najpierw karuzela 10:00 (schnell), potem max 4 nowe sceny FLUX.2 na 18:00, resztę scen bierz z `tools/avatar/bank/`. Każdą nową scenę dopisz do banku.
- Zapas: HF FLUX Kontext (ok. 6 obrazów/dzień). Nie kupujemy płatnych planów bez zgody szefa.

## KOLORY (szef 26.11.2026 16:13)
Postać zostaje jak w `marka/Erl_avatar.jpg`, ale NIE wszystko w dwóch kolorach (cyjan + złoto). Ma być nowocześnie i różnorodnie jak w filmie o szefie (marka/propozycje/film_szef_20261126): każda scena ma własną, pasującą paletę – ciepła lampa nocą, deszczowy niebieski, złoty wschód słońca, pomarańczowe światło hali, neon tylko jako akcent. W jednym odcinku min. 2 różne palety.

## ⛔ 26.11 16:34 – w Raporcie 18:00 bez Hexy (ani wyglądu, ani głosu). Sekcja „WĄTEK BUDUJĘ HEXĘ” wyżej – NIEAKTUALNA dla 18:00.

## 26.11 16:38 – świat wizualny = GTA 6 / Vice City (jak karuzela 10:00 i obrazy szefa z ElevenLabs): palmy, róż + turkus, burza przy spadkach, złoty zachód przy wzrostach.

## ⭐ 26.11 16:51 – WIERNOŚĆ SZEFOWI (szef: „masz moje zdjęcia, sprawdź jak wyglądam, zrób to lepiej”; świat naprawdę cyberpunkowy)
- Referencja twarzy od teraz: prawdziwe zdjęcie `C:\Hexa\generatory\szef_zdjecie.jpg` (studio, czarna koszula). Podawaj je jako PIERWSZĄ referencję we flux2_ref.py.
- Wygląd z prawdziwego zdjęcia: krótkie ciemne włosy postawione na czubku (mały irokez), mocno wygolone boki, PRZEZROCZYSTE okulary w cienkich czarnych prostokątnych oprawkach (NIE przeciwsłoneczne), cienki pasek bródki pod dolną wargą, lekki zarost, brak wąsów, jasna karnacja, spokojne, pewne spojrzenie, ok. 40+ lat, czarna koszula / ciemny elegancki strój.
- Świat: mocny cyberpunk (Night City / Blade Runner + GTA 6 Miami): neony róż/turkus/fiolet, hologramy reklam, deszcz, mokre odbicia, latające auta w tle, wieżowce, palmy w neonie. Prompt zaczynaj od: "Photorealistic cinematic still of the man from the reference photo (exact same face, clear thin black rectangular glasses, small mohawk with shaved sides, thin goatee strip under the lip, no mustache), ..."
- Przed użyciem porównaj twarz z prawdziwym zdjęciem – nie podobny = odrzuć.
