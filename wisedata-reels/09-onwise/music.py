"""Original background music + sound effects for Reel 09 (OnWise), synthesised from scratch (no samples, no third-party audio).
100 BPM, D major, progression D – Bm – G – A: light and optimistic, matching the OnWise light design. The beat enters with
the decisions scene; soft clicks follow every tap on screen. Music is ducked under the voiceover.
Output: out/music_sfx.wav"""
import json, re, numpy as np, soundfile as sf

TL = json.load(open("timeline.json")); C = TL["cues"]; DUR = TL["dur"]
SR = 48000; N = int(DUR * SR); T = np.arange(N) / SR
rng = np.random.default_rng(11)
BPM = 100; BEAT = 60 / BPM; BAR = 4 * BEAT
IMP = C["impact"]; END = C["brand"]["start"] - .05            # beat stops when the brand appears

def wf(cue, pre, n=0):
    L = [w[1] for w in C[cue]["words"] if re.sub(r"[^a-z0-9']", "", w[0].lower()).startswith(pre)]
    return L[min(n, len(L) - 1)] if L else C[cue]["start"]
def s(name): return C[name]["start"]
def e(name): return C[name]["end"]
def bars_from(t0, t1):                                     # bar start times on the grid anchored at IMP
    k0 = int(np.floor((t0 - IMP) / BAR)); out = []
    for k in range(k0, 200):
        b = IMP + k * BAR
        if b >= t1: break
        if b + BAR > t0: out.append((k, b))
    return out

def mtof(m): return 440 * 2 ** ((m - 69) / 12)
CHORDS = [[50, 54, 57, 62], [47, 50, 54, 59], [43, 47, 50, 55], [45, 49, 52, 57]]   # D Bm G A (midi)
ROOTS = [38, 35, 43, 45]

def fft_filter(x, lo=None, hi=None, order=2):
    X = np.fft.rfft(x, axis=0); f = np.fft.rfftfreq(len(x), 1 / SR)[:, None] if x.ndim == 2 else np.fft.rfftfreq(len(x), 1 / SR)
    g = np.ones_like(f)
    if hi: g = g / np.sqrt(1 + (f / hi) ** (2 * order))
    if lo: g = g / np.sqrt(1 + (lo / np.maximum(f, 1e-3)) ** (2 * order))
    return np.fft.irfft(X * g, n=len(x), axis=0)

def place(buf, at, sig, gain=1., pan=0.):
    i = int(round(at * SR))
    if i >= N: return
    if i < 0: sig = sig[-i:]; i = 0
    j = min(N, i + len(sig)); sig = sig[:j - i] * gain
    buf[i:j, 0] += sig * np.sqrt((1 - pan) / 2) * 1.414; buf[i:j, 1] += sig * np.sqrt((1 + pan) / 2) * 1.414

def adsr(n, a, d, sus, r):
    t = np.arange(n) / SR; L = n / SR
    env = np.where(t < a, t / max(a, 1e-4), sus + (1 - sus) * np.exp(-(t - a) / max(d, 1e-4)))
    return env * np.clip((L - t) / max(r, 1e-4), 0, 1)

def saw(f, n, detune=0.):
    t = np.arange(n) / SR; out = np.zeros(n); K = int(min(40, 9000 / f))
    ph = rng.uniform(0, 2 * np.pi)
    for k in range(1, K + 1): out += np.sin(2 * np.pi * k * f * (1 + detune) * t + ph * k) / k
    return out * .55

# ---------------- music stems ----------------
pad = np.zeros((N, 2)); arp = np.zeros((N, 2)); bass = np.zeros((N, 2)); drums = np.zeros((N, 2)); fx = np.zeros((N, 2))

# PAD — the whole piece, chords per bar
for k, b in bars_from(0, DUR):
    ch = CHORDS[k % 4]; n = int((BAR + 1.2) * SR)
    for m in ch:
        f = mtof(m); env = adsr(n, .6, 1.5, .8, 1.1)
        place(pad, b, saw(f, n, -.004) * env, .05, -.4); place(pad, b, saw(f, n, .004) * env, .05, .4)
pad_dark = fft_filter(pad, hi=700); pad_bright = fft_filter(pad, hi=2600)
DROP = s("decisions") - .3
mixp = np.interp(T, [0, DROP - .6, DROP + .4, END, DUR], [.3, .3, 1, 1, .35])[:, None]
lvl = np.interp(T, [0, 1.2, DROP, DROP + .1, END, DUR - .8, DUR], [0, .9, 1, 1.1, 1.1, .9, 0])[:, None]
pad = (pad_dark * (1 - mixp) + pad_bright * mixp) * lvl

# ARP — 16th-note plucks over the chord, starts quietly with the question, grows after the drop
def pluck(f, dec=.16):
    n = int(.5 * SR); t = np.arange(n) / SR
    return (np.sin(2 * np.pi * f * t) + .3 * np.sin(2 * np.pi * 2 * f * t) * np.exp(-t * 20) + .15 * np.sin(2 * np.pi * 3 * f * t) * np.exp(-t * 30)) * np.exp(-t / dec) * np.minimum(1, t / .002)
PATTERN = [0, 2, 1, 3, 2, 1, 3, 2, 0, 2, 1, 3, 2, 3, 1, 2]
for k, b in bars_from(.4, END):
    ch = CHORDS[k % 4]
    for i in range(16):
        tt = b + i * BEAT / 4
        if tt < .4 or tt >= END: continue
        g = .045 if tt < DROP else .07
        acc = 1.25 if i % 4 == 0 else 1.
        place(arp, tt, pluck(mtof(ch[PATTERN[i]] + 12)), g * acc, .35 * np.sin(i * .8))
arp = fft_filter(arp, lo=180, hi=5000)

# BASS — 8th-note pulse from the drop
for k, b in bars_from(DROP, END):
    f = mtof(ROOTS[k % 4]); n = int(BEAT / 2 * SR * .95); t = np.arange(n) / SR
    for i in range(8):
        tt = b + i * BEAT / 2
        if tt < DROP or tt >= END: continue
        sig = np.tanh(1.6 * (np.sin(2 * np.pi * f * t) + .25 * np.sin(2 * np.pi * 2 * f * t))) * adsr(n, .005, .12, .55, .04)
        place(bass, tt, sig, .16 if i % 2 == 0 else .11)

# DRUMS — soft kick from the drop, hats from the RUN layer, claps from WORK
def kick():
    n = int(.45 * SR); t = np.arange(n) / SR
    return np.sin(2 * np.pi * (45 * t + 90 / 30 * (1 - np.exp(-t * 30)))) * np.exp(-t / .16) + .2 * rng.standard_normal(n) * np.exp(-t / .004)
def hat(n_dec=.035):
    n = int(.15 * SR); t = np.arange(n) / SR
    return rng.standard_normal(n) * np.exp(-t / n_dec)
def clap():
    n = int(.3 * SR); t = np.arange(n) / SR; env = np.exp(-t / .07)
    for d in (.0, .011, .022): env += .6 * np.exp(-np.maximum(t - d, 0) / .008) * (t >= d)
    return rng.standard_normal(n) * env * .5
H = np.zeros((N, 2)); K = np.zeros((N, 2)); CL = np.zeros((N, 2))
for k, b in bars_from(DROP, END):
    for i in range(4):
        tt = b + i * BEAT
        if DROP - .01 <= tt < END: place(K, tt, kick(), .38)
        if s("times") - .05 <= tt < END and i in (1, 3): place(CL, tt, clap(), .12)
    for i in range(8):
        tt = b + i * BEAT / 2 + BEAT / 4
        if s("client") <= tt < END: place(H, tt, hat(.03 if i % 2 else .05), .05, .25 if i % 2 else -.25)
    for i in range(16):                                       # extra 16th hats for the final lift
        tt = b + i * BEAT / 4
        if s("result") <= tt < END and i % 2 == 1: place(H, tt, hat(.015), .03, .4)
drums = K + fft_filter(H, lo=7000) + fft_filter(CL, lo=900, hi=8000)

# ---------------- sound effects (on-screen events) ----------------
def riser(length, f0=400, f1=6000):
    n = int(length * SR); x = rng.standard_normal(n); out = np.zeros(n); blk = 2400
    for j in range(0, n, blk):
        p = j / n; out[j:j + blk] = fft_filter(x[j:j + blk], hi=f0 + (f1 - f0) * p ** 2)
    return out * np.linspace(0, 1, n) ** 2.2
def boom():
    n = int(2.2 * SR); t = np.arange(n) / SR
    return np.sin(2 * np.pi * (38 * t + 60 / 8 * (1 - np.exp(-t * 8)))) * np.exp(-t / .7) + .4 * fft_filter(rng.standard_normal(n), hi=900) * np.exp(-t / .25)
def chime(f, dec=1.4):
    n = int(2.5 * SR); t = np.arange(n) / SR
    return (np.sin(2 * np.pi * f * t) + .4 * np.sin(2 * np.pi * 2.01 * f * t) * np.exp(-t * 3) + .15 * np.sin(2 * np.pi * 3.98 * f * t) * np.exp(-t * 6)) * np.exp(-t / dec) * np.minimum(1, t / .003)
def pop(f=1800):
    n = int(.09 * SR); t = np.arange(n) / SR
    return (np.sin(2 * np.pi * f * t * (1 + 2 * np.exp(-t * 60))) * .7 + .2 * rng.standard_normal(n)) * np.exp(-t / .018)
def whoosh(length):
    n = int(length * SR); x = fft_filter(rng.standard_normal(n), lo=300, hi=3500); env = np.sin(np.linspace(0, np.pi, n)) ** 2
    return x * env

def buzz(length=.35):
    n = int(length * SR); t = np.arange(n) / SR
    return np.sign(np.sin(2 * np.pi * 110 * t)) * .5 * np.exp(-t / .12) * np.minimum(1, t / .004)
def scan(length):
    n = int(length * SR); t = np.arange(n) / SR
    return fft_filter(rng.standard_normal(n), lo=1500, hi=4000) * (.5 + .5 * np.sin(2 * np.pi * 9 * t)) * np.sin(np.linspace(0, np.pi, n))
def click():                                            # a soft UI tap
    n = int(.05 * SR); t = np.arange(n) / SR
    return (np.sin(2 * np.pi * 2400 * t) * .5 + .5 * fft_filter(rng.standard_normal(n), lo=2000, hi=7000)) * np.exp(-t / .006)
EV = json.load(open("take/events.json"))["taps"]
SHOWN = [(17.95, 33.75), (46.95, 53.2), (2.2, 5.6), (35.25, 37.2), (40.2, 41.15), (44.0, 46.3)]
for tp in EV:
    if any(a <= tp["t"] <= b for a, b in SHOWN): place(fx, tp["t"] - .01, click(), .09, (tp["x"] / 195 - 1) * .4)
# elements arriving (cut from the prototype screens) and the phone flying in and out
for tt in [1.75, 2.85, 3.6, 3.72, 5.15, 5.25, 5.35, 5.45, 7.95, 8.6, 10.3, 11.45, 12.8, 13.75, 14.6, 16.5, 33.85, 34.9, 39.9, 41.35, 42.45, 43.85]:
    place(fx, tt + .05, pop(1500 + 400 * ((int(tt * 10)) % 3)), .045, ((int(tt * 7)) % 5 - 2) * .15)
for tt in [5.0, 13.55, 41.5]: place(fx, tt - .35, whoosh(.6), .05)
for a, b in [(17.95, 33.75), (46.95, 53.2)]: place(fx, a - .1, whoosh(.9), .08); place(fx, b - .7, whoosh(.8), .06)
for tt in [10.45, 11.6, 12.95, 6.3, 6.95]: place(fx, tt, chime(mtof(86), .5), .03)
# lift-outs: a card rises off the glass
for tt in [19.55, 26.75, 29.6, 50.1]: place(fx, tt, whoosh(.45), .045); place(fx, tt + .3, chime(mtof(81), .6), .03)
# calendars: the picked time lands in both
tl = wf("times", "lands"); place(fx, tl, chime(mtof(81), .8), .06); place(fx, tl + .18, chime(mtof(86), .8), .05)
# secure: four cards, each sealed; the post-quantum card arrives
for w in ("messages", "calls", "deals", "documents"): place(fx, wf("secure", w) - .1, pop(1300), .06)
te = wf("secure", "encrypted")
for i in range(4): place(fx, te + i * .1, pop(900 + 60 * i), .06, (i - 1.5) * .2)
place(fx, te + .45, chime(mtof(81), 1.0), .05)
place(fx, wf("secure", "files") - .4, whoosh(.8), .07); place(fx, wf("secure", "hybrid"), chime(mtof(86), 1.2), .06)
# result: whoosh into the title, ticks on each line
place(fx, s("result") - .6, whoosh(.9), .12)
for w in C["result"]["words"][1:]: place(fx, w[1], pop(3000), .05)
# brand: riser + final chord (D add9) and the logo landing
place(fx, s("brand") - 1.0, riser(1.0, 600, 9000), .1)
place(fx, s("brand"), boom(), .22)
for m, g in [(38, .2), (50, .14), (57, .12), (62, .1), (64, .07), (66, .06)]:
    n = int((DUR - s("brand")) * SR); place(fx, s("brand"), saw(mtof(m), n) * adsr(n, .02, 1.5, .5, 1.2), g * .5)
fx = fft_filter(fx, lo=30, hi=12000)

music = pad + arp + bass + drums * .9
# ---------------- ducking under the voice ----------------
vo, _ = sf.read("out/vo_track.wav"); v = np.abs(vo).mean(1)
win = int(.03 * SR); v = np.convolve(v, np.ones(win) / win, "same")
env = np.zeros(N); a_att, a_rel = np.exp(-1 / (.03 * SR)), np.exp(-1 / (.35 * SR)); y = 0.
vv = np.minimum(1, v / (np.percentile(v[v > 1e-3], 70) + 1e-9))
for i in range(0, N, 48):                          # control rate 1 kHz is plenty
    x = vv[i]; y = (a_att if x > y else a_rel) ** 48 * y + (1 - (a_att if x > y else a_rel) ** 48) * x; env[i:i + 48] = y
duck = (1 - .5 * env)[:, None]
out = music * duck + fx
out *= np.clip((DUR - T) / .6, 0, 1)[:, None]
out = out / np.max(np.abs(out)) * .85
sf.write("out/music_sfx.wav", out.astype(np.float32), SR)
print("out/music_sfx.wav", DUR, "s")
