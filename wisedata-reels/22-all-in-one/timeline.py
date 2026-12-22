"""vo/take.wav + vo/words.json -> timeline.json and out/vo_track.wav. The take is cut only in silences between cues, to set the pauses."""
import json, os, numpy as np, soundfile as sf
CUES = [(k, 1) for k in ("hook", "one", "copy", "brain", "ask", "sales", "talk", "legal", "safe", "sign", "brand")]
GAP = {"hook": .3, "one": .5, "copy": .45, "brain": .5, "ask": .55, "sales": .85, "talk": .95, "legal": .85, "safe": .5, "sign": .55, "brand": .6}; TAIL = 1.7
W = json.load(open("vo/words.json")); a, sr = sf.read("vo/take.wav", dtype="float32"); a = a if a.ndim == 1 else a.mean(1)
sents, i = [], 0                                       # one script line is one cue
for line in open("script.txt").read().strip().replace("match. You", "match.\nYou").split("\n"): n = len(line.split()); sents.append(W[i:i + n]); i += n
assert len(sents) == sum(n for _, n in CUES), len(sents)
env = np.convolve(np.abs(a), np.ones(240) / 240, "same")
def edge(t0, t1):                                     # middle of the longest real silence around a word boundary
    i, j = int((t0 - .2) * sr), int((t1 + .25) * sr); q = np.append(env[i:j] < .004, False); st, best = None, (0, 0)
    for k, v in enumerate(q):
        if v and st is None: st = k
        if not v and st is not None: best = max(best, (k - st, st)); st = None
    assert best[0] > .1 * sr, f"no silence to cut near {t0:.2f}s"
    print(f"cut at {(i + best[1] + best[0] / 2) / sr:.2f}, silence {best[0] / sr:.2f}s"); return i + best[1] + best[0] // 2
groups, k = [], 0
for name, n in CUES: groups.append((name, sents[k:k + n])); k += n
cuts = [0] + [edge(g[1][-1][-1][2] - .05, h[1][0][0][1] + .05) for g, h in zip(groups, groups[1:])] + [len(a)]
thr = .012; t, cues, clips = 0., {}, []
for (name, ss), i, j in zip(groups, cuts, cuts[1:]):
    seg = a[i:j]; e = np.convolve(np.abs(seg), np.ones(240) / 240, "same"); nz = np.where(e > thr * .5)[0]; s0, s1 = max(0, nz[0] - int(.04 * sr)), min(len(seg), nz[-1] + int(.12 * sr))
    seg = seg[s0:s1].copy(); f = int(.01 * sr); seg[:f] *= np.linspace(0, 1, f); seg[-f * 6:] *= np.linspace(1, 0, f * 6)
    t += GAP[name]; off = t - (i + s0) / sr; clips.append((t, seg)); end = t + len(seg) / sr
    ws = [[w[0], round(max(t, w[1] + off), 3)] for s in ss for w in s]
    cues[name] = {"start": round(t, 3), "end": round(end, 3), "text": " ".join(w[0] for w in ws), "words": ws, "sentences": [{"text": " ".join(w[0] for w in s), "start": round(max(t, s[0][1] + off), 3), "end": round(min(end, s[-1][2] + off), 3)} for s in ss]}
    t = end
DUR = round(t + TAIL, 2); cues["impact"] = round(cues["one"]["start"] - .3, 3)
json.dump({"dur": DUR, "cues": cues}, open("timeline.json", "w"), indent=1)
SR = 48000; tr = np.zeros((int(DUR * SR), 2), np.float32)
for at, s in clips:
    n = int(len(s) * SR / sr); X = np.fft.rfft(s); Y = np.zeros(n // 2 + 1, complex); m = min(len(X), len(Y)); Y[:m] = X[:m]; y = np.fft.irfft(Y, n) * n / len(s); i = int(at * SR); tr[i:i + n] += y[:len(tr) - i, None]
tr *= .7 / np.abs(tr).max(); os.makedirs("out", exist_ok=True); sf.write("out/vo_track.wav", tr, SR)
print("duration", DUR, {k: (v["start"], v["end"]) for k, v in cues.items() if isinstance(v, dict)})
