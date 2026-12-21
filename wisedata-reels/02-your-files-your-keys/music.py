"""Original background music + sound effects for Reel 02 (Your Files. Your Keys.), synthesised from scratch (no samples, no third-party audio).
100 BPM, D minor, progression Dm – Bb – F – C. The beat grid is anchored to the 'impact' cue so the drop lands
exactly on the rewind, when the cloud model collapses and your device appears. Music is ducked under the voiceover.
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
mixp = np.interp(T, [0, IMP - .6, IMP + .2, END, DUR], [0, 0, 1, 1, .35])[:, None]
lvl = np.interp(T, [0, 1.2, IMP, IMP + .1, END, DUR - .8, DUR], [0, .9, 1, 1.15, 1.15, .9, 0])[:, None]
pad = (pad_dark * (1 - mixp) + pad_bright * mixp) * lvl

# ARP — 16th-note plucks over the chord, starts quietly with the question, grows after the drop
def pluck(f, dec=.16):
    n = int(.5 * SR); t = np.arange(n) / SR
    return (np.sin(2 * np.pi * f * t) + .3 * np.sin(2 * np.pi * 2 * f * t) * np.exp(-t * 20) + .15 * np.sin(2 * np.pi * 3 * f * t) * np.exp(-t * 30)) * np.exp(-t / dec) * np.minimum(1, t / .002)
PATTERN = [0, 2, 1, 3, 2, 1, 3, 2, 0, 2, 1, 3, 2, 3, 1, 2]
for k, b in bars_from(s("hook2"), END):
    ch = CHORDS[k % 4]
    for i in range(16):
        tt = b + i * BEAT / 4
        if tt < s("hook2") or tt >= END: continue
        g = .055 if tt < IMP else .085
        acc = 1.25 if i % 4 == 0 else 1.
        place(arp, tt, pluck(mtof(ch[PATTERN[i]] + 12)), g * acc, .35 * np.sin(i * .8))
arp = fft_filter(arp, lo=180, hi=5000)

# BASS — 8th-note pulse from the drop
for k, b in bars_from(IMP, END):
    f = mtof(ROOTS[k % 4]); n = int(BEAT / 2 * SR * .95); t = np.arange(n) / SR
    for i in range(8):
        tt = b + i * BEAT / 2
        if tt < IMP or tt >= END: continue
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
for k, b in bars_from(IMP, END):
    for i in range(4):
        tt = b + i * BEAT
        if IMP - .01 <= tt < END: place(K, tt, kick(), .5)
        if s("share") - .05 <= tt < END and i in (1, 3): place(CL, tt, clap(), .17)
    for i in range(8):
        tt = b + i * BEAT / 2 + BEAT / 4
        if s("seal") <= tt < END: place(H, tt, hat(.03 if i % 2 else .05), .06, .25 if i % 2 else -.25)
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
# hook: upload whoosh, the key clicks into place next to the file
# (scene is already on screen at frame 0: no opening pops)
place(fx, wf("hook1", "upload"), whoosh(1.0), .12, .2)
place(fx, wf("hook1", "key"), chime(mtof(88), .5), .07, .5); place(fx, wf("hook1", "key") + .05, pop(3200), .07, .5)
# breach: low hit, red ticks, the file pops open
tb = wf("hook2", "breached")
place(fx, tb - .05, boom(), .22); place(fx, tb, buzz(.4), .05)
for i in range(6): place(fx, tb + .1 + i * .06, pop(600), .07, rng.uniform(-.5, .5))
place(fx, wf("hook2", "files"), pop(900), .12, -.4)
# rewind: riser into the impact, boom, chime; the device lands
place(fx, IMP - 1.4, riser(1.4), .22)
place(fx, IMP, boom(), .55); place(fx, IMP + .02, chime(mtof(74), 2.2), .09)
place(fx, IMP + .4, pop(2400), .08)
# seal: the file is cut (ticks), each block is sealed (rising pings), blocks fly out sealed
tc = wf("seal", "cut")
for i in range(20): place(fx, tc + i * .015, pop(1200 + 40 * i), .035, (i % 4 - 1.5) * .3)
ts = wf("seal", "sealed")
for i in range(20): place(fx, ts + i * .035, chime(mtof(81 + (i % 5) * 2), .25), .025, (i % 4 - 1.5) * .3)
place(fx, wf("seal", "before") + .1, whoosh(1.2), .12)
# key: passkey chime, 24 word ticks, key forms, the path to us is refused
place(fx, s("key") + .45, chime(mtof(86), .6), .06)  # fingerprint appears
tw = wf("key", "24")
for i in range(24): place(fx, tw - .05 + i * .025, pop(2600 + (i % 3) * 200), .03, (i % 3 - 1) * .4)
place(fx, tw + 1.0, chime(mtof(79), .9), .07)  # the words gather into the key
place(fx, wf("key", "never") - .1, chime(mtof(74), 1.2), .1); place(fx, wf("key", "never") - .05, chime(mtof(81), 1.0), .07)
place(fx, wf("key", "sent"), buzz(.3), .06, .4)
# share: colleague's phone, two rings (two chimes), travel whoosh, arrival
place(fx, s("share") + .2, pop(2000), .08, .4)
place(fx, wf("share", "wrapped"), chime(mtof(77), .9), .07, -.1); place(fx, wf("share", "hybrid"), chime(mtof(84), .9), .07, .1)
place(fx, wf("share", "encryption") + .1, whoosh(1.0), .12, .4); place(fx, wf("share", "encryption") + 1.0, chime(mtof(81), .7), .06, .5)
# harvest now, decrypt later: a copy drops, gets scanned, both layers hold
place(fx, wf("share", "stolen") - .1, boom(), .12); place(fx, wf("share", "decrypted") - .1, scan(1.3), .06)
th = wf("share", "tomorrow") + .35
place(fx, th, chime(mtof(81), .6), .08); place(fx, th + .09, chime(mtof(86), .8), .08)
# servers: hex shimmer, the intruder bounces off, two pills
place(fx, s("cipher") - .1, chime(mtof(69), 1.0), .07)
s2 = C["cipher"]["sentences"][1]["start"]
place(fx, s2 + .42, pop(500), .12); place(fx, s2 + .45, buzz(.2), .04)
place(fx, wf("cipher", "accounts"), pop(2600), .07, -.2); place(fx, wf("cipher", "keys"), pop(2900), .07, .2)
# own: lock, then the key — only you
place(fx, s("own") + .1, pop(800), .1)
to = wf("own", "only")
place(fx, to - .1, boom(), .2); place(fx, to, chime(mtof(74), 1.6), .1); place(fx, to + .05, chime(mtof(81), 1.4), .07)
# result: whoosh into the title, ticks on each word
place(fx, s("result") - .6, whoosh(.9), .14)
for w in C["result"]["words"]: place(fx, w[1], pop(3000), .07)
# brand: riser + final chord (Dm add9) and the logo landing
place(fx, s("brand") - 1.0, riser(1.0, 600, 9000), .12)
place(fx, s("brand"), boom(), .3)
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
