package com.hexa.orb;

/**
 * 24.12.2026 (szef: "kiedy ja mowie, ona slucha; kiedy ona mowi, moge jej przerwac w pol zdania").
 * Logika przerywania Hexy glosem (barge-in). Czysta Java, bez Androida: ta sama klasa chodzi
 * w telefonie (Przerwij.java) i w tescie na serwerze (TestPrzerwij.java, nagrane probki).
 *
 * Co 20 ms dostaje ramke z mikrofonu (16 kHz, po tlumieniu echa telefonu) i pozycje odtwarzania.
 * Wie, co Hexa akurat gra (obwiednia granego dzwieku), wiec uczy sie, ile jej wlasnego glosu
 * wraca do mikrofonu (C), i reaguje dopiero na dzwiek wyraznie glosniejszy niz to echo:
 *   - mowa pewna (ok. 300 ms, dzwieczna, duzo ponad echo)  -> PRZERWIJ od razu,
 *   - mowa niepewna (malo ponad echo)                      -> PAUZA, potwierdzenie w ciszy,
 *                                                             brak potwierdzenia -> WZNOW (Hexa mowi dalej),
 *   - kaszel, stuk, szum tla (krotkie albo bezdzwieczne)   -> nic.
 */
class PrzerwijLogika {
    static final int SR = 16000, N = 320;                 // ramka 20 ms
    static final int NIC = 0, PAUZA = 1, WZNOW = 2, PRZERWIJ = 3;

    // ---- progi (dobrane testami: tools/orb/przerywanie/probki.py) ----
    float marg = 8f;            // dB ponad spodziewane echo, zeby ramka byla "aktywna"
    float margPewny = 14f;      // srednio tyle ponad echo = mowa pewna
    float nadSzum = 10f;        // dB ponad szum tla
    float minDb = -52f;         // ponizej tego nic nie jest mowa
    float refCisza = -55f, refGlosno = -40f;
    int okno = 20, trzebaAkt = 15, dzwNiepewny = 5;                 // niepewna: 300 ms mowy w oknie 400 ms
    int aktPewny = 12, dzwPewny = 4;                                // pewna: 240 ms, w tym 80 ms dzwiecznej ("Hexa", "stop"), duzo ponad echo
    float nadTlo = 6f;          // dB ponad najglosniejsze dzwieki tla (telewizor, rozmowy obok)
    float tloMax = -38f;        // tlo nigdy nie podnosi progu ponad -32 dBFS (normalna mowa przy telefonie zawsze przejdzie)
    int zbieznosc = 15, kal = 15;     // ramki "glosne": czekanie na tlumik echa + nauka echa
    int odplyw = 10, potwOkno = 30, potwAkt = 6, potwDzw = 2;       // potwierdzanie po pauzie
    float slabeAecDb = -40f;
    float cMin = -30f;          // zakladamy, ze do mikrofonu moze wrocic co najmniej tyle echa (telefon potrafi oddawac
                                // idealna cisze, a potem przepuscic kawalek glosu Hexy - nie wolno sie na to nabrac)    // echo glosniejsze niz to = tlumik echa za slaby (wracamy do starego ucha)

    // ---- stan miedzy odpowiedziami (ten sam telefon, ten sam glosnik) ----
    static float C = 0f; static boolean cZnane = false; static float dodMarg = 0f;
    static float tlo = -75f;    // jak glosne bywa tlo, gdy Hexa milczy (narasta wolno, wiec mowa szefa go nie "uczy")

    // ---- wynik dla opakowania ----
    volatile boolean martwy = false, wylaczona = false, slabeAec = false, uzbrojony = false;
    String powod = "";
    float szum = -60f, echoSzczyt = -120f, ostDb = -120f, ostRef = -120f, ostProg = 0f;
    int falszywe = 0, zerRazem = 0;
    boolean dbgAkt, dbgDzw;

    // ---- obwiednia granego dzwieku (biny 20 ms wg pozycji odtwarzania) ----
    private float[] bin = new float[4096];
    private int nBin = 0, baza = 0, rate = 24000, wBinie = 0;
    private double sumKw = 0;
    private volatile boolean zaczela = false;   // Hexa zaczela juz mowic w tej odpowiedzi

    synchronized void nowyTrack(int r) {
        if (wBinie > 0) dodajBin();
        baza = nBin; rate = r <= 0 ? 24000 : r; zaczela = true;
    }

    /** to, co wlasnie poszlo do glosnika (PCM 16 bit LE mono) */
    synchronized void grane(byte[] p, int len, int r) {
        if (r > 0 && r != rate && nBin == baza && wBinie == 0) rate = r;
        int naBin = Math.max(1, rate / 50);
        for (int i = 0; i + 1 < len; i += 2) {
            int s = (short) ((p[i] & 0xFF) | (p[i + 1] << 8));
            sumKw += (double) s * s;
            if (++wBinie >= naBin) dodajBin();
        }
    }

    private void dodajBin() {
        if (nBin == bin.length) bin = java.util.Arrays.copyOf(bin, nBin * 2);
        bin[nBin++] = db(sumKw / Math.max(1, wBinie));
        sumKw = 0; wBinie = 0;
    }

    /** najglosniejsze, co Hexa grala w ostatnich ok. 440 ms (opoznienie glosnik -> mikrofon + poglos) */
    private synchronized float refDb(long head) {
        if (head < 0) return -120f;
        int idx = baza + (int) (head / Math.max(1, rate / 50));
        int od = Math.max(0, idx - 22), dok = Math.min(nBin - 1, idx + 1);
        float m = -120f;
        for (int i = od; i <= dok; i++) if (bin[i] > m) m = bin[i];
        return m;
    }

    static float db(double sredniKw) { return (float) (10 * Math.log10(sredniKw / 1.073741824e9 + 1e-12)); }

    // ---- mikrofon ----
    private static final int SLUCHA = 0, POTW = 1;
    private int stan = SLUCHA, nr = 0, zer = 0, glosne = 0, wstrzym = 0, tPotw = 0, a2 = 0, d2 = 0, pocz = 0, ucz = 0, dalekoC = 0;
    private float hpX = 0, hpY = 0, rMaxOkna = -120f;
    private final float[] w = new float[2 * N];
    private final boolean[] rAkt, rDzw; private final float[] rNad, rR;
    private int rPoz = 0;

    PrzerwijLogika() { rAkt = new boolean[okno]; rDzw = new boolean[okno]; rNad = new float[okno]; rR = new float[okno]; }

    private void czyscOkno() { java.util.Arrays.fill(rAkt, false); java.util.Arrays.fill(rDzw, false); }

    /** autokorelacja: czy w ramce jest ton krtani (80-400 Hz) - mowa tak, kaszel/stuk/szum nie */
    private boolean dzwieczna() {
        final int L = 2 * N - 200;
        double e0 = 0;
        for (int i = 0; i < L; i++) e0 += w[i] * w[i];
        if (e0 <= 0) return false;
        double best = 0;
        for (int lag = 40; lag <= 200; lag += 2) {
            double s = 0, e1 = 0;
            for (int i = 0; i < L; i++) { float b = w[i + lag]; s += w[i] * b; e1 += b * b; }
            if (e1 > 0) { double r = s / Math.sqrt(e0 * e1); if (r > best) best = r; }
        }
        return best > 0.5;
    }

    /** jedna ramka 20 ms z mikrofonu; head = pozycja odtwarzania (ramki strumienia) albo -1, gdy nic nie gra */
    int ramka(short[] x, long head) {
        nr++;
        double e = 0; boolean zera = true;
        System.arraycopy(w, N, w, 0, N);
        for (int i = 0; i < N; i++) {
            int s = x[i]; if (s != 0) zera = false;
            float y = s - hpX + 0.97f * hpY; hpX = s; hpY = y;   // bez skladowej stalej i dudnienia
            w[N + i] = y; e += (double) y * y;
        }
        if (zera) { zerRazem++; if (++zer >= 30) martwy = true; } else zer = 0;
        float d = db(e / N), ref = refDb(head);
        ostDb = d; ostRef = ref;
        if (pocz < 5) { szum = pocz == 0 ? Math.max(-75f, Math.min(-35f, d)) : Math.min(szum, Math.max(-75f, d)); pocz++; }
        boolean dzw = d > minDb && dzwieczna();
        float E = ref <= -100f ? -120f : ref + C;
        float progSzum = Math.max(Math.max(szum + nadSzum, tlo + nadTlo), minDb);

        if (stan == POTW) {                       // Hexa wstrzymana: czy ktos dalej mowi?
            int k = nr - tPotw;
            if (k > odplyw) {
                if (d > progSzum) { a2++; if (dzw) d2++; }
                if (a2 >= potwAkt && d2 >= potwDzw) { powod = "potwierdzone"; return PRZERWIJ; }
            }
            if (k >= odplyw + potwOkno) {         // nikt nie mowi -> falszywy alarm, uczymy sie i gramy dalej
                falszywe++;
                if (rMaxOkna > C) C = rMaxOkna;
                dodMarg = Math.min(dodMarg + 2f, 8f);
                stan = SLUCHA; wstrzym = 15; czyscOkno();
                if (falszywe >= 3) wylaczona = true;
                return WZNOW;
            }
            return NIC;
        }

        float prog = Math.max(progSzum, E + marg + dodMarg);
        ostProg = prog;
        boolean akt = d > prog;

        if (ref < refCisza) {                     // Hexa milczy -> uczymy sie szumu tla
            if (d < szum) szum += (d - szum) * 0.3f;
            else if (d < szum + nadSzum) szum += 0.03f;
            else szum += 0.004f;
            szum = Math.max(-75f, Math.min(-30f, szum));
            // tlo: zanim Hexa zacznie mowic uczymy sie szybko (nie ma czego przerywac), potem wolno
            if (d > tlo) tlo += Math.min(d - tlo, zaczela ? 0.15f : 1.5f); else tlo -= 0.04f;
            tlo = Math.max(-75f, Math.min(tloMax, tlo));
        } else if (ref > refGlosno) {             // Hexa mowi glosno -> uczymy sie echa
            float r = d - ref;
            glosne++;
            if (glosne <= zbieznosc) {
                /* tlumik echa dopiero sie stroi - nie uczymy sie i nie reagujemy */
            } else if (!cZnane) {                 // pierwsza odpowiedz po starcie aplikacji: nauka od zera
                if (ucz == 0 || r > C) C = Math.max(r, cMin);
                echoSzczyt = Math.max(d, echoSzczyt - 0.05f);
                if (++ucz >= kal) { cZnane = true; uzbrojony = true; }
            } else {
                uzbrojony = true;
                if (!akt) {
                    if (r > C) C += Math.min(r - C, 0.25f); else C -= 0.006f;
                    if (r > C - 6f) dalekoC = 0; else if (++dalekoC > 50) C -= 0.1f;   // C zawyzone -> szybciej w dol
                    if (C < cMin) C = cMin;
                    echoSzczyt = Math.max(d, echoSzczyt - 0.05f);
                    ucz++;
                }
            }
            if (ucz >= kal && echoSzczyt > slabeAecDb) slabeAec = true;
        }

        dbgAkt = akt; dbgDzw = dzw;
        rAkt[rPoz] = akt; rDzw[rPoz] = akt && dzw; rNad[rPoz] = d - E; rR[rPoz] = d - ref; rPoz = (rPoz + 1) % okno;
        if (wstrzym > 0) { wstrzym--; return NIC; }
        if (!uzbrojony || wylaczona) return NIC;

        int a = 0, dz = 0; float sumNad = 0, rMax = -120f;
        for (int i = 0; i < okno; i++) if (rAkt[i]) { a++; if (rDzw[i]) dz++; sumNad += Math.min(rNad[i], 40f); if (rR[i] > rMax) rMax = rR[i]; }
        if (a >= aktPewny && dz >= dzwPewny && sumNad / a >= margPewny + dodMarg) { powod = "pewna mowa"; return PRZERWIJ; }
        if (a >= trzebaAkt && dz >= dzwNiepewny) {
            stan = POTW; tPotw = nr; a2 = 0; d2 = 0; rMaxOkna = ref > refGlosno ? rMax : -120f;
            return PAUZA;
        }
        return NIC;
    }
}
