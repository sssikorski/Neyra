"""Voiceover for Reel 06 — We Set It Up. Kokoro TTS, voice af_heart.
Sources: Gartner press release, 25 Jun 2025 (over 40% of agentic AI projects will be cancelled by the end of 2027,
due to escalating costs, unclear business value or inadequate risk controls); wisedata.sg Apps (Managed deployment:
install nodes and hardware, move files from shared drives, set approval rules, train teams; support team in Singapore;
PDPA mapping help, one point of contact; "Compute is yours, so the price stays flat"; no token bills), Ghostdrive page
("We agree the measures before anything is set up"; files encrypted on the device before they move).
Script approved by the user on 21 Dec 2026.
Usage: python3 voiceover.py <dir-with-model-files>"""
import sys, json, numpy as np, soundfile as sf
from kokoro_onnx import Kokoro

# (shown text, spoken text) — spoken text only adjusts pronunciation.
SCRIPT = {
 "hook1": [("Gartner expects more than four in ten agentic AI projects to be cancelled by the end of 2027.",
            "Gartner expects more than four in ten agentic AI projects to be cancelled by the end of twenty twenty-seven.")],
 "hook2": [("Costs climb, the value stays unclear, and nobody sets the rules for what the agents may do.", None)],
 "turn": [("With Wise Data, setting it up is our job.", None)],
 "scope": [("Before anything is installed, we agree with you which work the agents take on, and how the results will be measured.", None)],
 "install": [("Then our team installs your hardware, connects every device and tests it.", None)],
 "move": [("We move your files from the shared drives, and every one is encrypted on your devices before it moves.", None)],
 "rules": [("We set the approval rules, so payments and anything that matters wait for the right person.", None)],
 "train": [("And we train your teams, so from day one they know what to ask.", None)],
 "support": [("After that, you have one point of contact, a support team in Singapore, and help mapping your setup to PDPA.",
              "After that, you have one point of contact, a support team in Singapore, and help mapping your setup to P D P A.")],
 "price": [("Your compute is yours, so the price stays flat, with no token bills.", None)],
 "result": [("Set up by us. Run by you.", None)],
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
