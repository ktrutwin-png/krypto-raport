package com.hexa.orb;

import java.nio.file.Files;
import java.nio.file.Paths;
import java.util.Random;

/**
 * Test logiki przerywania na nagranych probkach (serwer, bez telefonu).
 * Symuluje telefon: Hexa gra plik ref (jej nagrany glos), do mikrofonu wraca echo (po tlumiku echa
 * zostaje echoDb), do tego dochodzi sciezka "near" (szef / kaszel / stuk / szum). PAUZA naprawde
 * zatrzymuje glosnik, wiec echo znika jak w telefonie.
 * Uzycie: java com.hexa.orb.TestPrzerwij ref.pcm refRate near.pcm echoDb opoznienieMs powtorz
 */
public class TestPrzerwij {
    static short[] pcm(String f) throws Exception {
        byte[] b = Files.readAllBytes(Paths.get(f));
        short[] s = new short[b.length / 2];
        for (int i = 0; i < s.length; i++) s[i] = (short) ((b[2 * i] & 0xFF) | (b[2 * i + 1] << 8));
        return s;
    }

    public static void main(String[] a) throws Exception {
        short[] ref = pcm(a[0]); int rate = Integer.parseInt(a[1]);
        short[] near = pcm(a[2]);
        double g = Math.pow(10, Double.parseDouble(a[3]) / 20.0);
        int opMs = Integer.parseInt(a[4]), powt = Integer.parseInt(a[5]);
        for (int p = 1; p <= powt; p++) odpowiedz(p, ref, rate, near, g, opMs);
    }

    static void odpowiedz(int nrOdp, short[] ref, int rate, short[] near, double g, int opMs) {
        PrzerwijLogika l = new PrzerwijLogika();
        Random rnd = new Random(7 + nrOdp);
        final int krok = rate / 50, mysl = 50;                 // 1000 ms "myslenia" przed glosem
        float[] spk = new float[ref.length + rate * 30];       // to, co naprawde wyszlo z glosnika
        int spkN = 0, head = 0, zapisane = 0;
        boolean gra = false, pauza = false, start = false;
        int op = opMs * rate / 1000;
        int[] odb = {0, 3 * rate / 1000, 8 * rate / 1000, 20 * rate / 1000};
        double[] odbG = {1.0, 0.5, 0.3, 0.15};
        short[] mic = new short[PrzerwijLogika.N];
        int pauz = 0, wzn = 0; long tGra0 = -1;
        for (int f = 0; ; f++) {
            long tMs = f * 20L;
            if (f == mysl) {
                start = true; gra = true; l.nowyTrack(rate); tGra0 = tMs;
                int n = Math.min(ref.length, rate / 5); l.grane(bajty(ref, 0, n), 2 * n, rate); zapisane = n;
            }
            // glosnik: 20 ms
            for (int i = 0; i < krok; i++) {
                float s = 0;
                if (gra && !pauza && head < ref.length) s = ref[head++];
                spk[spkN++] = s;
            }
            if (gra && !pauza && zapisane < ref.length) {
                int n = Math.min(ref.length - zapisane, krok); l.grane(bajty(ref, zapisane, n), 2 * n, rate); zapisane += n;
            }
            // mikrofon: 20 ms
            double wzm = g;
            if (tGra0 >= 0) { double od = tMs - tGra0; if (od < 400) wzm = g * Math.pow(10, 15.0 * (1 - od / 400.0) / 20.0); }
            for (int j = 0; j < PrzerwijLogika.N; j++) {
                long m = (long) f * PrzerwijLogika.N + j;
                double q = (double) m * rate / PrzerwijLogika.SR;
                double echo = 0;
                for (int k = 0; k < odb.length; k++) {
                    int qi = (int) q - op - odb[k];
                    if (qi >= 0 && qi < spkN) echo += odbG[k] * spk[qi];
                }
                double v = wzm * echo + (m < near.length ? near[(int) m] : 0) + rnd.nextGaussian() * 18.0;
                mic[j] = (short) Math.max(-32768, Math.min(32767, Math.round(v)));
            }
            int akcja = l.ramka(mic, start ? head : -1);
            String st = String.format(java.util.Locale.ROOT, "mic=%.1f ref=%.1f prog=%.1f C=%.1f szum=%.1f", l.ostDb, l.ostRef, l.ostProg, PrzerwijLogika.C, l.szum);
            if (System.getenv("PZ_DBG") != null) System.out.println("# " + tMs + " " + st + " akt=" + l.dbgAkt + " dzw=" + l.dbgDzw);
            if (akcja == PrzerwijLogika.PAUZA) { pauza = true; pauz++; System.out.println(nrOdp + " " + tMs + " PAUZA " + st); }
            else if (akcja == PrzerwijLogika.WZNOW) { pauza = false; wzn++; System.out.println(nrOdp + " " + tMs + " WZNOW " + st); }
            else if (akcja == PrzerwijLogika.PRZERWIJ) { System.out.println(nrOdp + " " + tMs + " PRZERWIJ " + l.powod + " " + st); break; }
            if (start && head >= ref.length && !pauza) { System.out.println(nrOdp + " " + tMs + " KONIEC_ODP"); break; }
            if (f > 50 * 120) { System.out.println(nrOdp + " " + tMs + " ZAWIESZENIE"); break; }
        }
        System.out.println(String.format(java.util.Locale.ROOT, "%d STAN C=%.1f szum=%.1f echoSzczyt=%.1f slabeAec=%b falszywe=%d wylaczona=%b dodMarg=%.1f pauzy=%d wznowienia=%d",
                nrOdp, PrzerwijLogika.C, l.szum, l.echoSzczyt, l.slabeAec, l.falszywe, l.wylaczona, PrzerwijLogika.dodMarg, pauz, wzn));
    }

    static byte[] bajty(short[] s, int od, int n) {
        byte[] b = new byte[2 * n];
        for (int i = 0; i < n; i++) { b[2 * i] = (byte) s[od + i]; b[2 * i + 1] = (byte) (s[od + i] >> 8); }
        return b;
    }
}
