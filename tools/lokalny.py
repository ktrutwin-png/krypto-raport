r"""LOKALNY GENERATOR OBRAZOW - bez internetu, bez limitow, za darmo (szef 19.12.2026 19:16: "pomnoz sobie nieograniczone mozliwosci").
SDXL-Turbo (OpenVINO int8) liczony na CPU naszego serwera. Ostatnie ogniwo lancucha w wizualizatorze:
FLUX.2 (Cloudflare, najlepszy, logo) -> FLUX Krea (HF) -> LOKALNY (zawsze dziala).
Chroni boty: niski priorytet procesu i max 3 watki CPU.
Uzycie: python lokalny.py "<opis EN>" wynik.jpg [pion|poziom] [kroki]"""
import os, sys, time
os.environ.setdefault("OMP_NUM_THREADS", "3")
try:
    import psutil; psutil.Process().nice(psutil.BELOW_NORMAL_PRIORITY_CLASS)
except Exception:
    pass
from PIL import Image, ImageFilter, ImageEnhance
MODEL = r"C:\Hexa\generatory\modele\sdxl-turbo-ov-int8"
_pipe = None
def pipe():
    global _pipe
    if _pipe is None:
        from optimum.intel import OVStableDiffusionXLPipeline
        _pipe = OVStableDiffusionXLPipeline.from_pretrained(MODEL, ov_config={"INFERENCE_NUM_THREADS": 3, "CACHE_DIR": ""})
    return _pipe
def generuj(prompt, out, uklad="pion", kroki=4, seed=None):
    w, h = (576, 1024) if uklad == "pion" else (1024, 576)
    import numpy as np
    gen = None
    if seed is not None:
        import torch; gen = torch.Generator().manual_seed(int(seed))
    t = time.time()
    im = pipe()(prompt=prompt, width=w, height=h, num_inference_steps=int(kroki), guidance_scale=0.0, generator=gen).images[0]
    # powiekszenie x1.5 + wyostrzenie, zeby dorownac rozdzielczoscia FLUX
    im = im.resize((int(w * 1.5), int(h * 1.5)), Image.LANCZOS).filter(ImageFilter.UnsharpMask(1.6, 70, 2))
    im = ImageEnhance.Contrast(im).enhance(1.05)
    im.save(out, quality=95)
    print(f"LOKALNY OK {out} {round(time.time() - t, 1)} s")
    return out
if __name__ == "__main__":
    generuj(sys.argv[1], sys.argv[2], sys.argv[3] if len(sys.argv) > 3 else "pion", sys.argv[4] if len(sys.argv) > 4 else 4)
