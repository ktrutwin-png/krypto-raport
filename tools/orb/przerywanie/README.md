# Przerywanie Hexy głosem (barge-in) – 24.12.2026

Szef: „kiedy ja mówię, ona słucha; kiedy ona mówi, mogę jej przerwać w pół zdania”.

- `PrzerwijLogika.java` – decyzja co 20 ms (czysta Java; ta sama klasa w telefonie i w teście).
- `Przerwij.java` – mikrofon w telefonie (tor rozmowy z tłumikiem echa), pauza/wznowienie/przerwanie.
- `przerywanie_orb.py` – łatka budowy ORB (ostatnia w `C:\Hexa\orb\build_rdzen.ps1`).
- `probki.py` + `TestPrzerwij.java` – test na nagranych próbkach (głos Hexy z `glos_cache`, zero kredytów).
- `serwer.ps1` – kroki na serwerze: `test`, `kopia`, `build`, `install`, `ptest`, `przywroc`, `on`, `off`.

Kopia robocza na serwerze: `C:\Hexa\orb\przerywanie\` (pliki brane z repo: `git show origin/main:tools/orb/przerywanie/...`).

## Jak wyłączyć
1. Od ręki, bez wgrywania: `serwer.ps1 -Co off` (włączenie: `-Co on`) – Hexa wraca do starego ucha (słowa).
2. Stara wersja aplikacji: `serwer.ps1 -Co przywroc` (wgrywa `C:\Hexa\orb\ORB_telefon_20261224_przed_przerywaniem.apk`).
3. Na stałe z budowy: pusty plik `C:\Hexa\orb\przerywanie\WYLACZ` i przebudowa.

`versionCode` aplikacji celowo bez zmian – starą wersję da się wgrać zwykłym `adb install -r`, bez kasowania danych Hexy.
