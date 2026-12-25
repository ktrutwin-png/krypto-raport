# Lekki generator lokalny – pomiary 25.12.2026

Serwer vmi3737651 (12 GB RAM, 6 vCPU, bez karty graficznej), 3 wątki, niski priorytet. Te same opisy co w banku nocnej fabryki.

| Wariant | Szczyt RAM | Czas / obraz | Wynik |
|---|---|---|---|
| Obecny: SDXL-Turbo OpenVINO int8, wszystko naraz | 10,4 GB (log 20.12) | ok. 220 s | punkt odniesienia (`*_1_obecny_*`) |
| A: ten sam SDXL-Turbo ładowany etapami | > 5,7 GB – strażnik przerwał przy 2 GB wolnego | – | odrzucony (sam UNet po rozpakowaniu wag nie mieści się w progu) |
| B: FLUX.2 klein 4B OpenVINO int4, etapami | > 5,9 GB – strażnik przerwał (sam enkoder tekstu 5,4 GB) | – | odrzucony |
| C: FLUX.2 klein 4B GGUF Q4_0, stable-diffusion.cpp, `--max-ram 3`, bok 768 | 3,04 GB | 758 s (12,6 min) | działa, obraz mniej ostry (`zloto_2_nowy_bok768`) |
| **D: jak C, bok 1024 (wdrożony)** | **4,13 GB** | **ok. 1165 s (19,4 min)** | **wdrożony** (`*_3_nowy_bok1024`) |

Próbna pętla 3 obrazów nowym `lokalny.py` (jeden proces, jak fabryka): szczyt 4,13 GB przy każdym obrazie, wolny RAM 8,4 → min 4,3 GB, po obrazie wraca do 8,4 GB.

Model: FLUX.2 klein 4B (Black Forest Labs, Apache 2.0), enkoder tekstu Qwen3-4B (Apache 2.0), silnik stable-diffusion.cpp (MIT). Pliki: `C:\Hexa\generatory\modele\gguf` (4,8 GB), `C:\Hexa\generatory\sdcpp`.

Ocena jakości: nowy trzyma się całego opisu i wygląda jak zdjęcie (trzy monitory z prawdziwymi świecami, błyskawice za szybą, dłoń górnika w starej uliczce); obecny gubił połowę opisu. Słabości nowego: lekko przeostrzone krawędzie po powiększeniu, drobne pseudo-znaki na rancie monety i fryzie budynku (obecny miał to samo).

Powrót do starej wersji: `lokalny_przed_20261225.py` → `lokalny.py` + ponowne pobranie wag (`lokalny_install.ps1`, 4,4 GB).
Szybszy tryb: zmienna `HEXA_ROBOCZA=768` (3,0 GB, 13 min, mniej ostro).
