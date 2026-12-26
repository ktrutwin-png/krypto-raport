import subprocess, os, sys
D = os.path.dirname(os.path.abspath(__file__)); R = os.path.dirname(os.path.dirname(D))
L = [
 ("g1", "Bitcoin broke fifty thousand on Christmas Day. Then it slipped right back under."),
 ("h1", "The high was about fifty thousand seven hundred. Now it's near forty-nine three hundred."),
 ("g2", "That's the trap of the week. A holiday breakout on thin volume, around a big options expiry. Your step: mark fifty thousand, and wait for a daily close above it, with volume. Tomorrow: gold's map for the new week."),
]
log = open(os.path.join(D, "tts31.log"), "w")
for n, t in L:
    if n.startswith("h"): a = ["--glos=en-GB-SoniaNeural", "--rate=-10%", "--pitch=+0Hz"]
    else: a = ["--glos=en-US-ChristopherNeural", "--rate=+0%", "--pitch=-14Hz"]
    r = subprocess.run([sys.executable, os.path.join(R, "tools", "reel", "lektor.py"), "-f", os.path.join(D, n + ".wav"), "-t", t] + a, capture_output=True, text=True)
    log.write(f"{n} rc={r.returncode} {r.stderr[-300:]}\n"); log.flush()
os.chdir(R)
for c in (["git", "add", "out/2026-12-26-18"], ["git", "commit", "-m", "18:00 26.12: glosy Day 31", "--", "out/2026-12-26-18"], ["git", "pull", "--rebase", "--autostash"], ["git", "push"], ["git", "push", "origin", "HEAD:refs/heads/glosy-day31", "--force"]):
    r = subprocess.run(c, capture_output=True, text=True); log.write(" ".join(c) + f" rc={r.returncode} {r.stdout[-300:]} {r.stderr[-300:]}\n"); log.flush()
log.write("DONE\n"); log.close()
