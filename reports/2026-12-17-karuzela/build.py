"""Karuzela 10:00 CRYPTO & GOLD REPORT (uklad od 2.12.2026, tools/reel/README.md). Czwartek = #2EE66B (paleta_dnia).
Uzycie: python3 build.py  -> slide1-3.jpg (1080x1350)"""
import asyncio, os, sys
from playwright.async_api import async_playwright
OUT = os.path.dirname(os.path.abspath(__file__))
sys.path.append(os.path.join(OUT, "..", "..", "tools", "raport"))
from paleta_dnia import paleta
P = paleta(3)
A, B, MU = P["A"], P["B"], P["muted"]
UP, DN = "#3dffa8", "#ff5470"
DATE, DATEDOT = "17 DEC 2026", "17 · DEC · 2026"
ASOF = "DATA AS OF 09:50 (CET)"
KICK = "BTC vs GOLD THIS WEEK: −6.7% vs −0.1% · WHO HOLDS UP?"
def p7(now, first): return round((now / first - 1) * 100, 2)
COINS = [("BTC", "45,194", 1.81, p7(45194, 48461.15)), ("ETH", "1,408.8", 1.82, p7(1408.83, 1481.36)),
         ("XRP", "0.7569", 1.99, p7(0.756859, 0.813008)), ("XLM", "0.1173", 1.24, p7(0.117343, 0.122436)),
         ("XDC", "0.02451", 4.21, p7(0.0245099, 0.0246377)), ("ONDO", "0.2086", 4.71, p7(0.208634, 0.2321653)),
         ("ALGO", "0.0971", -0.34, p7(0.097129, 0.0918541)), ("SOL", "56.34", 1.24, p7(56.34, 60.63289)),
         ("HBAR", "0.0454", 0.28, p7(0.04536121, 0.0489619))]
GOLD = ("GOLD", "3,677", 0.87, p7(3677.21, 3682.59))
SRC1 = "Sources: CoinGecko, CoinMarketCap, Twelve Data"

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
        f'<div style="display:flex;gap:22px;margin-top:40px">{big_card("GOLD", "XAU", "3,677 USD", GOLD[2], GOLD[3])}{big_card("BITCOIN", "BTC", "45,194 USD", COINS[0][2], COINS[0][3], "m")}</div>'
        f'<div class="card" style="margin-top:22px;padding:14px 10px">{rows}<div style="font-size:15px;color:{MU};padding:8px 18px 0">24h change · CoinGecko</div></div>'
        f'<div style="display:flex;gap:16px;margin-top:22px">{tile("1.67 T", "Total market cap · +1.4% 24h")}{tile("54.5%", "BTC dominance", "m")}'
        f'{tile("5/100", "Fear &amp; greed · extreme fear")}{tile("1.0699", "EUR/USD · near 52w low", "m")}</div>'
        f'<div class="card" style="margin-top:22px;font-size:22px;line-height:1.5"><span style="color:{A};font-weight:800;letter-spacing:3px">&gt; BTC vs GOLD: −6.7% vs −0.1% IN 7 DAYS</span><br>'
        f'Gold barely moved this week while bitcoin lost almost 7%. Today both bounce: BTC +1.8% to $45,194, gold +0.9% to $3,677. '
        f'The dollar sits near a 21-month high ahead of the ECB and BoE decisions.</div>'
        + foot(SRC1))

STORIES = [
    ("BTC vs GOLD", "7 days: BTC −6.7%, gold −0.1%",
     "Bitcoin fell from about $48,460 to $45,190 in a week, while gold ended almost where it started at $3,677. Both are up today: BTC +1.8%, gold +0.9%.",
     "CoinGecko · Twelve Data"),
    ("ETF FLOWS", "BTC back above $45K, ETF outflows near $1B",
     "Bitcoin bounced above $45,000, but US spot bitcoin ETFs lost roughly $1 billion in five days. BTC ETF assets fell to $66.2B from $69.6B a week ago.",
     "Crypto.news · Coin-Turk · CoinMarketCap"),
    ("DOLLAR", "Dollar near 21-month high before ECB & BoE",
     "Markets expect the ECB to raise rates to 2.75% today, its third hike this year. EUR/USD trades at 1.0699, close to its 52-week low of 1.0662.",
     "CNBC · FXStreet · Twelve Data"),
]
def s2():
    cards = ""
    for i, (tg, h, b, src) in enumerate(STORIES):
        cards += (f'<div class="card {"m" if i == 1 else ""}" style="margin-top:22px;padding:26px 32px"><span class="tag">{tg}</span>'
                  f'<div style="font-size:38px;font-weight:800;margin:14px 0 10px;line-height:1.12">{h}</div>'
                  f'<div style="font-size:24px;line-height:1.42;color:#d8e4ef">{b}</div>'
                  f'<div style="font-size:16px;letter-spacing:2px;color:{A};margin-top:12px">SOURCE: {src.upper()}</div></div>')
    return head(False) + f'<div class="sec" style="margin-top:26px">&gt; TOP STORIES OF THE DAY</div>{cards}' + foot("Sources: CoinGecko, CoinMarketCap, Twelve Data")

def s3():
    rows = f'<div style="display:flex;font-size:15px;letter-spacing:3px;color:{MU};padding:0 26px 8px"><span style="width:150px">ASSET</span><span style="flex:1">PRICE</span><span style="width:200px;text-align:right">24H</span><span style="width:200px;text-align:right">7 DAYS</span></div>'
    allr = [COINS[0], GOLD] + COINS[1:]
    for s, p, c24, c7 in allr:
        rows += (f'<div style="display:flex;align-items:center;font-size:28px;padding:9px 26px;border-top:1px solid #ffffff12">'
                 f'<b style="width:150px">{s}</b><span style="flex:1">{p} USD</span><span style="width:200px;text-align:right;font-weight:700">{pc(c24)}</span>'
                 f'<span style="width:200px;text-align:right;font-weight:700">{pc(c7)}</span></div>')
    return (head(False) + f'<div class="sec" style="margin-top:26px">&gt; SCOREBOARD 24H · 7D</div>'
        f'<div class="card" style="margin-top:16px;padding:18px 0">{rows}</div>'
        f'<div style="display:flex;gap:16px;margin-top:20px">{tile("−6.7%", "BTC · 7 days")}{tile("−0.1%", "Gold · 7 days", "m")}{tile("5/100", "Fear &amp; greed")}</div>'
        f'<div class="card m" style="margin-top:20px;font-size:25px;line-height:1.45"><b style="color:{A}">TAKEAWAY:</b> BTC vs GOLD this week: BTC {COINS[0][3]:+.1f}%, gold {GOLD[3]:+.1f}%. ALGO {COINS[6][3]:+.1f}% is our only coin up on 7 days, ONDO {COINS[5][3]:+.1f}%. '
        f'Dollar near a 21-month high, ECB decides today.</div>'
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
        import subprocess; subprocess.run([sys.executable, os.path.join(OUT, "..", "..", "tools", "znak", "enso_znak.py"), os.path.join(OUT, f"slide{i}.jpg")], check=True)
asyncio.run(main())
