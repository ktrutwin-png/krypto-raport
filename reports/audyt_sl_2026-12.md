# Audyt stop-lossow - 24.12.2026 (odczyt kodu na serwerze, nic nie zmieniane)
| Bot | SL u brokera od wejscia | Trailing / break-even | Co zostaje bez opieki, gdy serwer padnie |
|---|---|---|---|
| Hexa, Turbo (hexa_runtime.open_trade) | TAK - sl i tp w tym samym zleceniu; bez SL zlecenie nie wychodzi | zmienia SL u brokera (TRADE_ACTION_SLTP); poszerzenie lub zdjecie SL zablokowane w send_demo | SL zostaje na ostatnim poziomie; WYJATEK: SL poszerzony na przerwe dzienna (rollover) wraca dopiero, gdy bot dziala |
| Panel szefa + Fox/AUTO + JOKER (panel_tg.otworz) | TAK - sl i tp zawsze w zleceniu | sl_auto przesuwa SL u brokera (2xATR M15, nigdy w strone straty) | SL zostaje na ostatnim poziomie; plan TM (panel_tm.prowadz) przestaje prowadzic pozycje |
| SPIDI A/B, PANEL_SPIDI, ZEGAR | TAK - SL w zleceniu | SLTP u brokera | jak wyzej; odwrocenia i zamkniecia czasowe nie wykonaja sie |
| Donchian XAG (lab_mt5) | SL 2,5 ATR / TP 3 ATR wg naglowka | - | lab_mt5.py nieczytany linia po linii |
Wniosek: kazde wejscie ma SL u brokera od pierwszej sekundy. Nie znaleziono wejscia bez SL. Jedyna luka przy padzie serwera: poszerzony SL Hexy/Turbo w oknie przerwy dziennej.
