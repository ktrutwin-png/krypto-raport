r"""FABRYKA OBRAZOW - WEEKEND, wersja SZABLON 2027 (szef 1.01.2027: "generujesz zawsze na weekend obrazy... zgodnie z tymi nowymi grafikami").
Rusza w sobote 01:30 (zadanie "Hexa Nocna Fabryka") i liczy bez przerwy do niedzieli 22:00 - przed otwarciem zlota jest cisza.
CO SIE ZMIENILO (stara wersja: fabryka_nocna_przed_20270101.py): koniec z "kolorem dnia" i planem na daty. Teraz powstaje
BIBLIOTEKA TEMATOW pod nowy wyglad: tlo MUSI pasowac do tresci (Fed -> budynek Fedu, zloto -> skarbiec, spadek -> czerwony wykres).
Styl "premium zloto": glebokie granatowo-czarne cienie + cieple zlote swiatlo; sceny spadku czerwone, wzrostu zielone.
Uklad kadru pod Szablon 2027: temat w GORNEJ polowie (napisy karuzeli i filmu sa na dole), dol kadru ciemny i spokojny.
Kolejnosc: runda 1 = po jednym obrazie na kazdy temat (najwazniejsze najpierw), runda 2 = drugi wariant w innym swietle, itd. (max WARIANTY).
Bank: C:\Hexa\generatory\bank_nocny. Nazwa: s27_<kategoria>_<temat>_v<N>.jpg + .txt z opisem. Spis dla agentow: INDEKS_2027.txt (odswiezany po kazdym obrazie).
Stare pliki (daty, kolory dnia) zostaja w banku - nadal mozna ich uzywac do scen lekcji.
Przerwany przebieg wznawia sie od brakujacych. Log: C:\Hexa\generatory\fabryka_log.txt
Uzycie reczne: --plan (wypisz plan) | --sztuk N (zrob N kolejnych od razu, bez patrzenia na dzien) | --indeks (tylko odswiez spis)."""
import os, sys, random, time, datetime, glob
sys.path.insert(0, r"C:\Hexa\generatory")
BANK = os.environ.get("HEXA_BANK", r"C:\Hexa\generatory\bank_nocny"); LOG = os.environ.get("HEXA_FABRYKA_LOG", r"C:\Hexa\generatory\fabryka_log.txt")
INDEKS = os.path.join(BANK, "INDEKS_2027.txt")
KONIEC_NIEDZIELA = 22; MAX = 400; WARIANTY = 4
STYL = "ultra photorealistic photograph, real camera, cinematic lighting, sharp detail, natural imperfections, no people, no text, no letters, no numbers, no signage, no logos, no watermark"
UKLAD = "main subject in the upper half of the frame, lower third of the frame dark and calm, plain unmarked surfaces"
# swiatlo kolejnych wariantow tematow "zlotych" (tematy z wlasnym kolorem - spadek, wzrost, alarm - maja swiatlo w opisie)
SWIATLO = ["warm golden light accents against deep navy-black shadows, elegant premium mood",
           "cold blue moonlight with small warm golden highlights, deep shadows, elegant premium mood",
           "first light of dawn, soft amber glow and long shadows, deep navy sky, elegant premium mood",
           "dramatic low golden side light through haze, rich contrast, deep black shadows, elegant premium mood"]
KADR = ["low angle hero shot", "wide establishing shot", "three-quarter view", "close cinematic shot"]
# (kategoria, temat, kiedy uzyc - po polsku dla agentow, opis sceny EN, wlasny_kolor)
# wlasny_kolor=True: nie doklejaj zlotego swiatla (scena ma swoj kolor w opisie)
B = [
 # --- XRP - glowna waluta portfela (szef 2.01.2027: "fajnie by bylo miec grafiki z XRP"). Logo XRP nie rysujemy: motyw przewodni to
 #     srebrna moneta bez znaku i kregi na wodzie (ripple = zmarszczka na wodzie) w chlodnym niebiesko-srebrnym swietle; nazwe XRP piszemy sami w naglowku ---
 ("news", "xrp", "XRP - informacja neutralna", "one large plain unmarked polished silver coin standing on its edge at the centre of perfect concentric ripples spreading on dark still water, cold blue and silver light, deep black background", True),
 ("news", "xrp_spadek", "XRP spada", "one large completely blank smooth silver disc coin with a mirror-polished empty face, no engraving, no portrait, no face, sinking halfway into dark water with concentric ripples around it, deep red light, a glowing red line chart plunging steeply downward from the upper left to the lower right blurred in the dark background", True),
 ("news", "xrp_wzrost", "XRP rosnie", "one large plain unmarked silver coin rising out of dark water with concentric ripples and bright droplets around it, emerald green light, a glowing green line chart climbing steeply upward from the lower left to the upper right blurred in the dark background", True),
 ("news", "xrp_platnosci", "XRP - platnosci miedzynarodowe, banki, przelewy transgraniczne, Ripple", "planet Earth at night seen from orbit with thin arcs of blue-white light connecting the continents, city lights glowing, deep black space", True),
 ("news", "xrp_most", "XRP jako most miedzy walutami i bankami, partnerstwa", "long elegant bridge made of blue-white light crossing dark water between two monumental bank buildings with stone columns at night, blank smooth stone without any inscription", True),
 ("news", "xrp_ksiega", "XRP Ledger, siec, szybkosc transakcji, aktualizacje", "streams of silver-blue light racing through a long dark tunnel of glass panels, a completely blank smooth mirror-polished silver disc coin with an empty face, no engraving, no portrait, floating in the centre", True),
 # --- NEWS: instytucje i miejsca (prawdziwe zdjecie z Openverse ma pierwszenstwo; to jest zapas) ---
 ("news", "fed", "Fed, stopy procentowe USA, Powell, FOMC", "monumental white marble central bank building in Washington with tall columns and a stone eagle sculpture above the entrance, blank smooth stone frieze without any inscription, dark empty windows, at night", False),
 ("news", "kapitol", "Kongres, Senat, Izba Reprezentantow, ustawy USA", "the United States Capitol building with its white dome at night, the building fills the upper half of the frame, dark calm reflecting water below", False),
 ("news", "bialy_dom", "Bialy Dom, prezydent USA, rozporzadzenia", "the White House north facade with columns seen across a dark lawn at dusk, windows glowing", False),
 ("news", "skarb_usa", "Departament Skarbu USA, dlug, obligacje", "monumental neoclassical treasury building with a long row of granite columns at night", False),
 ("news", "regulacje", "SEC, regulacje, pozwy, wyroki, prawo krypto", "antique brass scales of justice and a wooden gavel on a dark marble desk", False),
 ("news", "sad", "sad, proces, ugoda, wyrok", "grand courthouse steps leading to tall stone columns at night, empty", False),
 ("news", "ue", "Unia Europejska, Parlament Europejski, MiCA", "modern glass parliament building with a curved facade and a row of flagpoles with plain blue flags at blue hour", False),
 ("news", "ebc", "EBC, stopy w strefie euro, Lagarde", "tall twisted glass twin tower of a central bank in Frankfurt by the river at night", False),
 ("news", "wall_street", "Wall Street, gielda NYSE, akcje, S&P 500", "narrow Manhattan street canyon at night with a stone stock exchange facade with tall columns lit by warm floodlights, blank smooth stone frieze without any inscription, empty street without cars", False),
 ("news", "gielda", "gielda, handel, wolumen, sesja", "empty stock exchange trading hall with rows of dark blurred glowing screens", False),
 ("news", "bank", "bank, banki, kredyt, bankructwo banku", "monumental old bank building with heavy stone columns and bronze doors at night, blank smooth stone frieze without any inscription", False),
 ("news", "azja", "Azja, Japonia, Hongkong, sesja azjatycka", "Tokyo skyline at night after rain seen from a high rooftop, distant towers glowing", False),
 ("news", "chiny", "Chiny, Szanghaj, juan, cla na Chiny", "Shanghai riverside skyline with futuristic towers at night seen across dark water", False),
 ("news", "londyn", "Londyn, Bank Anglii, funt, sesja londynska", "City of London financial district skyline at dawn with fog over the river", False),
 ("news", "mennica", "mennica, bicie monet, podaz, halving", "heavy steel coin press in a mint striking a blank golden coin, sparks and warm glow", False),
 ("news", "konferencja", "konferencja prasowa, wystapienie, zapowiedz danych", "empty press conference podium with a cluster of microphones seen from a low camera angle, the podium and microphones fill the upper half of the frame, spotlights from above in a dark hall", False),
 # --- NEWS: rynki i aktywa ---
 ("news", "btc", "Bitcoin - informacja neutralna", "one large golden bitcoin coin standing on its edge on black marble, blurred night city lights far behind", False),
 ("news", "btc_spadek", "Bitcoin spada, krach, wyprzedaz", "one large golden bitcoin coin on dark wet asphalt at night, deep red light, a glowing red line chart plunging steeply downward from the upper left to the lower right, blurred across the dark sky behind", True),
 ("news", "btc_wzrost", "Bitcoin rosnie, rekord, odbicie", "one large golden bitcoin coin on dark polished stone at night, emerald green light, a glowing green line chart climbing steeply upward from the lower left to the upper right, blurred across the dark sky behind", True),
 ("news", "altcoiny", "altcoiny, XRP, XLM, SOL, HBAR - neutralnie (monety BEZ znakow)", "several completely blank smooth silver and gold disc coins with empty mirror-polished faces, no engraving, no digits, no portraits, floating in the air in a dark blue hall, soft light from above", False),
 ("news", "altcoiny_spadek", "altcoiny spadaja", "completely blank smooth silver and gold disc coins with empty mirror-polished faces, no engraving, no digits, no portraits, falling through the air in a dark hall, deep red light and red streaks of light", True),
 ("news", "altcoiny_wzrost", "altcoiny rosna", "completely blank smooth silver and gold disc coins with empty mirror-polished faces, no engraving, no digits, no portraits, rising upward through the air in a dark hall, emerald green light from below", True),
 ("news", "zloto_sztabki", "zloto - cena, popyt, bank centralny kupuje zloto", "neatly stacked gold bullion bars inside a private vault, polished metal reflections", False),
 ("news", "zloto_skarbiec", "zloto - rezerwy, skarbiec, bezpieczna przystan", "massive round steel vault door standing half open with golden light and gold bars glowing inside", False),
 ("news", "zloto_plynne", "zloto - produkcja, rafineria, rekord ceny", "molten gold pouring into a mould in a dark foundry, bright glow and sparks", False),
 ("news", "srebro", "srebro", "stacked silver bullion bars on dark stone with cold reflections", False),
 ("news", "dolar", "dolar, indeks dolara, gotowka", "thick bundles of plain green banknotes seen edge-on, stacked inside a dark steel vault", False),
 ("news", "ropa", "ropa, energia, OPEC", "oil pumpjacks silhouetted on a dark plain at dusk", False),
 ("news", "stopy_cisnienie", "stopy procentowe, inflacja, presja na rynek", "antique brass pressure gauge with a blank unmarked dial and the needle deep in the red zone, steam pipes behind", False),
 ("news", "inflacja", "inflacja, CPI, ceny rosna", "stacks of plain gold coins rising step by step like a staircase on black marble", False),
 ("news", "etf", "ETF, fundusze, naplywy, instytucje", "wall of identical steel safe deposit boxes in a vault, one box open with golden light shining out", False),
 ("news", "wieloryb", "wieloryby, duzi gracze, wielki transfer", "enormous whale silhouette gliding beneath a tiny boat in a dark ocean, light shining from below", True),
 ("news", "kopalnia_btc", "gornicy bitcoina, hashrate, trudnosc", "long aisle of crypto mining machines with glowing fans in a dark industrial hall", False),
 ("news", "hack", "wlamanie, kradziez, awaria gieldy, ostrzezenie", "dark server room aisle lit by red emergency light, one server cabinet door open", True),
 ("news", "blockchain", "siec, blockchain, aktualizacja, tokenizacja", "long chain of glowing glass cubes linked by beams of light across a dark hall", False),
 ("news", "stablecoin", "stablecoiny, USDT, USDC, rezerwy", "perfectly even stacks of identical plain silver coins on a steel table, precise and orderly", False),
 ("news", "krach", "caly rynek spada, panika", "financial district skyline at night under a deep red sky, a glowing red line chart plunging steeply downward from the upper left to the lower right, blurred across the sky", True),
 ("news", "rajd", "caly rynek rosnie, euforia", "financial district skyline at night under a dark emerald sky, a glowing green line chart climbing steeply upward from the lower left to the upper right, blurred across the sky", True),
 ("news", "cla_handel", "cla, handel, wojna handlowa, lancuchy dostaw", "container port with tall cranes at night, calm water reflections", False),
 ("news", "geopolityka", "geopolityka, napiecia, wojna, sankcje", "antique globe on a dark desk under a single lamp with chess pieces standing around it", False),
 # --- FILM 18:00 ---
 ("film", "wykres_czerwony", "tlo pod szklany panel wykresu - spadek", "dark office at night with three curved monitors glowing with red candlestick charts, soft focus, red reflections on the desk", True),
 ("film", "wykres_zielony", "tlo pod szklany panel wykresu - wzrost", "dark office at night with three curved monitors glowing with green candlestick charts, soft focus, green reflections on the desk", True),
 ("film", "wykres_neutralny", "tlo pod wykres albo tablice cen (watchlist)", "dark trading desk at night with curved monitors showing soft blurred glowing charts, out of focus, calm", False),
 ("film", "strach", "Fear & Greed - strach", "antique brass gauge with a blank coloured dial from red to green, needle far in the red zone, dark workshop", True),
 ("film", "chciwosc", "Fear & Greed - chciwosc", "antique brass gauge with a blank coloured dial from red to green, needle far in the green zone, dark workshop", True),
 ("film", "pytanie", "YOUR CALL - pytanie do widza", "two tall doors at the end of a dark corridor, one glowing emerald green and one glowing red", True),
 ("film", "rozdroze", "YOUR CALL - dwie drogi", "empty road splitting into two directions at night, one way lit warm gold and one way lit cold blue", True),
 # --- LEKCJE (przenosnie do nauki tradingu) ---
 ("lekcja", "cierpliwosc", "cierpliwosc, czekanie na potwierdzenie", "hourglass with golden sand on a trader's desk beside dark monitors", False),
 ("lekcja", "stop_loss", "stop loss, ochrona kapitalu", "climber's safety rope and steel carabiner holding firm on a steep rock wall", False),
 ("lekcja", "ryzyko", "ryzyko, wielkosc ryzyka", "tightrope stretched between two skyscrapers high above a glowing city", False),
 ("lekcja", "dzwignia", "dzwignia, kruchosc", "tall fragile house of blank playing cards on a glass table", False),
 ("lekcja", "dyscyplina", "dyscyplina, zasady ponad emocje", "chess board with gold and black pieces, one gold king standing", False),
 ("lekcja", "plan", "plan, przygotowanie", "brass compass lying on an old unlabeled map", False),
 ("lekcja", "dziennik", "dziennik tradera, notatki", "open blank leather notebook and a fountain pen under a desk lamp", False),
 ("lekcja", "emocje", "emocje, strach kontra chciwosc", "red and blue smoke colliding in a dark room", True),
 ("lekcja", "zmiennosc", "zmiennosc, burza na rynku", "lightning storm over a city skyline at night", True),
 ("lekcja", "plynnosc", "plynnosc, glebokosc rynku", "dark ocean surface with deep currents and light shining from below", True),
 ("lekcja", "wybicie", "wybicie z konsolidacji", "huge wave bursting through a stone harbour wall", False),
 ("lekcja", "falszywe_wybicie", "falszywe wybicie, pulapka", "mirror maze with glowing corridors and a single real exit", False),
 ("lekcja", "wsparcie", "wsparcie", "massive stone pillars holding up a glowing glass floor", False),
 ("lekcja", "opor", "opor", "glass ceiling high above with bright light pressing against it", False),
 ("lekcja", "trend", "trend", "winding mountain road with long light trails at night", False),
 ("lekcja", "konsolidacja", "konsolidacja, rynek w waskim zakresie", "calm lake locked between two steep canyon walls", False),
 ("lekcja", "wielkosc_pozycji", "wielkosc pozycji", "row of brass weights from tiny to large beside a precision balance scale", False),
 ("lekcja", "spread", "spread, koszty", "narrow gap between two huge steel gears with light passing through", False),
 ("lekcja", "cierpliwy_lowca", "cierpliwy lowca, selekcja okazji", "owl on a branch above a sleeping city at night", False),
 ("lekcja", "cienki_rynek", "cienki rynek, swieta, maly wolumen", "empty trading floor at night with chairs pushed in and a single desk lamp left on", False),
]
def log(*a):
    s = f"{datetime.datetime.now():%Y-%m-%d %H:%M:%S} " + " ".join(str(x) for x in a)
    print(s, flush=True)
    with open(LOG, "a", encoding="utf-8") as f: f.write(s + "\n")
def czas_ok(t=None):
    """Sobota cala doba, niedziela do 22:00 (rynek zlota stoi)."""
    t = t or datetime.datetime.now()
    return t.weekday() == 5 or (t.weekday() == 6 and t.hour < KONIEC_NIEDZIELA)
def plan():
    """Lista (nazwa_pliku, opis, kategoria, temat, kiedy). Runda po rundzie: najpierw v1 wszystkich tematow, potem v2..."""
    out = []
    for w in range(WARIANTY):
        for i, (kat, temat, kiedy, scena, wlasny) in enumerate(B):
            swiatlo = "" if wlasny else f", {SWIATLO[w % len(SWIATLO)]}"
            kadr = f", {KADR[(i + w) % len(KADR)]}" if w else ""
            out.append((f"s27_{kat}_{temat}_v{w + 1}.jpg", f"{scena}{swiatlo}, {UKLAD}{kadr}", kat, temat, kiedy))
    return out
def jest(nazwa): return os.path.exists(os.path.join(BANK, nazwa)) or os.path.exists(os.path.join(BANK, "uzyte", nazwa))
def ile_w_banku(): return len(glob.glob(os.path.join(BANK, "*.jpg")))
def indeks():
    """Spis biblioteki dla agentow: temat -> pliki. Czytaj TEN plik, zeby dobrac tlo do tresci."""
    kiedy = {(k, t): (kd, i) for i, (k, t, kd, _, _) in enumerate(B)}
    grupy = {}
    for p in sorted(glob.glob(os.path.join(BANK, "s27_*.jpg"))):
        n = os.path.basename(p); cz = n[4:-4].rsplit("_v", 1)[0]; kat, temat = cz.split("_", 1)
        grupy.setdefault((kat, temat), []).append(n)
    linie = ["BIBLIOTEKA TEL - SZABLON 2027 (fabryka weekendowa). Folder: C:\\Hexa\\generatory\\bank_nocny",
             "Dobierz tlo do TRESCI (kolumna 'kiedy'). Przed uzyciem OBEJRZYJ plik: pseudo-litery, cyfry, zly symbol, ludzie = wez inny wariant.",
             "Po uzyciu dopisz linie do uzycia_2027.log: RRRR-MM-DD | 10 albo 18 | nazwa_pliku. Nie bierz pliku uzytego w ostatnich 7 dniach, jesli jest inny wariant.",
             "Pliki NIE sa przenoszone do 'uzyte' - biblioteka jest wielokrotnego uzytku. Stare pliki z data w nazwie = dawny styl (kolor dnia), dobre tylko do scen lekcji.",
             f"Odswiezono: {datetime.datetime.now():%Y-%m-%d %H:%M}", "", "kategoria | temat | kiedy uzyc | pliki"]
    for (kat, temat), pliki in sorted(grupy.items(), key=lambda x: kiedy.get(x[0], ("", 999))[1]):
        linie.append(f"{kat} | {temat} | {kiedy.get((kat, temat), ('?', 0))[0]} | {', '.join(pliki)}")
    brak = [f"{k}/{t}" for (k, t, _, _, _) in B if (k, t) not in grupy]
    if brak: linie += ["", "Jeszcze nie ma (zrobi kolejny weekend albo generator na zadanie): " + ", ".join(brak)]
    with open(INDEKS, "w", encoding="utf-8") as f: f.write("\n".join(linie) + "\n")
def zrob(nazwa, opis, seed, kat, temat, kiedy):
    import lokalny
    out = os.path.join(BANK, nazwa)
    lokalny.generuj(f"{opis}. {STYL}", out, "pion", 4, seed=seed)
    with open(out + ".txt", "w", encoding="utf-8") as f: f.write(f"{opis} | pion | {kat} | {temat} | {kiedy}")
    indeks(); log("OK", nazwa)
def main():
    os.makedirs(BANK, exist_ok=True); a = sys.argv[1:]; calosc = plan()
    if "--plan" in a:
        for n, o, *_ in calosc: print("JEST" if jest(n) else "brak", n, "|", o)
        return
    if "--indeks" in a:
        indeks(); print("indeks odswiezony:", INDEKS); return
    reczne = int(a[a.index("--sztuk") + 1]) if "--sztuk" in a else None
    if reczne is None and not czas_ok():
        print("dzien roboczy - fabryka stoi (RAM dla botow)"); return
    log("START Szablon 2027, biblioteka tematow - brakuje", sum(not jest(n) for n, *_ in calosc), "z", len(calosc), f"({len(B)} tematow x {WARIANTY} warianty)")
    rng = random.Random(); bledy = {}; zrobione = 0
    while (zrobione < reczne) if reczne is not None else czas_ok():
        if ile_w_banku() >= MAX: log("bank pelny", MAX); break
        # 2 nieudane proby = pozycja pominieta w tym przebiegu
        nast = next((x for x in calosc if not jest(x[0]) and bledy.get(x[0], 0) < 2), None)
        if not nast: break
        nazwa, opis, kat, temat, kiedy = nast
        try:
            zrob(nazwa, opis, rng.randint(1, 10**9), kat, temat, kiedy); zrobione += 1
        except MemoryError as e:      # straznik pamieci albo generator zajety: czekaj, pozycja zostaje w planie
            log("czekam 2 min:", e); time.sleep(120)
        except Exception as e:
            bledy[nazwa] = bledy.get(nazwa, 0) + 1; log("BLAD", nazwa, repr(e)[:300]); time.sleep(30)
    indeks()
    log("KONIEC, z biblioteki brakuje", sum(not jest(n) for n, *_ in calosc), "| w banku", ile_w_banku())
if __name__ == "__main__":
    main()
