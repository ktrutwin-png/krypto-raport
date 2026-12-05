# Skille zespołu (serwer = główna siedziba)

Wszystkie leżą na serwerze w `C:\Users\Administrator\.claude\skills\<nazwa>\SKILL.md` (kopie także na laptopie).
Agent w chmurze: zanim zacznie zadanie z listy niżej, czyta odpowiedni `SKILL.md` przez Remote_Desktop_Commander → read_file (deviceId 0b708a8f-66a5-4eeb-8a28-ac5878aae932). Czytaj tylko ten skill, którego potrzebujesz.

## Trading – boty, backtesty, sygnały (Mózg, Mechanik, Analityk, Inspektor)
- Nowa strategia / zmiana bota → `backtest-expert` + `backtesting-frameworks` (uczciwy test, out-of-sample, koszty, stress-test). Zmiana bota dalej tylko po „wdróż” szefa.
- Strategia stoi w miejscu → `strategy-pivot-designer`.
- Ocena wyników tygodnia/miesiąca → `trade-performance-coach`.
- Analiza wykresu (złoto, srebro, krypto, indeksy) → `technical-analyst`; kondycja rynku krypto → `crypto-regime-analyzer`.
- Ryzyko: obsunięcie konta → `drawdown-circuit-breaker`; zanim padnie ręczna transakcja szefa (Panel Szefa) → `pre-trade-discipline-gate` (bez planu / za duża / „odegranie się”).
- Bezpieczeństwo agentów handlujących → `llm-trading-agent-security`.
- (11.11) Z pakietu day-trader-skill: `trader-timemachine` (zanim padnie nowa strategia/setup: 10 000 symulacji sesji + każdy wcześniejszy raz, gdy setup wystąpił – uczciwe szanse), `trader-risk` (limity dzienne, max strata), `trader-exit` (stop i cel ustalone PRZED wejściem), `trader-budget` (wielkość pozycji do budżetu), `trader-scanner` i `trader-news` (akcje USA – dla IB Skanera i Zwiadowcy). Dane: Yahoo/SEC/Nasdaq (darmowe). `trader-broker` NIE jest zainstalowany – żaden skill nie składa zleceń.
- (11.11, z najlepszych repo na GitHubie) Test i walidacja: `walk-forward-validation` (czy strategia działa poza danymi, na których ją ustawiono – obowiązkowo przed każdą zmianą bota), `vectorbt-expert` (szybkie backtesty w Pythonie, wiele wariantów naraz), `slippage-modeling` (realne koszty wejścia/wyjścia). Rynek: `regime-detection` (trend/konsolidacja/zmienność – kiedy bot ma pauzować), `volatility-modeling` (ATR, GARCH – stop i wielkość pozycji do zmienności), `correlation-analysis` (złoto vs dolar vs BTC – czy boty nie grają tego samego), `mean-reversion`. Ryzyko: `risk-management`, `kelly-criterion` (górna granica wielkości pozycji – stosować ułamek, nigdy pełne Kelly), `exit-strategies`. Dziennik: `trade-journal` (dla Analityka i książki szefa). Newsy: `market-news-analyst`, `scenario-analyzer` (co jeśli – Fed, CPI, wojna). Treści: `data-quality-checker` – Reżyser sprawdza nim liczby w opisach i raportach przed publikacją (np. ETF vs kontrakt, złe skale cen). MT5: `mql-developer` – Mechanik przy wskaźnikach/EA w MQL5.
- (11.11) Narzędzia Python na serwerze, osobne środowisko `C:\Hexa\quant\.venv` (nie rusza Pythona botów): **vectorbt** (backtesty wielu wariantów naraz) + **quantstats** (raport HTML: Sharpe, obsunięcia, miesięczna mapa). Przykład i test: `C:\Hexa\quant\test_narzedzi.py` (dane MT5 tylko do odczytu). Analityk – raport miesięczny wyników botów przez quantstats; Mechanik/Inspektor – test każdej zmiany: wybór parametrów na 1. połowie danych, sprawdzenie na 2. i porównanie z „kup i trzymaj”. Test 11.11 na złocie D1: MA45/60 trzyma Sharpe poza próbą (0,98 → 0,91), ale zarabia mniej niż samo trzymanie złota (+83,6% vs +116,7%) – strategia musi bić „kup i trzymaj”, inaczej nie ma sensu.
- Skille dają wiedzę i procedury – same niczego nie handlują. Zasady stałe: tylko DEMO/paper, nie ruszać pozycji ręcznych (magic 0).

## Grafika 3D (Reżyser, agent strony)
- threejs-* (13) + `3d-metal-material`, `3d-sky-rays`, `3d-high-resolution-textures`, `3d-retina-resolution` → szczegóły w `tools/okladki/STYL.md` i szablon `tools/3d/`.

## Wideo (Reżyser, Social Media)
- Nasz własny silnik: `tools/kino/kino.py` + sceny 3D `tools/3d/` (podstawa każdego filmu, rozkaz R14).
- `hyperframes` + `hyperframes-cli` (11.11, HeyGen, Apache-2.0) – HTML → MP4 klatka po klatce: animowane wykresy, mapy, napisy, plansze tytułowe. Użyj, gdy potrzebny element, którego kino nie ma (np. animowany wykres słupkowy, mapa z liczbami, napisy słowo po słowie). Telemetria wyłączona (`npx hyperframes telemetry disable`); NIE uruchamiaj `npx hyperframes events` (to beacon telemetrii ze skilla – pomijamy). Tylko darmowe funkcje, bez planu Pro.
- `lemo-opuscar` (11.11) – biblioteka 66 stylów filmowych robionych w kodzie (np. caption-news, briefing-board, countdown, blueprint, „Evidence Films” z liczbami ze źródłami). Inspiracja, gdy Weekly albo specjalny film ma mieć inny charakter; zasada świeżych grafik dalej obowiązuje.

## Grafika – narzędzia open source (11.11, wybrane z najlepszych repo GitHub)
- `bang-motion` (skill, MIT) – motion design: openery, kinetic typography, explainery jako jeden index.html; render przez hyperframes/Playwright.
- `rembg` (MIT, CPU) – wycinanie tła z obrazów do okładek i miniatur: `C:\Hexa\grafika\.venv\Scripts\rembg.exe i wejscie.jpg wyjscie.png`.
- TradingView **Lightweight Charts** (Apache-2.0) – na stronie duży wykres 30 dni (BTC/złoto/ETH); zostaw logo TradingView (wymóg licencji).
- Sceny 3D: filmowe wykończenie (winieta, ziarno, lekka aberracja) – domyślnie włączone, `"czysto": 1` wyłącza.
- Odrzucone: ComfyUI/Stable Diffusion (potrzebują karty graficznej, serwer jej nie ma), Remotion (licencja firmowa – POPRAWKA 16.11.2026: darmowa dla osób prywatnych i firm do 3 osób, więc nas obejmuje → przyjęte), Upscayl (AGPL), Vanta/Theatre (porzucone).

## Strona i design (agent strony, Reżyser – okładki/miniatury)
- `design-taste-frontend` (taste-skill) – kierunek artystyczny zamiast „generycznej strony AI”, referencje, sprawdzenie w przeglądarce.
- `impeccable` – słownik designu: polish/bolder, krytyka i audyt, wyłapuje AI-slop przed publikacją. Każda zmiana strony przechodzi audyt impeccable.
- `playwright-cli` – zrzuty ekranu i sprawdzanie strony w przeglądarce (narzędzie `playwright-cli` zainstalowane globalnie na serwerze).
- `img2threejs` – z obrazka referencyjnego model 3D w three.js (np. moneta, sztabka, logo) – łączyć z `3d-metal-material`.
- `ui-ux-pro-max` (11.11) – wiedza o układzie, paletach (192), parach fontów (74), dostępności i 120 zasadach UX; pytaj go przy każdej zmianie wyglądu strony/ORB/Hexy. `banner-design` – rozmiary i układy banerów, miniatur YT, okładek.
- Biblioteka DESIGN.md znanych marek: `C:\Hexa\design-md\` (awesome-design-md) – wzorce układu/typografii; nie kopiujemy logo ani nazw marek.

## Nauka i jakość pracy (11.11, wszyscy agenci – rozkaz R16)
- `self-improvement` (pskoett/pskoett-ai-skills, ★330) – zapis błędów, poprawek szefa i braków do `reports/nauka/` (format w `reports/nauka/README.md`).
- `learning-aggregator` – Inspektor w niedzielę: grupuje wpisy, liczy powtórzenia, wzorce ≥3 → propozycja zasady.
- `eval-creator` – z wypromowanej zasady robi test w `reports/nauka/TESTY.md`; Inspektor sprawdza co tydzień, czy zasada dalej trzyma.
- `verification-before-completion` (obra/superpowers, ★316k, MIT) – żadnego „gotowe” bez dowodu (klatki filmu, kod wyjścia, zrzut strony).
- `systematic-debugging` (superpowers) – przy błędzie: najpierw przyczyna, potem poprawka (Mechanik, Opiekun, Mózg).
- `writing-skills` (superpowers) – Mózg pisze i testuje nowe własne skille dla agentów (test na agencie przed i po).
- Odrzucone: `self-improving-agent` (wersja tylko dla OpenClaw), `verify-gate`/`skill-tester` (pod cudze repo z kodem), hooki automatyczne (niepotrzebne – zapis robi agent).

## Kolejka do instalacji (Zwiadowca skilli 15.11 – serwer był offline, wstępny przegląd zrobiony w chmurze)
Instalować w następnym przebiegu po końcowym przeglądzie na serwerze (C:\Hexa\przeglad\<repo>), pojedynczo przez `-s <skill>`, bez pluginów i hooków:
- `AgriciDaniel/claude-seo` (★29k, MIT, aktualizacja 14.11) – skille `seo-audit`, `seo-technical`, `seo-geo`, `seo-schema`, `seo-page` dla agenta strony (audyt SEO + widoczność w ChatGPT/Perplexity). Rdzeń bez telemetrii i bez kluczy; NIE instalować wersji plugin (ma hook PostToolUse na Edit/Write) ani rozszerzeń płatnych (DataForSEO, Ahrefs, SE Ranking, Firecrawl).
- `coreyhaines31/marketingskills` (★60k, MIT, 11.11) – `social`, `copywriting`, `content-strategy`, `video` dla Reżysera/Social Media (Instagram/YouTube). Bez hooków; `tools/clis/*` wymagają płatnych kluczy – pomijamy.
- Do oceny: `tt-a1i/archify` (★96k, Apache-2.0) – interaktywne diagramy z planu/kodu (strona /brain/, wyjaśnienia dla szefa).
- Odrzucone: OpenMontage (AGPL-3.0), alpaca-skills / hypergrok-trading-desk / roman-rr/trading-skills (składanie zleceń lub sygnały na żywo), aiskillstore/marketplace (brak licencji).

## 22.11.2026 – Zwiadowca skilli (zainstalowane na serwerze, laptop offline – do doinstalowania)
Przegląd w C:\Hexa\przeglad\<repo> (commity niżej): czysty tekst + lokalne skrypty, bez wysyłek, kluczy i hooków Claude. Instalacja pojedynczo `npx skills add <repo> -s <skill> -g`, log C:\Hexa\narzedzia\skille_20261122.log.
- **Wideo (Reżyser, Social Media)** – `remotion-dev/skills` (oficjalne, ★7,7k, 6f55706): `remotion-best-practices` (zbiorczy: animacje, napisy, mapy, 3D, multimedia), `remotion-captions` (napisy słowo po słowie z SRT/transkrypcji), `remotion-render` (render CLI, przezroczyste wideo). Zasada: mamy darmową licencję (≤3 osoby) – NIE podawać `--license-key`; testy z `--is-production=false`. Moduł map 3D wymaga płatnego klucza Google/MapTiler – pomijamy.
- **Strona (agent strony, ORB)** – `motionsites-web-builder` (Motionsites-AI/claude-skill, ★2,4k, faa30d5): kinowe hero i strony, 58 sprawdzonych technik (scroll, WebGL, typografia w ruchu), pętla zrzut→ocena→poprawki (`scripts/shoot.py` – tylko lokalny Chrome headless). Media © MotionSites: wolno używać na naszych stronach, nie kopiować do repo ani nie odsprzedawać.
- **Instagram (Social Media, Reżyser)** – `ig-reel` (26 formuł hooka mówionego + ekranowego, `hookscore.py` ocenia hook lokalnie) i `ig-caption` (pierwsza linia przed „więcej”, `caption.py`) z Jakeschincariol/instagram-agent-skill (★8k, MIT, d03c56b). Uzupełnia viral-instagram-reels; reszta ig-* – w razie potrzeby.
- **Teksty (Pisarz, Social Media, Reżyser)** – `copywriting` (lista „AI-tells” do usuwania, ramy tekstów) i `social` (platformy, karuzele, short-form, limity znaków) z coreyhaines31/marketingskills (★62k, MIT, 5b2b400). Folder `tools/clis` (płatne klucze) nie instalowany.
- Kolejka na następny tydzień: `blader/humanizer` (★72k, MIT – porównać z no-ai-slop, wziąć lepszy), `emilkowalski/skills` (★59k, MIT – animacje UI: animate, improve-animations, apple-design – dla strony/ORB), `tt-a1i/archify` (★99k, Apache-2.0 – diagramy dla /brain/), `cathrynlavery/diagram-design` (★70k, MIT).
- Odrzucone 22.11: `AgriciDaniel/claude-seo` (skille wołają skrypty `${CLAUDE_PLUGIN_ROOT}` – działają tylko jako plugin, a plugin ma hooks.json; SEO mamy w chmurze przez searchfit-seo), skille tradingowe z GitHuba (Krexa, mphinance itd. – mało gwiazdek lub paper/live trading), SnailSploit/Claude-Red i Claude-OSINT (ofensywne), Illyism/seo-skills (brak licencji).

## 29.11.2026 – Zwiadowca skilli (zainstalowane na serwerze)
Przegląd w C:\Hexa\przeglad\<repo> (commity niżej): czysty tekst (+ lokalne skrypty Pythona w diagram-design), bez telemetrii, kluczy i hooków Claude; instalacja pojedynczo `npx skills add <repo> -s <skill> -a claude-code -g`, log C:\Hexa\narzedzia\skille_20261129.log.
- **Animacje UI (agent strony, ORB, Reżyser – plansze HTML)** – z `emilkowalski/skills` (★61k, MIT, 64eb3de; autor Sonner/Vaul): `animate` (dokładne krzywe, czasy, sprężyny – bez zgadywania wartości), `improve-animations` (audyt ruchu na stronie: zła krzywa, animacja przy częstych akcjach, gubione klatki), `review-animations` (przegląd zmian w animacjach przed publikacją), `apple-design` (zasady interfejsu w stylu Apple: hierarchia, ruch, materiały). Łączyć z `impeccable` (audyt) i `ui-ux-pro-max`.
- **Diagramy (Mózg – /brain/, wyjaśnienia dla szefa; Reżyser – plansze „jak to działa”)** – `diagram-design` (cathrynlavery/diagram-design, ★75k, MIT, d74d8c2): 52 typy (architektura, przepływ, sekwencja, oś czasu, ER…), czysty HTML + SVG, bez Mermaid. Sprawdzenie lokalne: `python scripts/self_check.py <plik>` i `verify_geometry.py`. Jedyny ruch sieciowy: link do Google Fonts w wygenerowanym HTML (self_check.py ma opcję, by odrzucać także ten link – wtedy fonty systemowe).
- **Teksty (Reżyser, Raporty, Reel, Karuzela)** – `humanizer` (blader/humanizer, ★75k, MIT, a32f244) – kopia już była w repo `.claude/skills/humanizer` (25.11); teraz także na serwerze, żeby agenci serwerowi mieli to samo. Uwaga: `no-ai-slop` zostaje – humanizer do opisów/lektora, no-ai-slop do dłuższych tekstów (książka).
- Odrzucone 29.11: `tt-a1i/archify` (★101k – `finalize` przy każdym diagramie sprawdza aktualizacje w sieci, 300 KB zminifikowanego kodu trudnego do przeglądu; to samo zadanie robi diagram-design), `Vincentwei1021/video-shotcraft` (★23k – dubluje Remotion/KINO, SKILL głównie po chińsku, moduł publikacji wymaga płatnego klucza Upload-Post, pobieranie SFX z sieci), skille tradingowe z GitHuba (Krexa, mphinance, reddygopalkrishna itd. – mało ★ albo paper/live trading), `SnailSploit/Claude-Red`, `Claude-OSINT` (ofensywne), `kaomei/stickman-video-director` (nie nasz styl).

## 06.12.2026 – Zwiadowca skilli (zainstalowane na serwerze)
Przegląd w C:\Hexa\przeglad\<repo> (log C:\Hexa\przeglad\zwiad_20261206.log), instalacja pojedynczo `npx skills add <repo> -s <skill> -a claude-code -g -y`, log C:\Hexa\narzedzia\skille_20261206.log.
- **Strona (agent strony, ORB, Reżyser – plansze HTML)** – `hallmark` (Nutlope/hallmark, ★67k, MIT, 04977e1): twarda „podłoga” przeciw wyglądowi „z AI” (16 zasad: tokeny kolorów/fontów, focus, reduced-motion, brak wymyślonych liczb i opinii, hero mieści się w 1280×800), 50+ motywów i 21 układów stron, lokalny lint `node <skill>/scripts/sloplint.mjs <plik> --render` (FAIL = poprawić). Tryby `/hallmark audit <ścieżka>` i `redesign`. ZASADY: NIE uruchamiać `scripts/install-hook.mjs` (hook PostToolUse), NIE ustawiać `TOGETHER_API_KEY` (płatne generowanie obrazków – krok „comp” wtedy się nie odpala). Uzupełnia impeccable (którego aktualizację 01.12 odrzucono) – patrz propozycja w dzienniku.
- **YouTube (Reżyser, Social Media)** – `youtube-seo` (Illyism/seo-skills, ★2,3k, MIT, 8611e46): z transkrypcji/SRT filmu 2 tytuły, opis z rozdziałami `00:00` pod wyszukiwanie (Key Moments), post zapowiadający i JSON-LD `VideoObject` do strony. Sam tekst, bez skryptów. Transkrypcję bierzemy z naszego SRT (remotion-captions/whisper) – polecanego tam Scribiz MCP i XOutlier NIE używamy. Uwaga: skills.sh/Snyk ocenia całe repo seo-skills jako „Critical” (inne skille mają skrypty curl i płatne API) – wzięty wyłącznie ten jeden plik SKILL.md, przejrzany ręcznie.
- **Bezpieczeństwo skilli (Zwiadowca, Inspektor, Strażnik)** – `skill-inspector` (NVIDIA/SkillSpector, ★29k, Apache-2.0, 9af0123) + CLI `skillspector` 2.13.8 w osobnym venv `C:\Hexa\narzedzia\skillspector\.venv`. Od teraz krok 3 przeglądu: `C:\Hexa\narzedzia\skillspector\.venv\Scripts\skillspector.exe scan <folder skilla> --no-llm` (tylko analiza statyczna, bez kluczy i wysyłek; trybu LLM nie włączamy). Wynik liczbowy to wskazówka – decyzja dalej po przeczytaniu SKILL.md i skryptów. Uwaga: duże skille skanuje kilka minut – uruchamiać jako .ps1 w tle z logiem i pełny raport zapisywać `--output`/do pliku. Test 06.12: youtube-seo – wszystkie analizatory „completed”, brak skryptów; hallmark (860 plików) – YARA „completed”, wzorce statyczne „degraded” (limit czasu przy dużym skillu) → przegląd ręczny wystarczył (sieć tylko w opcjonalnym imagegen/photos, hook tylko na żądanie).
- Odrzucone 06.12: `TubeLabHQ/youtube-research-skills` (★466 – wszystko przez płatne TubeLab MCP), `rcosteira79/android-skills` (★185 – mało gwiazdek, Kotlin/Compose/KMP, ORB ma kod w Javie), pozostałe skille `Illyism/seo-skills` (Ahrefs/DataForSEO – płatne klucze; SEO strony mamy w searchfit-seo), skille Telegram/PowerShell/MQL5 z GitHuba (≤55★ – za mało sprawdzone), `elementalsouls/Claude-BugHunter` i `zhaoxuya520/reverse-skill` (ofensywne – nie nasza dziedzina).

## Ogólne
- `no-ai-slop` – teksty (opisy, książka, skrypty lektora), `unlazy` – duże zadania z bramkami, `find-skills` – szukanie nowych skilli (instalujemy tylko sprawdzone: najpierw serwer, potem laptop).

## Gwiazdki na GitHubie (szef 11.11: „jeśli działa zajebiście – daj im gwiazdki”)
Zasada: repo dostaje gwiazdkę od szefa dopiero, gdy jego skill/narzędzie działa u nas dobrze co najmniej 2 tygodnie (bez błędów w reports/nauka, realnie używany). Zwiadowca skilli co tydzień dopisuje tu kandydatów; Mózg daje szefowi listę linków (kliknięcie ★ zajmuje sekundę – my nie mamy tokenu do jego konta GitHub).
| repo | używane od | stan | gwiazdka |
|---|---|---|---|
| obra/superpowers | 11.11.2026 | test | – |
| pskoett/pskoett-ai-skills | 11.11.2026 | test | – |
| heygen-com/hyperframes | 11.11.2026 | test | – |
| nextlevelbuilder/ui-ux-pro-max-skill | 11.11.2026 | test | – |
| mrdoob/three.js | 11.11.2026 | działa (sceny 3D) | do dania 25.11 |
| Nutlope/hallmark | 06.12.2026 | test | – |
| NVIDIA/SkillSpector | 06.12.2026 | test | – |
- Odłożone (16.11.2026): ethanplusai/sellbird (~5,7k ★) – automat cold-mail B2B; przyda się dopiero na etapie sprzedaży usług; uwaga RODO/NL. Zasada szefa: mało ale najlepsze.

- Do instalacji (16.11.2026, znalezione przez szefa, przegląd bezpieczeństwa OK na serwerze w C:\Hexa\przeglad – brak sieci, kluczy, hooków):
  - `Jakeschincariol/instagram-agent-skill` (★6,6k, MIT) – 13 skilli /ig-reel, /ig-caption, /ig-plan, /ig-audit, /ig-human… dla Social Media/Reżysera.
  - `remotion-dev/skills` (oficjalne) – remotion-best-practices, -create, -render, -captions, -multimedia, -docs, -license: filmowe napisy i animacje zamiast „tandetnych” (decyzja szefa 16.11).
  - `Remocn/remocn` (★1,7k, MIT) – gotowe animacje/przejścia do Remotion.
  - `Motionsites-AI/claude-skill` (★2,1k; instrukcje MIT, przykłady i media © MotionSites – wolno używać do budowy stron, nie wolno odsprzedawać) – skill motionsites-web-builder: kinowe strony i hero (spec z prawdziwymi wartościami, media, pętla screenshot→ocena→poprawki przez scripts/shoot.py, Playwright). Dla agenta strony (erlgrey83-crypto-freaq) i ORB; zastępuje zgadywanie przy „wow” stronach. Przegląd 16.11: shoot.py robi tylko lokalne zrzuty, bez kluczy i wysyłek. (Szef 16.11, Reels thedigitalkinggg.)
  - `DeusData/codebase-memory-mcp` (MIT, jeden plik wykonywalny, Windows OK, zero telemetrii i ruchu sieciowego, bez klucza API) – lokalny graf wiedzy kodu jako serwer MCP: kto wywołuje co, zależności, skutki zmian; typy dla Javy i Pythona. TEST na serwerze na kodzie ORB (C:\Hexa\orb\orb-src) + krypto-raport. Opcjonalnego CBM Lens (model z Hugging Face) nie włączać. Zostaje, jeśli przyspieszy poprawki ORB. (Szef 16.11, Reel valeridoesai.)
  - Odrzucone 16.11: `trailhq/Trail-Code` (dawniej Graft) – to samo zadanie co codebase-memory-mcp, ale z telemetrią i opcją chmury; bierzemy jedno narzędzie do mapy kodu, lżejsze i w pełni lokalne.
  - `calesthio/OpenMontage` (AGPLv3 – do użytku wewnętrznego OK, nie udostępniać jako usługi) – agentowe studio wideo: koncepcje → storyboard z akceptacją i kosztem PRZED generowaniem → Remotion/HyperFrames/FFmpeg, self-review (ffprobe, klatki, audio). Dubluje częściowo nasz KINO + Remotion/HyperFrames/piper/ElevenLabs → TEST dopiero PO premierze odc. 1 (21.11), na jednym Reelu albo odc. 2; jeśli lepsze od KINO – zastępuje część naszego łańcucha zamiast dokładać. Klucze tylko darmowe (Pexels/Pixabay) + nasz ElevenLabs z puli Lektor. (Szef 16.11, Reel valeridoesai.)
  - `msitarzewski/agency-agents` (MIT, 330 person agentów) – NIE instalujemy całości; 4 wzorce skopiowane do `reports/wzorce/agency-agents/` (Pisarz, Reżyser ×2, Inspektor). Działa od 16.11 – gwiazdka, jeśli poprawi jakość.
  - Kopiowanie do C:\Users\Administrator\.claude\skills z sesji Mózgu zablokowane przez zabezpieczenia → instaluje Zwiadowca skilli w swoim przebiegu (`npx skills add`).

## 17.11.2026 – lista „60 repo GitHub” (hexsecteam, propozycja szefa)
- Wzięte: **aquasecurity/trivy** v0.76.2 (skaner podatności; serwer C:\Hexa\narzedzia\trivy, suma SHA256 sprawdzona). Pierwszy skan bibliotek Pythona (boty 79, Freqtrade 83, system 45, ktrut 45 pakietów): **0 podatności HIGH/CRITICAL**. Skan: C:\Hexa\narzedzia\trivy_skan3.ps1 (listy pip freeze → trivy fs). Dla Strażnika/Inspektora: powtarzać raz w miesiącu.
- Wzięte jako wiedza: **OWASP/CheatSheetSeries** (zabezpieczenia strony i serwera – dla Strażnika/Inspektora).
- Odrzucone: pozostałe 58 – narzędzia ofensywne (exploity, łamanie haseł, Wi-Fi phishing, malware), OSINT do śledzenia ludzi; nie nasza dziedzina, ryzyko i konflikty z Defenderem na serwerze botów.
- Odłożone: HKUDS/CLI-Anything (sterowanie programami typu Shotcut/Blender) – wrócić, gdy montaż odcinków Hexy będzie wymagał prawdziwego programu montażowego.

## 18.11.2026 – Projektant: wózek KenT (smart)
Gotowego skilla „projektowanie inteligentnego wózka dziecięcego” nie ma – złożony z 3 sprawdzonych + 1 własnego (serwer, C:\Users\Administrator\.claude\skills):
- **kent-smart-stroller** (nasz) – 6 filtrów: EN 1888 + uwaga, że norma wyklucza wózki z napędem (gąsienice = dodatkowo ocena ryzyka maszyny), „dwa mózgi” (bezpieczeństwo bez AI + Hexa), czujniki kabiny (CO₂/temperatura pod kopułą), prywatność danych dziecka, mapa certyfikacji UE/USA (do weryfikacji), koszt/DFM. Dokumenty poufne w C:\Hexa\kent\.
- **designing-hardware-products** + **hardware-kernel** (telagod/code-abyss, MIT, commit 2544577) – elektronika ESP32, PCB KiCad, firmware, aplikacja na telefon.
- **hardware-prd** (mohitagw15856/pm-claude-skills, MIT, commit c4679f9) – dokument wymagań: koszt BOM, certyfikaty, niezawodność, etapy EVT/DVT/PVT.
Treść przejrzana przed instalacją (brak pobierania z sieci, kluczy, poleceń usuwania).

## Wersje skilli – Aktualizator (ostatni przegląd 01.12.2026, następny 1. dzień miesiąca)
Źródło prawdy o wersjach: `C:\Users\Administrator\.agents\.skill-lock.json` (hash folderu skilla). Przegląd zmian: `C:\Hexa\przeglad\upd_20261201\diff_<skill>.txt`, logi `C:\Hexa\narzedzia\aktualizator_*_20261201.log`. Kopie starych wersji: `<skill>_bak_20261201` obok skilla (w kopii SKILL.md → SKILL.md.bak, żeby nie ładował się podwójnie).
| skill / repo | wersja (commit) | stan 01.12.2026 |
|---|---|---|
| crypto-regime-analyzer, drawdown-circuit-breaker, pre-trade-discipline-gate, strategy-pivot-designer, trade-performance-coach, market-news-analyst, data-quality-checker (tradermonty) | 7dbb808 (30.11) | zaktualizowane 01.12 |
| technical-analyst, backtest-expert, scenario-analyzer (tradermonty) | instalacja 11.11 | technical-analyst ODRZUCONY (nowa wersja wymaga klucza FMP); pozostałe bez zmian |
| pre-trade-discipline-gate – nowość | 7dbb808 | rejestr zatwierdzonych zasad (`manage_approved_rules.py`), miesięczny raport przestrzegania, 14-dniowy eksperyment z zasadą – przydatne do Panelu Szefa i trade-performance-coach; wszystko lokalnie, bez zleceń |
| walk-forward-validation … slippage-modeling (agiprolabs, 10 skilli) | 981e1d7 (03.09) | bez zmian |
| trader-* (Jakeschincariol/day-trader-skill, pakiet 11) | 3d0f4ef (20.10) | bez zmian |
| vectorbt-expert 05d9e8b, mql-developer 3b5e358, backtesting-frameworks (wshobson c96b5f6), llm-trading-agent-security (ecc 4adeee6) | – | bez zmian |
| playwright-cli | bca79d3 (30.11) | zaktualizowane 01.12 |
| ui-ux-pro-max | 8dcc92c (30.11) | zaktualizowane 01.12 (tokeny DTCG/CSS, preview) ; banner-design bez zmian |
| web-design-guidelines | 5a37a63 (20.11) | zaktualizowane 01.12 (wytyczne lokalnie, bez pobierania) |
| diagram-design | c2ca51d (01.12) | zaktualizowane 01.12 (lokalny serwer MCP do podglądu – opcjonalny) |
| remotion-best-practices / -captions / -render | 10b5cd0 (30.11) | zaktualizowane 01.12; dalej bez `--license-key` |
| lemo-opuscar | 439b98a (26.11) | zaktualizowane 01.12 |
| social (marketingskills) | 2bf95ed (26.11) | zaktualizowane 01.12; copywriting bez zmian |
| impeccable | instalacja 11.11 (e92e2e7) | ODRZUCONE 01.12 – nowa wersja: pobieranie silnika z sieci co sesję + auto-hooki |
| hyperframes, hyperframes-cli | instalacja 11.11 | ODRZUCONE 01.12 – „usage beacon” + automatyczne feedbacki (telemetria); zostaje stara wersja z wyłączoną telemetrią |
| motionsites-web-builder | faa30d5 | ODŁOŻONE – a57e6d2 to przebudowa z nowymi hostami mediów; pełny przegląd w styczniu |
| pozostałe (threejs, 3d-*, superpowers, pskoett, vyral, trailofbits, emilkowalski, ig-*, no-ai-slop, unlazy, humanizer, bang-motion, img2threejs, taste-skill, find-skills) | – | bez zmian |
Python botów (nie aktualizujemy bez zgody szefa): MetaTrader5, ccxt, ib_insync – brak nowych wersji; trivy 01.12: 0 HIGH/CRITICAL.

## Mapa kodu – graphify (szef 3.12.2026: „myślałem, że to już dawno używane – może stąd czasem te błędy”)
- Na serwerze: `C:\Program Files\Python312\Scripts\graphify.exe`. Mapa repo (tylko kod, bez LLM, za darmo): `C:\Hexa\mapa\graphify-out\graph.json` – 4062 węzły, 7393 powiązania (3.12.2026).
- ZANIM zmienisz cokolwiek w tools/ albo bot/: najpierw zapytaj mapę, zamiast czytać pliki na ślepo:
  `cd /d C:\Hexa\mapa && graphify query "<czego szukasz>" --budget 800` · `graphify explain "<funkcja/plik>"` · `graphify affected "<plik>"` (co się zepsuje, jeśli to zmienię).
- Odświeżenie mapy po większych zmianach (Inspektor w niedzielę, ~3 min): `graphify extract C:\Hexa\roj_repo --code-only --out C:\Hexa\mapa`.
- Dokumenty .md nie są w mapie (wymagałyby płatnego API) – zasady dalej czytamy z README.
