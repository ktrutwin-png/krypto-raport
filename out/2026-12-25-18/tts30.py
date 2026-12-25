import subprocess, os, sys
D = os.path.dirname(os.path.abspath(__file__)); R = os.path.dirname(os.path.dirname(D))
L = [
 ("g1", "Christmas Day. Gold moved just six dollars. On Thursday, it swung fifty-eight."),
 ("h1", "Gold is near three thousand six hundred forty. U.S. and London markets are closed today."),
 ("g2", "Holiday candles are thin. Spreads get wider, and a quiet chart proves nothing. Your step: mark Thursday's high and low, then wait for full volume on Monday. Tomorrow: the trap of the week."),
]
log = open(os.path.join(D, "tts30.log"), "w")
for n, t in L:
    if n.startswith("h"): a = ["--glos=en-GB-SoniaNeural", "--rate=-10%", "--pitch=+0Hz"]
    else: a = ["--glos=en-US-ChristopherNeural", "--rate=+0%", "--pitch=-14Hz"]
    r = subprocess.run([sys.executable, os.path.join(R, "tools", "reel", "lektor.py"), "-f", os.path.join(D, n + ".wav"), "-t", t] + a, capture_output=True, text=True)
    log.write(f"{n} rc={r.returncode} {r.stderr}\n"); log.flush()
os.chdir(R)
for c in (["git", "add", "out/2026-12-25-18"], ["git", "commit", "-m", "18:00 25.12: glosy Day 30", "--", "out/2026-12-25-18"], ["git", "pull", "--rebase", "--autostash"], ["git", "push"]):
    r = subprocess.run(c, capture_output=True, text=True); log.write(" ".join(c) + f" rc={r.returncode} {r.stdout[-300:]} {r.stderr[-300:]}\n"); log.flush()
log.write("DONE\n"); log.close()
