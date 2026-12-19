"""Karuzela 10:00 CRYPTO & GOLD REPORT (uklad od 2.12.2026, tools/reel/README.md). Sobota = #5B5BFF (paleta_dnia).
Uzycie: python3 build.py  -> slide1-3.jpg (1080x1350)"""
import asyncio, os, sys
from playwright.async_api import async_playwright
OUT = os.path.dirname(os.path.abspath(__file__))
sys.path.append(os.path.join(OUT, "..", "..", "tools", "raport"))
from paleta_dnia import paleta
P = paleta(5)
A, B, MU = P["A"], P["B"], P["muted"]
UP, DN = "#3dffa8", "#ff5470"
DATE, DATEDOT = "19 DEC 2026", "19 · DEC · 2026"
ASOF = "DATA AS OF 09:45 (CET)"
KICK = "MYTH vs FACT: BTC +5.7% IN 24H · FEAR STILL 8/100"
def p7(now, first): return round((now / first - 1) * 100, 2)
COINS = [("BTC", "47,088", 5.68, -0.78), ("ETH", "1,575.8", 10.31, 7.99),
         ("XRP", "0.7978", 5.38, 2.51), ("XLM", "0.1215", 4.09, -1.48),
         ("XDC", "0.02500", 0.01, 4.08), ("ONDO", "0.2252", 9.58, 4.02),
         ("ALGO", "0.1081", 2.61, 8.94), ("SOL", "60.39", 9.16, 4.67),
         ("HBAR", "0.0490", 4.94, 4.42)]
GOLD = ("GOLD", "3,654", -0.40, p7(3653.96, 3729.46))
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
        f'<div style="display:flex;gap:22px;margin-top:40px">{big_card("GOLD", "XAU", "3,654 USD", GOLD[2], GOLD[3])}{big_card("BITCOIN", "BTC", "47,088 USD", COINS[0][2], COINS[0][3], "m")}</div>'
        f'<div class="card" style="margin-top:22px;padding:14px 10px">{rows}<div style="font-size:15px;color:{MU};padding:8px 18px 0">24h change · CoinMarketCap</div></div>'
        f'<div style="display:flex;gap:16px;margin-top:22px">{tile("1.74 T", "Total market cap · +5.2% 24h")}{tile("54.4%", "BTC dominance", "m")}'
        f'{tile("8/100", "Fear &amp; greed · extreme fear")}{tile("1.0667", "EUR/USD · at 52w low", "m")}</div>'
        f'<div class="card" style="margin-top:22px;font-size:22px;line-height:1.5"><span style="color:{A};font-weight:800;letter-spacing:3px">&gt; MYTH: ONE GREEN DAY ENDS THE FEAR</span><br>'
        f'FACT: Bitcoin is up 5.7% to $47,088 and ETH 10.3%, yet the Fear &amp; Greed index is still 8 out of 100 '
        f'(6 yesterday, 5 a week ago). BTC is still −0.8% on the week.</div>'
        + foot(SRC1))

STORIES = [
    ("MYTH vs FACT", "Myth: a +5.7% day ends the fear",
     "Fact: BTC rose 5.7% to $47,088, but CMC Fear &amp; Greed reads 8/100 (extreme fear), up only from 6 yesterday. On 7 days BTC is still −0.8%.",
     "CoinMarketCap · CoinGecko"),
    ("ALTCOINS", "ETH +10.3%, ONDO +9.6%, SOL +9.2% in 24h",
     "Ether led the bounce to $1,576 and is +8.0% on the week; its market share rose to 11.1% from 10.6% yesterday. Total crypto market cap is $1.74T, +5.2% in 24h.",
     "CoinMarketCap · CoinGecko"),
    ("GOLD &amp; DOLLAR", "Gold $3,654, −2.0% in 7 days",
     "Gold is flat in the weekend quote and 2.0% below last Friday. EUR/USD sits at 1.0667, right on its 52-week low of 1.0662. US spot BTC ETF assets: $66.3B vs $67.5B a week ago.",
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
        f'<div style="display:flex;gap:16px;margin-top:20px">{tile("+5.7%", "BTC · 24h")}{tile("+10.3%", "ETH · 24h", "m")}{tile("8/100", "Fear &amp; greed")}</div>'
        f'<div class="card m" style="margin-top:20px;font-size:25px;line-height:1.45"><b style="color:{A}">TAKEAWAY:</b> Myth: a big green day flips the mood. Fact: BTC {COINS[0][2]:+.1f}% and ETH {COINS[1][2]:+.1f}% in 24h, '
        f'Fear &amp; Greed still 8/100. On 7 days BTC {COINS[0][3]:+.1f}%, gold {GOLD[3]:+.1f}%.</div>'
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
