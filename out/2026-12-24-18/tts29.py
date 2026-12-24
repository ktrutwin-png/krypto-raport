import subprocess, os, sys
D = os.path.dirname(os.path.abspath(__file__)); R = os.path.dirname(os.path.dirname(D))
L = [
 ("g1", "Twenty-four predictions for 2027 are going viral. The Economist published ten."),
 ("g2", "The viral list reads the cover like a prophecy: a stock crash, a banking crisis, a new world order."),
 ("g3", "The magazine named ten themes: the post-Trump era, Iran, record heat, an A.I. backlash, Europe's populists, bond pressure, Taiwan, Ozempic, space, and Hollywood."),
 ("h1", "Not on the list: a financial reset, digital currencies, or a new world order."),
 ("g5", "Some points got stretched. The report flags crash risk from A.I. debt, not a global crash. A reported army deadline, not an invasion."),
 ("g6", "For gold traders: bond yields, Iran and Taiwan. Gold is near three thousand six hundred thirty. Yields often press gold. Risk headlines often lift it."),
 ("g7", "A cover is a picture. The report is the text. Open the source before you share. Tomorrow, back to gold lessons."),
]
log = open(os.path.join(D, "tts29b.log"), "w")
for n, t in L:
    if n.startswith("h"): a = ["--glos=en-GB-SoniaNeural", "--rate=-10%", "--pitch=+0Hz"]
    else: a = ["--glos=en-US-ChristopherNeural", "--rate=+0%", "--pitch=-14Hz"]
    r = subprocess.run([sys.executable, os.path.join(R, "tools", "reel", "lektor.py"), "-f", os.path.join(D, n + ".wav"), "-t", t] + a, capture_output=True, text=True)
    log.write(f"{n} rc={r.returncode} {r.stderr}\n"); log.flush()
os.chdir(R)
for c in (["git", "add", "out/2026-12-24-18"], ["git", "commit", "-m", "18:00 24.12: glosy Day 29 v2 (krotsze, ok. 60 s)", "--", "out/2026-12-24-18"], ["git", "pull", "--rebase", "--autostash"], ["git", "push"]):
    r = subprocess.run(c, capture_output=True, text=True); log.write(" ".join(c) + f" rc={r.returncode} {r.stdout[-300:]} {r.stderr[-300:]}\n"); log.flush()
log.write("DONE\n"); log.close()
