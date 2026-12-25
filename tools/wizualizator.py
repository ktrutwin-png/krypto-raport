r"""WIZUALIZATOR v2 19.12.2026 (szef: "zbuduj sobie narzedzie, ktore naprawde dojebaloby graficznie"; 18:35 "realistyka + nasze logo na przedmiotach").
Fotorealistyczne kinowe sceny z kilku ujec naraz. Silnik: FLUX.2 dev (Cloudflare, darmowa pula, reset 01:00 NL), zapas: FLUX Krea (hexa_gen.py).
Uzycie:
  python wizualizator.py <nazwa> "<opis EN>" ["ujecie1|ujecie2|..."] [--logo "gdzie logo, EN"] [--pion]
  --logo  : nasze Enso (logo_enso.jpg) idzie jako obraz referencyjny i model umieszcza je realistycznie na przedmiocie
            (np. "engraved on every gold bar", "glowing on the trading screen", "embossed on the vault door").
            Wymaga puli Cloudflare (zapas Krea nie zna logo -> wtedy scena bez logo i wpis w logu).
  --pion  : 768x1344 (Reels/okladka 4:5 docinana), domyslnie 1344x768.
Wynik: C:\Hexa\generatory\out\<nazwa>\NN.jpg (+ NN_raw.jpg przed obrobka) i arkusz.jpg.
Obrobka "realizm": delikatne wyostrzenie, ziarno filmowe, lekka winieta, korekta czerni - jak zdjecie z aparatu, nie z grafiki."""
import sys, os, json, base64, subprocess, requests, random
from PIL import Image, ImageFilter, ImageEnhance, ImageDraw

SEJF = r"C:\Hexa\sejf"
OUT = r"C:\Hexa\generatory\out"
LOGO = r"C:\Hexa\generatory\logo_enso.jpg"
STYL = ("ultra photorealistic photograph, real camera, cinematic lighting, shot on medium format camera, 35mm lens, "
        "natural imperfections, physically accurate materials, reflections and shadows, crisp micro detail, "
        "volumetric atmosphere, high dynamic range, absolutely no letters, words, numbers or text anywhere "
        "except the logo if requested, no watermark, no real brand logos")
DOMYSLNE = [
    "side view on dark ocean waves at night under a full moon",
    "aerial drone shot from above at golden hour",
    "interior at night, warm ambient light",
    "rear three-quarter view at sunset",
]

def cf(prompt, out, w, h, ref=None):
    k = open(os.path.join(SEJF, "cloudflare.txt"), encoding="utf-8").read().strip()
    acc = open(os.path.join(SEJF, "cloudflare_konto.txt"), encoding="utf-8").read().strip()
    files = {"prompt": (None, prompt), "width": (None, str(w)), "height": (None, str(h)), "steps": (None, "28")}
    if ref:
        files["input_image_0"] = ("ref.jpg", open(ref, "rb"), "image/jpeg")
    r = requests.post(f"https://api.cloudflare.com/client/v4/accounts/{acc}/ai/run/@cf/black-forest-labs/flux-2-dev",
                      headers={"Authorization": f"Bearer {k}"}, files=files, timeout=240)
    j = r.json()
    if not j.get("success"):
        raise RuntimeError(json.dumps(j.get("errors"))[:300])
    open(out, "wb").write(base64.b64decode(j["result"]["image"]))

def zapas(prompt, out, pion):
    nazwa = os.path.splitext(os.path.basename(out))[0] + "_hf" + str(random.randint(100, 999))
    subprocess.run([sys.executable, r"C:\Hexa\generatory\hexa_gen.py", "obraz", prompt, "9:16" if pion else "16:9", nazwa],
                   check=True, timeout=600)
    for e in (".webp", ".png", ".jpg"):
        p = os.path.join(OUT, nazwa + e)
        if os.path.exists(p):
            Image.open(p).convert("RGB").save(out, quality=95); return
    raise RuntimeError("zapas bez pliku")

BANK = r"C:\Hexa\generatory\bank_nocny"
def bank_wez(opis, ujecie):
    """Najlepiej pasujaca, NIEUZYTA scena z banku nocnej fabryki (dopasowanie slow kluczowych); po uzyciu plik idzie do uzyte\."""
    import glob, shutil, re
    pliki = glob.glob(os.path.join(BANK, "*.jpg"))
    if not pliki: return None
    slowa = set(re.findall(r"[a-z]{4,}", (opis + " " + ujecie).lower()))
    def wynik(p):
        txt = p + ".txt"
        t = open(txt, encoding="utf-8").read().lower() if os.path.exists(txt) else ""
        return len(slowa & set(re.findall(r"[a-z]{4,}", t)))
    best = max(pliki, key=wynik)
    if wynik(best) < 2: return None
    os.makedirs(os.path.join(BANK, "uzyte"), exist_ok=True)
    dst = os.path.join(BANK, "uzyte", os.path.basename(best)); shutil.move(best, dst)
    if os.path.exists(best + ".txt"): shutil.move(best + ".txt", dst + ".txt")
    return dst

def realizm(src, dst):
    im = Image.open(src).convert("RGB")
    im = im.filter(ImageFilter.UnsharpMask(radius=1.4, percent=55, threshold=2))
    im = ImageEnhance.Contrast(im).enhance(1.04)
    w, h = im.size
    # ziarno filmowe
    noise = Image.effect_noise((w, h), 9).convert("RGB")
    im = Image.blend(im, Image.blend(im, noise, 0.5), 0.06)
    # winieta
    mask = Image.new("L", (w, h), 0)
    ImageDraw.Draw(mask).ellipse((-w * 0.15, -h * 0.2, w * 1.15, h * 1.2), fill=255)
    mask = mask.filter(ImageFilter.GaussianBlur(min(w, h) // 6))
    dark = ImageEnhance.Brightness(im).enhance(0.72)
    im = Image.composite(im, dark, mask)
    im.save(dst, quality=94)

def przygotuj_logo():
    if os.path.exists(LOGO):
        return LOGO
    src = r"C:\Hexa\krypto-raport\marka\Enso_czyste_1080.png"
    lg = Image.open(src).convert("RGBA")
    bg = Image.new("RGBA", lg.size, (12, 12, 16, 255))
    bg.alpha_composite(lg)
    bg.convert("RGB").resize((768, 768)).save(LOGO, quality=95)
    return LOGO

def main():
    a = sys.argv[1:]
    logo_gdzie = None; pion = False
    if "--logo" in a:
        i = a.index("--logo"); logo_gdzie = a[i + 1]; del a[i:i + 2]
    if "--pion" in a:
        a.remove("--pion"); pion = True
    nazwa, opis = a[0], a[1]
    ujecia = a[2].split("|") if len(a) > 2 and a[2].strip() else DOMYSLNE
    w, h = (768, 1344) if pion else (1344, 768)
    d = os.path.join(OUT, nazwa); os.makedirs(d, exist_ok=True)
    ref = przygotuj_logo() if logo_gdzie else None
    gotowe = []
    for i, u in enumerate(ujecia, 1):
        raw = os.path.join(d, f"{i:02d}_raw.jpg"); out = os.path.join(d, f"{i:02d}.jpg")
        prompt = f"{opis}. {u}."
        if ref:
            prompt += (f" Use the exact logo from the reference image (an open circle with a gap, a hexagon inside it "
                       f"and a rising gold chart line ending in a round dot, passing out through the gap) and place it {logo_gdzie}, realistically integrated into the material "
                       f"with correct perspective, lighting and reflections, not a flat sticker.")
        prompt += " " + STYL
        try:
            cf(prompt, raw, w, h, ref); zrodlo = "FLUX.2" + (" + logo" if ref else "")
        except Exception as e:
            print("cloudflare:", e, "-> zapas FLUX Krea (bez logo)")
            try:
                zapas(prompt, raw, pion); zrodlo = "FLUX Krea"
            except Exception as e2:
                print("krea:", e2, "-> LOKALNY generator na serwerze (bez limitow)")
                bank = bank_wez(opis, u)
                if bank:
                    Image.open(bank).convert("RGB").save(raw, quality=95); zrodlo = "bank nocnej fabryki"
                else:
                    import datetime as _dt
                    if _dt.datetime.now().weekday() not in (5, 6):  # szef 20.12.2026: grafika nie kosztem botow - lokalny (9 GB RAM) tylko sob/nd
                        print(f"POMINIETE ujecie {i}: pule puste, a lokalny generator w dni robocze wylaczony (RAM dla botow)"); continue
                    import lokalny
                    try: lokalny.generuj(prompt[:900], raw, "pion" if pion else "poziom"); zrodlo = "LOKALNY"
                    except MemoryError as e3: print(f"POMINIETE ujecie {i}: {e3}"); continue  # weekend: fabryka liczy, jeden obraz naraz
        realizm(raw, out)
        print(f"OK {out} ({zrodlo})"); gotowe.append(out)
    tw, th = (w // 2, h // 2)
    ims = [Image.open(p).convert("RGB").resize((tw, th)) for p in gotowe]
    kol = 2 if not pion else 3
    rows = (len(ims) + kol - 1) // kol
    sheet = Image.new("RGB", (kol * tw + (kol + 1) * 10, rows * th + (rows + 1) * 10), (8, 10, 20))
    for i, im in enumerate(ims):
        sheet.paste(im, (10 + (i % kol) * (tw + 10), 10 + (i // kol) * (th + 10)))
    sheet.save(os.path.join(d, "arkusz.jpg"), quality=92)
    print("ARKUSZ", os.path.join(d, "arkusz.jpg"))

if __name__ == "__main__":
    main()
