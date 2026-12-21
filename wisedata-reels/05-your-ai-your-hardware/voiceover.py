"""Voiceover for Reel 05 — Your AI. Your Hardware. Kokoro TTS, voice af_heart.
Sources: Cyberhaven 2026 (39.7% of employee AI interactions contain sensitive data); wisedata.sg Deployment
(Mac mini / DGX Spark / multi-node GPU; outside models off unless connected); Office (finance: reconciliation, payment drafts a person approves);
positioning doc (setup, migration and training by our team in Singapore). Use case chosen from the agents ROI report (back-office AP).
Usage: python3 voiceover.py <dir-with-model-files>"""
import sys, json, numpy as np, soundfile as sf
from kokoro_onnx import Kokoro

# (shown text, spoken text) — spoken text only adjusts pronunciation.
SCRIPT = {
 "hook1": [("Somewhere in your company, someone just pasted a contract into a chatbot.", None)],
 "hook2": [("Nearly four in ten AI conversations at work contain sensitive data, and a public chatbot processes all of it on someone else's servers.",
            "Nearly four in ten A.I. conversations at work contain sensitive data, and a public chatbot processes all of it on someone else's servers.")],
 "turn": [("With Wise Data, your AI runs on hardware you own.", "With Wise Data, your A.I. runs on hardware you own.")],
 "scale": [("Start with a Mac mini on a desk.", None), ("Grow into a server room when you need it.", None)],
 "usecase": [("Take month-end.", None),
             ("Your finance agent matches every invoice against the ledger, flags what doesn't fit, and drafts the payments for a person to approve.", None)],
 "private": [("Supplier prices and bank details stay encrypted on your own machines, and no outside AI sees them unless you connect one yourself.",
              "Supplier prices and bank details stay encrypted on your own machines, and no outside A.I. sees them unless you connect one yourself.")],
 "offline": [("Unplug the internet, and your agents keep working.", None)],   # confirmed by the user, 21 Dec 2026
 "team": [("Our team in Singapore sets it up, moves your files and trains your people.", None)],
 "result": [("Your AI. Your hardware. Your rules.", "Your A.I. Your hardware. Your rules.")],
 "brand": [("Wise Data. Wisdom that runs. See how it works at wisedata.sg.", "Wise Data. Wisdom that runs. See how it works, at wise data dot S G.")],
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
