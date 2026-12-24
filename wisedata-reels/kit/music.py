"""Original background music + sound effects for the reels (kit), synthesised from scratch (no samples, no third-party audio).
K0["_bpm"] BPM (default 100), D minor, progression Dm – Bb – F – C, the bed of Reels 05–07. The beat enters when the team of agents appears;
every sound effect is tied to an on-screen tap or message. Music is ducked under the voiceover.
Usage: python music.py a|b|c -> out/music_X.wav"""
import sys, json, re, numpy as np, soundfile as sf

VER = sys.argv[1]                                                 # opening: a, b or c
TL = json.load(open(f"timeline_{VER}.json")); C = TL["cues"]; DUR = TL["dur"]
SR = 48000; N = int(DUR * SR); T = np.arange(N) / SR
rng = np.random.default_rng(27)
K0 = json.load(open(f"events_{VER}.json")); BPM = K0.get("_bpm", 100); BEAT = 60 / BPM; BAR = 4 * BEAT
CALM = K0.get("_calm")                                             # the enterprise series: no drums, long notes, few of them
IMP = K0["_drop"] + .15; END = K0["_end"]; TOP = C["brand"]["start"] - .05            # the beat stops for the last evening, the melody stays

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
if K0.get("_major"): CHORDS = [CHORDS[i] for i in (2, 3, 0, 1)]; ROOTS = [41, 36, 38, 34]      # F C Dm Bb: the same bed, brighter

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
DROP = K0["_drop"] + .15
mixp = np.interp(T, [0, DROP - .6, DROP + .4, END, DUR], [.3, .3, 1, .8, .6])[:, None]
lvl = np.interp(T, [0, 1.2, DROP, DROP + .1, END, DUR - .8, DUR], [0, .9, 1, 1.1, 1.1, .9, 0])[:, None]
pad = (pad_dark * (1 - mixp) + pad_bright * mixp) * lvl

# ARP — 16th-note plucks over the chord, starts quietly with the question, grows after the drop
def pluck(f, dec=.16):
    n = int(.5 * SR); t = np.arange(n) / SR
    return (np.sin(2 * np.pi * f * t) + .3 * np.sin(2 * np.pi * 2 * f * t) * np.exp(-t * 20) + .15 * np.sin(2 * np.pi * 3 * f * t) * np.exp(-t * 30)) * np.exp(-t / dec) * np.minimum(1, t / .002)
def felt(f):                                                       # a soft piano-like note
    n = int(3.2 * SR); t = np.arange(n) / SR
    return sum(a * np.sin(2 * np.pi * f * h * t * (1 + .0004 * h * h)) * np.exp(-t * d) for h, a, d in ((1, 1, 1.3), (2, .34, 2.4), (3, .12, 4), (4, .05, 6))) * np.minimum(1, t / .012)
PATTERN = [0, 2, 1, 3, 2, 1, 3, 2, 0, 2, 1, 3, 2, 3, 1, 2]
for k, b in bars_from(.4, TOP):
    ch = CHORDS[k % 4]
    for i in range(4 if CALM else 16):
        tt = b + i * BEAT * (1 if CALM else .25)
        if tt < .4 or tt >= TOP: continue
        if CALM: place(arp, tt, felt(mtof(ch[PATTERN[i]] + 12)), (.075 if tt < DROP else .11) * (1 if i % 2 == 0 else .7), .25 * np.sin(i * 1.9)); continue
        g = .045 if tt < DROP else .07 if tt < END else .04
        acc = 1.25 if i % 4 == 0 else 1.
        place(arp, tt, pluck(mtof(ch[PATTERN[i]] + 12)), g * acc, .35 * np.sin(i * .8))
arp = fft_filter(arp, lo=180, hi=5000)

# BASS — 8th-note pulse from the drop
for k, b in bars_from(DROP, END):
    f = mtof(ROOTS[k % 4]); n = int(BEAT / 2 * SR * .95); t = np.arange(n) / SR
    if CALM:
        n = int(BAR * SR); t = np.arange(n) / SR; b1 = max(b, DROP); place(bass, b1, np.sin(2 * np.pi * f * t) * adsr(n, .5, .8, .75, 1.0), .2); continue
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
        if (K0["_drop"] + .3) - .05 <= tt < END and i in (1, 3): place(CL, tt, clap(), .12)
    for i in range(8):
        tt = b + i * BEAT / 2 + BEAT / 4
        if (K0["_drop"] + .3) <= tt < END: place(H, tt, hat(.03 if i % 2 else .05), .05, .25 if i % 2 else -.25)
    for i in range(16):                                       # extra 16th hats for the final lift
        tt = b + i * BEAT / 4
        if K0["_lift"] <= tt < END and i % 2 == 1: place(H, tt, hat(.015), .03, .4)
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
# every sound is an interface event; times come from the picture (node render.mjs --events)
def tap(at, g=.13): place(fx, at, pop(1500), g); place(fx, at + .012, pop(420), g * .8)
def good(at, g=.06): [bell(at + i * .07, [74, 77, 81][i], g, 1.1) for i in range(3)]
def slam(at): place(fx, at, boom(), .42); place(fx, at, pop(180), .4); place(fx, at, buzz(.12), .06)
def boop(at, f0=520, f1=900, g=.09, pan=0.):                       # the robots' little voice
    n = int(.13 * SR); q = np.arange(n) / SR; f = np.linspace(f0, f1, n); place(fx, at, (np.sin(2 * np.pi * np.cumsum(f) / SR) + .25 * np.sin(4 * np.pi * np.cumsum(f) / SR)) * np.sin(np.linspace(0, np.pi, n)) ** .7, g, pan)
def happy(at, g=.07, pan=0.): boop(at, 620, 900, g, pan); boop(at + .13, 900, 1320, g, pan)
def puzzled(at, g=.07, pan=0.): boop(at, 700, 480, g, pan)
def ring(at, g=.05, p=.3): [bell(at + i * .09, (81, 86)[i % 2], g, .25, p) for i in range(4)]
def ping(at, p=0.): bell(at, 79, .05, .35, p); bell(at + .09, 84, .05, .5, p)
def soft(at): place(fx, at, boom(), .22); [bell(at + .06 + i * .13, (65, 69, 72, 77, 81)[i], .06, 2.0, (i - 2) * .2) for i in range(5)]
# the picture's cue sheet: [time, kind, a, b]
for ev in K0["_sfx"]:
    at, kind = ev[0], ev[1]; p = ev[2] if len(ev) > 2 else None; q = ev[3] if len(ev) > 3 else 0
    if kind == "swell": swell(at, p or .6, .075)
    elif kind == "pop": place(fx, at, pop(p or 500), .14, q)
    elif kind == "bell": bell(at, p or 74, .055, 1.1, q)
    elif kind == "tick": place(fx, at, pop(900), .05, q)
    elif kind == "glass": bell(at, (62, 65, 69, 74)[int(p or 0) % 4], .06, 1.8, .15 * (int(p or 0) - 1.5)); place(fx, at, boom(), .07)
    elif kind == "low": bell(at, 63, .05, 1.1); bell(at + .1, 62, .05, 1.3)
    elif kind == "boom": place(fx, at, boom(), p or .28)
    elif kind == "slam": slam(at)
    elif kind == "tap": tap(at, .14); bell(at + .12, 77, .05, .9)
    elif kind == "good": good(at, .06)
    elif kind == "happy": happy(at, .075, p or 0)
    elif kind == "puzzled": puzzled(at, .08, p or 0)
    elif kind == "ping": ping(at, p or 0)
    elif kind == "ring": ring(at)
    elif kind == "soft": soft(at)
    elif kind == "riser": place(fx, at - .8, riser(.9, 500, 8000), .09)
    elif kind == "count":                                   # rising ticks for p seconds
        for i in range(26): place(fx, at + p * i / 26, pop(420 + 22 * i), .045, (i % 10 - 4.5) * .1)
    elif kind == "type":
        for i in range(int(p * 12)): place(fx, at + i / 12 + .02 * (i % 3), pop(2500 + rng.integers(0, 600)), .026, -.1)
    else: raise SystemExit("unknown sound " + kind)
place(fx, .02, boom(), .16); place(fx, s("brand") - .1, boom(), .26); [bell(K0["brand"] + .3 + i * .1, [74, 77, 81][i], .03 if CALM else .055, 1.3) for i in range(3)]; CALM or tap(K0["url"], .08)
for m, g in [(38, .2), (50, .14), (57, .12), (62, .1), (64, .07), (69, .06)]:
    n = int((DUR - s("brand")) * SR); place(fx, s("brand"), saw(mtof(m), n) * adsr(n, .02, 1.5, .5, 1.2), g * .4)
fx = fft_filter(fx, lo=30, hi=12000)

music = pad + arp + bass + drums * (0 if CALM else .9)
# ---------------- ducking under the voice ----------------
I0 = int(round(TL["t0"] * SR)); vo, _ = sf.read(f"out/vo_{VER}.wav"); vo = np.vstack([np.zeros((I0, 2)), vo])[:N]; vo = np.vstack([vo, np.zeros((N - len(vo), 2))]); v = np.abs(vo).mean(1)
win = int(.03 * SR); v = np.convolve(v, np.ones(win) / win, "same")
env = np.zeros(N); a_att, a_rel = np.exp(-1 / (.03 * SR)), np.exp(-1 / (.35 * SR)); y = 0.
vv = np.minimum(1, v / (np.percentile(v[v > 1e-3], 70) + 1e-9))
for i in range(0, N, 48):                          # control rate 1 kHz is plenty
    x = vv[i]; y = (a_att if x > y else a_rel) ** 48 * y + (1 - (a_att if x > y else a_rel) ** 48) * x; env[i:i + 48] = y
duck = (1 - .5 * env)[:, None]
hold = np.ones(N)                                  # the emotional scale: the music holds its breath before the strongest lines, then answers
for at, a1, low, lift in K0["_hold"]: hold *= np.interp(T, [at - a1 - .25, at - a1, at + .02, at + .3, at + 3.5], [1, low, low, lift, 1])
out = music * duck * hold[:, None] + fx
out *= np.clip((DUR - T) / .6, 0, 1)[:, None]
out = out[I0:]; out[:int(.15 * SR)] *= np.linspace(0, 1, int(.15 * SR))[:, None]
out = out / np.max(np.abs(out)) * .85
sf.write(f"out/music_{VER}.wav", out.astype(np.float32), SR)
print(f"out/music_{VER}.wav", round(DUR - TL["t0"], 2), "s")
