"""Voiceover for Reel 01. Kokoro TTS (Apache-2.0), voice af_heart.
Model files: github.com/thewh1teagle/kokoro-onnx releases (model-files-v1.0).
Each sentence is synthesised on its own (natural sentence prosody), then joined with a breath-length pause.
Usage: python3 voiceover.py <dir-with-model-files>  -> vo/NN_<cue>.wav + vo/lines.json"""
import sys, json, numpy as np, soundfile as sf
from kokoro_onnx import Kokoro

# Script v3 — one story: the problem, the turn, how it works, the payoff.
# Each cue drives one scene. (shown text, spoken text) — spoken text only adjusts pronunciation.
SCRIPT = {
 "hook1": [("Your company already uses AI.", None)],
 "hook2": [("But here’s the thing: it has no idea who you are.", "But here's the thing: it has no idea who you are.")],
 "problem": [("Your chats live in one tool, your files in another, your email somewhere else.", None),
             ("So every time you ask, your AI starts from zero.", None)],
 "idea": [("We turned that around.", None),
          ("Wise Data builds the intelligence around your company, not the other way round.", "Wise Data builds the intelligence around your company, not the other way round.")],
 "run": [("It starts on your own hardware: your compute, your models, running on infrastructure you own.", None)],
 "remember": [("Ghostdrive Enterprise becomes your company’s memory.", "Ghost drive Enterprise becomes your company's memory."),
              ("Every file and every piece of knowledge, open only to the people you choose.", None)],
 "work": [("Then Wise Office puts that knowledge to work.", None),
          ("AI agents research, write and prepare everything for you, and nothing is sent, shared or paid until a person approves it.", None)],
 "talk": [("And OnWise connects it all: your people, your AI office, and every company you work with, in one conversation.", "And On Wise connects it all: your people, your AI office, and every company you work with, in one conversation.")],
 "result": [("Run. Remember. Work. Talk.", None),
            ("Four layers, working as one private intelligence.", None)],
 "brand": [("Wise Data. Wisdom that runs.", "Wise Data. Wisdom that runs.")],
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
