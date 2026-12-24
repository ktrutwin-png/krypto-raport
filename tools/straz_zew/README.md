# Zewnetrzny straznik serwera (szef 24.12.2026: "zeby po prostu dostal wiadomosc", bez nowych kont i logowan)
Dwie niezalezne warstwy POZA serwerem:
1. ALARM W OK. 7-8 MIN (ntfy): zadanie Windows "Hexa Bicie Serca" co 2 min uruchamia C:\Hexa\straz_zew\bicie.py -> znak zycia do bazy
   Supabase (konto szefa, projekt hexa-straz, ref gqcwxvptowengbwuxzix, darmowy). W bazie pg_cron co minute wola straz.sprawdz():
   cisza > 7 min -> alarm ntfy "SERWER MILCZY" (priorytet 4) na ten sam temat co alarm_ntfy.py; przypomnienie co 60 min; po powrocie "Serwer wrocil".
   Temat ntfy i sekret sa tylko w bazie (schemat straz, niedostepny z zewnatrz) i na serwerze (C:\Hexa\straz_zew\sekret.txt) - NIE w repo.
   Wylaczenie alarmow: w bazie `select cron.unschedule('straz-serwera');`. Test dostarczenia: `select straz.wyslij('Test','tresc',3);`
2. KONTROLA MT5 / BOTOW / RAM - ZA DARMO, CO 2 MIN (24.12.2026 17:45, szef: "rob to darmowe"): bicie.py wysyla ze znakiem zycia liczbe
   terminali MT5 (terminal64.exe), programow python i wolny RAM. Baza: gdy serwer zyje, ale ktoras liczba jest ponizej progu dluzej niz 8 min ->
   alarm ntfy "SERWER DZIALA, ALE COS STOI" (priorytet 4), przypomnienie co 3 h, po powrocie "Serwer znow w komplecie".
   Progi w bazie (straz.stan): min_t = 9 terminali, min_p = 12 programow, min_ram = 1.0 GB.
   WAZNE: gdy CELOWO zamykasz terminal albo usypiasz bota na stale, zmien prog: `update straz.stan set min_t = 8 where id = 1;`
   Zadanie Claude "Zewnetrzny straznik serwera (co godzine)" WYLACZONE 24.12 17:45 (zjadalo limity: ok. 720 uruchomien na miesiac).
   Kopia starego skryptu: C:\Hexa\straz_zew\bicie.py.bak_20261224.
Uwaga: darmowy projekt Supabase moze zostac uspiony po dluzszym braku ruchu - znak zycia co 2 min jest ruchem; gdyby alarmy ucichly,
sprawdz status projektu (Inspektor: raz w tygodniu `select ostatni from straz.stan`).
Testy 24.12: znak zycia z zadania Windows dociera (16:47), ntfy odpowiada 200, logika alarm/powrot sprawdzona na sucho.
