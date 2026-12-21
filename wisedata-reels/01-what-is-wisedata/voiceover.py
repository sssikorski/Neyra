"""Voiceover for Reel 01. Kokoro TTS (Apache-2.0), voice af_heart.
Model files: github.com/thewh1teagle/kokoro-onnx releases (model-files-v1.0).
Each sentence is synthesised on its own (natural sentence prosody), then joined with a breath-length pause.
Usage: python3 voiceover.py <dir-with-model-files>  -> vo/NN_<cue>.wav + vo/lines.json"""
import sys, json, numpy as np, soundfile as sf
from kokoro_onnx import Kokoro

# Script v3 — one story: the problem, the turn, how it works, the payoff.
# Each cue drives one scene. (shown text, spoken text) — spoken text only adjusts pronunciation.
SCRIPT = {
 # v4 — stronger: the real risk (data already leaving), the cost, then the turn; security told precisely (see README).
 "hook1": [("57% of employees have already pasted confidential data into public AI.", "Fifty-seven percent of employees have already pasted confidential data into public AI.")],
 "hook2": [("Your contracts and your clients, on someone else’s servers.", "Your contracts and your clients, on someone else's servers.")],
 "problem": [("Every new tool adds another company holding your files, and the keys to them.", None),
             ("And the average data breach now costs nearly $5 million.", "And the average data breach now costs nearly five million dollars.")],
 "idea": [("Wise Data changes the deal.", "Wise Data changes the deal."),
          ("You get AI that truly knows your business, without giving your business away.", None)],
 "run": [("It runs on your own hardware, so your prompts never have to leave the building.", None)],
 "remember": [("Ghostdrive Enterprise seals every file on your device, with post-quantum encryption built in.", "Ghost drive Enterprise seals every file on your device, with post-quantum encryption built in."),
              ("We never hold your keys, so even a breached server reveals nothing but ciphertext.", "We never hold your keys, so even a breached server reveals nothing but cipher text.")],
 "work": [("In Wise Office, agents do the work, a reviewer scores it, and payments, new recipients and deletions always wait for a person.", None)],
 "talk": [("And OnWise brings your people, your AI office and your partners into one conversation, where nothing is paid until you approve it.", "And On Wise brings your people, your AI office and your partners into one conversation, where nothing is paid until you approve it.")],
 "result": [("Run. Remember. Work. Talk.", None),
            ("One private AI office, at one price for your whole company.", None)],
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
