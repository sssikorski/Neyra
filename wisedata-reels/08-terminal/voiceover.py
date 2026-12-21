"""Voiceover for Reel 08 — Your Office, at a Prompt. (Wise Terminal). Kokoro TTS, voice af_heart.
Sources: wisedata.sg Apps, Terminal ("Your office, at a prompt."; "Type or speak. Ask your own files, give the office a task,
set a reminder or send a note to a colleague, all from one private line that answers on the model you choose.";
/office hands a task to your agents, /find searches your threads, notes and files, /remind and /schedule run from your
company node; hold to talk and hear the answers read back; it names the model that answered; its memory is indexed on
your device and sealed in your vault). Office page example: "Ask what the last three contracts say about renewal."
Script sent for approval on 21 Dec 2026; the user asked to build it on 21 Dec 2026.
Usage: python3 voiceover.py <dir-with-model-files>"""
import sys, json, numpy as np, soundfile as sf
from kokoro_onnx import Kokoro

# (shown text, spoken text) — spoken text only adjusts pronunciation.
SCRIPT = {
 "hook1": [("The answers your company needs are scattered across drives, threads, notes and inboxes.", None)],
 "hook2": [("Every app has its own search box, its own menus and its own way of asking.", None)],
 "turn": [("Wise Terminal gives your whole office one private line.", None)],
 "ask": [("Ask what your last three contracts say about renewal, and it answers from your own files, and tells you which model answered.", None)],
 "commands": [("Type /office, and your agents take the task.", "Type slash office, and your agents take the task."),
              ("/find searches every thread, note and file.", "Slash find searches every thread, note and file."),
              ("/remind runs from your company node.", "Slash remind runs from your company node.")],
 "voice": [("Or just hold to talk, and hear the answer read back.", "Or just hold to talk, and hear the answer red back.")],   # past participle: /rɛd/
 "private": [("Its memory is indexed on your device and sealed in your vault.", None)],
 "result": [("One line. Your whole office.", None)],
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
