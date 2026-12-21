"""Voiceover for Reel 03 — AI That Asks Before It Acts. Kokoro TTS (Apache-2.0), voice af_heart.
Model files: github.com/thewh1teagle/kokoro-onnx releases (model-files-v1.0).
Claims: wisedata.sg Office/Agents pages (approvals, Stop, 'always allow never covers money', steps and approvals recorded);\nstats: Deloitte 2026 via the agents market report (40% allow AI decisions without approval; 21% mature governance).
Usage: python3 voiceover.py <dir-with-model-files>  -> vo/NN_<cue>.wav + vo/lines.json"""
import sys, json, numpy as np, soundfile as sf
from kokoro_onnx import Kokoro

# (shown text, spoken text) — spoken text only adjusts pronunciation.
SCRIPT = {
 "hook1": [("Four in ten companies already let AI make decisions without a person's approval.", None)],
 "hook2": [("Only one in five has a mature way to govern those agents.", None)],
 "turn": [("Wise Office works like your best new hire.", None)],
 "work": [("Its agents research, draft and reconcile from your company's files, and the routine work simply gets done.", None)],
 "ask": [("But paying, sending to someone new, signing in or deleting always waits for a person.", None)],
 "yes": [("You approve it in one tap, and every step and every approval is recorded.", None)],
 "money": [("No setting, not even always allow, lets an agent pay on its own.", "No setting, not even, always allow, lets an agent pay on its own.")],
 "stop": [("And if anything looks wrong, one Stop key halts every agent at once.", None)],
 "result": [("Smart acts. Wise asks.", None)],
 "brand": [("Wise Office by Wise Data. See how it works at wisedata.sg.", "Wise Office, by Wise Data. See how it works, at wise data dot S G.")],
}
PAUSE = .28   # between sentences inside one cue

k = Kokoro(f"{sys.argv[1]}/kokoro-v1.0.onnx", f"{sys.argv[1]}/voices-v1.0.bin")
out = []
for i, (cue, sents) in enumerate(SCRIPT.items()):
    parts, segs, t = [], [], 0.0
    for shown, spoken in sents:
        a, sr = k.create(spoken or shown, voice="af_heart", speed=1.0, lang="en-us")
        a = np.asarray(a, np.float32); nz = np.where(np.abs(a) > .01)[0]; a = a[max(0, nz[0] - 240): nz[-1] + 1200]
        if parts: parts.append(np.zeros(int(PAUSE * sr), np.float32)); t += PAUSE
        segs.append({"text": shown, "start": round(t, 3), "dur": round(len(a) / sr, 3)}); t += len(a) / sr; parts.append(a)
    audio = np.concatenate(parts + [np.zeros(int(.05 * sr), np.float32)])
    f = f"vo/{i:02d}_{cue}.wav"; sf.write(f, audio, sr)
    out.append({"id": cue, "file": f, "dur": round(len(audio) / sr, 3), "sentences": segs})
    print(f"{cue:9s} {out[-1]['dur']:.2f}s")
json.dump(out, open("vo/lines.json", "w"), indent=1, ensure_ascii=False)
print("speech total", round(sum(o["dur"] for o in out), 2))
