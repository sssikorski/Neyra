"""Original sound design for Reel 01, synthesised from scratch (no third-party audio).
Cues are timed to the animation in scene.html. Output: out/audio.wav (48 kHz stereo)."""
import numpy as np, wave, os

SR, DUR = 48000, 24.0
N = int(SR * DUR)
t = np.arange(N) / SR
L = np.zeros(N); Rch = np.zeros(N)
rng = np.random.default_rng(7)


def onepole_lp(sig, fc):
    a = np.exp(-2 * np.pi * fc / SR)
    out = np.empty_like(sig); y = 0.0
    for i, v in enumerate(sig):
        y = (1 - a) * v + a * y; out[i] = y
    return out


def add(sig, at, gain=1.0, pan=0.0):
    i = int(at * SR); j = min(N, i + len(sig)); s = sig[: j - i] * gain
    L[i:j] += s * np.sqrt((1 - pan) / 2); Rch[i:j] += s * np.sqrt((1 + pan) / 2)


def env(n, atk, dec):
    tt = np.arange(n) / SR
    return np.minimum(1, tt / max(atk, 1e-4)) * np.exp(-tt / dec)


def click(freq=2400, dec=0.012):
    n = int(SR * 0.08); tt = np.arange(n) / SR
    return (np.sin(2 * np.pi * freq * tt) * 0.6 + rng.standard_normal(n) * 0.25) * env(n, 0.0005, dec)


def bell(f, dec=1.6, n_sec=2.5):
    n = int(SR * n_sec); tt = np.arange(n) / SR
    s = (np.sin(2 * np.pi * f * tt) + 0.35 * np.sin(2 * np.pi * 2.01 * f * tt) * np.exp(-tt * 3)
         + 0.12 * np.sin(2 * np.pi * 3.98 * f * tt) * np.exp(-tt * 6))
    return s * env(n, 0.004, dec)


def whoosh(length, f0, f1, rise=True):
    n = int(SR * length); tt = np.linspace(0, 1, n)
    noise = rng.standard_normal(n)
    # sweep a simple one-pole low-pass by processing in blocks
    out = np.zeros(n); blk = 1200
    for k in range(0, n, blk):
        fc = f0 + (f1 - f0) * (k / n)
        out[k:k + blk] = onepole_lp(noise[k:k + blk], fc)
    shape = tt ** 2 if rise else (1 - tt) ** 2
    return out * shape * 3


# 1. ambient pad: D2 / A2 / D3, very quiet, swells when the company appears
pad = np.zeros(N)
for f, g in [(73.42, .5), (110.0, .35), (146.83, .22), (220.0, .08)]:
    pad += g * np.sin(2 * np.pi * f * t + np.sin(2 * np.pi * .13 * t) * .6)
pad_env = np.interp(t, [0, 1.5, 6.5, 7.9, 9.5, 20.5, 21.5, 23.0, 24], [0, .35, .35, .15, .7, .7, .9, .8, 0])
pad *= pad_env * .09
L += pad; Rch += pad

# 2. hook: two soft ticks as the lines appear
add(click(1800, .02), .25, .25); add(click(2100, .02), 1.25, .25)

# 3. tool cards pop in, panned to their side of the screen
for i, pan in enumerate([-.4, .4, -.5, .5, -.35, .35]):
    add(click(2600 - i * 120, .015), 3.0 + i * .16, .32, pan)
# broken links: low dull ticks
for k in range(7):
    add(click(700, .02), 4.7 + k * .12, .16, rng.uniform(-.4, .4))

# 4. collapse into the company core: rising whoosh + soft impact + bell
add(whoosh(1.0, 300, 4000), 6.95, .22)
n = int(SR * .6); tt = np.arange(n) / SR
add(np.sin(2 * np.pi * (55 + 40 * np.exp(-tt * 18)) * tt) * env(n, .002, .18), 7.92, .55)
add(bell(587.33, 1.8), 7.95, .16)

# 5. one tone per layer, ascending (D major pentatonic)
for i, f in enumerate([293.66, 369.99, 440.0, 587.33]):
    add(bell(f, 1.4), 9.2 + i * 2.2, .2, (-.15, .15, -.1, .1)[i])
    add(click(3200, .008), 9.2 + i * 2.2 + .55, .1)          # tag lands
# outside companies appear on the TALK layer
for k in range(3):
    add(click(1500, .01), 15.4 + 1.0 + k * .08, .12, (-.5, -.6, .5)[k])

# 6. result: quick shimmer through the four layers
for i, f in enumerate([587.33, 739.99, 880.0, 1174.66]):
    add(bell(f, .9, 1.5), 18.15 + i * .16, .09, (-.3, -.1, .1, .3)[i])

# 7. brand: gathering whoosh + final chord
add(whoosh(.8, 200, 2500), 20.55, .14)
for f, g in [(146.83, .3), (220.0, .22), (293.66, .22), (369.99, .14), (587.33, .07)]:
    add(bell(f, 2.6, 3.2), 21.25, g)

mix = np.stack([L, Rch], 1)
fade = np.clip((DUR - t) / .4, 0, 1)[:, None]
mix *= fade
mix = mix / np.max(np.abs(mix)) * 0.80          # leave headroom; loudnorm in ffmpeg afterwards
os.makedirs('out', exist_ok=True)
with wave.open('out/audio.wav', 'wb') as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
    w.writeframes((mix * 32767).astype('<i2').tobytes())
print('out/audio.wav written')
