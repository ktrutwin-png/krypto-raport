import subprocess, os, sys
D = os.path.dirname(os.path.abspath(__file__)); R = os.path.dirname(os.path.dirname(D))
L = [
 ("g1", "Twenty-four predictions for 2027 are going viral. The Economist published ten."),
 ("g2", "The viral list reads the cover like a prophecy: a global stock crash, a banking crisis, a financial reset, a new world order."),
 ("g3", "Here is what the magazine actually named. The post-Trump era, Iran's aftershocks, record heat, an A.I. backlash, Europe's populist right, bond-market pressure, Taiwan, weight-loss drugs, cheaper space launches, and Hollywood."),
 ("h1", "I checked the ten against the source. Not among them: a financial reset, digital currencies, or a new world order."),
 ("g5", "Some points got stretched. The report flags rising crash risk from A.I. debt, not a global crash. And a reported 2027 readiness deadline for China's army, not an invasion."),
 ("g6", "For gold traders, three themes matter: bond yields, Iran, and Taiwan. Gold sits near three thousand six hundred thirty dollars today. Rising yields often press gold. Risk headlines often lift it."),
 ("g7", "The lesson: a cover is a picture. The report is the text. Before you share a prediction, open the source and count. Tomorrow, back to gold lessons."),
]
log = open(os.path.join(D, "tts29.log"), "w")
for n, t in L:
    if n.startswith("h"): a = ["--glos", "en-GB-SoniaNeural", "--rate", "-10%", "--pitch", "+0Hz"]
    else: a = ["--glos", "en-US-ChristopherNeural", "--rate", "+0%", "--pitch", "-14Hz"]
    r = subprocess.run([sys.executable, os.path.join(R, "tools", "reel", "lektor.py"), "-f", os.path.join(D, n + ".wav"), "-t", t] + a, capture_output=True, text=True)
    log.write(f"{n} rc={r.returncode} {r.stderr}\n"); log.flush()
os.chdir(R)
for c in (["git", "stash"], ["git", "pull", "--rebase"], ["git", "add", "out/2026-12-24-18"], ["git", "commit", "-m", "18:00 24.12: glosy Day 29 (serwer edge-tts)"], ["git", "push"], ["git", "stash", "pop"]):
    r = subprocess.run(c, capture_output=True, text=True); log.write(" ".join(c) + f" rc={r.returncode} {r.stdout[-300:]} {r.stderr[-300:]}\n"); log.flush()
log.write("DONE\n"); log.close()
