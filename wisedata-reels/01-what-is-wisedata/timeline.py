"""Builds the master timeline from the voiceover clips.
Output: timeline.json (cue times + approximate word timings) and out/vo_track.wav (voice placed on the timeline)."""
import json, re, os, numpy as np, soundfile as sf

lines = {l["id"]: l for l in json.load(open("vo/lines.json"))}
# gap BEFORE each line (seconds); the collapse transition lives before "idea"
GAP = {"hook1": .35, "hook2": .2, "problem": .45, "idea": 1.15, "run": .5, "remember": .35,
       "work": .35, "talk": .35, "result": .55, "brand": .5}
ORDER = list(GAP)
TAIL = 1.7

t, cues = 0.0, {}
for k in ORDER:
    t += GAP[k]
    d = lines[k]["dur"]
    # approximate word timings: weight = letters + pause after punctuation
    words = lines[k]["text"].split()
    w = [len(re.sub(r"[^A-Za-z0-9]", "", x)) + 2 + (5 if x[-1] in ".:?" else 3 if x[-1] == "," else 0) for x in words]
    tot, acc, wt = sum(w), 0, []
    for x, wi in zip(words, w):
        wt.append([x, round(t + d * acc / tot, 3)]); acc += wi
    cues[k] = {"start": round(t, 3), "end": round(t + d, 3), "text": lines[k]["text"], "words": wt}
    t += d
cues["impact"] = round(cues["idea"]["start"] - .3, 3)       # moment the tools collapse into the company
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
