"""Original music + sound design for Reel 07 (One Task. Five Steps.), STYLE B 'Electric Paper'. Synthesised from scratch, no samples.
Music 'Precision': 118 BPM, Fmaj7 - G6 - Am7 - Cmaj9, FM mallets, a round sub with sidechain, rim, shaker, soft claps.
The grid is anchored to the blue flood (IMP), so the drop lands on it. Hook: mallets and a ticking clock, no drums.
PRIVATE (ink) is a breakdown: drums thin out to rim and shaker. RESULT adds 16th shakers for the lift.
Sound design is tactile foley: key clicks, paper swipes on every colour wipe, magnetic snaps for things landing on the grid,
glass taps for passes and approvals, and an air swell into the flood. Music is ducked under the voice.
Output: out/music_sfx.wav"""
import json, re, numpy as np, soundfile as sf

TL = json.load(open("timeline.json")); C = TL["cues"]; DUR = TL["dur"]
SR = 48000; N = int(DUR * SR); T = np.arange(N) / SR
rng = np.random.default_rng(17)
BPM = 118; BEAT = 60 / BPM; BAR = 4 * BEAT
IMP = C["impact"]; END = C["brand"]["start"] - .05
WIPE = .35
def wf(cue, pre, n=0):
    L = [w[1] for w in C[cue]["words"] if re.sub(r"[^a-z0-9']", "", w[0].lower()).startswith(pre)]
    return L[min(n, len(L) - 1)] if L else C[cue]["start"]
def s(k): return C[k]["start"]
def q8(t0): return IMP + np.ceil((t0 - IMP) / (BEAT / 2) - .001) * (BEAT / 2)
mtof = lambda m: 440 * 2 ** ((m - 69) / 12)
def filt(sig, lo=None, hi=None, order=2):
    X = np.fft.rfft(sig, axis=0); f = np.fft.rfftfreq(len(sig), 1 / SR)
    if sig.ndim == 2: f = f[:, None]
    g = np.ones_like(f)
    if hi: g = g / np.sqrt(1 + (f / hi) ** (2 * order))
    if lo: g = g / np.sqrt(1 + (lo / np.maximum(f, 1e-3)) ** (2 * order))
    return np.fft.irfft(X * g, n=len(sig), axis=0)
def place(buf, at, sig, gain=1., pan=0.):
    i = int(round(at * SR))
    if i >= N: return
    if i < 0: sig = sig[-i:]; i = 0
    j = min(N, i + len(sig)); sig = sig[:j - i] * gain
    buf[i:j, 0] += sig * np.sqrt((1 - pan) / 2) * 1.414; buf[i:j, 1] += sig * np.sqrt((1 + pan) / 2) * 1.414
def beats(t0, t1, step):
    k = np.ceil((t0 - IMP) / step - 1e-6); out = []
    while True:
        b = IMP + k * step
        if b >= t1: return out
        out.append((int(k), b)); k += 1

# ---------------- instruments ----------------
def mallet(f, d=.9, bright=3.2):
    n = int(d * SR); t = np.arange(n) / SR; I = bright * np.exp(-t * 14)
    return np.sin(2 * np.pi * f * t + I * np.sin(2 * np.pi * f * 3.5 * t)) * np.exp(-t * 5.5) * np.minimum(1, t / .002)
def sub(f, d):
    n = int(d * SR); t = np.arange(n) / SR
    return np.sin(2 * np.pi * f * t) * np.minimum(1, t / .01) * np.minimum(1, (d - t) / .05)
def kick():
    n = int(.35 * SR); t = np.arange(n) / SR
    return np.sin(2 * np.pi * (48 * t + 70 / 25 * (1 - np.exp(-t * 25)))) * np.exp(-t / .12)
def rim():
    n = int(.06 * SR); t = np.arange(n) / SR
    return (np.sin(2 * np.pi * 1700 * t) * .6 + filt(rng.standard_normal(n), lo=2000)) * np.exp(-t / .008)
def shaker(d=.08):
    n = int(d * SR); t = np.arange(n) / SR
    return filt(rng.standard_normal(n), lo=6000) * np.sin(np.pi * t / t[-1]) ** 2
def clap():
    n = int(.25 * SR); t = np.arange(n) / SR; e = np.exp(-t / .05)
    for d in (0, .01, .02): e += .5 * np.exp(-np.maximum(t - d, 0) / .006) * (t >= d)
    return filt(rng.standard_normal(n), lo=1000, hi=7000) * e * .5
def clock():
    n = int(.05 * SR); t = np.arange(n) / SR
    return (np.sin(2 * np.pi * 2600 * t) + .5 * np.sin(2 * np.pi * 5200 * t)) * np.exp(-t / .006) + .3 * filt(rng.standard_normal(n), lo=3000) * np.exp(-t / .003)
# ---------------- sound design ----------------
def key_click():
    n = int(.04 * SR); t = np.arange(n) / SR
    return filt(rng.standard_normal(n), lo=2500) * np.exp(-t / .003) + .4 * np.sin(2 * np.pi * (3000 + 400 * rng.random()) * t) * np.exp(-t / .006)
def paper(d=.4):
    n = int(d * SR); env = np.sin(np.linspace(0, np.pi, n)) ** 1.5
    return filt(rng.standard_normal(n), lo=1500, hi=9000) * env * (.6 + .4 * np.sin(np.linspace(0, 40, n)))
def snap(f=110):
    n = int(.18 * SR); t = np.arange(n) / SR
    return np.sin(2 * np.pi * f * t) * np.exp(-t / .03) + .5 * filt(rng.standard_normal(n), lo=3000) * np.exp(-t / .004)
def glass(f=2093, dec=.5):
    n = int(1.6 * SR); t = np.arange(n) / SR
    return (np.sin(2 * np.pi * f * t) + .5 * np.sin(2 * np.pi * f * 2.76 * t) * np.exp(-t * 4)) * np.exp(-t / dec) * np.minimum(1, t / .001)
def swell(d=1.4):
    n = int(d * SR); t = np.arange(n) / SR; x = np.zeros(n)
    for j in range(0, n, 2400): x[j:j + 2400] = filt(rng.standard_normal(min(2400, n - j)), lo=300, hi=500 + 7000 * (j / n) ** 2)
    tone = np.sin(2 * np.pi * np.cumsum(mtof(48) * (.25 + .75 * (t / d) ** .5)) / SR) * .4
    return (x * .7 + tone) * (t / d) ** 2.5
def thud():
    n = int(.6 * SR); t = np.arange(n) / SR
    return np.sin(2 * np.pi * (42 * t + 40 / 10 * (1 - np.exp(-t * 10)))) * np.exp(-t / .2)
def switch():
    n = int(.07 * SR); t = np.arange(n) / SR
    return np.sin(2 * np.pi * 900 * t) * np.exp(-t / .01) + .4 * filt(rng.standard_normal(n), lo=2000) * np.exp(-t / .004)

mus = np.zeros((N, 2)); drm = np.zeros((N, 2)); fx = np.zeros((N, 2))
CH = [[53, 57, 60, 64], [55, 59, 62, 64], [57, 60, 64, 67], [48, 55, 62, 64]]
ROOT = [41, 43, 45, 36]; PAT = [0, 2, 1, 3, 2, 1, 3, 2]
BRK0, BRK1 = s("private") - .15, s("ready") - .15          # ink breakdown
# mallets over the whole piece (softer in the hook)
for k, b in beats(0, END, BEAT / 2):
    bar = int(np.floor(k / 8)) % 4; i = k % 8; ch = CH[bar]
    g = (.07 if b < IMP else .11) * (1.3 if i % 4 == 0 else 1)
    place(mus, b, mallet(mtof(ch[PAT[i]] + 12), bright=2.2 if b < IMP else 3.2), g, .4 * np.sin(k))
# sub, kick, clap from the flood
for k, b in beats(IMP, END, BEAT):
    bar = int(np.floor(k / 4)) % 4; i = k % 4; brk = BRK0 <= b < BRK1
    place(mus, b, sub(mtof(ROOT[bar]), BEAT * .9), .2 if brk else .32)
    if not brk: place(drm, b, kick(), .55)
    if i in (1, 3) and not brk: place(drm, b, clap(), .18)
for k, b in beats(IMP, END, BEAT / 2):
    off = b + BEAT / 4
    place(drm, off, rim() if k % 2 else shaker(), .11 if k % 2 else .07, .3 if k % 2 else -.3)
for k, b in beats(s("result") - .2, END, BEAT / 4):
    if k % 2: place(drm, b, shaker(.05), .04, .4)
# the hook: a clock ticks on the beat until the flood
for k, b in beats(0, IMP - .4, BEAT): place(fx, b, clock(), .07 if k % 2 else .1, .2)
# sidechain
env = np.ones(N)
for k, b in beats(IMP, END, BEAT):
    i = int(b * SR); m = min(N - i, int(.3 * SR))
    if m > 0: env[i:i + m] = np.minimum(env[i:i + m], .55 + .45 * np.linspace(0, 1, m) ** .6)
mus *= env[:, None]

# ---------------- sound design on screen events ----------------
for w in ("client", "six"): place(fx, wf("hook1", w) - .25, paper(.3), .08)
for w in ("read", "build", "write", "check"):
    t0 = wf("hook2", w) - .15; place(fx, t0, snap(140), .14); place(fx, t0 + .15, key_click(), .1)
place(fx, IMP - WIPE - 1.05, swell(1.4), .28); place(fx, IMP, thud(), .45); place(fx, IMP, snap(90), .3)
tt0, tt1 = IMP + .4, s("turn") + 1.5
for j in range(44): place(fx, tt0 + (tt1 - tt0) * j / 44, key_click(), .09, (j % 3 - 1) * .25)
place(fx, q8(wf("turn", "one") - .2), snap(120), .2)
for i in range(5): place(fx, q8(wf("plan", "plan") - .1) + i * .05, snap(160 + 10 * i), .12)
for i in range(5): place(fx, q8(wf("plan", "agent") - .2) + i * .05, key_click(), .06)
place(fx, q8(wf("plan", "six") - .1), snap(120), .18)
for t in (wf("parallel", "chronology") + .2, wf("parallel", "chronology") + .5): place(fx, t, glass(2637, .35), .07)
place(fx, s("review") - .55, glass(3136, .35), .05)
# wipes: an air swish each
for t in (s("review") - .15, s("private") - .15, s("ready") - .15, s("result") - .2): place(fx, t - .05, paper(.45), .16)
# review: the counter ticks, the strike, the redo, 91
ts = wf("review", "scores")
for j in range(18): place(fx, ts - .1 + .8 * (j / 18) ** .6, key_click(), .05)
tr = wf("review", "redone"); place(fx, tr, paper(.35), .12); place(fx, q8(tr - .1), snap(130), .16)
place(fx, tr + 1.1, glass(2093), .1); place(fx, tr + 1.15, glass(2637), .07)
# private: the switch, nine locks
place(fx, wf("private", "choose") - .1, switch(), .14)
te = wf("private", "encrypted")
for i in range(9): place(fx, te - .1 + i * .06, snap(300 + 20 * i), .06, (i % 3 - 1) * .3)
# ready: draft lines, the approval, the tap
place(fx, s("ready") + .3, paper(.5), .07)
place(fx, q8(wf("ready", "writing") - .2), snap(140), .14)
ty = wf("ready", "yes"); place(fx, ty + .2, switch(), .14)
for f, g, d in ((2093, .1, 0), (2637, .08, .05), (3136, .07, .1)): place(fx, ty + .35 + d, glass(f, .7), g)
# result: snap per line; brand: final chord
for wi in (0, 2, 4): place(fx, C["result"]["words"][wi][1] - .1, snap(120), .16)
place(fx, s("brand") - .5, swell(.6), .1)
for m_, g in ((41, .16), (53, .1), (57, .09), (60, .08), (64, .07), (69, .05)):
    place(fx, q8(s("brand") - .05), mallet(mtof(m_ + 12), 3.0, 2.0), g)
place(fx, q8(s("brand") - .05), glass(2093, 1.0), .08)
fx = filt(fx, lo=30, hi=14000)

music = mus + drm * .85
vo, _ = sf.read("out/vo_track.wav"); v = np.abs(vo).mean(1)
win = int(.03 * SR); v = np.convolve(v, np.ones(win) / win, "same")
envd = np.zeros(N); a_att, a_rel = np.exp(-1 / (.03 * SR)), np.exp(-1 / (.35 * SR)); y = 0.
vv = np.minimum(1, v / (np.percentile(v[v > 1e-3], 70) + 1e-9))
for i in range(0, N, 48):
    xx = vv[i]; k_ = (a_att if xx > y else a_rel) ** 48; y = k_ * y + (1 - k_) * xx; envd[i:i + 48] = y
out = music * (1 - .5 * envd)[:, None] + fx
out *= np.clip((DUR - T) / .8, 0, 1)[:, None]
out = out / np.max(np.abs(out)) * .85
sf.write("out/music_sfx.wav", out.astype(np.float32), SR)
print("out/music_sfx.wav", DUR, "s")
