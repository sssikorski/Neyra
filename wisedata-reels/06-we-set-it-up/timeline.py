"""Builds the master timeline from the voiceover clips.
Output: timeline.json (cue times + approximate word timings) and out/vo_track.wav (voice placed on the timeline)."""
import json, re, os, numpy as np, soundfile as sf

lines = {l["id"]: l for l in json.load(open("vo/lines.json"))}
# gap BEFORE each line (seconds); the rewind transition lives before "turn"
GAP = {"hook1": .3, "hook2": .3, "turn": 1.05, "scope": .4, "install": .4, "move": .4, "rules": .4, "train": .4, "support": .45,
       "price": .45, "result": .6, "brand": .55}
ORDER = list(GAP)
TAIL = 1.9

t, cues = 0.0, {}
for k in ORDER:
    t += GAP[k]
    d = lines[k]["dur"]
    # approximate word timings inside each sentence: weight = letters + pause after punctuation
    wt, sents = [], []
    for sg in lines[k]["sentences"]:
        words = sg["text"].split(); s0 = t + sg["start"]
        w = [len(re.sub(r"[^A-Za-z0-9]", "", x)) + 2 + (5 if x[-1] in ".:?" else 3 if x[-1] == "," else 0) for x in words]
        w[-1] = max(1, w[-1] - 5)
        tot, acc = sum(w), 0
        for x, wi in zip(words, w):
            wt.append([x, round(s0 + sg["dur"] * acc / tot, 3)]); acc += wi
        sents.append({"text": sg["text"], "start": round(s0, 3), "end": round(s0 + sg["dur"], 3)})
    cues[k] = {"start": round(t, 3), "end": round(t + d, 3), "text": " ".join(x["text"] for x in sents), "words": wt, "sentences": sents}
    t += d
cues["impact"] = round(cues["turn"]["start"] - .3, 3)       # rewind: the stalled board collapses into one deployment track
DUR = round(t + TAIL, 2)
json.dump({"dur": DUR, "cues": cues}, open("timeline.json", "w"), indent=1)

SR = 48000
track = np.zeros((int(DUR * SR), 2), np.float32)
for k in ORDER:
    a, sr = sf.read(lines[k]["file"], dtype="float32")
    if sr != SR:  # resample 24k -> 48k (linear is fine for speech at this ratio after the lowpass in ffmpeg)
        a = np.interp(np.arange(int(len(a) * SR / sr)) * sr / SR, np.arange(len(a)), a).astype(np.float32)
    i = int(cues[k]["start"] * SR); track[i:i + len(a)] += a[:, None]
os.makedirs("out", exist_ok=True)
sf.write("out/vo_track.wav", track, SR)
print("duration", DUR); [print(f"{k:9s} {v['start']:6.2f} – {v['end']:6.2f}") for k, v in cues.items() if isinstance(v, dict)]
print("impact", cues["impact"])
