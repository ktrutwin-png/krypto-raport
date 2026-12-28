#!/usr/bin/env bash
# Kontrola filmu 18:00 przed publikacja (tylko pomiar, niczego nie zmienia w filmie).
# Na podstawie scripts/frozen-time.sh i scripts/loudness.sh z echris6/motion-video-kit (MIT).
# Uzycie: bash tools/hf18/kontrola/kontrola.sh out/<data>-18/reel.mp4
# Cele: zamrozone klatki lacznie <= ~1 s na 30 s (zadna pauza > 0,6 s poza koncowka), glosnosc ok. -14 LUFS, szczyt <= -1 dBFS.
set -euo pipefail
f="$1"
ffmpeg -hide_banner -i "$f" -vf "fps=10,scale=320:-1,format=gray,tblend=all_mode=difference,signalstats,metadata=print:key=lavfi.signalstats.YAVG" -an -f null - 2>&1 \
 | grep -o "YAVG=[0-9.]*" | awk -F= '{t=NR/10; if($2<0.35){n++; printf "%.1f ", t}} END{printf "\nZAMROZONE: %.1f s\n", n/10}'
ffmpeg -hide_banner -nostats -i "$f" -af ebur128=peak=true -f null - 2>&1 | awk '/Summary/{s=1} s&&/I:/{print "GLOSNOSC:",$2,"LUFS"} s&&/LRA:/{print "ZAKRES:",$2,"LU"} s&&/Peak:/{print "SZCZYT:",$2,"dBFS"}'
