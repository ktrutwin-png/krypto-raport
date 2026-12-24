"""Plansze porownawcze do filmu 18:00 24.12.2026 (The Economist: 24 viral vs 10 w raporcie).
python3 build.py -> g1..g7.png (1080x1920, PRZEZROCZYSTE tlo - nakladac na sceny; strefa 300-1480 px, gora i dol wolne
na naglowek/Enso i napisy karaoke) + podglad_*.jpg na tlach z banku. Kolor dnia: czwartek zielony."""
import asyncio, os, sys
from playwright.async_api import async_playwright
from PIL import Image
OUT = os.path.dirname(os.path.abspath(__file__)); REPO = os.path.join(OUT, "..", "..", "..")
sys.path.append(os.path.join(REPO, "tools", "raport"))
from paleta_dnia import paleta
import tlo_dnia
P = paleta(3); A, B, MU = P["A"], P["B"], P["muted"]; RED = "#ff5470"; GOLD = "#ffcf5c"
CSS = f"""*{{box-sizing:border-box;margin:0;padding:0}}
body{{width:1080px;height:1920px;font-family:Inter,sans-serif;color:#f2f5fa;background:transparent;position:relative;overflow:hidden}}
.z{{position:absolute;left:56px;right:56px;top:300px;height:1180px;display:flex;flex-direction:column;justify-content:center;gap:26px}}
.k{{font-size:26px;letter-spacing:7px;font-weight:700;color:{A};text-shadow:0 0 16px {A}aa}}
.h{{font-size:76px;font-weight:900;line-height:.98;letter-spacing:-2px;text-shadow:0 4px 30px #000c,0 0 34px {A}44}}
.g{{background:linear-gradient(90deg,{A},{B});-webkit-background-clip:text;color:transparent;filter:drop-shadow(0 0 20px {A}66)}}
.c{{background:linear-gradient(135deg,#07120ce6,#030805ee);border:1.5px solid {A}77;box-shadow:0 0 40px {A}22,inset 0 0 60px {A}0d;
clip-path:polygon(0 0,calc(100% - 30px) 0,100% 30px,100% 100%,30px 100%,0 calc(100% - 30px));padding:30px 34px}}
.c.r{{border-color:{RED}88;box-shadow:0 0 40px {RED}22,inset 0 0 60px {RED}0d}}
.c.y{{border-color:{GOLD}88;box-shadow:0 0 40px {GOLD}22}}
.s{{font-size:22px;letter-spacing:3px;color:{MU};text-transform:uppercase}}
.row{{display:flex;align-items:center;gap:18px;font-size:35px;font-weight:700;padding:11px 0;border-bottom:1px solid #ffffff14}}
.row:last-child{{border:0}}
.n{{width:58px;height:58px;flex:none;border:2px solid {A};color:{A};font-weight:900;font-size:28px;display:flex;align-items:center;justify-content:center;text-shadow:0 0 12px {A}}}
.x{{color:{RED};font-weight:900;font-size:40px;width:44px;text-shadow:0 0 14px {RED}}}
.ok{{color:{A};font-weight:900;font-size:40px;width:44px;text-shadow:0 0 14px {A}}}
.src{{font-size:20px;color:{MU};letter-spacing:1px}}
.big{{font-size:300px;font-weight:900;line-height:.86;letter-spacing:-10px}}
"""
def z(x): return f'<div class="z">{x}</div>'
VIRAL = ["Global stock market crash", "Largest AI cyberattack", "Banking crisis, bank runs", "China invades Taiwan", "Middle East escalation",
         "Global oil supply crisis", "AI bubble bursts", "Massive blackouts", "Financial system reset", "Le Pen wins in France",
         "Revolution in France", "Russia–NATO escalation", "Bond market collapse", "Money printing again", "Communication outages",
         "New vaccination measures", "Food shortages", "Record heatwaves", "Mass surveillance", "US political crisis",
         "EU political crisis", "Conflicts in many regions", "Digital currencies push", "New world order"]
HOT = {0, 2, 8, 23}
TEN = ["The post-Trump era", "Aftershocks from Iran", "Hottest year ever, again", "The AI backlash grows", "Europe's populist right",
       "Bond-market pressure", "Taiwan's moment of peril", "The Ozempic effect", "Cheaper space launch", "Rebooting Hollywood"]
def g1():
    return z(f'<div class="k">&gt; 2027 PREDICTIONS</div><div style="display:flex;gap:26px">'
             f'<div class="c r" style="flex:1;text-align:center"><div class="big" style="color:{RED};text-shadow:0 0 50px {RED}88">24</div><div class="h" style="font-size:54px">WENT VIRAL</div><div class="s" style="margin-top:10px">one reading of the cover</div></div>'
             f'<div class="c" style="flex:1;text-align:center"><div class="big g">10</div><div class="h" style="font-size:54px">PUBLISHED</div><div class="s" style="margin-top:10px">the magazine’s themes</div></div></div>'
             f'<div class="h" style="font-size:62px;text-align:center">WHAT DID THE ECONOMIST <span class="g">ACTUALLY</span> WRITE?</div>')
def g2():
    it = "".join(f'<div style="font-size:27px;font-weight:{800 if i in HOT else 500};padding:7px 0;color:{"#fff" if i in HOT else "#b9c4cf"};'
                 f'{"text-shadow:0 0 16px "+RED+";" if i in HOT else ""}"><span style="color:{RED};display:inline-block;width:46px;font-weight:800">{i+1}.</span>{t}</div>' for i, t in enumerate(VIRAL))
    return z(f'<div class="k" style="color:{RED};text-shadow:0 0 16px {RED}aa">&gt; THE VIRAL LIST · 24 POINTS</div><div class="h" style="font-size:60px">READ LIKE A <span style="color:{RED}">PROPHECY</span></div>'
             f'<div class="c r" style="column-count:2;column-gap:30px;padding:26px 30px">{it}</div><div class="src">A social-media reading of the cover, posted 17 Nov 2026. Not the magazine’s text.</div>')
def g3():
    it = "".join(f'<div class="row"><div class="n">{i+1}</div>{t}</div>' for i, t in enumerate(TEN))
    return z(f'<div class="k">&gt; THE WORLD AHEAD 2027 · THE REPORT</div><div class="h" style="font-size:64px">THE <span class="g">10 THEMES</span> IT NAMES</div>'
             f'<div class="c" style="padding:18px 34px">{it}</div><div class="src">Source: The Economist Group press release, 17 Nov 2026.</div>')
def g4():
    it = "".join(f'<div class="row" style="font-size:42px"><span class="x">✕</span><span style="text-decoration:line-through;text-decoration-color:{RED};text-decoration-thickness:4px">{t}</span></div>'
                 for t in ["Financial system reset", "Banking crisis and bank runs", "Digital currencies push", "New vaccination measures", "A new world order"])
    return z(f'<div class="k" style="color:{RED};text-shadow:0 0 16px {RED}aa">&gt; CHECKED AGAINST THE SOURCE</div><div class="h">NOT AMONG<br>THE <span style="color:{RED};text-shadow:0 0 30px {RED}88">TEN</span></div>'
             f'<div class="c r">{it}</div><div class="src">Compared with the ten themes in the press release, 17 Nov 2026.</div>')
def pair(v, r):
    return (f'<div style="display:flex;gap:18px;align-items:stretch"><div class="c r" style="flex:1;padding:24px 26px"><div class="s" style="color:{RED}">viral list</div><div style="font-size:38px;font-weight:800;margin-top:8px;line-height:1.1">{v}</div></div>'
            f'<div style="align-self:center;font-size:54px;color:{A};text-shadow:0 0 16px {A}">▸</div>'
            f'<div class="c" style="flex:1.25;padding:24px 26px"><div class="s" style="color:{A}">the report</div><div style="font-size:34px;font-weight:700;margin-top:8px;line-height:1.14">{r}</div></div></div>')
def g5():
    return z(f'<div class="k" style="color:{GOLD};text-shadow:0 0 16px {GOLD}aa">&gt; SAME TOPIC, STRONGER WORDS</div><div class="h">WHAT GOT <span style="color:{GOLD};text-shadow:0 0 30px {GOLD}88">STRETCHED</span></div>'
             + pair("“Global stock market crash”", "Crash risk rises as AI firms take on more debt")
             + pair("“China invades Taiwan”", "A reported 2027 readiness deadline for China’s forces")
             + pair("“Bond market collapse”", "Bond-market pressure: rich countries overspend, yields rise")
             + '<div class="src">A risk is not a forecast. Source: The Economist Group press release, 17 Nov 2026.</div>')
def chip(t, s): return f'<div class="c y" style="flex:1;text-align:center;padding:26px 10px"><div style="font-size:44px;font-weight:900;color:{GOLD};text-shadow:0 0 18px {GOLD}88">{t}</div><div class="s" style="margin-top:8px;font-size:19px">{s}</div></div>'
def g6():  # dol planszy wolny (ok. 900-1480) na PRAWDZIWY wykres zlota z dzisiejsza cena
    return (f'<div class="z" style="justify-content:flex-start">'
            f'<div class="k" style="color:{GOLD};text-shadow:0 0 16px {GOLD}aa">&gt; FOR GOLD TRADERS</div><div class="h">THREE THEMES<br>THAT <span style="color:{GOLD};text-shadow:0 0 30px {GOLD}88">MOVE GOLD</span></div>'
            f'<div style="display:flex;gap:16px">{chip("BONDS", "yields")}{chip("IRAN", "oil · energy")}{chip("TAIWAN", "risk headlines")}</div>'
            f'<div class="c" style="font-size:33px;font-weight:700;line-height:1.35">Yields up <span style="color:{RED}">▼</span> often press gold<br>Risk headlines <span style="color:{A}">▲</span> often lift it</div></div>')
def g7():
    return z(f'<div class="k">&gt; THE LESSON</div><div class="h" style="font-size:92px">A COVER IS<br>A <span style="color:{RED};text-shadow:0 0 30px {RED}88">PICTURE.</span></div><div class="h" style="font-size:92px">THE REPORT<br>IS THE <span class="g">TEXT.</span></div>'
             f'<div class="c" style="margin-top:14px"><div class="s" style="color:{A}">your step</div><div style="font-size:42px;font-weight:800;margin-top:10px;line-height:1.15">Before you share a prediction,<br>open the source and count.</div></div>')
G = [g1, g2, g3, g4, g5, g6, g7]
TLA = ["question_buttons_holo_01.jpg", "crystal_ball_mood_not_future_hall_01.jpg", "claim_check_magnifier_holo_01.jpg", "empty_office_night_rain_01.jpg",
       "verdict_scale_bull_bear_holo_01.jpg", "gold_vault_corridor_01.jpg", "notebook_rules_lamp_01.jpg"]
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(); pg = await b.new_page(viewport={"width": 1080, "height": 1920})
        for i, f in enumerate(G, 1):
            await pg.set_content(f"<html><head><style>{CSS}</style></head><body>{f()}</body></html>"); await pg.wait_for_timeout(250)
            await pg.screenshot(path=os.path.join(OUT, f"g{i}.png"), omit_background=True)
        await b.close()
    sheet = Image.new("RGB", (7 * 360, 640), "black")
    for i, t in enumerate(TLA, 1):
        bg = Image.open(os.path.join(tlo_dnia.BANK, t)).convert("RGB").resize((1080, 1920))
        bg = tlo_dnia.koloruj(bg, P).point(lambda v: int(v * .62)).convert("RGBA")
        bg.alpha_composite(Image.open(os.path.join(OUT, f"g{i}.png")))
        bg.convert("RGB").save(os.path.join(OUT, f"podglad_{i}.jpg"), quality=88)
        sheet.paste(bg.convert("RGB").resize((360, 640)), ((i - 1) * 360, 0))
    sheet.save(os.path.join(OUT, "podglad_wszystkie.jpg"), quality=90)
asyncio.run(main())
