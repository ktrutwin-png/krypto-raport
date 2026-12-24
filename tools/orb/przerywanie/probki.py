# -*- coding: utf-8 -*-
# 24.12.2026 - test logiki przerywania Hexy na nagranych probkach (serwer; bez telefonu i bez ElevenLabs).
# Glos Hexy = juz nagrane pliki z C:\Hexa\rdzen\glos_cache (zero kredytow), glos "szefa" = darmowy edge-tts,
# kaszel / stuk / szum = syntetyczne. Lokalnie (Linux, bez tych plikow) uzywa darmowego flite z ffmpeg.
# Uzycie: python probki.py [katalog_roboczy]   -> wyniki.txt + kod wyjscia 0, gdy wszystko zgodne z oczekiwaniem
import os, sys, subprocess, glob, shutil
import numpy as np

TU = os.path.dirname(os.path.abspath(__file__))
ROB = sys.argv[1] if len(sys.argv) > 1 else os.path.join(TU, "_rob")
os.makedirs(ROB, exist_ok=True)
CACHE = r"C:\Hexa\rdzen\glos_cache"
SERWER = os.path.isdir(CACHE)
FF = shutil.which("ffmpeg") or "ffmpeg"
RATE = 24000
rng = np.random.default_rng(11)


def sh(a, **k):
    return subprocess.run(a, capture_output=True, text=True, encoding="utf-8", errors="replace", **k)


def do_pcm(src, rate):
    r = subprocess.run([FF, "-v", "error", "-y", "-i", src, "-ac", "1", "-ar", str(rate), "-f", "s16le", "-"], capture_output=True)
    return np.frombuffer(r.stdout, dtype="<i2").astype(np.float64)


def mowa(tekst_pl, tekst_en, glos_pl, glos_en, rate, nazwa):
    """darmowy glos: edge-tts na serwerze, flite lokalnie"""
    if SERWER:
        mp3 = os.path.join(ROB, nazwa + ".mp3")
        if not os.path.exists(mp3):
            r = sh([sys.executable, "-m", "edge_tts", "--voice", glos_pl, "--text", tekst_pl, "--write-media", mp3], timeout=90)
            if not os.path.exists(mp3):
                raise SystemExit("edge-tts nie dal pliku: " + r.stderr[-300:])
        return do_pcm(mp3, rate)
    r = subprocess.run([FF, "-v", "error", "-f", "lavfi", "-i", "flite=text='%s':voice=%s" % (tekst_en, glos_en),
                        "-ac", "1", "-ar", str(rate), "-f", "s16le", "-"], capture_output=True)
    return np.frombuffer(r.stdout, dtype="<i2").astype(np.float64)


def db_akt(x):
    """poziom mowy: RMS ramek glosniejszych niz -50 dBFS"""
    n = len(x) // 320
    if n == 0:
        return -120.0
    fr = x[:n * 320].reshape(n, 320)
    e = (fr ** 2).mean(axis=1)
    akt = e > (32768 * 10 ** (-50 / 20)) ** 2
    if not akt.any():
        return -120.0
    return 10 * np.log10(e[akt].mean() / 32768.0 ** 2)


def na_poziom(x, db):
    return x * 10 ** ((db - db_akt(x)) / 20)


def kaszel(sr=16000):
    out = np.zeros(int(0.75 * sr))
    for start in (0.0, 0.38):
        n = int(0.26 * sr); t = np.arange(n) / sr
        sz = rng.standard_normal(n)
        sz = np.convolve(sz, np.ones(3) / 3, mode="same")
        sz = sz - np.convolve(sz, np.ones(40) / 40, mode="same")
        obw = np.minimum(t / 0.008, 1) * np.exp(-t / 0.07)
        i = int(start * sr); out[i:i + n] += sz * obw
    return out / np.abs(out).max() * 32768 * 10 ** (-8 / 20)


def stuk(sr=16000):
    out = np.zeros(int(0.9 * sr))
    for k in range(3):
        n = int(0.05 * sr); t = np.arange(n) / sr
        s = (np.sin(2 * np.pi * 180 * t) + 0.7 * np.sin(2 * np.pi * 1300 * t)) * np.exp(-t / 0.008)
        i = int(k * 0.28 * sr); out[i:i + n] += s
    return out / np.abs(out).max() * 32768 * 10 ** (-4 / 20)


def szum(n, db):
    b = rng.standard_normal(n)
    f = np.fft.rfft(b); k = np.arange(len(f)); k[0] = 1
    r = np.fft.irfft(f / np.sqrt(k), n)
    return r / np.sqrt((r ** 2).mean()) * 32768 * 10 ** (db / 20)


# ---------- glosy ----------
if SERWER:
    pl = sorted(p for p in glob.glob(os.path.join(CACHE, "*.pcm")) if 190000 <= os.path.getsize(p) <= 320000)[:3]
    zd = [np.frombuffer(open(p, "rb").read(), dtype="<i2").astype(np.float64) for p in pl]
    zrodlo_hexy = "nagrane zdania Hexy z glos_cache: " + ", ".join(os.path.basename(p)[:10] for p in pl)
else:
    zd = [mowa("", t, "", "slt", RATE, "h%d" % i) for i, t in enumerate([
        "Gold is trading higher today because the dollar is getting weaker and investors are looking for safety.",
        "The Asian session built the point of control near the top of the range and London confirmed it.",
        "If the price comes back to the value area high we can look for an entry with a tight stop."])]
    zrodlo_hexy = "flite slt (lokalnie)"
przerwa = np.zeros(int(0.5 * RATE))
ref = np.concatenate([zd[0], przerwa, zd[1], przerwa, zd[2]])
ref_plik = os.path.join(ROB, "hexa_ref.pcm")
ref.astype("<i2").tofile(ref_plik)
dl_ms = int(len(ref) * 1000 / RATE)
pauza1_ms = int(len(zd[0]) * 1000 / RATE)

szef_zd = mowa("Hexa, poczekaj chwilę, powiedz mi lepiej, jaka jest teraz cena złota i co robi dolar.",
               "Hexa wait a moment, tell me instead what is the price of gold right now and what the dollar is doing.",
               "pl-PL-MarekNeural", "rms", 16000, "szef_zdanie")
szef_stop = mowa("Stop!", "Stop!", "pl-PL-MarekNeural", "rms", 16000, "szef_stop")
tv = mowa("Dzisiaj w programie porozmawiamy o pogodzie na święta, o korkach na drogach i o tym, co słychać w sporcie. Zostańcie z nami, bo to dopiero początek.",
          "Today we will talk about the weather for the holidays, about traffic on the roads and about sports. Stay with us because this is only the beginning.",
          "pl-PL-ZofiaNeural", "awb", 16000, "tv")
# sama mowa bez ciszy na poczatku (zeby czas reakcji liczyc od pierwszej gloski)
def bez_ciszy(x):
    i = np.argmax(np.abs(x) > 600); return x[max(0, i - 80):]
szef_zd, szef_stop = bez_ciszy(szef_zd), bez_ciszy(szef_stop)

MYSL = 1000
N_CALE = int((MYSL + dl_ms + 1500) * 16)


def sciezka(*klocki):
    out = np.zeros(N_CALE)
    for t_ms, x in klocki:
        i = int((MYSL + t_ms) * 16); x = x[:max(0, N_CALE - i)]
        out[i:i + len(x)] += x
    return out


tv_dlugie = np.tile(tv, 1 + N_CALE // max(1, len(tv)))[:N_CALE]
# (nazwa, sciezka near, oczekiwanie, poczatek mowy szefa w ms od startu glosu Hexy, limit reakcji ms)
SCEN = [
    ("sama Hexa (cisza w pokoju)", sciezka(), "nic", None, None),
    ("szef mowi normalnie", sciezka((3000, na_poziom(szef_zd, -28))), "przerwij", 3000, 700),
    ("szef mowi cicho", sciezka((3000, na_poziom(szef_zd, -33))), "przerwij", 3000, 1000),
    ("szef mowi glosno", sciezka((3000, na_poziom(szef_zd, -20))), "przerwij", 3000, 700),
    ("jedno slowo: stop", sciezka((3000, na_poziom(szef_stop, -24))), "przerwij", 3000, 800),
    ("szef od razu na poczatku", sciezka((300, na_poziom(szef_zd, -28))), "przerwij", 300, 1500),
    ("szef w przerwie miedzy zdaniami", sciezka((pauza1_ms + 80, na_poziom(szef_zd, -28))), "przerwij", pauza1_ms + 80, 700),
    ("kaszel x2", sciezka((3000, kaszel())), "nic", None, None),
    ("stuk x3", sciezka((3000, stuk())), "nic", None, None),
    ("szum tla (wentylator)", szum(N_CALE, -45), "nic", None, None),
    ("szum tla + szef", szum(N_CALE, -45) + sciezka((3000, na_poziom(szef_zd, -28))), "przerwij", 3000, 800),
    ("telewizor cicho w tle", na_poziom(tv_dlugie, -48), "nic", None, None),
]
# (nazwa, ile echa zostaje po tlumiku telefonu [dB], oczekiwane slabeAec)
ECHA = [("tlumik echa dobry (-38 dB)", -38, False), ("tlumik echa sredni (-30 dB)", -30, False), ("bez tlumika (-6 dB)", -6, True)]

# ---------- kompilacja ----------
kl = os.path.join(ROB, "klasy"); os.makedirs(kl, exist_ok=True)
javac = shutil.which("javac") or (glob.glob(r"C:\Hexa\orb\jdk-17\**\javac.exe", recursive=True) or ["javac"])[0]
java = os.path.join(os.path.dirname(javac), "java.exe" if os.name == "nt" else "java")
r = sh([javac, "-nowarn", "-encoding", "UTF-8", "-d", kl, os.path.join(TU, "PrzerwijLogika.java"), os.path.join(TU, "TestPrzerwij.java")])
if r.returncode:
    raise SystemExit("javac: " + r.stderr[-1500:])

wy = ["TEST PRZERYWANIA HEXY - " + zrodlo_hexy, "odpowiedz Hexy %d ms, kazdy scenariusz 2 razy z rzedu (1 = pierwsza odpowiedz po starcie aplikacji)" % dl_ms, ""]
zle = 0
for en, edb, slabe_ocz in ECHA:
    wy.append("== " + en)
    for i, (nazwa, near, ocz, t0, limit) in enumerate(SCEN):
        nf = os.path.join(ROB, "near_%d.pcm" % i)
        np.clip(near, -32768, 32767).astype("<i2").tofile(nf)
        r = sh([java, "-cp", kl, "com.hexa.orb.TestPrzerwij", ref_plik, str(RATE), nf, str(edb), "80", "2"], timeout=300)
        if r.returncode:
            raise SystemExit("java: " + r.stderr[-1500:])
        opis = []; ok = True
        for odp in ("1", "2"):
            ln = [l.split(" ", 3) for l in r.stdout.splitlines() if l.startswith(odp + " ")]
            prz = [int(l[1]) for l in ln if l[2] == "PRZERWIJ"]
            pau = [int(l[1]) for l in ln if l[2] == "PAUZA"]
            stan = [l for l in ln if l[1] == "STAN"]
            slabe = "slabeAec=true" in " ".join(stan[0]) if stan else False
            if slabe_ocz:      # bez tlumika: najwazniejsze, zeby Hexa nie przerywala sama sobie; logika ma uznac tor za slaby (telefon wraca do starego ucha)
                falsz = [t for t in prz + pau if t0 is None or t < MYSL + t0]
                dobrze = not falsz and (slabe or bool(prz))
                opis.append("odp%s: %s%s" % (odp, "wykrywa slaby tlumik -> stare ucho" if slabe else ("przerwanie mimo echa" if prz else "NIE wykrywa slabego tlumika"), ", FALSZYWE reakcje %s" % falsz if falsz else ""))
            elif ocz == "nic":
                dobrze = not prz and len(pau) <= 0
                opis.append("odp%s: %s" % (odp, "bez reakcji" if not prz and not pau else ("PRZERWANIE %s" % prz if prz else "pauzy %s" % pau)))
            else:
                start = MYSL + t0
                wczesne = [t for t in prz + pau if t < start]
                cisza = [t for t in prz + pau if start <= t]          # Hexa milknie (pauza albo przerwanie)
                traf = [t for t in prz if start <= t <= start + limit + 500]
                dobrze = bool(traf) and not wczesne and min(cisza) <= start + limit
                if odp == "1" and t0 < 1000:
                    dobrze = not wczesne      # pierwsza odpowiedz po starcie aplikacji: pierwsza sekunda to nauka echa
                if "slowo" in nazwa and edb > -35 and not traf:
                    dobrze = not wczesne      # przy slabszym tlumiku jedno krotkie slowo moze dac tylko pauze (Hexa mowi dalej)
                opis.append("odp%s: %s" % (odp, ("milknie po %d ms, slucha po %d ms" % (min(cisza) - start, traf[0] - start)) if traf
                                           else ("ZA WCZESNIE %s" % wczesne if wczesne else ("za pozno %s" % [t - start for t in prz] if prz else "brak przerwania" + (" (nauka echa)" if odp == "1" and t0 < 1000 else "") + (", pauzy %s" % [t - start for t in pau] if pau else "")))))
            ok = ok and dobrze
        if not ok:
            zle += 1
        wy.append("  [%s] %-34s %s" % ("OK " if ok else "ZLE", nazwa, " | ".join(opis)))
    wy.append("")
wy.append("WYNIK: %s (%d niezgodnych)" % ("WSZYSTKO OK" if zle == 0 else "SA NIEZGODNOSCI", zle))
open(os.path.join(ROB, "wyniki.txt"), "w", encoding="utf-8").write("\n".join(wy))
print("\n".join(wy))
sys.exit(0 if zle == 0 else 1)
