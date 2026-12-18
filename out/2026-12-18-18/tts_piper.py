import sys, json, re, wave, io, numpy as np
from piper import PiperVoice
from piper.config import SynthesisConfig
def synth(model, text, out, ls):
    v = PiperVoice.load(model); sr = v.config.sample_rate
    parts = re.findall(r'[^,.:;]+[,.:;]?', text)
    audio = []; words = []; t = 0.0
    for p in parts:
        p = p.strip()
        if not p: continue
        chunks = list(v.synthesize(p, syn_config=SynthesisConfig(length_scale=ls)))
        a = np.concatenate([c.audio_float_array for c in chunks])
        nz = np.where(np.abs(a) > 0.02)[0]
        a = a[max(0, nz[0] - int(.02*sr)): nz[-1] + int(.04*sr)]
        d = len(a) / sr; ws = p.rstrip(',.:;').split(); L = sum(len(w) + 1 for w in ws); c = 0
        for w in ws:
            s = t + d * c / L; c += len(w) + 1; words.append([round(s, 3), round(t + d * c / L - .03, 3), w])
        audio.append(a); t += d
        pause = .28 if p[-1] in '.:' else (.12 if p[-1] in ',;' else 0)
        audio.append(np.zeros(int(pause * sr))); t += pause
    x = np.concatenate(audio); x = x / max(1e-6, np.abs(x).max()) * .9
    w = wave.open(out, 'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr); w.writeframes((x * 32767).astype(np.int16).tobytes()); w.close()
    json.dump({"tekst": text, "slowa": words}, open(out + ".words.json", "w"), ensure_ascii=False)
    print(out, round(t, 2))
synth(sys.argv[1], sys.argv[2], sys.argv[3], float(sys.argv[4]))
