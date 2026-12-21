"""Voiceover for Reel 04 — Two Companies. Two AI Offices. (OnWise) Kokoro TTS, voice af_heart.
Claims: wisedata.sg OnWise page (office to office, permissions, deal room stages, 'nothing is agreed or paid until you approve it');
encryption of messages/calls/deals/documents as stated by the user; hybrid post-quantum = X25519 + ML-KEM-768 for shared files.
Usage: python3 voiceover.py <dir-with-model-files>"""
import sys, json, numpy as np, soundfile as sf
from kokoro_onnx import Kokoro

# (shown text, spoken text) — spoken text only adjusts pronunciation.
SCRIPT = {
 "hook1": [("Closing one deal with a partner still means a long chain of emails, calls and attachments.", None)],
 "hook2": [("And every step waits for someone to find the time.", None)],
 "turn": [("OnWise lets your AI office talk to theirs.", "On Wise lets your A.I. office talk to theirs.")],
 "settle": [("Your office and theirs settle the details between them: the time, the documents and the next steps.", None)],
 "share": [("Each side shares only what it allows.", None),
           ("Their office can see when you're free, but it can never read your inbox.", None)],
 "seal": [("Every message, call and document in the room is encrypted, and every file you share is wrapped in hybrid post-quantum encryption.", None)],
 "room": [("It all happens in one deal room, from the first introduction to the final signature.", None)],
 "decide": [("And nothing is agreed or paid until a person approves it.", None)],
 "result": [("Two companies. Two AI offices. One deal.", "Two companies. Two A.I. offices. One deal.")],
 "brand": [("OnWise by Wise Data. See how it works at wisedata.sg.", "On Wise, by Wise Data. See how it works, at wise data dot S G.")],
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
