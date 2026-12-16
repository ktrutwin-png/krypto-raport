"""KINO: Reel 9:16 z lektorem. Domyslny styl "news" (od 6.11.2026, wzor szefa: grube naglowki u gory,
holograficzne sceny z wykresami, szybki energiczny lektor, na koncu plansza "This Is Not Financial Advice").
Uzycie: python3 kino.py <folder>   (folder: scenes.json + obrazy scen)
scenes.json:
{ "date": "06.11.2026", "mood": "gold", "handle": "@erl.grey83", "style": "news",
  "scenes": [ {"img": "s1.jpg", "tag": "LIVE MARKET UPDATE",
               "head": ["GOLD $4,100 -", "*HOLDS THE* *$4,070 FLOOR*"],   # *tekst* = zolty, ~tekst~ = zielony
               "sub": "+$100 IN 48 HOURS",                                # zielona linia pod naglowkiem (opcjonalnie)
               "note": "FIRST TEST AFTER JOBS DATA",                       # ciemna ramka w dolnej czesci, wchodzi w polowie sceny
               "chip": "▲ +1.6%",                                          # maly znaczek pod naglowkiem
               "say": "lektor...", "move": "in"}, ... ] }
Na koncu automatycznie plansza "This Is Not Financial Advice! Just data. @handle" (2,2 s); pola pliku "end": {"a","b","c"} i "dis" nadpisuja plansze i dopisek u gory (16.11, reel dla klienta).
Scena 3D zamiast obrazu (od 11.11.2026): "d3": {"typ": "waga", "p": {"przechyl": 0.7}} – kino samo renderuje ruchoma scene 3D
(tools/3d/scena.js; typy i parametry: tools/3d/README.md) na dlugosc lektora. "img" moze tez byc gotowym filmem (.mp4/.mov).
Naglowki same dopasowuja wielkosc (jedna linia = jeden wiersz, bez osieroconych slow). U gory zloty pasek postepu.
style "cinema" = stary wyglad (duza liczba "big" + "sub" na srodku).
"glos": "lektor1.mp3" (od 12.11.2026) – gotowe nagranie lektora (ElevenLabs) zamiast piper, bez obnizania tonu; dziala tez przy pustym "say";
sciezka wzgledna liczona od folderu scen; brak pliku = ostrzezenie "GLOS brak pliku" i powrot do piper. Budzet kredytow: reports/elevenlabs_budzet.md.
Glos: JEDEN STALY (szef 24.11.2026): piper en_US-hfc_male-medium, bez zmiany tonu. Pole "glos" (ElevenLabs) jest ignorowane – zawsze ten sam lektor.
Wynik: reel.mp4 (1080x1920, 30 fps) + cover.jpg."""
import json, os, subprocess, sys, wave, asyncio, re, html as H
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
D = os.path.abspath(sys.argv[1]); HERE = os.path.dirname(os.path.abspath(__file__)); REEL = os.path.join(HERE, "..", "reel")
VDIR = os.path.join(REEL, "voice")
if not os.environ.get("KINO_VOICE") and not os.path.exists(os.path.join(VDIR, "en_US-hfc_male-medium.onnx")):  # staly glos szefa – pobierz raz
    os.makedirs(VDIR, exist_ok=True)
    env = dict(os.environ, no_proxy="", NO_PROXY="")
    for f in ("en_US-hfc_male-medium.onnx", "en_US-hfc_male-medium.onnx.json"):
        subprocess.run(["curl", "-sSfL", "-o", os.path.join(VDIR, f), "https://huggingface.co/rhasspy/piper-voices/resolve/main/en/en_US/hfc_male/medium/" + f], env=env)
VOICE =os.environ.get("KINO_VOICE") or next((os.path.join(VDIR, v) for v in ("en_US-hfc_male-medium.onnx",) if os.path.exists(os.path.join(VDIR, v))), "")
PITCH = float(os.environ.get("KINO_PITCH", "1.0"))
FPS, FADE = 30, 0.45
CFG = json.load(open(os.path.join(D, "scenes.json"))); WIDE = CFG.get("format") == "landscape"; W, H_ = (1920, 1080) if WIDE else (1080, 1920); SS = 1.25 if WIDE else 2; S = list(CFG["scenes"]); STYLE = CFG.get("style", "news")
HANDLE = CFG.get("handle", "@erl.grey83")
_N = len(S); _IM = [x.get("img") for x in S if x.get("img") and not x.get("d3")]  # straznik planu (opiekun 09.12): 8-10 scen, kazdy obraz raz (ZMIANA 26.11)
if not WIDE and _N > 10: print(f"UWAGA PLAN: {_N} scen > 10 (plan 8-10, ZMIANA 26.11) – skroc scenes.json przed publikacja", file=sys.stderr, flush=True)
if len(_IM) != len(set(_IM)): print("UWAGA PLAN: obraz uzyty wiecej niz raz: " + ", ".join(sorted({i for i in _IM if _IM.count(i) > 1})), file=sys.stderr, flush=True)
if STYLE == "news":  # zgodnosc ze starym formatem scen (big/sub) -> naglowek u gory
    for s in S:
        if not s.get("head") and s.get("big"):
            s["head"] = [s.pop("big")] + ([f"*{s.pop('sub')}*"] if s.get("sub") else [])
S.append({"img": S[-1].get("img"), "end": True, "say": "", "move": "in", "_of": len(S) - 1})
def run(c, **k): subprocess.run(c, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.PIPE, **k)
os.chdir(D)

def rich(t):
    t = H.escape(t)
    t = re.sub(r"\*(.+?)\*", r'<span class="y">\1</span>', t)
    return re.sub(r"~(.+?)~", r'<span class="g">\1</span>', t)

CSS = """<link href="https://fonts.googleapis.com/css2?family=Anton&family=Inter:wght@500;700;800;900&family=Orbitron:wght@700;900&display=swap" rel="stylesheet">
<style>html,body{margin:0;width:1080px;height:1920px;background:transparent;overflow:hidden;font-family:Inter,sans-serif}
.y{color:#ffd23f}.g{color:#3dff8f}
.gt{position:absolute;left:0;right:0;top:0;height:820px;background:linear-gradient(rgba(2,4,14,.80),rgba(2,4,14,.42) 60%,transparent)}
.gb{position:absolute;left:0;right:0;bottom:0;height:560px;background:linear-gradient(transparent,rgba(2,4,14,.62))}
.hd{position:absolute;top:88px;left:54px;color:#fff;font:700 30px Inter;text-shadow:0 2px 8px #000}
.hd b{display:block;font:500 22px Inter;opacity:.75;letter-spacing:2px;margin-top:4px}
.dis{position:absolute;top:96px;right:54px;text-align:right;font:500 20px Inter;color:#fffa;text-shadow:0 2px 6px #000}
.wrap{position:absolute;top:190px;left:50px;right:50px;transform:skewX(-6deg)}
.tag{display:inline-block;background:#0a1a3a;border:2px solid #2ad1ff;color:#fff;font:800 26px Inter;letter-spacing:2px;padding:8px 16px;margin-bottom:18px;box-shadow:0 0 22px rgba(42,209,255,.45)}
.head{font:400 118px/1.02 Anton;color:#fff;text-transform:uppercase;letter-spacing:1px;
 text-shadow:0 0 2px #000,4px 6px 0 #000,0 0 30px rgba(0,0,0,.8)}
.hl{display:block;white-space:nowrap}
.sub{margin-top:14px;font:400 62px/1.05 Anton;color:#3dff8f;text-transform:uppercase;white-space:nowrap;text-shadow:3px 4px 0 #000,0 0 16px #000,0 0 34px rgba(0,0,0,.9)}
.chip{display:inline-block;margin-top:20px;font:800 44px Inter;color:#3dff8f;background:rgba(0,0,0,.45);padding:6px 16px;border-radius:8px}
.chip.r{color:#ff4d5e}
.note{position:absolute;left:60px;right:60px;bottom:520px;transform:skewX(-4deg);background:rgba(4,8,22,.86);border-left:8px solid #ffd23f;
 padding:26px 30px;font:400 64px/1.08 Anton;color:#fff;text-transform:uppercase;box-shadow:0 10px 40px rgba(0,0,0,.6)}
.tk{display:inline-block;white-space:nowrap;height:64px;line-height:64px;padding:0 30px;background:rgba(4,8,22,.88);border-top:2px solid #2ad1ff;border-bottom:2px solid #2ad1ff;font:800 34px Inter;color:#fff;letter-spacing:1px}
.tk .u{color:#3dff8f}.tk .d{color:#ff4d5e}
.chap{position:absolute;top:150px;right:54px;font:800 22px Inter;letter-spacing:3px;color:#2ad1ff}
.end{position:absolute;inset:0;background:rgba(3,5,14,.86);display:flex;flex-direction:column;align-items:center;justify-content:center}
.end .a{font:400 76px Anton;color:#ffd23f;text-transform:uppercase;text-align:center;line-height:1.1}
.end .b{font:700 40px Inter;color:#fff;margin-top:26px}
.end .l{width:120px;height:6px;background:#ffd23f;margin:38px 0 34px;box-shadow:0 0 24px rgba(255,210,63,.7)}
.end .c{font:800 34px Inter;letter-spacing:3px;color:#2ad1ff;text-transform:uppercase}
/* cinema */
.big{position:absolute;bottom:560px;width:100%;text-align:center;font:900 150px Inter;color:#fff;letter-spacing:-2px;text-shadow:0 0 30px rgba(0,240,255,.35),0 6px 30px #000e}
.csub{position:absolute;bottom:480px;width:100%;text-align:center;font:800 40px Inter;letter-spacing:6px;color:#00f0ff;text-shadow:0 2px 14px #000}
</style>"""
CSS_L = """<style>.gt{height:100%;background:linear-gradient(90deg,rgba(2,4,14,.92),rgba(2,4,14,.62) 45%,rgba(2,4,14,.1) 75%)}.gb{height:300px}
.hd{top:40px;left:80px}.dis{top:44px;right:70px}.wrap{top:140px;left:80px;right:auto;width:1050px}.head{font-size:96px}.sub{font-size:52px}
.note{left:80px;right:auto;width:960px;bottom:150px;font-size:54px}.end .a{font-size:96px}.chap{position:absolute;top:40px;left:50%;transform:translateX(-50%);font:800 24px Inter;letter-spacing:4px;color:#2ad1ff}</style>"""
if WIDE: CSS = CSS.replace("width:1080px;height:1920px", "width:1920px;height:1080px") + CSS_L

async def overlays():
    from playwright.async_api import async_playwright
    async with async_playwright() as p:
        b = await p.chromium.launch(); pg = await b.new_page(viewport={"width": W, "height": H_})
        async def shot(body, path):
            await pg.set_content(CSS + body); await pg.wait_for_timeout(700)
            await pg.evaluate("""async () => { await document.fonts.ready;      // kazda linia w jednym wierszu: zmniejsz czcionke zamiast lamac
              document.querySelectorAll('.hl,.sub,.note').forEach(e => { let f = parseFloat(getComputedStyle(e).fontSize); const min = f * 0.6;
                e.style.whiteSpace = 'nowrap'; while (e.scrollWidth > e.clientWidth && f > min) { f -= 2; e.style.fontSize = f + 'px'; }
                if (e.scrollWidth > e.clientWidth) { e.style.whiteSpace = 'normal'; e.style.textWrap = 'balance'; } }); }""")
            await pg.screenshot(path=path, omit_background=True)
        await shot(f'<div class="gt"></div><div class="gb"></div><div class="hd">{H.escape(HANDLE)}<b>{H.escape(CFG["date"])}</b></div>'
                   f'<div class="dis">{H.escape(CFG.get("dis", "For information only · not investment advice"))}</div>', "_hd.png")
        if CFG.get("ticker"):
            t = H.escape(CFG["ticker"]); t = re.sub(r"(▲[^·]*)", r'<span class="u">\1</span>', t); t = re.sub(r"(▼[^·]*)", r'<span class="d">\1</span>', t)
            await pg.set_viewport_size({"width": 6000, "height": 70})
            await pg.set_content(CSS.replace(f"width:{W}px;height:{H_}px", "width:6000px;height:70px") + f'<div class="tk" id="tk">{t} &nbsp;·&nbsp; {t} &nbsp;·&nbsp;</div>')
            await pg.wait_for_timeout(700); await (await pg.query_selector("#tk")).screenshot(path="_tk.png", omit_background=True)
            await pg.set_viewport_size({"width": W, "height": H_})
        for i, s in enumerate(S):
            if s.get("end"):
                E = CFG.get("end") or {}  # plansza koncowa do nadpisania (np. reel dla klienta): {"a": "linia1<br>linia2", "b": "...", "c": "..."}
                await shot(f'<div class="end"><div class="a">{E.get("a", "This is not<br>financial advice!")}</div><div class="b">{H.escape(E.get("b", "Just data. " + HANDLE))}</div><div class="l"></div><div class="c">{H.escape(E.get("c", "Follow · new numbers daily"))}</div></div>', f"_t{i}.png")
                await shot("", f"_n{i}.png"); continue
            if STYLE == "cinema":
                body = (f'<div class="big">{rich(s["big"])}</div>' if s.get("big") else "") + (f'<div class="csub">{rich(s["sub"])}</div>' if s.get("sub") else "")
                await shot(body, f"_t{i}.png"); await shot("", f"_n{i}.png"); continue
            head = "".join(f'<span class="hl">{rich(x)}</span>' for x in s.get("head", []))
            chip = s.get("chip", ""); cls = "chip r" if chip.startswith(("▼", "-", "−")) else "chip"
            body = (f'<div class="chap">{rich(s["chap"])}</div>' if s.get("chap") else "") + ('<div class="wrap">' + (f'<div class="tag">{rich(s["tag"])}</div><br>' if s.get("tag") else "")
                    + f'<div class="head">{head}</div>' + (f'<div class="sub">{rich(s["sub"])}</div>' if s.get("sub") else "")
                    + (f'<div class="{cls}">{H.escape(chip)}</div>' if chip else "") + "</div>")
            await shot(body, f"_t{i}.png")
            await shot(f'<div class="note">{rich(s["note"])}</div>' if s.get("note") else "", f"_n{i}.png")
        await b.close()
asyncio.run(overlays())

# lektor: segment na scene; dlugosc sceny = glos + oddech
DUR = []
for i, s in enumerate(S):
    last = i == len(S) - 1
    gl = None  # szef 24.11: jeden staly glos (hfc_male) – pole "glos" ignorowane; dawniej: s.get("glos") gotowe nagranie lektora (np. ElevenLabs mp3/wav) - wtedy bez piper i bez obnizania tonu; sciezka wzgledna = od folderu scen
    if gl and not s.get("end") and not os.path.exists(gl):
        print(f"GLOS brak pliku: {gl} (scena {i + 1}) -> " + ("piper z 'say'" if s.get("say", "").strip() else "cisza 2,2 s"), file=sys.stderr); gl = None
    if s.get("end") or not (s.get("say", "").strip() or gl):
        L = 2.2; run(["ffmpeg", "-y", "-f", "lavfi", "-i", "anullsrc=r=44100:cl=stereo", "-t", f"{L - (0 if last else FADE):.2f}", f"_p{i}.wav"]); DUR.append(L); continue
    if gl:
        run(["ffmpeg", "-y", "-i", gl, "-ar", "44100", "-ac", "1", f"_a{i}.wav"]); pitch_s = 1.0
    else:
        # szef 26.11: dialog postaci – "kto": "hexa" = glos Hexy (Sonia), "kto": "szef" lub brak = lektor z LEKTOR_GLOS
        _env = dict(os.environ, **({"LEKTOR_GLOS": "en-GB-SoniaNeural", "LEKTOR_RATE": "-10%"} if s.get("kto") == "hexa" else
                                   {"LEKTOR_GLOS": "en-US-ChristopherNeural", "LEKTOR_RATE": "-15%", "LEKTOR_PITCH": "-8Hz"} if s.get("kto") == "szef" else {}))   # szef 30.11: glos szefa = Christopher; szef 16.12: oba glosy wolniej o ~1/5 (Christopher -15%, Sonia -10%)
        if subprocess.run([sys.executable, os.path.join(REEL, "lektor.py"), "-f", f"_a{i}.wav"], input=s["say"].encode(), env=_env).returncode == 0:
            pitch_s = 1.0  # szef 26.11: lektor Andrew (edge-tts) – bez zmiany tonu
        else:
          print("LEKTOR: edge-tts niedostepny -> zapas piper", file=sys.stderr)
          assert VOICE and os.path.exists(VOICE), "brak glosu piper w tools/reel/voice (patrz tools/reel/README.md)"
          run([sys.executable, "-m", "piper", "-m", VOICE, "--length-scale", "0.96", "--sentence-silence", "0.18", "-f", f"_a{i}.wav"], input=s["say"].encode()); pitch_s = PITCH
    w = wave.open(f"_a{i}.wav"); d = w.getnframes() / w.getframerate(); sr = w.getframerate(); w.close()
    L = round(d + 0.35 + (0 if last else FADE), 2); DUR.append(L)
    pf = f"asetrate={int(sr*pitch_s)},aresample={sr},atempo={1/pitch_s:.4f}," if pitch_s != 1.0 else ""
    run(["ffmpeg", "-y", "-i", f"_a{i}.wav", "-af", f"{pf}adelay=120|120,apad=whole_dur={L - (0 if last else FADE):.2f},aresample=44100", "-ac", "2", f"_p{i}.wav"])
open("_l.txt", "w").write("".join(f"file '_p{i}.wav'\n" for i in range(len(S))))

# sceny 3D ("d3") renderowane na dlugosc lektora; gotowy film jako "img" tez dziala
D3 = os.path.join(HERE, "..", "3d")
for i, (s, L) in enumerate(zip(S, DUR)):
    d = s.get("d3")
    if not d or s.get("end"): continue
    # 24.11.2026 (szef): sceny 3D WYLACZONE - nie pasuja do stylu. Jest obraz -> bierzemy obraz; 3D tylko awaryjnie, gdy scena nie ma obrazu
    if s.get("img") and not os.environ.get("KINO_3D"): print("3D wylaczone (24.11) - scena", i + 1, "z obrazu"); continue
    try:
        if not os.path.exists(os.path.join(D3, "node_modules", "three")): run(["npm", "i", "--no-audit", "--no-fund"], cwd=D3)
        full = os.environ.get("KINO_3D_FULL"); w3, h3 = ((W, H_) if full else ((1440, 810) if WIDE else (810, 1440)))
        run(["node", os.path.join(D3, "scena.js"), d.get("typ", "liczba"), json.dumps(d.get("p", {})), os.path.join(D, f"_d3_{i}.mp4"), f"{L:.2f}", str(w3), str(h3), str(FPS)])
        s["img"] = f"_d3_{i}.mp4"
    except Exception as e:
        print("3D nieudane, scena", i + 1, "->", "obraz zapasowy" if s.get("img") else "BRAK obrazu", getattr(e, "stderr", b"")[-300:] if hasattr(e, "stderr") else e)
        if not s.get("img"): raise
for s in S:
    if s.get("end"): s["img"] = S[s["_of"]]["img"]
ISVID = lambda p: p.lower().endswith((".mp4", ".mov", ".webm"))
MOVES = {"in": ("1.0+0.09*t/{L}", "(iw-ow)/2", "(ih-oh)/2"), "out": ("1.09-0.09*t/{L}", "(iw-ow)/2", "(ih-oh)/2"),
         "up": ("1.08", "(iw-ow)/2", "(ih-oh)*(1-t/{L})"), "down": ("1.08", "(iw-ow)/2", "(ih-oh)*t/{L}"),
         "left": ("1.08", "(iw-ow)*(1-t/{L})", "(ih-oh)/2"), "right": ("1.08", "(iw-ow)*t/{L}", "(ih-oh)/2")}
clips = []
for i, (s, L) in enumerate(zip(S, DUR)):
    z, x, y = [e.format(L=L) for e in MOVES.get(s.get("move", "in" if i % 2 == 0 else "out"), MOVES["in"])]
    nt = max(0.6, L * 0.38)
    end = s.get("end")
    vid = ISVID(s["img"]); ss = 1 if vid else SS
    if vid and not end: z, x, y = "1.0", "(iw-ow)/2", "(ih-oh)/2"   # scena 3D ma wlasny ruch kamery - bez dodatkowego zoomu (nic sie nie ucina)
    flt = (f"[0]{'tpad=stop_mode=clone:stop_duration=90,fps=%d,' % FPS if vid else ''}scale={int(W*ss)}:{int(H_*ss)}:force_original_aspect_ratio=increase:flags=lanczos,crop={int(W*ss)}:{int(H_*ss)},setsar=1,"
           f"scale=w='{W}*({z})':h='{H_}*({z})':eval=frame:flags=bicubic,crop={W}:{H_}:x='{x}':y='{y}',"
           f"eq=contrast=1.07:saturation=1.12{',boxblur=18:2' if end else (',unsharp=5:5:0.9:3:3:0.4' if not vid else '')},format=rgba[bg];"  # szef 20.11: tlo ostrzejsze i pelniejsze
           + ("[bg]null[a];" if end else "[bg][1]overlay=0:0[a];")
           + (f"[2]format=rgba[t];" if i == 0 else f"[2]format=rgba,fade=t=in:st={FADE}:d=0.25:alpha=1[t];")  # nowy naglowek po przejsciu (bez nakladania tekstow); plan wzrostu: naglowek widoczny od klatki 0
           + ("[a][t]overlay=0:0[b];" if i == 0 else f"[a][t]overlay=x='if(lt(t,{FADE + 0.3:.2f}),-70*pow(1-(t-{FADE:.2f})/0.3,2),0)':y=0[b];")   # naglowek wjezdza z lewej
           + f"[3]format=rgba,fade=t=in:st={nt:.2f}:d=0.3:alpha=1[n];[b][n]overlay=0:0,format=yuv420p")
    extra = []; k = 4; flt = flt.replace(",format=yuv420p", "[z0]", 1) if flt.endswith(",format=yuv420p") else flt; cur = "[z0]"
    if not vid and not end and not os.environ.get("KINO_BEZ_ZYWEGO"):   # R17: tło ma żyć (poświata, błysk, deszcz, iskry, odbicia)
        try:
            import zywe_tlo
            vp = s.get("vp", [0.5, 0.36]); fx = zywe_tlo.make(W, H_, FPS, (float(vp[0]), float(vp[1])))
            extra += ["-stream_loop", "-1", "-i", fx]
            flt = flt.replace("[bg][1]overlay=0:0[a];", f"[{k}]format=rgba[fx];[bg][fx]overlay=0:0:shortest=0[bgx];[bgx][1]overlay=0:0[a];", 1); k += 1
        except Exception as e: print("zywe tlo pominiete:", e)
    a = s.get("anim")
    if a and not end:   # ruchome swieczki (anim.py)
        import anim
        an = a if isinstance(a, dict) else {"type": "candles", "dir": str(a)}
        bx = an.get("box", [1060, 260, 780, 420] if WIDE else [60, 770, 960, 400])
        anim.candles(f"_an{i}.mov", L, an.get("dir", "up"), an.get("label", ""), w=bx[2], h=bx[3], seed=7 + i)
        extra += ["-i", f"_an{i}.mov"]; flt += f";[{k}]format=rgba,fade=t=in:st=0.25:d=0.35:alpha=1[an];{cur}[an]overlay={bx[0]}:{bx[1]}[z1]"; cur = "[z1]"; k += 1
    if CFG.get("ticker") and not end and os.path.exists("_tk.png"):   # przewijany pasek z cenami; faza = czas globalny filmu, wiec w przejsciach (xfade) oba klipy maja pasek w tym samym miejscu – bez dublowania tekstu
        extra += ["-loop", "1", "-t", str(L), "-i", "_tk.png"]
        flt += f";{cur}[{k}]overlay=x='-mod((t+{sum(DUR[:i]) - i * FADE:.3f})*150,overlay_w/2)':y={CFG.get("ticker_y", 990 if WIDE else 1470)}[z2]"; cur = "[z2]"; k += 1
    flt += f";{cur}format=yuv420p"
    run(["ffmpeg", "-y", *(["-i", s["img"]] if vid else ["-loop", "1", "-framerate", str(FPS), "-t", str(L), "-i", s["img"]]), "-loop", "1", "-t", str(L), "-i", "_hd.png",
         "-loop", "1", "-t", str(L), "-i", f"_t{i}.png", "-loop", "1", "-t", str(L), "-i", f"_n{i}.png", *extra,
         "-filter_complex", flt, "-t", str(L), "-r", str(FPS), "-c:v", "libx264", "-pix_fmt", "yuv420p", "-preset", "veryfast", "-crf", "17", f"_c{i}.mp4"])
    clips.append(f"_c{i}.mp4")
inp = sum([["-i", c] for c in clips], []); chain = ""; off = 0; last = "[0]"
for i in range(1, len(clips)):
    off += DUR[i - 1] - FADE; out = f"[x{i}]"
    tr = "fade" if (i == len(clips) - 1 or i % 2) else "smoothleft"
    chain += f"{last}[{i}]xfade=transition={tr}:duration={FADE}:offset={off:.2f}{out};"; last = out
T = sum(DUR) - FADE * (len(DUR) - 1)
chain += f"color=c=0xffd23f:s={W}x8:r={FPS}:d={T + 1:.2f}[pb];{last}[pb]overlay=x='-W+W*t/{T:.2f}':y=0:shortest=1[pv];"; last = "[pv]"   # zloty pasek postepu
run(["ffmpeg", "-y", *inp, "-filter_complex", chain + f"{last}format=yuv420p[v]", "-map", "[v]", "-c:v", "libx264", "-pix_fmt", "yuv420p", "-preset", "veryfast", "-crf", "17", "_v.mp4"])
run(["ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", "_l.txt", "-af", f"atrim=0:{T}", "_vo.wav"])
run([sys.executable, os.path.join(REEL, "music.py"), str(T + 1), CFG.get("mood", "calm")])
FX = {"tense": "lowpass=f=6000,aecho=0.8:0.6:310|690:0.35|0.25",          # horror: ciemny, duzo pogłosu
      "uplift": "highpass=f=70,aecho=0.8:0.75:140|290|560|1100:0.38|0.3|0.22|0.15"}  # niebo: jasny, katedralny pogłos
run(["ffmpeg", "-y", "-i", "melody.wav", "-af", FX.get(CFG.get("mood", "calm"), "lowpass=f=3500,aecho=0.8:0.55:380|760:0.3|0.2"), "_mel.wav"])
VOL = {"tense": 0.9, "uplift": 0.78}.get(CFG.get("mood", "calm"), 0.68)  # szef 5.11: melodia odrobine glosniej, horror bardzo wyrazny
mix = (f"[0]aresample=44100,aformat=channel_layouts=stereo,volume={VOL}[m];[1]aresample=44100,aformat=channel_layouts=stereo,"
       "equalizer=f=150:t=q:w=1:g=2.5,acompressor=threshold=0.12:ratio=3:attack=5:release=120,asplit[v1][v2];"
       "[m][v1]sidechaincompress=threshold=0.02:ratio=3.5:attack=30:release=500:makeup=1[duck];"
       "[duck][v2]amix=inputs=2:normalize=0:weights=1 1.35,loudnorm=I=-14:TP=-1.5:LRA=7[out]")
run(["ffmpeg", "-y", "-i", "_mel.wav", "-i", "_vo.wav", "-filter_complex", mix, "-map", "[out]", "-t", str(T), "-ar", "44100", "-c:a", "aac", "-b:a", "192k", "_m.m4a"])
run(["ffmpeg", "-y", "-i", "_v.mp4", "-i", "_m.m4a", "-shortest", "-c:v", "copy", "-c:a", "copy", "-movflags", "+faststart", "reel.mp4"])
# szef 26.11.2026: napisy karaoke (slowo po slowie, Anton, zloty akcent) z czasow slow lektora – tools/napisy/napisy.py
if os.environ.get("KINO_NAPISY", "1") != "0":
    try:
        sys.path.insert(0, os.path.join(HERE, "..", "napisy")); from napisy import ass as _ass, wypal as _wypal
        seg, t0 = [], 0.0
        for i, L in enumerate(DUR):
            seg.append((t0 + 0.12, f"_a{i}.wav.words.json")); t0 += L - FADE
        if _ass(seg, "_napisy.ass"):
            _wypal("reel.mp4", "_napisy.ass", "_reel_n.mp4"); os.replace("_reel_n.mp4", "reel.mp4")
    except Exception as e:
        print("NAPISY blad:", e, file=sys.stderr)
run(["ffmpeg", "-y", "-ss", "1.2", "-i", "reel.mp4", "-frames:v", "1", "-q:v", "2", "cover.jpg"])
for f in ([] if os.environ.get("KINO_KEEP") else os.listdir(".")):
    if f.startswith("_") or f == "melody.wav": os.remove(f)
print("reel.mp4", round(T, 1), "s", DUR)
