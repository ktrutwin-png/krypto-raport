r"""LOKALNY GENERATOR OBRAZOW v2 (25.12.2026) - LEKKI: szczyt ok. 4 GB RAM zamiast 10 GB.
Bez internetu, bez limitow, za darmo. Model: FLUX.2 klein 4B (Black Forest Labs, licencja Apache 2.0) w plikach GGUF 4-bit,
silnik stable-diffusion.cpp (sd-cli.exe) na CPU serwera. Wagi zostaja w 4 bitach i laduja sie po kolei (tekst -> obraz -> dekoder)
z twardym limitem --max-ram, dlatego w pamieci nigdy nie siedzi caly model naraz.
Powod zmiany: v1 (SDXL-Turbo OpenVINO) bral w szczycie 10,4 GB z 12 GB i 20.12.2026 wywolal alarm RAM 0,66 GB (szef: "nie kosztem botow").
Stara wersja: lokalny_przed_20261225.py. Pomiary i probki: reports/zmiany.md 25.12.2026, marka/propozycje/generator_lekki/.
Zmierzone 25.12.2026: bok 1024 -> szczyt 4,1 GB, ok. 20 min/obraz; bok 768 -> szczyt 3,0 GB, ok. 13 min/obraz (mniej ostry).
Ostatnie ogniwo lancucha w wizualizatorze: FLUX.2 (Cloudflare, najlepszy, logo) -> FLUX Krea (HF) -> LOKALNY (zawsze dziala).
Chroni boty: osobny proces o niskim priorytecie, max 3 watki CPU, straznik pamieci (start tylko przy wolnym RAM, przerwanie gdy brakuje).
Uzycie: python lokalny.py "<opis EN>" wynik.jpg [pion|poziom] [kroki]"""
import os, sys, time, random, subprocess
from PIL import Image, ImageFilter, ImageEnhance
try:
    import psutil
except Exception:
    psutil = None
KAT = r"C:\Hexa\generatory"
SD = os.path.join(KAT, "sdcpp", "sd-cli.exe")
GGUF = os.path.join(KAT, "modele", "gguf")
MODEL = os.path.join(GGUF, "flux-2-klein-4b-Q4_0.gguf")
TEKST = os.path.join(GGUF, "Qwen3-4B-Q4_0.gguf")
VAE = os.path.join(GGUF, "split_files", "vae", "flux2-vae.safetensors")
LOG = os.path.join(KAT, "out", "lokalny_sd.log")
ROBOCZA = int(os.environ.get("HEXA_ROBOCZA", "1024"))  # dluzszy bok roboczy w pikselach; wynik zawsze 1536x864 / 864x1536
MAX_RAM_GB = "3"        # limit pamieci na wagi modelu (sd-cli --max-ram)
WATKI = "3"             # z 6 rdzeni; reszta dla botow
START_WOLNE_GB = 6.0    # straznik: nie zaczynaj obrazu, gdy wolnego RAM jest mniej (szczyt 4,1 GB + zapas dla botow)
STOP_WOLNE_GB = 1.5     # straznik: przerwij obraz, gdy w trakcie wolnego RAM zostaje mniej
LIMIT_S = 3600
_pipe = None            # zgodnosc z fabryka_nocna.py (jej straznik ustawia lokalny._pipe = None); model zyje tylko w procesie sd-cli
def pipe():
    return None
def _wolne():
    return psutil.virtual_memory().available / 1e9 if psutil else 99.0
def _zajety():
    """Drugi sd-cli naraz = 8 GB, wiec zawsze tylko jeden obraz w tym samym czasie (fabryka i wizualizator)."""
    return bool(psutil) and any((p.info["name"] or "").lower() == "sd-cli.exe" for p in psutil.process_iter(["name"]))
def generuj(prompt, out, uklad="pion", kroki=4, seed=None):
    if _zajety():
        raise MemoryError("generator zajety - inny obraz wlasnie sie liczy")
    if _wolne() < START_WOLNE_GB:
        raise MemoryError(f"STRAZNIK PAMIECI: wolne {_wolne():.1f} GB < {START_WOLNE_GB} GB - nie zaczynam obrazu (boty maja pierwszenstwo)")
    kr = ROBOCZA * 9 // 16 // 16 * 16
    w, h = (kr, ROBOCZA) if uklad == "pion" else (ROBOCZA, kr)
    seed = int(seed) if seed is not None else random.randint(1, 10**9)
    os.makedirs(os.path.dirname(LOG), exist_ok=True)
    png = os.path.splitext(out)[0] + "_sd.png"
    cmd = [SD, "--diffusion-model", MODEL, "--vae", VAE, "--llm", TEKST, "-p", prompt, "--cfg-scale", "1.0", "--steps", str(int(kroki)),
           "-W", str(w), "-H", str(h), "--seed", str(seed), "-o", png, "--threads", WATKI, "--max-ram", MAX_RAM_GB]
    t = time.time()
    with open(LOG, "w", encoding="utf-8") as lg:
        pr = subprocess.Popen(cmd, stdout=lg, stderr=subprocess.STDOUT, cwd=os.path.dirname(SD), creationflags=0x00004000 | 0x08000000)  # niski priorytet, bez okna
        while pr.poll() is None:
            time.sleep(2)
            if _wolne() < STOP_WOLNE_GB or time.time() - t > LIMIT_S:
                pr.kill(); pr.wait()
                raise MemoryError(f"STRAZNIK PAMIECI: przerwany obraz (wolne {_wolne():.1f} GB, czas {round(time.time() - t)} s)")
    if pr.returncode != 0 or not os.path.exists(png):
        ogon = open(LOG, encoding="utf-8", errors="replace").read()[-400:]
        raise RuntimeError(f"sd-cli kod {pr.returncode}: {ogon}")
    # powiekszenie do 1536x864 + wyostrzenie, zeby dorownac rozdzielczoscia FLUX
    cel = (864, 1536) if uklad == "pion" else (1536, 864)
    im = Image.open(png).convert("RGB").resize(cel, Image.LANCZOS).filter(ImageFilter.UnsharpMask(1.6, 70, 2))
    im = ImageEnhance.Contrast(im).enhance(1.05)
    im.save(out, quality=95)
    try: os.remove(png)
    except OSError: pass
    print(f"LOKALNY OK {out} {round(time.time() - t, 1)} s", flush=True)
    return out
if __name__ == "__main__":
    generuj(sys.argv[1], sys.argv[2], sys.argv[3] if len(sys.argv) > 3 else "pion", sys.argv[4] if len(sys.argv) > 4 else 4)
