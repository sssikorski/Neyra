"""Style B music + sound-design sketch (20 s): 'Precision'. Synthesised from scratch, no samples.
118 BPM, C major / A minor colour: Fmaj7 - G6 - Am7 - Cmaj9. FM mallet plucks, round sub with sidechain,
rim click, shaker, soft claps. Sound design is tactile foley: key clicks, paper swipe, magnetic snap,
glass tap for approvals, and a 'blue flood' swell for the turn (instead of the boom/riser of style A)."""
import numpy as np, soundfile as sf
SR = 48000; BPM = 118; B = 60 / BPM; DUR = 20.0; N = int(DUR * SR); T = np.arange(N) / SR
rng = np.random.default_rng(7)
mtof = lambda m: 440 * 2 ** ((m - 69) / 12)
def place(buf, t, sig, g=1., pan=0.):
    i = int(t * SR); sig = sig[:max(0, len(buf) - i)]
    if i < 0 or len(sig) == 0: return
    buf[i:i + len(sig), 0] += sig * g * (1 - pan) ** .5 * .707 * 1.414 / 1.414
    buf[i:i + len(sig), 1] += sig * g * (1 + pan) ** .5 * .707
def lp(sig, hi=None, lo=None):
    F = np.fft.rfft(sig); f = np.fft.rfftfreq(len(sig), 1 / SR)
    if hi: F[f > hi] = 0
    if lo: F[f < lo] = 0
    return np.fft.irfft(F, len(sig))
def mallet(f, d=.9):   # FM mallet / marimba-glass
    n = int(d * SR); t = np.arange(n) / SR; I = 3.2 * np.exp(-t * 14)
    return np.sin(2 * np.pi * f * t + I * np.sin(2 * np.pi * f * 3.5 * t)) * np.exp(-t * 5.5) * np.minimum(1, t / .002)
def sub(f, d):
    n = int(d * SR); t = np.arange(n) / SR
    return np.sin(2 * np.pi * f * t) * np.minimum(1, t / .01) * np.minimum(1, (d - t) / .05)
def kick():
    n = int(.35 * SR); t = np.arange(n) / SR
    return np.sin(2 * np.pi * (48 * t + 70 / 25 * (1 - np.exp(-t * 25)))) * np.exp(-t / .12)
def rim():
    n = int(.06 * SR); t = np.arange(n) / SR
    return (np.sin(2 * np.pi * 1700 * t) * .6 + lp(rng.standard_normal(n), lo=2000)) * np.exp(-t / .008)
def shaker():
    n = int(.08 * SR); t = np.arange(n) / SR
    return lp(rng.standard_normal(n), lo=6000) * np.sin(np.pi * t / t[-1]) ** 2
def clap():
    n = int(.25 * SR); t = np.arange(n) / SR; e = np.exp(-t / .05)
    for d in (0, .01, .02): e += .5 * np.exp(-np.maximum(t - d, 0) / .006) * (t >= d)
    return lp(rng.standard_normal(n), lo=1000, hi=7000) * e * .5
# ---- sound design palette ----
def key_click():
    n = int(.04 * SR); t = np.arange(n) / SR
    return (lp(rng.standard_normal(n), lo=2500) * np.exp(-t / .003) + .4 * np.sin(2 * np.pi * 3200 * t) * np.exp(-t / .006))
def paper(d=.5):
    n = int(d * SR); env = np.sin(np.linspace(0, np.pi, n)) ** 1.5
    return lp(rng.standard_normal(n), lo=1500, hi=9000) * env * (.6 + .4 * np.sin(np.linspace(0, 40, n)))
def snap():
    n = int(.18 * SR); t = np.arange(n) / SR
    return np.sin(2 * np.pi * 110 * t) * np.exp(-t / .03) + .5 * lp(rng.standard_normal(n), lo=3000) * np.exp(-t / .004)
def glass(f=2093):
    n = int(1.6 * SR); t = np.arange(n) / SR
    return (np.sin(2 * np.pi * f * t) + .5 * np.sin(2 * np.pi * f * 2.76 * t) * np.exp(-t * 4)) * np.exp(-t / .5) * np.minimum(1, t / .001)
def flood(d=1.6):   # rising filtered air + tape-start pitch, ends on a soft thud
    n = int(d * SR); t = np.arange(n) / SR; x = np.zeros(n)
    for j in range(0, n, 2400): x[j:j + 2400] = lp(rng.standard_normal(min(2400, n - j)), lo=300, hi=500 + 7000 * (j / n) ** 2)
    tone = np.sin(2 * np.pi * np.cumsum(mtof(48) * (.25 + .75 * (t / d) ** .5)) / SR) * .4
    return (x * .7 + tone) * (t / d) ** 2.5
mus = np.zeros((N, 2)); fx = np.zeros((N, 2)); drm = np.zeros((N, 2))
CH = [[53, 57, 60, 64], [55, 59, 62, 64], [57, 60, 64, 67], [48, 55, 62, 64]]   # Fmaj7 G6 Am7 Cmaj9
ROOT = [41, 43, 45, 36]; PAT = [0, 2, 1, 3, 2, 1, 3, 2]
DROP = 8 * B   # first two bars: mallets only; the 'flood' lands on bar 3
bar = 0; t0 = 0.
while t0 < DUR - .5:
    ch = CH[bar % 4]
    for i in range(8):
        tt = t0 + i * B / 2; place(mus, tt, mallet(mtof(ch[PAT[i]] + 12)), .16 if i % 4 == 0 else .1, .4 * np.sin(i))
    if t0 >= DROP:
        for i in range(4): place(mus, t0 + i * B, sub(mtof(ROOT[bar % 4]), B * .9), .32)
        for i in range(4): place(drm, t0 + i * B, kick(), .55)
        for i in (1, 3): place(drm, t0 + i * B, clap(), .2)
        for i in range(8): place(drm, t0 + i * B / 2 + B / 4, rim() if i % 2 else shaker(), .12 if i % 2 else .07, .3 if i % 2 else -.3)
    bar += 1; t0 += 4 * B
# sidechain on mallets + sub
env = np.ones(N)
for k in np.arange(DROP, DUR, B): i = int(k * SR); m = min(N - i, int(.3 * SR)); env[i:i + m] = np.minimum(env[i:i + m], .55 + .45 * np.linspace(0, 1, m) ** .6)
mus *= env[:, None]
# sound-design events on the demo's cuts
for j in range(10): place(fx, .4 + j * .09, key_click(), .18, (j % 3 - 1) * .3)        # typing the time
place(fx, 2.0, paper(.6), .16)                                                         # list slides in
for j in range(4): place(fx, 2.3 + j * .25, snap(), .18)                               # four rows snap to the grid
place(fx, DROP - 1.6, flood(1.6), .3); place(fx, DROP, snap(), .5)                   # blue flood
for j in range(5): place(fx, DROP + .3 + j * B / 2, key_click(), .14)
place(fx, DROP + 16 * B / 4 * 2 - .1, paper(.5), .14)                                 # cut to the reviewer
place(fx, 12.6, snap(), .25); place(fx, 13.5, glass(2093), .18); place(fx, 13.6, glass(2637), .12)   # 78 -> 91
place(fx, 16.2, paper(.4), .12)
for j in range(16): place(fx, 16.4 + j * .07, key_click(), .12, (j % 3 - 1) * .3)     # terminal typing
out = mus * .9 + drm * .8 + fx
out *= np.clip((DUR - T) / 1.2, 0, 1)[:, None]
out = out / np.max(np.abs(out)) * .89
sf.write('sketch.wav', out.astype(np.float32), SR); print('ok', DUR)
