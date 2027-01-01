# Narzędzia zespołu (nazwa | do czego | komu | od kiedy)

## Darmowe generatory obrazów i wideo (Mózg 10.11.2026, szef: „znajdź darmowy generator i podaj agentom”)
- Canva generate-image | obrazy (tekst→obraz i edycja z obrazem referencyjnym przez create-upload-url) – działa, dobra jakość; pełna rozdzielczość zostaje w Canvie (na zewnątrz tylko miniatura) | Reżyser, Handlowiec, Pisarz | 10.11.2026
- Hugging Face Spaces (konektor Hugging_Face → dynamic_space) | FLUX.1-Krea-dev i Qwen-Image (obrazy), FLUX.1-Kontext-Dev (edycja zdjęć), zerogpu-aoti/wan2-2-fp8da-aoti-faster (WIDEO z obrazu, 3–5 s), mcp-tools/wan-2-2-first-last-frame (wideo między dwoma klatkami), ResembleAI/Chatterbox (lektor), not-lain/background-removal (usuwanie tła) | Reżyser (Reels, okładki, strona), Handlowiec (przykładowe Reels do ofert), Pisarz (okładka e-booka) | ✅ DZIAŁA (10.11) przez nasz skrypt na serwerze: `python C:\Hexa\generatory\hexa_gen.py obraz "opis" 16:9 nazwa` → C:\Hexa\generatory\out\; inne Space: `hexa_gen.py api <space>` i gradio_client z tokenem z C:\Hexa\sejf\huggingface.txt. Konektor dynamic_space nadal ma invoke zablokowany (gradio=none) – nie używać. Darmowy dzienny limit GPU
- Pollinations (https://image.pollinations.ai/prompt/<opis>?width=..&height=..&nologo=true) | awaryjny generator obrazów bez konta, przez curl | wszyscy | 10.11.2026 – UWAGA: słaba zgodność z opisem i znak wodny – tylko szkice, nie do publikacji
- ElevenLabs (konektor ElevenLabs-619b9b4c) | od 12.11 PŁATNY plan Creator: lektor EN, obrazy hero, 1 klip wideo/mies. – WYŁĄCZNIE wg budżetu `reports/elevenlabs_budzet.md` (pule, limity tygodniowe, wpis po każdej generacji) | Reżyser, Handlowiec, Pisarz | 12.11.2026
- Gamma generate_image | NIE – brak kredytów na darmowym planie
- Animacje 3D w przeglądarce (three.js r128 z cdnjs, strona-artefakt) | darmowe „filmy” i spacery 3D bez generatora – wzór: artefakt „Pokój Szefa” 10.11.2026 | Reżyser, Mózg


## 🔐 SEJF KLUCZY
Wszystkie klucze szefa: C:\Hexa\sejf\ na serwerze, spis w SPIS.md (bez wartości). Nowy klucz wpisuje ZAWSZE szef sam przez stronkę „Klucz dla Hexy” (wzór: laptop C:\Users\ktrut\migracja\hfform.ps1 + adb reverse na telefon). Agent nigdy nie przepisuje kluczy.

## Kandydat: latent-spaces/brag (13.11.2026)
- Skill do Claude Code: z projektu (index.html, CSS, README) robi 15-25 s film „launch” z muzyką i grafiką (silnik Hyperframes). MIT, ok. 20,1 tys. gwiazdek, darmowy, bez kluczy API.
- Do czego u nas: promo /brain i strony jako Reel/Short.
- Wymaga: Node 22+ (serwer ma 22.11), FFmpeg (C:\Hexa\narzedzia\ffmpeg), npx hyperframes.
- Status 13.11 03:27: zgoda szefa; sklonowany na serwer do C:\Hexa\narzedzia\brag. Pierwszy film (wideo/brag/brag.mp4, 22 s, pionowy) zrobiony trybem brag-slim. Muzyka z paczki: CC BY 4.0, zawsze podpis „Music: Sascha Ende, ende.app (CC BY 4.0)”.

## content-skills (vyralcontent) — zainstalowane 13.11.2026
- 7 umiejętności na serwerze (C:\Users\Administrator\.agents\skills, połączone z .claude\skills): viral-hooks, viral-instagram-reels, viral-captions-and-ctas, viral-short-form, viral-short-form-ideas, viral-tiktok-content, viral-youtube-shorts.
- Same pliki .md (instrukcje), zero kodu. Licencja MIT.
- Dla Reżysera i Handlowca: hooki, scenariusze Reelsów, opisy i CTA, diagnoza słabego Reela. Wiedzę bierzemy, reklam ich apki nie.
- find-skills (vercel-labs) było już zainstalowane 11.11.
- Gwiazdka dla obu repo — na liście gwiazdek ~25.11.

## Zasada „mało, ale najlepsze” (13.11.2026, decyzja szefa)
- Co niedzielę Inspektor sprawdza, których narzędzi/umiejętności agenci faktycznie użyli w ostatnim tygodniu.
- Nieużywane przez 30 dni → na listę do usunięcia w tygodniowym raporcie zespołu; usuwamy po „tak” szefa.
- Nowe narzędzie wchodzi tylko, jeśli robi coś, czego obecne nie robią, albo robi to wyraźnie lepiej.
- agency-agents (msitarzewski, ~168k★, MIT): wzięte tylko 5 ról marketingowych → C:\Hexa\wiedza\marketing (13.11). Na listę gwiazdek.
- Odrzucone 13.11: lista „9 repo zamiast płatnych narzędzi” oraz „20 Claude repos” (dublują to, co mamy); katalogi awesome-claude-code i awesome-mcp-servers → źródła Zwiadowcy.

## Przegląd Nauczyciela 15.11.2026 (nazwa | do czego | komu | od kiedy)
- Metricool getBestTimeToPostByNetwork + getAnalyticsDataByMetrics (konektor, odczyt) | najlepsze godziny publikacji; skip rate i zasięg spoza obserwujących per Reel | 🎬 Reżyser, 👁 Opiekun IG | 15.11.2026
- CoinMarketCap get_upcoming_macro_events / crypto_upcoming_event_calendar (konektor, odczyt) | kalendarz makro i wydarzeń krypto | 🔭 Zwiadowca, 📊 Analityk | 15.11.2026
- CoinGecko get-trending (konektor) | co się rusza w krypto dziś | 🔭 Zwiadowca, 🎬 Reżyser (R35) | 15.11.2026
- skill quanterlab:walk-forward-check | test „czy backtest nie jest dopasowany” (akcje/ETF) | 🔧 Mechanik | 15.11.2026
- skille marketing:email-sequence, marketing:draft-content, canva:brand-check | szkice wiadomości do firm, zgodność PDF z marką | 💼 Handlowiec | 15.11.2026
- Gmail create_label + label_thread | etykiety zamiast wypisów, które nie działają | 📬 Sekretarz | 15.11.2026
- Vercel get_deployment / get_runtime_errors | dowód, że produkcja = commit z naprawą | 🔍 Inspektor | 15.11.2026
- PROPOZYCJA (DO RAPORTU): TEXT_TO_QUANT (konektor już podłączony, plan tylko krypto Binance spot) | walk-forward / overfit dla strategii Kraken (BTC) | 🔧 Mechanik | koszt: kredyty planu – najpierw get_usage, zgoda szefa

## Przegląd Nauczyciela 22.11.2026 (nazwa | do czego | komu | od kiedy)
- Instagram Trial Reels (funkcja IG, darmowa) | Reel najpierw tylko dla nie-obserwujących – czyste testy A/B Laboratorium | 🎬 Reżyser, 🧪 Laboratorium | 22.11.2026 (najpierw sprawdzić `trial_params` w ścieżce publikacji)
- Freqtrade lookahead-analysis / recursive-analysis (wbudowane, serwer) | wykrywa zawyżone backtesty Kraken (patrzenie w przyszłość, zależność od rozbiegu) | 🔧 Mechanik | 22.11.2026
- PROPOZYCJA (DO RAPORTU): Windsor – konektor `youtube` (dziś połączony tylko `instagram`) | dane per film YT (Metricool daje 0 wierszy od 2 tygodni) | 🎬 Reżyser | koszt: w ramach planu Windsor – do sprawdzenia przez szefa

## Przegląd Nauczyciela 29.11.2026 (nazwa | do czego | komu | od kiedy)
- skille review-animations + improve-animations (serwer C:\Users\Administrator\.claude\skills, zainstalowane 29.11 przez Zwiadowcę skilli, same .md) | kontrola ruchu od klatki 0 w teście 2 (Hexa w kadrze 0) | 🎬 Reżyser, 🧪 Laboratorium treści | 29.11.2026
- skill desktop-commander:computer-health-check (darmowy, tylko odczyt) | dysk/RAM/procesy serwera raz w tygodniu – po Z053 (dysk C pełny 28.11) | 🔍 Inspektor (niedziela), 🔧 Mechanik (sobota) | 29.11.2026
- Pozostałe nowe skille z 29.11 (animate, apple-design, diagram-design, humanizer) – humanizer już w zespol.md; animate/apple-design/diagram-design bez realnego zadania przy zamrożonych formatach – nie przydzielone (zasada „mało, ale najlepsze”).
- WebSearch 29.11 (Freqtrade, Instagram Reels): brak nowego darmowego narzędzia z realnym zyskiem – 0 propozycji DO RAPORTU w tym tygodniu.

## Przegląd Nauczyciela 06.12.2026 (nazwa | do czego | komu | od kiedy)
- skill drawdown-circuit-breaker (serwer, Aktualizator 1.12, lokalny, nie handluje) | wzór „bezpiecznika” – policzenie reguły zawieszenia wariantu (PF<0,8 po ≥20 tr) i serii strat Hexa/Turbo na historii | 🔧 Mechanik (L14, L5) | 06.12.2026
- skill pre-trade-discipline-gate (serwer, Aktualizator 1.12, lokalny) | rejestr zasad + raport przestrzegania – transakcje szefa zgodne/niezgodne z POC i „bez wejść ±30 min od NFP/CPI/FOMC” | 📊 Analityk (L9) | 06.12.2026
- skillspector (C:\Hexa\narzedzia\skillspector\.venv, Zwiadowca skilli 6.12, lokalny) | statyczny skan każdego nowego skilla przed „ok” | 🔍 Inspektor | 06.12.2026
- Pozostałe nowe z 1.12/6.12 (crypto-regime-analyzer, playwright-cli, web-design-guidelines, social, hallmark, youtube-seo) – bez realnego zadania przy zamrożonych formatach i wstrzymanym YT; nie przydzielone.
- PROPOZYCJA (DO RAPORTU): wbudowany asystent AI Instagrama do analizy Reelsów (IG, od 10.2026, w aplikacji, bez instalacji i kosztów) | szef raz w tygodniu pyta go o Diary 18:00 w teście 3 – druga opinia do werdyktu Laboratorium 13.12 | 🎬 Reżyser, 🧪 Laboratorium | koszt 0 (tylko aplikacja szefa). Źródło: petapixel.com 01.10.2026.
- WebSearch 06.12 (Freqtrade): brak nowego wydania z realnym zyskiem dla Kelt1h/Ema4h – 0 propozycji.

## Przegląd Nauczyciela 13.12.2026 (nazwa | do czego | komu | od kiedy)
- skill claude-tag-data-viz:graphing (w sesji, darmowy, lokalny PNG/SVG) | wykres z prawdziwych danych jako scena 1080×1920, gdy FLUX.2 pada (pula Cloudflare wyczerpana 7.12, 9.12, 11.12) | 🎬 Reżyser (Raport 18), 🧪 Laboratorium treści (test „wykres w 0–3 s” z kolejki) | 13.12.2026
- Crypto_com get_candlestick / get_ticker (konektor, publiczne dane, bez konta) | zapasowe świece 1h/D1 krypto do rozliczania okazji, gdy Twelve_Data 503 (10.12) | 🔭 Zwiadowca | 13.12.2026
- Alpha_Vantage GOLD_SILVER_SPOT / GOLD_SILVER_HISTORY (konektor, plan darmowy z limitem) | srebro XAG, którego plan Twelve Data nie daje | 🔭 Zwiadowca | 13.12.2026
- Pozostałe nowe w sesji (OpusClip, Descript, Picsart, Orshot, Postiz, TradeOS, crypto-spot-futures-analyzer, Bright Data, Tavily) – płatne/konto albo dublują obecne narzędzia przy zamrożonych formatach i odchudzonym składzie; nie przydzielone (zasada „mało, ale najlepsze”). tradingcalc / fxmacrodata – skille bez podłączonego konektora, nieużywalne.
- WebSearch 13.12 (Instagram Reels, Freqtrade): brak nowego darmowego narzędzia z realnym zyskiem (Freqtrade/Kraken wyłączony 11.12) – 0 propozycji DO RAPORTU.

## Przegląd Nauczyciela 20.12.2026 (nazwa | do czego | komu | od kiedy)
- Metoda MT5 /skipupdate (dokumentacja MT5 Live Update + forum MQL5 519376, bez instalacji) | start terminali bez stosowania pobranej aktualizacji – przyczyna Z082/Z089 | 🔧 Mechanik | 20.12.2026 (wdrożenie po „wdróż”)
- Nowe w sesji (Bird, Calendly, Miro, MyChatBot, Wispr Flow, Zillow, TradingFlow – opcje USA, Windsor_ai_for_Social_Media – dubel obecnego Windsor IG, a1-gallery, modern-web-guidance) – bez realnego zadania dla odchudzonego składu albo płatne/konto; nie przydzielone (zasada „mało, ale najlepsze”).
- WebSearch 20.12 (Instagram Reels, MT5): asystent AI Instagrama/Edits do analizy Reelsów – już zaproponowany 6.12, bez nowej propozycji; 0 propozycji DO RAPORTU w tym tygodniu.


## Przegląd Nauczyciela 27.12.2026 (nazwa | do czego | komu | od kiedy)
- Brak nowych darmowych umiejętności/konektorów z realnym zadaniem dla obecnego składu – lista sesji bez zmian względem 20.12 (nowe w niej konektory: płatne/konto albo dublują Windsor/Metricool/CoinGecko); nie przydzielone (zasada „mało, ale najlepsze”).
- Metoda (bez instalacji): czytanie serwera zbiorczo (jedno wywołanie PowerShell `Get-Content -Tail` / read_multiple_files) – oszczędza limit Desktop Commandera (80% zużyte 24.12) | 🔧 Mechanik (L20), 🔍 Inspektor | 27.12.2026
- WebSearch 27.12 (Instagram Reels, MT5 Live Update): wątek MQL5 457195 „Disabling MT5 liveupdates” potwierdza /skipupdate (już w L18 Mechanika, czeka na „wdróż” Z089/Z094); nowości IG bez darmowego narzędzia z realnym zyskiem – 0 propozycji DO RAPORTU.
- Openverse (WordPress, MIT) | zdjęcia i dźwięki z otwartą licencją (CC0/PDM/CC BY) z podpisem autora; skrypt `C:\Hexa\narzedzia\openverse.py` (uruchamiać na serwerze) | Reżyser, karuzela 10:00, film 18:00 | ✅ DZIAŁA 1.01.2027
- Earshot (MIT) | efekty dźwiękowe z opisu słowami, CPU; gotowe w tools/szablon2027/sfx | film 18:00 | ✅ DZIAŁA 1.01.2027
