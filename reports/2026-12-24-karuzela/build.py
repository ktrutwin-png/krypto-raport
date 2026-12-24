"""Karuzela 10:00 CRYPTO & GOLD REPORT (uklad od 2.12.2026, tools/reel/README.md). Czwartek = paleta_dnia(3), filar BTC vs GOLD.
Slajd 1: fotorealistyczna scena z banku (btc_vs_gold_arena_holo_01) pod kartami; slajdy 2-3: ta sama scena rozmyta.
Uzycie: python3 build.py  -> slide1-3.jpg (1080x1350)"""
import asyncio, os, sys, base64, io
from playwright.async_api import async_playwright
from PIL import Image, ImageFilter, ImageEnhance
OUT = os.path.dirname(os.path.abspath(__file__))
sys.path.append(os.path.join(OUT, "..", "..", "tools", "raport"))
from paleta_dnia import paleta
P = paleta(3)
A, B, MU = P["A"], P["B"], P["muted"]
UP, DN = "#3dffa8", "#ff5470"
DATE, DATEDOT = "24 DEC 2026", "24 · DEC · 2026"
ASOF = "DATA AS OF 09:45 (CET)"
KICK = "BTC vs GOLD · 2026: BTC −46% · GOLD −15%"
def p7(now, first): return round((now / first - 1) * 100, 2)
COINS = [("BTC", "48,031", 1.76, 6.24), ("ETH", "1,566.2", 3.10, 11.16),
         ("XRP", "0.7910", 2.47, 4.53), ("XLM", "0.1164", 2.70, -0.71),
         ("XDC", "0.02464", -3.08, 0.40), ("ONDO", "0.1667", 6.84, -20.01),
         ("ALGO", "0.1098", 1.40, 13.09), ("SOL", "60.21", 1.97, 6.87),
         ("HBAR", "0.0468", 2.60, 3.09)]
GOLD = ("GOLD", "3,655", 1.22, p7(3654.65, 3713.48))
GOLD_YTD = p7(3654.65, 4315.09)
GY = f"{GOLD_YTD:.1f}%".replace("-", "−")
G7 = f"{GOLD[3]:+.1f}%".replace("-", "−")
SRC1 = "Sources: CoinMarketCap, CoinGecko, Twelve Data"
BG = os.path.join(OUT, "..", "..", "tools", "kino", "bank", "btc_vs_gold_arena_holo_01.jpg")
def bg_uri(blur):
    im = Image.open(BG).convert("RGB")
    w, h = im.size; nh = int(w * 1350 / 1080); top = (h - nh) // 2 + 120
    im = im.crop((0, top, w, top + nh)).resize((1080, 1350), Image.LANCZOS)
    if blur:
        im = ImageEnhance.Brightness(im.filter(ImageFilter.GaussianBlur(22))).enhance(0.55)
    b = io.BytesIO(); im.save(b, "JPEG", quality=92)
    return "data:image/jpeg;base64," + base64.b64encode(b.getvalue()).decode()
def pc(v, arrow=True):
    c = UP if v >= 0 else DN; a = ("▲ " if v >= 0 else "▼ ") if arrow else ""
    return f'<span style="color:{c};text-shadow:0 0 14px {c}66">{a}{"+" if v >= 0 else "−"}{abs(v):.2f}%</span>'

CSS = f"""*{{box-sizing:border-box;margin:0;padding:0}}
body{{width:1080px;height:1350px;overflow:hidden;font-family:Inter,sans-serif;color:#eef0f8;
background:radial-gradient(circle at 85% 0%,{P["bg1"]} 0,{P["bg2"]} 40%,{P["bg3"]} 100%);position:relative}}
.grid{{position:absolute;inset:0;background-image:linear-gradient({A}0b 1px,transparent 1px),linear-gradient(90deg,{A}0b 1px,transparent 1px);background-size:54px 54px}}
.glow{{position:absolute;left:-200px;bottom:-260px;width:800px;height:700px;background:radial-gradient(circle,{A}22,transparent 65%)}}
.sky{{position:absolute;right:30px;top:150px;width:420px;height:200px;opacity:.16}}
.wrap{{position:absolute;inset:44px;z-index:1}}
.kick{{font-size:17px;letter-spacing:4px;color:{A};font-weight:600}}
.tr{{position:absolute;right:0;top:0;text-align:right;font-size:14px;letter-spacing:4px;line-height:25px;color:#dbe9f5}}
.nick{{font-size:30px;font-weight:800;letter-spacing:0;color:#fff;text-shadow:0 0 18px {A}aa;margin-bottom:6px}}
.t1{{font-weight:900;line-height:.92;letter-spacing:-2px;color:#fff;text-shadow:0 0 30px {A}55}}
.t2{{background:linear-gradient(90deg,{A},{B});-webkit-background-clip:text;color:transparent;filter:drop-shadow(0 0 22px {A}55)}}
.card{{background:linear-gradient(135deg,{P["card"]}99,{P["card2"]}99);border:1px solid {A}55;
clip-path:polygon(0 0,calc(100% - 24px) 0,100% 24px,100% 100%,24px 100%,0 calc(100% - 24px));padding:22px 26px;position:relative}}
.card.m{{border-color:{B}66}}
.lbl{{font-size:13px;letter-spacing:3px;color:{MU};margin-top:6px;text-transform:uppercase}}
.foot{{position:absolute;left:0;right:0;bottom:0;border-top:1px solid #ffffff22;padding-top:14px;display:flex;justify-content:space-between;font-size:14px;color:{MU}}}
.sec{{font-size:24px;letter-spacing:5px;font-weight:800;color:{A};text-shadow:0 0 14px {A}88}}
.tag{{display:inline-block;border:1.5px solid {B};color:#d4f6ff;font-size:15px;letter-spacing:3px;padding:4px 12px}}
.bgimg{{position:absolute;inset:0;background-size:cover;background-position:center}}
.shade{{position:absolute;inset:0}}
"""
SKY = f'<svg class="sky" viewBox="0 0 480 300"><polyline fill="none" stroke="{A}" stroke-width="2" points="0,260 40,260 40,160 90,160 90,215 140,215 140,95 200,95 200,180 250,180 250,40 300,40 300,150 350,150 350,115 400,115 400,200 480,200"/><rect x="246" y="30" width="8" height="8" fill="{B}"/></svg>'

def head(big, blur=False):
    tr = (f'<div class="tr"><div class="nick">@erl.grey83</div><div style="margin-right:125px">SYSTEM ONLINE<br>NEON MARKET FEED<br>{DATEDOT}<br><br><span style=color:{A}>SWIPE LEFT ▸ MORE</span></div></div>' if big
          else f'<div class="tr"><div class="nick">@erl.grey83</div>SYSTEM ONLINE</div>')
    if big:
        t = (f'<div class="t1" style="margin-top:14px;font-size:96px">CRYPTO &amp;</div><div class="t1 t2" style="font-size:96px">GOLD REPORT</div>'
             f'<div style="font-size:34px;letter-spacing:10px;font-weight:300;margin-top:16px">{DATE}</div><div class="lbl" style="color:{A}">{ASOF}</div>')
    else:
        t = f'<div class="t1" style="margin-top:12px;font-size:64px;max-width:760px">CRYPTO &amp; <span class="t2">GOLD REPORT</span></div>'
    shade = (f'linear-gradient(180deg,{P["bg3"]}f2 0%,{P["bg3"]}b0 26%,{P["bg2"]}55 48%,{P["bg3"]}cc 80%,{P["bg3"]}f5 100%)' if not blur else f'linear-gradient(180deg,{P["bg3"]}cc,{P["bg2"]}99 50%,{P["bg3"]}dd)')
    return f'<div class="bgimg" style="background-image:url({bg_uri(blur)})"></div><div class="shade" style="background:{shade}"></div><div class="grid"></div><div class="glow"></div>{SKY}<div class="wrap"><div class="kick">{KICK}</div>{tr}{t}'

def foot(src): return f'<div class="foot"><span>{src}</span><span>For information only, not investment advice.</span></div></div>'

def big_card(name, sym, price, ch24, ch7, cls=""):
    return (f'<div class="card {cls}" style="flex:1"><div style="font-size:26px;font-weight:800;letter-spacing:1px">{name} <span style="font-weight:400;color:{MU}">({sym})</span></div>'
            f'<div style="font-size:62px;font-weight:800;margin:10px 0 6px;text-shadow:0 0 20px #ffffff44">{price}</div>'
            f'<div style="font-size:28px;font-weight:700">{pc(ch24)} <span style="font-size:18px;color:{MU}">24h</span> &nbsp; {pc(ch7, False)} <span style="font-size:18px;color:{MU}">7d</span></div></div>')

def tile(v, l, cls=""):
    return f'<div class="card {cls}" style="flex:1;text-align:center;padding:20px 10px"><div style="font-size:40px;font-weight:900;text-shadow:0 0 16px #fff6">{v}</div><div class="lbl">{l}</div></div>'

def s1():
    rows = ""
    alts = [c for c in COINS if c[0] != "BTC"]
    for i in range(0, len(alts), 2):
        cells = ""
        for s, p, c24, c7 in alts[i:i+2]:
            cells += f'<div style="flex:1;display:flex;justify-content:space-between;padding:0 18px"><b style="width:80px">{s}</b><span style="flex:1;text-align:right;padding-right:22px">{p} USD</span><span style="width:120px;text-align:right">{pc(c24, False)}</span></div>'
        rows += f'<div style="display:flex;font-size:25px;padding:9px 0;border-bottom:1px solid #ffffff12">{cells}</div>'
    return (head(True) +
        f'<div style="display:flex;gap:22px;margin-top:40px">{big_card("GOLD", "XAU", "3,655 USD", GOLD[2], GOLD[3])}{big_card("BITCOIN", "BTC", "48,031 USD", COINS[0][2], COINS[0][3], "m")}</div>'
        f'<div class="card" style="margin-top:22px;padding:14px 10px">{rows}<div style="font-size:15px;color:{MU};padding:8px 18px 0">24h change · CoinMarketCap</div></div>'
        f'<div style="display:flex;gap:16px;margin-top:22px">{tile("1.76 T", "Total market cap · +1.9% 24h")}{tile("46/100", "Altcoin season · 65 wk ago", "m")}'
        f'{tile("10/100", "Fear &amp; greed · 5 wk ago")}{tile("54.9%", "BTC dominance · 54.3% wk ago", "m")}</div>'
        f'<div class="card" style="margin-top:22px;font-size:22px;line-height:1.5"><span style="color:{A};font-weight:800;letter-spacing:3px">&gt; BTC vs GOLD</span><br>'
        f'2026 so far: BTC −45.9%, gold {GY}. Last 7 days the order flipped: BTC +6.2%, gold {G7}.</div>'
        + foot(SRC1))

STORIES = [
    ("BTC vs GOLD · 2026", "Both red for the year",
     f"BTC −45.9% year to date (CMC), gold {GY} from $4,315 on 31 Dec 2025 (Twelve Data). Crypto media count both among 2026's worst major assets.",
     "CoinMarketCap · Twelve Data · Crypto Briefing"),
    ("THIS WEEK", "BTC +6.2% · gold −1.6% in 7 days",
     "BTC $48,031 (+1.8% 24h), gold $3,655 (+1.2% today, 6.7% above its 52-week low). Same week: ETH +11.2%, ALGO +13.1%, ONDO −20.0%.",
     "CoinMarketCap · CoinGecko · Twelve Data"),
    ("HOLIDAY MARKET", "Spot volume $52.5B, −23% in 24h",
     "Christmas Eve thin trading: open interest $286.1B (−3.7%), BTC liquidations $52M in 24h (−83%). Fear &amp; Greed 10/100, up from 5 a week ago. US spot BTC ETF assets $66.5B.",
     "CoinMarketCap"),
]
def s2():
    cards = ""
    for i, (tg, h, b, src) in enumerate(STORIES):
        cards += (f'<div class="card {"m" if i == 1 else ""}" style="margin-top:22px;padding:26px 32px"><span class="tag">{tg}</span>'
                  f'<div style="font-size:38px;font-weight:800;margin:14px 0 10px;line-height:1.12">{h}</div>'
                  f'<div style="font-size:24px;line-height:1.42;color:#d8e4ef">{b}</div>'
                  f'<div style="font-size:16px;letter-spacing:2px;color:{A};margin-top:12px">SOURCE: {src.upper()}</div></div>')
    return head(False, True) + f'<div class="sec" style="margin-top:26px">&gt; TOP STORIES OF THE DAY</div>{cards}' + foot(SRC1)

def s3():
    rows = f'<div style="display:flex;font-size:15px;letter-spacing:3px;color:{MU};padding:0 26px 8px"><span style="width:150px">ASSET</span><span style="flex:1">PRICE</span><span style="width:200px;text-align:right">24H</span><span style="width:200px;text-align:right">7 DAYS</span></div>'
    allr = [COINS[0], GOLD] + COINS[1:]
    for s, p, c24, c7 in allr:
        rows += (f'<div style="display:flex;align-items:center;font-size:28px;padding:9px 26px;border-top:1px solid #ffffff12">'
                 f'<b style="width:150px">{s}</b><span style="flex:1">{p} USD</span><span style="width:200px;text-align:right;font-weight:700">{pc(c24)}</span>'
                 f'<span style="width:200px;text-align:right;font-weight:700">{pc(c7)}</span></div>')
    return (head(False, True) + f'<div class="sec" style="margin-top:26px">&gt; SCOREBOARD · BTC vs GOLD</div>'
        f'<div class="card" style="margin-top:16px;padding:18px 0">{rows}</div>'
        f'<div style="display:flex;gap:16px;margin-top:20px">{tile("−45.9%", "BTC · 2026")}{tile(GY, "Gold · 2026", "m")}{tile("+6.2% / −1.6%", "BTC / gold · 7d")}</div>'
        f'<div class="card m" style="margin-top:20px;font-size:25px;line-height:1.45"><b style="color:{A}">TAKEAWAY:</b> One week does not undo a year: BTC is still −45.9% in 2026, gold {GY}. '
        f'Fear &amp; Greed 10/100. 🐂 turn or 🐻 holiday bounce?</div>'
        + foot(SRC1))

async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(); pg = await b.new_page(viewport={"width": 1080, "height": 1350})
        for i, f in enumerate((s1, s2, s3), 1):
            await pg.set_content(f"<html><head><style>{CSS}</style></head><body>{f()}</body></html>")
            await pg.wait_for_timeout(300)
            await pg.screenshot(path=os.path.join(OUT, f"slide{i}.png"))
        await b.close()
    from PIL import Image
    for i in (1, 2, 3):
        Image.open(os.path.join(OUT, f"slide{i}.png")).convert("RGB").save(os.path.join(OUT, f"slide{i}.jpg"), quality=93)
        os.remove(os.path.join(OUT, f"slide{i}.png"))
        import subprocess; subprocess.run([sys.executable, os.path.join(OUT, "..", "..", "tools", "znak", "enso_znak.py"), os.path.join(OUT, f"slide{i}.jpg")], check=True)
asyncio.run(main())
