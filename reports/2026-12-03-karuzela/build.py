"""Karuzela 10:00 CRYPTO & GOLD REPORT (uklad od 2.12.2026, tools/reel/README.md). Czwartek = #2EE66B.
Uzycie: python3 build.py  -> slide1-3.jpg (1080x1350)"""
import asyncio, os
from playwright.async_api import async_playwright
OUT = os.path.dirname(os.path.abspath(__file__))
A, B = "#2EE66B", "#ff4fd8"          # kolor dnia (czwartek) + magenta neonu
UP, DN = "#3dffa8", "#ff5470"
DATE, DATEDOT = "3 DEC 2026", "03 · DEC · 2026"
ASOF = "DATA AS OF 09:55 (CET)"
KICK = "BTC −6.7% · QUANTUM WARNING HITS CRYPTO"
# sym, price, 24h, 7d (CoinGecko 09:55 CET; 7d = cena teraz vs poczatek sparkline 7d)
def p7(now, first): return round((now / first - 1) * 100, 2)
COINS = [("BTC", "56,129", -6.70, p7(56129, 60468.22)), ("XRP", "0.9022", -4.94, p7(0.90215, 0.95209)),
         ("XLM", "0.1169", -5.30, p7(0.116943, 0.128557)), ("XDC", "0.02495", -3.52, p7(0.0249497, 0.0265247)),
         ("ALGO", "0.0977", 20.67, p7(0.097722, 0.0795331)), ("HBAR", "0.0500", -2.47, p7(0.050046, 0.053372)),
         ("ONDO", "0.2668", -5.54, p7(0.266813, 0.284672))]
GOLD = ("GOLD", "3,656", -0.20, p7(3656.04, 3567.47))
SRC1 = "Sources: CoinGecko, CoinMarketCap, Twelve Data"

def pc(v, arrow=True):
    c = UP if v >= 0 else DN; a = ("▲ " if v >= 0 else "▼ ") if arrow else ""
    return f'<span style="color:{c};text-shadow:0 0 14px {c}66">{a}{"+" if v >= 0 else "−"}{abs(v):.2f}%</span>'

CSS = f"""*{{box-sizing:border-box;margin:0;padding:0}}
body{{width:1080px;height:1350px;overflow:hidden;font-family:Inter,sans-serif;color:#eef0f8;
background:radial-gradient(circle at 85% 0%,#3a1340 0,#1a0c22 40%,#08060d 100%);position:relative}}
.grid{{position:absolute;inset:0;background-image:linear-gradient(#2ee66b0b 1px,transparent 1px),linear-gradient(90deg,#2ee66b0b 1px,transparent 1px);background-size:54px 54px}}
.glow{{position:absolute;left:-200px;bottom:-260px;width:800px;height:700px;background:radial-gradient(circle,{A}22,transparent 65%)}}
.sky{{position:absolute;right:30px;top:150px;width:420px;height:200px;opacity:.16}}
.wrap{{position:absolute;inset:44px;z-index:1}}
.kick{{font-size:17px;letter-spacing:4px;color:{A};font-weight:600}}
.tr{{position:absolute;right:0;top:0;text-align:right;font-size:14px;letter-spacing:4px;line-height:25px;color:#e7d9ef}}
.nick{{font-size:30px;font-weight:800;letter-spacing:0;color:#fff;text-shadow:0 0 18px {A}aa;margin-bottom:6px}}
.t1{{font-weight:900;line-height:.92;letter-spacing:-2px;color:#fff;text-shadow:0 0 30px {A}55}}
.t2{{background:linear-gradient(90deg,{A},{B});-webkit-background-clip:text;color:transparent;filter:drop-shadow(0 0 22px {A}55)}}
.card{{background:linear-gradient(135deg,#2a143399,#130b1c99);border:1px solid {A}55;
clip-path:polygon(0 0,calc(100% - 24px) 0,100% 24px,100% 100%,24px 100%,0 calc(100% - 24px));padding:22px 26px;position:relative}}
.card.m{{border-color:{B}66}}
.lbl{{font-size:13px;letter-spacing:3px;color:#b9a9c4;margin-top:6px;text-transform:uppercase}}
.foot{{position:absolute;left:0;right:0;bottom:0;border-top:1px solid #ffffff22;padding-top:14px;display:flex;justify-content:space-between;font-size:14px;color:#a596b0}}
.sec{{font-size:24px;letter-spacing:5px;font-weight:800;color:{A};text-shadow:0 0 14px {A}88}}
.tag{{display:inline-block;border:1.5px solid {B};color:#ffc9f2;font-size:15px;letter-spacing:3px;padding:4px 12px}}
"""
SKY = f'<svg class="sky" viewBox="0 0 480 300"><polyline fill="none" stroke="{A}" stroke-width="2" points="0,260 40,260 40,160 90,160 90,215 140,215 140,95 200,95 200,180 250,180 250,40 300,40 300,150 350,150 350,115 400,115 400,200 480,200"/><rect x="246" y="30" width="8" height="8" fill="{B}"/></svg>'

def head(big):
    tr = f'<div class="tr"><div class="nick">@erl.grey83</div>SYSTEM ONLINE<br>NEON MARKET FEED<br>{DATEDOT}{"<br><br><span style=color:"+A+">SWIPE LEFT ▸ MORE</span>" if big else ""}</div>'
    if big:
        t = (f'<div class="t1" style="margin-top:14px;font-size:96px">CRYPTO &amp;</div><div class="t1 t2" style="font-size:96px">GOLD REPORT</div>'
             f'<div style="font-size:34px;letter-spacing:10px;font-weight:300;margin-top:16px">{DATE}</div><div class="lbl" style="color:{A}">{ASOF}</div>')
    else:
        t = f'<div class="t1" style="margin-top:12px;font-size:64px;max-width:760px">CRYPTO &amp; <span class="t2">GOLD REPORT</span></div>'
    return f'<div class="grid"></div><div class="glow"></div>{SKY}<div class="wrap"><div class="kick">{KICK}</div>{tr}{t}'

def foot(src): return f'<div class="foot"><span>{src}</span><span>For information only, not investment advice.</span></div></div>'

def big_card(name, sym, price, ch24, ch7, cls=""):
    return (f'<div class="card {cls}" style="flex:1"><div style="font-size:26px;font-weight:800;letter-spacing:1px">{name} <span style="font-weight:400;color:#b9a9c4">({sym})</span></div>'
            f'<div style="font-size:62px;font-weight:800;margin:10px 0 6px;text-shadow:0 0 20px #ffffff44">{price}</div>'
            f'<div style="font-size:28px;font-weight:700">{pc(ch24)} <span style="font-size:18px;color:#b9a9c4">24h</span> &nbsp; {pc(ch7, False)} <span style="font-size:18px;color:#b9a9c4">7d</span></div></div>')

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
        f'<div style="display:flex;gap:22px;margin-top:40px">{big_card("GOLD", "XAU", "3,656 USD", GOLD[2], GOLD[3])}{big_card("BITCOIN", "BTC", "56,129 USD", COINS[0][2], COINS[0][3], "m")}</div>'
        f'<div class="card" style="margin-top:22px;padding:14px 10px">{rows}<div style="font-size:15px;color:#b9a9c4;padding:8px 18px 0">24h change · CoinGecko</div></div>'
        f'<div style="display:flex;gap:16px;margin-top:22px">{tile("1.95 T", "Total market cap · −5.9% 24h")}{tile("57.8%", "BTC dominance", "m")}'
        f'{tile("8/100", "Fear &amp; greed: extreme")}{tile("29.96", "Dollar ETF UUP · near 52w high", "m")}</div>'
        f'<div class="card" style="margin-top:22px;font-size:22px;line-height:1.5"><span style="color:{A};font-weight:800;letter-spacing:3px">&gt; SNAPSHOT</span><br>'
        f'Bitcoin fell 6.7% in 24 hours to about $56,100 after a US security warning about encryption. '
        f'Gold barely moved (−0.2%) and is up 2.5% over 7 days. Fear &amp; Greed dropped to 8.</div>'
        + foot(SRC1))

STORIES = [
    ("SECURITY", "NSA urges an immediate move to quantum-safe encryption",
     "The US National Security Agency called for a fast shift to post-quantum cryptography after AI labs privately disclosed code-breaking findings. Bitcoin dropped below $56K as traders asked whether its signatures are exposed.",
     "Cointelegraph · CoinDesk"),
    ("TECH", "Big tech backs the switch in a joint statement",
     "Major technology companies issued a joint statement supporting the US government's call to move to post-quantum encryption. Bitcoin developers are already discussing quantum-resistant upgrades.",
     "Al Jazeera · Technology.org · Bitcoin.com"),
    ("MARKET", "Fear index at 8, ETF assets at $79.6B",
     "CMC Fear &amp; Greed fell to 8, near the 2026 low of 5 set in February. US spot Bitcoin ETF assets stand at $79.6B, down from $102.8B a month ago.",
     "CoinMarketCap"),
]
def s2():
    cards = ""
    for i, (tg, h, b, src) in enumerate(STORIES):
        cards += (f'<div class="card {"m" if i == 1 else ""}" style="margin-top:22px;padding:26px 32px"><span class="tag">{tg}</span>'
                  f'<div style="font-size:38px;font-weight:800;margin:14px 0 10px;line-height:1.12">{h}</div>'
                  f'<div style="font-size:24px;line-height:1.42;color:#ddd3e6">{b}</div>'
                  f'<div style="font-size:16px;letter-spacing:2px;color:{A};margin-top:12px">SOURCE: {src.upper()}</div></div>')
    return head(False) + f'<div class="sec" style="margin-top:26px">&gt; TOP STORIES OF THE DAY</div>{cards}' + foot("Sources: Cointelegraph, CoinDesk, Al Jazeera, Technology.org, Bitcoin.com, CoinMarketCap")

def s3():
    rows = f'<div style="display:flex;font-size:15px;letter-spacing:3px;color:#b9a9c4;padding:0 26px 8px"><span style="width:150px">ASSET</span><span style="flex:1">PRICE</span><span style="width:200px;text-align:right">24H</span><span style="width:200px;text-align:right">7 DAYS</span></div>'
    allr = [COINS[0], GOLD] + COINS[1:]
    for s, p, c24, c7 in allr:
        rows += (f'<div style="display:flex;align-items:center;font-size:32px;padding:15px 26px;border-top:1px solid #ffffff12">'
                 f'<b style="width:150px">{s}</b><span style="flex:1">{p} USD</span><span style="width:200px;text-align:right;font-weight:700">{pc(c24)}</span>'
                 f'<span style="width:200px;text-align:right;font-weight:700">{pc(c7)}</span></div>')
    return (head(False) + f'<div class="sec" style="margin-top:26px">&gt; SCOREBOARD 24H · 7D</div>'
        f'<div class="card" style="margin-top:16px;padding:18px 0">{rows}</div>'
        f'<div style="display:flex;gap:16px;margin-top:20px">{tile("63/100", "Altcoin season index")}{tile("$286.8B", "Open interest", "m")}{tile("$73.0M", "BTC liquidations 24h")}</div>'
        f'<div class="card m" style="margin-top:20px;font-size:25px;line-height:1.45"><b style="color:{A}">TAKEAWAY:</b> six of eight assets are red over 7 days. '
        f'ALGO is the outlier at +{COINS[4][3]:.1f}%, and gold (+2.5%) is the calmest line on the board.</div>'
        + foot("Sources: CoinGecko, CoinMarketCap, Twelve Data"))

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
asyncio.run(main())
