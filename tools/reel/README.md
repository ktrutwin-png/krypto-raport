# ZASADY PUBLIKACJI erl.grey83 - JEDYNE OBOWIAZUJACE (od 2.12.2026)

> Szef 1.12.2026 18:32: "zostajemy przy tym, co teraz ustalilismy, nic nie poprawiamy - skupiam sie tylko na tradingu". Stare zasady przeniesione do ARCHIWUM_zasady_do_01-12-2026.md - NIE stosowac. Zmiana tylko na wyrazne polecenie szefa.

## Uklad dnia (staly od 2.12.2026)
- **Szef 6.12.2026 09:57: Instagram = TYLKO 10:00 karuzela codziennie (także niedziela), 18:00 raport codziennie, sobota 21:00 Przygody Hexy. Weekly, Shorts i wszystko inne – WYŁĄCZONE.** (Niedzielny Weekly Market Brief – NIEAKTUALNE, nie publikować.)
- **10:00 - karuzela "CRYPTO & GOLD REPORT"** (bez glosu, bez filmu)
- **18:00 - pelny raport dnia** (film z szefem + glos Hexy)
- **Sobota 21:00 - serial Hexy** (tools/hexa_seria/, bez zmian)
- Szef 1.12 18:35: bez testu i porownywania statystyk - uklad zostaje, nie wracamy do tematu.
- Publikujemy TYLKO na Instagramie (Windsor, konto erl.grey83). Brak YouTube/X/Facebook to nie blad.

## TEST 18:00 "HOOK + OKLADKA + SZKIELET" (szef 6.12.2026 09:03: "Tak testujemy") - pon 7.12 do nd 13.12.2026
Wylacznie raport 18:00. Styl, kolory, glos (Christopher/Sonia), postacie, tla, Enso, opis i 10:00 - BEZ ZMIAN. Zmieniamy tylko pakowanie i strukture.
1. OBIETNICA (staly naglowek w glowie kazdego odcinka): "Every evening at 6: what really moved gold, the dollar and crypto today - in one minute, facts only - plus one step of our build toward freedom."
2. HOOK (pierwsze 2 s, glos + duzy napis na ekranie): napisz 3 hooki, wybierz 1. Kazdy otwiera luke ciekawosci, ktorej nie da sie zamknac bez ogladania; NIE zdradza odpowiedzi (zle: "Gold fell 1% because of the Fed"; dobrze: "One sentence from the Fed moved gold 40 dollars. Here it is."). Mechanizm codziennie inny: pon pytanie, wt kontrast (wszyscy myslali X, stalo sie Y), sr liczba, czw blad/pulapka, pt stawka (co sie stanie, jesli...), sob "sprawdzamy wczorajsze", nd zagadka tygodnia. Zakaz clickbaitu i nieprawdy - hook musi sie sprawdzic w filmie.
3. OKLADKA (klatka okladki IG): jeden obiekt, jeden punkt skupienia, mocny kontrast z tlem, max 4 slowa duzym krojem, kolor zgodny z klimatem marki; nie powtarzac kompozycji z poprzedniego dnia.
4. SZKIELET (50-70 s): 0-3 s hook + pierwsza obietnica odpowiedzi; 3-15 s otwarte pytanie nr 1 (np. "but the dollar did something stranger"); ok. 45% filmu RE-HOOK (nowa luka zanim uwaga spadnie); zamkniecie petli w kolejnosci; lekcja dnia 1 zdanie; KONIEC = zapowiedz jutra jednym zdaniem (co sprawdzimy jutro), zeby nastepny odcinek byl "must".
5. POMIAR: przed 1. odcinkiem testu zapisz w reports/test_18_hooki.md wyniki odcinkow 18:00 z 30.11-6.12 z Windsor (instagram: views/plays, reach, sredni czas ogladania, zapisy, udostepnienia). Po kazdym odcinku testu dopisz te same liczby + uzyty hook i mechanizm. Nd 13.12 wieczorem: porownanie tydzien do tygodnia, prostymi liczbami; DO RAPORTU w dzienniku zespolu jedna linia z werdyktem (zostaje / wraca stare). Po tescie zostaje tylko to, co dalo lepsze liczby.

## 10:00 - karuzela CRYPTO & GOLD REPORT
- Wzor 1:1: reports/2026-10-27-18/ (slide1-3.jpg + caption.txt), styl "SYSTEM ONLINE / NEON MARKET FEED", 3 slajdy 1080x1350:
  1) PRZEGLAD - zloto (XAU) i BTC duze karty, w tabelce 24h ZAWSZE caly nasz portfel: XRP, XLM, XDC, ONDO, ALGO, HBAR (+ ETH, SOL) (szef 8.12.2026: brakowalo ONDO i ALGO - maja byc codziennie, tez w SCOREBOARD 24h/7d), dolar (DXY), total market cap, dominacja BTC, Fear&Greed;
  2) TOP STORIES - 3 newsy dnia, kazdy z tagiem, 2 zdaniami i zrodlem (min. 2 zrodla);
  3) SCOREBOARD 24h i 7d + 3 kafelki + TAKEAWAY.
- TECZA TYGODNIA - CALY RAPORT W KOLORZE DNIA (szef 3.12.2026 21:36, ZASTEPUJE stary zapis "tylko kolor przewodni"): PODKLAD/SZABLON (tlo, karty, ramki, siatka, poswiata) zawsze w kolorze dnia; NAPISY (tytul, akcenty, tagi) agent dobiera dowolnie - moga byc w roznych kolorach, byle czytelne i pasujace (szef 3.12 21:37), od czerwonego w pon do fioletowego w nd: pon #FF3B3B, wt #FF8A1F, sr #FFD21F, czw #2EE66B, pt #1FA8FF, sob #5B5BFF, nd #B44BFF. Gotowa paleta: tools/raport/paleta_dnia.py (bg1/bg2/bg3, card/card2, A/B, muted) - uzywaj jej w build.py, ZERO stalego fioletu/magenty z poprzednich dni. Stale zostaja tylko: zielony/czerwony dla wzrostow/spadkow, neon, glebia, kroj. Przed publikacja sprawdz slajd 1: czy CALE tlo jest w kolorze dnia.
- Slajdy rysujemy w kodzie (PIL). ZERO obrazow FLUX/Cloudflare o 10:00 - cala dzienna pula idzie na 18:00.
- Dane prawdziwe z godziny publikacji: CoinGecko/CoinMarketCap, zloto Twelve Data. Stopka: zrodla + "For information only, not investment advice."
- Publikacja: Windsor instagram create_carousel_post. Opis jak w 2026-10-27-18/caption.txt.

## 18:00 - pelny raport dnia (szef + glos Hexy)
- Tresc: co sie wydarzylo przez CALY dzien - dane z USA, zloto, dolar, krypto (XRP/XLM/XDC/ONDO/ALGO) z prawdziwymi liczbami i min. 2 zrodlami; krotki watek "nasz rozwoj" (Hexa, boty, aplikacja Hexa Trading - ogolnie); lekcja dnia (dyscyplina, cierpliwosc, ryzyko).
- Postacie: szef = avatar (tools/avatar/README.md; szef NIE ma kolczykow - prompt "no earrings, no ear piercings", sprawdz uszy; BEZ ZEGARKA - szef 6.12.2026: prompt "no wristwatch, bare wrists", zadnych ujec "dlon z zegarkiem", sprawdz nadgarstki), glos Christopher: LEKTOR_GLOS=en-US-ChristopherNeural, LEKTOR_RATE=-15%, LEKTOR_PITCH=-8Hz (Sonia -10%; ustawia to kino.py). Hexy NIE widac - tylko jej glos (scena "kto": "hexa", glos Sonia), 2-3 wymiany dialogu: szef pyta, Hexa podaje dane dnia.
- Sceny: szef w swoim biurze tradera / w miescie, kazdy dzien inne ujecia. Cala pula Cloudflare (10k neuronow/dzien, reset 01:00 czasu NL) na 18:00: 6-8 nowych scen FLUX.2 (tools/avatar/), reszta z banku tools/avatar/bank/. Kazda nowa scene dopisz do banku.
- TLO DOPASOWANE DO TEMATU i za kazdym razem ZASKAKUJACE: rozmowa o Fed -> budynek Rezerwy Federalnej, o zlocie -> np. skarbiec, sztabki, wykres zlota (Fort Knox to tylko przyklad). Przed renderem sprawdz tla z ostatnich 7 odcinkow w reports/diary_18.md i nie powtarzaj. KLIMAT I KOLORYSTYKA MARKI STALE (nasz neonowy cyberpunk z glebia) - zmienia sie tylko tresc i motyw.
- Obrazy tylko legalne: wygenerowane przez nas (FLUX.2, prompt z "no signs, no billboards, no storefront lettering, no readable text anywhere"), darmowe z licencja (Unsplash, autor w opisie) albo domena publiczna rzadu USA - licencje kazdego zdjecia zapisz w scenes.json. NIGDY obrazkow z artykulow (Reuters, Getty, Bloomberg...) ani zdjec realnych osob publicznych. Wlasne wykresy z prawdziwych danych jako nakladka.
- **TEMPO GLOSU (szef 16.12.2026 06:53): glos byl "jak na przewijaniu w przod" - ZAKAZ przyspieszania gotowego filmu (zadnego x1,09/x1,1/x1,15, atempo, setpts). Za dlugi film = KROTSZY TEKST, nigdy szybszy glos. Tempo glosow tylko z kino.py (Christopher -15%, Sonia -10%).**
- Montaz: tools/kino/kino.py <folder> (napisy karaoke automatycznie), ~60-90 s, licznik "DAY N" (26.11 = DAY 1), nawiazanie jednym zdaniem do wczoraj; streszczenie i tla odcinka zapisz w reports/diary_18.md. Plansza koncowa i "Not financial advice".
- Opis IG: 2-3 zdania + "Day N of building freedom" + max 5 tagow + "Not financial advice" + CTA "Comment TRADE to get the list" (lista: https://github.com/ktrutwin-png/krypto-raport/tree/main/trading-tools).
- Publikacja: Windsor instagram create_video_post (raw URL mp4 z GitHuba).

## Zawsze, na kazdej publikacji
- Znak Enso: ostatni krok `python tools/znak/enso_znak.py <plik>` (plik marka/Enso_znak_wodny.png, nigdy nie generowac Enso od nowa). Bez znaku = nie publikuj.
- Lektor tylko przez tools/reel/lektor.py (edge-tts, na SERWERZE) - powstaje .words.json do napisow karaoke.
- Informacja neutralna: nigdy "dobre/zle wiadomosci" - podajemy fakty, ludzie oceniaja sami.
- NIGDY: transakcje, salda, kwoty i wyniki szefa, sygnaly, "kupuj/sprzedaj", obietnice zysku, imie/miasto/praca szefa.
- Opisy i teksty lektora przez skill humanizer. Przed publikacja obejrzyj min. 3 klatki (ostrosc, literowki, prawdziwe liczby).
- W dzienniku (reports/dziennik_zespolu.md) "IG ok" tylko z media id.
- Zero kosztow: bez platnych generatorow i kredytow ElevenLabs.
