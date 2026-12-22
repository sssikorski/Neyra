"""Original background music + sound effects for Reel 09 (OnWise), synthesised from scratch (no samples, no third-party audio).
100 BPM, D minor, progression Dm – Bb – F – C, the bed of Reels 05–07. The beat enters with the decisions scene;
every sound effect is tied to an on-screen 3D event. Music is ducked under the voiceover.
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
CHORDS = [[50, 53, 57, 62], [46, 50, 53, 58], [53, 57, 60, 65], [48, 52, 55, 60]]   # Dm Bb F C (midi)
ROOTS = [38, 34, 41, 36]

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
def bell(at, m, g=.05, d=1.0, pan=0.): place(fx, at, chime(mtof(m), d), g, pan)
def swell(at, n=.8, g=.08): place(fx, at - n / 2, whoosh(n), g)
# flights between stages
for k in ("decisions", "client", "share", "times", "deal", "ask", "secure", "result"):
    place(fx, s(k) - .68, whoosh(1.05), .15); place(fx, s(k) + .22, boom(), .1)
# intro: three loops close, three groups arrive, four departments light up
for i in range(3): place(fx, .1 + i * .24, scan(1.1), .025, (i - 1) * .4); bell(1.35 + i * .25, [74, 77, 81][i], .05)
place(fx, 1.85, boom(), .16)
for w, p in (("team", -.4), ("clients", .4)):
    for i in range(3): place(fx, wf("intro", w) - .1 + i * .09, pop(900 + 150 * i), .07, p)
for i in range(4): bell(wf("intro", "ai") + i * .13, [74, 77, 81, 86][i], .035, .6, (i - 1.5) * .3)
bell(wf("intro", "finance"), 81, .045, .7, -.5); bell(wf("intro", "sales"), 86, .045, .7, .5)
# decisions: pages rain into three stacks, then one column
for b, w in enumerate(("meetings", "promises", "replies")):
    t0 = wf("decisions", w)
    for i in range(34): place(fx, t0 - .3 + i * .017, pop(2300 + rng.integers(0, 900)), .02, (b - 1) * .5)
    place(fx, t0 + .3, pop(420), .16, (b - 1) * .5); bell(t0 + .3, [74, 77, 81][b], .035, .7, (b - 1) * .5)
swell(wf("decisions", "everything") - .1, .8, .1)
for i in range(6): place(fx, wf("decisions", "everything") + .15 + i * .1, pop(700 + 60 * i), .07, (i % 2 - .5) * .6)
bell(wf("decisions", "money"), 86, .08, 1.0); place(fx, wf("decisions", "money"), pop(500), .1); bell(wf("decisions", "risk"), 77, .07, .8); place(fx, wf("decisions", "risk"), pop(450), .1)
# client: the sphere opens, three orbits, then the voice
swell(wf("client", "onwise") + .2, 1.0, .1); place(fx, wf("client", "onwise") - .1, boom(), .12)
for i, w in enumerate(("deal", "owe", "late")): place(fx, wf("client", w) - .15, scan(.8), .035); bell(wf("client", w) + .4, [74, 81, 75][i], .05, .8)
swell(wf("client", "reminder") - .1, .8, .08)
for i in range(16): bell(wf("client", "reminder") + i * .11, [62, 65, 69, 74][i % 4], .022, .25, ((i * 3) % 5 - 2) * .2)
# share: the vault assembles, one cube is chosen, travels, is logged
for i in range(18): place(fx, s("share") - .3 + i * .035, pop(1300 + 60 * i), .025, (i % 3 - 1) * .4)
bell(wf("share", "asks"), 74, .04, .7, .5); bell(wf("share", "choose"), 86, .07, .8); swell(wf("share", "leaves") - .1, 1.1, .09); place(fx, wf("share", "leaves") + .42, pop(700), .1, .5)
place(fx, wf("share", "rest"), boom(), .15); place(fx, wf("share", "rest"), scan(.8), .03)
for i in range(13): place(fx, wf("share", "logged") - .25 + i * .038, pop(1800 + 90 * i), .035, -.3 + i * .06)
# times: three lights, one pick, two dials
for i, w in enumerate(("three", "free", "times")): bell(wf("times", w), [74, 77, 81][i], .06, .7, (i - 1) * .3); place(fx, wf("times", w), pop(1500), .05)
for i in range(6): place(fx, s("times") + i * .25, pop(4000 if i % 2 else 3400), .02)
bell(wf("times", "picks"), 86, .08, 1.0); swell(wf("times", "lands") + .1, .8, .09); bell(wf("times", "both"), 81, .06, .9, -.6); bell(wf("times", "both") + .12, 86, .06, .9, .6)
# deal: two voices, three plates lock, the agent settles
for i in range(3): place(fx, s("deal") + .1 + i * .1, pop(1000), .05, -.5); place(fx, s("deal") + .55 + i * .1, pop(1250), .05, .5)
for i in range(3): place(fx, wf("deal", "terms") + .1 + i * .22, pop(380), .15); bell(wf("deal", "card") + i * .12, [74, 77, 81][i], .04, .6)
swell(wf("deal", "limits"), .8, .08)
for i in range(3): bell(wf("deal", "limits") + .3 + i * .6, 69 + (i % 2) * 5, .025, .3)
bell(wf("deal", "settle"), 81, .08, 1.2); bell(wf("deal", "settle") + .06, 86, .05, 1.2)
# ask: ripples, two points rise, one OK
for i in range(7): bell(s("ask") + .15 + i * .32, 62 + (i % 3) * 3, .03, .5)
bell(wf("ask", "needs"), 75, .06, .8, -.4); bell(wf("ask", "today"), 75, .06, .8, .4); swell(wf("ask", "clears") - .2, .7, .07); place(fx, wf("ask", "clears") + .1, scan(.6), .03)
k = wf("ask", "ok"); place(fx, k, boom(), .32); bell(k, 81, .08, 1.4); bell(k + .08, 86, .07, 1.4); place(fx, k, whoosh(.9), .1)
# secure: four things sealed; the curve; the lattice
for i, w in enumerate(("messages", "calls", "deals", "documents")): place(fx, wf("secure", w), pop(1100), .07, (i % 2 - .5))
for i in range(4): place(fx, wf("secure", "encrypted") + i * .1, pop(320), .16, (i % 2 - .5)); bell(wf("secure", "encrypted") + .05 + i * .1, [74, 77, 81, 86][i], .035, .7)
swell(wf("secure", "files") - .1, .8, .09); place(fx, wf("secure", "protected") - .2, scan(1.1), .04); bell(wf("secure", "protected") + .85, 81, .06, .8)
for i in range(22): place(fx, wf("secure", "hybrid") + i * .055, pop(1500 + 70 * i), .03, (i % 3 - 1) * .5)
place(fx, wf("secure", "hybrid") + 1.2, boom(), .16); bell(wf("secure", "hybrid") + 1.2, 86, .06, 1.2)
# result and brand
for i, w in enumerate(("you", "your", "work")): bell(wf("result", w), [74, 77, 81][i], .08, 1.2); place(fx, wf("result", w), pop(500), .1)
place(fx, s("brand") - 1.0, riser(1.0, 600, 9000), .1); place(fx, s("brand"), boom(), .32)
for m, g in [(38, .2), (50, .14), (57, .12), (62, .1), (64, .07), (69, .06)]:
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
