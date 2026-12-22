"""Chooses the best take of every line and joins them into REEL/vo/take_a.wav.
A take must read the text exactly and sound like the narrator; then the one closest to the wanted pace and liveliness wins.
Usage: python pick.py REEL_FOLDER TAKES_FOLDER WHISPER_FOLDER BASE_WEIGHTS [id=seed ...]   (id=seed forces a take)"""
import sys, os, re, glob, json, difflib, subprocess, numpy as np, torch, soundfile as sf, librosa
from faster_whisper import WhisperModel
from qwen_tts import Qwen3TTSModel
reel, takes, wh, bw = sys.argv[1:5]; force = dict(q.split("=") for q in sys.argv[5:]); here = os.path.dirname(os.path.abspath(__file__)); R = json.load(open(f"{reel}/emotion.json"))
cache = f"{takes}/metrics.json"; M = json.load(open(cache)) if os.path.exists(cache) else {}; new = [f for f in sorted(glob.glob(f"{takes}/e_*.wav")) if f"{os.path.basename(f)}:{os.path.getsize(f)}" not in M]
norm = lambda s: re.sub(r"[^a-z0-9 ]", "", s.lower().replace("wise data", "wisedata").replace("wyze data", "wisedata").replace("wyzedata", "wisedata").replace("wyze", "wise").replace("on wise", "onwise").replace("dot ai", "ai").replace(".ai", " ai").replace(".sg", " sg").replace("dot s g", "sg").replace("dot sg", "sg").replace("-", " ")).split()
if new:
    torch.set_num_threads(4); W = WhisperModel(wh, device="cpu", compute_type="int8", cpu_threads=4); B = Qwen3TTSModel.from_pretrained(bw, device_map="cpu", dtype=torch.float32).model
    bg = torch.load(f"{here}/background.pt"); N = torch.load(f"{here}/narrator.pt") - bg
    for f in new:
        a, sr = sf.read(f, dtype="float32"); y = librosa.resample(a, orig_sr=sr, target_sr=16000)
        with torch.no_grad(): match = float(torch.nn.functional.cosine_similarity(B.extract_speaker_embedding(a, sr).float() - bg, N, dim=0))
        p, v, _ = librosa.pyin(y, fmin=65, fmax=350, sr=16000, frame_length=1024, hop_length=256); p = p[v & ~np.isnan(p)]; st = 12 * np.log2(p / np.median(p)) if len(p) else p
        g, _ = W.transcribe(y, word_timestamps=True); w = [q for k in g for q in k.words]
        if not w or len(p) < 10: M[f"{os.path.basename(f)}:{os.path.getsize(f)}"] = dict(match=0, hz=1, move=0, t0=0, t1=99, gap=9, heard=""); continue      # whispered or empty
        M[f"{os.path.basename(f)}:{os.path.getsize(f)}"] = dict(match=match, hz=float(np.median(p)), move=float(np.percentile(st, 95) - np.percentile(st, 5)), t0=w[0].start, t1=w[-1].end, gap=max([b.start - c.end for c, b in zip(w, w[1:])] + [0]), heard="".join(q.word for q in w).strip()); json.dump(M, open(cache, "w"))
out = []; SR = 24000
for r in R:
    C = []
    for f in sorted(glob.glob(f"{takes}/e_{r['id']}_*.wav")):
        m = M[f"{os.path.basename(f)}:{os.path.getsize(f)}"]; s = f.rsplit("_", 1)[1][:-4]; n = len(r["text"].split()); pace = n / (m["t1"] - m["t0"]); err = 1 - difflib.SequenceMatcher(None, norm(r["text"]), norm(m["heard"])).ratio()
        want = 8 + .7 * r["level"]; cost = 6 * max(0, err - .02) + 5 * max(0, .80 - m["match"]) + 1.6 * abs(np.log(pace / r["pace"])) + .07 * max(0, want - m["move"]) + .05 * max(0, m["move"] - want - 6) + 1.2 * abs(np.log(m["hz"] / 105)) + .8 * max(0, m["gap"] - .55)
        C.append((cost if force.get(r["id"]) != s else -1, s, pace, m, err, f))
    C.sort(key=lambda c: c[0]); c = C[0]; m = c[3]
    print(f"{r['id']:7s} take {c[1]} of {len(C)} | cost {c[0]:.2f} | match {m['match']:.2f} | {m['hz']:.0f} Hz, moves {m['move']:.0f} st | {c[2]:.1f} w/s (want {r['pace']}) | gap {m['gap']:.2f} | {'TEXT ' + str(round(c[4], 2)) + ' ' + m['heard'] if c[4] > .02 else 'text ok'}")
    a, sr = sf.read(c[5]); k = np.clip(r["pace"] / c[2], 1.05, 1.12) if r["level"] >= 8 and r["cue"] != "brand" else np.clip(r["pace"] / c[2], 1.14, 1.2)      # a slow take is tightened a little; the strongest lines keep their weight
    if k > 1.02: a = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", c[5], "-af", f"atempo={k:.3f}", "-f", "f32le", "-ac", "1", "-ar", str(sr), "-"], capture_output=True, check=True).stdout, np.float32).astype(float).copy()
    e = np.convolve(np.abs(a), np.ones(480) / 480, "same"); on = np.where(e > .012)[0]; loud = np.where(e > 10 ** (-23 / 20) * np.percentile(e, 97))[0]; a = a[max(0, on[0] - 1600, loud[0] - int(.09 * sr)):on[-1] + 1900]; a[:240] *= np.linspace(0, 1, 240); a[-900:] *= np.linspace(1, 0, 900)      # a breath before the first word is cut off
    # long holes inside a line are shortened to 0.32 s unless the score asks to keep them
    if not r.get("keep_pauses"):
        e = np.convolve(np.abs(a), np.ones(480) / 480, "same") > .01; idx = np.where(e)[0]; holes = [(i, j) for i, j in zip(idx, idx[1:]) if j - i > .34 * sr]
        for i, j in reversed(holes): cut = (j - i) - int(.32 * sr); c0 = i + int(.16 * sr); a = np.concatenate([a[:c0], a[c0 + cut:]])
    v = a[np.abs(a) > .01]; a = a * (.095 * 10 ** ((r.get("gain", 0)) / 20) / np.sqrt((v ** 2).mean())); i = R.index(r); same = i + 1 < len(R) and R[i + 1]['cue'] == r['cue']; out += [a, np.zeros(int((R[i + 1]['pause_before'] if same else .4) * SR))]   # inside one scene the pause is part of the performance
o = np.concatenate(out); k = np.abs(o).max(); o = o * min(1, .95 / k); sf.write(f"{reel}/vo/take_a.wav", o, SR); print("vo/take_a.wav", round(len(o) / SR, 1), "s, peak before", round(k, 2), "| lines", [round(len(q) / SR, 1) for q in out[::2]])
