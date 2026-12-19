r"""WIZUALIZATOR 19.12.2026 (szef: "zbuduj sobie narzedzie, ktore naprawde dojebaloby graficznie").
Fotorealistyczne wizualizacje projektu z kilku ujec naraz (FLUX.2 dev na Cloudflare, zapas: FLUX Krea przez hexa_gen.py).
Uzycie: python wizualizator.py <nazwa> "<opis projektu EN>" [ujecie1|ujecie2|...]
Bez ujec -> 4 domyslne: bok na falach noca, z drona z gory, wnetrze, rufa o zachodzie.
Wynik: C:\Hexa\generatory\out\<nazwa>\<nn>_<ujecie>.jpg + arkusz.jpg (wszystkie razem)."""
import sys, os, json, base64, subprocess, requests
from PIL import Image, ImageDraw

SEJF = r"C:\Hexa\sejf"
OUT = r"C:\Hexa\generatory\out"
STYL = ("ultra photorealistic, cinematic lighting, shot on medium format camera, 35mm lens, "
        "physically accurate materials and reflections, crisp details, volumetric atmosphere, "
        "no text, no watermark, no logos of real brands")
DOMYSLNE = [
    "side view sailing on dark ocean waves at night under a full moon, starry sky, wake foam glowing",
    "aerial drone shot from above, calm turquoise sea, golden hour, full deck layout visible",
    "interior main salon at night, warm ambient light, big windows to the dark sea",
    "rear three-quarter view at sunset, open aft deck, golden light on the water",
]

def cf(prompt, out, w=1344, h=768):
    k = open(os.path.join(SEJF, "cloudflare.txt"), encoding="utf-8").read().strip()
    acc = open(os.path.join(SEJF, "cloudflare_konto.txt"), encoding="utf-8").read().strip()
    files = {"prompt": (None, prompt), "width": (None, str(w)), "height": (None, str(h)), "steps": (None, "28")}
    r = requests.post(f"https://api.cloudflare.com/client/v4/accounts/{acc}/ai/run/@cf/black-forest-labs/flux-2-dev",
                      headers={"Authorization": f"Bearer {k}"}, files=files, timeout=240)
    j = r.json()
    if not j.get("success"):
        raise RuntimeError(json.dumps(j.get("errors"))[:300])
    open(out, "wb").write(base64.b64decode(j["result"]["image"]))

def zapas(prompt, out):
    nazwa = os.path.splitext(os.path.basename(out))[0] + "_hf"
    subprocess.run([sys.executable, r"C:\Hexa\generatory\hexa_gen.py", "obraz", prompt, "16:9", nazwa], check=True, timeout=600)
    for e in (".webp", ".png", ".jpg"):
        p = os.path.join(OUT, nazwa + e)
        if os.path.exists(p):
            Image.open(p).convert("RGB").save(out, quality=94); return
    raise RuntimeError("zapas bez pliku")

def main():
    nazwa, opis = sys.argv[1], sys.argv[2]
    ujecia = sys.argv[3].split("|") if len(sys.argv) > 3 else DOMYSLNE
    d = os.path.join(OUT, nazwa); os.makedirs(d, exist_ok=True)
    gotowe = []
    for i, u in enumerate(ujecia, 1):
        out = os.path.join(d, f"{i:02d}.jpg")
        prompt = f"{opis}. {u}. {STYL}"
        try:
            cf(prompt, out); zrodlo = "FLUX.2"
        except Exception as e:
            print("cloudflare:", e, "-> zapas FLUX Krea"); zapas(prompt, out); zrodlo = "FLUX Krea"
        print(f"OK {out} ({zrodlo})"); gotowe.append(out)
    # arkusz 2 kolumny
    ims = [Image.open(p).convert("RGB").resize((1344, 768)) for p in gotowe]
    rows = (len(ims) + 1) // 2
    sheet = Image.new("RGB", (2 * 1344 + 30, rows * 768 + (rows + 1) * 10), (8, 10, 20))
    for i, im in enumerate(ims):
        sheet.paste(im, (10 + (i % 2) * 1354, 10 + (i // 2) * 778))
    sheet.save(os.path.join(d, "arkusz.jpg"), quality=92)
    print("ARKUSZ", os.path.join(d, "arkusz.jpg"))

if __name__ == "__main__":
    main()
