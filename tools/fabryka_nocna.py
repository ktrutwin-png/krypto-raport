r"""FABRYKA OBRAZOW - WEEKEND (szef 25.12.2026: "weekendy na pelnej parze, nawet w dzien; w sobote i niedziele obrazy
na caly tydzien na Instagrama - nauki o 18:00, tradingowe - i tla kolorystycznie do raportu o 10").
Rusza w sobote 01:30 (zadanie "Hexa Nocna Fabryka") i liczy bez przerwy do niedzieli 22:00 - przed otwarciem zlota jest cisza.
Kolejnosc: (1) PLAN TYGODNIA pon-nd: na kazdy dzien 3 tla do karuzeli 10:00 i 8 scen do lekcji 18:00, w kolorze dnia
(tecza jak tools/raport/paleta_dnia.py); (2) gdy plan gotowy - luzne sceny losowe jak dawniej, do MAX sztuk w banku.
Bank: C:\Hexa\generatory\bank_nocny. Nazwa planu: RRRRMMDD_dzien_godzina_nr_pion_temat.jpg (data dnia publikacji) + .txt z opisem.
Przerwany przebieg wznawia sie od brakujacych. Log: C:\Hexa\generatory\fabryka_log.txt
Uzycie reczne: --plan (tylko wypisz plan) | --sztuk N (zrob N kolejnych z planu od razu, bez patrzenia na dzien)."""
import os, sys, random, time, datetime, glob, hashlib
sys.path.insert(0, r"C:\Hexa\generatory")
BANK = r"C:\Hexa\generatory\bank_nocny"; LOG = r"C:\Hexa\generatory\fabryka_log.txt"
KONIEC_NIEDZIELA = 22; MAX = 250
STYL = "ultra photorealistic photograph, real camera, cinematic lighting, sharp detail, natural imperfections, no text, no letters, no watermark"
DNI = ["pon", "wt", "sr", "czw", "pt", "sob", "nd"]
KOLOR = ["deep crimson red", "vivid amber orange", "golden yellow", "emerald green", "electric azure blue", "deep indigo blue", "rich violet purple"]
# tla 10:00 - sceny neutralne (nie mowia, ze cos rosnie albo spada); gora kadru ciemna i pusta pod tytul
TLA_10 = [("skarbiec", "long private vault corridor with neatly stacked gold bullion bars"), ("miasto", "financial district skyline at night seen from a high rooftop"),
          ("moneta", "single golden bitcoin coin standing on its edge on black marble"), ("gielda", "empty stock exchange trading hall with dark blurred screens"),
          ("bank", "monumental central bank building with stone columns at night"), ("port", "container port with cranes at night, calm water reflections"),
          ("serwery", "long server room aisle with glowing status lights"), ("waga", "antique brass balance scale holding a gold bar and a golden coin"),
          ("sejf", "massive round steel vault door standing half open"), ("sztabka", "one gold bar lying on dark wet stone"),
          ("wiezowce", "looking straight up between glass skyscrapers at night"), ("monety", "pile of plain gold coins on dark velvet"),
          ("most", "long suspension bridge leading into a city at night"), ("gory", "mountain ridge above a sea of clouds before dawn")]
# lekcje 18:00 - obrazowe przenosnie do nauki tradingu. NIE pisz w opisach "neon" ani "cyberpunk": model dorysowuje wtedy szyldy z pseudo-literami (proba 25.12.2026)
LEKCJE_18 = [("stop_loss", "climber's safety rope and carabiner holding firm on a steep rock wall"), ("ryzyko", "tightrope stretched between two skyscrapers above a glowing city"),
             ("cierpliwosc", "hourglass with golden sand on a trader's desk beside dark monitors"), ("sesja_azja", "Tokyo skyline at night after rain, empty street with reflections"),
             ("sesja_londyn", "London financial district at dawn, fog over the river"), ("sesja_nowy_jork", "narrow Manhattan street canyon at sunrise with a stone exchange building"),
             ("plynnosc", "dark ocean surface with deep currents and light shining from below"), ("wybicie", "huge wave bursting through a stone harbour wall"),
             ("falszywe_wybicie", "mirror maze with glowing corridors and a single real exit"), ("wsparcie", "massive stone pillars holding up a glowing glass floor"),
             ("opor", "glass ceiling high above with light pressing against it"), ("trend", "winding mountain road with long light trails at night"),
             ("konsolidacja", "calm lake locked between two steep canyon walls"), ("zmiennosc", "lightning storm over a city skyline"),
             ("dzwignia", "tall fragile house of blank playing cards on a glass table"), ("dyscyplina", "chess board with gold and black pieces, one gold king standing"),
             ("dziennik", "open blank leather notebook and a fountain pen under a desk lamp"), ("plan", "brass compass lying on an old unlabeled map"),
             ("emocje", "red and blue smoke colliding in a dark room"), ("wiadomosci", "empty press conference podium with microphones under spotlights"),
             ("bank_centralny", "grand marble hall of a central bank at night"), ("zloto", "molten gold pouring into a mould in a dark foundry"),
             ("wielkosc_pozycji", "row of gold weights from tiny to large on a precision scale"), ("wykres", "three curved monitors with glowing candlestick charts in a dark office"),
             ("bitcoin", "golden bitcoin coin on wet asphalt in the rain at night, blurred city lights behind"), ("spread", "narrow gap between two huge steel gears, light passing through"),
             ("poziomy", "stacked glowing glass platforms rising in a dark hall"), ("cierpliwy_lowca", "owl on a branch above a sleeping city at night")]
KADR = ["close-up macro shot", "wide establishing shot", "low angle hero shot", "aerial drone view", "three-quarter view"]
KADR_18 = ["wide establishing shot", "low angle hero shot", "three-quarter view"]
# luzne sceny (dawna fabryka)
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
def log(*a):
    s = f"{datetime.datetime.now():%Y-%m-%d %H:%M:%S} " + " ".join(str(x) for x in a)
    print(s, flush=True)
    with open(LOG, "a", encoding="utf-8") as f: f.write(s + "\n")
def czas_ok(t=None):
    """Sobota cala doba, niedziela do 22:00 (rynek zlota stoi)."""
    t = t or datetime.datetime.now()
    return t.weekday() == 5 or (t.weekday() == 6 and t.hour < KONIEC_NIEDZIELA)
def poniedzialek(t=None):
    d = (t or datetime.datetime.now()).date()
    return d + datetime.timedelta(days=7 - d.weekday())
def plan(pon):
    """Lista (nazwa_pliku, opis) na tydzien od pon. Stala dla tygodnia; tematy przesuwaja sie co tydzien. Rowno po dniach, zeby przerwanie nie zostawilo dnia pustego."""
    rng = random.Random(pon.isoformat()); t10 = TLA_10[:]; t18 = LEKCJE_18[:]; rng.shuffle(t10); rng.shuffle(t18)
    def poz(godz, nr, d):
        if godz == "10":
            klucz, scena = t10[(nr * 7 + nr // 2 + d) % len(t10)]
            opis = f"{scena}, bathed in bright {KOLOR[d]} light, rich saturated color, well exposed subject in the lower half with glowing highlights, upper third of the frame dark and empty, plain unmarked surfaces"
        else:
            klucz, scena = t18[(nr * 7 + nr // 4 + d) % len(t18)]
            opis = f"{scena}, glowing {KOLOR[d]} volumetric light, futuristic cinematic atmosphere with depth, rich saturated color, plain unmarked surfaces, {KADR_18[(nr + d) % len(KADR_18)]}"
        return f"{pon + datetime.timedelta(days=d):%Y%m%d}_{DNI[d]}_{godz}_{nr + 1:02d}_pion_{klucz}.jpg", opis
    kolej = [("10", 0)] + [("18", n) for n in range(4)] + [("10", 1)] + [("18", n) for n in range(4, 8)] + [("10", 2)]
    return [poz(g, n, d) for g, n in kolej for d in range(7)]
def jest(nazwa): return os.path.exists(os.path.join(BANK, nazwa)) or os.path.exists(os.path.join(BANK, "uzyte", nazwa))
def ile_w_banku(): return len(glob.glob(os.path.join(BANK, "*.jpg")))
def zrob(nazwa, opis, uklad, seed):
    import lokalny
    out = os.path.join(BANK, nazwa)
    lokalny.generuj(f"{opis}. {STYL}", out, uklad, 4, seed=seed)
    with open(out + ".txt", "w", encoding="utf-8") as f: f.write(f"{opis} | {uklad}")
    log("OK", nazwa)
def luzna(rng):
    uklad = rng.choice(["pion", "pion", "poziom"])
    opis = f"{rng.choice(TEMATY)} {rng.choice(MIEJSCA)}, {rng.choice(SWIATLO)}, {rng.choice(KADR)}"
    return f"{datetime.datetime.now():%Y%m%d_%H%M}_{uklad}_{hashlib.sha1(opis.encode()).hexdigest()[:10]}.jpg", opis, uklad
def main():
    os.makedirs(BANK, exist_ok=True); a = sys.argv[1:]; pon = poniedzialek(); tydzien = plan(pon)
    if "--plan" in a:
        for n, o in tydzien: print("JEST" if jest(n) else "brak", n, "|", o)
        return
    reczne = int(a[a.index("--sztuk") + 1]) if "--sztuk" in a else None
    if reczne is None and not czas_ok():
        print("dzien roboczy - fabryka stoi (RAM dla botow)"); return
    log("START, plan na tydzien od", pon, "- brakuje", sum(not jest(n) for n, _ in tydzien), "z", len(tydzien))
    rng = random.Random(); bledy = {}; zrobione = 0
    while (zrobione < reczne) if reczne is not None else czas_ok():
        # 2 nieudane proby = pozycja pominieta w tym przebiegu
        nast = next(((n, o) for n, o in tydzien if not jest(n) and bledy.get(n, 0) < 2), None)
        if nast: nazwa, opis = nast; uklad = "pion"
        elif reczne is None and ile_w_banku() < MAX: nazwa, opis, uklad = luzna(rng)
        else: break
        try:
            zrob(nazwa, opis, uklad, rng.randint(1, 10**9)); zrobione += 1
        except MemoryError as e:      # straznik pamieci albo generator zajety: czekaj, pozycja zostaje w planie
            log("czekam 2 min:", e); time.sleep(120)
        except Exception as e:
            bledy[nazwa] = bledy.get(nazwa, 0) + 1; log("BLAD", nazwa, repr(e)[:300]); time.sleep(30)
    log("KONIEC, z planu brakuje", sum(not jest(n) for n, _ in tydzien), "| w banku", ile_w_banku())
if __name__ == "__main__":
    main()
