# -*- coding: utf-8 -*-
# 24.12.2026 (szef: "kiedy ja mowie, ona slucha; kiedy ona mowi, moge jej przerwac w pol zdania").
# Latka budowy ORB: dokleja przerywanie glosem (Przerwij.java + PrzerwijLogika.java) do Rozmowa.java.
# Wolane z C:\Hexa\orb\build_rdzen.ps1 PO wszystkich innych latkach:  python przerywanie_orb.py <katalog orb-rdzen>
# Wylaczenie na stale: plik C:\Hexa\orb\przerywanie\WYLACZ (pusty) i przebudowa. Wylaczenie od reki w telefonie:
#   adb shell am start -n com.hexa.orb/.MainActivity --es przerywanie off     (wlaczenie: on)
import glob, os, re, shutil, sys

b = sys.argv[1]
tu = os.path.dirname(os.path.abspath(__file__))
src = os.path.join(b, "src", "com", "hexa", "orb")
if os.path.exists(os.path.join(tu, "WYLACZ")):
    print("przerywanie POMINIETE (plik WYLACZ)"); sys.exit(0)

for f in ("Przerwij.java", "PrzerwijLogika.java"):
    shutil.copy(os.path.join(tu, f), os.path.join(src, f))


def patch(name, pary):
    f = os.path.join(src, name); s = open(f, encoding="utf-8").read()
    for stare, nowe in pary:
        if s.count(stare) != 1:
            print("BRAK/ZA DUZO w", name, ":", stare[:90].encode("ascii", "replace").decode(), s.count(stare)); sys.exit(1)
        s = s.replace(stare, nowe)
    open(f, "w", encoding="utf-8", newline="").write(s)


NOWE = '''    // ===== 24.12.2026: przerywanie glosem (Przerwij.java) =====
    static int gen() { return gen; }

    /** pozycja odtwarzania (ramki) albo -1, gdy Hexa jeszcze nie gra */
    static long glowa() {
        AudioTrack t = at;
        if (t == null) return -1;
        try { return t.getPlaybackHeadPosition() & 0xFFFFFFFFL; } catch (Throwable e) { return -1; }
    }

    static synchronized void pauzaGlosu(boolean p) {
        try { if (at != null) { if (p) at.pause(); else at.play(); } } catch (Throwable ignored) { }
    }

    static void stareUcho(Activity a, Cb cb, int g) { if (g == gen && Twarz.mowi) uchoStart(a, cb, g); }

    /** proba przerywania bez mozgu i bez kredytow: gra nagrane zdanie z assets, pomiary ida do logcat (ORB) */
    static void test(final Activity a, String tryb) {
        final Context c = a.getApplicationContext();
        stop();
        final int g = ++gen;
        final Kaw k = new Kaw("test");
        try (InputStream in = c.getAssets().open("przerwij_test.pcm")) {
            java.io.ByteArrayOutputStream bo = new java.io.ByteArrayOutputStream();
            byte[] buf = new byte[8192]; int n;
            while ((n = in.read(buf)) > 0) bo.write(buf, 0, n);
            byte[] all = bo.toByteArray();
            for (int i = 0; i + 1 < all.length; i += 4096) {
                int m = Math.min(4096, (all.length - i) & ~1);
                if (m <= 0) break;
                byte[] ch = new byte[m]; System.arraycopy(all, i, ch, 0, m); k.dane.offer(ch);
            }
        } catch (Exception e) { Log.w("ORB", "przerwij test " + e); return; }
        k.rate = 24000; k.ruszyl = true; k.dane.offer(KONIEC);
        synchronized (kaw) { kaw.clear(); kaw.add(k); }
        czytanieKoniec = true; gra = -1; powiedziane.setLength(0); powiedziane.append("test "); aktywna = true;
        Przerwij.zrodloTest = "rozpoznanie".equals(tryb) ? "rozpoznanie" : null;
        final Cb cb = new Cb() {
            public void zdanie(String s) { }
            public void koniec(String f) { }
            public void cisza() { Log.i("ORB", "przerwij test: KONIEC bez przerwania"); Przerwij.zrodloTest = null; }
            public void przerwano(String s) { Log.i("ORB", "przerwij test: PRZERWANO"); Przerwij.zrodloTest = null; }
            public void blad() { }
        };
        Log.i("ORB", "przerwij test: start (" + tryb + ")");
        Przerwij.start(a, cb, g);
        final long t0 = android.os.SystemClock.uptimeMillis();
        H.postDelayed(() -> { if (g == gen) new Thread(() -> graj(c, a, cb, g, t0), "hexa-glos").start(); }, 1200);
    }

    private static void uchoDalej(Activity a, Cb cb, int g)'''

patch("Rozmowa.java", [
    # start razem z odpowiedzia (zanim Hexa zacznie mowic uczy sie szumu pokoju)
    ("        new Thread(() -> graj(c, a, cb, g, t0), \"hexa-glos\").start();\n        return true;",
     "        new Thread(() -> graj(c, a, cb, g, t0), \"hexa-glos\").start();\n        Przerwij.start(a, cb, g);\n        return true;"),
    ("        H.post(Rozmowa::uchoStop);", "        Przerwij.stop();\n        H.post(Rozmowa::uchoStop);"),
    # stare ucho (slowa) tylko wtedy, gdy nowe nie dziala
    ("Holo.state(\"speak\"); uchoStart(a, cb, g); } });", "Holo.state(\"speak\"); if (!Przerwij.dziala()) uchoStart(a, cb, g); } });"),
    # zapis do glosnika: wie o pauzie i nie gubi danych
    ("                    t.write(ch, 0, ch.length);\n",
     "                    Przerwij.grane(ch, ch.length, rateAt);\n"
     "                    for (int off = 0; off < ch.length && g == gen; ) {\n"
     "                        if (Przerwij.pauza) { Thread.sleep(15); continue; }\n"
     "                        int wr = t.write(ch, off, ch.length - off);\n"
     "                        if (wr < 0) break;\n"
     "                        if (wr == 0) Thread.sleep(10);\n"
     "                        off += wr;\n"
     "                    }\n"),
    ("        H.post(() -> { if (g != gen) return; uchoStop(); Holo.state(\"idle\"); cb.cisza(); });",
     "        Przerwij.stop();\n        H.post(() -> { if (g != gen) return; uchoStop(); Holo.state(\"idle\"); cb.cisza(); });"),
    ("try { if ((t.getPlaybackHeadPosition() & 0xFFFFFFFFL) >= ramki) break; } catch (Throwable e) { break; }",
     "try { if ((t.getPlaybackHeadPosition() & 0xFFFFFFFFL) >= ramki) break; } catch (Throwable e) { break; }\n            if (Przerwij.pauza) dl += 20;"),
    ("            at.play();\n", "            at.play();\n            Przerwij.nowyTrack(rate);\n"),
    ("    private static void uchoDalej(Activity a, Cb cb, int g)", NOWE),
])

patch("MainActivity.java", [
    ("        String voice = i.getStringExtra(\"voice\");",
     "        String pz = i.getStringExtra(\"przerywanie\");   // 24.12: wlacznik przerywania glosem (on/off)\n"
     "        if (pz != null && !pz.isEmpty()) { i.removeExtra(\"przerywanie\"); getSharedPreferences(\"hexa\", 0).edit().putString(\"przerywanie\", pz).apply(); android.util.Log.i(\"ORB\", \"przerywanie = \" + pz); return; }\n"
     "        String pt = i.getStringExtra(\"przerwij_test\");\n"
     "        if (pt != null && !pt.isEmpty()) { i.removeExtra(\"przerwij_test\"); Rozmowa.test(this, pt); return; }\n"
     "        String voice = i.getStringExtra(\"voice\");"),
])

# nagrane zdanie Hexy do proby w telefonie (z pamieci glosu na serwerze - zero kredytow)
probka = os.path.join(tu, "przerwij_test.pcm")
if not os.path.exists(probka):
    kand = sorted(p for p in glob.glob(r"C:\Hexa\rdzen\glos_cache\*.pcm") if 200000 <= os.path.getsize(p) <= 300000)
    if kand:
        shutil.copy(kand[0], probka)
if os.path.exists(probka):
    shutil.copy(probka, os.path.join(b, "assets", "przerwij_test.pcm"))
else:
    print("UWAGA: brak probki przerwij_test.pcm (proba w telefonie nie zagra)")

# nazwa wersji z literka "p" (widac w telefonie, ze to wersja z przerywaniem). versionCode BEZ zmian:
# dzieki temu stara wersje APK da sie wgrac z powrotem zwyklym "adb install -r" (bez kasowania danych Hexy).
mf = os.path.join(b, "AndroidManifest.xml"); m = open(mf, encoding="utf-8").read()
m2 = re.sub(r'android:versionName="([^"]+)"', lambda x: 'android:versionName="%s"' % (x.group(1) if x.group(1).endswith("p") else x.group(1) + "p"), m, count=1)
open(mf, "w", encoding="utf-8", newline="").write(m2)
print("przerywanie OK")
