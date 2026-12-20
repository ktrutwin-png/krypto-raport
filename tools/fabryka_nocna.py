r"""NOCNA FABRYKA OBRAZOW (szef 19.12.2026: "pomnoz sobie nieograniczone mozliwosci, za darmo, bez limitow").
Co noc 01:30-07:00 lokalny generator (SDXL-Turbo na CPU serwera, niski priorytet - boty maja pierwszenstwo)
produkuje zapas fotorealistycznych scen do raportow 10:00 i 18:00. Kazda scena losowana z tysiecy kombinacji
(temat x miejsce x swiatlo x kadr), wiec sie nie powtarzaja. Bank: C:\Hexa\generatory\bank_nocny (max 250 scen).
Wizualizator bierze z banku, gdy wyczerpie sie pula Cloudflare i FLUX Krea."""
import os, sys, random, time, datetime, glob, hashlib
sys.path.insert(0, r"C:\Hexa\generatory")
import lokalny
BANK = r"C:\Hexa\generatory\bank_nocny"; os.makedirs(BANK, exist_ok=True)
KONIEC_GODZ = 7; MAX = 250
TEMATY = ["stack of gold bullion bars", "single gold coin standing on its edge", "golden bitcoin coin", "trader's desk with three curved monitors showing candlestick charts",
          "bank vault door half open with golden light inside", "stock exchange trading floor", "gold nuggets in a miner's hand", "luxury sailing catamaran",
          "futuristic concept sports car", "elegant wristwatch with a minimalist dial", "glass skyscraper top", "server room with blue lights",
          "chess board with gold and black pieces", "hourglass with golden sand", "ancient gold coins in a wooden chest", "cargo ship at a container port",
          "oil tanker at sea", "central bank building with columns", "mountain summit at dawn", "lighthouse in a storm", "rocket launch",
          "silver bars stacked", "dollar banknotes drifting in the air", "city intersection with neon reflections in rain", "drone flying over a city"]
MIEJSCA = ["on black marble", "in a dark private vault", "in a rainy cyberpunk megacity at night", "on a misty harbour at dawn", "in a minimalist penthouse",
           "on an empty desert road", "in a snowy mountain landscape", "in a futuristic glass office", "on a calm ocean", "in an old European city street"]
SWIATLO = ["golden hour sunlight", "cold blue moonlight", "neon violet and cyan glow", "warm candle light", "dramatic storm light with lightning",
           "soft overcast daylight", "red emergency light", "sunrise backlight with lens flare", "spotlight from above in darkness"]
KADR = ["close-up macro shot", "wide establishing shot", "low angle hero shot", "aerial drone view", "three-quarter view", "shallow depth of field portrait framing"]
STYL = "ultra photorealistic photograph, real camera, cinematic lighting, sharp detail, natural imperfections, no text, no letters, no watermark"
def ile_w_banku(): return len(glob.glob(os.path.join(BANK, "*.jpg")))
def main():
    # 20.12.2026: generator bierze ok. 9 GB z 12 GB RAM juz przy 1. obrazie -> tylko gdy rynek zlota stoi (noce sob i nd), dopoki nie ma lzejszego modelu
    if datetime.datetime.now().weekday() not in (5, 6):
        print("dzien roboczy - fabryka stoi (RAM dla botow)"); return
    rng = random.Random()
    while datetime.datetime.now().hour < KONIEC_GODZ and ile_w_banku() < MAX:
        uklad = rng.choice(["pion", "pion", "poziom"])
        opis = f"{rng.choice(TEMATY)} {rng.choice(MIEJSCA)}, {rng.choice(SWIATLO)}, {rng.choice(KADR)}"
        h = hashlib.sha1(opis.encode()).hexdigest()[:10]
        out = os.path.join(BANK, f"{datetime.datetime.now():%Y%m%d_%H%M}_{uklad}_{h}.jpg")
        try:
            lokalny.generuj(f"{opis}. {STYL}", out, uklad, 4, seed=rng.randint(1, 10**9))
            open(out + ".txt", "w", encoding="utf-8").write(opis + f" | {uklad}")
        except Exception as e:
            print("blad", e); time.sleep(30)
        # STRAZNIK PAMIECI (szef 20.12.2026: fabryka zajela 9 GB z 12) - boty maja pierwszenstwo
        try:
            import psutil, gc
            rss = psutil.Process().memory_info().rss / 1e9
            if rss > 5.0:
                print(f"pamiec {rss:.1f} GB -> zwalniam model", flush=True); lokalny._pipe = None; gc.collect()
            while psutil.virtual_memory().available / 1e9 < 2.5 and datetime.datetime.now().hour < KONIEC_GODZ:
                lokalny._pipe = None; gc.collect(); time.sleep(120)
        except Exception as e:
            print("straznik", e)
    print("KONIEC, w banku:", ile_w_banku())
if __name__ == "__main__":
    main()
