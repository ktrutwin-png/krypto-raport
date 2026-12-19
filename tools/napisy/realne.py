"""NAPISY, KTORE PASUJA DO ZDJECIA (szef 19.12.2026 18:42: "zrob cos z napisami, zeby pasowaly do calego obrazu").

Zasada: napis ma wygladac, jakby byl czescia sceny, a nie naklejka na niej.
  - kolory napisow i kart biore ze zdjecia (probka swiatla sceny), nie z palety na sztywno;
  - metal: zloty napis wypelniony fakturą prawdziwego zlota ze zdjecia + faza (bevel) + cien zgodny ze swiatlem;
  - glebia: duze slowo ZA przedmiotem z pierwszego planu (maska rembg u2net) - przedmiot je zaslania;
  - szklo: karta = rozmyte tlo spod spodu, zabarwione swiatlem sceny, cienka jasna krawedz od strony swiatla;
  - light wrap: swiatlo tla lekko "zawija" sie na krawedzie liter, wiec nie maja ostrych, wycietych brzegow;
  - na koniec wspolne ziarno filmowe na calosci, zeby napis i zdjecie mialy te sama fakture.
Uzycie w build.py:  from realne import *   (patrz demo() na dole)
Wymaga: pillow, numpy, opencv-python, rembg (pip install rembg onnxruntime; model u2net pobiera sie sam)."""
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance

def maska_pierwszego_planu(img):
    from rembg import remove, new_session
    return remove(img.convert("RGB"), session=new_session("u2net"), only_mask=True).convert("L")

def kolor_sceny(img, box, jasny=True):
    """Sredni kolor najjasniejszych (albo najciemniejszych) 15% pikseli w obszarze - tak 'swieci' scena."""
    a = np.asarray(img.convert("RGB").crop(box)).reshape(-1, 3).astype(np.float32)
    l = a.mean(1); k = np.argsort(l)
    sel = a[k[-max(1, len(k) // 7):]] if jasny else a[k[:max(1, len(k) // 7)]]
    return tuple(int(v) for v in sel.mean(0))

def _maska_tekstu(size, xy, text, font):
    m = Image.new("L", size, 0); ImageDraw.Draw(m).text(xy, text, font=font, fill=255); return m

def tekstura(img, box, size):
    """Faktura materialu (np. zlota) wycieta ze zdjecia i rozciagnieta na caly kadr."""
    t = img.convert("RGB").crop(box).resize(size, Image.LANCZOS)
    t = ImageEnhance.Contrast(t).enhance(1.25)
    return ImageEnhance.Brightness(t).enhance(1.15)

def metal(img, xy, text, font, faktura, swiatlo=(-1, -1), cien=0.55, glow=None, kolor=None):
    """Napis z prawdziwego materialu: faktura + faza + cien od swiatla + delikatny light wrap."""
    W, H = img.size
    m = _maska_tekstu((W, H), xy, text, font)
    ma = np.asarray(m).astype(np.float32) / 255
    out = img.convert("RGBA")
    # cien rzucany przeciwnie do swiatla
    dx, dy = -swiatlo[0] * 8, -swiatlo[1] * 10
    sh = Image.fromarray((np.roll(np.roll(ma, int(dy), 0), int(dx), 1) * 255 * cien).astype(np.uint8)).filter(ImageFilter.GaussianBlur(9))
    black = Image.new("RGBA", (W, H), (0, 0, 0, 255)); black.putalpha(sh); out.alpha_composite(black)
    if glow:
        g = Image.new("RGBA", (W, H), glow + (0,)); g.putalpha(m.filter(ImageFilter.GaussianBlur(22)).point(lambda v: int(v * 0.55)))
        out.alpha_composite(g)
    # faza: jasna krawedz od strony swiatla, ciemna z drugiej
    e = cv2.GaussianBlur(ma, (0, 0), 2.2)
    gx = cv2.Sobel(e, cv2.CV_32F, 1, 0, ksize=3); gy = cv2.Sobel(e, cv2.CV_32F, 0, 1, ksize=3)
    shade = np.clip(-(gx * swiatlo[0] + gy * swiatlo[1]) * 2.2, -1, 1)
    # zloto: rowny gradient metalu w obrebie liter + drobny detal z prawdziwej faktury (bez dzikich pasow)
    ys = np.where(ma.max(1) > 0.5)[0]; y0, y1 = (ys.min(), ys.max()) if len(ys) else (0, H)
    t = np.clip((np.arange(H) - y0) / max(1, y1 - y0), 0, 1)
    if kolor:   # metal w kolorze dnia (10:00): ten sam blask i faza, inny odcien
        c = np.array(kolor, np.float32)
        stops = np.stack([np.minimum(255, c * 0.35 + 190), np.minimum(255, c * 1.05 + 25), c * 0.55,
                          np.minimum(255, c * 0.95 + 15), np.minimum(255, c * 0.5 + 140)]).astype(np.float32)
    else:       # naturalne zloto
        stops = np.array([[255, 236, 170], [242, 190, 80], [176, 110, 28], [232, 170, 66], [255, 222, 140]], np.float32)
    pos = np.array([0, .35, .62, .82, 1.0])
    grad = np.stack([np.interp(t, pos, stops[:, c]) for c in range(3)], 1)[:, None, :].repeat(W, 1)
    det = np.asarray(faktura.convert("L").resize((W, H)).filter(ImageFilter.GaussianBlur(2))).astype(np.float32)
    det = (det - det.mean()) / (det.std() + 1e-3)
    f = grad * (1 + 0.07 * np.clip(det, -2, 2)[..., None])
    f = f * (1 + 0.5 * shade[..., None])
    # light wrap - kolor tla przy krawedziach
    bg = np.asarray(img.convert("RGB").filter(ImageFilter.GaussianBlur(10))).astype(np.float32)
    edge = np.clip(ma - cv2.erode(ma, np.ones((5, 5), np.uint8)), 0, 1)[..., None]
    f = f * (1 - 0.25 * edge) + bg * 0.25 * edge
    lay = Image.fromarray(np.clip(f, 0, 255).astype(np.uint8)).convert("RGBA"); lay.putalpha(m.filter(ImageFilter.GaussianBlur(0.6)))
    out.alpha_composite(lay)
    return out

def plaski(img, xy, text, font, kolor, glow=None, cien=0.5):
    """Zwykly napis, ale z cieniem, poswiata w kolorze sceny i light wrap."""
    W, H = img.size; out = img.convert("RGBA")
    m = _maska_tekstu((W, H), xy, text, font)
    sh = Image.new("RGBA", (W, H), (0, 0, 0, 255)); sh.putalpha(m.filter(ImageFilter.GaussianBlur(7)).point(lambda v: int(v * cien)))
    out.alpha_composite(sh, (3, 6))
    if glow:
        g = Image.new("RGBA", (W, H), glow + (0,)); g.putalpha(m.filter(ImageFilter.GaussianBlur(16)).point(lambda v: int(v * 0.5))); out.alpha_composite(g)
    t = Image.new("RGBA", (W, H), kolor + (0,)); t.putalpha(m); out.alpha_composite(t)
    return out

def szklo(img, box, r=26, swiatlo_kolor=None, krawedz=(255, 255, 255)):
    """Karta ze szkla: rozmyte tlo spod spodu, zabarwione swiatlem sceny, jasna gorna krawedz."""
    x0, y0, x1, y1 = box; out = img.convert("RGBA")
    swiatlo_kolor = swiatlo_kolor or kolor_sceny(img, box)
    under = out.crop(box).filter(ImageFilter.GaussianBlur(22))
    under = ImageEnhance.Brightness(under).enhance(0.62)
    tint = Image.new("RGBA", under.size, swiatlo_kolor + (38,)); under.alpha_composite(tint)
    mask = Image.new("L", under.size, 0); ImageDraw.Draw(mask).rounded_rectangle((0, 0, x1 - x0 - 1, y1 - y0 - 1), r, fill=255)
    out.paste(under, (x0, y0), mask)
    ov = Image.new("RGBA", out.size, (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
    d.rounded_rectangle(box, r, outline=krawedz + (70,), width=2)
    d.line((x0 + r, y0 + 1, x1 - r, y0 + 1), fill=krawedz + (150,), width=2)
    out.alpha_composite(ov)
    return out

def za_przedmiotem(img, tlo_z_napisem, maska):
    """Wklada pierwszy plan z oryginalu z powrotem na wierzch - napis chowa sie za przedmiotem."""
    out = tlo_z_napisem.convert("RGBA").copy()
    fg = img.convert("RGBA"); fg.putalpha(maska.filter(ImageFilter.GaussianBlur(1.2)))
    out.alpha_composite(fg); return out

def wytlocz(img, maska_logo, box, kolor=None, glebia=0.45):
    """Wytloczone/wybite logo na powierzchni (box = x0,y0,x1,y1), w kolorze dnia albo ciemne na metalu."""
    x0, y0, x1, y1 = box; out = img.convert("RGBA")
    m = maska_logo.convert("L").resize((x1 - x0, y1 - y0), Image.LANCZOS)
    a = np.asarray(m).astype(np.float32) / 255
    reg = np.asarray(out.crop(box).convert("RGB")).astype(np.float32)
    lip = np.roll(a, 2, axis=0)
    reg = reg * (1 - glebia * a[..., None])
    hi = np.array(kolor if kolor else (255, 236, 190), np.float32)
    reg = reg + np.clip(lip - a, 0, 1)[..., None] * hi * 0.55
    if kolor:
        reg = reg * (1 - 0.35 * a[..., None]) + np.array(kolor, np.float32) * 0.35 * a[..., None]
    out.paste(Image.fromarray(np.clip(reg, 0, 255).astype(np.uint8)), (x0, y0))
    return out

def ziarno(img, sila=0.05):
    im = img.convert("RGB"); n = Image.effect_noise(im.size, 10).convert("RGB")
    return Image.blend(im, Image.blend(im, n, 0.5), sila)
