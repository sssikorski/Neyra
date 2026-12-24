"""Word times measured from the recording (Whisper), matched to the script. Usage: python align.py WHISPER TAKE.wav SCRIPT.txt WORDS.json"""
import json, re, difflib, sys, numpy as np, soundfile as sf
from faster_whisper import WhisperModel
a, sr = sf.read(sys.argv[2]); x = np.interp(np.arange(int(len(a) * 16000 / sr)) * sr / 16000, np.arange(len(a)), a).astype(np.float32)
m = WhisperModel(sys.argv[1], device="cpu", compute_type="int8")
heard = [(w.word.strip(), w.start, w.end) for s in m.transcribe(x, word_timestamps=True, beam_size=5)[0] for w in s.words]
# Whisper sometimes stops before the last sentence: listen to the rest on its own
if len(x) / 16000 - heard[-1][2] > 1.2:
    o = heard[-1][2] + .05; heard += [(w.word.strip(), w.start + o, w.end + o) for s in m.transcribe(x[int(o * 16000):], word_timestamps=True, beam_size=5)[0] for w in s.words]
# the voice says "On Wise" for OnWise and "on wise dot A I" for the address: join them back into one word
j = []
for w, s, e in heard:
    k = re.sub(r"[^a-z]", "", w.lower())
    if j and k in ("wise", "wiseai", "wisedotai") and re.sub(r"[^a-z]", "", j[-1][0].lower()) == "on": j[-1] = ("on" + k.replace("dot", ""), j[-1][1], e)
    elif j and k in ("ai", "dotai", "dot", "a", "i") and j[-1][0].startswith("onwise") and len(j) > 100: j[-1] = ("onwiseai", j[-1][1], e)
    else: j.append((w, s, e))
heard = j
n = lambda s: {"20": "twenty", "90": "ninety", "2": "two", "1": "one"}.get(re.sub(r"[^a-z0-9]", "", s.lower()), re.sub(r"[^a-z0-9]", "", s.lower()))
script = open(sys.argv[3]).read().split(); H = [n(h[0]) for h in heard]; W = [n(w) for w in script]; t = [None] * len(W); miss = []
for op, i0, i1, j0, j1 in difflib.SequenceMatcher(None, W, H, autojunk=False).get_opcodes():
    if op == "equal": 
        for k in range(i1 - i0): t[i0 + k] = heard[j0 + k][1:]
    else:
        miss.append((script[i0:i1], [h[0] for h in heard[j0:j1]]))
        if i1 > i0 and j1 > j0:
            s, e = heard[j0][1], heard[j1 - 1][2]; d = (e - s) / (i1 - i0)
            for k in range(i1 - i0): t[i0 + k] = (s + d * k, s + d * (k + 1))
# "one dollar" can be heard as "$1": a word left without a time takes the second half of the word before it
for i in range(1, len(t)):
    if not t[i] and t[i - 1] and t[i - 1][1] - t[i - 1][0] > .25: s, e = t[i - 1]; t[i - 1] = (s, (s + e) / 2); t[i] = ((s + e) / 2, e)
assert all(t), [script[i] for i, v in enumerate(t) if not v]
json.dump([[w, round(float(s), 3), round(float(e), 3)] for w, (s, e) in zip(script, t)], open(sys.argv[4], "w"))
print("differences from the script:", miss or "none")
