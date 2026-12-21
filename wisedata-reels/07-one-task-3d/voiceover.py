"""Voiceover for Reel 07 — One Task. Five Steps. (Wise Office agents; style B 'Electric Paper'). Kokoro TTS, voice af_heart.
Sources: wisedata.sg Office ("A task becomes a plan of up to six steps, worked two at a time by the agents best suited to it.
A reviewer scores the result; below 85 out of 100, the work is redone before you see it."; the Tan matter example:
Research the background / Build the chronology (Researcher), Draft the client update (Writer), Review the draft (Reviewer),
Assemble the update (Office); "Ready for you. Nothing has been sent."; AES-256-GCM on the device; models on your device,
your server or your own key). Script approved by the user on 21 Dec 2026.
Usage: python3 voiceover.py <dir-with-model-files>"""
import sys, json, numpy as np, soundfile as sf
from kokoro_onnx import Kokoro

# (shown text, spoken text) — spoken text only adjusts pronunciation.
SCRIPT = {
 "hook1": [("It's four o'clock, and the client update is due by six.", None)],
 "hook2": [("Someone has to read the bundle, build the timeline, write the update and check it.", None)],
 "turn": [("In Wise Office, you give it one task.", None)],
 "plan": [("The office turns it into a plan of up to six steps, and hands each one to the agent best suited to it.", None)],
 "parallel": [("They work two at a time: researchers read the background and build the chronology, while a writer drafts the update.", None)],
 "review": [("Then a reviewer scores the draft, and anything below 85 out of 100 is redone before you ever see it.",
             "Then a reviewer scores the draft, and anything below eighty-five out of a hundred is redone before you ever see it.")],
 "private": [("All of it runs on a private model you choose, on files encrypted on your own devices.", None)],
 "ready": [("When it's ready, nothing has been sent, because writing to the client waits for your yes.", None)],
 "result": [("One task. Five steps. One yes from you.", None)],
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
