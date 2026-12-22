"""Takes + word times -> timeline_{a,b,c}.json and out/vo_{a,b,c}.wav.
The three openings share one clock: everything after the second line has the same times, so only the opening is rendered three times.
t0 is the first frame of each version. Takes are cut only in the middle of real silences."""
import json, os, math, numpy as np, soundfile as sf
CUES = ["hook", "loss", "built", "task", "agents", "pages", "safe", "proof", "price", "brand"]
GAP = {"hook": .3, "loss": .4, "built": 1.0, "task": .45, "agents": .6, "pages": .75, "safe": 1.25, "proof": .8, "price": .55, "brand": .6}; TAIL = 1.6; LEAD = .3
def load(take, words, script):
    a, sr = sf.read(take, dtype="float32"); W = json.load(open(words)); env = np.convolve(np.abs(a), np.ones(240) / 240, "same"); L, i = [], 0
    for line in open(script).read().strip().split("\n"): n = len(line.split()); L.append(W[i:i + n]); i += n
    def edge(t0, t1):
        i, j = int((t0 - .2) * sr), int((t1 + .25) * sr); q = np.append(env[i:j] < .004, False); st, best = None, (0, 0)
        for k, v in enumerate(q):
            if v and st is None: st = k
            if not v and st is not None: best = max(best, (k - st, st)); st = None
        assert best[0] > .08 * sr, f"no silence to cut near {t0:.2f}s"; return i + best[1] + best[0] // 2
    cuts = [0] + [edge(g[-1][2], h[0][1]) for g, h in zip(L, L[1:])] + [len(a)]; out = []
    for ws, i, j in zip(L, cuts, cuts[1:]):
        nz = np.where(env[i:j] > .006)[0]; s0, s1 = i + max(0, nz[0] - int(.04 * sr)), min(j, i + nz[-1] + int(.12 * sr)); seg = a[s0:s1].copy(); f = int(.01 * sr); seg[:f] *= np.linspace(0, 1, f); seg[-4 * f:] *= np.linspace(1, 0, 4 * f)
        out.append((seg, s0 / sr, ws))
    return out, sr
def cue(c, t, sr):
    seg, s0, ws = c; end = t + len(seg) / sr
    return {"start": round(t, 3), "end": round(end, 3), "text": " ".join(w[0] for w in ws), "words": [[w[0], round(min(end, max(t, w[1] - s0 + t)), 3)] for w in ws]}
A, sr = load("vo/take_a.wav", "vo/words_a.json", "script.txt"); t = 0; base = {}; clips = {}
for k, c in zip(CUES, A): t += GAP[k]; base[k] = cue(c, t, sr); clips[k] = (t, c[0]); t = base[k]["end"]
DUR = round(t + TAIL, 2); SR = 48000; peak = max(np.abs(c[0]).max() for c in A)
for v in "abc":
    C, K = dict(base), dict(clips)
    if v != "a":
        B, _ = load(f"vo/take_{v}.wav", f"vo/words_{v}.json", f"hook_{v}.txt"); g = np.sqrt((A[1][0] ** 2).mean() / (B[1][0] ** 2).mean()); t1 = base["loss"]["end"] - len(B[1][0]) / sr; t0 = t1 - GAP["loss"] - len(B[0][0]) / sr
        for k, c, at in (("hook", B[0], t0), ("loss", B[1], t1)): C[k] = cue(c, at, sr); K[k] = (at, c[0] * g)
    T0 = math.floor((C["hook"]["start"] - LEAD) * 30 + 1e-6) / 30; C["impact"] = round(base["built"]["start"] - .3, 3)
    json.dump({"dur": DUR, "t0": T0, "cues": C}, open(f"timeline_{v}.json", "w"), indent=1)
    tr = np.zeros((int(DUR * SR), 2), np.float32)
    for at, s in K.values():
        n = int(len(s) * SR / sr); X = np.fft.rfft(s); Y = np.zeros(n // 2 + 1, complex); m = min(len(X), len(Y)); Y[:m] = X[:m]; y = np.fft.irfft(Y, n) * n / len(s); i = int(at * SR); y = y[:len(tr) - i]; tr[i:i + n] += y[:, None]
    os.makedirs("out", exist_ok=True); sf.write(f"out/vo_{v}.wav", tr[int(round(T0 * SR)):] * .7 / peak, SR); print(v, "length", round(DUR - T0, 2), "t0", round(T0, 3), {k: (x["start"], x["end"]) for k, x in C.items() if isinstance(x, dict)} if v == "a" else (C["hook"]["start"], C["loss"]["start"]))
