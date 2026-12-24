package com.hexa.orb;

import android.app.Activity;
import android.content.Context;
import android.media.AudioFormat;
import android.media.AudioRecord;
import android.media.MediaRecorder;
import android.media.audiofx.AcousticEchoCanceler;
import android.media.audiofx.NoiseSuppressor;
import android.os.Handler;
import android.os.Looper;
import android.util.Log;

/**
 * 24.12.2026 - przerywanie Hexy glosem w pol zdania (barge-in).
 * Gdy Hexa mowi, mikrofon slucha dalej przez tor rozmowy telefonicznej (VOICE_COMMUNICATION + tlumik echa),
 * zeby nie slyszec jej wlasnego glosu z glosnika. Decyduje PrzerwijLogika (ta sama, co w tescie na serwerze):
 * glos szefa -> Hexa natychmiast milknie i przechodzi na sluchanie.
 * Gdy tego toru nie da sie uzyc (brak mikrofonu, slaby tlumik echa, falszywe alarmy) -> wraca stare ucho ze slowami.
 * Wylaczenie: adb shell am start -n com.hexa.orb/.MainActivity --es przerywanie off   (wlaczenie: on)
 */
class Przerwij {
    private static final Handler H = new Handler(Looper.getMainLooper());
    static volatile boolean pauza = false;          // Hexa wstrzymana w pol slowa (czekamy na potwierdzenie)
    private static volatile long pauzaOd = 0;
    private static volatile PrzerwijLogika log;
    private static volatile boolean run = false;
    private static Thread th;
    private static AudioRecord rec;

    static boolean wlaczone(Context c) {
        return !"off".equals(c.getSharedPreferences("hexa", 0).getString("przerywanie", "on"));
    }

    static boolean dziala() { return log != null; }

    static void grane(byte[] p, int n, int rate) { PrzerwijLogika l = log; if (l != null) l.grane(p, n, rate); }

    static void nowyTrack(int rate) { PrzerwijLogika l = log; if (l != null) l.nowyTrack(rate); }

    /** start sluchania na czas jednej odpowiedzi Hexy; false = wylaczone (stare ucho) */
    static boolean start(final Activity a, final Rozmowa.Cb cb, final int g) { return start(a, cb, g, 0); }

    /** tryb: 0 = normalnie; pomiary w tescie (nic nie przerywaja, tylko pisza do logcat): 1 = tlumik echa + odszumianie,
     *  2 = sam tlumik echa, 3 = surowy mikrofon bez tlumika */
    static boolean start(final Activity a, final Rozmowa.Cb cb, final int g, final int tryb) {
        stop();
        if (!wlaczone(a)) return false;
        final PrzerwijLogika l = new PrzerwijLogika();
        synchronized (Przerwij.class) {
            log = l; run = true; pauza = false;
            th = new Thread(() -> petla(a, cb, g, l, tryb), "hexa-przerwij");
            th.start();
        }
        return true;
    }

    /** zwalnia mikrofon (musi byc wolny, zanim ruszy zwykle sluchanie) */
    static void stop() {
        Thread t; AudioRecord r;
        synchronized (Przerwij.class) { run = false; log = null; t = th; th = null; r = rec; }
        pauza = false;
        if (t == null || t == Thread.currentThread()) return;
        try { if (r != null) r.stop(); } catch (Throwable ignored) { }      // odblokowuje read()
        try { t.join(300); } catch (InterruptedException ignored) { }
    }

    /** dla watku glosu: czy Hexa jest wstrzymana; bezpiecznik - pauza nigdy nie trwa dluzej niz 2,5 s */
    static boolean pauzaTrwa() {
        if (!pauza) return false;
        if (android.os.SystemClock.uptimeMillis() - pauzaOd > 2500) {
            pauza = false; Rozmowa.pauzaGlosu(false);
            Log.w("ORB", "przerwij: bezpiecznik - pauza za dluga, Hexa mowi dalej");
            return false;
        }
        return true;
    }

    /** czy system wyciszyl nam mikrofon (np. inna aplikacja ma pierwszenstwo) */
    private static boolean wyciszony(Context c, AudioRecord r) {
        try {
            android.media.AudioManager am = (android.media.AudioManager) c.getSystemService(Context.AUDIO_SERVICE);
            for (android.media.AudioRecordingConfiguration k : am.getActiveRecordingConfigurations())
                if (k.getClientAudioSessionId() == r.getAudioSessionId()) return android.os.Build.VERSION.SDK_INT >= 29 && k.isClientSilenced();
        } catch (Throwable ignored) { }
        return false;
    }

    private static void petla(Activity a, Rozmowa.Cb cb, int g, PrzerwijLogika l, int tryb) {
        AudioRecord r = null; AcousticEchoCanceler aec = null; NoiseSuppressor ns = null;
        String koniec = "", powodStare = "blad";
        final boolean bezTlumika = tryb == 3, pomiar = tryb != 0;
        try {
            int src = bezTlumika ? MediaRecorder.AudioSource.VOICE_RECOGNITION : MediaRecorder.AudioSource.VOICE_COMMUNICATION;
            int min = AudioRecord.getMinBufferSize(PrzerwijLogika.SR, AudioFormat.CHANNEL_IN_MONO, AudioFormat.ENCODING_PCM_16BIT);
            r = new AudioRecord(src, PrzerwijLogika.SR, AudioFormat.CHANNEL_IN_MONO, AudioFormat.ENCODING_PCM_16BIT, Math.max(min, 6400));
            if (r.getState() != AudioRecord.STATE_INITIALIZED) throw new Exception("mikrofon niedostepny");
            boolean aecOk = false, nsOk = false;
            if (!bezTlumika) {
                try { if (AcousticEchoCanceler.isAvailable()) { aec = AcousticEchoCanceler.create(r.getAudioSessionId()); if (aec != null) { aec.setEnabled(true); aecOk = aec.getEnabled(); } } } catch (Throwable e) { Log.w("ORB", "przerwij aec " + e); }
                if (tryb != 2) try { if (NoiseSuppressor.isAvailable()) { ns = NoiseSuppressor.create(r.getAudioSessionId()); if (ns != null) { ns.setEnabled(true); nsOk = ns.getEnabled(); } } } catch (Throwable e) { Log.w("ORB", "przerwij ns " + e); }
            }
            r.startRecording();
            synchronized (Przerwij.class) {
                if (!run || log != l) throw new InterruptedException();
                rec = r;
            }
            Log.i("ORB", "przerwij: slucham (tlumik echa=" + aecOk + ", odszumianie=" + nsOk + (pomiar ? ", POMIAR tryb " + tryb : "") + ")");
            short[] buf = new short[PrzerwijLogika.N];
            int n = 0, cisz = 0, zerPoprz = 0;
            while (run && log == l && Rozmowa.gen() == g) {
                int k = 0;
                while (k < buf.length) { int m = r.read(buf, k, buf.length - k); if (m <= 0) { k = -1; break; } k += m; }
                if (k < 0) { if (run && log == l) { koniec = "stare"; powodStare = "mikrofon przestal dawac dzwiek"; } break; }
                int akcja = l.ramka(buf, Rozmowa.glowa());
                n++;
                if (pomiar) {            // sam pomiar: nic nie przerywamy, piszemy co 100 ms
                    if (akcja != PrzerwijLogika.NIC) Log.i("ORB", "pm: DECYZJA " + (akcja == PrzerwijLogika.PAUZA ? "PAUZA" : akcja == PrzerwijLogika.WZNOW ? "WZNOW" : "PRZERWIJ " + l.powod));
                    if (n % 5 == 0) {
                        Log.i("ORB", String.format(java.util.Locale.ROOT, "pm: %d mic=%.0f ref=%.0f prog=%.0f C=%.0f szum=%.0f tlo=%.0f zera=%d/5 akt=%b dzw=%b wycisz=%b",
                                n * 20, l.ostDb, l.ostRef, l.ostProg, PrzerwijLogika.C, l.szum, PrzerwijLogika.tlo, l.zerRazem - zerPoprz, l.dbgAkt, l.dbgDzw, n % 25 == 0 && wyciszony(a, r)));
                        zerPoprz = l.zerRazem;
                    }
                    continue;
                }
                if (n % 25 == 0) {
                    if (l.ostRef > -100f)
                        Log.i("ORB", String.format(java.util.Locale.ROOT, "przerwij: mic=%.0f ref=%.0f prog=%.0f echo=%.0f C=%.0f szum=%.0f tlo=%.0f uzbr=%b", l.ostDb, l.ostRef, l.ostProg, l.echoSzczyt, PrzerwijLogika.C, l.szum, PrzerwijLogika.tlo, l.uzbrojony));
                    if (wyciszony(a, r)) { if (++cisz >= 2) { koniec = "stare"; powodStare = "system wyciszyl mikrofon"; break; } } else cisz = 0;
                }
                if (akcja == PrzerwijLogika.PAUZA) {
                    pauzaOd = android.os.SystemClock.uptimeMillis(); pauza = true; Rozmowa.pauzaGlosu(true);
                    Log.i("ORB", String.format(java.util.Locale.ROOT, "przerwij: PAUZA (mic=%.0f prog=%.0f) - sprawdzam, czy ktos mowi", l.ostDb, l.ostProg));
                } else if (akcja == PrzerwijLogika.WZNOW) {
                    Rozmowa.pauzaGlosu(false); pauza = false;
                    Log.i("ORB", "przerwij: falszywy alarm nr " + l.falszywe + " - Hexa mowi dalej");
                } else if (akcja == PrzerwijLogika.PRZERWIJ) { koniec = "przerwij"; break; }
                if (l.wylaczona || l.slabeAec) { koniec = "stare"; powodStare = l.slabeAec ? "tlumik echa za slaby" : "falszywe alarmy"; break; }
            }
        } catch (InterruptedException ignored) {
        } catch (Throwable e) { Log.w("ORB", "przerwij " + e); koniec = "stare"; }
        finally {
            try { if (aec != null) aec.release(); } catch (Throwable ignored) { }
            try { if (ns != null) ns.release(); } catch (Throwable ignored) { }
            try { if (r != null) { if (r.getRecordingState() == AudioRecord.RECORDSTATE_RECORDING) r.stop(); r.release(); } } catch (Throwable ignored) { }
            synchronized (Przerwij.class) { if (rec == r) rec = null; if (log == l) { log = null; run = false; th = null; } }
        }
        // mikrofon juz wolny
        if (Rozmowa.gen() != g) { return; }
        if ("przerwij".equals(koniec)) {
            Log.i("ORB", String.format(java.util.Locale.ROOT, "przerwij: PRZERWANIE (%s, mic=%.0f prog=%.0f)", l.powod, l.ostDb, l.ostProg));
            pauza = false;
            Rozmowa.stop();
            H.post(() -> cb.przerwano(""));
        } else if ("stare".equals(koniec)) {
            if (pauza) { Rozmowa.pauzaGlosu(false); pauza = false; }
            Log.i("ORB", String.format(java.util.Locale.ROOT, "przerwij: wracam do starego ucha (%s, echo=%.0f)", powodStare, l.echoSzczyt));
            H.post(() -> Rozmowa.stareUcho(a, cb, g));
        }
    }
}
