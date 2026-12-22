"""Karuzela 10:00 CRYPTO & GOLD REPORT (uklad od 2.12.2026, tools/reel/README.md). Wtorek = #FF8A1F (paleta_dnia).
Uzycie: python3 build.py  -> slide1-3.jpg (1080x1350)"""
import asyncio, os, sys
from playwright.async_api import async_playwright
OUT = os.path.dirname(os.path.abspath(__file__))
sys.path.append(os.path.join(OUT, "..", "..", "tools", "raport"))
from paleta_dnia import paleta
P = paleta(1)
A, B, MU = P["A"], P["B"], P["muted"]
UP, DN = "#3dffa8", "#ff5470"
DATE, DATEDOT = "22 DEC 2026", "22 · DEC · 2026"
ASOF = "DATA AS OF 09:45 (CET)"
KICK = "CRYPTO 101: WHY ONDO −17% WHEN BTC −0.5%?"
def p7(now, first): return round((now / first - 1) * 100, 2)
COINS = [("BTC", "45,456", -0.46, 2.60), ("ETH", "1,467.9", -2.52, 7.71),
         ("XRP", "0.7462", -2.46, 1.57), ("XLM", "0.1112", -1.36, -5.45),
         ("XDC", "0.02370", -4.10, -0.35), ("ONDO", "0.1529", -17.21, -23.34),
         ("ALGO", "0.0960", -6.67, 1.92), ("SOL", "57.31", -1.79, 4.03),
         ("HBAR", "0.0449", -2.88, -1.15)]
GOLD = ("GOLD", "3,595", -0.68, p7(3595.48, 3705.83))
SRC1 = "Sources: CoinMarketCap, CoinGecko, Twelve Data"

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
"""
SKY = f'<svg class="sky" viewBox="0 0 480 300"><polyline fill="none" stroke="{A}" stroke-width="2" points="0,260 40,260 40,160 90,160 90,215 140,215 140,95 200,95 200,180 250,180 250,40 300,40 300,150 350,150 350,115 400,115 400,200 480,200"/><rect x="246" y="30" width="8" height="8" fill="{B}"/></svg>'

def head(big):
    tr = (f'<div class="tr"><div class="nick">@erl.grey83</div><div style="margin-right:125px">SYSTEM ONLINE<br>NEON MARKET FEED<br>{DATEDOT}<br><br><span style=color:{A}>SWIPE LEFT ▸ MORE</span></div></div>' if big
          else f'<div class="tr"><div class="nick">@erl.grey83</div>SYSTEM ONLINE</div>')
    if big:
        t = (f'<div class="t1" style="margin-top:14px;font-size:96px">CRYPTO &amp;</div><div class="t1 t2" style="font-size:96px">GOLD REPORT</div>'
             f'<div style="font-size:34px;letter-spacing:10px;font-weight:300;margin-top:16px">{DATE}</div><div class="lbl" style="color:{A}">{ASOF}</div>')
    else:
        t = f'<div class="t1" style="margin-top:12px;font-size:64px;max-width:760px">CRYPTO &amp; <span class="t2">GOLD REPORT</span></div>'
    return f'<div class="grid"></div><div class="glow"></div>{SKY}<div class="wrap"><div class="kick">{KICK}</div>{tr}{t}'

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
        f'<div style="display:flex;gap:22px;margin-top:40px">{big_card("GOLD", "XAU", "3,595 USD", GOLD[2], GOLD[3])}{big_card("BITCOIN", "BTC", "45,456 USD", COINS[0][2], COINS[0][3], "m")}</div>'
        f'<div class="card" style="margin-top:22px;padding:14px 10px">{rows}<div style="font-size:15px;color:{MU};padding:8px 18px 0">24h change · CoinMarketCap</div></div>'
        f'<div style="display:flex;gap:16px;margin-top:22px">{tile("1.68 T", "Total market cap · −0.8% 24h")}{tile("52/100", "Altcoin season · 72 wk ago", "m")}'
        f'{tile("7/100", "Fear &amp; greed · extreme fear")}{tile("54.5%", "BTC dominance · 55.1% wk ago", "m")}</div>'
        f'<div class="card" style="margin-top:22px;font-size:22px;line-height:1.5"><span style="color:{A};font-weight:800;letter-spacing:3px">&gt; CRYPTO 101 IN 30S: SMALL COINS SWING HARDER</span><br>'
        f'BTC is worth $915B, ONDO $745M – about 1,200x smaller. Same fear, thinner market: ONDO −17.2% in 24h, BTC −0.5%. Fear &amp; Greed 7/100.</div>'
        + foot(SRC1))

STORIES = [
    ("CRYPTO 101", "Why small coins fall harder",
     "Market cap = price × coins in circulation. BTC $915B vs ONDO $745M. A smaller market needs less selling to move: ONDO −17.2% in 24h (−23.3% on 7 days) while BTC slipped 0.5%.",
     "CoinMarketCap · CoinGecko"),
    ("ROTATION", "Altcoin Season Index 52/100",
     "Down from 72 a week ago (its 2026 high, 15 Dec). BTC dominance 54.5% vs 55.1% a week ago. ALGO −6.7% today, still +1.9% on 7 days; ETH −2.5% today, +7.7% on the week.",
     "CoinMarketCap"),
    ("GOLD &amp; DOLLAR", "Gold $3,595, −3.0% in 7 days",
     "Gold is −0.7% today, 4.9% above its 52-week low. EUR/USD 1.0705. US spot BTC ETF assets: $66.2B vs $66.6B a week ago. Fear &amp; Greed 7/100 (extreme fear).",
     "Twelve Data · CoinMarketCap"),
]
def s2():
    cards = ""
    for i, (tg, h, b, src) in enumerate(STORIES):
        cards += (f'<div class="card {"m" if i == 1 else ""}" style="margin-top:22px;padding:26px 32px"><span class="tag">{tg}</span>'
                  f'<div style="font-size:38px;font-weight:800;margin:14px 0 10px;line-height:1.12">{h}</div>'
                  f'<div style="font-size:24px;line-height:1.42;color:#d8e4ef">{b}</div>'
                  f'<div style="font-size:16px;letter-spacing:2px;color:{A};margin-top:12px">SOURCE: {src.upper()}</div></div>')
    return head(False) + f'<div class="sec" style="margin-top:26px">&gt; TOP STORIES OF THE DAY</div>{cards}' + foot("Sources: CoinMarketCap, CoinGecko, Twelve Data")

def s3():
    rows = f'<div style="display:flex;font-size:15px;letter-spacing:3px;color:{MU};padding:0 26px 8px"><span style="width:150px">ASSET</span><span style="flex:1">PRICE</span><span style="width:200px;text-align:right">24H</span><span style="width:200px;text-align:right">7 DAYS</span></div>'
    allr = [COINS[0], GOLD] + COINS[1:]
    for s, p, c24, c7 in allr:
        rows += (f'<div style="display:flex;align-items:center;font-size:28px;padding:9px 26px;border-top:1px solid #ffffff12">'
                 f'<b style="width:150px">{s}</b><span style="flex:1">{p} USD</span><span style="width:200px;text-align:right;font-weight:700">{pc(c24)}</span>'
                 f'<span style="width:200px;text-align:right;font-weight:700">{pc(c7)}</span></div>')
    return (head(False) + f'<div class="sec" style="margin-top:26px">&gt; SCOREBOARD 24H · 7D</div>'
        f'<div class="card" style="margin-top:16px;padding:18px 0">{rows}</div>'
        f'<div style="display:flex;gap:16px;margin-top:20px">{tile("−17.2%", "ONDO · 24h")}{tile("−0.5%", "BTC · 24h", "m")}{tile("7/100", "Fear &amp; greed")}</div>'
        f'<div class="card m" style="margin-top:20px;font-size:25px;line-height:1.45"><b style="color:{A}">TAKEAWAY:</b> Size matters: a $745M coin moved {COINS[5][2]:+.1f}% while a $915B coin moved {COINS[0][2]:+.1f}%. Smaller market cap = bigger swings, both ways. Gold {GOLD[3]:+.1f}% on 7 days. '
        f'Fear &amp; Greed 7/100.</div>'
        + foot("Sources: CoinMarketCap, CoinGecko, Twelve Data"))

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
