"""Karuzela 10:00 CRYPTO & GOLD REPORT (uklad od 2.12.2026, tools/reel/README.md). Sroda = #FFD21F.
Uzycie: python3 build.py  -> slide1-3.jpg (1080x1350)"""
import asyncio, os
from playwright.async_api import async_playwright
OUT = os.path.dirname(os.path.abspath(__file__))
A, B = "#FFD21F", "#ff4fd8"          # kolor dnia (sroda) + magenta neonu
UP, DN = "#3dffa8", "#ff5470"
DATE, DATEDOT = "2 DEC 2026", "02 · DEC · 2026"
ASOF = "DATA AS OF 09:50 (CET)"
KICK = "BTC ETF ASSETS $78.7B · −23% IN 30 DAYS"
# sym, price, 24h, 7d
COINS = [("BTC", "60,167", -0.96, 2.54), ("ETH", "1,684.64", -0.85, 2.78), ("XRP", "0.9488", -0.32, 3.83),
         ("XLM", "0.1236", -0.66, 0.65), ("XDC", "0.02586", 1.17, 0.77), ("SOL", "73.02", -0.26, 7.78),
         ("BNB", "568.68", 0.98, 5.57), ("DOGE", "0.05969", 1.05, 10.03)]
SRC1 = "Sources: CoinGecko, CoinMarketCap, Twelve Data"

def pc(v, arrow=True):
    c = UP if v >= 0 else DN; a = ("▲ " if v >= 0 else "▼ ") if arrow else ""
    return f'<span style="color:{c};text-shadow:0 0 14px {c}66">{a}{"+" if v >= 0 else "−"}{abs(v):.2f}%</span>'

CSS = f"""*{{box-sizing:border-box;margin:0;padding:0}}
body{{width:1080px;height:1350px;overflow:hidden;font-family:Inter,sans-serif;color:#eef0f8;
background:radial-gradient(circle at 85% 0%,#3a1340 0,#1a0c22 40%,#08060d 100%);position:relative}}
.grid{{position:absolute;inset:0;background-image:linear-gradient(#ffd21f0b 1px,transparent 1px),linear-gradient(90deg,#ffd21f0b 1px,transparent 1px);background-size:54px 54px}}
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
    alts = [c for c in COINS if c[0] not in ("BTC", "DOGE")]
    for i in range(0, len(alts), 2):
        cells = ""
        for s, p, c24, c7 in alts[i:i+2]:
            cells += f'<div style="flex:1;display:flex;justify-content:space-between;padding:0 18px"><b style="width:80px">{s}</b><span style="flex:1;text-align:right;padding-right:22px">{p} USD</span><span style="width:120px;text-align:right">{pc(c24, False)}</span></div>'
        rows += f'<div style="display:flex;font-size:25px;padding:9px 0;border-bottom:1px solid #ffffff12">{cells}</div>'
    return (head(True) +
        f'<div style="display:flex;gap:22px;margin-top:40px">{big_card("GOLD", "XAU", "3,621 USD", 0.12, 2.08)}{big_card("BITCOIN", "BTC", "60,167 USD", -0.96, 2.54, "m")}</div>'
        f'<div class="card" style="margin-top:22px;padding:14px 10px">{rows}<div style="font-size:15px;color:#b9a9c4;padding:8px 18px 0">24h change · CoinGecko</div></div>'
        f'<div style="display:flex;gap:16px;margin-top:22px">{tile("2.07 T", "Total market cap")}{tile("58.6%", "BTC dominance", "m")}'
        f'{tile("12/100", "Fear &amp; greed: extreme")}{tile("29.91", "Dollar ETF UUP · 52w high", "m")}</div>'
        f'<div class="card" style="margin-top:22px;font-size:22px;line-height:1.5"><span style="color:{A};font-weight:800;letter-spacing:3px">&gt; SNAPSHOT</span><br>'
        f'Gold flat at $3,621 (+2.1% in 7 days). Bitcoin holds near $60K after a −22% November. '
        f'The dollar ETF (UUP, a DXY proxy) closed at a 52-week high on Dec 1.</div>'
        + foot(SRC1))

STORIES = [
    ("ETF FLOWS", "Bitcoin ETF outflow streak nears a record",
     "US spot Bitcoin ETFs keep bleeding: assets fell to $78.7B from $102.8B a month ago (CoinMarketCap). Cointelegraph says the outflow streak is close to a record, with average holders about 25% under water.",
     "Cointelegraph · CoinMarketCap"),
    ("SECURITY", "Court notices sent to 23,444 wallets on-chain",
     "Lawyers for Binance's Abu Dhabi custodian 'dusted' 23,444 Bitcoin addresses with links to a court freezing order tied to the alleged Oct. 29 hack. Traced wallets still hold about 18,270 BTC (~$1.1B).",
     "CoinDesk · The Block"),
    ("MARKET", "Bitcoin starts December near $60,000",
     "After losing more than 22% in November, BTC failed again near $61K and slipped under $60K early Wednesday. Total crypto market cap shed about $40B in a day to roughly $2.05T.",
     "TokenPost · CryptoPotato"),
]
def s2():
    cards = ""
    for i, (tg, h, b, src) in enumerate(STORIES):
        cards += (f'<div class="card {"m" if i == 1 else ""}" style="margin-top:22px;padding:26px 32px"><span class="tag">{tg}</span>'
                  f'<div style="font-size:38px;font-weight:800;margin:14px 0 10px;line-height:1.12">{h}</div>'
                  f'<div style="font-size:24px;line-height:1.42;color:#ddd3e6">{b}</div>'
                  f'<div style="font-size:16px;letter-spacing:2px;color:{A};margin-top:12px">SOURCE: {src.upper()}</div></div>')
    return head(False) + f'<div class="sec" style="margin-top:26px">&gt; TOP STORIES OF THE DAY</div>{cards}' + foot("Sources: Cointelegraph, CoinMarketCap, CoinDesk, The Block, TokenPost, CryptoPotato")

def s3():
    rows = f'<div style="display:flex;font-size:15px;letter-spacing:3px;color:#b9a9c4;padding:0 26px 8px"><span style="width:150px">ASSET</span><span style="flex:1">PRICE</span><span style="width:200px;text-align:right">24H</span><span style="width:200px;text-align:right">7 DAYS</span></div>'
    allr = [("GOLD", "3,621", 0.12, 2.08)] + COINS
    for s, p, c24, c7 in allr:
        rows += (f'<div style="display:flex;align-items:center;font-size:32px;padding:15px 26px;border-top:1px solid #ffffff12">'
                 f'<b style="width:150px">{s}</b><span style="flex:1">{p} USD</span><span style="width:200px;text-align:right;font-weight:700">{pc(c24)}</span>'
                 f'<span style="width:200px;text-align:right;font-weight:700">{pc(c7)}</span></div>')
    return (head(False) + f'<div class="sec" style="margin-top:26px">&gt; SCOREBOARD 24H · 7D</div>'
        f'<div class="card" style="margin-top:16px;padding:18px 0">{rows}</div>'
        f'<div style="display:flex;gap:16px;margin-top:20px">{tile("57/100", "Altcoin season index")}{tile("$288.9B", "Open interest (+10.8% 7d)", "m")}{tile("$74.4M", "BTC liquidations 24h")}</div>'
        f'<div class="card m" style="margin-top:20px;font-size:25px;line-height:1.45"><b style="color:{A}">TAKEAWAY:</b> every coin on the board is green over 7 days, led by DOGE (+10.0%) and SOL (+7.8%), '
        f'yet sentiment sits at 12/100 (extreme fear) and Bitcoin ETF assets keep shrinking.</div>'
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
